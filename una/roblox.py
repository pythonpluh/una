# mini lil fake roblox engine so "TweenService" actualy feels like "TweenService" on roblox

# // stdlib
from collections.abc import Callable, Generator
from collections import deque
from dataclasses import dataclass
import logging
import math

# // types

type Color = tuple[float, float, float]
type TweenValue = float | Color | UDim2
type Routine = Generator[object, object, object]


class Thread:
    __slots__ = ("generator", "wake_at", "alive", "yielded_at", "running")

    def __init__(self, generator: Routine | None):
        self.generator = generator
        self.wake_at = 0.0
        self.alive = generator is not None
        self.yielded_at = 0.0
        self.running = False


@dataclass(eq=False)
class Connection:
    function: Callable[..., object]
    once: bool


class Scheduler:
    def __init__(self):
        self.now = 0.0
        self.sleeping: list[Thread] = []
        self.deferred: deque[tuple[Callable[..., object] | Thread, tuple[object, ...]]] = deque()

    def _resume(self, thread: Thread, value: object) -> None:
        if not thread.alive or thread.generator is None:
            return

        thread.running = True
        try:
            yielded = thread.generator.send(value)
        except StopIteration:
            thread.alive = False

            return
        except Exception:
            log.exception("roblox: a thread errored")
            thread.alive = False

            return
        finally:
            thread.running = False

        if not thread.alive:
            thread.generator.close()

            return

        self._park(thread, yielded)

    def _park(self, thread: Thread, yielded: object) -> None:
        thread.yielded_at = self.now
        if yielded is None or isinstance(yielded, (int, float)):
            thread.wake_at = self.now + float(yielded or 0.0)
            self.sleeping.append(thread)
        elif isinstance(yielded, Tween):
            if yielded.state != "Playing":
                thread.wake_at = self.now
                self.sleeping.append(thread)
            else:
                yielded.completed.waiting.append(thread)
        elif isinstance(yielded, Signal):
            yielded.waiting.append(thread)
        else:
            raise TypeError(f"cannot yield {yielded!r}")

    def spawn(self, function: Callable[..., object] | Routine, *args: object) -> Thread:
        if isinstance(function, Generator):
            generator = function
        else:
            try:
                result = function(*args)
            except Exception:
                log.exception("roblox: a spawned function errored")

                return Thread(None)

            if not isinstance(result, Generator):
                return Thread(None)

            generator = result

        thread = Thread(generator)
        self._resume(thread, None)

        return thread

    def delay(self, delay: float, function: Callable[..., object], *args: object) -> Thread:
        def wait_then_call():
            yield delay
            result = function(*args)
            if isinstance(result, Generator):
                yield from result

        return self.spawn(wait_then_call())

    def defer(self, function: Callable[..., object] | Thread, *args: object) -> None:
        self.deferred.append((function, args))

    def cancel(self, thread: Thread | None) -> None:
        if thread is None or not thread.alive:
            return

        thread.alive = False
        if thread in self.sleeping:
            self.sleeping.remove(thread)

        if thread.generator is not None and not thread.running:
            thread.generator.close()

    def step(self, now: float) -> None:
        self.now = now
        for _ in range(len(self.deferred)):
            function, args = self.deferred.popleft()
            if isinstance(function, Thread):
                self._resume(function, args[0] if args else None)
            else:
                self.spawn(function, *args)

        due = [thread for thread in self.sleeping if thread.wake_at <= now]
        due.sort(key=lambda thread: thread.wake_at)
        for thread in due:
            if thread in self.sleeping:
                self.sleeping.remove(thread)

            if thread.alive:
                self._resume(thread, now - thread.yielded_at)


class TweenService:
    def __init__(self):
        self.playing: list[Tween] = []
        self.owners: dict[tuple[int, str], Tween] = {}

    def _start(self, tween: "Tween") -> None:
        if tween.state == "Playing":
            self._stop(tween, "Cancelled", fire=False)

        for name in tween.goals:
            other = self.owners.get((id(tween.instance), name))
            if other is not None and other is not tween and other.state == "Playing":
                self._stop(other, "Cancelled")

        tween.start_values = {name: getattr(tween.instance, name) for name in tween.goals}
        tween.started_at = scheduler.now
        tween.state = "Playing"
        self.playing.append(tween)
        for name in tween.goals:
            self.owners[(id(tween.instance), name)] = tween

        if tween.info.duration <= 0 and tween.info.delay <= 0:
            self._apply(tween, 1.0)
            self._stop(tween, "Completed")

    def _stop(self, tween: "Tween", state: str, fire: bool = True) -> None:
        if tween in self.playing:
            self.playing.remove(tween)

        for name in tween.goals:
            key = (id(tween.instance), name)
            if self.owners.get(key) is tween:
                del self.owners[key]

        tween.state = state
        if fire:
            tween.completed.fire(state)

    def _apply(self, tween: "Tween", alpha: float) -> None:
        for name, goal in tween.goals.items():
            setattr(tween.instance, name, _lerp_value(tween.start_values[name], goal, alpha))

    def create(self, instance: object, info: "TweenInfo", goals: dict[str, TweenValue]) -> "Tween":
        return Tween(self, instance, info, goals)

    def play(self, instance: object, info: "TweenInfo", **goals: TweenValue) -> "Tween":
        return self.create(instance, info, goals).play()

    def step(self, now: float) -> None:
        for tween in list(self.playing):
            if tween.state != "Playing":
                continue

            info = tween.info
            elapsed = now - tween.started_at - info.delay
            if elapsed < 0:
                continue

            duration = max(info.duration, 1e-6)
            cycle = duration * (2 if info.reverses else 1)
            cycles = math.inf if info.repeat_count < 0 else info.repeat_count + 1
            if elapsed >= cycle * cycles:
                self._apply(tween, 0.0 if info.reverses else 1.0)
                self._stop(tween, "Completed")

                continue

            phase = elapsed % cycle
            alpha = 1 - (phase - duration) / duration if (info.reverses and phase > duration) else phase / duration
            self._apply(tween, ease(alpha, info.style, info.direction))


# // state

log = logging.getLogger(__name__)
scheduler = Scheduler()
tween_service = TweenService()

# // functions


def _bounce_out(t: float) -> float:
    if t < 1 / 2.75:
        return 7.5625 * t * t

    if t < 2 / 2.75:
        t -= 1.5 / 2.75
        return 7.5625 * t * t + 0.75

    if t < 2.5 / 2.75:
        t -= 2.25 / 2.75
        return 7.5625 * t * t + 0.9375

    t -= 2.625 / 2.75
    return 7.5625 * t * t + 0.984375


def _ease_in(style: str, t: float) -> float:
    if style == "Linear":
        return t

    if style == "Sine":
        return 1 - math.cos(t * math.pi / 2)

    if style == "Quad":
        return t * t

    if style == "Cubic":
        return t * t * t

    if style == "Quart":
        return t**4

    if style == "Quint":
        return t**5

    if style == "Exponential":
        return 0.0 if t <= 0 else 2 ** (10 * t - 10)

    if style == "Circular":
        return 1 - math.sqrt(max(0.0, 1 - t * t))

    if style == "Back":
        return t * t * ((1.70158 + 1) * t - 1.70158)

    if style == "Bounce":
        return 1 - _bounce_out(1 - t)

    if style == "Elastic":
        if t <= 0 or t >= 1:
            return t

        return -(2 ** (10 * t - 10)) * math.sin((t * 10 - 10.75) * (2 * math.pi) / 3)

    raise ValueError(style)


def _lerp_value(start: TweenValue, goal: TweenValue, alpha: float) -> TweenValue:
    if isinstance(start, UDim2) and isinstance(goal, UDim2):
        return start.lerp(goal, alpha)

    if isinstance(start, tuple) and isinstance(goal, tuple):
        return lerp_color(start, goal, alpha)

    if isinstance(start, (int, float)) and isinstance(goal, (int, float)):
        return start + (goal - start) * alpha

    raise TypeError(f"cannot tween {start!r} to {goal!r}")


# // api


class UDim2:
    __slots__ = ("x_scale", "x_offset", "y_scale", "y_offset")

    def __init__(self, x_scale: float = 0.0, x_offset: float = 0.0, y_scale: float = 0.0, y_offset: float = 0.0):
        self.x_scale = float(x_scale)
        self.x_offset = float(x_offset)
        self.y_scale = float(y_scale)
        self.y_offset = float(y_offset)

    def __add__(self, other: "UDim2") -> "UDim2":
        return UDim2(
            self.x_scale + other.x_scale,
            self.x_offset + other.x_offset,
            self.y_scale + other.y_scale,
            self.y_offset + other.y_offset,
        )

    def __sub__(self, other: "UDim2") -> "UDim2":
        return UDim2(
            self.x_scale - other.x_scale,
            self.x_offset - other.x_offset,
            self.y_scale - other.y_scale,
            self.y_offset - other.y_offset,
        )

    def __eq__(self, other: object) -> bool:
        return isinstance(other, UDim2) and (self.x_scale, self.x_offset, self.y_scale, self.y_offset) == (
            other.x_scale,
            other.x_offset,
            other.y_scale,
            other.y_offset,
        )

    @classmethod
    def from_scale(cls, x: float, y: float) -> "UDim2":
        return cls(x, 0, y, 0)

    @classmethod
    def from_offset(cls, x: float, y: float) -> "UDim2":
        return cls(0, x, 0, y)

    def lerp(self, goal: "UDim2", alpha: float) -> "UDim2":
        return UDim2(
            self.x_scale + (goal.x_scale - self.x_scale) * alpha,
            self.x_offset + (goal.x_offset - self.x_offset) * alpha,
            self.y_scale + (goal.y_scale - self.y_scale) * alpha,
            self.y_offset + (goal.y_offset - self.y_offset) * alpha,
        )


class Signal:
    def __init__(self):
        self.connections: list[Connection] = []
        self.waiting: list[Thread] = []

    def connect(self, function: Callable[..., object]) -> Connection:
        connection = Connection(function, False)
        self.connections.append(connection)

        return connection

    def once(self, function: Callable[..., object]) -> Connection:
        connection = Connection(function, True)
        self.connections.append(connection)

        return connection

    def disconnect(self, connection: Connection) -> None:
        if connection in self.connections:
            self.connections.remove(connection)

    def fire(self, *args: object) -> None:
        for connection in list(self.connections):
            if connection.once:
                self.connections.remove(connection)

            scheduler.defer(connection.function, *args)

        waiting, self.waiting = self.waiting, []
        value = args[0] if len(args) == 1 else (args or None)
        for thread in waiting:
            if thread.alive:
                scheduler.defer(thread, value)


class TweenInfo:
    __slots__ = ("duration", "style", "direction", "repeat_count", "reverses", "delay")

    def __init__(
        self,
        duration: float = 1.0,
        style: str = "Quad",
        direction: str = "Out",
        repeat_count: int = 0,
        reverses: bool = False,
        delay: float = 0.0,
    ):
        self.duration = float(duration)
        self.style = style
        self.direction = direction
        self.repeat_count = repeat_count
        self.reverses = reverses
        self.delay = float(delay)


class Tween:
    def __init__(self, service: TweenService, instance: object, info: TweenInfo, goals: dict[str, TweenValue]):
        self.service = service
        self.instance = instance
        self.info = info
        self.goals = dict(goals)
        self.start_values: dict[str, TweenValue] = {}
        self.started_at = 0.0
        self.state = "Begin"
        self.completed = Signal()

    def play(self) -> "Tween":
        self.service._start(self)

        return self

    def cancel(self) -> None:
        if self.state == "Playing":
            self.service._stop(self, "Cancelled")


def rgb(red: int, green: int, blue: int) -> Color:
    return (red / 255.0, green / 255.0, blue / 255.0)


def lerp_color(start: Color, goal: Color, alpha: float) -> Color:
    return (
        start[0] + (goal[0] - start[0]) * alpha,
        start[1] + (goal[1] - start[1]) * alpha,
        start[2] + (goal[2] - start[2]) * alpha,
    )


def ease(alpha: float, style: str = "Quad", direction: str = "Out") -> float:
    alpha = min(1.0, max(0.0, alpha))
    if direction == "In":
        return _ease_in(style, alpha)

    if direction == "Out":
        return 1 - _ease_in(style, 1 - alpha)

    if alpha < 0.5:
        return _ease_in(style, alpha * 2) / 2

    return 1 - _ease_in(style, (1 - alpha) * 2) / 2
