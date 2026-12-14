# // stdlib
from collections.abc import Generator
from typing import override
import random
import time
import sys

# // packages
from PySide6.QtGui import QCloseEvent, QGuiApplication, QKeyEvent, QMouseEvent, QPainter, QPaintEvent
from PySide6.QtCore import QPointF, QRect, Qt, QTimer, Signal
from PySide6.QtWidgets import QWidget

# // modules
from .draw.death import WHITE, DeathGui, DeathPainter, button_rects
from .windows import keep_on_top, take_focus
from .roblox import Color, ease
from .assets import Assets

# // constants
DEATH_LINES = {
    "Ico": ("You failed to find the light home.<br/>Rest now, my child.",),
    "Whisp": ("Hiding from the light only gets you so far.<br/>Rest now, my child.",),
    "PatchKid": ("Sacrifice but with no cause. You lack guidance.<br/>Rest now, my child.",),
    "Boone": (
        "Your reign of torment ends here, {name}.<br/>Lie in the ashes of the lives you stole.<br/>"
        "You are no child of mine.",
    ),
    "Boa": (
        "Your intentions were well, and you will no longer need to live in fear.<br/>"
        "You may cease your worries and rest, my child.",
    ),
    "Block": (
        "You failed to maintain the body you stole.<br/>Yet, your actions were not all malice.<br/>"
        "You may rest now, parasite.",
    ),
    "Moze": ("Your eternal flame has been snuffed.<br/>Rest now, my child.",),
    "Kiki": ("Your sharpness remained only physical.<br/>Rest now, my child.",),
    "Thales": ("Your punishment has finally reached an end.<br/>Rest now, my child.",),
}
HINT = "Upsetting Yandere will make her enraged.<br/>While enraged messing up an answer will cause her to attack."

# // types

type Routine = Generator[float, None, None]

# // api


class DeathScreen(QWidget):
    covered = Signal()
    revived = Signal()
    exited = Signal()
    lines_done = Signal()

    def __init__(self, assets: Assets):
        super().__init__(
            None,
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.NoDropShadowWindowHint,
        )
        self.assets = assets
        self.gui = DeathGui()
        self.death_painter = DeathPainter(self.gui, assets)

        self.routine: Routine | None = None
        self.started_at = 0.0
        self.now = 0.0
        self.wake_at = 0.0
        self.flash_at: float | None = None
        self.holder_at: float | None = None
        self.black_fade_at: float | None = None
        self.fade_at: float | None = None

        self.listening = False
        self.skipped = False
        self.pressed: str | None = None

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self._tick)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setMouseTracking(True)
        keep_on_top(self, covers_menu_bar=True)

    # // lines

    def _type_text(self, paragraphs: tuple[str, ...], color: Color) -> Routine:
        self.gui.message_color = color
        self.gui.paragraphs = ()
        self.skipped = False
        self.listening = True
        reveals = [
            paragraphs[:index] + (paragraph[:end],)
            for index, paragraph in enumerate(paragraphs)
            for end in range(1 if index == 0 else 0, len(paragraph) + 1)
        ]
        for shown in reveals:
            if self.skipped:
                break

            self.gui.paragraphs = shown
            yield 0.05

        self.gui.paragraphs = paragraphs
        self.listening = False

    def _wait_for_next(self) -> Routine:
        yield 0.25
        self.skipped = False
        self.listening = True
        started_at = self.now
        while not self.skipped and self.now - started_at < 3:
            yield 0

        self.listening = False

    def _on_death(self, line: tuple[str, ...], shut_down: bool) -> Routine:
        self.flash_at = self.now
        yield 2

        self.flash_at = None
        self.gui.white_transparency = 1.0
        self.gui.holder_visible = True
        self.holder_at = self.black_fade_at = self.now
        self.covered.emit()
        yield 1.5

        self.black_fade_at = None
        self.gui.black_fade_transparency = 1.0
        yield from self._type_text(line, WHITE)
        yield from self._wait_for_next()
        yield from self._type_text(tuple(HINT.split("<br/>")), (1.0, 0.0, 0.0))
        yield from self._wait_for_next()
        if shut_down:
            self.lines_done.emit()

            return

        yield from self._type_text(("Try Again?",), WHITE)
        self.gui.buttons_visible = True

    def _fade_out(self, button: str) -> Routine:
        yield 1

        self.timer.stop()
        self.hide()
        if button == "Exit":
            self.exited.emit()
        else:
            self.revived.emit()

    # // motion

    def _animate(self) -> None:
        gui, now = self.gui, self.now
        if self.flash_at is not None:
            gui.white_transparency = 1 - ease((now - self.flash_at) / 2, "Quad", "Out")

        if self.holder_at is not None:
            breathing_time = (now - self.holder_at) % 20
            breath = ease(breathing_time / 10 if breathing_time < 10 else 2 - breathing_time / 10, "Sine", "InOut")
            gui.machine_size = 1 + 0.1 * breath
            gui.machine_transparency = 0.5 * breath

            pulse_time = (now - self.holder_at) % 10
            pulse = ease(pulse_time / 5 if pulse_time < 5 else 2 - pulse_time / 5, "Sine", "InOut")
            gui.focus_transparency = 0.1 + 0.3 * pulse
            gui.static_index = int((now - self.holder_at) / 0.05) % 3

        if self.black_fade_at is not None:
            gui.black_fade_transparency = ease(now - self.black_fade_at - 0.5, "Quad", "Out")

        if self.fade_at is not None:
            gui.transparency = ease(now - self.fade_at, "Quad", "Out")

    def _tick(self) -> None:
        self.step(time.perf_counter() - self.started_at)
        self.update()

    # // buttons

    def _button_at(self, point: QPointF) -> str | None:
        if not self.gui.buttons_visible or self.fade_at is not None:
            return None

        for name, rect in button_rects(self.width(), self.height()).items():
            if rect.contains(point):
                return name

        return None

    # // api

    @override
    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        self.death_painter.paint(painter, self.width(), self.height())
        painter.end()

    @override
    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._button_at(event.position()) is None:
            self.setCursor(Qt.CursorShape.ArrowCursor)
        else:
            self.setCursor(Qt.CursorShape.PointingHandCursor)

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        if self.listening:
            self.skipped = True

        if event.button() == Qt.MouseButton.LeftButton:
            self.pressed = self._button_at(event.position())

    @override
    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton or self.pressed is None:
            return

        button = self._button_at(event.position())
        pressed, self.pressed = self.pressed, None
        if button != pressed:
            return

        self.setCursor(Qt.CursorShape.ArrowCursor)
        self.fade_at = self.wake_at = self.now
        self.routine = self._fade_out(pressed)

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        if self.listening and not event.isAutoRepeat():
            self.skipped = True

    @override
    def closeEvent(self, event: QCloseEvent) -> None:
        # no alt f4 ing ur way out of this one
        if event.spontaneous():
            event.ignore()

    def step(self, now: float) -> None:
        self.now = now
        while self.routine is not None and now >= self.wake_at:
            wait = next(self.routine, None)
            if wait is None:
                self.routine = None
            elif wait > 0:
                self.wake_at += wait
            else:
                self.wake_at = now
                break

        self._animate()

    def play(self, geometry: QRect, character: str, name: str, shut_down: bool) -> None:
        self.gui = DeathGui()
        self.death_painter = DeathPainter(self.gui, self.assets)
        self.flash_at = self.holder_at = self.black_fade_at = self.fade_at = None
        self.listening = self.skipped = False
        self.pressed = None
        self.now = self.wake_at = 0.0
        line = tuple(paragraph.format(name=name) for paragraph in random.choice(DEATH_LINES[character]).split("<br/>"))
        self.routine = self._on_death(line, shut_down)
        self.step(0.0)

        screen = QGuiApplication.screenAt(geometry.center())
        if screen is not None:
            self.setScreen(screen)
            if sys.platform == "darwin":
                geometry = screen.geometry()

        self.setGeometry(geometry)
        self.setCursor(Qt.CursorShape.ArrowCursor)
        if sys.platform == "linux":
            self.showFullScreen()
        else:
            self.show()
        take_focus(self)
        self.started_at = time.perf_counter()
        self.timer.start(16)
