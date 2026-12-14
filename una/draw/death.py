# // stdlib
from dataclasses import dataclass

# // packages
from PySide6.QtGui import QColor, QFontMetricsF, QImage, QPainter
from PySide6.QtCore import QPointF, QRectF, QSize, Qt

# // modules
from ..assets import Assets
from ..roblox import Color

# // constants
DARK_RED = (0.349, 0.0, 0.0)
WHITE = (1.0, 1.0, 1.0)
STATIC_IMAGES = ("death/static_1.png", "death/static_2.png", "death/static_3.png")
BUTTONS = ("Exit", "Revive")
PIXELS_PER_TEXT_SIZE = 0.844

# // types


@dataclass
class DeathGui:
    white_transparency: float = 1.0

    holder_visible: bool = False
    machine_size: float = 1.0
    machine_transparency: float = 0.0
    focus_transparency: float = 0.1
    static_index: int = 0
    black_fade_transparency: float = 1.0

    paragraphs: tuple[str, ...] = ()
    message_color: Color = WHITE
    buttons_visible: bool = False

    transparency: float = 0.0

    @property
    def message(self) -> str:
        return "<br/>".join(self.paragraphs)


# // state

word_widths: dict[str, float] = {}
fits: dict[tuple[tuple[str, ...], int, int], tuple[int, list[str]]] = {}

# // functions


def _wrap(words: list[str], max_width: float, scale: float, space: float) -> tuple[list[str], float]:
    if not words:
        return [""], 0.0

    lines = [words[0]]
    line_width = word_widths[words[0]] * scale
    widest = 0.0
    for word in words[1:]:
        width = word_widths[word] * scale
        if line_width + space + width <= max_width:
            lines[-1] += " " + word
            line_width += space + width
        else:
            widest = max(widest, line_width)
            lines.append(word)
            line_width = width

    return lines, max(widest, line_width)


def _fit(assets: Assets, paragraphs: tuple[str, ...], width: float, height: float) -> tuple[int, list[str]]:
    key = (paragraphs, int(width), int(height))
    fit = fits.get(key)
    if fit is not None:
        return fit

    metrics = QFontMetricsF(assets.font("accanthis", 100))
    paragraph_words = [paragraph.split() for paragraph in paragraphs]
    for words in paragraph_words:
        for word in words:
            if word not in word_widths:
                word_widths[word] = metrics.horizontalAdvance(word) / 100

    space = metrics.horizontalAdvance(" ") / 100
    fit = (1, [" ".join(words) for words in paragraph_words])
    for size in range(int(height), 0, -1):
        scale = size * PIXELS_PER_TEXT_SIZE
        lines, widest = [], 0.0
        for words in paragraph_words:
            paragraph_lines, paragraph_width = _wrap(words, width, scale, space * scale)
            lines += paragraph_lines
            widest = max(widest, paragraph_width)

        if widest <= width and len(lines) * size <= height:
            fit = (size, lines)
            break

    if len(fits) > 512:
        fits.clear()

    fits[key] = fit

    return fit


def _draw_text(painter: QPainter, assets: Assets, paragraphs: tuple[str, ...], rect: QRectF, color: Color) -> None:
    if not paragraphs:
        return

    size, lines = _fit(assets, paragraphs, rect.width(), rect.height())
    font = assets.font("accanthis", size * PIXELS_PER_TEXT_SIZE)
    metrics = QFontMetricsF(font)

    glyph_height = metrics.ascent() + metrics.descent()
    top = rect.center().y() - len(lines) * size / 2
    origins = []
    for index, line in enumerate(lines):
        x = rect.center().x() - metrics.horizontalAdvance(line) / 2
        baseline = top + index * size + (size - glyph_height) / 2 + metrics.ascent()
        origins.append(QPointF(x, baseline))

    painter.setFont(font)
    painter.setPen(Qt.GlobalColor.black)
    for x_offset, y_offset in ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)):
        for line, origin in zip(lines, origins, strict=True):
            painter.drawText(origin + QPointF(x_offset, y_offset), line)

    painter.setPen(QColor.fromRgbF(*color))
    for line, origin in zip(lines, origins, strict=True):
        painter.drawText(origin, line)


def _machine_rect(width: float, height: float, size: float) -> QRectF:
    aspect = 1.78
    box_width, box_height = width * size, height * size
    if box_width > box_height * aspect:
        box_width = box_height * aspect
    else:
        box_height = box_width / aspect

    scaled_width, scaled_height = box_width * 1.14, box_height * 1.14

    return QRectF((width - scaled_width) / 2, 0, scaled_width, scaled_height)


# // api


def button_rects(width: float, height: float) -> dict[str, QRectF]:
    button_width, button_height = width * 0.125, height * 0.075
    left = (width - len(BUTTONS) * button_width - (len(BUTTONS) - 1) * 100) / 2
    top = height * 0.75 - button_height / 2

    return {
        name: QRectF(left + index * (button_width + 100), top, button_width, button_height)
        for index, name in enumerate(BUTTONS)
    }


class DeathPainter:
    def __init__(self, gui: DeathGui, assets: Assets):
        self.gui = gui
        self.assets = assets
        self.layer = QImage(1, 1, QImage.Format.Format_ARGB32_Premultiplied)

    def _holder(self, painter: QPainter, width: int, height: int) -> None:
        gui = self.gui
        screen = QRectF(0, 0, width, height)
        painter.fillRect(screen, Qt.GlobalColor.white)
        painter.setOpacity(1 - gui.machine_transparency)
        painter.drawImage(_machine_rect(width, height, gui.machine_size), self.assets.image("death/machine.png"))
        painter.setOpacity(1 - gui.focus_transparency)
        painter.drawPixmap(0, 0, self.assets.scaled("death/vignette_focus.png", width, height))
        painter.setOpacity(1.0)

        message_rect = QRectF(width * 0.125, height * 0.4375, width * 0.75, height * 0.125)
        _draw_text(painter, self.assets, gui.paragraphs, message_rect, gui.message_color)
        painter.drawPixmap(0, 0, self.assets.tinted("death/vignette.png", width, height, (0.0, 0.0, 0.0)))
        painter.setOpacity(0.1)
        painter.drawPixmap(0, 0, self.assets.scaled(STATIC_IMAGES[gui.static_index], width + 100, height + 100))
        painter.setOpacity(1.0)

        if gui.black_fade_transparency < 1:
            painter.fillRect(screen, QColor.fromRgbF(*DARK_RED, 1 - gui.black_fade_transparency))

        if gui.buttons_visible:
            for name, rect in button_rects(width, height).items():
                painter.fillRect(rect, Qt.GlobalColor.black)
                _draw_text(painter, self.assets, (name,), rect, WHITE)

    def _screen(self, painter: QPainter, width: int, height: int) -> None:
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        if self.gui.holder_visible:
            self._holder(painter, width, height)

        if self.gui.white_transparency < 1:
            painter.fillRect(QRectF(0, 0, width, height), QColor.fromRgbF(*DARK_RED, 1 - self.gui.white_transparency))

    def paint(self, painter: QPainter, width: int, height: int) -> None:
        opacity = 1 - self.gui.transparency
        if opacity <= 0.003:
            return

        if opacity >= 0.997:
            self._screen(painter, width, height)

            return

        ratio = painter.device().devicePixelRatioF()
        size = QSize(round(width * ratio), round(height * ratio))
        if self.layer.size() != size:
            self.layer = QImage(size, QImage.Format.Format_ARGB32_Premultiplied)

        self.layer.setDevicePixelRatio(ratio)
        self.layer.fill(Qt.GlobalColor.transparent)
        layer_painter = QPainter(self.layer)
        self._screen(layer_painter, width, height)
        layer_painter.end()

        painter.setOpacity(opacity)
        painter.drawImage(0, 0, self.layer)
        painter.setOpacity(1.0)
