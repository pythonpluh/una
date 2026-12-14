# // modules
from .roblox import Routine, Signal, Thread, TweenInfo, scheduler, tween_service
from .gui import FlashContainer

# // api


class HeartFlash:
    def __init__(self, container: FlashContainer, result_event: Signal):
        self.container = container
        self.thread: Thread | None = None
        result_event.connect(self._on_result)

    def _flash(self) -> Routine:
        container = self.container
        container.visible = True
        container.scale = 0.35
        container.rotation = -6.0
        for heart, transparency in zip(container.hearts, (0.72, 0.4, 0.0), strict=True):
            heart.image_transparency = transparency

        tween_service.play(container, TweenInfo(0.3, "Back", "Out"), scale=1.0)
        tween_service.play(container, TweenInfo(0.3, "Back", "Out"), rotation=0.0)
        yield tween_service.play(container, TweenInfo(0.22, "Quad", "Out"), scale=1.07)

        tween_service.play(container, TweenInfo(0.28, "Quad", "In"), scale=1.0)
        yield 0.55

        tween_service.play(container, TweenInfo(0.45, "Quad", "In"), scale=1.65)
        for heart in container.hearts:
            tween_service.play(heart, TweenInfo(0.45), image_transparency=1.0)

        yield 0.5
        container.visible = False
        container.rotation = 0.0

    def _on_result(self, message: dict) -> None:
        if message.get("Action") == "HeartGiven":
            self.stop()
            self.thread = scheduler.spawn(self._flash())

    def stop(self) -> None:
        scheduler.cancel(self.thread)
        self.thread = None
        self.container.visible = False
        self.container.rotation = 0.0
