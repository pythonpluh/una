# // stdlib
import math

# // modules
from .roblox import Routine, TweenInfo, UDim2, scheduler, tween_service
from .gui import Heart, HeartContainer
from .roblox import lerp_color, rgb

# // constants
PULSE_INFO = TweenInfo(0.18, "Sine", "Out")
LOST_COLOR = rgb(255, 60, 60)

# // api


class HeartHealth:
    def __init__(self, container: HeartContainer):
        self.container = container
        self.rest_sizes = [heart.size for heart in container.hearts]
        self.full = [False for _ in container.hearts]
        self.last_hearts: float | None = None
        self.pulsing = False

    def _shake(self, heart: Heart) -> Routine:
        base = heart.position
        for number in range(1, 5):
            offset = -6 if number % 2 == 0 else 6
            yield tween_service.play(heart, TweenInfo(0.005, "Sine"), position=base + UDim2.from_offset(offset, 0))

        tween_service.play(heart, TweenInfo(0.005), position=base)

    def _break(self, index: int) -> Routine:
        heart = self.container.hearts[index]
        heart.visible = True
        heart.broken = True
        heart.color = LOST_COLOR
        heart.size = self.rest_sizes[index]
        yield from self._shake(heart)
        yield 0.3

        heart.broken = False
        if self.last_hearts is not None and self.last_hearts - (3 - index) <= 0:
            heart.visible = False

    def _pulse(self) -> Routine:
        while True:
            for index, heart in enumerate(self.container.hearts):
                if heart.visible and self.full[index]:
                    rest_size = self.rest_sizes[index]
                    big_size = UDim2.from_scale(rest_size.x_scale * 1.25, rest_size.y_scale * 1.25)
                    yield tween_service.play(heart, PULSE_INFO, size=big_size)
                    yield tween_service.play(heart, PULSE_INFO, size=rest_size)
                    yield 0.08

            yield 4

    def update(self, hearts: float, max_hearts: int) -> None:
        for number, background in enumerate(self.container.backgrounds, 1):
            background.visible = number <= max_hearts

        lost_index = None
        if self.last_hearts is not None:
            last_hearts = min(self.last_hearts, max_hearts)
            if hearts < last_hearts and 1 <= math.ceil(last_hearts) <= 4:
                lost_index = 4 - math.ceil(last_hearts)

        self.last_hearts = hearts
        for index, heart in enumerate(self.container.hearts):
            fill = min(max(hearts - (3 - index), 0), 1)
            heart.visible = fill > 0
            heart.broken = 0 < fill < 1
            self.full[index] = fill == 1
            if fill > 0:
                scale = fill * 0.85 + 0.15
                rest_size = self.rest_sizes[index]
                heart.size = UDim2.from_scale(rest_size.x_scale * scale, rest_size.y_scale * scale)
                heart.color = lerp_color(LOST_COLOR, rgb(255, 255, 255), fill)

        if lost_index is not None:
            scheduler.spawn(self._break(lost_index))

        if not self.pulsing:
            self.pulsing = True
            scheduler.spawn(self._pulse())
