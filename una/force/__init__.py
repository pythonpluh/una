# // stdlib
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
import threading
import math
import time
import sys
import os
import re

# // modules
from ..watch.seen import Control, ControlType
from .. import watch_questions
from .. import crumble
from .. import watch
from .. import apps

if sys.platform == "win32":
    from ..watch.win32 import file_path, last_discord_page
    from .win32 import (
        app_process_id,
        ask_to_close,
        capture,
        is_shown,
        open_channel,
        pause_playing,
        restore,
        reveal,
        terminate,
    )
    from .win32 import lock_screen as lock_screen
    from .win32 import open_clock as open_clock
elif sys.platform == "darwin":
    from ..watch.mac import file_path, last_discord_page
    from .mac import (
        app_process_id,
        ask_to_close,
        capture,
        is_shown,
        open_channel,
        pause_playing,
        restore,
        reveal,
        terminate,
    )
    from .mac import lock_screen as lock_screen
    from .mac import open_clock as open_clock
else:
    from ..watch.linux import file_path, last_discord_page
    from .linux import (
        app_process_id,
        ask_to_close,
        capture,
        is_shown,
        open_channel,
        pause_playing,
        restore,
        reveal,
        terminate,
    )
    from .linux import lock_screen as lock_screen
    from .linux import open_clock as open_clock

# // types


@dataclass
class ShownWindows:
    handles: set[int] = field(default_factory=set)
    seen_at: float = -math.inf


# // state

shown_windows: dict[str, ShownWindows] = {}

# // functions


def _found(control: Control, test: Callable[[Control], bool]) -> Iterator[Control]:
    if test(control):
        yield control

        return

    for child in control.children:
        yield from _found(child, test)


def _dm_channel(page: Control, name: str) -> str | None:
    wanted = watch_questions.clean(name, 30, cut=False)
    sidebar = next(
        _found(page, lambda control: any(class_name.startswith("privateChannels_") for class_name in control.classes)),
        None,
    )
    links = _found(sidebar, lambda control: control.type == ControlType.HYPERLINK) if sidebar is not None else ()
    for link in links if wanted is not None else ():
        named = watch.DM_LINK.match(link.name.strip())
        channel = re.search(r"/channels/@me/\d+", link.value)
        if named is not None and channel is not None and watch_questions.clean(named.group(1), 30, cut=False) == wanted:
            return channel.group(0)

    return None


# // api


def open_apps() -> dict[str, str]:
    found: dict[str, str] = {}
    for _, window in watch.open_windows():
        app = watch_questions.recognise(window)
        if app is not None:
            found.setdefault(app.entry_id, app.app)

    return found


def close(entry_id: str) -> bool:
    matching = [
        (handle, window)
        for handle, window in watch.open_windows()
        if (app := watch_questions.recognise(window)) is not None and app.entry_id == entry_id
    ]
    snapshots = [capture(handle) for handle, _ in matching]

    ended: set[int] = set()
    for handle, window in matching:
        process_id = None if window.exe in apps.BROWSERS else app_process_id(handle)
        if process_id in ended:
            continue

        if process_id is not None and terminate(process_id):
            ended.add(process_id)
        else:
            ask_to_close(handle)

    for snapshot in snapshots:
        if snapshot is not None:
            crumble.play(snapshot)

    return bool(matching)


def pause_media() -> None:
    threading.Thread(target=pause_playing, daemon=True).start()


def open_dm(name: str) -> bool:
    read = last_discord_page()
    if read is None:
        return False

    window, page = read
    channel = _dm_channel(page, name)

    return channel is not None and open_channel(window, channel)


def show_file(name: str) -> bool:
    path = file_path(name)

    return path is not None and os.path.exists(path) and reveal(path)


def bring_back(entry_id: str) -> bool:
    handles = [
        handle
        for handle, window in watch.open_windows()
        if (app := watch_questions.recognise(window)) is not None and app.entry_id == entry_id
    ]
    earlier = shown_windows.get(entry_id)
    remembered = earlier.handles if earlier is not None and time.monotonic() - earlier.seen_at < 2 else set()
    shown = {handle for handle in handles if is_shown(handle)}
    shown_windows[entry_id] = ShownWindows(handles=shown, seen_at=time.monotonic())

    return restore([handle for handle in remembered if handle not in shown])
