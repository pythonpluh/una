# // packages
from PySide6.QtGui import QColor, QImage, QPainter, QPen
from PySide6.QtCore import QPointF, QRectF, Qt

# // modules
from .labels import draw_image, draw_scaled_text, qt_color
from .dialogue import DialoguePainter
from ..gui import Gui, ImageLabel, Layout
from ..assets import Assets
from .. import data

# // constants
WHITE = (1.0, 1.0, 1.0)

# // api


class OverlayPainter:
    def __init__(self, gui: Gui, layout: Layout, assets: Assets):
        self.gui = gui
        self.layout = layout
        self.assets = assets
        self.dialogue_painter = DialoguePainter(gui.dialogue_box, layout, assets)
        self.petal_canvas = QImage(1, 1, QImage.Format.Format_ARGB32_Premultiplied)

    def _bg_fade(self, painter: QPainter) -> None:
        bg_fade = self.gui.bg_fade
        width, height = self.layout.width, self.layout.height
        if bg_fade.background_transparency < 0.997:
            painter.fillRect(
                QRectF(-8, -8, width + 16, height + 16), qt_color(WHITE, 1 - bg_fade.background_transparency)
            )

        if bg_fade.image_transparency < 0.997:
            image = self.assets.image(bg_fade.image)
            bottom_quarter = QRectF(0, image.height() * 0.75, image.width(), image.height() * 0.25)
            pixmap = self.assets.tinted(bg_fade.image, width / 4, height / 4, bg_fade.color, bottom_quarter)
            painter.save()
            painter.setOpacity(1 - bg_fade.image_transparency)
            painter.translate(width, height)
            painter.rotate(180)
            painter.drawPixmap(QRectF(0, 0, width, height), pixmap, QRectF(pixmap.rect()))
            painter.restore()

    def _glass(self, painter: QPainter, glass: ImageLabel, rect: QRectF, rotation: float) -> None:
        painter.fillRect(rect, qt_color(WHITE, 1 - glass.background_transparency))
        if glass.image_transparency < 0.997:
            pixmap = self.assets.tinted(glass.image, rect.width() / 2, rect.height() / 2, glass.color)
            center = rect.center()
            painter.save()
            painter.setOpacity(1 - glass.image_transparency)
            painter.translate(center)
            painter.rotate(rotation)
            painter.drawPixmap(
                QRectF(-rect.width() / 2, -rect.height() / 2, rect.width(), rect.height()),
                pixmap,
                QRectF(pixmap.rect()),
            )
            painter.restore()

    def _draw_petals(self, painter: QPainter) -> None:
        width, height = self.layout.width, self.layout.height
        for petal in self.gui.petals:
            if petal.image_transparency >= 0.997:
                continue

            pixmap = self.assets.tinted(
                petal.image, petal.size, petal.size, petal.color, ratio=painter.device().devicePixelRatioF()
            )
            painter.save()
            painter.translate(
                petal.position.x_scale * width + petal.position.x_offset,
                petal.position.y_scale * height + petal.position.y_offset,
            )
            painter.rotate(petal.rotation)
            painter.setOpacity(1 - petal.image_transparency)
            painter.drawPixmap(
                QRectF(-petal.size / 2, -petal.size / 2, petal.size, petal.size),
                pixmap,
                QRectF(pixmap.rect()),
            )
            painter.restore()

    def _petals(self, painter: QPainter) -> None:
        layer_opacity = 1 - self.gui.petal_layer.group_transparency
        if layer_opacity <= 0.003 or not self.gui.petals:
            return

        if layer_opacity >= 0.997:
            self._draw_petals(painter)

            return

        width, height = int(self.layout.width), int(self.layout.height)
        if self.petal_canvas.width() != width or self.petal_canvas.height() != height:
            self.petal_canvas = QImage(width, height, QImage.Format.Format_ARGB32_Premultiplied)

        self.petal_canvas.fill(Qt.GlobalColor.transparent)
        canvas = QPainter(self.petal_canvas)
        canvas.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        self._draw_petals(canvas)
        canvas.end()

        painter.setOpacity(layer_opacity)
        painter.drawImage(0, 0, self.petal_canvas)
        painter.setOpacity(1.0)

    def _hearts(self, painter: QPainter) -> None:
        layout = self.layout
        container = self.gui.heart_container
        opacity = 1 - container.transparency
        if opacity <= 0.003:
            return

        draw_image(painter, self.assets, data.HEART_COG_IMAGE, layout.heart_container_rect(), opacity, fit=False)
        for background in container.backgrounds:
            if background.visible:
                draw_image(painter, self.assets, background.image, layout.heart_background_rect(), opacity, fit=False)

        ratio = painter.device().devicePixelRatioF()
        for heart in sorted(container.hearts, key=lambda heart: heart.z_index):
            if not heart.visible:
                continue

            rect = layout.heart_rect(heart)
            pixmap = self.assets.tinted(heart.image, rect.width(), rect.height(), heart.color, ratio=ratio)
            painter.setOpacity(opacity)
            painter.drawPixmap(rect, pixmap, QRectF(pixmap.rect()))
            painter.setOpacity(1.0)
            if heart.broken:
                draw_image(painter, self.assets, heart.broken_image, rect, opacity, fit=False)

    def _heart_flash(self, painter: QPainter) -> None:
        container = self.gui.flash_container
        center = QPointF(self.layout.width / 2, self.layout.height / 2)
        ratio = painter.device().devicePixelRatioF()

        painter.save()
        painter.translate(center)
        painter.rotate(container.rotation)
        painter.scale(container.scale, container.scale)
        painter.translate(-center)
        for heart in container.hearts:
            if heart.image_transparency >= 0.997:
                continue

            rect = self.layout.flash_heart_rect(heart)
            pixmap = self.assets.tinted(data.HEART_GIVEN_IMAGE, rect.width(), rect.height(), heart.color, ratio=ratio)
            painter.setOpacity(1 - heart.image_transparency)
            painter.drawPixmap(rect, pixmap, QRectF(pixmap.rect()))

        painter.restore()

    def _answers(self, painter: QPainter) -> None:
        buttons, popups = self.layout.answers_layout(self.gui)
        buttons.sort(key=lambda entry: (round(entry[0].z_index), entry[0].index))
        for button, rect in buttons:
            if button.background_transparency < 0.997:
                painter.fillRect(rect, qt_color(button.background_color, 1 - button.background_transparency))

            stroke = max(1.0, button.scale)
            painter.setPen(
                QPen(
                    qt_color(WHITE, 1 - button.stroke_transparency),
                    stroke,
                    Qt.PenStyle.SolidLine,
                    Qt.PenCapStyle.FlatCap,
                    Qt.PenJoinStyle.RoundJoin,
                )
            )
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRect(rect.adjusted(-stroke / 2, -stroke / 2, stroke / 2, stroke / 2))
            draw_scaled_text(
                painter,
                self.assets,
                "source_sans",
                button.text,
                rect,
                button.text_color,
                1 - button.text_transparency,
            )
            for ring in button.rings:
                ring_width = 1.02 * rect.width() * ring.scale
                ring_height = 1.12 * rect.height() * ring.scale
                painter.fillRect(
                    QRectF(
                        rect.center().x() - ring_width / 2,
                        rect.center().y() - ring_height / 2,
                        ring_width,
                        ring_height,
                    ),
                    qt_color(ring.color, 1 - ring.background_transparency),
                )

        for popup, rect in popups:
            draw_scaled_text(
                painter,
                self.assets,
                "gotham_bold",
                popup.text,
                rect,
                popup.color,
                1 - popup.text_transparency,
                1 - popup.stroke_transparency,
            )

    def paint(self, painter: QPainter) -> None:
        painter.setRenderHints(
            QPainter.RenderHint.Antialiasing
            | QPainter.RenderHint.SmoothPixmapTransform
            | QPainter.RenderHint.TextAntialiasing
        )
        gui = self.gui
        layout = self.layout
        if gui.container.visible:
            container = gui.container.position
            painter.save()
            painter.translate(
                container.x_scale * layout.width + container.x_offset,
                container.y_scale * layout.height + container.y_offset,
            )

            # // background

            self._bg_fade(painter)
            speed_lines = gui.speed_lines
            if speed_lines.visible:
                draw_image(
                    painter,
                    self.assets,
                    speed_lines.image,
                    QRectF(0, 0, layout.width, layout.height),
                    1 - speed_lines.image_transparency,
                    fit=False,
                )

            self._petals(painter)

            # // glass

            if gui.glass_shock.visible:
                self._glass(painter, gui.glass_shock, layout.glass_shock_rect(), 0.0)

            if gui.glass_attack.visible:
                self._glass(painter, gui.glass_attack, layout.glass_attack_rect(), 180.0)

            # // her

            self._answers(painter)
            for element in (gui.eyes, gui.sprite):
                if element.visible:
                    draw_image(
                        painter,
                        self.assets,
                        element.image,
                        layout.sprite_rect(element.position),
                        1 - element.image_transparency,
                    )

            attack = gui.yandere_attack
            if attack.visible:
                draw_image(painter, self.assets, attack.image, layout.yandere_attack_rect(attack.position), 1.0)

            # // attack

            if gui.attack_frame.visible:
                painter.fillRect(QRectF(0, 0, layout.width, layout.height), QColor(0, 0, 0))
                flash = layout.attack_flash_rect()
                center = flash.center()
                painter.save()
                painter.translate(center)
                painter.rotate(24)
                draw_image(
                    painter,
                    self.assets,
                    data.ATTACK_FLASH_IMAGE,
                    flash.translated(-center.x(), -center.y()),
                    1.0,
                )
                painter.restore()

            painter.restore()
            self._hearts(painter)

        if gui.dialogue_box.visible:
            self.dialogue_painter.paint(painter)

        if gui.flash_container.visible:
            self._heart_flash(painter)
