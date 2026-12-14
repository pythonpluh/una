# // stdlib
from dataclasses import dataclass
from typing import override
import random
import math
import time
import sys

# // packages
from PySide6.QtGui import QBrush, QCloseEvent, QColor, QGuiApplication, QImage, QPainter, QPaintEvent, QPen, QPolygonF
from PySide6.QtCore import QPointF, QRect, QRectF, QSize, Qt, QTimer
from PySide6.QtWidgets import QWidget

# // modules
from .windows import FLAGS, keep_on_top
from .files import ASSETS
from . import data

# // constants
CRACK_TIME = 0.12
FALL_DISTANCE = 1.24
GLASS_EDGE = (
    (0, 0),
    (383, 0),
    (447, 0),
    (479, 0),
    (502, 0),
    (540, 0),
    (608, 0),
    (878, 0),
    (1024, 0),
    (1024, 193),
    (1024, 465),
    (1024, 576),
    (828, 576),
    (575, 576),
    (412, 576),
    (226, 576),
    (0, 576),
    (0, 341),
    (0, 65),
)

# // types


@dataclass(frozen=True)
class Snapshot:
    image: QImage
    rect: tuple[int, int, int, int]


@dataclass
class _Shard:
    shape: QPolygonF
    center: QPointF
    edge: QPen

    delay: float
    lifetime: float
    drift: QPointF
    rotation: float


# // state

_windows: set["_Window"] = set()

# // functions


class _Window(QWidget):
    def __init__(self, crumble: "Crumble", origin: QPointF, ratio: float, started_at: float):
        super().__init__(None, FLAGS | Qt.WindowType.WindowTransparentForInput)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        keep_on_top(self)

        self.crumble = crumble
        self.origin = origin
        self.ratio = ratio
        self.started_at = started_at
        self.timer = QTimer(self)
        self.timer.setTimerType(Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self._tick)
        self.timer.start(16)

    def _tick(self) -> None:
        if time.perf_counter() - self.started_at >= self.crumble.duration:
            self.close()

            return

        self.update()

    @override
    def closeEvent(self, event: QCloseEvent) -> None:
        self.timer.stop()
        _windows.discard(self)
        super().closeEvent(event)

    @override
    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)

        painter.scale(1 / self.ratio, 1 / self.ratio)
        painter.translate(self.origin)
        self.crumble.paint(painter, time.perf_counter() - self.started_at)
        painter.end()


# // api


class Crumble:
    def __init__(self, image: QImage):
        self.image = QImage(image)
        glass = QImage(str(ASSETS / "images" / data.GLASS_IMAGE))
        painter = QPainter(glass)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceIn)
        painter.fillRect(glass.rect(), Qt.GlobalColor.red)
        painter.end()

        painter = QPainter(self.image)
        painter.fillRect(image.rect(), QColor(89, 0, 0, 70))
        painter.drawImage(image.rect(), glass)
        painter.end()

        self.texture = QBrush(self.image)
        self.shards = self._break_glass()
        self.duration = max(shard.delay + shard.lifetime for shard in self.shards)

        fall = self.image.height() * FALL_DISTANCE
        self.bounds = QRectF(self.image.rect()).adjusted(-6, 0, 6, 0)
        for shard in self.shards:
            rect = shard.shape.boundingRect()
            radius = math.hypot(rect.width(), rect.height()) / 2 + shard.edge.widthF()
            path = QRectF(shard.center, shard.center + shard.drift).normalized()
            self.bounds = self.bounds.united(path.adjusted(-radius, -radius, radius, radius + fall))

    def _break_glass(self) -> list[_Shard]:
        width, height = self.image.width(), self.image.height()
        impact = QPointF(width * 0.49, height * 0.32)
        edge = [QPointF(x * width / 1024, y * height / 576) for x, y in GLASS_EDGE]
        size = min(width, height)
        red = QPen(QColor(255, 60, 60), max(1.0, size / 360))
        black = QPen(Qt.GlobalColor.black, max(1.0, size / 220))

        shards = []
        inner = [impact] * len(edge)
        for ring, distance in enumerate((0.15, 0.43, 0.72, 1.0)):
            outer = (
                edge
                if distance == 1
                else [impact + (point - impact) * random.uniform(distance - 0.1, distance + 0.1) for point in edge]
            )
            for index, point in enumerate(outer):
                vertices = [inner[index - 1], outer[index - 1], point]
                if ring:
                    vertices.append(inner[index])

                shape = QPolygonF(vertices)
                center = shape.boundingRect().center()
                direction = center - impact
                drift = direction * random.uniform(0.12, 0.34) + QPointF(
                    size * random.uniform(-0.13, 0.13), -height * random.uniform(0.1, 0.38)
                )
                shards.append(
                    _Shard(
                        shape,
                        center,
                        red if random.random() < 0.4 else black,
                        CRACK_TIME + ring * 0.053 + random.uniform(0, 0.096),
                        random.uniform(0.47, 0.79),
                        drift,
                        random.uniform(-95, 95),
                    )
                )

            inner = outer

        return shards

    def paint(self, painter: QPainter, elapsed: float) -> None:
        if elapsed < CRACK_TIME:
            shake = (6, -6, 3, -3, 0)[min(4, int(elapsed / 0.017))]
            painter.drawImage(shake, 0, self.image)
            white = QColor(255, 255, 255, round(26 * (1 - elapsed / CRACK_TIME)))
            painter.fillRect(self.image.rect().translated(shake, 0), white)

            return

        for shard in self.shards:
            t = max(0.0, (elapsed - shard.delay) / shard.lifetime)
            if t >= 1:
                continue

            fall = self.image.height() * FALL_DISTANCE * t * t
            scale = 1 - t * t
            painter.save()
            painter.translate(shard.center + shard.drift * (1 - (1 - t) ** 3) + QPointF(0, fall))
            painter.rotate(shard.rotation * t)
            painter.scale(scale, scale)
            painter.translate(-shard.center)

            painter.setOpacity(min(1.0, (1 - t) * 3))
            painter.setPen(shard.edge)
            if t < 0.7:
                painter.setBrush(self.texture)
                painter.drawPolygon(shard.shape)
                painter.setPen(Qt.PenStyle.NoPen)

            painter.setBrush(QColor(0, 0, 0, min(255, round(t * 365))))
            painter.drawPolygon(shard.shape)
            painter.restore()


def play(snapshot: Snapshot) -> None:
    left, top, right, _ = snapshot.rect
    width = right - left
    crumble = Crumble(snapshot.image)
    scale = width / snapshot.image.width()
    reach = crumble.bounds
    bounds = QRectF(QPointF(left, top) + reach.topLeft() * scale, reach.size() * scale).toAlignedRect()
    started_at = time.perf_counter()
    for screen in QGuiApplication.screens():
        geometry = screen.geometry()
        if sys.platform == "darwin":
            ratio = snapshot.image.width() / width
            visible = geometry.intersected(bounds)
            origin = (QPointF(left, top) - QPointF(visible.topLeft())) * ratio
            corner, size = visible.topLeft(), visible.size()
        else:
            ratio = screen.devicePixelRatio()
            pixels = QRect(geometry.topLeft(), geometry.size() * ratio)
            visible = pixels.intersected(bounds)
            offset = (visible.topLeft() - pixels.topLeft()) / ratio
            origin = QPointF(left, top) - pixels.topLeft() - QPointF(offset) * ratio
            corner = geometry.topLeft() + offset
            size = QSize(math.ceil(visible.width() / ratio), math.ceil(visible.height() / ratio))

        if visible.isEmpty():
            continue

        window = _Window(crumble, origin, ratio, started_at)
        _windows.add(window)
        window.setScreen(screen)
        window.move(corner)
        window.resize(size)
        window.show()
