# // stdlib
from pathlib import Path
import argparse
import getpass
import ctypes
import signal
import socket
import json
import sys
import os

# // packages
from PySide6.QtNetwork import QLocalServer, QLocalSocket
from PySide6.QtCore import QSocketNotifier, QTimer
from PySide6.QtWidgets import QApplication

# // modules
from .windows import hide_from_dock
from . import config, files, watch
from .settings import startup
from .app import App

# // api


def main() -> int:
    parser = argparse.ArgumentParser(prog="una")
    parser.add_argument("--mute", action="store_true")
    parser.add_argument("--call", action="store_true")
    parser.add_argument("--enraged", action="store_true")
    parser.add_argument("--lose", action="store_true")
    parser.add_argument("--look", metavar="path")
    flags = parser.parse_args()

    if flags.look:
        seen = watch.look()
        fields = {
            "window": seen.window is not None,
            "exe": len(seen.window.exe) if seen.window else 0,
            "title": len(seen.window.title) if seen.window else 0,
            "windows": len(seen.windows),
            "dm": seen.dm is not None,
            "dm_name": len(seen.dm.name or "") if seen.dm else 0,
            "dm_message": len(seen.dm.message or "") if seen.dm else 0,
            "group": seen.group is not None,
            "group_server": seen.group.server if seen.group else False,
            "group_name": len(seen.group.name or "") if seen.group else 0,
            "group_channel": len(seen.group.channel or "") if seen.group else 0,
            "group_sender": len(seen.group.sender or "") if seen.group else 0,
            "group_message": len(seen.group.message or "") if seen.group else 0,
            "you": len(seen.you or ""),
            "voice": seen.voice is not None,
            "voice_channel": len(seen.voice.channel or "") if seen.voice else 0,
            "voice_person": len(seen.voice.person or "") if seen.voice else 0,
            "clip": len(seen.clip or ""),
            "files": len(seen.files),
            "playing": seen.playing is not None,
            "battery": seen.battery is not None,
        }
        Path(flags.look).write_text(json.dumps(fields, indent=2), encoding="utf-8")

        return 0

    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("una")
    elif sys.platform == "darwin":
        os.environ["QT_MAC_DISABLE_FOREGROUND_APPLICATION_TRANSFORM"] = "1"
        os.environ["QT_MAC_SET_RAISE_PROCESS"] = "0"
    else:
        QApplication.setDesktopFileName("una")
        if "WAYLAND_DISPLAY" in os.environ and "DISPLAY" in os.environ:
            os.environ["QT_QPA_PLATFORM"] = "xcb"

    qapp = QApplication(sys.argv)
    qapp.setQuitOnLastWindowClosed(False)
    if sys.platform == "darwin":
        hide_from_dock()

    instance_name = f"una-{getpass.getuser()}"

    if sys.platform == "win32":
        ctypes.windll.user32.AllowSetForegroundWindow(-1)

    running = QLocalSocket()
    running.connectToServer(instance_name)
    if running.waitForConnected(1000):
        running.disconnectFromServer()

        return 0

    server = QLocalServer()
    QLocalServer.removeServer(instance_name)
    server.listen(instance_name)
    first_run = not files.FOLDER.is_dir()
    settings = config.load()
    if startup.FROZEN and sys.platform == "darwin" and settings.start_with_windows:
        startup.set_enabled(True)
    elif startup.FROZEN and sys.platform not in ("win32", "darwin") and first_run:
        startup.set_enabled(True)

    if sys.platform != "win32":
        wake_reader, wake_writer = socket.socketpair()
        wake_writer.setblocking(False)
        signal.set_wakeup_fd(wake_writer.fileno())
        for number in (signal.SIGTERM, signal.SIGHUP):
            signal.signal(number, lambda _number, _frame: QTimer.singleShot(0, qapp.quit))

        wake_notifier = QSocketNotifier(wake_reader.fileno(), QSocketNotifier.Type.Read)
        wake_notifier.activated.connect(lambda: wake_reader.recv(64))

    app = App(qapp, settings, flags.mute, server)
    if flags.enraged:
        app.client.debug_enrage()

    if flags.call:
        QTimer.singleShot(1000, app.call_her)

    if flags.lose:
        QTimer.singleShot(1000, lambda: app.play_death_screen(False))

    return qapp.exec()


if __name__ == "__main__":
    sys.exit(main())
