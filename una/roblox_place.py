# // stdlib
from concurrent.futures import Future
from http.client import HTTPException
from dataclasses import dataclass
from pathlib import Path
import urllib.request
import unicodedata
import threading
import logging
import json
import time
import sys
import os
import re

# // modules
from .dialogue import LETTER_WIDTHS

# // constants
DOGMA_UNIVERSE_ID = 10780214258
LOOKUP_RETRY_DELAY = 10 * 60
LOG_TAIL_SIZE = 256 * 1024
JOIN = re.compile(r"\[FLog::Output\] ! Joining game '[0-9a-f-]{36}' place (\d+) at ")
LEAVES = ("[FLog::Network] Time to disconnect replication data:", "[FLog::SingleSurfaceApp] leaveUGCGameInternal")
TAGS = re.compile(r"\[[^\]]*\]|\([^)]*\)|【[^】]*】")

# // types


@dataclass(frozen=True)
class Game:
    name: str | None
    in_dogma: bool


@dataclass
class Lookup:
    result: Future[Game | None]
    started_at: float


@dataclass
class LastLog:
    path: Path | None = None
    place_id: int | None = None


# // state

log = logging.getLogger(__name__)
lookups: dict[int, Lookup] = {}
last_log = LastLog()

# // functions


def _joined_place_id() -> int | None:
    if sys.platform == "win32":
        local = Path(os.environ["LOCALAPPDATA"])
        folders = [local / "Roblox" / "logs", *(local / "Packages").glob("ROBLOXCORPORATION.ROBLOX_*/LocalState/logs")]
        logs = [path for folder in folders for path in folder.glob("*.log") if "player" in path.name.lower()]
    elif sys.platform == "darwin":
        logs = [path for path in (Path.home() / "Library/Logs/Roblox").glob("*.log") if "player" in path.name.lower()]
    else:
        logs = list((Path.home() / ".var/app/org.vinegarhq.Sober/data/sober/sober_logs").glob("*.log"))

    try:
        path = max(logs, key=lambda log_path: log_path.stat().st_mtime, default=None)
    except OSError:
        return None

    if path is None:
        return None

    # // tail
    try:
        with path.open("rb") as log_file:
            size = log_file.seek(0, os.SEEK_END)
            log_file.seek(max(0, size - LOG_TAIL_SIZE))
            tail = log_file.read()
    except OSError:
        return None

    lines = tail.decode("utf-8", "replace").splitlines()[1 if size > LOG_TAIL_SIZE else 0 :]
    place_id = last_log.place_id if path == last_log.path else None
    for line in lines:
        message = line[line.find("[FLog::") :] if sys.platform == "linux" else line.partition(" ")[2]
        joined = JOIN.match(message)
        if joined is not None:
            place_id = int(joined.group(1))
        elif message.startswith(LEAVES):
            place_id = None

    last_log.path = path
    last_log.place_id = place_id

    return place_id


def _get_json(url: str) -> object:
    request = urllib.request.Request(url, headers={"User-Agent": "una-roblox-game"})
    try:
        with urllib.request.urlopen(request, timeout=4) as response:
            return json.load(response)
    except (OSError, ValueError, HTTPException):
        return None


def _clean(name: str) -> str | None:
    name = unicodedata.normalize("NFD", TAGS.sub(" ", name).replace("’", "'"))
    name = " ".join("".join(character for character in name if character in LETTER_WIDTHS).split()).strip(" -|:")

    return name if any(character.isalnum() for character in name) else None


def _find_game(place_id: int, result: Future[Game | None]) -> None:
    universe = _get_json(f"https://apis.roblox.com/universes/v1/places/{place_id}/universe")
    universe_id = universe.get("universeId") if isinstance(universe, dict) else None
    universe_found = isinstance(universe_id, int) and not isinstance(universe_id, bool)
    games = _get_json(f"https://games.roblox.com/v1/games?universeIds={universe_id}") if universe_found else None

    found = games.get("data") if isinstance(games, dict) else None
    first = found[0] if isinstance(found, list) and found and isinstance(found[0], dict) else {}
    name = first.get("name")
    if not isinstance(name, str):
        log.warning("roblox_place: couldnt look up the game")
        result.set_result(None)

        return

    result.set_result(Game(name=_clean(name), in_dogma=universe_id == DOGMA_UNIVERSE_ID))


# // api


def look_up() -> Future[Game | None] | None:
    place_id = _joined_place_id()
    if place_id is None:
        return None

    now = time.monotonic()
    lookup = lookups.get(place_id)
    found = lookup is not None and lookup.result.done() and lookup.result.result() is not None
    if lookup is not None and (found or now - lookup.started_at < LOOKUP_RETRY_DELAY):
        return lookup.result

    lookup = Lookup(result=Future(), started_at=now)
    lookups[place_id] = lookup
    threading.Thread(target=_find_game, args=(place_id, lookup.result), daemon=True).start()

    return lookup.result


def wait(lookup: Future[Game | None]) -> Game | None:
    try:
        return lookup.result(timeout=0.5)
    except TimeoutError:
        return None
