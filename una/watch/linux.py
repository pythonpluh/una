# // stdlib
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree
from datetime import datetime
from enum import IntEnum
from pathlib import Path
import subprocess
import threading
import tempfile
import logging
import ntpath
import shutil
import select
import socket
import struct
import ctypes
import array
import json
import math
import stat
import time
import os
import re

# // packages
from jeepney import DBusAddress, HeaderFields, Message, MessageType, new_method_call
from PySide6.QtDBus import QDBus, QDBusConnection, QDBusMessage
from jeepney.io.blocking import DBusConnection, open_dbus_connection
from PySide6.QtCore import QByteArray, QCoreApplication, QObject, Slot
from PySide6.QtGui import QImage

# // modules
from .seen import DISCORD_EXES, STOP_STREAMING, Control, ControlType, Playing, Window, is_secret
from . import atspi

# // constants
CURRENT_DESKTOPS = os.environ.get("XDG_CURRENT_DESKTOP", "").upper().split(":")
WAYLAND = "WAYLAND_DISPLAY" in os.environ
GNOME = "GNOME" in CURRENT_DESKTOPS
WINDOWS_FROM = (
    "kwin"
    if WAYLAND and "KDE" in CURRENT_DESKTOPS
    else "gnome"
    if WAYLAND and GNOME
    else "x11"
    if not WAYLAND and "DISPLAY" in os.environ
    else "processes"
)
DATA_FOLDER = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
GNOME_EXTENSION = "una@pythonpluh.github.io"
TRAY_EXTENSION = "appindicatorsupport@rgcjonas.gmail.com"
EXTENSION_FOLDERS = (DATA_FOLDER / "gnome-shell" / "extensions", Path("/usr/share/gnome-shell/extensions"))
FLATPAK_DISCORDS = (
    "com.discordapp.Discord",
    "com.discordapp.DiscordCanary",
    "dev.vencord.Vesktop",
    "io.github.equicord.equibop",
    "io.github.spacingbat3.webcord",
    "app.legcord.Legcord",
)
FLATPAK_FOLDERS = (DATA_FOLDER / "flatpak" / "app", Path("/var/lib/flatpak/app"))
NATIVE_DISCORDS = ("discord", "discord-ptb", "discord-canary", "vesktop", "equibop", "legcord", "armcord", "webcord")
DISCORD_HIDDEN = -1
DISCORD_TREE_SIZE = 8000
DISCORD_WAKE_TIME = 1.2
A11Y_RETRY_INTERVAL = 10.0
BATCH_SIZE = 400
UNA_SHELL = "una.Shell"
UNA_SHELL_PATH = "/una/Shell"
SHELL_EXTENSIONS = DBusAddress(
    "/org/gnome/Shell/Extensions", "org.gnome.Shell.Extensions", "org.gnome.Shell.Extensions"
)
NOTIFICATIONS = DBusAddress(
    "/org/freedesktop/Notifications", "org.freedesktop.Notifications", "org.freedesktop.Notifications"
)
KWIN_SCREENSHOT = DBusAddress("/org/kde/KWin/ScreenShot2", "org.kde.KWin.ScreenShot2", "org.kde.KWin.ScreenShot2")
A11Y_BUS = DBusAddress("/org/a11y/bus", "org.a11y.Bus", "org.a11y.Bus")
A11Y_STATUS = DBusAddress("/org/a11y/bus", "org.a11y.Bus", "org.freedesktop.DBus.Properties")
A11Y_REGISTRY = DBusAddress("/org/a11y/atspi/accessible/root", "org.a11y.atspi.Registry", "org.a11y.atspi.Accessible")
A11Y_DRIVER = DBusAddress("/org/freedesktop/DBus", "org.freedesktop.DBus", "org.freedesktop.DBus")
LOGIN_MANAGER = DBusAddress("/org/freedesktop/login1", "org.freedesktop.login1", "org.freedesktop.login1.Manager")
ACCESSIBLE = "org.a11y.atspi.Accessible"
HYPERLINK = "org.a11y.atspi.Hyperlink"
ACTION = "org.a11y.atspi.Action"
PROPERTIES = "org.freedesktop.DBus.Properties"
A11Y_NULL = "/org/a11y/atspi/null"
NODE_CALLS = (
    ("GetAttributes", ACCESSIBLE, None, ()),
    ("GetRole", ACCESSIBLE, None, ()),
    ("GetState", ACCESSIBLE, None, ()),
    ("Get", PROPERTIES, "ss", (ACCESSIBLE, "Name")),
    ("GetChildren", ACCESSIBLE, None, ()),
)
EXTENSION_ACTIVE = 1
RELOGIN_NOTICE = "Log out and back in once to finish setting up Una."
DISCORD_NOTICE = "Restart Discord so Una can see it."
CLIP_LIFETIME = 20 * 60
REFRESH_INTERVAL = 0.25
DRAWING_RECHECK_INTERVAL = 3.0
WINE_LOADERS = frozenset({"wine", "wine64", "wine-preloader", "wine64-preloader"})
APP_UNIT = re.compile(r"app-.+\.(?:scope|service)")
FLATPAK_UNIT = re.compile(r"app-flatpak-(.+)-\d+\.scope")
DRAWING_LIBRARIES = (b"libwayland-client", b"libxcb.so", b"libX11.so")
VIDEO_PLAYERS = ("vlc", "mpv", "celluloid", "totem", "showtime", "haruna", "smplayer", "kodi", "jellyfin", "plex")
IDLE_NOTICE_TIME = 1
WAYLAND_SYNC = 0
WAYLAND_GET_REGISTRY = 1
WAYLAND_BIND = 0
WAYLAND_ERROR = 0
WAYLAND_GLOBAL = 0
GET_IDLE_NOTIFICATION = 1
GET_INPUT_IDLE_NOTIFICATION = 2
IDLED = 0
DATA_CONTROLS = ("ext_data_control_manager_v1", "zwlr_data_control_manager_v1")
GET_DATA_DEVICE = 1
DATA_OFFER = 0
SELECTION = 1
OFFERED = 0
RECEIVE = 0
TEXT_TYPES = ("text/plain;charset=utf-8", "UTF8_STRING", "text/plain")
PASSWORD_HINT = "x-kde-passwordManagerHint"
KWIN_PLUGIN = "una-watch"
KWIN_CLOSE_PLUGIN = "una-close"
KWIN_ACTIVATE_PLUGIN = "una-activate"
KWIN_SCRIPT = """
function send(gone) {
    const active = workspace.activeWindow;
    const stacking = workspace.stackingOrder;
    const windows = [];
    for (let index = stacking.length - 1; index >= 0; index--) {
        const window = stacking[index];
        if (window === gone || !window.normalWindow || window.skipTaskbar) {
            continue;
        }

        const frame = window.frameGeometry;
        windows.push({
            id: String(window.internalId),
            pid: window.pid,
            title: window.caption,
            minimized: window.minimized,
            fullscreen: window.fullScreen,
            rect: [frame.x, frame.y, frame.x + frame.width, frame.y + frame.height],
            app_class: String(window.resourceClass),
        });
    }

    const area = workspace.virtualScreenGeometry;
    const shown = {
        active: active && active !== gone ? String(active.internalId) : "",
        windows: windows,
        width: area ? area.x + area.width : 0,
    };
    callDBus(service, "/una/watch", "una.Watch", "set_windows", JSON.stringify(shown));
}

function follow(window) {
    const changes = [
        "captionChanged",
        "minimizedChanged",
        "fullScreenChanged",
        "interactiveMoveResizeFinished",
        "outputChanged",
    ];
    for (const change of changes) {
        if (window[change]) {
            window[change].connect(function () { send(null); });
        }
    }
}

const opened = workspace.windowList();
for (let index = 0; index < opened.length; index++) {
    follow(opened[index]);
}

workspace.windowAdded.connect(function (window) { follow(window); send(null); });
workspace.windowRemoved.connect(function (window) { send(window); });
workspace.windowActivated.connect(function () { send(null); });
if (workspace.stackingOrderChanged) {
    workspace.stackingOrderChanged.connect(function () { send(null); });
}

if (workspace.virtualScreenGeometryChanged) {
    workspace.virtualScreenGeometryChanged.connect(function () { send(null); });
}

send(null);
"""
KWIN_CLOSE_SCRIPT = """
const windows = workspace.windowList();
for (let index = 0; index < windows.length; index++) {
    if (String(windows[index].internalId) === id) {
        windows[index].closeWindow();
    }
}
"""
KWIN_ACTIVATE_SCRIPT = """
const windows = workspace.windowList();
for (let index = 0; index < windows.length; index++) {
    if (String(windows[index].internalId) === id) {
        windows[index].minimized = false;
        workspace.activeWindow = windows[index];
    }
}
"""

# // types


@dataclass(frozen=True)
class Shown:
    handle: int
    pid: int | None
    window: Window | None
    rect: tuple[int, int, int, int] | None = None
    minimized: bool = False
    fullscreen: bool = False
    window_id: str = ""


@dataclass(frozen=True)
class Node:
    role: int
    name: str
    attributes: dict[str, str]
    states: list[int]
    children: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Desktop:
    windows: dict[int, Shown] = field(default_factory=dict)
    active: int | None = None
    stacked: bool = True
    logical_width: int = 0
    read_at: float = -math.inf


@dataclass
class LastRead:
    desktop: Desktop = field(default_factory=Desktop)
    idle_time: float = 0.0
    idle_read_at: float = -math.inf
    locked: bool = False
    locked_read_at: float = -math.inf
    session_path: str | None = None


@dataclass
class LastClip:
    text: str | None = None
    clip: str | None = None
    clip_at: float = 0.0


@dataclass(frozen=True)
class Drawing:
    draws: bool
    checked_at: float


@dataclass
class Kwin:
    lock: threading.Lock = field(default_factory=threading.Lock)
    started: bool = False
    feed: "KwinFeed | None" = None


@dataclass
class A11y:
    lock: threading.Lock = field(default_factory=threading.Lock)
    connection: DBusConnection | None = None
    tried_at: float = -math.inf
    woken: set[str] = field(default_factory=set)
    panels: tuple[str, str] | None = None
    links: dict[str, tuple[str, str]] = field(default_factory=dict)


@dataclass
class LastDiscord:
    window: int = 0
    page: Control | None = None


@dataclass
class Access:
    extensions_asked: bool = False
    discord_asked: bool = False
    relogin: bool = False


@dataclass
class X11:
    lock: threading.RLock = field(default_factory=threading.RLock)
    started: bool = False
    connection: int | None = None
    root: int = 0
    requestor: int = 0
    atoms: dict[str, int] = field(default_factory=dict)


@dataclass
class WaylandIdle:
    started: bool = False
    connection: socket.socket | None = None
    received: bytearray = field(default_factory=bytearray)
    idle_since: float | None = None


class WaylandObject(IntEnum):
    DISPLAY = 1
    REGISTRY = 2
    GLOBALS_LISTED = 3
    SEAT = 4
    IDLE_NOTIFIER = 5
    IDLE_NOTIFICATION = 6


class ClipObject(IntEnum):
    SEAT = 4
    MANAGER = 5
    DEVICE = 6
    OFFERS_LISTED = 7


class Cookie(ctypes.Structure):
    _fields_ = [("sequence", ctypes.c_uint)]


class AtomReply(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("pad", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("length", ctypes.c_uint32),
        ("atom", ctypes.c_uint32),
    ]


class PropertyReply(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("format", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("length", ctypes.c_uint32),
        ("type", ctypes.c_uint32),
        ("bytes_after", ctypes.c_uint32),
        ("value_length", ctypes.c_uint32),
        ("pad", ctypes.c_uint8 * 12),
    ]


class GeometryReply(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("depth", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("length", ctypes.c_uint32),
        ("root", ctypes.c_uint32),
        ("x", ctypes.c_int16),
        ("y", ctypes.c_int16),
        ("width", ctypes.c_uint16),
        ("height", ctypes.c_uint16),
        ("border_width", ctypes.c_uint16),
        ("pad", ctypes.c_uint8 * 2),
    ]


class TranslateReply(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("same_screen", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("length", ctypes.c_uint32),
        ("child", ctypes.c_uint32),
        ("x", ctypes.c_int16),
        ("y", ctypes.c_int16),
    ]


class OwnerReply(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("pad", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("length", ctypes.c_uint32),
        ("owner", ctypes.c_uint32),
    ]


class IdleReply(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("state", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("length", ctypes.c_uint32),
        ("saver_window", ctypes.c_uint32),
        ("ms_until_server", ctypes.c_uint32),
        ("ms_since_user_input", ctypes.c_uint32),
        ("event_mask", ctypes.c_uint32),
        ("kind", ctypes.c_uint8),
        ("pad", ctypes.c_uint8 * 7),
    ]


class SelectionNotify(ctypes.Structure):
    _fields_ = [
        ("response_type", ctypes.c_uint8),
        ("pad", ctypes.c_uint8),
        ("sequence", ctypes.c_uint16),
        ("time", ctypes.c_uint32),
        ("requestor", ctypes.c_uint32),
        ("selection", ctypes.c_uint32),
        ("target", ctypes.c_uint32),
        ("property", ctypes.c_uint32),
    ]


class Screen(ctypes.Structure):
    _fields_ = [("root", ctypes.c_uint32)]


class ScreenIterator(ctypes.Structure):
    _fields_ = [("data", ctypes.POINTER(Screen)), ("rem", ctypes.c_int), ("index", ctypes.c_int)]


class KwinFeed(QObject):
    def __init__(self) -> None:
        super().__init__()

    @Slot(str)
    def set_windows(self, snapshot: str) -> None:
        desktop = _snapshot_desktop(snapshot)
        if desktop is not None:
            last_read.desktop = desktop

    @Slot()
    def stop(self) -> None:
        _call("org.kde.KWin", "/Scripting", "org.kde.kwin.Scripting", "unloadScript", KWIN_PLUGIN)


# // state

log = logging.getLogger(__name__)
warned_readers: set[str] = set()
last_read = LastRead()
last_clip = LastClip()
last_discord = LastDiscord()
file_paths: dict[str, str] = {}
kwin = Kwin()
a11y = A11y()
access = Access()
window_ids: dict[str, int] = {}
x11 = X11()
wayland_idle = WaylandIdle()
drawing_processes: dict[tuple[int, int], Drawing] = {}
drawing_lock = threading.Lock()

libc = ctypes.CDLL(None)
libc.free.argtypes = [ctypes.c_void_p]

try:
    xcb = ctypes.CDLL("libxcb.so.1")
except OSError:
    xcb = None

try:
    screensaver = ctypes.CDLL("libxcb-screensaver.so.0")
except OSError:
    screensaver = None

if xcb is not None:
    error_pointer = ctypes.POINTER(ctypes.c_void_p)
    xcb.xcb_connect.argtypes = [ctypes.c_char_p, ctypes.POINTER(ctypes.c_int)]
    xcb.xcb_connect.restype = ctypes.c_void_p
    xcb.xcb_connection_has_error.argtypes = [ctypes.c_void_p]
    xcb.xcb_get_setup.argtypes = [ctypes.c_void_p]
    xcb.xcb_get_setup.restype = ctypes.c_void_p
    xcb.xcb_setup_roots_iterator.argtypes = [ctypes.c_void_p]
    xcb.xcb_setup_roots_iterator.restype = ScreenIterator
    xcb.xcb_generate_id.argtypes = [ctypes.c_void_p]
    xcb.xcb_generate_id.restype = ctypes.c_uint32
    xcb.xcb_flush.argtypes = [ctypes.c_void_p]
    xcb.xcb_intern_atom.argtypes = [ctypes.c_void_p, ctypes.c_uint8, ctypes.c_uint16, ctypes.c_char_p]
    xcb.xcb_intern_atom.restype = Cookie
    xcb.xcb_intern_atom_reply.argtypes = [ctypes.c_void_p, Cookie, error_pointer]
    xcb.xcb_intern_atom_reply.restype = ctypes.POINTER(AtomReply)
    xcb.xcb_get_property.argtypes = [
        ctypes.c_void_p,
        ctypes.c_uint8,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_uint32,
    ]
    xcb.xcb_get_property.restype = Cookie
    xcb.xcb_get_property_reply.argtypes = [ctypes.c_void_p, Cookie, error_pointer]
    xcb.xcb_get_property_reply.restype = ctypes.POINTER(PropertyReply)
    xcb.xcb_get_property_value.argtypes = [ctypes.POINTER(PropertyReply)]
    xcb.xcb_get_property_value.restype = ctypes.c_void_p
    xcb.xcb_get_property_value_length.argtypes = [ctypes.POINTER(PropertyReply)]
    xcb.xcb_get_geometry.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    xcb.xcb_get_geometry.restype = Cookie
    xcb.xcb_get_geometry_reply.argtypes = [ctypes.c_void_p, Cookie, error_pointer]
    xcb.xcb_get_geometry_reply.restype = ctypes.POINTER(GeometryReply)
    xcb.xcb_translate_coordinates.argtypes = [
        ctypes.c_void_p,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_int16,
        ctypes.c_int16,
    ]
    xcb.xcb_translate_coordinates.restype = Cookie
    xcb.xcb_translate_coordinates_reply.argtypes = [ctypes.c_void_p, Cookie, error_pointer]
    xcb.xcb_translate_coordinates_reply.restype = ctypes.POINTER(TranslateReply)
    xcb.xcb_get_selection_owner.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    xcb.xcb_get_selection_owner.restype = Cookie
    xcb.xcb_get_selection_owner_reply.argtypes = [ctypes.c_void_p, Cookie, error_pointer]
    xcb.xcb_get_selection_owner_reply.restype = ctypes.POINTER(OwnerReply)
    xcb.xcb_create_window.argtypes = [
        ctypes.c_void_p,
        ctypes.c_uint8,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_int16,
        ctypes.c_int16,
        ctypes.c_uint16,
        ctypes.c_uint16,
        ctypes.c_uint16,
        ctypes.c_uint16,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_void_p,
    ]
    xcb.xcb_create_window.restype = Cookie
    xcb.xcb_convert_selection.argtypes = [
        ctypes.c_void_p,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_uint32,
        ctypes.c_uint32,
    ]
    xcb.xcb_convert_selection.restype = Cookie
    xcb.xcb_send_event.argtypes = [ctypes.c_void_p, ctypes.c_uint8, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_char_p]
    xcb.xcb_send_event.restype = Cookie
    xcb.xcb_poll_for_event.argtypes = [ctypes.c_void_p]
    xcb.xcb_poll_for_event.restype = ctypes.POINTER(SelectionNotify)

if screensaver is not None:
    screensaver.xcb_screensaver_query_info.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
    screensaver.xcb_screensaver_query_info.restype = Cookie
    screensaver.xcb_screensaver_query_info_reply.argtypes = [
        ctypes.c_void_p,
        Cookie,
        ctypes.POINTER(ctypes.c_void_p),
    ]
    screensaver.xcb_screensaver_query_info_reply.restype = ctypes.POINTER(IdleReply)

# // functions


def _warn(reader: str) -> None:
    if reader in warned_readers:
        return

    warned_readers.add(reader)
    log.warning("watch: couldnt read the %s", reader)


def _call(service: str, path: str, interface: str, method: str, *arguments: object, timeout: int = 500) -> list | None:
    message = QDBusMessage.createMethodCall(service, path, interface, method)
    message.setArguments(list(arguments))
    reply = QDBusConnection.sessionBus().call(message, QDBus.CallMode.Block, timeout)
    if reply.type() != QDBusMessage.MessageType.ReplyMessage:
        return None

    return reply.arguments()


def _owned(pid: int) -> bool:
    try:
        return os.stat(f"/proc/{pid}").st_uid == os.getuid()
    except OSError:
        return False


def _named(pid: int, app_class: str, title: str) -> Window | None:
    proc = Path(f"/proc/{pid}")
    try:
        exe = os.readlink(proc / "exe").removesuffix(" (deleted)") if _owned(pid) else ""
        command = (proc / "cmdline").read_bytes().split(b"\0")[0].decode(errors="replace") if exe else ""
        cgroup = (proc / "cgroup").read_text() if exe else ""
    except OSError:
        exe = command = cgroup = ""

    flatpak = FLATPAK_UNIT.fullmatch(cgroup.strip().rpartition("/")[2])
    if Path(exe).name in WINE_LOADERS and command:
        return Window(exe=ntpath.basename(command).lower(), folder=ntpath.dirname(command).lower(), title=title)

    if flatpak is not None and exe.startswith(("/app/", "/usr/")):
        return Window(exe=flatpak.group(1).lower(), folder=str(Path(exe).parent).lower(), title=title)

    if exe:
        return Window(exe=Path(exe).name.lower(), folder=str(Path(exe).parent).lower(), title=title)

    if app_class:
        return Window(exe=app_class.lower(), folder="", title=title)

    return None


def _draws(pid: int, started_at: int, known: dict[tuple[int, int], Drawing]) -> bool:
    drawing = drawing_processes.get((pid, started_at))
    if drawing is None or not drawing.draws and time.monotonic() - drawing.checked_at > DRAWING_RECHECK_INTERVAL:
        try:
            maps = Path(f"/proc/{pid}/maps").read_bytes()
        except OSError:
            return False

        drawing = Drawing(draws=any(library in maps for library in DRAWING_LIBRARIES), checked_at=time.monotonic())

    known[pid, started_at] = drawing

    return drawing.draws


def _process_windows() -> dict[int, Shown]:
    found: list[tuple[int, int, str, Window]] = []
    known: dict[tuple[int, int], Drawing] = {}
    with drawing_lock:
        for entry in os.scandir("/proc"):
            if not entry.name.isdigit() or int(entry.name) == os.getpid() or not _owned(int(entry.name)):
                continue

            pid = int(entry.name)
            try:
                unit = Path(f"/proc/{pid}/cgroup").read_text().strip().rpartition("/")[2]
                started_at = int(Path(f"/proc/{pid}/stat").read_text().rpartition(")")[2].split()[19])
            except OSError:
                continue

            window = _named(pid, "", "") if APP_UNIT.fullmatch(unit) else None
            if window is not None and _draws(pid, started_at, known) and not window.folder.startswith("c:\\windows\\"):
                found.append((started_at, pid, unit, window))

        drawing_processes.clear()
        drawing_processes.update(known)

    found.sort()
    apps: dict[tuple[str, str], Shown] = {}
    for _, pid, unit, window in found:
        apps.setdefault((unit, window.exe), Shown(handle=pid, pid=pid, window=window))

    return {shown.handle: shown for shown in reversed(apps.values())}


def _x11() -> int | None:
    with x11.lock:
        if x11.started or xcb is None or "DISPLAY" not in os.environ:
            return x11.connection

        x11.started = True
        connection = xcb.xcb_connect(None, None)
        if not connection or xcb.xcb_connection_has_error(connection):
            _warn("x11 windows")

            return None

        x11.root = xcb.xcb_setup_roots_iterator(xcb.xcb_get_setup(connection)).data.contents.root
        x11.connection = connection

    return connection


def _ask(request, answer, *arguments):
    error = ctypes.c_void_p()
    with x11.lock:
        reply = answer(x11.connection, request(x11.connection, *arguments), ctypes.byref(error))

    libc.free(error.value)
    if not reply:
        return None

    found = type(reply.contents).from_buffer_copy(reply.contents)
    libc.free(reply)

    return found


def _atom(name: str) -> int:
    with x11.lock:
        known = x11.atoms.get(name)
        if known is not None or xcb is None:
            return known or 0

        encoded = name.encode()
        reply = _ask(xcb.xcb_intern_atom, xcb.xcb_intern_atom_reply, 0, len(encoded), encoded)
        x11.atoms[name] = reply.atom if reply is not None else 0

        return x11.atoms[name]


def _property(window: int, name: str, delete: bool = False) -> tuple[int, bytes]:
    if xcb is None:
        return 0, b""

    error = ctypes.c_void_p()
    with x11.lock:
        cookie = xcb.xcb_get_property(x11.connection, delete, window, _atom(name), 0, 0, 1 << 20)
        reply = xcb.xcb_get_property_reply(x11.connection, cookie, ctypes.byref(error))

    libc.free(error.value)
    if not reply:
        return 0, b""

    value_type = reply.contents.type
    value = ctypes.string_at(xcb.xcb_get_property_value(reply), xcb.xcb_get_property_value_length(reply))
    libc.free(reply)

    return value_type, value


def _numbers(window: int, name: str) -> list[int]:
    value = _property(window, name)[1]

    return list(array.array("I", value[: len(value) // 4 * 4]))


def _text(window: int, name: str) -> str:
    return _property(window, name)[1].decode(errors="replace")


def _x11_rect(window: int) -> tuple[int, int, int, int] | None:
    if xcb is None:
        return None

    corner = _ask(xcb.xcb_translate_coordinates, xcb.xcb_translate_coordinates_reply, window, x11.root, 0, 0)
    size = _ask(xcb.xcb_get_geometry, xcb.xcb_get_geometry_reply, window)
    if corner is None or size is None:
        return None

    return corner.x, corner.y, corner.x + size.width, corner.y + size.height


def _x11_windows() -> Desktop:
    if _x11() is None:
        return Desktop(read_at=time.monotonic())

    normal = _atom("_NET_WM_WINDOW_TYPE_NORMAL")
    windows: dict[int, Shown] = {}
    stacking = _numbers(x11.root, "_NET_CLIENT_LIST_STACKING") or _numbers(x11.root, "_NET_CLIENT_LIST")
    for handle in reversed(stacking):
        types = _numbers(handle, "_NET_WM_WINDOW_TYPE")
        states = _numbers(handle, "_NET_WM_STATE")
        owned = _numbers(handle, "WM_TRANSIENT_FOR")
        if (types and normal not in types) or _atom("_NET_WM_STATE_SKIP_TASKBAR") in states or owned:
            continue

        title = _text(handle, "_NET_WM_NAME") or _text(handle, "WM_NAME")
        pids = _numbers(handle, "_NET_WM_PID")
        pid = pids[0] if pids else None
        if not title or pid == os.getpid():
            continue

        app_class = _text(handle, "WM_CLASS").split("\0")
        windows[handle] = Shown(
            handle=handle,
            pid=pid,
            window=_named(pid or 0, app_class[1] if len(app_class) > 1 else "", title),
            rect=_x11_rect(handle),
            minimized=_atom("_NET_WM_STATE_HIDDEN") in states,
            fullscreen=_atom("_NET_WM_STATE_FULLSCREEN") in states,
        )

    active = _numbers(x11.root, "_NET_ACTIVE_WINDOW")

    return Desktop(windows=windows, active=active[0] if active else None, read_at=time.monotonic())


def _clipboard_text() -> str | None:
    if _x11() is None or xcb is None:
        return None

    with x11.lock:
        if not x11.requestor:
            x11.requestor = xcb.xcb_generate_id(x11.connection)
            xcb.xcb_create_window(x11.connection, 0, x11.requestor, x11.root, 0, 0, 1, 1, 0, 2, 0, 0, None)

    clipboard = _atom("CLIPBOARD")
    owner = _ask(xcb.xcb_get_selection_owner, xcb.xcb_get_selection_owner_reply, clipboard)
    if owner is None or not owner.owner:
        return ""

    targets = _converted(clipboard, "TARGETS")
    if targets is None:
        return None

    hint = _atom("x-kde-passwordManagerHint")
    if hint and hint in array.array("I", targets[1][: len(targets[1]) // 4 * 4]):
        return ""

    text = _converted(clipboard, "UTF8_STRING")
    if text is None or text[0] == _atom("INCR"):
        return ""

    return text[1].decode(errors="replace").split("\0")[0].strip()


def _converted(selection: int, target: str) -> tuple[int, bytes] | None:
    if xcb is None:
        return None

    destination = _atom("UNA_CLIPBOARD")
    with x11.lock:
        xcb.xcb_convert_selection(x11.connection, x11.requestor, selection, _atom(target), destination, 0)
        xcb.xcb_flush(x11.connection)

    give_up_at = time.monotonic() + 0.3
    while time.monotonic() < give_up_at:
        with x11.lock:
            event = xcb.xcb_poll_for_event(x11.connection)

        if not event:
            time.sleep(0.01)

            continue

        notify = event.contents.response_type & 0x7F == 31 and event.contents.requestor == x11.requestor
        converted = notify and event.contents.property != 0
        libc.free(event)
        if notify:
            return _property(x11.requestor, "UNA_CLIPBOARD", delete=True) if converted else (0, b"")

    return None


def _x11_message(handle: int, name: str, *data: int) -> None:
    if _x11() is None or xcb is None:
        return

    message = struct.pack("=BBHII5I", 33, 32, 0, handle, _atom(name), *(*data, 0, 0, 0, 0, 0)[:5])
    with x11.lock:
        xcb.xcb_send_event(x11.connection, 0, x11.root, 0x180000, message)
        xcb.xcb_flush(x11.connection)


def _x11_idle_time() -> float | None:
    if _x11() is None or screensaver is None:
        return None

    reply = _ask(screensaver.xcb_screensaver_query_info, screensaver.xcb_screensaver_query_info_reply, x11.root)

    return reply.ms_since_user_input / 1000 if reply is not None else None


def _kwin_load(plugin: str, script: str) -> bool:
    path = Path(os.environ.get("XDG_RUNTIME_DIR") or tempfile.gettempdir()) / f"{plugin}.js"
    try:
        path.write_text(script, encoding="utf-8")
    except OSError:
        return False

    _call("org.kde.KWin", "/Scripting", "org.kde.kwin.Scripting", "unloadScript", plugin)
    loaded = _call("org.kde.KWin", "/Scripting", "org.kde.kwin.Scripting", "loadScript", str(path), plugin)
    script_id = loaded[0] if loaded else -1
    if not isinstance(script_id, int) or script_id < 0:
        return False

    return _call("org.kde.KWin", f"/Scripting/Script{script_id}", "org.kde.kwin.Script", "run") is not None


def _kwin_windows() -> Desktop | None:
    with kwin.lock:
        if kwin.started:
            return last_read.desktop if kwin.feed is not None else None

        kwin.started = True
        app = QCoreApplication.instance()
        bus = QDBusConnection.sessionBus()
        if app is None or not bus.isConnected():
            _warn("kwin windows")

            return None

        feed = KwinFeed()
        feed.moveToThread(app.thread())
        exported = bus.registerObject("/una/watch", "una.Watch", feed, QDBusConnection.RegisterOption.ExportAllSlots)
        if not exported or not _kwin_load(
            KWIN_PLUGIN, f"const service = {json.dumps(bus.baseService())};\n{KWIN_SCRIPT}"
        ):
            _warn("kwin windows")

            return None

        app.aboutToQuit.connect(feed.stop)
        kwin.feed = feed

    return last_read.desktop


def _kwin_run(plugin: str, script: str, window_id: str) -> bool:
    if not _kwin_load(plugin, f"const id = {json.dumps(window_id)};\n{script}"):
        return False

    _call("org.kde.KWin", "/Scripting", "org.kde.kwin.Scripting", "unloadScript", plugin)

    return True


def _snapshot_desktop(snapshot: str) -> Desktop | None:
    try:
        found = json.loads(snapshot)
    except ValueError:
        return None

    listed = found.get("windows") if isinstance(found, dict) else None
    if not isinstance(listed, list):
        return None

    windows: dict[int, Shown] = {}
    for item in listed:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            continue

        handle = window_ids.setdefault(item["id"], len(window_ids) + 1)
        pid, title, app_class, rect = (item.get(key) for key in ("pid", "title", "app_class", "rect"))
        pid = pid if isinstance(pid, int) and pid > 0 else None
        title = title if isinstance(title, str) else ""
        app_class = app_class if isinstance(app_class, str) else ""
        if not isinstance(rect, list) or len(rect) != 4 or not all(isinstance(x, int | float) for x in rect):
            rect = None

        if not title or pid == os.getpid():
            continue

        windows[handle] = Shown(
            handle=handle,
            pid=pid,
            window=_named(pid or 0, app_class, title),
            rect=(round(rect[0]), round(rect[1]), round(rect[2]), round(rect[3])) if rect is not None else None,
            minimized=item.get("minimized") is True,
            fullscreen=item.get("fullscreen") is True,
            window_id=item["id"],
        )

    active = found.get("active")
    width = found.get("width")

    return Desktop(
        windows=windows,
        active=window_ids.get(active) if isinstance(active, str) else None,
        logical_width=round(width) if isinstance(width, int | float) else 0,
        read_at=time.monotonic(),
    )


def _gnome_windows() -> Desktop | None:
    found = _call(UNA_SHELL, UNA_SHELL_PATH, UNA_SHELL, "Windows")
    desktop = _snapshot_desktop(found[0]) if found and isinstance(found[0], str) else None
    if desktop is None:
        _warn("gnome windows")

    return desktop


def _desktop() -> Desktop:
    desktop = last_read.desktop
    if WINDOWS_FROM == "kwin":
        return _kwin_windows() or _desktop_from_processes(desktop)

    if time.monotonic() - desktop.read_at < REFRESH_INTERVAL:
        return desktop

    found = _x11_windows() if WINDOWS_FROM == "x11" else _gnome_windows() if WINDOWS_FROM == "gnome" else None
    last_read.desktop = found or Desktop(windows=_process_windows(), stacked=False, read_at=time.monotonic())

    return last_read.desktop


def _desktop_from_processes(desktop: Desktop) -> Desktop:
    if time.monotonic() - desktop.read_at < REFRESH_INTERVAL:
        return desktop

    last_read.desktop = Desktop(windows=_process_windows(), stacked=False, read_at=time.monotonic())

    return last_read.desktop


def _app_windows(minimized: bool = False) -> Iterator[int]:
    for shown in list(_desktop().windows.values()):
        if minimized or not shown.minimized:
            yield shown.handle


def _in_front() -> int | None:
    desktop = _desktop()
    shown = [handle for handle, found in desktop.windows.items() if not found.minimized]
    if desktop.active in shown:
        return desktop.active

    return shown[0] if shown and desktop.stacked else None


def _window(handle: int) -> Window | None:
    shown = last_read.desktop.windows.get(handle) or _desktop().windows.get(handle)

    return shown.window if shown is not None else None


def _front_window(in_front: int | None) -> Window | None:
    window = _window(in_front) if in_front else None
    if in_front and window is None:
        _warn("app in front")

    return window


def _open(bus: str, enable_fds: bool = False) -> DBusConnection | None:
    try:
        return open_dbus_connection(bus=bus, enable_fds=enable_fds)
    except (OSError, ValueError, KeyError, RuntimeError):
        return None


def _ask_bus(connection: DBusConnection, message: Message, timeout: float = 1.0) -> tuple | None:
    try:
        reply = connection.send_and_get_reply(message, timeout=timeout)
    except OSError:
        return None

    return reply.body if reply.header.message_type == MessageType.method_return else None


def _session_call(message: Message) -> tuple | None:
    connection = _open("SESSION")
    if connection is None:
        return None

    with connection:
        return _ask_bus(connection, message)


def _a11y() -> DBusConnection | None:
    if a11y.connection is not None or time.monotonic() - a11y.tried_at < A11Y_RETRY_INTERVAL:
        return a11y.connection

    a11y.tried_at = time.monotonic()
    address = _session_call(new_method_call(A11Y_BUS, "GetAddress"))
    a11y.connection = _open(address[0]) if address and isinstance(address[0], str) and address[0] else None
    if a11y.connection is None:
        _warn("accessibility bus")

    return a11y.connection


def _a11y_lost() -> None:
    if a11y.connection is not None:
        a11y.connection.close()

    a11y.connection = None
    a11y.woken.clear()
    a11y.panels = None


def _batch(connection: DBusConnection, messages: list[Message]) -> list[tuple | None]:
    found: list[tuple | None] = [None] * len(messages)
    for start in range(0, len(messages), BATCH_SIZE):
        waiting: dict[int, int] = {}
        for index in range(start, min(start + BATCH_SIZE, len(messages))):
            serial = next(connection.outgoing_serial)
            connection.send(messages[index], serial=serial)
            waiting[serial] = index

        give_up_at = time.monotonic() + 2
        while waiting:
            if time.monotonic() > give_up_at:
                raise TimeoutError

            reply = connection.receive(timeout=max(give_up_at - time.monotonic(), 0.01))
            if reply.header.message_type not in (MessageType.method_return, MessageType.error):
                continue

            index = waiting.pop(reply.header.fields.get(HeaderFields.reply_serial, 0), None)
            if index is not None and reply.header.message_type == MessageType.method_return:
                found[index] = reply.body

    return found


def _a11y_apps(connection: DBusConnection) -> list[tuple[str, str]]:
    apps = _ask_bus(connection, new_method_call(A11Y_REGISTRY, "GetChildren"))
    listed = apps[0] if apps and isinstance(apps[0], list) else []

    return [(service, path) for service, path in listed if path != A11Y_NULL]


def _discord_app(connection: DBusConnection) -> tuple[str, str] | None:
    apps = _a11y_apps(connection)
    pids = _batch(
        connection,
        [new_method_call(A11Y_DRIVER, "GetConnectionUnixProcessID", "s", (service,)) for service, _ in apps],
    )
    for (service, path), pid in zip(apps, pids, strict=True):
        window = _named(pid[0], "", "") if pid and isinstance(pid[0], int) else None
        if window is not None and window.exe in DISCORD_EXES:
            return service, path

    return None


def _nodes(connection: DBusConnection, top: tuple[str, str]) -> dict[tuple[str, str], Node]:
    nodes: dict[tuple[str, str], Node] = {}
    level = [top]
    while level and len(nodes) < DISCORD_TREE_SIZE:
        level = list(dict.fromkeys(level))[: DISCORD_TREE_SIZE - len(nodes)]
        replies = _batch(
            connection,
            [
                new_method_call(DBusAddress(path, service, interface), method, signature, body)
                for service, path in level
                for method, interface, signature, body in NODE_CALLS
            ],
        )
        next_level: list[tuple[str, str]] = []
        for index, key in enumerate(level):
            attributes, role, states, name, children = replies[index * len(NODE_CALLS) : (index + 1) * len(NODE_CALLS)]
            listed = children[0] if children and isinstance(children[0], list) else []
            node = Node(
                role=role[0] if role and isinstance(role[0], int) else 0,
                name=name[0][1] if name and isinstance(name[0][1], str) else "",
                attributes=attributes[0] if attributes and isinstance(attributes[0], dict) else {},
                states=states[0] if states and isinstance(states[0], list) else [],
                children=tuple((service, path) for service, path in listed if path != A11Y_NULL),
            )
            nodes[key] = node
            next_level += [child for child in node.children if child not in nodes]

        level = next_level

    return nodes


def _controls(connection: DBusConnection, top: tuple[str, str]) -> Control | None:
    nodes = _nodes(connection, top)
    linked = [key for key, node in nodes.items() if node.role in (atspi.LINK, atspi.DOCUMENT_WEB)]
    uris = _batch(
        connection,
        [new_method_call(DBusAddress(path, service, HYPERLINK), "GetURI", "i", (0,)) for service, path in linked],
    )
    links = {key: uri[0] for key, uri in zip(linked, uris, strict=True) if uri and isinstance(uri[0], str)}
    a11y.links = {uri: key for key, uri in links.items()}
    built: set[tuple[str, str]] = set()

    def build(key: tuple[str, str], depth: int) -> tuple[Control, ...]:
        built.add(key)
        node = nodes[key]
        children = tuple(
            control
            for child in node.children
            if child in nodes and child not in built and depth < 200
            for control in build(child, depth + 1)
        )
        found = atspi.controls(node.role, node.name, node.attributes, node.states, links.get(key, ""), children)
        if len(found) == 1 and found[0].children is children and _has_class(found[0], "panels_"):
            a11y.panels = key

        return found

    page = build(top, 0) if top in nodes else ()

    return page[0] if len(page) == 1 else None


def _has_class(control: Control, prefix: str) -> bool:
    return any(name.startswith(prefix) for name in control.classes)


def _has_app_mount(control: Control) -> bool:
    return control.automation_id == "app-mount" or any(_has_app_mount(child) for child in control.children)


def _discord_frame(connection: DBusConnection, app: tuple[str, str], title: str) -> tuple[str, str] | None:
    service, path = app
    frames = _ask_bus(connection, new_method_call(DBusAddress(path, service, ACCESSIBLE), "GetChildren"))
    listed = [(service, path) for service, path in frames[0] if path != A11Y_NULL] if frames else []
    names = _batch(
        connection,
        [
            new_method_call(DBusAddress(path, service, PROPERTIES), "Get", "ss", (ACCESSIBLE, "Name"))
            for service, path in listed
        ],
    )
    named = [key for key, name in zip(listed, names, strict=True) if name and name[0][1] == title]

    return (named or listed or [None])[0]


def _wake(connection: DBusConnection, app: tuple[str, str], frame: tuple[str, str]) -> None:
    if app[0] in a11y.woken:
        return

    a11y.woken.add(app[0])
    _batch(
        connection,
        [new_method_call(DBusAddress(path, service, ACCESSIBLE), "GetAttributes") for service, path in (app, frame)],
    )


def _discord_window() -> int | None:
    discord = next(
        (
            shown.handle
            for shown in last_read.desktop.windows.values()
            if shown.window and shown.window.exe in DISCORD_EXES
        ),
        None,
    )
    if discord is not None:
        return discord

    with a11y.lock:
        connection = _a11y()
        try:
            return DISCORD_HIDDEN if connection is not None and _discord_app(connection) is not None else None
        except OSError:
            _a11y_lost()

            return None


def _discord_page(window: int) -> Control | None:
    shown = last_read.desktop.windows.get(window)
    title = shown.window.title if shown is not None and shown.window is not None else ""
    with a11y.lock:
        connection = _a11y()
        if connection is None:
            return None

        try:
            app = _discord_app(connection)
            frame = _discord_frame(connection, app, title) if app is not None else None
            if app is None or frame is None:
                return None

            _wake(connection, app, frame)
            give_up_at = time.monotonic() + DISCORD_WAKE_TIME
            while True:
                page = _controls(connection, frame)
                if page is not None and _has_app_mount(page):
                    last_discord.window = window
                    last_discord.page = page

                    return page

                if time.monotonic() > give_up_at:
                    return None

                time.sleep(0.3)
        except OSError:
            _a11y_lost()
            _warn("discord window")

            return None


def _clipboard() -> str | None:
    if WINDOWS_FROM == "gnome":
        found = _call(UNA_SHELL, UNA_SHELL_PATH, UNA_SHELL, "Clipboard")
        if found and isinstance(found[0], str):
            return found[0].strip()
    elif WAYLAND:
        text = _data_control_text()
        if text is not None:
            return text

    return _clipboard_text()


def _clip() -> str | None:
    text = _clipboard()
    if text is None:
        if "DISPLAY" in os.environ:
            _warn("clipboard")

        return None

    if text == last_clip.text:
        return last_clip.clip if time.time() - last_clip.clip_at < CLIP_LIFETIME else None

    last_clip.text = text
    last_clip.clip = None if not text or is_secret(text) else text
    last_clip.clip_at = time.time()

    return last_clip.clip


def _native(rect: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    width = last_read.desktop.logical_width
    root = (
        _ask(xcb.xcb_get_geometry, xcb.xcb_get_geometry_reply, x11.root)
        if width > 0 and xcb is not None and _x11() is not None
        else None
    )
    scale = root.width / width if root is not None and root.width > 0 else 1.0
    left, top, right, bottom = rect

    return round(left * scale), round(top * scale), round(right * scale), round(bottom * scale)


def _drained(fd: int, timeout: float) -> bytes | None:
    parts: list[bytes] = []
    give_up_at = time.monotonic() + timeout
    while select.select([fd], [], [], max(give_up_at - time.monotonic(), 0))[0]:
        part = os.read(fd, 1 << 20)
        if not part:
            return b"".join(parts)

        parts.append(part)

    return None


def _reply(connection: DBusConnection, serial: int, timeout: float) -> tuple | None:
    give_up_at = time.monotonic() + timeout
    while True:
        if time.monotonic() > give_up_at:
            raise TimeoutError

        reply = connection.receive(timeout=max(give_up_at - time.monotonic(), 0.01))
        if reply.header.fields.get(HeaderFields.reply_serial) != serial:
            continue

        return reply.body if reply.header.message_type == MessageType.method_return else None


def _kwin_image(window_id: str) -> QImage | None:
    connection = _open("SESSION", enable_fds=True)
    if connection is None:
        return None

    options = {"include-decoration": ("b", True), "include-shadow": ("b", False), "native-resolution": ("b", True)}
    read_end, write_end = os.pipe()
    try:
        with connection:
            serial = next(connection.outgoing_serial)
            connection.send(
                new_method_call(KWIN_SCREENSHOT, "CaptureWindow", "sa{sv}h", (window_id, options, write_end)),
                serial=serial,
            )
            os.close(write_end)
            write_end = -1
            data = _drained(read_end, 3)
            found = _reply(connection, serial, 3)
    except OSError:
        return None
    finally:
        os.close(read_end)
        if write_end >= 0:
            os.close(write_end)

    info = {key: value[1] for key, value in found[0].items()} if found and isinstance(found[0], dict) else {}
    width, height, stride, image_format = (info.get(key) for key in ("width", "height", "stride", "format"))
    if (
        data is None
        or not isinstance(width, int)
        or not isinstance(height, int)
        or not isinstance(stride, int)
        or not isinstance(image_format, int)
        or len(data) < stride * height
    ):
        return None

    return QImage(data, width, height, stride, QImage.Format(image_format)).copy()


def _shell_list(key: str) -> list[str] | None:
    try:
        result = subprocess.run(
            ["gsettings", "get", "org.gnome.shell", key], capture_output=True, text=True, timeout=2, check=True
        )
    except (OSError, subprocess.SubprocessError):
        return None

    return re.findall(r"'([^']+)'", result.stdout)


def _set_shell_list(key: str, names: list[str]) -> bool:
    listed = "[" + ", ".join(f"'{name}'" for name in names) + "]"
    try:
        subprocess.run(["gsettings", "set", "org.gnome.shell", key, listed], capture_output=True, timeout=2, check=True)
    except (OSError, subprocess.SubprocessError):
        return False

    return True


def _turn_on_extension(uuid: str) -> bool:
    if not any((folder / uuid / "metadata.json").is_file() for folder in EXTENSION_FOLDERS):
        return False

    info = _session_call(new_method_call(SHELL_EXTENSIONS, "GetExtensionInfo", "s", (uuid,)))
    if info is None or not isinstance(info[0], dict):
        log.warning("watch: couldnt turn on %s", uuid)

        return False

    state = info[0].get("state", ("d", 0.0))[1]
    if state == EXTENSION_ACTIVE:
        return False

    if info[0]:
        turned_on = _session_call(new_method_call(SHELL_EXTENSIONS, "EnableExtension", "s", (uuid,)))
        if turned_on is not None and turned_on[0] is True:
            return False

    enabled = _shell_list("enabled-extensions")
    disabled = _shell_list("disabled-extensions")
    if enabled is None or disabled is None:
        log.warning("watch: couldnt turn on %s", uuid)

        return False

    if uuid in disabled:
        _set_shell_list("disabled-extensions", [name for name in disabled if name != uuid])

    if uuid not in enabled and not _set_shell_list("enabled-extensions", [*enabled, uuid]):
        log.warning("watch: couldnt turn on %s", uuid)

        return False

    return True


def _flatpak_readable(app_id: str) -> bool:
    try:
        overrides = (DATA_FOLDER / "flatpak" / "overrides" / app_id).read_text(encoding="utf-8")
    except OSError:
        return False

    return "ACCESSIBILITY_ENABLED=1" in overrides.split()


def _make_flatpak_readable(app_id: str) -> bool:
    try:
        subprocess.run(
            ["flatpak", "override", "--user", "--env=ACCESSIBILITY_ENABLED=1", app_id],
            capture_output=True,
            timeout=5,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        log.warning("watch: couldnt let una read %s", app_id)

        return False

    return True


def _a11y_status(turn_on: bool) -> bool:
    found = _session_call(
        new_method_call(A11Y_STATUS, "Set", "ssv", ("org.a11y.Status", "IsEnabled", ("b", True)))
        if turn_on
        else new_method_call(A11Y_STATUS, "Get", "ss", ("org.a11y.Status", "IsEnabled"))
    )
    if turn_on and found is None:
        log.warning("watch: couldnt turn on accessibility")

    return found is not None and (turn_on or found[0][1] is True)


def _let_discord_be_read() -> bool:
    running = [shown.window for shown in _process_windows().values() if shown.window is not None]
    discords = [window for window in running if window.exe in DISCORD_EXES]
    changed = False
    for app_id in FLATPAK_DISCORDS:
        installed = any((folder / app_id).is_dir() for folder in FLATPAK_FOLDERS)
        if installed and not _flatpak_readable(app_id):
            changed = _make_flatpak_readable(app_id) or changed

    native = any(shutil.which(name) for name in NATIVE_DISCORDS) or any(
        not window.folder.startswith("/app") for window in discords
    )
    if native and not _a11y_status(turn_on=False):
        changed = _a11y_status(turn_on=True) or changed

    return changed and bool(discords)


def _notify(text: str) -> None:
    _session_call(new_method_call(NOTIFICATIONS, "Notify", "susssasa{sv}i", ("Una", 0, "una", "Una", text, [], {}, -1)))


def _desktop_folder() -> Path:
    home = Path.home()
    config = Path(os.environ.get("XDG_CONFIG_HOME") or home / ".config")
    try:
        lines = (config / "user-dirs.dirs").read_text(encoding="utf-8").splitlines()
    except OSError:
        lines = []

    for line in lines:
        name, _, value = line.partition("=")
        if name.strip() == "XDG_DESKTOP_DIR":
            return Path(value.strip().strip('"').replace("$HOME", str(home)))

    return home / "Desktop"


def _files() -> tuple[str, ...]:
    oldest_at = time.time() - 2 * 24 * 60 * 60
    found: list[tuple[float, str, str]] = []
    recent = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "recently-used.xbel"
    try:
        bookmarks = ElementTree.parse(recent).getroot().iter("bookmark")
    except FileNotFoundError:
        bookmarks = iter(())
    except (OSError, ElementTree.ParseError):
        _warn("file names")
        bookmarks = iter(())

    for bookmark in bookmarks:
        href = bookmark.get("href", "")
        modified = bookmark.get("modified") or bookmark.get("visited") or ""
        try:
            modified_at = datetime.fromisoformat(modified).timestamp()
        except (ValueError, OverflowError, OSError):
            continue

        file = unquote(urlparse(href).path)
        name = Path(file).name
        if href.startswith("file://") and Path(name).suffix and not name.startswith(".") and modified_at >= oldest_at:
            found.append((modified_at, name, file))

    try:
        with os.scandir(_desktop_folder()) as entries:
            desktop = list(entries)
    except FileNotFoundError:
        desktop = []
    except OSError:
        _warn("file names")
        desktop = []

    for entry in desktop:
        try:
            info = entry.stat(follow_symlinks=False)
        except OSError:
            continue

        launcher = entry.name.lower().endswith(".desktop")
        if stat.S_ISREG(info.st_mode) and not entry.name.startswith(".") and not launcher:
            found.append((info.st_mtime, entry.name, entry.path))

    found.sort(reverse=True)
    newest = {name: file for _, name, file in reversed(found)}
    names = tuple(dict.fromkeys(name for _, name, _ in found))[:20]
    file_paths.clear()
    file_paths.update({name: newest[name] for name in names})

    return names


def _busctl(*arguments: str) -> list[object]:
    try:
        result = subprocess.run(
            ["busctl", "--user", "--json=short", *arguments], capture_output=True, text=True, timeout=1, check=True
        )
    except (OSError, subprocess.SubprocessError):
        return []

    found: list[object] = []
    for line in result.stdout.splitlines():
        try:
            found.append(json.loads(line))
        except ValueError:
            continue

    return found


def _unpacked(value: object) -> object:
    return value.get("data") if isinstance(value, dict) else None


def _playing() -> Playing | None:
    names = _unpacked(
        next(
            iter(_busctl("call", "org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", "ListNames")),
            None,
        )
    )
    listed = names[0] if isinstance(names, list) and names and isinstance(names[0], list) else []
    players = [name for name in listed if isinstance(name, str) and name.startswith("org.mpris.MediaPlayer2.")]
    for player in players:
        found = _busctl(
            "get-property",
            player,
            "/org/mpris/MediaPlayer2",
            "org.mpris.MediaPlayer2.Player",
            "PlaybackStatus",
            "Metadata",
        )
        if len(found) != 2 or _unpacked(found[0]) != "Playing":
            continue

        metadata = _unpacked(found[1])
        metadata = metadata if isinstance(metadata, dict) else {}
        title = _unpacked(metadata.get("xesam:title"))
        artists = _unpacked(metadata.get("xesam:artist"))
        artist = ", ".join(name for name in artists if isinstance(name, str)) if isinstance(artists, list) else None
        if not isinstance(title, str) or not title:
            continue

        app_id = player.removeprefix("org.mpris.MediaPlayer2.")

        return Playing(
            title=title,
            artist=artist or None,
            app_id=app_id,
            video=any(name in app_id.lower() for name in VIDEO_PLAYERS),
        )

    return None


def _battery() -> int | None:
    try:
        batteries = sorted(Path("/sys/class/power_supply").glob("BAT*"))
    except OSError:
        return None

    for battery in batteries:
        try:
            status = (battery / "status").read_text().strip()
            capacity = int((battery / "capacity").read_text())
        except (OSError, ValueError):
            continue

        if status == "Discharging":
            return capacity

    return None


@contextmanager
def _reading() -> Iterator[None]:
    if WINDOWS_FROM != "kwin":
        desktop = last_read.desktop
        last_read.desktop = Desktop(windows=desktop.windows, active=desktop.active, stacked=desktop.stacked)

    yield


def _wayland_message(object_id: int, opcode: int, *arguments: int | str) -> bytes:
    body = b""
    for argument in arguments:
        if isinstance(argument, str):
            text = argument.encode() + b"\0"
            body += struct.pack("=I", len(text)) + text + bytes(-len(text) % 4)
        else:
            body += struct.pack("=I", argument)

    return struct.pack("=II", object_id, (8 + len(body)) << 16 | opcode) + body


def _wayland_send(connection: socket.socket, object_id: int, opcode: int, *arguments: int | str) -> None:
    connection.sendall(_wayland_message(object_id, opcode, *arguments))


def _wayland_events(connection: socket.socket, received: bytearray) -> list[tuple[int, int, bytes]]:
    part = connection.recv(65536)
    if not part:
        raise ConnectionResetError

    received += part
    events: list[tuple[int, int, bytes]] = []
    while len(received) >= 8:
        object_id, header = struct.unpack_from("=II", received)
        size = max(8, header >> 16)
        if len(received) < size:
            break

        events.append((object_id, header & 0xFFFF, bytes(received[8:size])))
        del received[:size]

    return events


def _wayland_text(body: bytes, offset: int = 0) -> str:
    length = struct.unpack_from("=I", body, offset)[0]

    return body[offset + 4 : offset + 3 + length].decode(errors="replace")


def _wayland_globals(connection: socket.socket, received: bytearray) -> dict[str, tuple[int, int]]:
    _wayland_send(connection, WaylandObject.DISPLAY, WAYLAND_GET_REGISTRY, WaylandObject.REGISTRY)
    _wayland_send(connection, WaylandObject.DISPLAY, WAYLAND_SYNC, WaylandObject.GLOBALS_LISTED)
    found: dict[str, tuple[int, int]] = {}
    while True:
        for object_id, opcode, body in _wayland_events(connection, received):
            if object_id == WaylandObject.DISPLAY and opcode == WAYLAND_ERROR:
                raise ConnectionRefusedError

            if object_id == WaylandObject.REGISTRY and opcode == WAYLAND_GLOBAL:
                name, length = struct.unpack_from("=II", body)
                version = struct.unpack_from("=I", body, 8 + length + -length % 4)[0]
                found[body[8 : 7 + length].decode(errors="replace")] = (name, version)

            if object_id == WaylandObject.GLOBALS_LISTED:
                return found


def _wayland_until(connection: socket.socket, received: bytearray, callback: int) -> list[tuple[int, int, bytes]]:
    events: list[tuple[int, int, bytes]] = []
    while True:
        batch = _wayland_events(connection, received)
        events += batch
        if any(object_id == WaylandObject.DISPLAY and opcode == WAYLAND_ERROR for object_id, opcode, _ in batch):
            raise ConnectionRefusedError

        if any(object_id == callback for object_id, _, _ in batch):
            return events


def _selection_types(connection: socket.socket, received: bytearray) -> tuple[int, list[str]] | None:
    found = _wayland_globals(connection, received)
    manager = next((name for name in DATA_CONTROLS if name in found), None)
    if manager is None or "wl_seat" not in found:
        return None

    _wayland_send(connection, WaylandObject.REGISTRY, WAYLAND_BIND, found["wl_seat"][0], "wl_seat", 1, ClipObject.SEAT)
    _wayland_send(connection, WaylandObject.REGISTRY, WAYLAND_BIND, found[manager][0], manager, 1, ClipObject.MANAGER)
    _wayland_send(connection, ClipObject.MANAGER, GET_DATA_DEVICE, ClipObject.DEVICE, ClipObject.SEAT)
    _wayland_send(connection, WaylandObject.DISPLAY, WAYLAND_SYNC, ClipObject.OFFERS_LISTED)
    offers: dict[int, list[str]] = {}
    selection = 0
    for object_id, opcode, body in _wayland_until(connection, received, ClipObject.OFFERS_LISTED):
        if object_id == ClipObject.DEVICE and opcode == DATA_OFFER:
            offers[struct.unpack_from("=I", body)[0]] = []
        elif object_id == ClipObject.DEVICE and opcode == SELECTION:
            selection = struct.unpack_from("=I", body)[0]
        elif object_id in offers and opcode == OFFERED:
            offers[object_id].append(_wayland_text(body))

    return selection, offers.get(selection, [])


def _data_control_text() -> str | None:
    display = os.environ.get("WAYLAND_DISPLAY")
    if not display:
        return None

    received = bytearray()
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as connection:
        connection.settimeout(0.5)
        try:
            connection.connect(str(Path(os.environ.get("XDG_RUNTIME_DIR") or tempfile.gettempdir()) / display))
            found = _selection_types(connection, received)
            if found is None:
                return None

            selection, types = found
            text_type = next((name for name in TEXT_TYPES if name in types), None)
            if PASSWORD_HINT in types or text_type is None:
                return ""

            read_end, write_end = os.pipe()
            try:
                connection.sendmsg(
                    [_wayland_message(selection, RECEIVE, text_type)],
                    [(socket.SOL_SOCKET, socket.SCM_RIGHTS, array.array("i", [write_end]))],
                )
                os.close(write_end)
                write_end = -1
                data = _drained(read_end, 1.0)
            finally:
                os.close(read_end)
                if write_end >= 0:
                    os.close(write_end)
        except (OSError, struct.error):
            return None

    return data.decode(errors="replace").split("\0")[0].strip() if data is not None else None


def _wayland_listen(connection: socket.socket) -> bool:
    display = os.environ.get("WAYLAND_DISPLAY", "wayland-0")
    connection.connect(str(Path(os.environ.get("XDG_RUNTIME_DIR") or tempfile.gettempdir()) / display))
    found = _wayland_globals(connection, wayland_idle.received)
    if "wl_seat" not in found or "ext_idle_notifier_v1" not in found:
        return False

    seat_name, _ = found["wl_seat"]
    notifier_name, notifier_version = found["ext_idle_notifier_v1"]
    version = min(notifier_version, 2)
    request = GET_INPUT_IDLE_NOTIFICATION if version >= 2 else GET_IDLE_NOTIFICATION
    _wayland_send(connection, WaylandObject.REGISTRY, WAYLAND_BIND, seat_name, "wl_seat", 1, WaylandObject.SEAT)
    _wayland_send(
        connection,
        WaylandObject.REGISTRY,
        WAYLAND_BIND,
        notifier_name,
        "ext_idle_notifier_v1",
        version,
        WaylandObject.IDLE_NOTIFIER,
    )
    _wayland_send(
        connection,
        WaylandObject.IDLE_NOTIFIER,
        request,
        WaylandObject.IDLE_NOTIFICATION,
        IDLE_NOTICE_TIME * 1000,
        WaylandObject.SEAT,
    )

    return True


def _wayland_idle_time() -> float | None:
    if not wayland_idle.started:
        wayland_idle.started = True
        connection = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        connection.settimeout(0.5)
        try:
            listening = _wayland_listen(connection)
        except OSError:
            listening = False

        if not listening:
            connection.close()
            _warn("idle time")

            return None

        connection.setblocking(False)
        wayland_idle.connection = connection

    if wayland_idle.connection is None:
        return None

    try:
        events = _wayland_events(wayland_idle.connection, wayland_idle.received)
    except BlockingIOError:
        events = []
    except OSError:
        wayland_idle.connection.close()
        wayland_idle.connection = None
        _warn("idle time")

        return None

    for object_id, opcode, _ in events:
        if object_id == WaylandObject.DISPLAY and opcode == WAYLAND_ERROR:
            wayland_idle.connection.close()
            wayland_idle.connection = None
            _warn("idle time")

            return None

        if object_id == WaylandObject.IDLE_NOTIFICATION:
            wayland_idle.idle_since = time.monotonic() - IDLE_NOTICE_TIME if opcode == IDLED else None

    return time.monotonic() - wayland_idle.idle_since if wayland_idle.idle_since is not None else 0.0


def _dbus_idle_time() -> float | None:
    if GNOME:
        idle = _call(
            "org.gnome.Mutter.IdleMonitor",
            "/org/gnome/Mutter/IdleMonitor/Core",
            "org.gnome.Mutter.IdleMonitor",
            "GetIdletime",
        )

        return idle[0] / 1000 if idle and isinstance(idle[0], int) else None

    idle = _call(
        "org.freedesktop.ScreenSaver",
        "/org/freedesktop/ScreenSaver",
        "org.freedesktop.ScreenSaver",
        "GetSessionIdleTime",
    )
    if not idle or not isinstance(idle[0], int):
        return None

    return idle[0] / 1000 if "KDE" in CURRENT_DESKTOPS else float(idle[0])


def _logind_locked() -> bool | None:
    connection = _open("SYSTEM")
    if connection is None:
        return None

    with connection:
        if last_read.session_path is None:
            session_id = os.environ.get("XDG_SESSION_ID")
            if session_id:
                found = _ask_bus(connection, new_method_call(LOGIN_MANAGER, "GetSession", "s", (session_id,)))
            else:
                found = _ask_bus(connection, new_method_call(LOGIN_MANAGER, "GetSessionByPID", "u", (os.getpid(),)))

            last_read.session_path = found[0] if found else None

        if last_read.session_path is None:
            return None

        session = DBusAddress(last_read.session_path, "org.freedesktop.login1", PROPERTIES)
        hint = _ask_bus(
            connection, new_method_call(session, "Get", "ss", ("org.freedesktop.login1.Session", "LockedHint"))
        )

    value = hint[0][1] if hint else None

    return value if isinstance(value, bool) else None


def _screensaver_locked() -> bool | None:
    for service, path in (
        ("org.freedesktop.ScreenSaver", "/org/freedesktop/ScreenSaver"),
        ("org.gnome.ScreenSaver", "/org/gnome/ScreenSaver"),
    ):
        active = _call(service, path, service, "GetActive")
        if active and isinstance(active[0], bool):
            return active[0]

    return None


# // api


def forget_clip() -> None:
    last_clip.clip = None


def sharing() -> bool:
    if a11y.panels is None and _discord_page(DISCORD_HIDDEN) is None:
        return False

    with a11y.lock:
        connection = _a11y()
        panels = a11y.panels
        if connection is None or panels is None:
            return False

        try:
            found = _nodes(connection, panels)
        except OSError:
            _a11y_lost()

            return False

        top = found.get(panels)
        if top is None or top.role == 0:
            a11y.panels = None

            return False

    return any(
        atspi.CONTROL_TYPES.get(node.role) == ControlType.BUTTON and node.name == STOP_STREAMING
        for node in found.values()
    )


def front_rect() -> tuple[int, int, int, int] | None:
    in_front = _in_front()
    shown = last_read.desktop.windows.get(in_front) if in_front is not None else None

    return _native(shown.rect) if shown is not None and shown.rect is not None else None


def idle_time() -> float:
    now = time.monotonic()
    if now - last_read.idle_read_at < 0.5:
        return last_read.idle_time

    last_read.idle_read_at = now
    found = _x11_idle_time() if WINDOWS_FROM == "x11" else None
    if found is None and WAYLAND and not GNOME:
        found = _wayland_idle_time()

    if found is None and QCoreApplication.instance() is not None:
        found = _dbus_idle_time()

    last_read.idle_time = found or 0.0

    return last_read.idle_time


def fullscreen() -> bool | None:
    in_front = _in_front()
    shown = last_read.desktop.windows.get(in_front) if in_front is not None else None

    return shown is not None and shown.fullscreen


def locked() -> bool:
    now = time.monotonic()
    if now - last_read.locked_read_at < 1.0:
        return last_read.locked

    last_read.locked_read_at = now
    found = _logind_locked()
    if found is None:
        found = _screensaver_locked()

    if found is None:
        _warn("lock screen")

    last_read.locked = found is True

    return last_read.locked


def process_id(handle: int) -> int | None:
    shown = last_read.desktop.windows.get(handle)

    return shown.pid if shown is not None else None


def window_rect(handle: int) -> tuple[int, int, int, int] | None:
    shown = last_read.desktop.windows.get(handle)

    return _native(shown.rect) if shown is not None and shown.rect is not None and not shown.minimized else None


def window_image(handle: int) -> QImage | None:
    shown = last_read.desktop.windows.get(handle)
    if shown is None or not shown.window_id or shown.minimized:
        return None

    if WINDOWS_FROM == "gnome":
        found = _call(UNA_SHELL, UNA_SHELL_PATH, UNA_SHELL, "Capture", shown.window_id, timeout=3000)
        png = found[0] if found and isinstance(found[0], QByteArray | bytes) else b""
        image = QImage.fromData(png) if png else None
    else:
        image = _kwin_image(shown.window_id) if WINDOWS_FROM == "kwin" else None

    return image if image is not None and not image.isNull() else None


def is_minimized(handle: int) -> bool:
    shown = last_read.desktop.windows.get(handle)

    return shown is not None and shown.minimized


def ask_to_close(handle: int) -> bool:
    if WINDOWS_FROM == "x11":
        _x11_message(handle, "_NET_CLOSE_WINDOW", 0, 2)

        return True

    shown = last_read.desktop.windows.get(handle)
    if shown is None or not shown.window_id:
        return False

    if WINDOWS_FROM == "kwin":
        return kwin.feed is not None and _kwin_run(KWIN_CLOSE_PLUGIN, KWIN_CLOSE_SCRIPT, shown.window_id)

    return _call(UNA_SHELL, UNA_SHELL_PATH, UNA_SHELL, "Close", shown.window_id) is not None


def activate(handle: int) -> bool:
    if WINDOWS_FROM == "x11":
        _x11_message(handle, "_NET_ACTIVE_WINDOW", 2, 0, 0)

        return True

    shown = last_read.desktop.windows.get(handle)
    if shown is None or not shown.window_id:
        return False

    if WINDOWS_FROM == "kwin":
        return kwin.feed is not None and _kwin_run(KWIN_ACTIVATE_PLUGIN, KWIN_ACTIVATE_SCRIPT, shown.window_id)

    found = _call(UNA_SHELL, UNA_SHELL_PATH, UNA_SHELL, "Activate", shown.window_id)

    return found is not None and found[0] is True


def press_link(path: str) -> bool:
    with a11y.lock:
        connection = _a11y()
        key = next((key for uri, key in a11y.links.items() if urlparse(uri).path == path), None)
        if connection is None or key is None:
            return False

        try:
            pressed = _ask_bus(connection, new_method_call(DBusAddress(key[1], key[0], ACTION), "DoAction", "i", (0,)))
        except OSError:
            _a11y_lost()

            return False

    return pressed is not None and pressed[0] is True


def last_discord_page() -> tuple[int, Control] | None:
    return (last_discord.window, last_discord.page) if last_discord.page is not None else None


def file_path(name: str) -> str | None:
    return file_paths.get(name)


def turn_on_extensions() -> None:
    if access.extensions_asked:
        return

    access.extensions_asked = True
    access.relogin = GNOME and any([_turn_on_extension(GNOME_EXTENSION), _turn_on_extension(TRAY_EXTENSION)])
    if access.relogin:
        _notify(RELOGIN_NOTICE)


def ask_access() -> None:
    if access.discord_asked:
        return

    access.discord_asked = True
    turn_on_extensions()
    if _let_discord_be_read() and not access.relogin:
        _notify(DISCORD_NOTICE)
