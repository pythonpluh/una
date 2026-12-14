# // packages
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QPainter

# // modules
from .labels import draw_image, draw_scaled_text, qt_color
from ..dialogue import LINE_HEIGHT, TEXT_SIZE
from ..gui import DialogueBox, Layout
from ..roblox import rgb
from ..assets import Assets
from .. import data

# // constants
WHITE = (1.0, 1.0, 1.0)

# // api


class DialoguePainter:
    def __init__(self, box: DialogueBox, layout: Layout, assets: Assets):
        self.box = box
        self.layout = layout
        self.assets = assets
        self.fonts = {size: assets.font("balthazar", size) for size in range(1, 41)}

    def paint(self, painter: QPainter) -> None:
        box = self.box
        layout = self.layout
        draw_image(
            painter,
            self.assets,
            data.DIALOGUE_BACKGROUND_IMAGE,
            layout.dialogue_background_rect(),
            1 - box.background_transparency,
            fit=False,
        )

        name_rect = layout.dialogue_name_rect().translated(box.name_offset, 0)
        draw_scaled_text(
            painter, self.assets, "balthazar", box.name, name_rect, rgb(255, 68, 153), 1 - box.name_transparency
        )

        # // letters

        text_rect = layout.dialogue_text_rect()
        for letter in box.letters:
            alpha = 1 - letter.text_transparency
            if alpha <= 0.003:
                continue

            rect = QRectF(
                text_rect.x() + letter.position.x_offset,
                text_rect.y() + letter.position.y_offset,
                letter.width,
                LINE_HEIGHT,
            )
            center = rect.center()
            painter.save()
            painter.translate(center)
            painter.rotate(letter.rotation)
            painter.translate(-center)
            painter.setFont(self.fonts[max(1, int(round(letter.text_size, 4)))])
            painter.setPen(qt_color(WHITE, alpha))
            painter.drawText(
                QRectF(rect.x(), rect.y(), TEXT_SIZE * 4, rect.height()),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                letter.text,
            )
            painter.restore()

        # // cursor

        cursor = box.cursor
        if cursor is not None and cursor.text_transparency < 0.997:
            position = QPointF(text_rect.x() + cursor.position.x_offset, text_rect.y() + cursor.position.y_offset)
            painter.setFont(self.fonts[round(cursor.text_size)])
            painter.setPen(qt_color(WHITE, 1 - cursor.text_transparency))
            painter.drawText(
                QRectF(position.x(), position.y(), TEXT_SIZE * 4, LINE_HEIGHT),
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                "|",
            )
