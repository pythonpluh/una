# // stdlib
import logging
import winreg
import sys

# // constants
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
VALUE_NAME = "Una"

# // state

log = logging.getLogger(__name__)

# // api


def is_enabled() -> bool:
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            winreg.QueryValueEx(key, VALUE_NAME)
    except OSError:
        return False

    return True


def set_enabled(enabled: bool) -> None:
    try:
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            if enabled:
                winreg.SetValueEx(key, VALUE_NAME, 0, winreg.REG_SZ, f'"{sys.executable}"')
            elif is_enabled():
                winreg.DeleteValue(key, VALUE_NAME)
    except OSError:
        log.warning("startup: couldnt change the run value")
