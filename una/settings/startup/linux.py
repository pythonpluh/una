# // stdlib
from pathlib import Path
import logging
import sys
import os

# // constants
AUTOSTART_FILE = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "autostart" / "una.desktop"

# // state

log = logging.getLogger(__name__)

# // api


def is_enabled() -> bool:
    return AUTOSTART_FILE.is_file()


def set_enabled(enabled: bool) -> None:
    entry = (
        f'[Desktop Entry]\nType=Application\nName=Una\nTryExec={sys.executable}\nExec="{sys.executable}"\nIcon=una\n'
    )
    try:
        if enabled:
            AUTOSTART_FILE.parent.mkdir(parents=True, exist_ok=True)
            AUTOSTART_FILE.write_text(entry, encoding="utf-8")
        else:
            AUTOSTART_FILE.unlink(missing_ok=True)
    except OSError:
        log.warning("startup: couldnt change the autostart file")
