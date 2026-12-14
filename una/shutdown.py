# // stdlib
import subprocess
import threading
import logging
import ctypes
import sys

# // modules
from . import force
from . import watch

# // state

log = logging.getLogger(__name__)

# // api


def force_shutdown() -> None:
    if sys.platform == "win32":
        command, flags = ["shutdown", "/s", "/f", "/t", "0"], subprocess.CREATE_NO_WINDOW
    elif sys.platform == "darwin":
        command, flags = ["osascript", "-e", 'tell application "loginwindow" to «event aevtshut»'], 0
    else:
        command, flags = ["systemctl", "poweroff"], 0

    try:
        subprocess.run(command, creationflags=flags, check=True)
    except (OSError, subprocess.CalledProcessError):
        log.warning("shutdown: couldnt shut down the pc")

        return

    if sys.platform == "darwin":
        process_ids = {force.app_process_id(handle) for handle, _ in watch.open_windows()}
        for process_id in process_ids:
            if process_id is not None:
                force.terminate(process_id)


if sys.platform == "darwin":

    class _Address(ctypes.Structure):
        _fields_ = (("kind", ctypes.c_uint32), ("data", ctypes.c_void_p))

    def _code(text: str) -> int:
        return int.from_bytes(text.encode(), "big")

    def _permission(ask: bool) -> int:
        services = ctypes.CDLL("/System/Library/Frameworks/CoreServices.framework/CoreServices")
        services.AECreateDesc.argtypes = (ctypes.c_uint32, ctypes.c_char_p, ctypes.c_long, ctypes.POINTER(_Address))
        is_allowed = services.AEDeterminePermissionToAutomateTarget
        is_allowed.argtypes = (ctypes.POINTER(_Address), ctypes.c_uint32, ctypes.c_uint32, ctypes.c_bool)
        services.AEDisposeDesc.argtypes = (ctypes.POINTER(_Address),)
        address, target = _Address(), b"com.apple.loginwindow"
        status = services.AECreateDesc(_code("bund"), target, len(target), ctypes.byref(address))
        if status != 0:
            return status

        try:
            return is_allowed(ctypes.byref(address), _code("aevt"), _code("shut"), ask)
        finally:
            services.AEDisposeDesc(ctypes.byref(address))

    def _ask_permission() -> None:
        status = _permission(True)
        if status != 0:
            log.warning("shutdown: the mac didnt allow shutting down (%s)", status)

    def ask_permission() -> None:
        threading.Thread(target=_ask_permission, daemon=True).start()

else:

    def ask_permission() -> None:
        pass
