# // stdlib
from collections.abc import Callable
import random
import math
import re

# // modules
from .roblox import Routine, TweenInfo, UDim2, scheduler, tween_service
from .gui import Cursor, Gui, Layout, Letter
from .assets import Assets

# // constants
TEXT_SIZE = 20
LINE_HEIGHT = TEXT_SIZE * 1.25 + 6
LETTER_TWEEN = TweenInfo(0.18, "Back", "Out")
CATCH_UP_TIME = 0.25
LETTER_WIDTHS = { # // i gotta kill myself for dis
    " ": 4,
    "!": 6,
    '"': 6,
    "#": 11,
    "$": 10,
    "%": 18,
    "&": 12,
    "'": 4,
    "(": 6,
    ")": 6,
    "*": 10,
    "+": 11,
    ",": 4,
    "-": 7,
    ".": 4,
    "/": 6,
    "0": 11,
    "1": 8,
    "2": 10,
    "3": 9,
    "4": 10,
    "5": 9,
    "6": 10,
    "7": 8,
    "8": 10,
    "9": 10,
    ":": 4,
    ";": 4,
    "<": 11,
    "=": 11,
    ">": 11,
    "?": 8,
    "@": 17,
    "A": 12,
    "B": 12,
    "C": 12,
    "D": 13,
    "E": 12,
    "F": 10,
    "G": 13,
    "H": 14,
    "I": 6,
    "J": 8,
    "K": 12,
    "L": 9,
    "M": 16,
    "N": 14,
    "O": 14,
    "P": 11,
    "Q": 14,
    "R": 12,
    "S": 10,
    "T": 10,
    "U": 13,
    "V": 12,
    "W": 18,
    "X": 12,
    "Y": 10,
    "Z": 10,
    "[": 5,
    "\\": 6,
    "]": 5,
    "^": 12,
    "_": 8,
    "`": 9,
    "a": 10,
    "b": 10,
    "c": 9,
    "d": 10,
    "e": 10,
    "f": 7,
    "g": 10,
    "h": 11,
    "i": 6,
    "j": 5,
    "k": 10,
    "l": 6,
    "m": 16,
    "n": 11,
    "o": 10,
    "p": 10,
    "q": 10,
    "r": 7,
    "s": 8,
    "t": 6,
    "u": 11,
    "v": 9,
    "w": 14,
    "x": 8,
    "y": 8,
    "z": 8,
    "{": 6,
    "|": 8,
    "}": 6,
    "~": 12,
}

# // functions


def _line_width(line: str) -> int:
    return sum(LETTER_WIDTHS[character] for character in line)


def _pick_wobblers(letters: list[Letter]) -> set[Letter]:
    count = math.floor(len(letters) * 0.33 + 0.5)
    if count <= 0:
        return set()

    indexes = list(range(len(letters)))
    random.shuffle(indexes)

    return {letters[index] for index in indexes[:count]}


# // api


class Dialogue:
    def __init__(self, gui: Gui, layout: Layout, assets: Assets):
        self.box = gui.dialogue_box
        self.layout = layout
        self.blink_thread = None
        self.wobbling = False
        self.version = 0

    def _destroy_active_text(self):
        self.wobbling = False
        scheduler.cancel(self.blink_thread)
        self.blink_thread = None
        for letter in self.box.letters:
            letter.alive = False

        self.box.letters = []
        self.box.cursor = None

    def _wrap(self, text, scale=1.0):
        max_width = self.layout.dialogue_text_rect().width() / scale
        lines = []
        for line in text.split("\n"):
            if line == "":
                lines.append("")
            elif 0 < max_width < _line_width(line):
                current = ""
                for word in line.split():
                    candidate = word if current == "" else current + " " + word
                    if _line_width(candidate) <= max_width:
                        current = candidate
                    else:
                        if current:
                            lines.append(current)

                        current = word
                        while _line_width(current) > max_width:
                            cut = 1
                            while cut < len(current) and _line_width(current[: cut + 1]) <= max_width:
                                cut += 1

                            lines.append(current[:cut])
                            current = current[cut:]

                if current:
                    lines.append(current)
            else:
                lines.append(line)

        return lines or [""]

    def _fit(self, text):
        text_top = self.layout.dialogue_text_rect().top()
        room = self.layout.dialogue_background_rect().bottom() - text_top

        size = TEXT_SIZE
        lines = self._wrap(text)
        while size > 14 and len(lines) * LINE_HEIGHT * size / TEXT_SIZE > room:
            size -= 1
            lines = self._wrap(text, size / TEXT_SIZE)

        return size, lines

    def _build_text(self, text):
        size, lines = self._fit(text)
        scale = size / TEXT_SIZE
        letters = []
        for line_index, line in enumerate(lines):
            yield None
            x = 0
            row_center = (line_index + 0.5) * LINE_HEIGHT * scale
            y = row_center - LINE_HEIGHT / 2
            for character in line:
                width = LETTER_WIDTHS[character] * scale
                rest_position = UDim2.from_offset(x, y)
                letters.append(Letter(character, rest_position, width * 1.25 + 2 * scale, size, rest_position))
                x += width

        return letters

    def _blink(self, cursor):
        yield 0.25
        while self.box.cursor is cursor:
            tween_service.play(cursor, TweenInfo(0.45, "Sine", "InOut"), text_transparency=1.0)
            yield 0.45
            if self.box.cursor is not cursor:
                break

            tween_service.play(cursor, TweenInfo(0.35, "Sine", "InOut"), text_transparency=0.0)
            yield 0.35

    def _wobble(self, letter):
        yield 0.3
        while self.wobbling and letter.alive:
            duration = 0.25 + random.random() * 0.15
            tween_service.play(
                letter,
                TweenInfo(duration, "Sine", "InOut"),
                position=letter.rest_position + UDim2.from_offset(random.randint(-1, 1), random.randint(-1, 1)),
                rotation=float(random.randint(-1, 1)),
            )
            yield duration
            if not (self.wobbling and letter.alive):
                break

            tween_service.play(
                letter, TweenInfo(duration, "Sine", "InOut"), rotation=0.0, position=letter.rest_position
            )
            yield duration

    def typewrite(
        self, name: str, text: str, speed: float, on_letter: Callable[[], None], ellipsis_delay: float = 0.0
    ) -> Routine:
        box = self.box
        self.version += 1
        version = self.version
        box.visible = True
        self._destroy_active_text()

        # // intro

        box.background_transparency = 1.0
        tween_service.play(box, TweenInfo(0.18, "Quad", "Out"), background_transparency=0.0)
        box.name = name
        box.name_offset = -14
        box.name_transparency = 1.0
        tween_service.play(box, TweenInfo(0.28, "Quint", "Out"), name_transparency=0.0, name_offset=0.0)

        letters = yield from self._build_text(text)
        if self.version != version:
            return

        box.letters = letters
        wobblers = _pick_wobblers(letters)
        typed = "".join(letter.text for letter in letters)
        pauses = {match.end() - 1 for match in re.finditer(r"\.{3,}", typed)}
        cursor = Cursor(letters[0].position if letters else UDim2(), letters[0].text_size if letters else TEXT_SIZE)
        box.cursor = cursor
        self.blink_thread = scheduler.spawn(self._blink(cursor))
        self.wobbling = True

        # // letters

        due = scheduler.now
        for index, letter in enumerate(letters):
            if letter.text != " " and random.random() > 0.25:
                on_letter()

            size = letter.text_size
            letter.position = letter.rest_position + UDim2.from_offset(0, 8 * size / TEXT_SIZE)
            letter.rotation = float(random.randint(-5, 5))
            letter.text_size = size * 1.15
            letter.text_transparency = 1.0
            tween_service.play(
                letter,
                LETTER_TWEEN,
                rotation=0.0,
                text_transparency=0.0,
                position=letter.rest_position,
                text_size=size,
            )
            tween_service.play(
                cursor,
                TweenInfo(0.12, "Quad", "Out"),
                position=letter.rest_position + UDim2.from_offset(letter.width, 0),
            )
            if letter in wobblers:
                scheduler.spawn(self._wobble(letter))

            due = max(due, scheduler.now - CATCH_UP_TIME) + speed + random.randint(-5, 5) / 1000
            due += ellipsis_delay if index in pauses else 0
            yield max(0.0, due - scheduler.now)
            if self.version != version:
                return

        yield 0.15
        if self.version != version:
            return

        scheduler.cancel(self.blink_thread)
        self.blink_thread = None
        tween_service.play(cursor, TweenInfo(0.3), text_transparency=1.0)

    def hide(self) -> Routine:
        box = self.box
        self.version += 1
        version = self.version
        self.wobbling = False
        scheduler.cancel(self.blink_thread)
        self.blink_thread = None

        info = TweenInfo(0.4)
        tween_service.play(box, info, background_transparency=1.0, name_transparency=1.0)
        for letter in box.letters:
            tween_service.play(letter, info, text_transparency=1.0)

        if box.cursor is not None:
            tween_service.play(box.cursor, info, text_transparency=1.0)

        yield 0.4
        if self.version == version:
            box.visible = False
