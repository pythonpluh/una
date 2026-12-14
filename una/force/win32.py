# // stdlib
from dataclasses import dataclass
from _ctypes import COMError
from ctypes import wintypes
from pathlib import Path
import threading
import logging
import ctypes
import os

# // packages
from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionPlaybackStatus as PlaybackStatus
from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaSessions
from comtypes.shelllink import IShellLinkW, ShellLink
from comtypes.persist import IPersistFile
from comtypes.client import CreateObject
from PySide6.QtGui import QImage

# // modules
from ..watch.win32 import WindowCallback, com_thread, wait_for
from ..crumble import Snapshot

# // constants
PROTECTED_EXES = frozenset(
    {"explorer.exe", "applicationframehost.exe", "svchost.exe", "csrss.exe", "winlogon.exe", "dwm.exe"}
)
WINDOWS_FOLDER = Path(os.environ["SYSTEMROOT"])

# // types


@dataclass
class Warned:
    close: bool = False
    bring_back: bool = False


# // state

log = logging.getLogger(__name__)
warned = Warned()

user32 = ctypes.WinDLL("user32")
kernel32 = ctypes.WinDLL("kernel32")
gdi32 = ctypes.WinDLL("gdi32")
dwmapi = ctypes.WinDLL("dwmapi")
shell32 = ctypes.WinDLL("shell32")
shlwapi = ctypes.WinDLL("shlwapi")
ole32 = ctypes.WinDLL("ole32")

user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.EnumChildWindows.argtypes = [wintypes.HWND, WindowCallback, wintypes.LPARAM]
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.IsIconic.argtypes = [wintypes.HWND]
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.PrintWindow.argtypes = [wintypes.HWND, wintypes.HDC, wintypes.UINT]
user32.IsWindow.argtypes = [wintypes.HWND]
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.ShowWindowAsync.argtypes = [wintypes.HWND, ctypes.c_int]
user32.SetWindowPos.argtypes = [
    wintypes.HWND,
    wintypes.HWND,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    wintypes.UINT,
]
user32.AllowSetForegroundWindow.argtypes = [wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE,
    wintypes.DWORD,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
]
kernel32.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD]
gdi32.CreateCompatibleDC.restype = wintypes.HDC
gdi32.CreateBitmap.restype = wintypes.HBITMAP
gdi32.SelectObject.argtypes = [wintypes.HDC, wintypes.HGDIOBJ]
gdi32.SelectObject.restype = wintypes.HGDIOBJ
gdi32.DeleteObject.argtypes = [wintypes.HGDIOBJ]
gdi32.DeleteDC.argtypes = [wintypes.HDC]
shell32.SHParseDisplayName.argtypes = [
    wintypes.LPCWSTR,
    ctypes.c_void_p,
    ctypes.POINTER(ctypes.c_void_p),
    wintypes.ULONG,
    ctypes.c_void_p,
]
shell32.SHOpenFolderAndSelectItems.argtypes = [ctypes.c_void_p, wintypes.UINT, ctypes.c_void_p, wintypes.DWORD]
shlwapi.AssocQueryStringW.argtypes = [
    wintypes.DWORD,
    ctypes.c_int,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
]
ole32.CoTaskMemFree.argtypes = [ctypes.c_void_p]

# // functions


def _warn() -> None:
    if warned.close:
        return

    warned.close = True
    log.warning("force: couldnt close an app")


def _process_id(window: int) -> int:
    process_id = wintypes.DWORD()
    user32.GetWindowThreadProcessId(window, ctypes.byref(process_id))

    return process_id.value


def _image_path(process: int) -> str | None:
    path = ctypes.create_unicode_buffer(32768)
    size = wintypes.DWORD(len(path))
    found = kernel32.QueryFullProcessImageNameW(process, 0, path, ctypes.byref(size))

    return path.value if found else None


def _process_path(process_id: int) -> str | None:
    process = kernel32.OpenProcess(0x1000, False, process_id)
    path = _image_path(process) if process else None
    if process:
        kernel32.CloseHandle(process)

    return path


def _hosted_children(frame: int) -> list[int]:
    found: list[int] = []

    def add(child: int, _: int) -> bool:
        name = ctypes.create_unicode_buffer(256)
        user32.GetClassNameW(child, name, len(name))
        if name.value == "Windows.UI.Core.CoreWindow":
            found.append(child)

        return True

    user32.EnumChildWindows(frame, WindowCallback(add), 0)

    return found


def _print_window(handle: int, width: int, height: int) -> QImage | None:
    context = gdi32.CreateCompatibleDC(None)
    if not context:
        return None

    bitmap = gdi32.CreateBitmap(width, height, 1, 32, None)
    if not bitmap:
        gdi32.DeleteDC(context)

        return None

    try:
        previous = gdi32.SelectObject(context, bitmap)
        if not previous:
            return None

        printed = user32.PrintWindow(handle, context, 2)
        gdi32.SelectObject(context, previous)
        if not printed:
            return None

        return QImage.fromHBITMAP(bitmap)
    finally:
        gdi32.DeleteObject(bitmap)
        gdi32.DeleteDC(context)


def _association(protocol: str, kind: int) -> str | None:
    found = ctypes.create_unicode_buffer(4096)
    size = wintypes.DWORD(len(found))
    answered = shlwapi.AssocQueryStringW(0x1000, kind, protocol, None, found, ctypes.byref(size)) == 0

    return found.value if answered else None


def _launch(target: str, what: str) -> None:
    with com_thread():
        user32.AllowSetForegroundWindow(0xFFFFFFFF)
        try:
            os.startfile(target)
        except OSError:
            log.warning("force: couldnt open the %s", what)


def _link_target(path: str) -> str | None:
    try:
        link = CreateObject(ShellLink, interface=IShellLinkW)
        link.QueryInterface(IPersistFile).Load(path, 0)
        target = link.GetPath(0)
    except (COMError, OSError):
        return None

    return target or None


def _select(path: str) -> None:
    with com_thread():
        target = _link_target(path) if path.lower().endswith(".lnk") else path
        item = ctypes.c_void_p()
        parsed = target is not None and shell32.SHParseDisplayName(target, None, ctypes.byref(item), 0, None) == 0
        user32.AllowSetForegroundWindow(0xFFFFFFFF)
        shown = parsed and shell32.SHOpenFolderAndSelectItems(item, 0, None, 0) == 0
        ole32.CoTaskMemFree(item)

    if not shown:
        log.warning("force: couldnt show the file")


# // api


def capture(handle: int) -> Snapshot | None:
    if not user32.IsWindowVisible(handle) or user32.IsIconic(handle):
        return None

    window = wintypes.RECT()
    if not user32.GetWindowRect(handle, ctypes.byref(window)):
        return None

    width = window.right - window.left
    height = window.bottom - window.top
    if width <= 0 or height <= 0 or width * height > 32_000_000:
        return None

    # // visible frame
    frame = wintypes.RECT()
    if dwmapi.DwmGetWindowAttribute(handle, 9, ctypes.byref(frame), ctypes.sizeof(frame)) != 0:
        frame = window

    screen_left = user32.GetSystemMetrics(76)
    screen_top = user32.GetSystemMetrics(77)
    left = max(window.left, frame.left, screen_left)
    top = max(window.top, frame.top, screen_top)
    right = min(window.right, frame.right, screen_left + user32.GetSystemMetrics(78))
    bottom = min(window.bottom, frame.bottom, screen_top + user32.GetSystemMetrics(79))
    if left >= right or top >= bottom:
        return None

    # // pixels
    image = None

    def grab():
        nonlocal image
        image = _print_window(handle, width, height)

    if user32.GetWindowThreadProcessId(handle, None) == threading.get_native_id():
        grab()
    else:
        thread = threading.Thread(target=grab, daemon=True)
        thread.start()
        thread.join(0.12)

    if image is None or image.isNull():
        return None

    if (right - left, bottom - top) != (width, height):
        image = image.copy(left - window.left, top - window.top, right - left, bottom - top)

    return Snapshot(image, (left, top, right, bottom))


def app_process_id(window: int) -> int:
    process_id = _process_id(window)
    path = _process_path(process_id)
    if path is None or Path(path).name.lower() != "applicationframehost.exe":
        return process_id

    hosted = (_process_id(child) for child in _hosted_children(window))

    return next((hosted_id for hosted_id in hosted if hosted_id != process_id), process_id)


def terminate(process_id: int) -> bool:
    if process_id == os.getpid():
        return False

    process = kernel32.OpenProcess(0x1001, False, process_id)
    if not process:
        _warn()

        return False

    path = _image_path(process)
    protected = path is None or Path(path).name.lower() in PROTECTED_EXES or Path(path).is_relative_to(WINDOWS_FOLDER)
    ended = not protected and bool(kernel32.TerminateProcess(process, 1))
    kernel32.CloseHandle(process)
    if not protected and not ended:
        _warn()

    return ended


def ask_to_close(handle: int) -> None:
    user32.PostMessageW(handle, 0x0010, 0, 0)


def pause_playing() -> None:
    with com_thread():
        try:
            sessions = wait_for(MediaSessions.request_async()).get_sessions()
            pauses = [
                session.try_pause_async()
                for session in sessions
                if (playback := session.get_playback_info()) is not None
                and playback.playback_status == PlaybackStatus.PLAYING
            ]
            for pause in pauses:
                wait_for(pause)
        except OSError:
            log.warning("force: couldnt pause the media")


def open_channel(window: int, channel: str) -> bool:
    if not user32.IsWindow(window):
        return False

    path = _process_path(_process_id(window))
    command = _association("discord", 1)
    if path is None or command is None or Path(path).name.lower() not in command.lower():
        log.warning("force: couldnt open the dm")

        return False

    threading.Thread(target=_launch, args=(f"discord://-{channel}", "dm"), daemon=True).start()

    return True


def reveal(path: str) -> bool:
    threading.Thread(target=_select, args=(path,), daemon=True).start()

    return True


def open_clock() -> bool:
    if _association("ms-clock", 4) is None:
        log.warning("force: couldnt open the clock")

        return False

    threading.Thread(target=_launch, args=("ms-clock:", "clock"), daemon=True).start()

    return True


def lock_screen() -> bool:
    locked = bool(user32.LockWorkStation())
    if not locked:
        log.warning("force: couldnt lock the screen")

    return locked


def is_shown(handle: int) -> bool:
    return bool(user32.IsWindowVisible(handle)) and not user32.IsIconic(handle)


def restore(handles: list[int]) -> bool:
    hidden = [handle for handle in handles if user32.IsWindow(handle) and not is_shown(handle)]
    no_activate = 0x4000 | 0x10 | 0x2 | 0x1
    for handle in hidden:
        shown = user32.ShowWindowAsync(handle, 4 if user32.IsIconic(handle) else 8)
        if not user32.GetWindowLongW(handle, -20) & 0x8:
            user32.SetWindowPos(handle, -1, 0, 0, 0, 0, no_activate)
            user32.SetWindowPos(handle, -2, 0, 0, 0, 0, no_activate)

        if not shown and not warned.bring_back:
            warned.bring_back = True
            log.warning("force: couldnt bring back a window")

    return bool(hidden)
