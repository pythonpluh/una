# // stdlib
from dataclasses import dataclass, field
from datetime import date, datetime
import unicodedata
import getpass
import random
import re

# // modules
from .lines.types import Answer, DeepQuestion, MoodLines, Question, WatchQuestion
from .dialogue import LETTER_WIDTHS
from .memory import DAYS_KEPT, Week
from .lines import LINES, visit
from .watch import Seen, Window
from . import apps

# // constants
SEPARATOR = re.compile(r"\s+(?:[-|–—·•/]|::)\s+")
PLACEHOLDER = re.compile(r"\{(\w+)\}")
UNREAD = re.compile(r"^(?:(?:\(\d+\+?\)|[•●*])(?:\s+|$))+")
INVISIBLE = re.compile("[\u200b-\u200f\u2060\ufeff]")
MORE_PAGES = re.compile(r" and \d+ more pages?(?=$|\s+[-–—]\s+)")
AUDIO_PLAYING = re.compile(r"\s*\U0001f50a|\s+-\s+audio playing(?=$|\s+-\s+)", re.IGNORECASE)
BRACKETS = re.compile(r"\[[^\]]*\]|\([^)]*\)")
BRACKETED_PATH = re.compile(r"\[([^\]]*[\\/][^\]]*)\]")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
UNTITLED = re.compile(
    r"(?:untitled|new tab|new text document|document ?\d+|book ?\d+|presentation ?\d+)\b",
    re.IGNORECASE,
)
WIKI_PAGES = re.compile(
    r"(?:special|category|file|template|help|portal|draft|module|mediawiki|wikipedia|user|user blog|message wall"
    r"|thread|board)(?: talk)?:|talk:|search results|main page",
    re.IGNORECASE,
)
BROWSER_MEDIA = re.compile(
    r"chrom|msedge|brave|vivaldi|opera|thorium|firefox|librewolf|waterfox|floorp|\bzen\b|duckduckgo"
    r"|thebrowsercompany|browser-integration|epiphany|^[0-9a-f]{16}$",
    re.IGNORECASE,
)
TYPOGRAPHY = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "…": "...", "\u00a0": " "})

GAME_ENTRIES = frozenset(
    {
        "minecraft",
        "fortnite",
        "valorant",
        "league",
        "osu",
        "geometry_dash",
        "sims",
        "gacha",
        "social_vr",
        "shooter",
        "horror_game",
        "cozy_game",
        "steam_games",
    }
)
DOCUMENT_ENTRIES = frozenset(
    {
        "code_editor",
        "notepad",
        "game_engine",
        "photoshop",
        "krita",
        "clip_studio",
        "paint",
        "drawing",
        "design",
        "canva",
        "blender",
        "modeling",
        "premiere",
        "video_editor",
        "audacity",
        "fl_studio",
        "music_maker",
        "google_docs",
        "word",
        "excel",
        "powerpoint",
        "notion",
        "notes",
        "pdf",
        "explorer",
        "archive",
        "photos",
        "vlc",
        "video_player",
        "roblox_studio",
    }
)
PAGE_ENTRIES = frozenset(
    {"google", "maps", "ai_chat", "character_chat", "classroom", "canvas", "school_portal", "homework"}
)
EVENT_ENTRIES = frozenset({"dating", "character_chat", "uninstall", "task_manager", "antivirus", "vpn"})
ORDER_ENTRIES = frozenset(
    {
        "discord",
        "chat",
        "telegram",
        "whatsapp",
        "messenger",
        "snapchat",
        "x",
        "instagram",
        "tiktok",
        "reddit",
        "pinterest",
        "social",
        "tumblr",
        "youtube",
        "twitch",
        "netflix",
        "crunchyroll",
        "streaming",
        "video_player",
        "vlc",
        "spotify",
        "apple_music",
        "youtube_music",
        "soundcloud",
        "music_player",
        "steam_games",
        "roblox",
        "roblox_web",
        "minecraft",
        "fortnite",
        "gacha",
        "horror_game",
        "league",
        "osu",
        "shooter",
        "valorant",
        "cozy_game",
        "geometry_dash",
        "sims",
        "social_vr",
        "web_games",
        "chess",
        "fandom",
        "fanfic",
        "manga",
        "character_chat",
        "shopping",
    }
)
ENTRY_SUBJECTS = {"roblox_web": "roblox", "roblox_studio": "roblox", "dogma_wiki": "roblox", "steam_games": "steam"}
CUT_VALUES = frozenset({"message", "clip", "app", "apps"})
SYSTEM_ENTRIES = frozenset(
    {
        "task_manager",
        "uninstall",
        "antivirus",
        "recycle_bin",
        "settings",
        "explorer",
        "calculator",
        "clock",
        "snipping_tool",
        "password_manager",
    }
)
USED_DAY_TIME = 5 * 60
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


# // types


@dataclass(frozen=True)
class SeenApp:
    entry_id: str
    app: str
    name: str | None


@dataclass(frozen=True)
class Habits:
    now: datetime
    hours_on: float
    days_away: int
    usage: dict[Window, float]
    week: Week = field(default_factory=Week)


@dataclass(frozen=True)
class Notice:
    key: str
    group: str
    topic: str
    subject: str
    question: Question | None
    remark: str | None
    order: bool = False
    name: str | None = None
    file: str | None = None
    values: dict[str, str] = field(default_factory=dict)


# // functions


def _split_last(title: str) -> tuple[str, str]:
    separators = list(SEPARATOR.finditer(title))
    if not separators:
        return "", title

    return title[: separators[-1].start()], title[separators[-1].end() :]


def _site(title: str, name_first: bool = True) -> tuple[str, str] | None:
    fields = [field.lower() for field in SEPARATOR.split(title)]
    if fields[-1] == "fandom" and "dogma wiki" in fields:
        return "dogma_wiki", "DOGMA Wiki"

    for entry_id, app, labels in apps.SITE_LABELS:
        if fields[-1] in labels:
            return entry_id, app

    for entry_id, app, phrase in apps.SITE_PHRASES:
        if phrase.search(title):
            return entry_id, app

    if not name_first or len(fields) != 2:
        return None

    for entry_id, app, labels in apps.SITE_LABELS:
        if fields[0] in labels:
            return entry_id, app

    return None


def _document(title: str, app: str) -> str | None:
    path = BRACKETED_PATH.search(title)
    if path is not None:
        return re.split(r"[\\/]", path.group(1).rstrip("\\/"))[-1] or None

    own_label = re.compile(rf"{re.escape(apps.TITLE_LABELS.get(app, app))}(?!\w)", re.IGNORECASE)
    for piece in SEPARATOR.split(title):
        bracketed = re.match(r"\[([^\]]+)\]", piece)
        part = bracketed.group(1) if bracketed else BRACKETS.sub("", piece)
        part = re.sub(r"\s@\s[\d.]+%.*", "", part).strip(" *●•")
        if "\\" in part or re.match(r"file:/|~?/|[a-z]:/", part, re.IGNORECASE):
            part = re.split(r"[\\/]", part.rstrip("\\/"))[-1]

        if part and not own_label.search(part) and not UNTITLED.match(part) and part.lower() not in apps.APP_PAGES:
            return part

    return None


def _name(entry_id: str, app: str, title: str) -> str | None:
    rest, last = _split_last(title)
    label = last.lower()
    page = rest if rest and label in apps.SITE_ENTRY_LABELS.get(entry_id, ()) else None

    if entry_id in DOCUMENT_ENTRIES:
        return _document(page or title, app)

    if entry_id in PAGE_ENTRIES:
        return page if page is not None and page.lower() not in apps.NAVIGATION_PAGES else None

    if entry_id == "steam_games":
        return app

    if entry_id == "discord":
        fields = SEPARATOR.split(title)
        for label_index, name_index in ((0, 1), (-1, -2)):
            if len(fields) > 1 and fields[label_index].lower() == "discord" and fields[name_index].startswith("@"):
                return fields[name_index][1:]

    if entry_id == "telegram" and "telegram" not in title.lower():
        chat = re.sub(r"(?:\s+@\s+.+?)?(?:\s+–)?(?:\s+\(\d+\))?$", "", title)
        return chat if chat.lower() not in ("saved messages", "media viewer") else None

    if entry_id == "gmail" and page is not None:
        subject, account = _split_last(page)
        subject = BRACKETS.sub("", subject).strip()
        return subject if EMAIL.fullmatch(account.strip()) and subject.lower() not in apps.GMAIL_FOLDERS else None

    if entry_id == "youtube" and page is not None:
        return page if not page.startswith("@") and page.lower() not in apps.NAVIGATION_PAGES else None

    if entry_id == "twitch" and page is not None:
        return page if re.fullmatch(r"\w{4,25}", page, re.ASCII) and page.lower() not in apps.NAVIGATION_PAGES else None

    if entry_id in ("fandom", "dogma_wiki") and label == "fandom":
        article = _split_last(rest)[0]
        return article if article and not WIKI_PAGES.match(article) else None

    if entry_id == "wikipedia" and page is not None:
        return page if not WIKI_PAGES.match(page) else None

    if entry_id == "roblox_web" and page is not None:
        experience = clean(BRACKETS.sub("", page), 30)
        return experience if experience is not None and experience.lower() in apps.ROBLOX_EXPERIENCES else None

    if entry_id == "youtube_music" and page is not None and " • " in page:
        return page.split(" • ")[0]

    if entry_id == "spotify":
        song = re.match(r"(.+?) - song(?: and lyrics)? by .+ \| spotify$", title, re.IGNORECASE)
        if song is not None:
            return song.group(1)

        parts = title.split(" - ")
        if label != "spotify" and len(parts) == 2 and not parts[0].lower().startswith("spotify"):
            return parts[1]

    if entry_id == "soundcloud":
        track = re.match(r"(?:stream\s+)?(.+?) by .+? \| .*soundcloud$", title, re.IGNORECASE)
        return track.group(1) if track is not None else None

    if entry_id == "music_player":
        song = re.sub(r"\s*\[foobar2000\]$|\s+-\s+(?:winamp|musicbee)$", "", title, flags=re.IGNORECASE)
        if song == title or " - " not in song:
            return None

        return BRACKETS.sub("", re.sub(r"^\d+\.\s*", "", song)).split(" - ")[-1].strip() or None

    if entry_id == "osu":
        song = re.match(r"osu!\S*\s+-\s+(.+)", title)
        if song is None:
            return None

        return BRACKETS.sub("", song.group(1)).split(" - ")[-1].strip() or None

    if entry_id == "reddit":
        subreddit = re.search(r"\br/\w+", title)
        return subreddit.group(0) if subreddit is not None else None

    if entry_id == "instagram":
        account = re.search(r"\(@([\w.]+)\)", title) or re.match(r"(.+?) on instagram\b", title, re.IGNORECASE)
        return account.group(1) if account is not None else None

    if entry_id == "shopping":
        product = re.match(r"amazon\.com\s*:\s*(.+?)(?:\s+:\s+[^:]+)?$", title, re.IGNORECASE)
        found = product.group(1) if product is not None else page
        return found if found is not None and found.lower() not in apps.NAVIGATION_PAGES else None

    if entry_id in ("streaming", "crunchyroll"):
        show = re.match(r"prime video:\s*(.+)", title, re.IGNORECASE) or re.match(
            r"watch\s+(.+?)(?:\s+online)?$", page or "", re.IGNORECASE
        )
        return show.group(1) if show is not None else None

    if entry_id == "chatgpt":
        opening = SEPARATOR.search(title)
        after_label = opening is not None and title[: opening.start()].lower() == "chatgpt"
        chat = page or (title[opening.end() :] if opening is not None and after_label else None)
        return chat if chat is not None and chat.lower() not in apps.NAVIGATION_PAGES else None

    if entry_id == "github":
        repo = re.search(r"(?:^|\s)[\w.-]+/([\w.-]+)(?=:|\s|$)", title)
        return repo.group(1) if repo is not None else None

    if entry_id == "fanfic":
        story = SEPARATOR.split(title)[0] if title.lower().endswith("[archive of our own]") else page
        if story is None:
            return None

        story = re.sub(r",\s+an? .+ fanfic$|\s+chapter \d+.*$", "", story, flags=re.IGNORECASE)
        return story if story and story.lower() not in apps.NAVIGATION_PAGES else None

    if entry_id == "manga" and page is not None:
        series = _split_last(page)[1]
        return None if re.match(r"(?:ch(?:apter|\.)?|ep(?:isode|\.)?)\s*\d", series, re.IGNORECASE) else series

    if entry_id == "web_games":
        game = SEPARATOR.split(page or title)[0]
        game = re.split(r"\s*\bplay (?:on|it now at)\b", game, flags=re.IGNORECASE)[0]
        game = re.sub(r"\s+by\s+\S.*$", "", game) if app == "itch.io" else game
        own = game.lower() == app.lower() or game.lower() in apps.SITE_ENTRY_LABELS["web_games"]
        return None if own else game or None

    if entry_id == "browser":
        return title if title.lower() not in apps.NAVIGATION_PAGES and not UNTITLED.match(title) else None

    return None


def _spent(seconds: float) -> str | None:
    minutes = int(seconds // 60)
    if minutes < 20:
        return None

    if minutes < 60:
        return f"{minutes} minutes"

    hours = minutes // 60

    return "1 hour" if hours == 1 else f"{hours} hours"


def _joined_names(names: tuple[str, ...]) -> str | None:
    cleaned = list(dict.fromkeys(name for found in names if (name := clean(found, 30, cut=False)) is not None))
    for count in range(min(3, len(cleaned)), 0, -1):
        listed = cleaned[:count]
        joined = listed[0] if count == 1 else f"{', '.join(listed[:-1])} and {listed[-1]}"
        if len(joined) <= 40:
            return joined

    return None


def _fill(line: str, values: dict[str, str]) -> str | None:
    if any(key not in values for key in PLACEHOLDER.findall(line)):
        return None

    return PLACEHOLDER.sub(lambda placeholder: values[placeholder.group(1)], line)


def _filled_question(question: WatchQuestion, values: dict[str, str]) -> Question | None:
    forms = (question["Question"], question.get("NameOnly"), question.get("Fallback"))
    form, text = next(
        (
            (form, filled)
            for form in forms
            if form is not None and (filled := _fill(form, values)) is not None and len(filled) <= 90
        ),
        (None, None),
    )
    if form is None or text is None:
        return None

    answers: list[Answer] = []
    for answer in question["Answers"]:
        button = _fill(answer["Text"], values)
        reply = _fill(answer["Response"], values)
        if button is None or reply is None or len(button) > 38 or len(reply) > 90:
            return None

        filled = Answer(
            Text=button,
            Response=reply,
            ReactionImage=answer["ReactionImage"],
            Result=answer["Result"],
            Effects=answer["Effects"],
        )
        if "Close" in answer:
            filled["Close"] = answer["Close"]

        if "Claim" in answer and (answer["Claim"] != "nobody" or "{name}" in form):
            filled["Claim"] = answer["Claim"]

        if answer.get("BrushOff"):
            filled["BrushOff"] = True

        answers.append(filled)

    return {"Question": text, "Answers": answers}


# // api


def clean(value: str, limit: int, cut: bool = True) -> str | None:
    value = " ".join(UNREAD.sub("", value.strip()).split())
    value = unicodedata.normalize("NFD", value.translate(TYPOGRAPHY))
    value = " ".join("".join(character for character in value if character in LETTER_WIDTHS).split())
    if len(value) > limit and not cut:
        return None

    if len(value) > limit:
        value = f"{value[: limit - 3].rstrip()}..."

    return value or None


def recognise(window: Window) -> SeenApp | None:
    title = UNREAD.sub("", INVISIBLE.sub("", window.title).strip())
    found = next(
        (
            (entry_id, app)
            for entry_id, app, exes, title_pattern in apps.EXE_RULES
            if window.exe in exes and (title_pattern is None or re.search(title_pattern, title, re.IGNORECASE))
        ),
        None,
    )
    if found is None:
        found = next(((entry_id, app) for entry_id, app, exe in apps.EXE_PATTERNS if exe.fullmatch(window.exe)), None)

    folder = f"{window.folder}\\".replace("/", "\\")
    in_library = any(library in folder for library in apps.GAME_LIBRARIES) and "\\epic games\\launcher\\" not in folder
    if found is None and in_library:
        found = next(
            (
                (entry_id, app)
                for entry_id, app, _, _ in apps.EXE_RULES
                if entry_id in GAME_ENTRIES and title.lower().startswith(app.lower())
            ),
            ("steam_games", title),
        )

    if found is None and window.exe in apps.BROWSERS:
        # // tab
        page, browser = _split_last(title)
        if browser.lower() in apps.BROWSER_NAMES:
            title = page

        title = MORE_PAGES.sub("", title)
        title = AUDIO_PLAYING.sub("", title)
        found = _site(title)
        if found is None and SEPARATOR.search(title):
            title = _split_last(title)[0]
            found = _site(title, name_first=browser.lower() == "microsoft edge")

        if found is None:
            found = ("browser", "Opera GX" if "opera gx" in window.folder else apps.BROWSERS[window.exe])

    if found is None:
        return None

    entry_id, app = found
    name = _name(entry_id, app, title)
    private = name is not None and (EMAIL.search(name) is not None or name.lower() == getpass.getuser().lower())

    return SeenApp(entry_id=entry_id, app=app, name=None if private else name)


def notices(seen: Seen, habits: Habits, mood: str, close_apps: bool = False) -> list[Notice]:
    used: dict[tuple[str, str], float] = {}
    used_names: dict[tuple[str, str], dict[str, float]] = {}
    for window, seconds in habits.usage.items():
        app = recognise(window)
        if app is None:
            continue

        used[app.entry_id, app.app] = used.get((app.entry_id, app.app), 0.0) + seconds
        if app.name is not None:
            names = used_names.setdefault((app.entry_id, app.app), {})
            names[app.name] = names.get(app.name, 0.0) + seconds

    open_apps: dict[str, tuple[int, SeenApp, float]] = {}
    for index, window in enumerate(seen.windows):
        app = recognise(window)
        if app is not None and app.entry_id not in open_apps:
            open_apps[app.entry_id] = (index, app, used.get((app.entry_id, app.app), 0.0))

    # // apps
    topics: list[tuple[str, str, str | None, dict[str, str | None]]] = []
    front_index = 0 if seen.window is not None else None
    ordered = sorted(open_apps.values(), key=lambda open_app: (open_app[0] != front_index, -open_app[2], open_app[0]))
    roblox_game = seen.roblox_game
    for _, app, seconds in ordered:
        topic = f"app:{app.entry_id}"
        name = app.name
        if app.entry_id == "roblox" and roblox_game is not None and roblox_game.in_dogma:
            topic = "dogma"
        elif app.entry_id == "roblox" and roblox_game is not None:
            name = roblox_game.name

        topics.append((topic, "app", app.entry_id, {"app": app.app, "name": name, "spent": _spent(seconds)}))

    top = max(used, key=used.__getitem__) if used else None
    if top is not None and used[top] >= 30 * 60:
        names = used_names.get(top, {})
        top_name = max(names, key=names.__getitem__) if names else None
        if top_name is not None and (top[0] in ("steam_games", "discord") or top_name.lower() == top[1].lower()):
            top_name = None

        topics.append(("usage", "usage", top[0], {"app": top[1], "spent": _spent(used[top]), "name": top_name}))

    open_names = list(dict.fromkeys(cleaned for _, app, _ in ordered if (cleaned := clean(app.app, 30)) is not None))
    if len(seen.windows) >= 4 and len(open_names) >= 2:
        listed = open_names[:3]
        apps = f"{', '.join(listed[:-1])} and {listed[-1]}"
        topics.append(("open", "open", None, {"apps": apps, "count": str(len(open_names))}))

    # // seen
    if seen.dm is not None:
        topics.append(("dm", "dm", None, {"name": seen.dm.name, "message": seen.dm.message}))

    chat = seen.group
    if chat is not None and chat.server:
        chat_values = {"server": chat.name, "channel": chat.channel, "name": chat.sender, "message": chat.message}
        topics.append(("server", "server", None, chat_values))
    elif chat is not None:
        group_name = chat.name if chat.name is not None and ", " not in chat.name else None
        topics.append(("group", "group", None, {"group": group_name, "name": chat.sender, "message": chat.message}))

    voice = seen.voice
    if voice is not None:
        names = _joined_names(voice.names)
        topics.append(("voice", "voice", None, {"channel": voice.channel, "name": voice.person, "names": names}))
        if voice.sharing:
            topics.append(("share", "voice", None, {"channel": voice.channel, "names": names}))

    if seen.clip is not None:
        topics.append(("clipboard", "clipboard", None, {"clip": seen.clip}))

    if seen.files:
        fitting = [file for file in seen.files if clean(file, 30, cut=False) is not None]
        topics.append(("file", "file", None, {"file": random.choice(fitting or seen.files)}))

    playing = seen.playing
    if playing is not None and not playing.video and BROWSER_MEDIA.search(playing.app_id) is None:
        topics.append(("playing", "playing", None, {"title": playing.title, "artist": playing.artist}))

    # // habits
    if 1 <= habits.now.hour < 5:
        topics.append(("habit:late_night", "habit", None, {"time": f"{habits.now.hour}:{habits.now.minute:02d}"}))

    if habits.hours_on >= 6:
        topics.append(("habit:long_day", "habit", None, {"hours": str(int(habits.hours_on))}))

    if seen.battery is not None and seen.battery <= 20:
        topics.append(("habit:low_battery", "habit", None, {"percent": str(seen.battery)}))

    if habits.days_away >= 2:
        topics.append(("habit:back", "habit", None, {"days": str(habits.days_away)}))

    # // week
    today = habits.now.date()
    recent = {day: kept for day, kept in habits.week.days.items() if 0 <= (today - day).days < DAYS_KEPT}
    app_days: dict[tuple[str, str], list[date]] = {}
    app_seconds: dict[tuple[str, str], float] = {}
    last_used: dict[tuple[str, str], date] = {}
    person_days: dict[str, list[date]] = {}
    for day, kept in sorted(recent.items()):
        for used_app, seconds in kept.apps.items():
            last_used[used_app] = day
            if seconds >= USED_DAY_TIME and used_app[0] not in SYSTEM_ENTRIES:
                app_days.setdefault(used_app, []).append(day)
                app_seconds[used_app] = app_seconds.get(used_app, 0.0) + seconds

        for name in kept.people:
            person_days.setdefault(name, []).append(day)

    habit = max(app_days, key=lambda used_app: (len(app_days[used_app]), app_seconds[used_app]), default=None)
    if habit is not None and len(app_days[habit]) >= 5:
        topics.append(("week:app", "habit", habit[0], {"app": habit[1], "days": str(len(app_days[habit]))}))

    person = max(person_days, key=lambda name: (len(person_days[name]), person_days[name][-1]), default=None)
    if person is not None and len(person_days[person]) >= 3:
        topics.append(("week:person", "habit", None, {"name": person, "days": str(len(person_days[person]))}))

    nights = sum(kept.late_night for kept in recent.values())
    if nights >= 3:
        topics.append(("week:late", "habit", None, {"nights": str(nights)}))

    dropped = [
        used_app
        for used_app, days in app_days.items()
        if len(days) >= 3 and (today - last_used[used_app]).days >= 2 and used_app[0] not in open_apps
    ]
    gone = max(dropped, key=lambda used_app: (len(app_days[used_app]), last_used[used_app]), default=None)
    if gone is not None:
        topics.append(("week:gone", "habit", gone[0], {"app": gone[1], "day": WEEKDAYS[last_used[gone].weekday()]}))

    # // lines
    found: list[Notice] = []
    for topic, group, named_entry, seen_values in topics:
        entry_id = topic.removeprefix("app:")
        subject = ENTRY_SUBJECTS.get(named_entry, named_entry) if named_entry is not None else topic
        can_order = group == "app" and close_apps and entry_id in ORDER_ENTRIES
        orders = visit.CLOSE_ORDERS.get(mood, []) if can_order else []
        if topic not in LINES and not orders:
            continue

        values: dict[str, str] = {}
        for key, value in seen_values.items():
            limit = 40 if key in ("message", "names") else 90 if key == "apps" else 30
            cleaned = clean(value, limit, key in CUT_VALUES) if value is not None else None
            if cleaned is not None:
                values[key] = cleaned

        lines = LINES[topic][mood] if topic in LINES else MoodLines(Questions=[], Remarks=[])
        file = seen_values.get("file")
        no_message = topic == "dm" and seen_values["message"] is None
        for index, question in enumerate(lines["Questions"]):
            if no_message and "{message}" in question["Question"]:
                continue

            filled = _filled_question(question, values)
            if filled is not None:
                key = f"{topic}:{mood}:{index}"
                name = values.get("name")
                notice = Notice(
                    key=key,
                    group=group,
                    topic=topic,
                    subject=subject,
                    question=filled,
                    remark=None,
                    name=name,
                    file=file,
                    values=values,
                )
                found.append(notice)

        for index, remark in enumerate(lines["Remarks"]):
            filled = _fill(remark, values)
            if filled is not None and len(filled) <= 90:
                key = f"{topic}:{mood}:remark:{index}"
                found.append(
                    Notice(key=key, group=group, topic=topic, subject=subject, question=None, remark=filled, file=file)
                )

        for index, order in enumerate(orders):
            filled = _filled_question(WatchQuestion(**order), values)
            if filled is not None:
                key = f"order:{entry_id}:{mood}:{index}"
                found.append(
                    Notice(key=key, group=group, topic=topic, subject=subject, question=filled, remark=None, order=True)
                )

    return found


def fill_deeper(question: DeepQuestion, values: dict[str, str]) -> tuple[str, Question] | None:
    intro = _fill(question["Intro"], values)
    filled = _filled_question(question, values)
    if intro is None or len(intro) > 90 or filled is None:
        return None

    for answer in filled["Answers"]:
        answer.pop("Close", None)

    return intro, filled


def name_greetings(mood: str, name: str) -> list[str]:
    you = clean(name, 30)
    if you is None:
        return []

    return [line.replace("{you}", you) for line in visit.NAME_GREETINGS[mood]]
