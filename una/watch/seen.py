# // stdlib
from dataclasses import dataclass, field
from enum import IntEnum
import re

# // modules
from .. import roblox_place

# // constants
DISCORD_EXES = frozenset(
    {
        "discord.exe",
        "discordptb.exe",
        "discordcanary.exe",
        "discorddevelopment.exe",
        "vesktop.exe",
        "equibop.exe",
        "legcord.exe",
        "armcord.exe",
        "webcord.exe",
        "dorion.exe",
        "discord",
        "discordptb",
        "discordcanary",
        "discorddevelopment",
        "vesktop",
        "equibop",
        "legcord",
        "armcord",
        "webcord",
        "dorion",
        "com.discordapp.discord",
        "com.discordapp.discordcanary",
        "dev.vencord.vesktop",
        "io.github.equicord.equibop",
        "io.github.spacingbat3.webcord",
        "app.legcord.legcord",
        "com.hnc.discord",
        "com.hnc.discordptb",
        "com.hnc.discordcanary",
        "com.hnc.discorddevelopment",
    }
)
STOP_STREAMING = "Stop Streaming"

# // types


class ControlType(IntEnum):
    BUTTON = 50000
    EDIT = 50004
    HYPERLINK = 50005
    IMAGE = 50006
    LIST_ITEM = 50007
    LIST = 50008
    TEXT = 50020
    GROUP = 50026
    DOCUMENT = 50030
    SEPARATOR = 50038


@dataclass(frozen=True)
class Window:
    exe: str
    folder: str
    title: str


@dataclass(frozen=True)
class Dm:
    name: str | None
    message: str | None
    message_id: int | None = field(default=None, compare=False)


@dataclass(frozen=True)
class Group:
    server: bool
    name: str | None
    channel: str | None

    sender: str | None
    message: str | None
    people: tuple[str, ...] = ()


@dataclass(frozen=True)
class Voice:
    channel: str | None
    person: str | None
    names: tuple[str, ...] = ()
    sharing: bool = False


@dataclass(frozen=True)
class Playing:
    title: str
    artist: str | None
    app_id: str
    video: bool


@dataclass(frozen=True)
class Seen:
    window: Window | None = None
    windows: tuple[Window, ...] = ()
    dm: Dm | None = None
    group: Group | None = None
    you: str | None = None
    voice: Voice | None = None
    friends: tuple[str, ...] = ()
    dm_list_read: bool = False

    clip: str | None = None
    files: tuple[str, ...] = ()
    playing: Playing | None = None
    roblox_game: roblox_place.Game | None = None
    battery: int | None = None


@dataclass(frozen=True)
class Control:
    type: int
    classes: tuple[str, ...]
    automation_id: str
    role: str

    name: str
    value: str
    offscreen: bool

    children: tuple["Control", ...]


# // api


def is_secret(text: str) -> bool:
    character_types = sum(
        (
            any(character.islower() for character in text),
            any(character.isupper() for character in text),
            any(character.isdigit() for character in text),
            any(not character.isalnum() for character in text),
        )
    )
    password = len(text) >= 8 and character_types >= 3
    hex_string = re.fullmatch(r"(0x)?[0-9a-fA-F]{16,}", text) is not None
    base64_string = re.fullmatch(r"[A-Za-z0-9+/_-]{20,}={0,2}", text) is not None and re.search(r"\d", text) is not None
    one_word = not any(character.isspace() for character in text)

    return one_word and (password or hex_string or base64_string)
