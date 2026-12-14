# // stdlib
from pathlib import Path
import logging
import json
import sys
import os

# // constants
FOLDER = (
    Path(os.environ["APPDATA"]) / "Una"
    if sys.platform == "win32"
    else Path.home() / "Library" / "Application Support" / "Una"
    if sys.platform == "darwin"
    else Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "Una"
)
ASSETS = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent)) / "assets"

# // state

log = logging.getLogger(__name__)

# // api


def read_json(path: Path) -> object:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None

    try:
        return json.loads(text)
    except ValueError:
        log.warning("files: couldnt read %s", path.name)

        return None


def write_json(path: Path, value: object) -> None:
    text = json.dumps(value, indent=2)
    temporary = path.with_suffix(".tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(path)
    except OSError:
        log.warning("files: couldnt write %s", path.name)
