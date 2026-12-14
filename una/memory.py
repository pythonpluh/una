# // stdlib
from dataclasses import dataclass, field
from datetime import date, timedelta

# // constants
DAYS_KEPT = 7
PEOPLE_PER_DAY = 20

# // types


@dataclass
class Day:
    apps: dict[tuple[str, str], float] = field(default_factory=dict)
    people: list[str] = field(default_factory=list)
    late_night: bool = False


# // api


class Week:
    def __init__(self):
        self.days: dict[date, Day] = {}

    def _day(self, day: date) -> Day:
        return self.days.setdefault(day, Day())

    def add_usage(self, day: date, entry_id: str, app: str, seconds: float) -> None:
        apps = self._day(day).apps
        apps[entry_id, app] = apps.get((entry_id, app), 0.0) + seconds

    def add_person(self, day: date, name: str) -> None:
        people = self._day(day).people
        if name not in people and len(people) < PEOPLE_PER_DAY:
            people.append(name)

    def add_late_night(self, day: date) -> None:
        self._day(day).late_night = True

    def drop_old(self, today: date) -> None:
        oldest = today - timedelta(days=DAYS_KEPT - 1)
        self.days = {day: kept for day, kept in self.days.items() if oldest <= day <= today}

    def clear(self) -> None:
        self.days = {}
