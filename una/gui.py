# // stdlib
from dataclasses import dataclass, field
from collections.abc import Callable

# // packages
from PySide6.QtCore import QRectF

# // modules
from .roblox import Color, UDim2, rgb
from . import data

# // constants
WHITE = (1.0, 1.0, 1.0)
POPUP_WIDTH, POPUP_HEIGHT = 180, 32

# // types


@dataclass(eq=False)
class Frame:
    visible: bool = False
    position: UDim2 = field(default_factory=UDim2)


@dataclass(eq=False)
class ImageLabel:
    image: str
    visible: bool = False
    position: UDim2 = field(default_factory=UDim2)
    image_transparency: float = 0.0
    color: Color = WHITE
    background_transparency: float = 1.0


@dataclass(eq=False)
class CanvasGroup:
    group_transparency: float = 1.0


@dataclass(eq=False)
class Petal:
    image: str
    size: float
    y: float
    lifetime: float
    color: Color

    start_rotation: float
    spin_rate: float
    sway_rate: float
    sway_phase: float

    age: float = 0.0
    position: UDim2 = field(default_factory=UDim2)
    rotation: float = 0.0
    image_transparency: float = 1.0


@dataclass(eq=False)
class SelectRing:
    color: Color
    scale: float = 1.0
    background_transparency: float = 0.3


@dataclass(eq=False)
class StatPopup:
    text: str
    color: Color
    text_transparency: float = 0.0
    stroke_transparency: float = 0.25


@dataclass(eq=False)
class Letter:
    text: str
    rest_position: UDim2
    width: float
    text_size: float
    position: UDim2 = field(default_factory=UDim2)
    rotation: float = 0.0
    text_transparency: float = 1.0
    alive: bool = True


@dataclass(eq=False)
class Cursor:
    position: UDim2
    text_size: float = 20.0
    text_transparency: float = 0.0


@dataclass(eq=False)
class Heart:
    image: str
    broken_image: str
    position: UDim2
    size: UDim2
    z_index: int

    visible: bool = False
    broken: bool = False
    color: Color = WHITE


@dataclass(eq=False)
class HeartContainer:
    backgrounds: list[ImageLabel]
    hearts: list[Heart]
    transparency: float = 1.0


@dataclass(eq=False)
class FlashHeart:
    size: float
    color: Color
    image_transparency: float


@dataclass(eq=False)
class FlashContainer:
    hearts: list[FlashHeart]
    visible: bool = False
    scale: float = 0.0
    rotation: float = 0.0


@dataclass(eq=False)
class DialogueBox:
    visible: bool = False
    background_transparency: float = 1.0

    name: str = "NAME"
    name_transparency: float = 1.0
    name_offset: float = 0.0

    letters: list[Letter] = field(default_factory=list)
    cursor: Cursor | None = None


# // api


class Button:
    def __init__(self, index: int):
        self.index = index
        self.visible = False
        self.collapse = 0.0
        self.text = "Button"
        self.z_index = 1.0
        self.scale = 1.0

        self.background_color: Color = (0.0, 0.0, 0.0)
        self.background_transparency = 0.0
        self.text_color: Color = WHITE
        self.text_transparency = 0.0
        self.stroke_transparency = 0.0

        self.rings: list[SelectRing] = []
        self.click_handlers: list[Callable[[], object]] = []

    def once_click(self, handler: Callable[[], object]) -> None:
        self.click_handlers = [handler]

    def remove_click_handlers(self) -> list[Callable[[], object]]:
        handlers, self.click_handlers = self.click_handlers, []
        return handlers


class Gui:
    def __init__(self):
        rest = UDim2.from_scale(0, data.SPRITE_REST_Y)
        red = rgb(255, 0, 0)

        self.container = Frame()
        self.bg_fade = ImageLabel(
            data.BG_FADE_IMAGE, True, color=data.BG_COLORS["Neutral"], background_transparency=0.9
        )
        self.speed_lines = ImageLabel(data.SPEED_LINES[0], image_transparency=0.8)
        self.petal_layer = CanvasGroup()
        self.petals: list[Petal] = []
        self.glass_shock = ImageLabel(data.GLASS_IMAGE, color=red, background_transparency=0.9)
        self.glass_attack = ImageLabel(data.GLASS_IMAGE, color=red, background_transparency=0.9)

        self.buttons = [Button(index) for index in range(5)]
        self.popups: list[StatPopup] = []

        self.sprite = ImageLabel(data.IDLE["Neutral"]["Idle"][0], True, rest)
        self.eyes = ImageLabel(data.EYES_IMAGE, False, rest)
        self.yandere_attack = ImageLabel(data.ATTACK_FRAMES[0], position=UDim2.from_scale(0.01, 0))
        self.attack_frame = Frame()

        hearts, broken = data.HEART_IMAGES, data.BROKEN_HEART_IMAGES
        self.heart_container = HeartContainer(
            [ImageLabel(image, True) for image in data.HEART_BACKGROUNDS],
            [
                Heart(hearts[0], broken[0], UDim2.from_scale(-0.3, 0.71), UDim2.from_scale(0.35, 0.35), 3),
                Heart(hearts[1], broken[1], UDim2.from_scale(-0.115, 0.51), UDim2.from_scale(0.34, 0.41), 3),
                Heart(hearts[2], broken[2], UDim2.from_scale(0.185, 0.65), UDim2.from_scale(0.41, 0.41), 5),
                Heart(hearts[3], broken[3], UDim2.from_scale(0.52, 0.39), UDim2.from_scale(0.49, 0.43), 5),
            ],
        )

        self.dialogue_box = DialogueBox()

        green = rgb(100, 230, 150)
        self.flash_container = FlashContainer(
            [FlashHeart(0.22 * 1.22, green, 0.72), FlashHeart(0.22 * 1.1, green, 0.4), FlashHeart(0.22, WHITE, 0.0)]
        )


class Layout:
    def __init__(self, width: float, height: float):
        self.width = float(width)
        self.height = float(height)

    def _dialogue_frame(self) -> QRectF:
        return QRectF(0, 0.7 * self.height, self.width, 0.2 * self.height)

    def sprite_rect(self, position: UDim2) -> QRectF:
        bar_x, bar_y = 0.7 * self.width, 0.9 * self.height
        bar_width, bar_height = 0.1 * self.width, 0.1 * self.height
        side = min(bar_width * 1.0, bar_height * 1.1236) * 9.5

        anchor_x = bar_x + position.x_scale * bar_width + position.x_offset
        anchor_y = bar_y + position.y_scale * bar_height + position.y_offset
        return QRectF(anchor_x - side / 2, anchor_y - side, side, side)

    def glass_shock_rect(self) -> QRectF:
        return QRectF(-0.075 * self.width, -0.1 * self.height, 1.5 * self.width, 1.5 * self.height)

    def glass_attack_rect(self) -> QRectF:
        return QRectF(-0.1 * self.width, -0.29 * self.height, 1.5 * self.width, 1.5 * self.height)

    def yandere_attack_rect(self, position: UDim2) -> QRectF:
        return QRectF(
            position.x_scale * self.width + position.x_offset,
            position.y_scale * self.height + position.y_offset,
            0.75 * self.width,
            1.25 * self.height,
        )

    def attack_flash_rect(self) -> QRectF:
        width, height = 0.7 * self.width, 0.7 * self.height
        return QRectF(0.45 * self.width - width / 2, 0.6 * self.height - height / 2, width, height)

    def heart_container_rect(self) -> QRectF:
        side = 0.2 * self.height
        return QRectF(self.width - side, 0, side, side)

    def heart_background_rect(self) -> QRectF:
        container = self.heart_container_rect()
        width, height = 1.3 * container.width(), 0.75 * container.height()
        return QRectF(container.x() + 0.8 * container.width() - width, 0.15 * container.height(), width, height)

    def heart_rect(self, heart: Heart) -> QRectF:
        container = self.heart_container_rect()
        width = heart.size.x_scale * container.width() + heart.size.x_offset
        height = heart.size.y_scale * container.height() + heart.size.y_offset

        center_x = container.x() + heart.position.x_scale * container.width() + heart.position.x_offset
        center_y = container.y() + heart.position.y_scale * container.height() + heart.position.y_offset
        return QRectF(center_x - width / 2, center_y - height / 2, width, height)

    def flash_heart_rect(self, heart: FlashHeart) -> QRectF:
        side = heart.size * min(self.width, self.height)
        return QRectF((self.width - side) / 2, (self.height - side) / 2, side, side)

    def _answers_frame(self) -> QRectF:
        return QRectF(0.130208 * self.width, 0.19975 * self.height, 0.249437 * self.width, 0.509363 * self.height)

    def answers_layout(self, gui: Gui) -> tuple[list[tuple[Button, QRectF]], list[tuple[StatPopup, QRectF]]]:
        answers = self._answers_frame()
        button_height = 0.15 * answers.height()
        padding = 0.05 * answers.height()
        y = answers.y()

        buttons = []
        for button in gui.buttons:
            if not button.visible and button.collapse <= 0:
                continue

            scale = max(0.0, button.scale)
            rect = QRectF(answers.x(), y, answers.width() * scale, button_height * scale)
            if button.visible:
                buttons.append((button, rect))
                y += rect.height() + padding
            else:
                y += (rect.height() + padding) * button.collapse

        popups = []
        for popup in gui.popups:
            popups.append((popup, QRectF(answers.x(), y, POPUP_WIDTH, POPUP_HEIGHT)))
            y += POPUP_HEIGHT + padding

        return buttons, popups

    def answers_rest_rects(self, gui: Gui) -> dict[Button, QRectF]:
        answers = self._answers_frame()
        button_height = 0.15 * answers.height()
        padding = 0.05 * answers.height()
        visible = [button for button in gui.buttons if button.visible]

        return {
            button: QRectF(answers.x(), answers.y() + row * (button_height + padding), answers.width(), button_height)
            for row, button in enumerate(visible)
        }

    def dialogue_background_rect(self) -> QRectF:
        frame = self._dialogue_frame()
        width, height = 0.6 * frame.width(), 0.9 * frame.height()
        return QRectF(frame.center().x() - width / 2, frame.y() + 0.5 * frame.height() - height / 2, width, height)

    def dialogue_name_rect(self) -> QRectF:
        frame = self._dialogue_frame()
        width, height = 0.15 * frame.width(), 0.15 * frame.height()
        return QRectF(0.33 * frame.width() - width / 2, frame.y() + 0.255 * frame.height() - height / 2, width, height)

    def dialogue_text_rect(self) -> QRectF:
        frame = self._dialogue_frame()
        width, height = 0.4 * frame.width(), 0.5 * frame.height()
        return QRectF(0.5 * frame.width() - width / 2, frame.y() + 0.43 * frame.height(), width, height)
