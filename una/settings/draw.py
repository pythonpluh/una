# // packages
from PySide6.QtGui import QColor, QFontMetricsF, QPainter, QPainterPath, QPainterPathStroker
from PySide6.QtCore import QPointF, QRectF, Qt

# // modules
from ..assets import Assets

# // state

text_fits = {}

# // functions


def _fit_text(assets, font_name, text, width, height, bold):
    key = (font_name, bold, text, round(width, 1), round(height, 1))
    fit = text_fits.get(key)
    if fit is not None:
        return fit

    metrics = QFontMetricsF(assets.font(font_name, 100, bold))
    words = text.split(" ")
    word_widths = [metrics.horizontalAdvance(word) / 100 for word in words]
    space_width = metrics.horizontalAdvance(" ") / 100
    line_height = metrics.height() / 100

    fit = (1, [text])
    for size in range(min(100, int(height / line_height)), 0, -1):
        if max(word_widths) * size > width:
            continue

        lines, line, line_width = [], [], 0.0
        for word, word_width in zip(words, word_widths, strict=True):
            added_width = (space_width * size if line else 0.0) + word_width * size
            if line and line_width + added_width > width:
                lines.append(" ".join(line))
                line, line_width = [word], word_width * size
            else:
                line.append(word)
                line_width += added_width

        lines.append(" ".join(line))
        if len(lines) * size * line_height <= height:
            fit = (size, lines)

            break

    if len(text_fits) > 512:
        text_fits.clear()

    text_fits[key] = fit

    return fit


def _fit_line(assets, font_name, text, width, height, smallest):
    metrics = QFontMetricsF(assets.font(font_name, 100))
    text_width = metrics.horizontalAdvance(text) / 100

    size = min(100, int(height / (metrics.height() / 100)))
    while size - 1 >= smallest and text_width * size > width:
        size -= 1

    return size


# // api


def place(
    parent: QRectF,
    x: float,
    y: float,
    width: float,
    height: float,
    anchor_x: float = 0.0,
    anchor_y: float = 0.0,
) -> QRectF:
    rect_width, rect_height = parent.width() * width, parent.height() * height
    left = parent.x() + parent.width() * x - rect_width * anchor_x
    top = parent.y() + parent.height() * y - rect_height * anchor_y

    return QRectF(left, top, rect_width, rect_height)


def fill_rounded(painter: QPainter, rect: QRectF, color: QColor, corner: float = 1.0) -> None:
    radius = min(rect.width(), rect.height()) * min(corner, 0.5)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(color)
    painter.drawRoundedRect(rect, radius, radius)


def draw_text(
    painter: QPainter,
    assets: Assets,
    font_name: str,
    text: str,
    rect: QRectF,
    color: QColor,
    left: bool = False,
    bold: bool = False,
    caret: bool = False,
    selected: bool = False,
) -> None:
    size, lines = _fit_text(assets, font_name, text, rect.width(), rect.height(), bold)
    font = assets.font(font_name, size, bold)
    metrics = QFontMetricsF(font)
    top = rect.center().y() - len(lines) * metrics.height() / 2

    painter.setFont(font)
    painter.setPen(color)
    for index, line in enumerate(lines):
        x = rect.x() if left else rect.center().x() - metrics.horizontalAdvance(line) / 2
        y = top + index * metrics.height()
        if selected:
            painter.fillRect(QRectF(x, y, metrics.horizontalAdvance(line), metrics.height()), QColor(0, 120, 215))
            painter.setPen(QColor(255, 255, 255))

        painter.drawText(QPointF(x, y + metrics.ascent()), line)
        if caret and index == len(lines) - 1:
            caret_width = max(1.0, metrics.height() / 12)
            painter.fillRect(QRectF(x + metrics.horizontalAdvance(line), y, caret_width, metrics.height()), color)


def draw_line(
    painter: QPainter,
    assets: Assets,
    font_name: str,
    text: str,
    rect: QRectF,
    color: QColor,
    smallest: float,
    editing: bool = False,
    caret: bool = False,
    selected: bool = False,
) -> None:
    font = assets.font(font_name, _fit_line(assets, font_name, text, rect.width(), rect.height(), smallest))
    metrics = QFontMetricsF(font)
    caret_width = max(1.0, metrics.height() / 12)
    if not editing:
        text = metrics.elidedText(text, Qt.TextElideMode.ElideRight, rect.width())

    text_width = metrics.horizontalAdvance(text)
    x = rect.x() + min(0.0, rect.width() - text_width - caret_width) if editing else rect.x()
    y = rect.center().y() - metrics.height() / 2

    painter.save()
    if editing:
        painter.setClipRect(rect)

    painter.setFont(font)
    painter.setPen(color)
    if selected:
        painter.fillRect(QRectF(x, y, text_width, metrics.height()), QColor(0, 120, 215))
        painter.setPen(QColor(255, 255, 255))

    painter.drawText(QPointF(x, y + metrics.ascent()), text)
    if caret:
        painter.fillRect(QRectF(x + text_width, y, caret_width, metrics.height()), color)

    painter.restore()


# // temporary
def heart_path(rect: QRectF) -> QPainterPath:
    x, y, width, height = rect.x(), rect.y() + rect.height() * 0.04, rect.width(), rect.height() * 0.9
    heart = QPainterPath(QPointF(x + width / 2, y + height))
    heart.cubicTo(
        x + width * 0.1, y + height * 0.62, x - width * 0.05, y + height * 0.25, x + width * 0.25, y + height * 0.05
    )
    heart.cubicTo(
        x + width * 0.4, y - height * 0.04, x + width * 0.5, y + height * 0.12, x + width / 2, y + height * 0.22
    )
    heart.cubicTo(
        x + width * 0.5, y + height * 0.12, x + width * 0.6, y - height * 0.04, x + width * 0.75, y + height * 0.05
    )
    heart.cubicTo(x + width * 1.05, y + height * 0.25, x + width * 0.9, y + height * 0.62, x + width / 2, y + height)

    return heart


# // temporary
def speaker_path(rect: QRectF) -> QPainterPath:
    x, y, side = rect.x(), rect.y(), rect.width()

    speaker = QPainterPath()
    speaker.addRoundedRect(QRectF(x + side * 0.04, y + side * 0.34, side * 0.2, side * 0.32), side * 0.04, side * 0.04)
    cone = QPainterPath(QPointF(x + side * 0.2, y + side * 0.34))
    cone.lineTo(x + side * 0.5, y + side * 0.1)
    cone.lineTo(x + side * 0.5, y + side * 0.9)
    cone.lineTo(x + side * 0.2, y + side * 0.66)
    cone.closeSubpath()
    speaker = speaker.united(cone)

    stroker = QPainterPathStroker()
    stroker.setWidth(side * 0.09)
    stroker.setCapStyle(Qt.PenCapStyle.RoundCap)
    for radius in (0.18, 0.34):
        wave = QPainterPath()
        bounds = QRectF(x + side * (0.5 - radius), y + side * (0.5 - radius), side * radius * 2, side * radius * 2)
        wave.arcMoveTo(bounds, 45)
        wave.arcTo(bounds, 45, -90)
        speaker = speaker.united(stroker.createStroke(wave))

    return speaker
