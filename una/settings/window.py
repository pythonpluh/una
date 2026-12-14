# // stdlib
from typing import NotRequired, TypedDict, override
from collections.abc import Callable
import random
import string
import ctypes
import time
import math
import sys
import os

# // packages
from PySide6.QtGui import (
    QColor,
    QCursor,
    QGuiApplication,
    QImage,
    QKeyEvent,
    QKeySequence,
    QLinearGradient,
    QMouseEvent,
    QPainter,
    QPaintEvent,
    QPen,
    QPixmap,
)
from PySide6.QtCore import QEvent, QPointF, QRectF, Qt, QTimer
from PySide6.QtWidgets import QWidget
import numpy as np

# // modules
from .draw import draw_line, draw_text, fill_rounded, heart_path, place, speaker_path
from ..windows import keep_on_top, take_focus
from ..audio import Mixer, Sound
from ..assets import Assets
from .. import shutdown
from .. import config
from . import startup

# // constants
PANEL_WIDTH = 740
PANEL_HEIGHT = 435
BLUR_SIZE = 24
GRABS_DESKTOP = "WAYLAND_DISPLAY" not in os.environ and sys.platform != "darwin"
TABS = ("Una", "Sound", "System")
SLIDER_RANGES = {"visit_minutes": (1, 10), "volume": (0, 100)}
SOUNDS = {
    "hover": ("ui/hover.mp3", 0.5),
    "click": ("ui/click.mp3", 0.5),
    "restore": ("ui/restore.mp3", 0.5),
    "swoosh": ("ui/swoosh.mp3", 0.5),
    "yes": ("ui/yes.mp3", 0.5),
    "no": ("ui/no.mp3", 0.5),
    "open": ("ui/open.mp3", 1.0),
    "close": ("ui/close.mp3", 1.0),
}
ROWS: tuple["Row", ...] = (
    {"tab": "Una", "name": "Minutes Between Visits", "field": "visit_minutes", "type": "slider"},
    {"tab": "Una", "name": "Character", "field": "character", "type": "cycle", "needs": ("picks_character",)},
    {"tab": "Una", "name": "Beyond The Game", "field": "beyond_the_game", "type": "toggle"},
    {
        "tab": "Una",
        "name": "Your Name",
        "field": "player_name",
        "type": "text",
        "needs": ("beyond_the_game",),
    },
    {
        "tab": "Una",
        "name": "Let Her Shut Down My Mac" if sys.platform == "darwin" else "Let Her Shut Down My PC",
        "field": "shut_down_on_loss",
        "type": "toggle",
        "needs": ("beyond_the_game",),
    },
    {"tab": "Una", "name": "Let Her Watch Me", "field": "watch_me", "type": "toggle", "needs": ("beyond_the_game",)},
    {
        "tab": "Una",
        "name": "Let Her Close My Apps",
        "field": "close_apps",
        "type": "toggle",
        "needs": ("beyond_the_game", "watch_me"),
    },
    {
        "tab": "Una",
        "name": "Let Her Use My Mac" if sys.platform == "darwin" else "Let Her Use My PC",
        "field": "use_pc",
        "type": "toggle",
        "needs": ("beyond_the_game", "watch_me"),
    },
    {"tab": "Sound", "name": "Volume", "field": "volume", "type": "slider"},
    {
        "tab": "System",
        "name": "Start With Windows"
        if sys.platform == "win32"
        else "Start With My Mac"
        if sys.platform == "darwin"
        else "Start With My PC",
        "field": "start_with_windows",
        "type": "toggle",
    },
    {"tab": "System", "name": "Screen", "field": "screen", "type": "choice"},
)

# // types


class Row(TypedDict):
    tab: str
    name: str
    field: str
    type: str
    needs: NotRequired[tuple[str, ...]]


# // functions


def _box_blur(pixels, radius):
    total = np.pad(pixels, ((radius + 1, radius), (0, 0), (0, 0)), mode="edge").cumsum(axis=0)

    return (total[2 * radius + 1 :] - total[: pixels.shape[0]]) / (2 * radius + 1)


def _blurred(backdrop, width, height):
    small = (
        backdrop.toImage()
        .convertToFormat(QImage.Format.Format_RGB32)
        .scaled(
            max(1, width // 4),
            max(1, height // 4),
            Qt.AspectRatioMode.IgnoreAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
    )
    rows = np.frombuffer(small.constBits(), dtype=np.uint8).reshape(small.height(), small.bytesPerLine() // 4, 4)
    pixels = rows[:, : small.width()].astype(np.float32)
    for _ in range(2):
        for _ in range(3):
            pixels = _box_blur(pixels, 3)

        pixels = pixels.swapaxes(0, 1)

    blurred = np.ascontiguousarray(pixels.clip(0, 255).astype(np.uint8))
    image = QImage(blurred.data, small.width(), small.height(), small.width() * 4, QImage.Format.Format_RGB32)

    return QPixmap.fromImage(image.copy())


def _slider_fraction(row, value):
    low, high = SLIDER_RANGES[row["field"]]

    return min(1.0, max(0.0, (value - low) / (high - low)))


def _slider_track(row_rect):
    return place(row_rect, 0.475, 0.5, 0.35, 0.2, 0, 0.5)


def _thumb_rect(track, fraction):
    return place(track, 0.1 + 0.8 * fraction, 0.5, 0.2, 3, 0.5, 0.5)


def _readout_rect(row_rect):
    return place(row_rect, 0.975, 0.5, 0.125, 0.6, 1, 0.5)


def _button(target):
    return ("toggle", target[1]) if target is not None and target[0] == "knob" else target


def _cycle_rects(row_rect):
    return (
        place(row_rect, 0.666, 0.5, 0.065, 0.6, 1, 0.5),
        place(row_rect, 0.898, 0.5, 0.22, 0.6, 1, 0.5),
        place(row_rect, 0.975, 0.5, 0.065, 0.6, 1, 0.5),
    )


def _text_rect(row_rect):
    return place(row_rect, 0.975, 0.5, 0.374, 0.6, 1, 0.5)


# // api


class SettingsWindow(QWidget):
    def __init__(self, assets: Assets, mixer: Mixer, settings: config.Config, on_change: Callable[[str], None]):
        super().__init__(
            None,
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.NoDropShadowWindowHint,
        )
        self.assets = assets
        self.mixer = mixer
        self.settings = settings
        self.on_change = on_change
        for path, _volume in SOUNDS.values():
            mixer.prepare(path)

        self.backdrop = QPixmap()
        self.blurred_backdrop = QPixmap()
        self.screen_count = 1
        self.panel_scale = 1.0

        self.shown = {"panel": False, "dialog": False}
        self.menu_y = {"panel": 1.5, "dialog": 1.5}
        self.slides = []
        self.closing = False
        self.slide_started_at = 0.0
        self.blur_from = self.blur_to = 0.0
        self.blur_started_at = 0.0

        self.tab = 0
        self.hovered: tuple | None = None
        self.hovered_row: Row | None = None
        self.pressed: tuple | None = None
        self.dragging: Row | None = None
        self.slider_shown = {}
        self.slider_tweens = {}

        self.editing: Row | None = None
        self.typed = ""
        self.all_selected = False
        self.caret_shown = False

        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self._step)
        self.caret_timer = QTimer(self)
        self.caret_timer.timeout.connect(self._blink)
        self.setMouseTracking(True)
        if GRABS_DESKTOP:
            self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent)
        else:
            self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        if sys.platform == "win32":
            no_transitions = ctypes.c_int(1)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                int(self.winId()), 3, ctypes.byref(no_transitions), ctypes.sizeof(no_transitions)
            )

        keep_on_top(self)
        QTimer.singleShot(0, self._warm_up)

    # // sounds

    def _play(self, name, random_pitch=False):
        path, volume = SOUNDS[name]
        Sound(self.mixer, path, volume, random.randint(10, 25) / 10 if random_pitch else 1.0).play()

    # // motion

    def _slide(self, menu, opening):
        self.slides.append((menu, opening))
        if len(self.slides) == 1:
            self._start_slide()

    def _start_slide(self):
        menu, opening = self.slides[0]
        self.shown[menu] = True
        self.slide_started_at = time.perf_counter()
        self.blur_from, self.blur_to = self._blur_size(), BLUR_SIZE if opening else 0.0
        self.blur_started_at = self.slide_started_at
        self.timer.start(16)

    def _blur_size(self):
        t = min(1.0, (time.perf_counter() - self.blur_started_at) / 0.05)

        return self.blur_from + (self.blur_to - self.blur_from) * (1 - (1 - t) ** 2)

    def _tween_slider(self, row, fraction):
        self.slider_tweens[row["field"]] = (self.slider_shown[row["field"]], fraction, time.perf_counter())
        self.timer.start(16)

    def _step(self):
        now = time.perf_counter()
        if self.slides:
            menu, opening = self.slides[0]
            t = min(1.0, (now - self.slide_started_at) / (0.1 if opening else 0.05))
            eased = (1 - math.cos(math.pi * t)) / 2
            self.menu_y[menu] = 1.5 - eased if opening else 0.5 + eased
            if t >= 1:
                self.slides.pop(0)
                self.shown[menu] = opening
                if self.slides:
                    self._start_slide()
                elif not any(self.shown.values()):
                    self._hide()

                    return
                elif self.closing:
                    self.closing = False
                    self._close()

        for field, (start, target, started_at) in list(self.slider_tweens.items()):
            t = min(1.0, (now - started_at) / 0.1)
            self.slider_shown[field] = start + (target - start) * (1 - (1 - t) ** 2)
            if t >= 1:
                del self.slider_tweens[field]

        if not self.slides and not self.slider_tweens and now - self.blur_started_at > 0.05:
            self.timer.stop()

        self._update_hover()
        self.update()

    def _snap_sliders(self):
        for row in ROWS:
            if row["type"] == "slider":
                self.slider_shown[row["field"]] = _slider_fraction(row, getattr(self.settings, row["field"]))

    def _warm_up(self):
        self._snap_sliders()
        self.shown["panel"] = True
        self.menu_y["panel"] = 0.5
        self.render(QImage(PANEL_WIDTH, PANEL_HEIGHT, QImage.Format.Format_RGB32))
        self.shown["panel"] = False
        self.menu_y["panel"] = 1.5
        if GRABS_DESKTOP:
            QGuiApplication.primaryScreen().grabWindow(0, 0, 0, 1, 1)

    def _blink(self):
        self.caret_shown = not self.caret_shown
        self.update()

    def _hide(self):
        self.timer.stop()
        self.caret_timer.stop()
        self.hide()
        self.backdrop = QPixmap()
        self.blurred_backdrop = QPixmap()
        self.closing = False
        self.hovered = self.hovered_row = self.pressed = self.dragging = self.editing = None

    def _close(self):
        if self.editing is not None:
            self._stop_typing(True)

        if self.dragging is not None:
            self.dragging = None
            config.save(self.settings)

        self.pressed = None
        if not self.isVisible():
            return

        if self.slides:
            self.closing = True
            del self.slides[1:]

            return

        self._play("close")
        for menu, shown in self.shown.items():
            if shown:
                self._slide(menu, False)

    # // layout

    def _menu_rect(self, menu):
        width, height = PANEL_WIDTH * self.panel_scale, PANEL_HEIGHT * self.panel_scale
        if menu == "dialog":
            width, height = width * 0.4 / 0.65, height * 0.35 / 0.65

        center_y = self.menu_y[menu] * self.height()

        return QRectF(self.width() / 2 - width / 2, center_y - height / 2, width, height)

    def _rows(self):
        return [
            row
            for row in ROWS
            if row["tab"] == TABS[self.tab]
            and (row["type"] != "choice" or self.screen_count > 1)
            and all(getattr(self.settings, field) for field in row.get("needs", ()))
        ]

    def _tab_rects(self, panel):
        tabs_list = place(panel, 0.025, 0.175, 0.25, 0.7)
        height = tabs_list.height() * 0.13
        step = height + tabs_list.height() * 0.05

        return [QRectF(tabs_list.x(), tabs_list.y() + index * step, tabs_list.width(), height) for index in range(3)]

    def _row_rects(self, panel):
        options_list = place(panel, 0.3, 0.175, 0.675, 0.7)
        rows = self._rows()
        gap = 0.038 / 0.13
        height = options_list.height() * min(0.13, 1 / (len(rows) + gap * (len(rows) - 1)))
        step = height * (1 + gap)

        return [
            (row, QRectF(options_list.x(), options_list.y() + index * step, options_list.width() * 0.95, height))
            for index, row in enumerate(rows)
        ]

    def _choices(self):
        return [config.FOLLOW_ME, *(str(number) for number in range(1, self.screen_count + 1))]

    def _choice_rects(self, row_rect):
        choices = place(row_rect, 0.975, 0.5, 0.5, 0.6, 1, 0.5)
        count = self.screen_count
        unit = min(0.3, (1 - 0.04 * count) / (count + 2)) * choices.width()
        gap = 0.04 * choices.width()
        widths = [2 * unit] + [unit] * count

        x = choices.center().x() - (sum(widths) + count * gap) / 2
        rects = []
        for width in widths:
            rects.append(QRectF(x, choices.y(), width, choices.height()))
            x += width + gap

        return rects

    def _restore_rect(self, panel):
        bottom_bar = place(panel, 0, 1, 1, 0.13, 0, 1)
        action_buttons = place(bottom_bar, 0.985, 0.5, 0.5, 0.6, 1, 0.5)

        return place(action_buttons, 1, 0, 0.45, 1, 1, 0)

    def _close_rect(self, panel):
        side = 50 * self.panel_scale

        return QRectF(panel.right() - 5 * self.panel_scale - side, panel.top() + 5 * self.panel_scale, side, side)

    def _targets(self) -> list[tuple[tuple, QRectF]]:
        if self.slides:
            return []

        if self.shown["dialog"]:
            dialog = self._menu_rect("dialog")

            return [
                (("yes",), place(dialog, 0.25, 0.8, 0.39, 0.225, 0.5, 0.5)),
                (("no",), place(dialog, 0.75, 0.8, 0.39, 0.225, 0.5, 0.5)),
            ]

        panel = self._menu_rect("panel")
        targets: list[tuple[tuple, QRectF]] = [
            (("tab", index), rect) for index, rect in enumerate(self._tab_rects(panel))
        ]
        for row, row_rect in self._row_rects(panel):
            if row["type"] == "toggle":
                track = place(row_rect, 0.975, 0.5, 0.125, 0.6, 1, 0.5)
                knob_x = 0.75 if getattr(self.settings, row["field"]) else 0.25
                targets.append((("toggle", row), track))
                targets.append((("knob", row), place(track, knob_x, 0.5, 0.5, 1, 0.5, 0.5)))
            elif row["type"] == "slider":
                track = _slider_track(row_rect)
                targets.append((("slider", row), track))
                targets.append((("thumb", row), _thumb_rect(track, self.slider_shown[row["field"]])))
                if row["field"] == "visit_minutes":
                    targets.append((("number", row), _readout_rect(row_rect)))
            elif row["type"] == "cycle":
                previous, _pill, following = _cycle_rects(row_rect)
                targets.append((("arrow", row, -1), previous))
                targets.append((("arrow", row, 1), following))
            elif row["type"] == "text":
                targets.append((("text", row), _text_rect(row_rect)))
            else:
                for index, rect in enumerate(self._choice_rects(row_rect)):
                    targets.append((("choice", row, index), rect))

        targets.append((("restore",), self._restore_rect(panel)))
        targets.append((("close",), self._close_rect(panel)))

        return targets

    def _target_at(self, point) -> tuple | None:
        hits = [target for target, rect in self._targets() if rect.contains(point)]

        return hits[-1] if hits else None

    # // input

    def _edits(self, target):
        return target is not None and target[0] in ("text", "number") and target[1] is self.editing

    def _shown_screen(self):
        screens = QGuiApplication.screens()
        if self.settings.screen != config.FOLLOW_ME and int(self.settings.screen) > len(screens):
            return str(screens.index(QGuiApplication.primaryScreen()) + 1)

        return self.settings.screen

    def _is_selected(self, target):
        if target[0] == "tab":
            return target[1] == self.tab

        if target[0] in ("text", "number"):
            return self._edits(target)

        return target[0] == "choice" and self._shown_screen() == self._choices()[target[2]]

    def _update_hover(self):
        point = QPointF(self.mapFromGlobal(QCursor.pos()))
        hovered = None if self.dragging else self._target_at(point)
        if hovered is not None and hovered != self.hovered and hovered[0] != "slider":
            onto_knob = hovered[0] == "knob"
            if onto_knob or not self._is_selected(hovered) and _button(hovered) != _button(self.hovered):
                self._play("hover")

        self.hovered = hovered
        rows = [] if self.slides or self.shown["dialog"] else self._row_rects(self._menu_rect("panel"))
        self.hovered_row = next((row for row, rect in rows if rect.contains(point)), None)
        self.setCursor(Qt.CursorShape.ArrowCursor if hovered is None else Qt.CursorShape.PointingHandCursor)

    def _set(self, field, value):
        setattr(self.settings, field, value)
        if field == "start_with_windows" and startup.FROZEN:
            startup.set_enabled(value)
        elif field == "shut_down_on_loss" and value:
            shutdown.ask_permission()

        self.on_change(field)

    def _show_caret(self):
        self.caret_shown = True
        self.caret_timer.start(500)

    def _type(self, row, text):
        if row["type"] == "text":
            letters, length = config.name_letters(text), config.NAME_LENGTH
        else:
            letters, length = "".join(letter for letter in text if letter in string.digits), 2

        if letters and self.all_selected:
            self.typed = ""
            self.all_selected = False

        self.typed = (self.typed + letters)[:length]
        self._show_caret()

    def _stop_typing(self, save):
        row = self.editing
        self.editing = None
        self.all_selected = False
        self.caret_timer.stop()
        if not save or row is None:
            return

        if row["type"] == "text":
            self._set(row["field"], self.typed.strip())
        elif self.typed and int(self.typed) > 0:
            low, high = config.RANGES[row["field"]]
            minutes = min(high, max(low, int(self.typed)))
            self._set(row["field"], minutes)
            self._tween_slider(row, _slider_fraction(row, minutes))

        config.save(self.settings)

    def _drag_slider(self, row, x):
        track = next(rect for target, rect in self._targets() if target == ("slider", row))
        fraction = min(1.0, max(0.0, (x - track.x() - 0.1 * track.width()) / (0.8 * track.width())))
        low, high = SLIDER_RANGES[row["field"]]
        self._set(row["field"], round(low + fraction * (high - low)))
        self._tween_slider(row, fraction)

    def _restore_defaults(self):
        defaults = config.Config()
        for row in ROWS:
            self._set(row["field"], getattr(defaults, row["field"]))
            if row["type"] == "slider":
                self._tween_slider(row, _slider_fraction(row, getattr(defaults, row["field"])))

        config.save(self.settings)

    def _click(self, target):
        match target:
            case ("tab", index):
                if index != self.tab:
                    self._play("click")
                    self.tab = index
            case ("toggle", row):
                self._play("click")
                self._set(row["field"], not getattr(self.settings, row["field"]))
                config.save(self.settings)
            case ("arrow", row, step):
                self._play("click")
                index = config.CHARACTERS.index(getattr(self.settings, row["field"]))
                self._set(row["field"], config.CHARACTERS[(index + step) % len(config.CHARACTERS)])
                config.save(self.settings)
            case ("text", row) | ("number", row):
                if self.editing is None:
                    self._play("click")
                    self.editing = row
                    self.typed = str(getattr(self.settings, row["field"]))
                    self._show_caret()
            case ("choice", row, index):
                choice = self._choices()[index]
                if choice != getattr(self.settings, row["field"]):
                    self._play("click")
                    self._set(row["field"], choice)
                    config.save(self.settings)
            case ("restore",):
                self._play("restore")
                self._play("swoosh", random_pitch=True)
                self._slide("panel", False)
                self._slide("dialog", True)
            case ("close",):
                self._close()
            case ("yes",):
                self._play("yes")
                self._play("swoosh", random_pitch=True)
                self._slide("dialog", False)
                self._restore_defaults()
            case ("no",):
                self._play("no")
                self._play("swoosh", random_pitch=True)
                self._slide("dialog", False)
                self._slide("panel", True)

    # // painting

    def _shade(self, target):
        if target == self.pressed or target == ("thumb", self.dragging):
            return 0.5

        return 0.7 if target == self.hovered and self.pressed is None else 1.0

    def _paint_menu_background(self, painter, rect):
        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        gradient.setColorAt(0, QColor(0, 0, 0))
        gradient.setColorAt(1, QColor(0, 0, 0, round(255 * (1 - 0.5125))))
        painter.fillRect(rect, gradient)

    def _paint_tabs(self, painter, panel):
        for index, (name, rect) in enumerate(zip(TABS, self._tab_rects(panel), strict=True)):
            active = index == self.tab
            hovered = self.hovered == ("tab", index)
            color = QColor(0, 0, 0) if active else QColor(255, 255, 255, 255 if hovered else 64)
            font_name = "builder_sans_bold" if active else "builder_sans_semibold" if hovered else "builder_sans"
            if active:
                fill_rounded(painter, rect, QColor(255, 255, 255))

            icon_box = place(rect, 0.05, 0.5, 0.175, 0.7, 0, 0.5)
            side = min(icon_box.width(), icon_box.height())
            icon = QRectF(icon_box.center().x() - side / 2, icon_box.center().y() - side / 2, side, side)
            if name == "System":
                ratio = painter.device().devicePixelRatioF()
                pixmap = (
                    self.assets.tinted("settings/cog.png", side, side, (0, 0, 0), ratio=ratio)
                    if active
                    else self.assets.scaled("settings/cog.png", side, side, ratio)
                )
                painter.setOpacity(color.alphaF())
                painter.drawPixmap(icon, pixmap, QRectF(pixmap.rect()))
                painter.setOpacity(1.0)
            else:
                painter.fillPath(heart_path(icon) if name == "Una" else speaker_path(icon), color)

            draw_text(painter, self.assets, font_name, name, place(rect, 0.25, 0.5, 0.7, 0.8, 0, 0.5), color, left=True)

    def _paint_toggle(self, painter, row, row_rect):
        on = getattr(self.settings, row["field"])
        track = place(row_rect, 0.975, 0.5, 0.125, 0.6, 1, 0.5)
        knob = place(track, 0.75 if on else 0.25, 0.5, 0.5, 1, 0.5, 0.5)
        track_shade = 138 * self._shade(("toggle", row))
        knob_shade = self._shade(("knob", row))
        knob_color = QColor.fromRgbF(knob_shade, knob_shade, knob_shade)

        fill_rounded(painter, track, QColor.fromRgbF(track_shade / 255, track_shade / 255, track_shade / 255, 0.25))
        fill_rounded(painter, knob, knob_color if on else QColor(0, 0, 0))
        draw_text(
            painter,
            self.assets,
            "builder_sans_bold" if on else "builder_sans_semibold",
            "On" if on else "Off",
            place(knob, 0.5, 0.5, 0.9, 0.75, 0.5, 0.5),
            QColor(0, 0, 0) if on else knob_color,
        )

    def _paint_slider(self, painter, row, row_rect):
        fraction = self.slider_shown[row["field"]]
        track = _slider_track(row_rect)
        thumb = _thumb_rect(track, fraction)
        readout = _readout_rect(row_rect)
        editing = row is self.editing
        thumb_shade = self._shade(("thumb", row))
        number_shade = self._shade(("number", row))

        fill_rounded(painter, track, QColor(0, 0, 0, 64))
        fill_rounded(painter, place(track, 0, 0, 0.1 + 0.8 * fraction, 1), QColor(255, 255, 255))
        painter.fillRect(thumb, QColor.fromRgbF(thumb_shade, thumb_shade, thumb_shade))
        fill_rounded(painter, readout, QColor(255, 255, 255) if editing else QColor(0, 0, 0, 64))
        draw_text(
            painter,
            self.assets,
            "balthazar",
            self.typed if editing else str(getattr(self.settings, row["field"])),
            place(readout, 0.5, 0.5, 0.9, 0.85, 0.5, 0.5),
            QColor(0, 0, 0) if editing else QColor.fromRgbF(number_shade, number_shade, number_shade),
            caret=editing and self.caret_shown and not self.all_selected,
            selected=editing and self.all_selected,
        )

    def _paint_cycle(self, painter, row, row_rect):
        previous, pill, following = _cycle_rects(row_rect)
        for text, step, rect in (("<", -1, previous), (">", 1, following)):
            shade = self._shade(("arrow", row, step))
            fill_rounded(painter, rect, QColor(0, 0, 0, 64))
            draw_text(
                painter,
                self.assets,
                "builder_sans_bold",
                text,
                place(rect, 0.5, 0.5, 0.8, 0.75, 0.5, 0.5),
                QColor.fromRgbF(shade, shade, shade),
            )

        fill_rounded(painter, pill, QColor(255, 255, 255))
        draw_text(
            painter,
            self.assets,
            "builder_sans_bold",
            getattr(self.settings, row["field"]),
            place(pill, 0.5, 0.5, 0.9, 0.75, 0.5, 0.5),
            QColor(0, 0, 0),
        )

    def _paint_text(self, painter, row, row_rect):
        box = _text_rect(row_rect)
        text_rect = place(box, 0.06, 0.5, 0.88, 0.75, 0, 0.5)
        editing = row is self.editing
        name = self.typed if editing else getattr(self.settings, row["field"])
        box_shade = 138 * self._shade(("text", row)) / 255
        text_shade = 0.0 if editing else 1.0

        if editing:
            fill_rounded(painter, box, QColor(255, 255, 255))
        else:
            fill_rounded(painter, box, QColor.fromRgbF(box_shade, box_shade, box_shade, 0.25))

        smallest = 12 * self.panel_scale
        if not name:
            color = QColor.fromRgbF(text_shade, text_shade, text_shade, 0.25)
            draw_line(painter, self.assets, "builder_sans_bold", "Boone", text_rect, color, smallest)

        draw_line(
            painter,
            self.assets,
            "builder_sans_bold",
            name,
            text_rect,
            QColor.fromRgbF(text_shade, text_shade, text_shade),
            smallest,
            editing=editing,
            caret=editing and self.caret_shown and not self.all_selected,
            selected=editing and self.all_selected,
        )

    def _paint_choices(self, painter, row, row_rect):
        shown_screen = self._shown_screen()
        for index, (choice, rect) in enumerate(zip(self._choices(), self._choice_rects(row_rect), strict=True)):
            selected = choice == shown_screen
            hovered = self.hovered == ("choice", row, index)
            color = QColor(0, 0, 0) if selected else QColor(255, 255, 255, 255 if hovered else 64)
            font_name = "builder_sans_bold" if selected else "builder_sans_semibold" if hovered else "builder_sans"
            if selected:
                fill_rounded(painter, rect, QColor(255, 255, 255))

            draw_text(painter, self.assets, font_name, choice, place(rect, 0.5, 0.5, 0.8, 0.8, 0.5, 0.5), color)

    def _paint_panel(self, painter, panel):
        white = QColor(255, 255, 255)
        ratio = painter.device().devicePixelRatioF()
        self._paint_menu_background(painter, panel)

        # // cogs
        height_scale = panel.height() / panel.width()
        for rect, rotation in (
            (place(panel, 0, 1, 0.8 * height_scale, 0.8, 0, 1), 90),
            (place(panel, 1, 0, 0.5 * height_scale, 0.5, 1, 0), -90),
        ):
            pixmap = self.assets.scaled("settings/bg_cog.png", rect.width(), rect.height(), ratio)
            painter.save()
            painter.translate(rect.center())
            painter.rotate(rotation)
            painter.drawPixmap(
                QRectF(-rect.width() / 2, -rect.height() / 2, rect.width(), rect.height()),
                pixmap,
                QRectF(pixmap.rect()),
            )
            painter.restore()

        top_bar = place(panel, 0, 0, 1, 0.15)
        draw_text(
            painter,
            self.assets,
            "balthazar",
            "SETTINGS",
            place(top_bar, 0.5, 0.125, 0.95, 0.8, 0.5, 0),
            white,
            left=True,
        )
        self._paint_tabs(painter, panel)

        # // options
        for row, row_rect in self._row_rects(panel):
            if row is self.hovered_row:
                fill_rounded(painter, row_rect, QColor(255, 255, 255, 26))

            draw_text(
                painter,
                self.assets,
                "balthazar",
                row["name"],
                place(row_rect, 0.03, 0.5, 0.4, 0.65, 0, 0.5),
                white,
                left=True,
            )
            if row["type"] == "toggle":
                self._paint_toggle(painter, row, row_rect)
            elif row["type"] == "slider":
                self._paint_slider(painter, row, row_rect)
            elif row["type"] == "cycle":
                self._paint_cycle(painter, row, row_rect)
            elif row["type"] == "text":
                self._paint_text(painter, row, row_rect)
            else:
                self._paint_choices(painter, row, row_rect)

        # // restore
        restore = self._restore_rect(panel)
        shade = self._shade(("restore",))
        fill_rounded(painter, restore, QColor(0, 0, 0), 0.25)
        icon = self.assets.fit_rect("settings/restore.png", place(restore, 0.05, 0.5, 0.125, 0.8, 0, 0.5))
        pixmap = self.assets.scaled("settings/restore.png", icon.width(), icon.height(), ratio)
        painter.setOpacity(shade)
        painter.drawPixmap(icon, pixmap, QRectF(pixmap.rect()))
        painter.setOpacity(1.0)
        draw_text(
            painter,
            self.assets,
            "balthazar",
            "Restore Default",
            place(restore, 0.2, 0.5, 0.75, 0.8, 0, 0.5),
            QColor.fromRgbF(shade, shade, shade),
            left=True,
        )

        # // close
        close = self._close_rect(panel)
        shade = self._shade(("close",))
        stroke = 3.5 * self.panel_scale
        painter.setPen(QPen(QColor.fromRgbF(shade, shade, shade), stroke))
        painter.setBrush(QColor(0, 0, 0))
        painter.drawEllipse(close.adjusted(-stroke / 2, -stroke / 2, stroke / 2, stroke / 2))
        draw_text(painter, self.assets, "source_sans_bold", "X", close, QColor.fromRgbF(shade, shade, shade))

    def _paint_dialog(self, painter, dialog):
        white = QColor(255, 255, 255)
        self._paint_menu_background(painter, dialog)
        draw_text(
            painter, self.assets, "balthazar", "Restore Defaults", place(dialog, 0.5, 0.045, 0.95, 0.2, 0.5, 0), white
        )
        draw_text(
            painter,
            self.assets,
            "balthazar",
            "Are you sure you want to reset all your settings?",
            place(dialog, 0.5, 0.35, 0.95, 0.225, 0.5, 0),
            white,
        )
        for text, x in (("YES", 0.25), ("NO", 0.75)):
            button = place(dialog, x, 0.8, 0.39, 0.225, 0.5, 0.5)
            shade = self._shade((text.lower(),))
            fill_rounded(painter, button, QColor(0, 0, 0))
            draw_text(
                painter,
                self.assets,
                "balthazar",
                text,
                place(button, 0.5, 0.5, 0.9, 0.8, 0.5, 0.5),
                QColor.fromRgbF(shade, shade, shade),
                bold=True,
            )

    # // api

    @override
    def paintEvent(self, event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        if GRABS_DESKTOP:
            painter.drawPixmap(QRectF(self.rect()), self.backdrop, QRectF(self.backdrop.rect()))
            painter.setOpacity(self._blur_size() / BLUR_SIZE)
            painter.drawPixmap(QRectF(self.rect()), self.blurred_backdrop, QRectF(self.blurred_backdrop.rect()))
            painter.setOpacity(1.0)
        else:
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
            painter.fillRect(self.rect(), QColor(0, 0, 0, round(90 * self._blur_size() / BLUR_SIZE)))
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)

        if self.shown["panel"]:
            self._paint_panel(painter, self._menu_rect("panel"))

        if self.shown["dialog"]:
            self._paint_dialog(painter, self._menu_rect("dialog"))

        painter.end()

    @override
    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self.dragging is not None:
            self._drag_slider(self.dragging, event.position().x())

        hovered_before = (self.hovered, self.hovered_row)
        self._update_hover()
        if self.dragging is not None or (self.hovered, self.hovered_row) != hovered_before:
            self.update()

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton or self.slides:
            return

        point = event.position()
        target = self._target_at(point)
        if self.editing is not None and not self._edits(target):
            self._stop_typing(True)

        menu = "dialog" if self.shown["dialog"] else "panel"
        if target is None and not self._menu_rect(menu).contains(point):
            self._close()

            return

        if target is not None and target[0] in ("slider", "thumb"):
            self._play("click")
            self.dragging = target[1]
            self._drag_slider(self.dragging, point.x())
        else:
            self.pressed = target

        self._update_hover()
        self.update()

    @override
    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton:
            return

        target = _button(self._target_at(event.position()))
        if self.dragging is not None:
            self._play("click")
            self.dragging = None
            config.save(self.settings)
        elif target is not None and target == _button(self.pressed):
            self._click(target)

        self.pressed = None
        self._update_hover()
        self.update()

    @override
    def keyPressEvent(self, event: QKeyEvent) -> None:
        if self.editing is None:
            if event.key() == Qt.Key.Key_Escape:
                self._close()

            return

        if event.key() in (Qt.Key.Key_Escape, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self._stop_typing(event.key() != Qt.Key.Key_Escape)
        elif event.key() in (Qt.Key.Key_Backspace, Qt.Key.Key_Delete):
            self.typed = "" if self.all_selected else self.typed[:-1]
            self.all_selected = False
            self._show_caret()
        elif event.matches(QKeySequence.StandardKey.SelectAll):
            self.all_selected = bool(self.typed)
        elif event.key() in (Qt.Key.Key_Left, Qt.Key.Key_Right, Qt.Key.Key_Home, Qt.Key.Key_End):
            self.all_selected = False
        elif event.matches(QKeySequence.StandardKey.Paste):
            self._type(self.editing, QGuiApplication.clipboard().text())
        elif event.modifiers() not in (
            Qt.KeyboardModifier.ControlModifier,
            Qt.KeyboardModifier.ControlModifier | Qt.KeyboardModifier.ShiftModifier,
        ):
            self._type(self.editing, event.text())

        self.update()

    @override
    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.ActivationChange and not self.isActiveWindow():
            self._close()

        super().changeEvent(event)

    def open(self) -> None:
        if self.isVisible():
            self.activateWindow()

            return

        screen = QGuiApplication.screenAt(QCursor.pos()) or QGuiApplication.primaryScreen()
        geometry = screen.geometry()
        if GRABS_DESKTOP:
            self.backdrop = screen.grabWindow(0)
            self.blurred_backdrop = _blurred(self.backdrop, geometry.width(), geometry.height())

        self.screen_count = len(QGuiApplication.screens())
        self.panel_scale = min(1.0, geometry.width() * 0.9 / PANEL_WIDTH, geometry.height() * 0.9 / PANEL_HEIGHT)
        if startup.FROZEN:
            self.settings.start_with_windows = startup.is_enabled()

        self.closing = False
        self._snap_sliders()
        self.setScreen(screen)
        self.setGeometry(geometry)
        self.show()
        take_focus(self)
        self._play("open")
        self._slide("panel", True)

    def update_screens(self) -> None:
        self.screen_count = len(QGuiApplication.screens())
        if self.hovered is not None and self.hovered[0] == "choice":
            self.hovered = None

        if self.pressed is not None and self.pressed[0] == "choice":
            self.pressed = None

        self.update()
