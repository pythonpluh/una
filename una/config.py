# // stdlib
from dataclasses import asdict, dataclass
import unicodedata
import math

# // modules
from .files import FOLDER, read_json, write_json
from .dialogue import LETTER_WIDTHS

# // constants
PATH = FOLDER / "settings.json"
RANGES = {"visit_minutes": (1, 60), "volume": (0, 100)}
CHARACTERS = ("Ico", "Whisp", "PatchKid", "Boone", "Thales", "Boa", "Block", "Moze", "Kiki")
FOLLOW_ME = "Follow Me"
NAME_LENGTH = 20

# // types


@dataclass
class Config:
    visit_minutes: int = 10
    volume: int = 50
    start_with_windows: bool = True
    screen: str = FOLLOW_ME
    character: str = "Ico"
    player_name: str = ""
    beyond_the_game: bool = False
    shut_down_on_loss: bool = False
    watch_me: bool = False
    close_apps: bool = False
    use_pc: bool = False
    asked_access: str = ""

    @property
    def can_watch(self) -> bool:
        return self.beyond_the_game and self.watch_me

    @property
    def can_close_apps(self) -> bool:
        return self.can_watch and self.close_apps

    @property
    def can_use_pc(self) -> bool:
        return self.can_watch and self.use_pc

    @property
    def can_shut_down(self) -> bool:
        return self.beyond_the_game and self.shut_down_on_loss

    @property
    def plays_boone(self) -> bool:
        return self.character == "Boone"

    @property
    def picks_character(self) -> bool:
        return not self.beyond_the_game

    @property
    def screams(self) -> bool:
        return bool(self.player_name) if self.beyond_the_game else self.plays_boone

    @property
    def boone_name(self) -> str:
        return self.player_name if self.beyond_the_game and self.player_name else "Boone"


# // api


def name_letters(text: str) -> str:
    return "".join(letter for letter in unicodedata.normalize("NFD", text) if letter in LETTER_WIDTHS)


def load() -> Config:
    config = Config()
    saved = read_json(PATH)
    if not isinstance(saved, dict):
        return config

    for name, default in asdict(config).items():
        value = saved.get(name)
        low, high = RANGES.get(name, (0, math.inf))
        if isinstance(value, int) and type(value) is type(default) and low <= value <= high:
            setattr(config, name, value)

    screen = saved.get("screen")
    if screen == FOLLOW_ME or (isinstance(screen, str) and screen.isdecimal() and int(screen) >= 1):
        config.screen = screen
    elif type(screen) is int and screen >= 1:
        config.screen = str(screen + 1)

    if saved.get("character") in CHARACTERS:
        config.character = saved["character"]
    elif saved.get("playing_as_boone") is True:
        config.character = "Boone"

    name = saved.get("player_name")
    if isinstance(name, str):
        config.player_name = name_letters(name).strip()[:NAME_LENGTH].rstrip()

    if isinstance(saved.get("asked_access"), str):
        config.asked_access = saved["asked_access"]

    if type(saved.get("beyond_the_game")) is not bool:
        config.beyond_the_game = config.watch_me or config.close_apps or config.shut_down_on_loss

    return config


def save(config: Config) -> None:
    write_json(PATH, asdict(config))
