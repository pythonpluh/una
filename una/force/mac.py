# // stdlib
from dataclasses import dataclass
import threading
import logging
import signal
import ctypes
import time
import os

# // packages
from ApplicationServices import (
    AXUIElementCopyAttributeValue,
    AXUIElementCreateApplication,
    AXUIElementPerformAction,
    AXUIElementSetAttributeValue,
    AXUIElementSetMessagingTimeout,
    AXValueGetValue,
    kAXCloseButtonAttribute,
    kAXPositionAttribute,
    kAXPressAction,
    kAXSizeAttribute,
    kAXValueCGPointType,
    kAXValueCGSizeType,
    kAXWindowsAttribute,
)
from AppKit import NSRunningApplication, NSWorkspace, NSWorkspaceOpenConfiguration
from PySide6.QtGui import QImage
from PySide6.QtCore import QTimer
import ScreenCaptureKit
import Quartz

# // modules
from ..watch.mac import press_link
from ..crumble import Snapshot

# // constants
SYSTEM_FOLDERS = ("/System/Library/", "/usr/", "/bin/", "/sbin/", "/Library/Apple/")

# // types


@dataclass
class Warned:
    close: bool = False
    bring_back: bool = False


# // state

log = logging.getLogger(__name__)
warned = Warned()
libproc = ctypes.CDLL("/usr/lib/libproc.dylib")

# // functions


def _warn() -> None:
    if warned.close:
        return

    warned.close = True
    log.warning("force: couldnt close an app")


def _window_info(handle: int) -> dict | None:
    found = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionIncludingWindow, handle)
    if found:
        return found[0]

    listed = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionAll, Quartz.kCGNullWindowID) or ()

    return next((info for info in listed if info.get("kCGWindowNumber") == handle), None)


def _process_path(process_id: int) -> str | None:
    path = ctypes.create_string_buffer(4096)

    return path.value.decode() if libproc.proc_pidpath(process_id, path, len(path)) > 0 else None


def _is_protected(process_id: int) -> bool:
    path = _process_path(process_id)

    return process_id == os.getpid() or path is None or path.startswith(SYSTEM_FOLDERS)


def _kill(process_id: int, path: str | None) -> None:
    if _process_path(process_id) != path:
        return

    try:
        os.kill(process_id, signal.SIGKILL)
    except ProcessLookupError:
        pass


def _shot(handle: int):
    image = None
    done = threading.Event()

    def finish(shot, _error):
        nonlocal image
        image = shot
        done.set()

    def found(content, _error):
        window = (
            next((shared for shared in content.windows() if shared.windowID() == handle), None) if content else None
        )
        if window is None:
            done.set()

            return

        content_filter = ScreenCaptureKit.SCContentFilter.alloc().initWithDesktopIndependentWindow_(window)
        scale = ScreenCaptureKit.SCShareableContent.infoForFilter_(content_filter).pointPixelScale()
        configuration = ScreenCaptureKit.SCStreamConfiguration.alloc().init()
        configuration.setWidth_(round(window.frame().size.width * scale))
        configuration.setHeight_(round(window.frame().size.height * scale))
        configuration.setShowsCursor_(False)
        ScreenCaptureKit.SCScreenshotManager.captureImageWithFilter_configuration_completionHandler_(
            content_filter, configuration, finish
        )

    ScreenCaptureKit.SCShareableContent.getShareableContentExcludingDesktopWindows_onScreenWindowsOnly_completionHandler_(
        True, True, found
    )
    done.wait(1.0)

    return image


def _qimage(shot) -> QImage:
    width, height = Quartz.CGImageGetWidth(shot), Quartz.CGImageGetHeight(shot)
    context = Quartz.CGBitmapContextCreate(
        None,
        width,
        height,
        8,
        width * 4,
        Quartz.CGColorSpaceCreateDeviceRGB(),
        Quartz.kCGImageAlphaPremultipliedFirst | Quartz.kCGBitmapByteOrder32Little,
    )
    Quartz.CGContextDrawImage(context, Quartz.CGRectMake(0, 0, width, height), shot)
    pixels = bytes(
        Quartz.CGDataProviderCopyData(Quartz.CGImageGetDataProvider(Quartz.CGBitmapContextCreateImage(context)))
    )

    return QImage(pixels, width, height, width * 4, QImage.Format.Format_ARGB32_Premultiplied).copy()


def _ax_window(process_id: int, info: dict):
    app = AXUIElementCreateApplication(process_id)
    AXUIElementSetMessagingTimeout(app, 0.5)
    error, windows = AXUIElementCopyAttributeValue(app, kAXWindowsAttribute, None)
    if error != 0 or not windows:
        return None

    bounds = info["kCGWindowBounds"]
    frame = (round(bounds["X"]), round(bounds["Y"]), round(bounds["Width"]), round(bounds["Height"]))
    title = info.get("kCGWindowName")
    titled = []
    for window in windows:
        _, position = AXUIElementCopyAttributeValue(window, kAXPositionAttribute, None)
        _, size = AXUIElementCopyAttributeValue(window, kAXSizeAttribute, None)
        _, window_title = AXUIElementCopyAttributeValue(window, "AXTitle", None)
        if title and window_title == title:
            titled.append(window)

        if position is None or size is None:
            continue

        _, point = AXValueGetValue(position, kAXValueCGPointType, None)
        _, extent = AXValueGetValue(size, kAXValueCGSizeType, None)
        if (round(point.x), round(point.y), round(extent.width), round(extent.height)) == frame:
            return window

    return titled[0] if len(titled) == 1 else None


def _close_button(process_id: int, info: dict):
    window = _ax_window(process_id, info)
    if window is None:
        return None

    error, button = AXUIElementCopyAttributeValue(window, kAXCloseButtonAttribute, None)

    return button if error == 0 else None


def _raise(info: dict) -> bool:
    process_id = info["kCGWindowOwnerPID"]
    app = NSRunningApplication.runningApplicationWithProcessIdentifier_(process_id)
    if app is not None and app.isHidden():
        app.unhide()
        give_up_at = time.monotonic() + 1
        while app.isHidden() and time.monotonic() < give_up_at:
            time.sleep(0.05)

    window = _ax_window(process_id, info)
    if window is not None:
        AXUIElementSetAttributeValue(window, "AXMinimized", False)
        AXUIElementPerformAction(window, "AXRaise")

    frontmost = AXUIElementSetAttributeValue(AXUIElementCreateApplication(process_id), "AXFrontmost", True) == 0

    return window is not None and frontmost


def _bring_up(shown: list[dict]) -> None:
    for info in shown:
        if not _raise(info) and not warned.bring_back:
            warned.bring_back = True
            log.warning("force: couldnt bring back a window")


def _open_dm(info: dict, channel: str) -> None:
    if not press_link(channel) or not _raise(info):
        log.warning("force: couldnt open the dm")


def _select(path: str) -> None:
    if not NSWorkspace.sharedWorkspace().selectFile_inFileViewerRootedAtPath_(path, ""):
        log.warning("force: couldnt show the file")


def _radio_buttons(element, depth: int) -> list:
    _, role = AXUIElementCopyAttributeValue(element, "AXRole", None)
    if role == "AXRadioButton":
        return [element]

    _, children = AXUIElementCopyAttributeValue(element, "AXChildren", None)
    if depth > 8 or not children:
        return []

    return [found for child in children for found in _radio_buttons(child, depth + 1)]


def _clock_opened(app, error) -> None:
    if error is not None or app is None:
        log.warning("force: couldnt open the clock")

        return

    clock = AXUIElementCreateApplication(app.processIdentifier())
    AXUIElementSetMessagingTimeout(clock, 0.5)
    buttons = []
    give_up_at = time.monotonic() + 5
    while not buttons and time.monotonic() < give_up_at:
        time.sleep(0.2)
        _, windows = AXUIElementCopyAttributeValue(clock, kAXWindowsAttribute, None)
        buttons = _radio_buttons(windows[0], 0) if windows else []

    alarms = buttons[1] if len(buttons) == 4 else None
    for button in buttons:
        _, identifier = AXUIElementCopyAttributeValue(button, "AXIdentifier", None)
        _, title = AXUIElementCopyAttributeValue(button, "AXTitle", None)
        if "alarm" in f"{identifier} {title}".lower():
            alarms = button
            break

    if alarms is not None:
        AXUIElementPerformAction(alarms, kAXPressAction)


# // api


def capture(handle: int) -> Snapshot | None:
    info = _window_info(handle)
    if info is None or not info.get("kCGWindowIsOnscreen") or not Quartz.CGPreflightScreenCaptureAccess():
        return None

    bounds = info["kCGWindowBounds"]
    left, top = round(bounds["X"]), round(bounds["Y"])
    width, height = round(bounds["Width"]), round(bounds["Height"])
    if width <= 0 or height <= 0 or width * height > 32_000_000:
        return None

    shot = _shot(handle)
    if shot is None:
        return None

    return Snapshot(_qimage(shot), (left, top, left + width, top + height))


def app_process_id(window: int) -> int | None:
    info = _window_info(window)

    return info["kCGWindowOwnerPID"] if info is not None else None


def terminate(process_id: int) -> bool:
    if _is_protected(process_id):
        return False

    path = _process_path(process_id)
    try:
        os.kill(process_id, signal.SIGTERM)
    except OSError:
        _warn()

        return False

    QTimer.singleShot(2000, lambda: _kill(process_id, path))

    return True


def ask_to_close(handle: int) -> None:
    info = _window_info(handle)
    if info is None:
        return

    process_id = info["kCGWindowOwnerPID"]
    button = _close_button(process_id, info)
    if button is not None and AXUIElementPerformAction(button, kAXPressAction) == 0:
        return

    app = NSRunningApplication.runningApplicationWithProcessIdentifier_(process_id)
    if app is not None and not _is_protected(process_id):
        app.terminate()


def open_channel(window: int, channel: str) -> bool:
    info = _window_info(window)
    if info is None:
        return False

    threading.Thread(target=_open_dm, args=(info, channel), daemon=True).start()

    return True


def reveal(path: str) -> bool:
    threading.Thread(target=_select, args=(path,), daemon=True).start()

    return True


def open_clock() -> bool:
    workspace = NSWorkspace.sharedWorkspace()
    clock = workspace.URLForApplicationWithBundleIdentifier_("com.apple.clock")
    if clock is None:
        log.warning("force: couldnt open the clock")

        return False

    workspace.openApplicationAtURL_configuration_completionHandler_(
        clock, NSWorkspaceOpenConfiguration.configuration(), _clock_opened
    )

    return True


def lock_screen() -> bool:
    try:
        login = ctypes.CDLL("/System/Library/PrivateFrameworks/login.framework/Versions/Current/login")
    except OSError:
        log.warning("force: couldnt lock the screen")

        return False

    login.SACLockScreenImmediate.restype = ctypes.c_int
    if login.SACLockScreenImmediate() != 0:
        log.warning("force: couldnt lock the screen")

        return False

    return True


def is_shown(handle: int) -> bool:
    info = _window_info(handle)

    return info is not None and bool(info.get("kCGWindowIsOnscreen"))


def restore(handles: list[int]) -> bool:
    hidden: list[dict] = []
    for handle in handles:
        info = _window_info(handle)
        if info is None or info.get("kCGWindowIsOnscreen"):
            continue

        process_id = info["kCGWindowOwnerPID"]
        app = NSRunningApplication.runningApplicationWithProcessIdentifier_(process_id)
        window = _ax_window(process_id, info) if app is not None and not app.isHidden() else None
        _, minimized = AXUIElementCopyAttributeValue(window, "AXMinimized", None) if window is not None else (1, None)
        if app is not None and (app.isHidden() or minimized is True):
            hidden.append(info)

    if hidden:
        threading.Thread(target=_bring_up, args=(hidden,), daemon=True).start()

    return bool(hidden)


def pause_playing() -> None:
    try:
        media_remote = ctypes.CDLL("/System/Library/PrivateFrameworks/MediaRemote.framework/MediaRemote")
    except OSError:
        log.warning("force: couldnt pause the media")

        return

    media_remote.MRMediaRemoteSendCommand.argtypes = [ctypes.c_uint32, ctypes.c_void_p]
    media_remote.MRMediaRemoteSendCommand.restype = ctypes.c_bool
    media_remote.MRMediaRemoteSendCommand(1, None)
