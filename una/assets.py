# // stdlib
from pathlib import Path

# // packages
from PySide6.QtGui import QColor, QFont, QFontDatabase, QImage, QPainter, QPixmap, QRawFont
from PySide6.QtCore import QRectF, Qt

# // constants
FONT_FILES = {
    "balthazar": "Balthazar-Regular.ttf",
    "source_sans": "SourceSans3-Regular.ttf",
    "source_sans_bold": "SourceSans3-Bold.ttf",
    "gotham_bold": "Montserrat-Bold.ttf",
    "builder_sans": "Figtree-Regular.ttf",
    "builder_sans_semibold": "Figtree-SemiBold.ttf",
    "builder_sans_bold": "Figtree-Bold.ttf",
    "accanthis": "AccanthisADFStd-Regular.otf",
}

# // api


class Assets:
    def __init__(self, folder: Path):
        self.folder = folder
        self.images = {}
        self.scaled_pixmaps = {}
        self.tinted_pixmaps = {}

        self.font_families = {}
        self.font_weights = {}
        for name, file in FONT_FILES.items():
            path = str(folder / "fonts" / file)
            font_id = QFontDatabase.addApplicationFont(path)
            self.font_families[name] = QFontDatabase.applicationFontFamilies(font_id)[0]
            self.font_weights[name] = QRawFont(path, 12).weight()

    def font(self, name: str, size: float, bold: bool = False, italic: bool = False) -> QFont:
        font = QFont(self.font_families[name])
        font.setPixelSize(max(1, int(round(size))))
        font.setWeight(QFont.Weight(self.font_weights[name]))
        if bold:
            font.setBold(True)

        font.setItalic(italic)
        font.setHintingPreference(QFont.HintingPreference.PreferNoHinting)

        return font

    def image(self, path: str) -> QImage:
        image = self.images.get(path)
        if image is not None:
            return image

        file = self.folder / "images" / path
        image = QImage(str(file))
        if image.isNull():
            raise FileNotFoundError(file)

        image = image.convertToFormat(QImage.Format.Format_ARGB32_Premultiplied)
        self.images[path] = image

        return image

    def fit_rect(self, path: str, rect: QRectF) -> QRectF:
        image = self.image(path)
        aspect = image.width() / image.height()
        if rect.width() / max(rect.height(), 1e-6) > aspect:
            height = rect.height()
            width = height * aspect
        else:
            width = rect.width()
            height = width / aspect

        return QRectF(rect.center().x() - width / 2, rect.center().y() - height / 2, width, height)

    def scaled(self, path: str, width: float, height: float, ratio: float = 1.0) -> QPixmap:
        width, height = max(1, int(round(width * ratio))), max(1, int(round(height * ratio)))
        key = (path, width, height, ratio)
        pixmap = self.scaled_pixmaps.get(key)
        if pixmap is not None:
            return pixmap

        image = self.image(path).scaled(
            width, height, Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation
        )
        pixmap = QPixmap.fromImage(image)
        pixmap.setDevicePixelRatio(ratio)
        if len(self.scaled_pixmaps) > 64:
            self.scaled_pixmaps.clear()

        self.scaled_pixmaps[key] = pixmap

        return pixmap

    def tinted(
        self, path: str, width: float, height: float, rgb: tuple, source: QRectF | None = None, ratio: float = 1.0
    ) -> QPixmap:
        steps = tuple(int(min(1.0, max(0.0, channel)) * 63 + 0.5) for channel in rgb)
        width, height = max(1, int(round(width * ratio))), max(1, int(round(height * ratio)))
        source_key = None if source is None else (source.x(), source.y(), source.width(), source.height())
        key = (path, width, height, steps, source_key, ratio)
        pixmap = self.tinted_pixmaps.get(key)
        if pixmap is not None:
            return pixmap

        image = self.image(path)
        if source is not None:
            image = image.copy(source.toRect())

        base = image.scaled(
            width, height, Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation
        )
        tinted = QImage(base)
        painter = QPainter(tinted)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Multiply)
        painter.fillRect(tinted.rect(), QColor.fromRgbF(steps[0] / 63, steps[1] / 63, steps[2] / 63))
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_DestinationIn)
        painter.drawImage(0, 0, base)
        painter.end()

        pixmap = QPixmap.fromImage(tinted)
        pixmap.setDevicePixelRatio(ratio)
        if len(self.tinted_pixmaps) > 256:
            self.tinted_pixmaps.clear()

        self.tinted_pixmaps[key] = pixmap

        return pixmap
