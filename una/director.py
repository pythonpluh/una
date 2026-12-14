# // stdlib
from dataclasses import asdict, dataclass, replace
from datetime import date, datetime, timedelta
from pathlib import Path
import unicodedata
import hashlib
import ctypes
import random
import time
import sys
import re

# // modules
from .files import FOLDER, read_json, write_json
from .watch import Seen, Voice, Window, forget_clip
from .lines import beyond, call, game, her_pc, visit
from .roblox import Signal, scheduler
from .dialogue import LETTER_WIDTHS
from .lines.types import Question
from . import watch_questions
from .config import Config
from .client import Client
from .memory import Week
from .bags import Bags
from . import lines
from . import data

# // constants (im so sorry for dis big ass constant set)
STAT_NAMES = ("Happiness", "Passion", "Anger", "Sadness")
SAVE_PATH = FOLDER / "save.json"

STAT_DECAY_PER_HOUR = 0.10
GIFT_REQUEST_CHANCE = 0.2
INLOVE_GIFT_CHANCE = 1 / 3
CHEAT_SUCCESS_CHANCE = 0.5
HEART_REGROW_TIME = 2 * 60 * 60
WATCH_QUESTION_CHANCE = 0.6
MENTION_INTERVAL = 2 * 60 * 60
MENTIONS_PER_DAY = 3
CLOSE_ORDER_CHANCE = 1 / 3
EVENT_VISIT_INTERVAL = 60 * 60
DISCORD_TOPICS = frozenset({"dm", "voice", "share", "group", "server"})
LIE_CHECK_DELAY = 60
ORDER_LIFETIME = 30 * 60
CHECKUP_INTERVAL = 2 * 60
CHECKUP_ANGER = 20
REPEAT_KILL_TIME = 24 * 60 * 60
CALL_AGAIN_TIME = 10 * 60
JUST_LEFT_TIME = 2 * 60
LATE_CALL_HOURS = range(0, 5)
CALL_QUESTION_CHANCE = 0.5
LOW_HEART_CHANCE = 0.5
REFUSE_CHANCE = 1 / 3
REFUSE_INTERVAL = 10 * 60
SLOW_BURN_ANGER = 25
CALM_MOODS = frozenset({"Neutral", "Happy", "InLove"})
BOILING_ANGER = 35
UNSETTLED_CHANCE = 1 / 5
FOLLOW_UP_CHANCE = 1 / 3
GIFT_FOLLOW_UP_CHANCE = 1 / 3
BACKGROUND_APP_CHANCE = 1 / 4
LATE_NIGHT_HOURS = range(2, 5)
SLEEP_CLAIM_HOURS = (22, 23, 0, 1, 2, 3, 4)
SLEEP_CHECK_DELAY = 45 * 60
SLEEP_CLAIM_LIFETIME = 6 * 60 * 60
CHEATING_ENTRIES = frozenset({"dating", "character_chat"})
NEW_FRIENDS_KEPT = 3
DAY_TIME = 24 * 60 * 60
SEARCH_STREAK = 3
BEDTIME_LOCK_DELAY = 15 * 60

# // types


@dataclass
class Order:
    entry_id: str
    given_at: float
    check_at: float | None
    seen_closed: bool
    promised: bool = True
    spent: bool = False


@dataclass(frozen=True)
class Checkup:
    entry_id: str
    type: str
    app: str


@dataclass
class Claim:
    type: str
    made_at: float
    day: str
    name: str | None = None
    caught_in_front: bool = False

    broken: bool = False
    app: str | None = None


@dataclass
class Conversation:
    topic: str | None
    game_key: str | None
    values: dict[str, str]

    rounds: int
    mood: str
    round: int = 1


# // functions


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value) <= sys.float_info.max


def _entry_id(topic: str) -> str | None:
    if topic in DISCORD_TOPICS:
        return "discord"

    return topic.removeprefix("app:") if topic.startswith("app:") else None


def _digest(text: str) -> str:
    return hashlib.sha256(text.lower().encode()).hexdigest()[:16]


def _booted_at() -> float | None:
    if sys.platform == "win32":
        kernel32 = ctypes.windll.kernel32
        kernel32.GetTickCount64.restype = ctypes.c_uint64

        return time.time() - kernel32.GetTickCount64() / 1000

    if sys.platform == "darwin":
        boot_time = (ctypes.c_long * 2)()
        size = ctypes.c_size_t(ctypes.sizeof(boot_time))
        sysctl = ctypes.CDLL(None).sysctlbyname
        if sysctl(b"kern.boottime", boot_time, ctypes.byref(size), None, ctypes.c_size_t(0)) != 0:
            return None

        return float(boot_time[0])

    try:
        stat = Path("/proc/stat").read_text()
    except OSError:
        return None

    found = re.search(r"^btime (\d+)$", stat, re.MULTILINE)

    return float(found.group(1)) if found is not None else None


def _today() -> str:
    return datetime.fromtimestamp(time.time()).date().isoformat()


def _night() -> str:
    return (datetime.fromtimestamp(time.time()) - timedelta(hours=12)).date().isoformat()


def _caught(claim: Claim, cheating_app: str | None, person: str | None) -> bool:
    if claim.type == "nobody":
        return person is not None and person.casefold() == (claim.name or "").casefold()

    return claim.type == "only_you" and cheating_app is not None


# // api


class Director:
    def __init__(self, config: Config, save_path: Path = SAVE_PATH):
        self.config = config
        self.save_path = save_path

        self.full_hearts = self.max_hearts
        self.hearts = self.max_hearts
        self.next_heart_at: float | None = None
        self.lost = False

        self.stats = {name: 0.0 for name in STAT_NAMES}
        self.enraged = False
        self.last_seen_at = time.time()
        self.asked_questions: list[list] = []
        self.encounter: dict = {}

        self.day = date.today().isoformat()
        self.hours_on = 0.0
        self.days_away = 0
        self.asked_notices: list[str] = []
        self.mentioned_at: dict[str, float] = {}
        self.mentions_today: dict[str, int] = {}
        self.named_files: set[str] = set()
        self.usage: dict[Window, float] = {}
        self.week = Week()
        self.last_event_visit_at: float | None = None
        self.last_share_visit_at: float | None = None

        self.you: str | None = None
        self.front_window: Window | None = None
        self.asked_topic: str | None = None
        self.asked_name: str | None = None
        self.claims: list[Claim] = []
        self.orders: list[Order] = []
        self.let_go_entries: set[str] = set()
        self.last_checkup_at: float | None = None
        self.closing_entry: str | None = None

        self.friends: set[str] = set()
        self.new_friends: list[str] = []
        self.dm_list_read = False

        self.running = False
        self.last_run_at: float | None = None
        self.killed = False
        self.kills: list[float] = []
        self.cut_off = False
        self.revived = False
        self.ignore_streak = 0
        self.calls: list[float] = []
        self.bags = Bags()
        self.last_left_at: float | None = None
        self.last_refusal_at: float | None = None
        self.last_visit_config = replace(config)

        self.next_visit_unsettled = False
        self.can_follow_up = False
        self.follow_up_type: str | None = None
        self.conversation: Conversation | None = None
        self.cheat_caught = False

        self.caught_claim: Claim | None = None
        self.pc_action: str | None = None
        self.pc_target: str | None = None
        self.asked_entry: str | None = None
        self.searched_day: str | None = None
        self.file_shown_day: str | None = None
        self.bedtime_night: str | None = None
        self.lock_at: float | None = None
        self.notification_day: str | None = None
        self.notifications_sent = 0
        self.notifications_wanted = 0

        self.client: Client | None = None
        self.died = Signal()
        self.closing = Signal()
        self._load()

    def _load(self):
        saved = read_json(self.save_path)
        if not isinstance(saved, dict):
            return

        stats = saved.get("stats")
        if isinstance(stats, dict):
            self.stats = {name: float(stats[name]) if _is_number(stats.get(name)) else 0.0 for name in STAT_NAMES}

        self.enraged = saved.get("enraged") is True

        if _is_number(saved.get("last_seen_at")):
            self.last_seen_at = float(saved["last_seen_at"])

        hearts = saved.get("hearts")
        if type(hearts) is int and hearts >= 0:
            self.hearts = min(hearts, self.max_hearts)
            self.lost = self.hearts == 0

        if _is_number(saved.get("next_heart_at")):
            self.next_heart_at = float(saved["next_heart_at"])

        asked = saved.get("asked_questions")
        if isinstance(asked, list):
            self.asked_questions = [
                entry
                for entry in asked
                if isinstance(entry, list)
                and len(entry) >= 2
                and entry[2:] in ([], ["Beyond"])
                and entry[0] in game.QUESTIONS
                and type(entry[1]) is int
            ]

        if _is_number(saved.get("last_event_visit_at")):
            self.last_event_visit_at = float(saved["last_event_visit_at"])

        if _is_number(saved.get("last_share_visit_at")):
            self.last_share_visit_at = float(saved["last_share_visit_at"])

        self.running = saved.get("running") is True
        self.killed = saved.get("killed") is True
        self.cut_off = saved.get("cut_off") is True
        self.revived = saved.get("revived") is True

        kills = saved.get("kills")
        if isinstance(kills, list):
            self.kills = [float(kill) for kill in kills if _is_number(kill)]

        streak = saved.get("ignore_streak")
        if type(streak) is int and streak >= 0:
            self.ignore_streak = streak

        if _is_number(saved.get("last_run_at")):
            self.last_run_at = float(saved["last_run_at"])
            days = int((time.time() - self.last_run_at) // DAY_TIME)
            self.days_away = days if days >= 2 else 0

        days_away = saved.get("days_away")
        if type(days_away) is int and days_away >= 2 and self.config.can_watch:
            self.days_away = max(self.days_away, days_away)

        if _is_number(saved.get("last_checkup_at")):
            self.last_checkup_at = float(saved["last_checkup_at"])

        for name in ("searched_day", "file_shown_day", "bedtime_night", "notification_day"):
            if isinstance(saved.get(name), str):
                setattr(self, name, saved[name])

        for name in ("notifications_sent", "notifications_wanted"):
            if type(saved.get(name)) is int and saved[name] >= 0:
                setattr(self, name, saved[name])

        orders = saved.get("orders")
        if isinstance(orders, list) and self.config.can_watch:
            self.orders = [
                Order(
                    entry_id=order["entry_id"],
                    given_at=float(order["given_at"]),
                    check_at=float(order["check_at"]) if _is_number(order.get("check_at")) else None,
                    seen_closed=order.get("seen_closed") is True,
                    promised=order.get("promised") is not False,
                    spent=order.get("spent") is True,
                )
                for order in orders
                if isinstance(order, dict)
                and isinstance(order.get("entry_id"), str)
                and _is_number(order.get("given_at"))
            ]

        if isinstance(saved.get("you"), str) and self.config.can_watch:
            self.you = saved["you"]

        friends = saved.get("friends")
        if isinstance(friends, list) and self.config.can_watch:
            self.friends = {digest for digest in friends if isinstance(digest, str)}

        new_friends = saved.get("new_friends")
        if isinstance(new_friends, list) and self.config.can_watch:
            names = (watch_questions.clean(name, 30, cut=False) for name in new_friends if isinstance(name, str))
            self.new_friends = [name for name in names if name is not None][:NEW_FRIENDS_KEPT]

        self.dm_list_read = saved.get("dm_list_read") is True and self.config.can_watch

        mentioned = saved.get("mentioned_at")
        if isinstance(mentioned, dict) and self.config.can_watch:
            self.mentioned_at = {subject: float(at) for subject, at in mentioned.items() if _is_number(at)}

        week = saved.get("week")
        for kept in week if isinstance(week, list) and self.config.can_watch else []:
            if not isinstance(kept, dict) or not isinstance(kept.get("day"), str):
                continue

            try:
                day = date.fromisoformat(kept["day"])
            except ValueError:
                continue

            apps = kept.get("apps")
            for used in apps if isinstance(apps, list) else []:
                named = isinstance(used, dict) and all(isinstance(used.get(key), str) for key in ("entry_id", "app"))
                if named and _is_number(used.get("seconds")) and 0 < used["seconds"] <= 24 * 60 * 60:
                    self.week.add_usage(day, used["entry_id"], used["app"][:30], float(used["seconds"]))

            people = kept.get("people")
            for name in people if isinstance(people, list) else []:
                if isinstance(name, str) and name:
                    self.week.add_person(day, name[:30])

            if kept.get("late_night") is True:
                self.week.add_late_night(day)

        self.week.drop_old(date.today())

        if saved.get("day") != self.day:
            return

        if _is_number(saved.get("hours_on")):
            self.hours_on = max(0.0, float(saved["hours_on"]))

        noticed = saved.get("asked_notices")
        if isinstance(noticed, list):
            self.asked_notices = [key for key in noticed if isinstance(key, str)]

        mentions = saved.get("mentions_today")
        if isinstance(mentions, dict) and self.config.can_watch:
            self.mentions_today = {
                subject: count for subject, count in mentions.items() if type(count) is int and count > 0
            }

        named = saved.get("named_files")
        if isinstance(named, list) and self.config.can_watch:
            self.named_files = {digest for digest in named if isinstance(digest, str)}

        let_go = saved.get("let_go_entries")
        if isinstance(let_go, list) and self.config.can_watch:
            self.let_go_entries = {entry_id for entry_id in let_go if isinstance(entry_id, str)}

        usage = saved.get("usage")
        if not isinstance(usage, list) or not self.config.can_watch:
            return

        for used in usage:
            has_window = isinstance(used, dict) and all(
                isinstance(used.get(key), str) for key in ("exe", "folder", "title")
            )
            if has_window and _is_number(used.get("seconds")) and 0 < used["seconds"] <= 24 * 60 * 60:
                window = Window(exe=used["exe"], folder=used["folder"], title=used["title"])
                self._count_usage(window, float(used["seconds"]))

    def _roll_day(self):
        today = date.today()
        if today.isoformat() == self.day:
            return

        self.day = today.isoformat()
        self.hours_on = 0.0
        self.asked_notices = []
        self.mentions_today = {}
        self.named_files = set()
        self.usage = {}
        self.let_go_entries = set()
        self.week.drop_old(today)

        now = time.time()
        self.mentioned_at = {
            subject: at for subject, at in self.mentioned_at.items() if 0 <= now - at < MENTION_INTERVAL
        }

    def _count_usage(self, window: Window, seconds: float) -> None:
        window = replace(window, title=window.title[:200])
        self.usage[window] = self.usage.get(window, 0.0) + seconds
        if len(self.usage) > 300:
            del self.usage[min(self.usage, key=self.usage.__getitem__)]

    def _regrow_hearts(self):
        self.hearts = min(self.hearts, self.max_hearts)
        if self.hearts == self.max_hearts or self.lost:
            self.next_heart_at = None

            return

        now = time.time()
        if self.next_heart_at is None or self.next_heart_at > now + HEART_REGROW_TIME:
            self.next_heart_at = now + HEART_REGROW_TIME
        elif now >= self.next_heart_at:
            grown = int((now - self.next_heart_at) // HEART_REGROW_TIME) + 1
            self.hearts = min(self.hearts + grown, self.max_hearts)
            self.next_heart_at = self.next_heart_at + grown * HEART_REGROW_TIME

        if self.hearts == self.max_hearts:
            self.next_heart_at = None

    def _show_hearts(self):
        if self.client is not None:
            self.client.heart_health.update(self.hearts, self.max_hearts)

    def _change_hearts(self, change: int):
        self.hearts = min(max(0, self.hearts + change), self.max_hearts)
        self.lost = self.hearts == 0

        if self.hearts == self.max_hearts:
            self.next_heart_at = None
        elif self.next_heart_at is None:
            self.next_heart_at = time.time() + HEART_REGROW_TIME

        self.save()
        self._show_hearts()
        if self.hearts == 0:
            self.died.fire()

    def _whole_stats(self):
        return {name: int(round(value)) for name, value in self.stats.items()}

    def _pick_question(self, mood):
        moods = (mood, "Happy") if mood == "InLove" else (mood,)
        pool = [[name, number] for name in moods for number in range(1, len(game.QUESTIONS[name]) + 1)]
        if self.config.beyond_the_game:
            pool += [[name, number, "Beyond"] for name in moods for number in range(1, len(beyond.QUESTIONS[name]) + 1)]

        fresh = [entry for entry in pool if entry not in self.asked_questions]
        question = random.choice(fresh) if fresh else next(entry for entry in self.asked_questions if entry in pool)
        self.asked_questions = [entry for entry in self.asked_questions if entry != question] + [question]

        return question

    def _fresh_notices(self, found: list[watch_questions.Notice], event: bool = False) -> list[watch_questions.Notice]:
        apps_listed = any(key.startswith("open:") for key in self.asked_notices)
        now = time.time()
        ordered = {order.entry_id for order in self.orders if 0 <= now - order.given_at < ORDER_LIFETIME}
        ordered |= self.let_go_entries
        cooling_down = {subject for subject, at in self.mentioned_at.items() if 0 <= now - at < MENTION_INTERVAL}
        said_enough = {subject for subject, count in self.mentions_today.items() if count >= MENTIONS_PER_DAY}

        return [
            notice
            for notice in found
            if notice.key not in self.asked_notices
            and (event or notice.subject not in cooling_down)
            and notice.subject not in said_enough
            and not (apps_listed and notice.topic == "open")
            and not (
                _entry_id(notice.topic) in ordered
                and notice.question is not None
                and any("Close" in answer for answer in notice.question["Answers"])
            )
        ]

    def _pick_notice(self, found: list[watch_questions.Notice], event: bool = False) -> watch_questions.Notice | None:
        fresh = self._fresh_notices(found, event)
        groups = list(dict.fromkeys(notice.group for notice in fresh))
        if not groups:
            return None

        others = [group for group in groups if group != "app"]
        group = "app" if "app" in groups and (not others or random.random() < 0.5) else random.choice(others)
        in_group = [notice for notice in fresh if notice.group == group]
        if group == "app":
            topics = list(dict.fromkeys(notice.topic for notice in in_group))
            background = len(topics) > 1 and random.random() < BACKGROUND_APP_CHANCE
            topic = random.choice(topics[1:]) if background else topics[0]
            in_group = [notice for notice in in_group if notice.topic == topic]
            orders = [notice for notice in in_group if notice.order]
            rest = [notice for notice in in_group if not notice.order]
            in_group = orders if orders and (not rest or random.random() < CLOSE_ORDER_CHANCE) else rest

        notice = random.choice(in_group)
        now = time.time()
        self.asked_notices.append(notice.key)
        self.mentioned_at[notice.subject] = now
        self.mentions_today[notice.subject] = self.mentions_today.get(notice.subject, 0) + 1
        if notice.file is not None:
            self.named_files.add(_digest(notice.file))

        if notice.topic == "habit:back":
            self.days_away = 0

        if notice.topic == "clipboard":
            forget_clip()

        return notice

    def _notices(self, seen: Seen) -> list[watch_questions.Notice]:
        habits = watch_questions.Habits(
            now=datetime.now(),
            hours_on=self.hours_on,
            days_away=self.days_away,
            usage=dict(self.usage),
            week=self.week,
        )
        files = tuple(file for file in seen.files if _digest(file) not in self.named_files)

        return watch_questions.notices(replace(seen, files=files), habits, self.mood, self.config.can_close_apps)

    def _reply(self, message):
        if self.client is not None:
            self.client.result_event.fire(message)

    def _take_order(self, number: int) -> None:
        question = self.encounter.get("Question")
        close = question["Answers"][number - 1].get("Close") if question is not None else None
        entry_id = _entry_id(self.asked_topic or "")
        enraged = self.encounter.get("QuestionMood") == "Enraged"
        if close is None or entry_id is None or not enraged or not self.config.can_watch:
            return

        now = time.time()
        closing = close == "now" and self.config.can_close_apps
        check_at = None if closing else now + LIE_CHECK_DELAY
        self.orders = [order for order in self.orders if order.entry_id != entry_id]
        self.orders.append(
            Order(entry_id=entry_id, given_at=now, check_at=check_at, seen_closed=False, promised=close == "later")
        )
        self.closing_entry = entry_id if closing else None
        self.save()

    def _spend_order(self, entry_id: str) -> None:
        for order in self.orders:
            if order.entry_id == entry_id:
                order.spent = True

        self.let_go_entries.add(entry_id)
        self.save()

    def _take_claim(self, number: int) -> None:
        question = self.encounter.get("Question")
        if question is None and "QuestionIndex" in self.encounter:
            questions = beyond.QUESTIONS if self.encounter.get("Beyond") else game.QUESTIONS
            question = questions[self.encounter["QuestionMood"]][self.encounter["QuestionIndex"] - 1]

        claim = question["Answers"][number - 1].get("Claim") if question is not None else None
        late = datetime.now().hour in SLEEP_CLAIM_HOURS
        if claim is None or not self.config.can_watch or (claim == "sleep" and not late):
            return

        name = self.asked_name if claim == "nobody" else None
        made = self.make_claim(claim, name)
        front = watch_questions.recognise(self.front_window) if self.front_window is not None else None
        cheating_app = front.app if front is not None and front.entry_id in CHEATING_ENTRIES else None
        dm_name = front.name if front is not None and front.entry_id == "discord" else None
        person = watch_questions.clean(dm_name, 30, cut=False) if dm_name is not None else None
        made.caught_in_front = _caught(made, cheating_app, person)

    def _check_claims(
        self, window: Window | None = None, app: watch_questions.SeenApp | None = None, dm_name: str | None = None
    ) -> None:
        now = time.time()
        self.claims = [
            claim
            for claim in self.claims
            if (0 <= now - claim.made_at < SLEEP_CLAIM_LIFETIME if claim.type == "sleep" else claim.day == self.day)
        ]
        person = watch_questions.clean(dm_name, 30, cut=False) if dm_name is not None else None
        cheating_app = app.app if app is not None and app.entry_id in CHEATING_ENTRIES else None
        for claim in self.claims:
            if claim.broken:
                continue

            if claim.type == "sleep":
                if now - claim.made_at >= SLEEP_CHECK_DELAY:
                    self.break_claim(claim)

                continue

            if window is None:
                continue

            caught = _caught(claim, cheating_app, person)
            if caught and not claim.caught_in_front:
                self.break_claim(claim, cheating_app if claim.type == "only_you" else None)

            claim.caught_in_front = caught

    def _meet_friends(self, seen: Seen) -> None:
        silent = not self.dm_list_read
        for name in seen.friends:
            friend = watch_questions.clean(name, 30, cut=False)
            if friend is None or _digest(friend) in self.friends:
                continue

            self.friends.add(_digest(friend))
            if not silent and len(self.new_friends) < NEW_FRIENDS_KEPT:
                self.new_friends.append(friend)

        self.dm_list_read = self.dm_list_read or seen.dm_list_read

    def _pick_opener(self, mood: str, called: bool, back: bool) -> str | None:
        if self.killed:
            killed_lines = visit.REPEAT_KILLED_LINES if len(self.kills) >= 2 else visit.KILLED_LINES
            return random.choice(killed_lines[mood])

        if self.cut_off:
            return random.choice(visit.CUT_OFF_LINES[mood])

        if self.revived:
            return self.bags.draw(visit.REVIVED_LINES)

        if back:
            return self.bags.draw(visit.BACK_LINES[mood])

        broken = next((claim for claim in self.claims if claim.broken), None)
        if broken is not None:
            self.claims.remove(broken)
            lies = [
                line
                for line in visit.LIE_LINES[broken.type][mood]
                if ("{name}" not in line or broken.name) and ("{app}" not in line or broken.app)
            ]
            if lies:
                self.caught_claim = broken

                return self.bags.draw(lies).replace("{name}", broken.name or "").replace("{app}", broken.app or "")

        if self.new_friends and visit.NEW_FRIEND_LINES[mood]:
            return self.bags.draw(visit.NEW_FRIEND_LINES[mood]).replace("{name}", self.new_friends.pop(0))

        last = self.last_visit_config
        if last.volume > 0 and self.config.volume == 0:
            return self.bags.draw(visit.SETTINGS_LINES["volume"])

        if self.config.visit_minutes - last.visit_minutes >= 10:
            return self.bags.draw(visit.SETTINGS_LINES["visit_minutes"])

        if last.watch_me and not self.config.watch_me:
            return self.bags.draw(visit.SETTINGS_LINES["watch_me"])

        if last.close_apps and not self.config.close_apps:
            return self.bags.draw(visit.SETTINGS_LINES["close_apps"])

        if last.use_pc and not self.config.use_pc:
            return self.bags.draw(her_pc.TURNED_OFF_LINES)

        now = time.time()
        if called and len(self.calls) >= 3:
            return self.bags.draw(visit.CALLED_AGAIN_LINES[mood])

        if called and self.last_left_at is not None and 0 <= now - self.last_left_at < JUST_LEFT_TIME:
            return self.bags.draw(visit.JUST_LEFT_LINES[mood])

        if called and datetime.fromtimestamp(now).hour in LATE_CALL_HOURS:
            return self.bags.draw(visit.LATE_CALL_LINES[mood])

        if called:
            return self.bags.draw(visit.CALLED_LINES[mood])

        if self.hearts == 1 and random.random() < LOW_HEART_CHANCE:
            return self.bags.draw(visit.LOW_HEART_LINES[mood])

        return None

    def _slow_burning(self) -> bool:
        return self.config.beyond_the_game and self.anger >= SLOW_BURN_ANGER and self.mood != "Enraged"

    def _deeper_questions(self, conversation: Conversation, mood: str) -> list[tuple[str, str, Question]]:
        if conversation.topic is not None:
            pool = lines.TOPIC_DEEPER.get(conversation.topic, {}).get(mood, [])
            source = f"{conversation.topic}:{mood}"
        elif conversation.game_key is not None:
            asked_in = conversation.game_key.split(":")[1]
            fits = asked_in == mood or {asked_in, mood} <= CALM_MOODS
            pool = lines.GAME_DEEPER.get(conversation.game_key, [])[: conversation.round] if fits else []
            source = conversation.game_key
        else:
            return []

        found = []
        for index, question in enumerate(pool):
            key = f"deep:{source}:{index}"
            filled = watch_questions.fill_deeper(question, conversation.values)
            if filled is not None and key not in self.asked_notices:
                found.append((key, *filled))

        return found

    def _next_round(self, conversation: Conversation, mood: str) -> tuple[dict, str | None] | None:
        deeper = self._deeper_questions(conversation, mood) if conversation.round < conversation.rounds else []
        if not deeper:
            sign_offs = visit.SIGN_OFF_LINES[mood]
            if conversation.round < 2 or not sign_offs:
                return None

            return {"Type": "SignOff", "Line": self.bags.draw(sign_offs)}, None

        conversation.round += 1
        conversation.mood = mood
        self.conversation = conversation
        if conversation.round == conversation.rounds:
            if mood == "InLove" and self.hearts < self.max_hearts and random.random() < INLOVE_GIFT_CHANCE:
                return {"Type": "InLoveGift", "GiftType": "Heart"}, None

            if self.hearts >= 2 and random.random() < GIFT_REQUEST_CHANCE:
                return {"Type": "Gift", "GiftType": "Heart"}, None

        key, intro, question = random.choice(deeper)
        self.asked_notices.append(key)

        return {"Type": "Question", "QuestionMood": mood, "Question": question}, intro

    @property
    def max_hearts(self) -> int:
        return 3 if self.config.beyond_the_game or self.config.plays_boone else 4

    @property
    def mood(self) -> str:
        stats = self._whole_stats()
        holding = self.enraged and self.config.beyond_the_game
        return data.compute_mood(
            stats["Happiness"], stats["Passion"], stats["Anger"], stats["Sadness"], enraged=holding
        )

    @property
    def anger(self) -> int:
        return self._whole_stats()["Anger"]

    def save(self) -> None:
        write_json(
            self.save_path,
            {
                "stats": self.stats,
                "enraged": self.enraged,
                "last_seen_at": self.last_seen_at,
                "hearts": self.hearts,
                "next_heart_at": self.next_heart_at,
                "asked_questions": self.asked_questions,
                "day": self.day,
                "hours_on": self.hours_on,
                "asked_notices": self.asked_notices,
                "mentioned_at": self.mentioned_at,
                "mentions_today": self.mentions_today,
                "named_files": sorted(self.named_files),
                "usage": [
                    {"exe": window.exe, "folder": window.folder, "title": window.title, "seconds": seconds}
                    for window, seconds in self.usage.items()
                ],
                "week": [
                    {
                        "day": day.isoformat(),
                        "apps": [
                            {"entry_id": entry_id, "app": app, "seconds": seconds}
                            for (entry_id, app), seconds in kept.apps.items()
                        ],
                        "people": kept.people,
                        "late_night": kept.late_night,
                    }
                    for day, kept in sorted(self.week.days.items())
                ],
                "you": self.you,
                "friends": sorted(self.friends),
                "new_friends": self.new_friends,
                "dm_list_read": self.dm_list_read,
                "last_event_visit_at": self.last_event_visit_at,
                "last_share_visit_at": self.last_share_visit_at,
                "orders": [asdict(order) for order in self.orders],
                "let_go_entries": sorted(self.let_go_entries),
                "last_checkup_at": self.last_checkup_at,
                "searched_day": self.searched_day,
                "file_shown_day": self.file_shown_day,
                "bedtime_night": self.bedtime_night,
                "notification_day": self.notification_day,
                "notifications_sent": self.notifications_sent,
                "notifications_wanted": self.notifications_wanted,
                "running": self.running,
                "killed": self.killed,
                "kills": self.kills,
                "cut_off": self.cut_off,
                "revived": self.revived,
                "ignore_streak": self.ignore_streak,
                "days_away": self.days_away,
                "last_run_at": time.time(),
            },
        )

    def start_run(self) -> None:
        booted_at = _booted_at()
        rebooted = booted_at is not None and self.last_run_at is not None and booted_at > self.last_run_at
        if self.running and self.config.beyond_the_game and not rebooted:
            now = time.time()
            self.decay_stats()
            self.stats["Anger"] += 15
            self.stats["Sadness"] += 10
            self.enraged = self.mood == "Enraged"
            self.killed = True
            self.kills = [kill for kill in self.kills if 0 <= now - kill < REPEAT_KILL_TIME] + [now]

        self.running = True
        self.save()

    def end_run(self) -> None:
        self.running = False
        self.save()

    def revive(self) -> None:
        self.hearts = self.max_hearts
        self.next_heart_at = None
        self.stats = {name: 0.0 for name in STAT_NAMES}
        self.enraged = False
        self.lost = False
        self.revived = True
        self.save()

    def decay_stats(self) -> None:
        now = time.time()
        hours = max(0.0, (now - self.last_seen_at) / 3600)
        if hours > 0:
            remaining = (1 - STAT_DECAY_PER_HOUR) ** hours
            holding = self.enraged and self.config.beyond_the_game
            self.stats = {
                name: value if name == "Anger" and holding else value * remaining for name, value in self.stats.items()
            }
            self.enraged = self.mood == "Enraged"

        self.last_seen_at = now

    def add_active_time(self, delta: float) -> None:
        self._roll_day()
        self.hours_on += delta / 3600
        now = datetime.now()
        if now.hour in LATE_NIGHT_HOURS:
            self.week.add_late_night(now.date() - timedelta(days=1))

        if self.claims:
            self._check_claims()

    def add_time_away(self, seconds: float) -> None:
        days = int(seconds // DAY_TIME)
        if days < 2 or not self.config.can_watch:
            return

        self.days_away = max(self.days_away, days)
        self.save()

    def add_usage(self, window: Window, seconds: float) -> None:
        self._roll_day()
        self._count_usage(window, seconds)
        self.front_window = window

        # // week
        now = datetime.now()
        app = watch_questions.recognise(window)
        app_name = watch_questions.clean(app.app, 30) if app is not None else None
        if app is not None and app_name is not None:
            self.week.add_usage(now.date(), app.entry_id, app_name, seconds)

        dm_name = app.name if app is not None and app.entry_id == "discord" else None
        person = watch_questions.clean(dm_name, 30, cut=False) if dm_name is not None else None
        if person is not None:
            self.week.add_person(now.date(), person)

        self._check_claims(window, app, dm_name)

    def clear_usage(self) -> None:
        self.usage = {}
        self.days_away = 0
        self.mentioned_at = {}
        self.mentions_today = {}
        self.named_files = set()
        self.week.clear()
        self.you = None
        self.front_window = None
        self.claims = []
        self.asked_topic = None
        self.asked_name = None
        if self.conversation is not None and self.conversation.topic is not None:
            self.conversation = None

        self.clear_friends()
        forget_clip()

    def clear_friends(self) -> None:
        self.friends = set()
        self.new_friends = []
        self.dm_list_read = False

    def clear_orders(self) -> None:
        self.orders = []
        self.let_go_entries = set()
        self.closing_entry = None
        self.save()

    def make_claim(self, type: str, name: str | None = None) -> Claim:
        claim = Claim(type=type, made_at=time.time(), day=self.day, name=name)
        self.claims = [old for old in self.claims if old.broken or (old.type, old.name) != (type, name)]
        self.claims.append(claim)

        return claim

    def drop_sleep_claims(self) -> None:
        self.claims = [claim for claim in self.claims if claim.type != "sleep"]

    def break_claim(self, claim: Claim, app: str | None = None) -> None:
        claim.broken = True
        claim.app = watch_questions.clean(app, 30) if app is not None else None

    def event_topic(self, window: Window | None) -> str | None:
        app = watch_questions.recognise(window) if window is not None else None

        return f"app:{app.entry_id}" if app is not None and app.entry_id in watch_questions.EVENT_ENTRIES else None

    def can_event_visit(self, window: Window) -> bool:
        last_at = self.last_event_visit_at
        if last_at is not None and 0 <= time.time() - last_at < EVENT_VISIT_INTERVAL:
            return False

        self.decay_stats()
        self._roll_day()
        topic = self.event_topic(window)
        found = self._notices(Seen(window=window, windows=(window,)))

        return any(
            notice.topic == topic and notice.question is not None for notice in self._fresh_notices(found, event=True)
        )

    def can_share_visit(self) -> bool:
        last_at = self.last_share_visit_at
        cooling_down = last_at is not None and 0 <= time.time() - last_at < EVENT_VISIT_INTERVAL
        if not self.config.can_watch or cooling_down:
            return False

        self.decay_stats()
        self._roll_day()
        habits = watch_questions.Habits(now=datetime.now(), hours_on=0.0, days_away=0, usage={})
        seen = Seen(voice=Voice(channel=None, person=None, sharing=True))
        found = watch_questions.notices(seen, habits, self.mood)

        return any(
            notice.topic == "share" and notice.question is not None for notice in self._fresh_notices(found, event=True)
        )

    def next_visit_delay(self) -> float:
        delay = self.config.visit_minutes * 60 * random.uniform(0.5, 1.5)

        return delay * 0.6 if self._slow_burning() else delay

    def unsettle_next_visit(self) -> None:
        self.next_visit_unsettled = True

    def build_command(
        self,
        seen: Seen | None = None,
        event_window: Window | None = None,
        called: bool = False,
        back: bool = False,
        share: bool = False,
    ) -> dict:
        self.decay_stats()
        self._regrow_hearts()
        self._roll_day()
        beyond_the_game = self.config.beyond_the_game
        if self.cut_off and beyond_the_game:
            self.stats["Sadness"] += 5

        mood = self.mood
        now = time.time()
        if event_window is not None:
            seen = seen or Seen()
            if event_window not in seen.windows:
                seen = replace(seen, windows=(event_window, *seen.windows))

        if share:
            seen = seen or Seen()
            voice = seen.voice or Voice(channel=None, person=None)
            seen = replace(seen, voice=replace(voice, sharing=True))

        found: list[watch_questions.Notice] = []
        if self.config.can_watch and seen is not None:
            found = self._notices(seen)
            self._meet_friends(seen)
            self.you = seen.you or self.you
            dm_name = seen.dm.name if seen.dm is not None else None
            sender = seen.group.sender if seen.group is not None else None
            caller = seen.voice.person if seen.voice is not None else None
            for name in (dm_name, sender, caller):
                person = watch_questions.clean(name, 30, cut=False) if name is not None else None
                if person is not None:
                    self.week.add_person(date.today(), person)

            window = seen.window or event_window
            front = watch_questions.recognise(window) if window is not None else None
            read_in_front = front is not None and front.entry_id == "discord"
            self._check_claims(window, front, dm_name if read_in_front else None)

        back_notices: list[watch_questions.Notice] = []
        if self.config.can_watch and self.days_away >= 2:
            back_notices = [
                notice
                for notice in self._notices(Seen())
                if notice.topic == "habit:back" and notice.key not in self.asked_notices
            ]

        # // opener
        if called:
            self.calls = [called_at for called_at in self.calls if 0 <= now - called_at < CALL_AGAIN_TIME] + [now]

        self.caught_claim = None
        opener = self._pick_opener(mood, called, back) if beyond_the_game else None
        calling = opener in visit.CALLED_LINES[mood] or opener in visit.LATE_CALL_LINES[mood]

        # // encounter
        asked = None
        call_question = None
        game_key = None
        event_topic = self.event_topic(event_window) if event_window is not None else "share" if share else None
        if event_window is not None:
            self.last_event_visit_at = now

        if share:
            self.last_share_visit_at = now

        if event_topic is not None:
            asked = self._pick_notice(
                [notice for notice in found if notice.topic == event_topic and notice.question is not None], event=True
            )

        if asked is not None:
            encounter = {"Type": "Question", "QuestionMood": mood, "Question": asked.question}
        elif mood == "InLove" and self.hearts < self.max_hearts and random.random() < INLOVE_GIFT_CHANCE:
            encounter = {"Type": "InLoveGift", "GiftType": "Heart"}
        elif self.hearts >= 2 and random.random() < GIFT_REQUEST_CHANCE:
            encounter = {"Type": "Gift", "GiftType": "Heart"}
        else:
            if calling and random.random() < CALL_QUESTION_CHANCE:
                fresh = [
                    (index, question)
                    for index, question in enumerate(call.QUESTIONS[mood])
                    if f"call:{mood}:{index}" not in self.asked_notices
                ]
                if fresh:
                    index, call_question = random.choice(fresh)
                    self.asked_notices.append(f"call:{mood}:{index}")
                    game_key = f"Call:{mood}:{index}"

            back_questions = [notice for notice in back_notices if notice.question is not None]
            if call_question is None and back_questions and (opener is not None or random.random() < 0.5):
                asked = self._pick_notice(back_questions)
            elif call_question is None and not back_notices and random.random() < WATCH_QUESTION_CHANCE:
                asked = self._pick_notice([notice for notice in found if notice.question is not None])

            if call_question is not None:
                encounter = {"Type": "Question", "QuestionMood": mood, "Question": call_question}
            elif asked is None:
                question = self._pick_question(mood)
                encounter = {"Type": "Question", "QuestionMood": question[0], "QuestionIndex": question[1]}
                game_key = f"Game:{question[0]}:{question[1]}"
                if "Beyond" in question:
                    encounter["Beyond"] = True
                    game_key = f"Beyond:{question[0]}:{question[1]}"
            else:
                encounter = {"Type": "Question", "QuestionMood": mood, "Question": asked.question}

        # // remark
        self.asked_topic = asked.topic if asked is not None else None
        self.asked_name = asked.name if asked is not None else None
        self.closing_entry = None
        back_remarks = [notice for notice in back_notices if notice.remark is not None]
        if opener is None and asked is None and (back_remarks or random.random() < 0.5):
            remark = self._pick_notice(back_remarks or [notice for notice in found if notice.remark is not None])
            opener = remark.remark if remark is not None else None

        # // her pc
        caught = self.caught_claim
        self.pc_action = None
        self.pc_target = None
        self.asked_entry = None
        if asked is not None:
            self.asked_entry = "roblox" if asked.topic == "dogma" else _entry_id(asked.topic)

        lie = caught.type if caught is not None and self.config.can_use_pc else None
        file = asked.file if asked is not None and asked.topic == "file" and self.config.can_use_pc else None
        if lie == "nobody" and caught is not None and caught.name:
            self.pc_action, self.pc_target = "OpenDm", caught.name
        elif lie == "sleep" and self.bedtime_night != _night():
            self.pc_action = "Clock"
        elif file and self.file_shown_day != _today():
            self.pc_action, self.pc_target = "ShowFile", file

        # // slow burn
        if self._slow_burning() and self.anger >= BOILING_ANGER and random.random() < UNSETTLED_CHANCE:
            self.unsettle_next_visit()

        # // conversation
        topic = asked.topic if asked is not None and not asked.order else None
        values = asked.values if asked is not None else {}
        self.conversation = None
        if beyond_the_game and (topic is not None or game_key is not None):
            rounds = random.randint(2, 3) if mood in ("Happy", "InLove") else random.randint(1, 2)
            self.conversation = Conversation(topic=topic, game_key=game_key, values=values, rounds=rounds, mood=mood)

        command = {"Stats": self._whole_stats(), "Mood": mood, "Encounter": encounter, "Round": 1}
        name = (self.you if self.config.can_watch else None) or self.config.player_name
        if beyond_the_game and name:
            command["Name"] = name

        if opener is not None:
            command["Opener"] = opener

        if beyond_the_game:
            command["IgnoreStreak"] = self.ignore_streak

        if self.next_visit_unsettled:
            command["Unsettled"] = True

        if self.pc_action in ("OpenDm", "ShowFile"):
            command[self.pc_action] = True

        self.killed = False
        self.cut_off = False
        self.revived = False
        self.next_visit_unsettled = False
        self.cheat_caught = False
        self.last_visit_config = replace(self.config)
        self.encounter = encounter
        self.can_follow_up = beyond_the_game and call_question is None
        self.save()
        self._show_hearts()

        return command

    def build_goodbye(self) -> dict:
        self.decay_stats()
        self._regrow_hearts()
        self._show_hearts()

        return {"Stats": self._whole_stats(), "Mood": self.mood, "Encounter": {"Type": "Goodbye"}, "Round": 1}

    def build_refusal(self) -> dict:
        self.decay_stats()
        self._regrow_hearts()
        self._show_hearts()

        return {"Stats": self._whole_stats(), "Mood": self.mood, "Encounter": {"Type": "Refuse"}, "Round": 1}

    def plan_follow_up(self, type: str) -> None:
        self.follow_up_type = type

    def build_follow_up(self, angry: bool, close: bool = False) -> dict | None:
        self.decay_stats()
        self._regrow_hearts()
        planned, self.follow_up_type = self.follow_up_type, None
        conversation, self.conversation = self.conversation, None
        cheat_caught, self.cheat_caught = self.cheat_caught, False
        rounds_answered = conversation.round if conversation is not None else 1
        rolled = angry and rounds_answered == 1 and self.can_follow_up and random.random() < FOLLOW_UP_CHANCE
        mood = self.mood
        intro = None
        if (planned or rolled) and mood != "Enraged":
            self.can_follow_up = False
            self.asked_entry = None
            gift_twice = self.encounter.get("Type") == "Gift" and planned is None
            can_gift = self.hearts >= 2 and not gift_twice
            if can_gift and (planned == "Gift" or (planned is None and random.random() < GIFT_FOLLOW_UP_CHANCE)):
                encounter = {"Type": "Gift", "GiftType": "Heart"}
            else:
                questions = {question["Question"]: question for question in beyond.FOLLOW_UPS[mood]}
                question = questions[self.bags.draw(list(questions))]
                encounter = {"Type": "Question", "QuestionMood": mood, "Question": question}
        else:
            snapped = mood == "Enraged" and conversation is not None and conversation.mood != "Enraged"
            ended = angry or close or snapped or cheat_caught
            next_round = self._next_round(conversation, mood) if conversation is not None and not ended else None
            if next_round is None:
                self.can_follow_up = False

                return None

            encounter, intro = next_round
            if encounter["Type"] != "Question":
                self.asked_entry = None

        self.encounter = encounter
        self.save()
        self._show_hearts()
        command = {"Stats": self._whole_stats(), "Mood": mood, "Encounter": encounter, "Round": rounds_answered + 1}
        if intro is not None:
            command["Opener"] = intro

        if self.config.beyond_the_game:
            command["IgnoreStreak"] = self.ignore_streak

        return command

    def refuses_quit(self, mood: str) -> bool:
        now = time.time()
        refused_lately = self.last_refusal_at is not None and 0 <= now - self.last_refusal_at < REFUSE_INTERVAL
        if mood not in visit.REFUSE_LINES or refused_lately or random.random() >= REFUSE_CHANCE:
            return False

        self.last_refusal_at = now

        return True

    def cut_off_goodbye(self) -> None:
        self.cut_off = True
        self.save()

    def end_visit(self) -> None:
        self.last_left_at = time.time()
        self.conversation = None
        self.pc_action = None
        self.pc_target = None
        self.asked_entry = None

    def can_do(self, action: str) -> bool:
        if not self.config.can_use_pc or self.pc_action != action:
            return False

        return action != "ShowFile" or self.file_shown_day != _today()

    def show_file(self) -> None:
        self.file_shown_day = _today()
        self.save()

    def search_query(self, mood: str) -> str:
        self.searched_day = _today()
        self.save()

        return self.bags.draw(her_pc.SEARCHES[mood])

    def start_bedtime(self) -> None:
        self.bedtime_night = _night()
        self.lock_at = time.time() + BEDTIME_LOCK_DELAY
        self.save()

    def stop_bedtime(self) -> None:
        self.lock_at = None

    def build_bedtime(self) -> dict:
        self.decay_stats()
        self._regrow_hearts()
        self.lock_at = None
        self.asked_topic = None
        self.asked_name = None
        self.asked_entry = None
        self.pc_action = "Lock"
        self.pc_target = None
        self.conversation = None
        self.can_follow_up = False
        self.encounter = {"Type": "Bedtime", "Line": self.bags.draw(her_pc.BEDTIME_LINES)}
        self._show_hearts()

        return {"Stats": self._whole_stats(), "Mood": self.mood, "Encounter": self.encounter, "Round": 1}

    def draw_notification(self) -> str | None:
        today = _today()
        if self.notification_day != today:
            self.notification_day = today
            self.notifications_sent = 0
            self.notifications_wanted = random.randint(1, 2)

        if self.notifications_sent >= self.notifications_wanted:
            return None

        self.decay_stats()
        self.notifications_sent += 1
        self.save()

        return self.bags.draw(her_pc.NOTIFICATIONS[self.mood])

    def check_orders(self, open_apps: dict[str, str]) -> Checkup | None:
        now = time.time()
        kept = [order for order in self.orders if 0 <= now - order.given_at < ORDER_LIFETIME]
        closed = [order for order in kept if order.entry_id not in open_apps and not order.seen_closed]
        for order in closed:
            order.seen_closed = True

        expired = len(kept) != len(self.orders)
        self.orders = kept
        if expired or closed:
            self.save()

        if self.last_checkup_at is not None and 0 <= now - self.last_checkup_at < CHECKUP_INTERVAL:
            return None

        for order in self.orders:
            app = open_apps.get(order.entry_id)
            if app is not None and order.seen_closed:
                return Checkup(entry_id=order.entry_id, type="Reopened", app=app)

            if app is not None and order.check_at is not None and now >= order.check_at:
                return Checkup(entry_id=order.entry_id, type="Lied" if order.promised else "StillOpen", app=app)

        return None

    def wants_app_closed(self) -> bool:
        return any(not order.spent and not order.seen_closed for order in self.orders)

    def change_max_hearts(self) -> None:
        if self.hearts >= self.full_hearts:
            self.hearts = self.max_hearts

        self.full_hearts = self.max_hearts
        self._regrow_hearts()
        self.save()
        self._show_hearts()

    def is_order_spent(self, entry_id: str) -> bool:
        return any(order.entry_id == entry_id and order.spent for order in self.orders)

    def build_checkup(self, checkup: Checkup, closed: bool = False) -> dict:
        self.decay_stats()
        self._regrow_hearts()
        mood_before = self.mood
        self.stats["Anger"] += CHECKUP_ANGER
        self.enraged = self.mood == "Enraged"
        mood = self.mood

        # // order
        if closed:
            self._spend_order(checkup.entry_id)

        letting_go = self.is_order_spent(checkup.entry_id) and not closed
        if letting_go:
            self.orders = [order for order in self.orders if order.entry_id != checkup.entry_id]

        for order in self.orders:
            if order.entry_id == checkup.entry_id:
                order.check_at = None
                order.seen_closed = False

        # // line
        letters = "".join(letter for letter in unicodedata.normalize("NFD", checkup.app) if letter in LETTER_WIDTHS)
        app = " ".join(letters.split())
        app = app if len(app) <= 30 else f"{app[:27].rstrip()}..."
        mood_lines = visit.CHECKUP_LINES["Closed" if closed else "LetGo" if letting_go else checkup.type][mood]
        nameless = [line for line in mood_lines if "{app}" not in line]
        line = self.bags.draw(mood_lines if app or not nameless else nameless)
        if not app:
            line = re.sub(r"(^|[.!?~] )\{app\}", r"\1It", line)

        self.last_checkup_at = time.time()
        self.asked_topic = None
        self.asked_name = None
        self.asked_entry = None
        self.pc_action = None
        self.pc_target = None
        self.closing_entry = checkup.entry_id if self.config.can_close_apps and not closed and not letting_go else None
        self.encounter = {"Type": "Checkup", "Line": line.replace("{app}", app or "it")}
        self.can_follow_up = False
        self.conversation = None
        if self.config.beyond_the_game and mood != mood_before:
            self.encounter["MoodBefore"] = mood_before

        self.save()
        self._show_hearts()

        return {"Stats": self._whole_stats(), "Mood": mood, "Encounter": self.encounter, "Round": 1}

    def on_client(self, message: dict) -> None:
        action = message.get("Action")
        if action in ("Answer", "GiftChoice"):
            self.ignore_streak = 0

        if action is None and all(name in message for name in STAT_NAMES):
            self.stats = {name: float(message[name]) for name in STAT_NAMES}
            self.enraged = message["Enraged"]
            self.save()
        elif action == "Answer":
            self._take_order(message["AnswerIndex"])
            self._take_claim(message["AnswerIndex"])
        elif action == "Ignored":
            self.ignore_streak += 1
            searching = self.ignore_streak >= SEARCH_STREAK and self.searched_day != _today()
            if self.config.can_use_pc and searching and self.pc_action in (None, "ShowFile"):
                self.pc_action, self.pc_target = "Search", None
        elif action == "FollowUp":
            self._reply({"Action": "FollowUp", "Command": self.build_follow_up(message["Angry"], message["Close"])})
        elif action == "WillClose":
            closing = self.closing_entry is not None and self.config.can_close_apps
            self._reply({"Action": "WillClose", "Closing": closing})
        elif action == "CloseApp" and self.closing_entry is not None and self.config.can_close_apps:
            self.closing.fire(self.closing_entry)
            self._spend_order(self.closing_entry)
            self.closing_entry = None
        elif action == "DamagePlayer":
            self._change_hearts(-message["Amount"])
        elif action == "GiftChoice" and message["Choice"] == "Yes":
            if self.encounter == {"Type": "Gift", "GiftType": "Heart"} and self.hearts > 1:
                self._change_hearts(-1)
        elif action == "GiftChoice" and message["Choice"] == "Cheat":
            success = random.random() < CHEAT_SUCCESS_CHANCE
            self.cheat_caught = not success
            scheduler.delay(0.15, self._reply, {"Action": "CheatOutcome", "Success": success})
        elif action == "InLoveGiftGiven" and self.encounter == {"Type": "InLoveGift", "GiftType": "Heart"}:
            self._change_hearts(1)
            self._reply({"Action": "HeartGiven"})
        elif action == "DebugEnrage":
            self.stats["Anger"] = max(self.stats["Anger"], 50.0)
            self.enraged = True
            self.save()
