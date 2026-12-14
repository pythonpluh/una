# // packages
from PySide6.QtGui import QColor, QFontMetricsF, QPainter, QPainterPath, QPen
from PySide6.QtCore import QPointF, QRectF, Qt

# // modules
from ..roblox import Color
from ..assets import Assets

# // constants
LINE_HEIGHTS = {"balthazar": 1.0, "source_sans": 1.257, "gotham_bold": 1.219}

# // state

word_widths: dict[tuple[str, str], tuple[list[float], float]] = {}
fits: dict[tuple[str, str, int, int], tuple[int, list[str]]] = {}

# // functions


def _clamp(value: float) -> float:
    return 0.0 if value < 0 else 1.0 if value > 1 else float(value)


def _wrap(words: list[str], widths: list[float], space: float, max_width: float) -> tuple[list[str], float]:
    lines = [words[0]]
    line_width = widths[0]
    widest = 0.0
    for word, width in zip(words[1:], widths[1:], strict=True):
        if line_width + space + width <= max_width:
            lines[-1] += " " + word
            line_width += space + width
        else:
            widest = max(widest, line_width)
            lines.append(word)
            line_width = width

    return lines, max(widest, line_width)


def _fit(assets: Assets, font_name: str, text: str, width: float, height: float) -> tuple[int, list[str]]:
    key = (font_name, text, int(width), int(height))
    fit = fits.get(key)
    if fit is not None:
        return fit

    measured = word_widths.get((font_name, text))
    if measured is None:
        metrics = QFontMetricsF(assets.font(font_name, 100))
        measured = ([metrics.horizontalAdvance(word) for word in text.split()], metrics.horizontalAdvance(" "))
        word_widths[(font_name, text)] = measured

    words = text.split() or [""]
    widths, space = measured[0] or [0.0], measured[1]
    line_height = LINE_HEIGHTS[font_name]
    fit = (1, [text])
    for size in range(min(100, int(height / line_height)), 0, -1):
        scale = size / 100
        lines, widest = _wrap(words, [word * scale for word in widths], space * scale, width)
        if widest <= width and len(lines) * size * line_height <= height:
            fit = (size, lines)
            break

    if len(fits) > 512:
        fits.clear()
        word_widths.clear()

    fits[key] = fit

    return fit


# // api


def qt_color(rgb: Color, alpha: float = 1.0) -> QColor:
    return QColor.fromRgbF(_clamp(rgb[0]), _clamp(rgb[1]), _clamp(rgb[2]), _clamp(alpha))


def draw_image(
    painter: QPainter,
    assets: Assets,
    image: str,
    rect: QRectF,
    opacity: float,
    fit: bool = True,
) -> None:
    if opacity <= 0.003:
        return

    rect = assets.fit_rect(image, rect) if fit else rect
    pixmap = assets.scaled(image, rect.width(), rect.height(), painter.device().devicePixelRatioF())
    painter.setOpacity(opacity)
    painter.drawPixmap(rect, pixmap, QRectF(pixmap.rect()))
    painter.setOpacity(1.0)


def draw_scaled_text(
    painter: QPainter,
    assets: Assets,
    font_name: str,
    text: str,
    rect: QRectF,
    rgb: Color,
    alpha: float,
    stroke_alpha: float = 0.0,
) -> None:
    if alpha <= 0.003 and stroke_alpha <= 0.003:
        return

    size, lines = _fit(assets, font_name, text, rect.width(), rect.height())
    font = assets.font(font_name, size)
    line_height = size * LINE_HEIGHTS[font_name]
    top = rect.center().y() - len(lines) * line_height / 2
    if stroke_alpha <= 0.003:
        painter.setFont(font)
        painter.setPen(qt_color(rgb, alpha))
        for index, line in enumerate(lines):
            line_rect = QRectF(rect.x(), top + index * line_height, rect.width(), line_height)
            painter.drawText(line_rect, Qt.AlignmentFlag.AlignCenter, line)

        return

    metrics = QFontMetricsF(font)
    path = QPainterPath()
    for index, line in enumerate(lines):
        x = rect.center().x() - metrics.horizontalAdvance(line) / 2
        baseline = top + (index + 0.5) * line_height + (metrics.ascent() - metrics.descent()) / 2
        path.addText(QPointF(x, baseline), font, line)

    painter.save()
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.setPen(
        QPen(
            qt_color((0, 0, 0), stroke_alpha),
            2.0,
            Qt.PenStyle.SolidLine,
            Qt.PenCapStyle.RoundCap,
            Qt.PenJoinStyle.RoundJoin,
        )
    )
    painter.drawPath(path)
    if alpha > 0.003:
        painter.fillPath(path, qt_color(rgb, alpha))

    painter.restore()
