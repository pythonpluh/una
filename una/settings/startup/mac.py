# // stdlib
from pathlib import Path
import plistlib
import logging
import sys

# // constants
BUNDLE_ID = "app.una.desktop"
AGENT_FILE = Path.home() / "Library" / "LaunchAgents" / f"{BUNDLE_ID}.plist"

# // state

log = logging.getLogger(__name__)

# // api


def is_enabled() -> bool:
    return AGENT_FILE.is_file()


def set_enabled(enabled: bool) -> None:
    agent = plistlib.dumps(
        {
            "Label": BUNDLE_ID,
            "ProgramArguments": [sys.executable],
            "RunAtLoad": True,
            "ProcessType": "Interactive",
            "LimitLoadToSessionType": "Aqua",
            "AssociatedBundleIdentifiers": [BUNDLE_ID],
        }
    )
    temporary = "/AppTranslocation/" in sys.executable or sys.executable.startswith("/Volumes/")
    try:
        if not enabled:
            AGENT_FILE.unlink(missing_ok=True)
        elif not temporary and (not AGENT_FILE.is_file() or AGENT_FILE.read_bytes() != agent):
            AGENT_FILE.parent.mkdir(parents=True, exist_ok=True)
            AGENT_FILE.write_bytes(agent)
    except OSError:
        log.warning("startup: couldnt change the launch agent")
