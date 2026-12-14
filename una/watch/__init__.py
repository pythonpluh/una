# // stdlib
from collections.abc import Callable
from dataclasses import dataclass, field
import logging
import time
import sys
import re

# // modules
from .seen import DISCORD_EXES, STOP_STREAMING, Control, ControlType, Dm, Group, Playing, Seen, Voice, Window
from .. import roblox_place

if sys.platform == "win32":
    from .win32 import UIA as UIA
    from .win32 import (
        _app_windows,
        _battery,
        _clip,
        _discord_page,
        _discord_window,
        _files,
        _front_window,
        _in_front,
        _playing,
        _reading,
        _window,
        forget_clip,
        front_rect,
        fullscreen,
        idle_time,
        locked,
        sharing,
    )
elif sys.platform == "darwin":
    from .mac import (
        _app_windows,
        _battery,
        _clip,
        _discord_page,
        _discord_window,
        _files,
        _front_window,
        _in_front,
        _playing,
        _reading,
        _window,
        forget_clip,
        front_rect,
        fullscreen,
        idle_time,
        locked,
        sharing,
    )
    from .mac import ask_access as ask_access
    from .mac import missing_access as missing_access
else:
    from .linux import (
        _app_windows,
        _battery,
        _clip,
        _discord_page,
        _discord_window,
        _files,
        _front_window,
        _in_front,
        _playing,
        _reading,
        _window,
        forget_clip,
        front_rect,
        fullscreen,
        idle_time,
        locked,
        sharing,
    )
    from .linux import ask_access as ask_access
    from .linux import turn_on_extensions as turn_on_extensions

# // constants
__all__ = [
    "DISCORD_EXES",
    "Control",
    "Dm",
    "Group",
    "Playing",
    "Seen",
    "Voice",
    "Window",
    "ask_access",
    "missing_access",
    "forget_clip",
    "front_rect",
    "fullscreen",
    "glance",
    "idle_time",
    "locked",
    "look",
    "open_windows",
    "sharing",
    "turn_on_extensions",
]
ROBLOX_EXES = frozenset({"robloxplayerbeta.exe", "sober", "org.vinegarhq.sober", "com.roblox.robloxplayer"})
DISCORD_EPOCH = 1420070400000
DM_LINK = re.compile(r"(?:unread, )?(.+?) \(direct message\)")

# // types


@dataclass
class LastLook:
    read_message_ids: dict[str, int] = field(default_factory=dict)
    # discord ids are snowflakes (ms since 2015 << 22), so dis is the id a message sent rn would get
    started_message_id: int = field(default_factory=lambda: (int(time.time() * 1000) - DISCORD_EPOCH) << 22)


# // state

log = logging.getLogger(__name__)
last_look = LastLook()
warned_readers: set[str] = set()

# // functions


def _warn(reader: str) -> None:
    if reader in warned_readers:
        return

    warned_readers.add(reader)
    log.warning("watch: couldnt read the %s", reader)


def _find(control: Control, test: Callable[[Control], bool]) -> Control | None:
    if test(control):
        return control

    for child in control.children:
        found = _find(child, test)
        if found is not None:
            return found

    return None


def _find_all(control: Control, test: Callable[[Control], bool]) -> list[Control]:
    if test(control):
        return [control]

    return [found for child in control.children for found in _find_all(child, test)]


def _has_class(control: Control, prefix: str) -> bool:
    return any(name.startswith(prefix) for name in control.classes)


def _you(page: Control) -> str | None:
    panels = _find(page, lambda control: _has_class(control, "panels_"))
    account = panels and _find(
        panels,
        lambda control: _has_class(control, "accountPopoutButtonWrapper_") or _has_class(control, "nameTag_"),
    )
    name_text = account and _find(
        account,
        lambda control: control.type == ControlType.TEXT and control.name.strip() != "",
    )

    return name_text.name.strip() if name_text else None


def _sharing(panels: Control) -> bool:
    stop_button = _find(panels, lambda control: control.type == ControlType.BUTTON and control.name == STOP_STREAMING)

    return stop_button is not None


def _tile_names(page: Control) -> list[str]:
    tiles = _find_all(page, lambda control: _has_class(control, "tileChild_"))
    avatars = (_find(tile, lambda control: _has_class(control, "avatarWrapper_")) for tile in tiles)

    return [avatar.name.strip() for avatar in avatars if avatar is not None and avatar.name.strip()]


def _channel_names(page: Control, channel: str) -> list[str]:
    link = re.compile(rf"(?:unread, )?{re.escape(channel)} \(voice channel\)")
    item = _find(
        page,
        lambda control: (
            control.type == ControlType.LIST_ITEM and any(link.match(child.name) for child in control.children)
        ),
    )
    if item is None:
        return []

    users = _find_all(item, lambda control: control.type == ControlType.GROUP and _has_class(control, "voiceUser_"))
    names = (
        next((child.name.strip() for child in user.children if child.type == ControlType.TEXT), "") for user in users
    )

    return [name for name in names if name]


def _call_names(page: Control, channel: str | None, person: str | None, you: str | None) -> tuple[str, ...]:
    found = [*_tile_names(page), *(_channel_names(page, channel) if channel else []), *([person] if person else [])]

    return tuple(name for name in dict.fromkeys(found) if name != you)


def _dm_list(page: Control) -> list[str] | None:
    sidebar = _find(page, lambda control: _has_class(control, "privateChannels_"))
    if sidebar is None:
        return None

    links = _find_all(sidebar, lambda control: control.type == ControlType.HYPERLINK)
    found = (DM_LINK.match(link.name.strip()) for link in links)

    return [match.group(1).strip() for match in found if match is not None and match.group(1).strip()]


def _voice(page: Control, you: str | None) -> Voice | None:
    panels = _find(page, lambda control: _has_class(control, "panels_"))
    if panels is None:
        return None

    sharing = _sharing(panels)
    link = _find(
        panels,
        lambda control: (
            control.type == ControlType.HYPERLINK and re.search(r"/channels/(@me|\d+)/\d+", control.value) is not None
        ),
    )
    if link is None:
        status = _find(
            panels,
            lambda control: (
                _has_class(control, "rtcConnectionStatus")
                or _has_class(control, "clickablePing_")
                or _has_class(control, "connection_")
            ),
        )
        if status is None:
            return None

        _warn("discord voice call")

        return Voice(channel=None, person=None, names=_call_names(page, None, None, you), sharing=sharing)

    name = link.name.strip()
    if "/channels/@me/" not in link.value:
        channel = name.partition(" / ")[0].strip() or None
        return Voice(channel=channel, person=None, names=_call_names(page, channel, None, you), sharing=sharing)

    group_dm = ", " in name
    person = name if name and not group_dm else None

    return Voice(channel=None, person=person, names=_call_names(page, None, person, you), sharing=sharing)


def _message_text(message: Control) -> str:
    parts: list[str] = []
    for child in message.children:
        if child.role == "time" or child.automation_id.startswith("message-timestamp-"):
            continue

        classes = " ".join(child.classes)
        button = child.type == ControlType.BUTTON
        text = child.type == ControlType.TEXT and (not child.classes or "inline" in child.classes)
        hidden_date = child.offscreen and re.search(r"\d{4}", child.name) is not None
        mention = button and re.search(r"(^| )(role|channel)?[mM]ention", classes) is not None
        emoji = (button or child.type == ControlType.IMAGE) and "emoji" in classes
        link = child.type == ControlType.HYPERLINK
        if (text and not hidden_date) or mention or emoji or link:
            parts.append(child.name)

            continue

        wrapper = child.type in (ControlType.GROUP, ControlType.LIST, ControlType.LIST_ITEM)
        if wrapper and (not child.classes or child.automation_id.startswith("message-content-")):
            parts.append(_message_text(child))

    return "".join(parts)


def _messages(page: Control) -> list[tuple[str, int, Control]]:
    chat = _find(
        page, lambda control: any(child.automation_id.startswith("chat-messages-") for child in control.children)
    )
    if chat is None:
        return []

    found: list[tuple[str, int, Control]] = []
    author = None
    for item in chat.children:
        if item.type == ControlType.SEPARATOR or _has_class(item, "divider_"):
            continue

        message = next((child for child in item.children if _has_class(child, "message_")), None)
        if (
            not item.automation_id.startswith("chat-messages-")
            or message is None
            or _has_class(message, "systemMessage")
        ):
            author = None

            continue

        if _has_class(message, "groupStart_"):
            header = next((child for child in message.children if _has_class(child, "header_")), None)
            username = header and _find(header, lambda control: _has_class(control, "username_"))
            author = username.name.strip() if username else None

        numbered = re.fullmatch(r"chat-messages-\d+-(\d+)", item.automation_id)
        if author is not None:
            found.append((author, int(numbered.group(1)) if numbered else 0, message))

    return found


def _dm(name: str | None, you: str | None, messages: list[tuple[str, int, Control]]) -> Dm:
    strangers = any(author not in (you, name) for author, _, _ in messages)
    if name is None or you is None or name == you or strangers:
        return Dm(name, None)

    theirs = [(message_id, message) for author, message_id, message in messages if author == name]
    if not theirs:
        return Dm(name, None)

    message_id, message = max(theirs, key=lambda pair: pair[0])
    text = _message_text(message).strip() if not message.offscreen else ""

    return Dm(name, text or None, message_id or None)


def _group(
    server: bool, name: str | None, channel: str | None, you: str | None, messages: list[tuple[str, int, Control]]
) -> Group:
    newest = ((author, message) for author, _, message in reversed(messages) if author != you)
    sender, message = next(newest, (None, None))
    talkers = (author for author, _, _ in messages if author != you)
    people = tuple(dict.fromkeys(talkers)) if you is not None and not server else ()
    if you is None or message is None or message.offscreen:
        return Group(server, name, channel, None, None, people)

    text = _message_text(message).strip()

    return Group(server, name, channel, sender or None, text or None, people)


def _chat(page: Control, you: str | None) -> Dm | Group | None:
    document = _find(page, lambda control: control.type == ControlType.DOCUMENT)
    url = re.search(r"/channels/(@me|\d+)/\d+(?:/\d+)?$", document.value) if document is not None else None
    header = _find(page, lambda control: control.role == "region" and _has_class(control, "title_"))
    if url is None or header is None:
        return None

    title = _find(
        header,
        lambda control: (
            _has_class(control, "titleWrapper_") or (control.role == "heading" and _has_class(control, "title_"))
        ),
    )
    title_text = title and _find(title, lambda control: control.type == ControlType.TEXT and control.name != "")
    name = title_text.name.strip() if title_text else None

    labels = {child.name.lower() for child in header.children}
    messages = _messages(page)

    # // server
    if url.group(1) != "@me":
        if not labels & {"text channel", "announcement channel"}:
            return None

        guild = _find(page, lambda control: _has_class(control, "guildDropdown_"))
        guild_name = guild and _find(guild, lambda control: _has_class(control, "name_") and control.name.strip() != "")

        return _group(True, guild_name.name.strip() if guild_name else None, name, you, messages)

    # // dm or group dm
    member_list = _find(page, lambda control: _has_class(control, "membersWrap_")) is not None
    rename_box = _find(header, lambda control: control.type == ControlType.EDIT) is not None
    profile = _find(page, lambda control: control.automation_id.startswith("user-profile-sidebar-heading-")) is not None
    talkers = {author for author, _, _ in messages if author != you}

    group_dm = member_list or rename_box or bool(labels & {"show member list", "hide member list"})
    one_on_one = profile or bool(labels & {"direct message", "show user profile", "hide user profile"})
    comma_list = name is not None and ", " in name
    if group_dm or (not one_on_one and (comma_list or (you is not None and len(talkers) >= 2))):
        return _group(False, name, None, you, messages)

    if one_on_one:
        return _dm(name, you, messages)

    return None


# // api


if sys.platform != "darwin":

    def missing_access() -> str | None:
        return None


if sys.platform == "win32":

    def ask_access() -> None:
        return None


if sys.platform != "linux":

    def turn_on_extensions() -> None:
        return None


def glance() -> Window | None:
    return _front_window(_in_front())


def open_windows() -> list[tuple[int, Window]]:
    found = ((handle, _window(handle)) for handle in _app_windows(minimized=True))

    return [(handle, window) for handle, window in found if window is not None]


def look() -> Seen:
    with _reading():
        in_front = _in_front()
        window = _front_window(in_front)
        behind = [handle for handle in _app_windows() if handle != in_front]
        every_window = (window, *(_window(handle) for handle in behind[:30]))
        windows = tuple(found for found in every_window if found is not None)[:30]
        roblox_open = any(
            found.exe in ROBLOX_EXES or (found.exe == "windows10universal.exe" and found.title.lower() == "roblox")
            for found in windows
        )
        roblox_lookup = roblox_place.look_up() if roblox_open else None

        discord_in_front = window is not None and window.exe in DISCORD_EXES
        discord_window = in_front if discord_in_front else _discord_window()
        page = _discord_page(discord_window) if discord_window else None
        you = _you(page) if page is not None else None
        voice = _voice(page, you) if page is not None else None
        chat = _chat(page, you) if page is not None else None
        dm_list = _dm_list(page) if page is not None else None

        # // friends
        chat_people = (chat.name,) if isinstance(chat, Dm) else chat.people if isinstance(chat, Group) else ()
        dm_call_people = voice.names if voice is not None and voice.channel is None else ()
        seen_people = (*chat_people, *dm_call_people, *(dm_list or ()))
        friends = tuple(name for name in dict.fromkeys(seen_people) if name and name != you)

        # // dm
        dm = chat if isinstance(chat, Dm) else None
        new_message = False
        if dm is not None and dm.name is not None and dm.message_id is not None:
            read_id = last_look.read_message_ids.get(dm.name, last_look.started_message_id)
            new_message = dm.message_id > read_id
            last_look.read_message_ids[dm.name] = max(read_id, dm.message_id)

        if not discord_in_front:
            dm = dm if new_message else None
            chat = None

        seen = Seen(
            window=window,
            windows=windows,
            dm=dm,
            group=chat if isinstance(chat, Group) else None,
            you=you,
            voice=voice,
            friends=friends,
            dm_list_read=dm_list is not None,
            clip=_clip(),
            files=_files(),
            playing=_playing(),
            roblox_game=roblox_place.wait(roblox_lookup) if roblox_lookup is not None else None,
            battery=_battery(),
        )

    return seen
