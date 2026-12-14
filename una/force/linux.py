# // stdlib
from configparser import ConfigParser, Error
from dataclasses import dataclass
from pathlib import Path
import subprocess
import threading
import logging
import signal
import select
import shlex
import time
import os

# // packages
from jeepney import DBusAddress, Message, MessageType, Properties, message_bus, new_method_call
from jeepney.io.blocking import open_dbus_connection
from PySide6.QtGui import QGuiApplication
from PySide6.QtCore import QTimer

# // modules
from ..watch.linux import DISCORD_HIDDEN, WINDOWS_FROM, activate, is_minimized, press_link, window_image, window_rect
from ..watch.linux import ask_to_close as ask_window_to_close
from ..watch.linux import process_id as app_process_id
from ..watch.linux import CURRENT_DESKTOPS
from ..crumble import Snapshot
from .. import watch

# // constants
PROTECTED_NAMES = frozenset(
    {
        "gnome-shell",
        "plasmashell",
        "xwayland",
        "xorg",
        "systemd",
        "gnome-session-binary",
        "ksmserver",
        "krunner",
        "nautilus",
        "pipewire",
        "wireplumber",
    }
)
PROTECTED_PREFIXES = ("kwin_", "dbus-", "gsd-", "xdg-", "at-spi")
SYSTEM_FOLDERS = ("/usr/libexec/", "/usr/lib/systemd/", "/usr/lib64/systemd/")
SCREENSAVERS = (
    DBusAddress("/org/gnome/ScreenSaver", "org.gnome.ScreenSaver", "org.gnome.ScreenSaver"),
    DBusAddress("/org/freedesktop/ScreenSaver", "org.freedesktop.ScreenSaver", "org.freedesktop.ScreenSaver"),
)
FILE_MANAGER = DBusAddress(
    "/org/freedesktop/FileManager1", "org.freedesktop.FileManager1", "org.freedesktop.FileManager1"
)
FILE_MANAGERS = frozenset(
    {"nautilus", "org.gnome.nautilus", "dolphin", "org.kde.dolphin", "nemo", "thunar", "caja", "pcmanfm-qt"}
)
CLOCKS = {"org.gnome.clocks": ("gnome-clocks", "org.gnome.clocks"), "org.kde.kclock": ("kclock", "org.kde.kclock")}

# // types


@dataclass
class Warned:
    close: bool = False
    bring_back: bool = False


# // state

log = logging.getLogger(__name__)
warned = Warned()

# // functions


def _warn() -> None:
    if warned.close:
        return

    warned.close = True
    log.warning("force: couldnt close an app")


def _is_protected(pid: int) -> bool:
    try:
        owner = os.stat(f"/proc/{pid}").st_uid
        exe = os.readlink(f"/proc/{pid}/exe")
    except OSError:
        return True

    name = Path(exe).name.lower()
    system = name in PROTECTED_NAMES or name.startswith(PROTECTED_PREFIXES) or exe.startswith(SYSTEM_FOLDERS)

    return pid == os.getpid() or owner != os.getuid() or system


def _stop(pid: int) -> int | None:
    try:
        process = os.pidfd_open(pid)
    except OSError:
        return None

    try:
        signal.pidfd_send_signal(process, signal.SIGTERM)
    except OSError:
        os.close(process)

        return None

    return process


def _kill(process: int) -> None:
    exited = select.select([process], [], [], 0)[0]
    if not exited:
        try:
            signal.pidfd_send_signal(process, signal.SIGKILL)
        except ProcessLookupError:
            pass

    os.close(process)


def _asked(message: Message) -> bool:
    try:
        with open_dbus_connection(bus="SESSION") as connection:
            reply = connection.send_and_get_reply(message, timeout=5)
    except (OSError, ValueError, KeyError, RuntimeError):
        return False

    return reply.header.message_type == MessageType.method_return


def _windows_of(exes: frozenset[str]) -> list[int]:
    return [handle for handle, window in watch.open_windows() if window.exe in exes]


def _front_when_shown(exes: frozenset[str], earlier: list[int]) -> None:
    give_up_at = time.monotonic() + 5
    while time.monotonic() < give_up_at:
        opened = [handle for handle in _windows_of(exes) if handle not in earlier]
        if opened:
            for delay in (0.5, 1.0):
                time.sleep(delay)
                activate(opened[0])

            return

        time.sleep(0.2)

    if earlier:
        activate(earlier[0])


def _open_dm(window: int, channel: str) -> None:
    if not press_link(channel) or not activate(window):
        log.warning("force: couldnt open the dm")


def _show_items(path: str) -> None:
    earlier = _windows_of(FILE_MANAGERS)
    if not _asked(new_method_call(FILE_MANAGER, "ShowItems", "ass", ([Path(path).as_uri()], ""))):
        log.warning("force: couldnt show the file")

        return

    _front_when_shown(FILE_MANAGERS, earlier)


def _clock_command() -> tuple[list[str], frozenset[str]] | None:
    data_home = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    data_dirs = (os.environ.get("XDG_DATA_DIRS") or "/usr/local/share:/usr/share").split(":")
    data_folders = [data_home, *map(Path, data_dirs)]
    first = "org.kde.kclock" if "KDE" in CURRENT_DESKTOPS else "org.gnome.clocks"
    for app_id, exes in sorted(CLOCKS.items(), key=lambda clock: clock[0] != first):
        desktop_file = next(
            (found for folder in data_folders if (found := folder / "applications" / f"{app_id}.desktop").is_file()),
            None,
        )
        if desktop_file is None:
            continue

        entries = ConfigParser(interpolation=None, strict=False)
        try:
            entries.read(desktop_file, encoding="utf-8")
        except (OSError, Error):
            continue

        section = "Desktop Action Alarms" if entries.has_section("Desktop Action Alarms") else "Desktop Entry"
        command = entries.get(section, "Exec", fallback="")
        try:
            parts = [part for part in shlex.split(command) if not part.startswith("%")]
        except ValueError:
            continue

        if parts:
            return parts, frozenset(exes)

    return None


def _start_clock(command: list[str], exes: frozenset[str]) -> None:
    earlier = _windows_of(exes)
    try:
        process = subprocess.Popen(
            command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True
        )
    except OSError:
        log.warning("force: couldnt open the clock")

        return

    _front_when_shown(exes, earlier)
    process.wait()


def _lock() -> None:
    if any(_asked(new_method_call(screensaver, "Lock")) for screensaver in SCREENSAVERS):
        return

    try:
        subprocess.run(["loginctl", "lock-session"], capture_output=True, timeout=5, check=True)
    except (OSError, subprocess.SubprocessError):
        log.warning("force: couldnt lock the screen")


def _bring_up(handles: list[int]) -> None:
    for handle in handles:
        if not activate(handle) and not warned.bring_back:
            warned.bring_back = True
            log.warning("force: couldnt bring back a window")


# // api


def capture(handle: int) -> Snapshot | None:
    screen = QGuiApplication.primaryScreen()
    rect = window_rect(handle)
    if screen is None or rect is None or is_minimized(handle):
        return None

    left, top, right, bottom = rect
    width, height = right - left, bottom - top
    if width <= 0 or height <= 0 or width * height > 32_000_000:
        return None

    image = screen.grabWindow(handle).toImage() if WINDOWS_FROM == "x11" else window_image(handle)
    if image is None or image.isNull():
        return None

    if (image.width(), image.height()) != (width, height):
        image = image.scaled(width, height)

    return Snapshot(image, rect)


def terminate(pid: int) -> bool:
    if _is_protected(pid):
        return False

    process = _stop(pid)
    if process is None:
        _warn()

        return False

    QTimer.singleShot(2000, lambda: _kill(process))

    return True


def ask_to_close(handle: int) -> None:
    if ask_window_to_close(handle):
        return

    pid = app_process_id(handle)
    process = _stop(pid) if pid is not None and not _is_protected(pid) else None
    if process is not None:
        os.close(process)


def pause_playing() -> None:
    try:
        with open_dbus_connection(bus="SESSION") as connection:
            names = connection.send_and_get_reply(message_bus.ListNames(), timeout=1).body[0]
            for name in names:
                if not name.startswith("org.mpris.MediaPlayer2."):
                    continue

                player = DBusAddress("/org/mpris/MediaPlayer2", name, "org.mpris.MediaPlayer2.Player")
                status = connection.send_and_get_reply(Properties(player).get("PlaybackStatus"), timeout=1)
                if status.header.message_type == MessageType.method_return and status.body[0][1] == "Playing":
                    connection.send_and_get_reply(new_method_call(player, "Pause"), timeout=1)
    except (OSError, ValueError, KeyError, RuntimeError):
        log.warning("force: couldnt pause the media")


def open_channel(window: int, channel: str) -> bool:
    if window == DISCORD_HIDDEN or app_process_id(window) is None:
        return False

    threading.Thread(target=_open_dm, args=(window, channel), daemon=True).start()

    return True


def reveal(path: str) -> bool:
    threading.Thread(target=_show_items, args=(path,), daemon=True).start()

    return True


def open_clock() -> bool:
    found = _clock_command()
    if found is None:
        log.warning("force: couldnt open the clock")

        return False

    threading.Thread(target=_start_clock, args=found, daemon=True).start()

    return True


def lock_screen() -> bool:
    threading.Thread(target=_lock, daemon=True).start()

    return True


def is_shown(handle: int) -> bool:
    return not is_minimized(handle)


def restore(handles: list[int]) -> bool:
    minimized = [handle for handle in handles if is_minimized(handle)]
    if minimized:
        threading.Thread(target=_bring_up, args=(minimized,), daemon=True).start()

    return bool(minimized)
