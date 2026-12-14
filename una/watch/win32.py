# // stdlib
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from _ctypes import COMError
from ctypes import wintypes
from pathlib import Path
import logging
import ctypes
import math
import stat
import time
import os

# // packages
from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionPlaybackStatus as PlaybackStatus
from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaSessions
from winrt.windows.foundation import AsyncStatus, IAsyncOperation
from comtypes.client import CreateObject, GetModule
from winrt.windows.media import MediaPlaybackType
from comtypes import GUID

# // modules
from .seen import DISCORD_EXES, STOP_STREAMING, Control, Playing, Window, is_secret

# // constants
IGNORED_WINDOW_CLASSES = frozenset(
    {
        "Shell_TrayWnd",
        "Shell_SecondaryTrayWnd",
        "Progman",
        "WorkerW",
        "#32768",
        "NotifyIconOverflowWindow",
        "TopLevelWindowForOverflowXamlIsland",
    }
)
PRIVATE_FORMATS = ("ExcludeClipboardContentFromMonitorProcessing", "Clipboard Viewer Ignore")
SHARING_FORMATS = ("CanIncludeInClipboardHistory", "CanUploadToCloudClipboard")
RECENT_FOLDER_ID = GUID("{AE50C081-EBD2-438A-8655-8A092E34987A}")
DESKTOP_FOLDER_IDS = (GUID("{B4BFCC3A-DB2C-424C-B029-7FE99A87C641}"), GUID("{C4AA340D-F20F-4863-AFEF-F87EF2E6BA25}"))
UIA = GetModule("UIAutomationCore.dll")
CLIP_LIFETIME = 20 * 60
QUNS_RUNNING_D3D_FULL_SCREEN = 3
QUNS_PRESENTATION_MODE = 4
WTS_CURRENT_SESSION = 0xFFFFFFFF
WTS_SESSION_INFO_EX = 25
WTS_SESSIONSTATE_LOCK = 0
UOI_NAME = 2

# // types


@dataclass
class LastRead:
    locked: bool = False
    locked_read_at: float = -math.inf


@dataclass
class LastClip:
    clipboard_number: int | None = None
    clip: str | None = None
    clip_at: float = 0.0


@dataclass
class LastDiscord:
    window: int = 0
    page: Control | None = None


class PowerStatus(ctypes.Structure):
    _fields_ = [
        ("ac_line_status", ctypes.c_ubyte),
        ("battery_flag", ctypes.c_ubyte),
        ("battery_percent", ctypes.c_ubyte),
        ("system_status_flag", ctypes.c_ubyte),
        ("battery_life_time", wintypes.DWORD),
        ("battery_full_life_time", wintypes.DWORD),
    ]


class LastInputInfo(ctypes.Structure):
    _fields_ = [("size", ctypes.c_uint), ("time", ctypes.c_uint)]


class SessionInfo(ctypes.Structure):
    _fields_ = [
        ("level", wintypes.DWORD),
        ("padding", wintypes.DWORD),
        ("session_id", wintypes.ULONG),
        ("session_state", ctypes.c_int),
        ("session_flags", wintypes.LONG),
    ]


WindowCallback = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

# // state

log = logging.getLogger(__name__)
last_read = LastRead()
last_clip = LastClip()
last_discord = LastDiscord()
file_paths: dict[str, str] = {}
warned_readers: set[str] = set()

user32 = ctypes.WinDLL("user32")
kernel32 = ctypes.WinDLL("kernel32")
shell32 = ctypes.WinDLL("shell32")
dwmapi = ctypes.WinDLL("dwmapi")
ole32 = ctypes.WinDLL("ole32")
wtsapi32 = ctypes.WinDLL("wtsapi32")

user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsIconic.argtypes = [wintypes.HWND]
user32.GetWindow.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetWindow.restype = wintypes.HWND
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.EnumWindows.argtypes = [WindowCallback, wintypes.LPARAM]
user32.EnumChildWindows.argtypes = [wintypes.HWND, WindowCallback, wintypes.LPARAM]
user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.OpenInputDesktop.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
user32.OpenInputDesktop.restype = wintypes.HANDLE
user32.GetUserObjectInformationW.argtypes = [
    wintypes.HANDLE,
    ctypes.c_int,
    wintypes.LPVOID,
    wintypes.DWORD,
    ctypes.POINTER(wintypes.DWORD),
]
user32.CloseDesktop.argtypes = [wintypes.HANDLE]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE,
    wintypes.DWORD,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
]
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = wintypes.LPVOID
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalSize.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalSize.restype = ctypes.c_size_t
shell32.SHGetKnownFolderPath.argtypes = [
    ctypes.POINTER(GUID),
    wintypes.DWORD,
    wintypes.HANDLE,
    ctypes.POINTER(ctypes.c_void_p),
]
dwmapi.DwmGetWindowAttribute.argtypes = [wintypes.HWND, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD]
ole32.CoInitializeEx.argtypes = [wintypes.LPVOID, wintypes.DWORD]
ole32.CoTaskMemFree.argtypes = [wintypes.LPVOID]
wtsapi32.WTSQuerySessionInformationW.argtypes = [
    wintypes.HANDLE,
    wintypes.DWORD,
    ctypes.c_int,
    ctypes.POINTER(ctypes.POINTER(SessionInfo)),
    ctypes.POINTER(wintypes.DWORD),
]
wtsapi32.WTSFreeMemory.argtypes = [wintypes.LPVOID]

# // functions


def _warn(reader: str) -> None:
    if reader in warned_readers:
        return

    warned_readers.add(reader)
    log.warning("watch: couldnt read the %s", reader)


def _windows(parent: int | None) -> list[int]:
    found: list[int] = []

    def add(window: int, _: int) -> bool:
        found.append(window)

        return True

    callback = WindowCallback(add)
    if parent is None:
        user32.EnumWindows(callback, 0)
    else:
        user32.EnumChildWindows(parent, callback, 0)

    return found


def _class_name(window: int) -> str:
    name = ctypes.create_unicode_buffer(256)
    user32.GetClassNameW(window, name, len(name))

    return name.value


def _process_id(window: int) -> int:
    process_id = wintypes.DWORD()
    user32.GetWindowThreadProcessId(window, ctypes.byref(process_id))

    return process_id.value


def _process_path(process_id: int) -> str | None:
    process = kernel32.OpenProcess(0x1000, False, process_id)
    if not process:
        return None

    path = ctypes.create_unicode_buffer(32768)
    size = wintypes.DWORD(len(path))
    found = kernel32.QueryFullProcessImageNameW(process, 0, path, ctypes.byref(size))
    kernel32.CloseHandle(process)

    return path.value if found else None


def _skipped(window: int | None) -> bool:
    return not window or _class_name(window) in IGNORED_WINDOW_CLASSES or _process_id(window) == os.getpid()


def _app_windows(minimized: bool = False) -> Iterator[int]:
    for window in _windows(None):
        owner = user32.GetWindow(window, 4)
        hidden = not user32.IsWindowVisible(window) or (user32.IsIconic(window) and not minimized)
        if hidden or owner or _skipped(window):
            continue

        cloaked = wintypes.DWORD()
        dwmapi.DwmGetWindowAttribute(window, 14, ctypes.byref(cloaked), ctypes.sizeof(cloaked))
        extended_style = user32.GetWindowLongW(window, -20)
        tool_window = extended_style & 0x80 != 0 and extended_style & 0x40000 == 0
        if not cloaked.value and not tool_window and user32.GetWindowTextLengthW(window):
            yield window


def _in_front() -> int | None:
    foreground = user32.GetForegroundWindow()

    return next(_app_windows(), None) if _skipped(foreground) else foreground


def _window(handle: int) -> Window | None:
    process_id = _process_id(handle)
    path = _process_path(process_id)
    if path is not None and Path(path).name.lower() == "applicationframehost.exe":
        hosted = next(
            (
                child
                for child in _windows(handle)
                if _class_name(child) == "Windows.UI.Core.CoreWindow" and _process_id(child) != process_id
            ),
            None,
        )
        if hosted is not None:
            path = _process_path(_process_id(hosted))

    if path is None:
        return None

    title = ctypes.create_unicode_buffer(user32.GetWindowTextLengthW(handle) + 1)
    user32.GetWindowTextW(handle, title, len(title))

    return Window(exe=Path(path).name.lower(), folder=str(Path(path).parent).lower(), title=title.value)


def _front_window(in_front: int | None) -> Window | None:
    window = _window(in_front) if in_front else None
    if in_front and window is None:
        _warn("app in front")

    return window


def _discord_window() -> int | None:
    exes: dict[int, str] = {}
    found: list[int] = []
    for window in _windows(None):
        process_id = _process_id(window)
        if process_id not in exes:
            exes[process_id] = Path(_process_path(process_id) or "").name.lower()

        if exes[process_id] in DISCORD_EXES and user32.GetWindowTextLengthW(window):
            found.append(window)

    found.sort(key=lambda window: (_class_name(window) != "Chrome_WidgetWin_1", not user32.IsWindowVisible(window)))

    return found[0] if found else None


def _control(element, depth: int) -> Control:
    children = element.GetCachedChildren()
    count = children.Length if children and depth < 50 else 0
    value = ""
    if element.CachedControlType in (UIA.UIA_DocumentControlTypeId, UIA.UIA_HyperlinkControlTypeId):
        value = element.GetCachedPropertyValue(UIA.UIA_ValueValuePropertyId)

    return Control(
        type=element.CachedControlType,
        classes=tuple((element.CachedClassName or "").split()),
        automation_id=element.CachedAutomationId or "",
        role=element.CachedAriaRole or "",
        name=element.CachedName or "",
        value=value if isinstance(value, str) else "",
        offscreen=bool(element.CachedIsOffscreen),
        children=tuple(_control(children.GetElement(index), depth + 1) for index in range(count)),
    )


def _has_app_mount(control: Control) -> bool:
    return control.automation_id == "app-mount" or any(_has_app_mount(child) for child in control.children)


def _discord_page(window: int) -> Control | None:
    try:
        automation = CreateObject(UIA.CUIAutomation8, interface=UIA.IUIAutomation2)
    except OSError:
        _warn("discord window")

        return None

    automation.ConnectionTimeout = 1000
    automation.TransactionTimeout = 1000
    request = automation.CreateCacheRequest()
    for property_id in (
        UIA.UIA_ControlTypePropertyId,
        UIA.UIA_ClassNamePropertyId,
        UIA.UIA_AutomationIdPropertyId,
        UIA.UIA_AriaRolePropertyId,
        UIA.UIA_NamePropertyId,
        UIA.UIA_ValueValuePropertyId,
        UIA.UIA_IsOffscreenPropertyId,
    ):
        request.AddProperty(property_id)

    request.TreeScope = UIA.TreeScope_Subtree
    request.AutomationElementMode = UIA.AutomationElementMode_None

    give_up_at = time.monotonic() + 1.2
    while True:
        try:
            page = _control(automation.ElementFromHandleBuildCache(window, request), 0)
        except COMError:
            _warn("discord window")

            return None

        if _has_app_mount(page):
            last_discord.window = window
            last_discord.page = page

            return page

        if time.monotonic() > give_up_at:
            return None

        time.sleep(0.3)


def _stop_button_shown(window: int) -> bool:
    try:
        automation = CreateObject(UIA.CUIAutomation8, interface=UIA.IUIAutomation2)
    except OSError:
        _warn("discord screen share")

        return False

    automation.ConnectionTimeout = 1000
    automation.TransactionTimeout = 1000
    stop_streaming = automation.CreateAndCondition(
        automation.CreatePropertyCondition(UIA.UIA_ControlTypePropertyId, UIA.UIA_ButtonControlTypeId),
        automation.CreatePropertyCondition(UIA.UIA_NamePropertyId, STOP_STREAMING),
    )
    try:
        found = automation.ElementFromHandle(window).FindFirst(UIA.TreeScope_Descendants, stop_streaming)
    except COMError:
        _warn("discord screen share")

        return False

    return bool(found)


def _clip() -> str | None:
    number = user32.GetClipboardSequenceNumber()
    if number == last_clip.clipboard_number:
        return last_clip.clip if time.time() - last_clip.clip_at < CLIP_LIFETIME else None

    for _ in range(5):
        if user32.OpenClipboard(None):
            break

        time.sleep(0.05)
    else:
        _warn("clipboard")

        return None

    text = ""
    try:
        private = any(
            user32.IsClipboardFormatAvailable(user32.RegisterClipboardFormatW(name)) for name in PRIVATE_FORMATS
        )
        for name in SHARING_FORMATS:
            flag = user32.GetClipboardData(user32.RegisterClipboardFormatW(name))
            flag_pointer = kernel32.GlobalLock(flag) if flag else None
            if (
                flag_pointer
                and kernel32.GlobalSize(flag) >= 4
                and ctypes.c_uint32.from_address(flag_pointer).value == 0
            ):
                private = True

            if flag_pointer:
                kernel32.GlobalUnlock(flag)

        data = user32.GetClipboardData(13)
        data_pointer = kernel32.GlobalLock(data) if data and not private else None
        if data_pointer:
            text = ctypes.wstring_at(data_pointer, kernel32.GlobalSize(data) // 2).split("\0")[0].strip()
            kernel32.GlobalUnlock(data)
    finally:
        user32.CloseClipboard()

    last_clip.clipboard_number = number
    last_clip.clip = None
    if not text or is_secret(text):
        return None

    last_clip.clip = text
    last_clip.clip_at = time.time()

    return text


def _listing(folder_id: GUID) -> list[os.DirEntry[str]]:
    path = ctypes.c_void_p()
    found = shell32.SHGetKnownFolderPath(ctypes.byref(folder_id), 0, None, ctypes.byref(path)) == 0
    folder = ctypes.wstring_at(path.value) if found and path.value else None
    ole32.CoTaskMemFree(path)
    if folder is None:
        _warn("file names")

        return []

    try:
        with os.scandir(folder) as entries:
            return list(entries)
    except OSError:
        _warn("file names")

        return []


def _files() -> tuple[str, ...]:
    oldest_at = time.time() - 2 * 24 * 60 * 60
    found: list[tuple[float, str, str]] = []
    for entry in _listing(RECENT_FOLDER_ID):
        try:
            info = entry.stat(follow_symlinks=False)
        except OSError:
            continue

        name = entry.name[:-4]
        hidden = info.st_file_attributes & stat.FILE_ATTRIBUTE_HIDDEN
        if entry.name.lower().endswith(".lnk") and Path(name).suffix and not hidden and info.st_mtime >= oldest_at:
            found.append((info.st_mtime, name, entry.path))

    for folder_id in DESKTOP_FOLDER_IDS:
        for entry in _listing(folder_id):
            try:
                info = entry.stat(follow_symlinks=False)
            except OSError:
                continue

            hidden = info.st_file_attributes & stat.FILE_ATTRIBUTE_HIDDEN
            shortcut = entry.name.lower().endswith((".lnk", ".url")) or entry.name.lower() == "desktop.ini"
            if entry.is_file(follow_symlinks=False) and not hidden and not shortcut:
                found.append((info.st_mtime, entry.name, entry.path))

    found.sort(reverse=True)
    newest = {name: path for _, name, path in reversed(found)}
    names = tuple(dict.fromkeys(name for _, name, _ in found))[:20]
    file_paths.clear()
    file_paths.update({name: newest[name] for name in names})

    return names


def _playing() -> Playing | None:
    try:
        session = wait_for(MediaSessions.request_async()).get_current_session()
        playback = session.get_playback_info() if session is not None else None
        playing = playback is not None and playback.playback_status == PlaybackStatus.PLAYING
        properties = wait_for(session.try_get_media_properties_async()) if session is not None and playing else None
        app_id = session.source_app_user_model_id if session is not None else None
    except OSError:
        _warn("media controls")

        return None

    if playback is None or properties is None or app_id is None or not properties.title:
        return None

    return Playing(
        title=properties.title,
        artist=properties.artist or None,
        app_id=app_id,
        video=MediaPlaybackType.VIDEO in (playback.playback_type, properties.playback_type),
    )


def _battery() -> int | None:
    status = PowerStatus()
    if not kernel32.GetSystemPowerStatus(ctypes.byref(status)):
        _warn("battery")

        return None

    if status.ac_line_status != 0 or status.battery_percent == 255:
        return None

    return status.battery_percent


# // api


@contextmanager
def com_thread() -> Iterator[None]:
    com_started = ole32.CoInitializeEx(None, 0) >= 0
    yield
    if com_started:
        ole32.CoUninitialize()


_reading = com_thread


def wait_for[T](operation: "IAsyncOperation[T]") -> T:
    give_up_at = time.monotonic() + 1
    while operation.status == AsyncStatus.STARTED and time.monotonic() < give_up_at:
        time.sleep(0.01)

    return operation.get_results()


def last_discord_page() -> tuple[int, Control] | None:
    return (last_discord.window, last_discord.page) if last_discord.page is not None else None


def file_path(name: str) -> str | None:
    return file_paths.get(name)


def forget_clip() -> None:
    last_clip.clip = None


def sharing() -> bool:
    window = _discord_window()
    if window is None:
        return False

    with com_thread():
        return _stop_button_shown(window)


def front_rect() -> tuple[int, int, int, int] | None:
    window = _in_front() or user32.GetForegroundWindow()
    rect = wintypes.RECT()
    if not window or not user32.GetWindowRect(window, ctypes.byref(rect)):
        return None

    return rect.left, rect.top, rect.right, rect.bottom


def idle_time() -> float:
    info = LastInputInfo()
    info.size = ctypes.sizeof(info)
    if not user32.GetLastInputInfo(ctypes.byref(info)):
        return 0.0

    return ((kernel32.GetTickCount() - info.time) & 0xFFFFFFFF) / 1000.0


def fullscreen() -> bool | None:
    state = ctypes.c_int()
    if shell32.SHQueryUserNotificationState(ctypes.byref(state)) != 0:
        return None

    return state.value in (QUNS_RUNNING_D3D_FULL_SCREEN, QUNS_PRESENTATION_MODE)


def locked() -> bool:
    now = time.monotonic()
    if now - last_read.locked_read_at < 1.0:
        return last_read.locked

    last_read.locked_read_at = now
    info = ctypes.POINTER(SessionInfo)()
    size = wintypes.DWORD()
    read = wtsapi32.WTSQuerySessionInformationW(
        None, WTS_CURRENT_SESSION, WTS_SESSION_INFO_EX, ctypes.byref(info), ctypes.byref(size)
    )
    session_locked = bool(read and info) and info.contents.session_flags == WTS_SESSIONSTATE_LOCK
    if read:
        wtsapi32.WTSFreeMemory(info)
    else:
        _warn("lock screen")

    desktop = user32.OpenInputDesktop(0, False, 0x0001)
    name = ctypes.create_unicode_buffer(256)
    named = bool(desktop) and bool(user32.GetUserObjectInformationW(desktop, UOI_NAME, name, ctypes.sizeof(name), None))
    if desktop:
        user32.CloseDesktop(desktop)

    last_read.locked = session_locked or not named or name.value.lower() != "default"

    return last_read.locked
