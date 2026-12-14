# // stdlib
from collections.abc import Callable
from typing import override
import sys

# // packages
from PySide6.QtGui import QColor, QGuiApplication, QMouseEvent, QPainter, QPaintEvent, QRegion
from PySide6.QtCore import QEvent, QObject, QRect, QRectF, Qt, QTimer
from PySide6.QtWidgets import QWidget

# // modules
from .draw.overlay import OverlayPainter

# // constants
UNMANAGED = sys.platform not in ("win32", "darwin")
FLAGS = (
    Qt.WindowType.FramelessWindowHint
    | Qt.WindowType.WindowStaysOnTopHint
    | Qt.WindowType.Tool
    | Qt.WindowType.WindowDoesNotAcceptFocus
    | Qt.WindowType.NoDropShadowWindowHint
    | (Qt.WindowType.BypassWindowManagerHint if UNMANAGED else Qt.WindowType.Widget)
)

# // api

if sys.platform == "darwin":
    import AppKit
    import objc

    class _KeepSize(QObject):
        @override
        def eventFilter(self, watched: QObject, event: QEvent) -> bool:
            if event.type() == QEvent.Type.Show and isinstance(watched, QWidget):
                watched.removeEventFilter(self)
                geometry = watched.geometry()
                QTimer.singleShot(0, watched, lambda: watched.setGeometry(geometry))

            return False

    def hide_from_dock() -> None:
        AppKit.NSApplication.sharedApplication().setActivationPolicy_(AppKit.NSApplicationActivationPolicyAccessory)

    def keep_on_top(window: QWidget, covers_menu_bar: bool = False) -> None:
        if QGuiApplication.platformName() != "cocoa":
            return

        window.setAttribute(Qt.WidgetAttribute.WA_MacAlwaysShowToolWindow)
        native = objc.objc_object(c_void_p=int(window.winId())).window()
        native.setHidesOnDeactivate_(False)
        native.setCollectionBehavior_(
            AppKit.NSWindowCollectionBehaviorCanJoinAllSpaces
            | AppKit.NSWindowCollectionBehaviorFullScreenAuxiliary
            | AppKit.NSWindowCollectionBehaviorStationary
            | AppKit.NSWindowCollectionBehaviorIgnoresCycle
        )
        if window.windowFlags() & Qt.WindowType.WindowDoesNotAcceptFocus:
            native.setStyleMask_(native.styleMask() | AppKit.NSWindowStyleMaskNonactivatingPanel)
            if native.respondsToSelector_("_setPreventsActivation:"):
                native._setPreventsActivation_(True)

        if covers_menu_bar:
            native.setLevel_(AppKit.NSPopUpMenuWindowLevel)

        window.installEventFilter(_KeepSize(window))

    def take_focus(window: QWidget) -> None:
        AppKit.NSApplication.sharedApplication().activateIgnoringOtherApps_(True)
        window.raise_()
        window.activateWindow()

else:

    def hide_from_dock() -> None:
        pass

    def keep_on_top(window: QWidget, covers_menu_bar: bool = False) -> None:
        pass

    def take_focus(window: QWidget) -> None:
        window.raise_()
        window.activateWindow()


class OverlayWindow(QWidget):
    def __init__(self, overlay_painter: OverlayPainter, geometry: QRect):
        super().__init__(None, FLAGS | Qt.WindowType.WindowTransparentForInput)
        self.overlay_painter = overlay_painter
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
        self.setGeometry(geometry)
        keep_on_top(self)

    @override
    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        self.overlay_painter.paint(painter)
        painter.end()


class ClickWindow(QWidget):
    def __init__(self, geometry: QRect, on_press: Callable, on_release: Callable):
        super().__init__(None, FLAGS)
        self.on_press = on_press
        self.on_release = on_release
        self.rects: tuple[QRect, ...] = ()
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground)
        self.setMouseTracking(True)
        self.setGeometry(geometry)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        keep_on_top(self)

    def set_button_rects(self, rects: list[QRectF]) -> bool:
        aligned = tuple(rect.toAlignedRect() for rect in rects)
        if aligned != self.rects:
            self.rects = aligned
            region = QRegion()
            for rect in aligned:
                region = region.united(QRegion(rect))

            if aligned:
                self.setMask(region)

            self.update()

        return bool(aligned)

    @override
    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)
        for rect in self.rects:
            painter.fillRect(rect, QColor(0, 0, 0, 1))

        painter.end()

    @override
    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.on_press(event.position())

    @override
    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.on_release(event.position())
