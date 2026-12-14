# good luck reading this

# // stdlib
from collections.abc import Callable, Generator
from dataclasses import dataclass
import random
import math

# // modules
from .roblox import Color, Routine, Signal, Thread, Tween, TweenInfo, TweenValue, UDim2, scheduler, tween_service
from .gui import Button, Gui, Petal, SelectRing, StatPopup
from .lines.types import Answer, GiftResponses, Question
from .roblox import ease, lerp_color, rgb
from .lines import beyond, game, her_pc, visit
from .heart_flash import HeartFlash
from .hearts import HeartHealth
from .audio import Mixer, Sound
from .dialogue import Dialogue
from . import watch_questions
from .config import Config
from .bags import Bags
from . import data

# // constants
REST_POSITION = UDim2.from_scale(0, data.SPRITE_REST_Y)
HIDDEN_POSITION = UDim2.from_scale(0, data.SPRITE_HIDDEN_Y)
ATTACK_START = UDim2.from_scale(0.2, 0)
ATTACK_END = UDim2.from_scale(0.01, 0)
WHITE = (1.0, 1.0, 1.0)
FIRST_STRIKE_ANGER = 49
LETTER_TIME = 0.045
LOOK_NAMES = (
    "background_transparency",
    "background_color",
    "text_transparency",
    "text_color",
    "stroke_transparency",
    "z_index",
)

# // types

type Look = dict[str, TweenValue]


@dataclass
class ButtonBase:
    background_color: Color = (0.0, 0.0, 0.0)
    background_transparency: float = 0.0
    text_color: Color = WHITE
    text_transparency: float = 0.0
    z_index: int = 1
    scale: float = 1.0


# // functions


def _clamp(value: float, low: float, high: float) -> float:
    return low if value < low else high if value > high else value


def _petal_state(petal: Petal) -> tuple[UDim2, float, float]:
    progress = petal.age / petal.lifetime
    sway = math.sin(petal.age * petal.sway_rate * math.pi * 2 + petal.sway_phase) * 45 + petal.age * 9
    if progress < 0.1:
        transparency = 1 - progress / 0.1
    else:
        transparency = 0 if progress <= 0.85 else (progress - 0.85) / 0.15

    position = UDim2(-0.08 + 1.16 * progress, 0, petal.y, sway)
    return position, petal.start_rotation + petal.spin_rate * petal.age, transparency


def _stat_changes(effects: dict[str, int]) -> dict[str, int]:
    return {
        "Happiness": effects.get("Happiness", 0),
        "Passion": effects.get("Passion", 0),
        "Anger": effects.get("Anger", 0),
        "Sadness": effects.get("Sadness", 0),
    }


# // api


class Client:
    def __init__(
        self,
        gui: Gui,
        dialogue: Dialogue,
        mixer: Mixer,
        send: Callable[[dict], object],
        config: Config,
        idle_time: Callable[[], float] | None = None,
    ):
        self.gui = gui
        self.sprite = gui.sprite
        self.dialogue = dialogue
        self.mixer = mixer
        self.send = send
        self.config = config
        self.idle_time = idle_time
        self.result_event = Signal()
        self.hidden = Signal()
        self.snapped = Signal()
        self.heart_health = HeartHealth(gui.heart_container)
        self.heart_flash = HeartFlash(gui.flash_container, self.result_event)

        self.happiness = 0
        self.passion = 0
        self.anger = 0
        self.sadness = 0
        self.mood = "Neutral"
        self.enraged = False
        self.happy = False

        self.current_question: Question | None = None
        self.encounter: dict = {}
        self.round = 1
        self.answered = False
        self.animation_locked = False
        self.hard_locked = False
        self.enrage_line_pending = False
        self.attacking = False
        self.hiding = False
        self.talking = False
        self.at_rest = False
        self.entering_enraged = False
        self.unsettled = False
        self.ignore_thread: Thread | None = None
        self.ignore_streak = 0
        self.visit_threads: list[Thread] = []
        self.cut_in_thread: Thread | None = None
        self.bags = Bags()

        self.use_pc: Callable[[str], bool] | None = None
        self.opens_dm = False
        self.shows_file = False
        self.asking = False
        self.aside_thread: Thread | None = None
        self.pull_back_said = False

        self.frame_thread: Thread | None = None
        self.bounce_thread: Thread | None = None
        self.fade_thread: Thread | None = None
        self.jump_tween: Tween | None = None
        self.sprite_tween: Tween | None = None
        self.eyes_tween: Tween | None = None

        self.bg_fade_tween: Tween | None = None
        self.siren_on = False
        self.petal_layer_tween: Tween | None = None
        self.petal_spawner: Thread | None = None
        self.petal_color = data.PETAL_COLORS[self.mood]

        self.button_bases = {button: ButtonBase() for button in gui.buttons}
        self.button_tweens: dict[Button, list[Tween]] = {button: [] for button in gui.buttons}
        self.hover_enabled = False
        self.hovered: Button | None = None
        self.armed: set[Button] = set()
        self.button_version = 0

        self.glass_sound = mixer.sound(data.GLASS_SOUND, data.SFX_VOLUME)
        self.laugh_sound = mixer.sound(data.LAUGH_SOUND, data.SFX_VOLUME)
        self.themes = {mood: mixer.sound(path, 1.0, looped=True) for mood, path in data.THEMES.items()}
        self.theme: Sound | None = None
        self.theme_tween: Tween | None = None
        self.theme_fades: dict[Sound, Tween] = {}
        self.voice_sounds: list[Sound] = []
        self.enraged_start_index = 0

        scheduler.spawn(self._jitter_loop())
        gui.eyes.visible = False

    # // threads

    def _keep(self, thread: Thread) -> Thread:
        self.visit_threads = [other for other in self.visit_threads if other.alive]
        self.visit_threads.append(thread)

        return thread

    # // sprite

    def _stop_animation(self) -> None:
        scheduler.cancel(self.frame_thread)
        self.frame_thread = None

    def _stop_talk_bounce(self) -> None:
        scheduler.cancel(self.bounce_thread)
        self.bounce_thread = None
        if self.jump_tween:
            self.jump_tween.cancel()
            self.jump_tween = None

        self.sprite.position = REST_POSITION

    def _play_expression_jump(self) -> None:
        if self.jump_tween:
            self.jump_tween.cancel()

        self.sprite.position = REST_POSITION
        up = tween_service.create(
            self.sprite,
            TweenInfo(0.08, "Quad", "Out"),
            {"position": REST_POSITION - UDim2.from_offset(0, 12)},
        )
        down = tween_service.create(self.sprite, TweenInfo(0.1, "Bounce", "Out"), {"position": REST_POSITION})

        def land(state):
            if state == "Completed" and self.jump_tween is up:
                self.jump_tween = down
                down.play()

        self.jump_tween = up
        up.play()
        up.completed.once(land)

    def _start_talk_bounce(self) -> None:
        self._stop_talk_bounce()

        def bounce():
            while True:
                up = tween_service.create(
                    self.sprite,
                    TweenInfo(0.12, "Sine", "Out"),
                    {"position": REST_POSITION - UDim2.from_offset(0, 8)},
                )
                down = tween_service.create(self.sprite, TweenInfo(0.12, "Sine", "In"), {"position": REST_POSITION})
                up.play()
                yield up
                down.play()
                yield down

        self.bounce_thread = scheduler.spawn(bounce())

    def _play_frame_loop(self, frames: list[str], durations: list[int] | float, jump: bool) -> None:
        if self.hard_locked:
            return

        self._stop_animation()

        def loop():
            index = 0
            while True:
                if not self.animation_locked:
                    previous = self.sprite.image
                    image = frames[index]
                    self.sprite.image = image
                    if jump and previous != image:
                        self._stop_talk_bounce()
                        self._play_expression_jump()

                frame_time = durations[index] / 24 if isinstance(durations, list) else durations
                index = 0 if index + 1 >= len(frames) else index + 1
                yield frame_time

        self.frame_thread = scheduler.spawn(loop())

    def _update_state_portrait(self) -> None:
        if self.hard_locked:
            return

        if self.unsettled:
            self._play_frame_loop([data.UNSETTLED_FACE], 0.8, False)

            return

        idle = data.IDLE[self.mood]
        self._play_frame_loop(idle["Idle"], idle.get("Durations", 0.8), False)

    def _tween_sprite_transparency(self, transparency: float) -> None:
        if self.sprite_tween:
            self.sprite_tween.cancel()

        if self.eyes_tween:
            self.eyes_tween.cancel()

        info = TweenInfo(0.35, "Quad", "Out")
        self.sprite_tween = tween_service.play(self.sprite, info, image_transparency=transparency)
        self.eyes_tween = tween_service.play(self.gui.eyes, info, image_transparency=transparency)

    def _cancel_sprite_fade(self) -> None:
        scheduler.cancel(self.fade_thread)
        self.fade_thread = None

    def _schedule_sprite_fade(self) -> None:
        self._cancel_sprite_fade()
        if self.mood == "Enraged":
            return

        def fade():
            self.fade_thread = None
            if not (self.answered or not self.gui.container.visible or self.mood == "Enraged"):
                self._tween_sprite_transparency(0.655)

        self.fade_thread = scheduler.delay(1, fade)

    def _reset_sprite_visibility(self) -> None:
        self._cancel_sprite_fade()
        if self.sprite_tween:
            self.sprite_tween.cancel()
            self.sprite_tween = None

        if self.eyes_tween:
            self.eyes_tween.cancel()
            self.eyes_tween = None

        self.sprite.image_transparency = 0.0
        self.gui.eyes.image_transparency = 0.0

    def _tween_sprite(self, target: UDim2) -> Tween:
        self.at_rest = False

        def arrive(*_):
            self.at_rest = target == REST_POSITION

        tween = tween_service.create(self.sprite, TweenInfo(0.6, "Back"), {"position": target})
        tween.completed.once(arrive)
        tween.play()

        return tween

    def _reaction(self, image: str) -> None:
        if not self.hard_locked:
            self.animation_locked = True
            self._stop_animation()
            self.sprite.image = image
            self._play_expression_jump()

    # // sound

    def _play_clone(self, sound: Sound) -> Sound:
        clone = sound.clone()
        clone.play()

        return clone

    def _play_chop(self, chops: list[str], volume: float) -> None:
        sound = self.mixer.sound(random.choice(chops), volume)
        sound.playback_speed = random.randint(95, 105) / 100
        sound.play()
        self.voice_sounds = [other for other in self.voice_sounds if other.playing]
        self.voice_sounds.append(sound)

    def _play_voice_chop(self) -> None:
        self._play_chop(*data.VOICE_SETS[self.mood])

    def _cancel_theme_volume_tween(self) -> None:
        if self.theme_tween:
            self.theme_tween.cancel()
            self.theme_tween = None

    def _fade_theme_volume(self, volume: float, duration: float) -> None:
        if not self.theme:
            return

        self._cancel_theme_volume_tween()
        self.theme_tween = tween_service.play(self.theme, TweenInfo(duration, "Quad", "Out"), volume=volume)

    def _stop_current_theme(self) -> None:
        if not self.theme:
            return

        self._cancel_theme_volume_tween()
        theme, self.theme = self.theme, None

        def stop(state):
            if state == "Completed" and self.theme is not theme:
                theme.stop()
                theme.volume = 1

        fade = tween_service.play(theme, TweenInfo(1, "Quad", "Out"), volume=0)
        fade.completed.connect(stop)
        self.theme_fades[theme] = fade

    def _start_theme(self, theme: Sound, volume: float = 1.0) -> None:
        self._stop_current_theme()
        fade = self.theme_fades.pop(theme, None)
        if fade:
            fade.cancel()

        self.theme = theme
        if theme is self.themes["Enraged"]:
            start = data.ENRAGED_THEME_STARTS[self.enraged_start_index]
            self.enraged_start_index = (self.enraged_start_index + 1) % len(data.ENRAGED_THEME_STARTS)
        else:
            start = 0

        theme.volume = volume
        if not theme.playing:
            theme.play()

        theme.time_position = start

    # // speech

    def _get_enrage_line(self, reply: str | None = None) -> str:
        if self.config.screams:
            return game.BOONE_ENRAGE_LINE if self.config.boone_name == "Boone" else data.scream(self.config.boone_name)

        if reply is None or reply == "?!":
            return self.bags.draw(game.ENRAGE_LINES)

        return reply

    def _speak(self, text: str, no_bounce: bool = False) -> Routine:
        self.talking = True
        if self.at_rest:
            self.sprite.position = REST_POSITION

        frames = [data.UNSETTLED_FACE] if self.unsettled else data.TALK[self.mood]
        self._play_frame_loop(frames, 0.25, False)
        if not no_bounce:
            self._start_talk_bounce()

        ellipsis_delay = 0.18 if self.config.beyond_the_game else 0.0
        yield from self.dialogue.typewrite("YANDERE", text, LETTER_TIME, self._play_voice_chop, ellipsis_delay)
        self._stop_talk_bounce()
        self._update_state_portrait()
        self.talking = False

    def _respond(self, line: str, ignored: bool = False, closing: bool = False) -> Routine:
        if self.enrage_line_pending:
            self.enrage_line_pending = False
            line = self._get_enrage_line(None if ignored else line)

        if self.enraged:
            yield from self._play_attack(line, closing=closing)
        else:
            yield from self._speak(line, no_bounce=True)

    # // petals

    def _update_petal_mood_color(self) -> None:
        self.petal_color = data.PETAL_COLORS["Enraged" if self.unsettled else self.mood]

    def _petal_target_color(self) -> Color:
        return self.gui.bg_fade.color if self.siren_on else self.petal_color

    def _fade_petal_layer(self, transparency: float, duration: float) -> Tween:
        if self.petal_layer_tween:
            self.petal_layer_tween.cancel()

        self.petal_layer_tween = tween_service.play(
            self.gui.petal_layer,
            TweenInfo(duration, "Quad", "Out"),
            group_transparency=transparency,
        )
        return self.petal_layer_tween

    def _spawn_petal(self, progress: float | None = None) -> None:
        size = data.PETAL_SIZE[0] + random.random() * (data.PETAL_SIZE[1] - data.PETAL_SIZE[0])
        y = -0.05 + random.random() * 1.1
        start_rotation = random.random() * 360
        lifetime = data.PETAL_LIFETIME[0] + random.random() * (data.PETAL_LIFETIME[1] - data.PETAL_LIFETIME[0])
        sway_rate = data.PETAL_SWAY_RATE[0] + random.random() * (data.PETAL_SWAY_RATE[1] - data.PETAL_SWAY_RATE[0])
        sway_phase = random.random() * math.tau
        spin_rate = data.PETAL_SPIN_RATE[0] + random.random() * (data.PETAL_SPIN_RATE[1] - data.PETAL_SPIN_RATE[0])
        if random.random() < 0.5:
            spin_rate = -spin_rate

        petal = Petal(
            image=random.choice(data.PETAL_IMAGES),
            size=size,
            y=y,
            lifetime=lifetime,
            color=self._petal_target_color(),
            start_rotation=start_rotation,
            spin_rate=spin_rate,
            sway_rate=sway_rate,
            sway_phase=sway_phase,
            age=0.0 if progress is None else _clamp(progress, 0.12, 0.8) * lifetime,
        )
        petal.position, petal.rotation, petal.image_transparency = _petal_state(petal)
        self.gui.petals.append(petal)

    def _update_petals(self, delta: float) -> None:
        if not self.gui.petals:
            return

        target = self._petal_target_color()
        follow = _clamp(delta * (10 if self.siren_on else 2.5), 0, 1)
        alive = []
        for petal in self.gui.petals:
            if petal.age >= petal.lifetime:
                continue

            petal.age += delta
            petal.position, petal.rotation, petal.image_transparency = _petal_state(petal)
            petal.color = lerp_color(petal.color, target, follow)
            alive.append(petal)

        self.gui.petals = alive

    def _stop_petals(self) -> None:
        scheduler.cancel(self.petal_spawner)
        self.petal_spawner = None
        self.gui.petals = []
        self.gui.petal_layer.group_transparency = 1.0

    def _start_petals(self) -> None:
        self._stop_petals()
        self._update_petal_mood_color()
        for _ in range(8):
            self._spawn_petal(random.random())

        self._fade_petal_layer(0, 0.8)

        def spawn_forever():
            while True:
                self._spawn_petal()
                low, high = data.PETAL_SPAWN_INTERVAL
                yield low + random.random() * (high - low)

        self.petal_spawner = scheduler.spawn(spawn_forever())

    # // screen

    def _shake_ui(self) -> None:
        container = self.gui.container
        base = container.position

        def shake():
            for _ in range(8):
                container.position = base + UDim2.from_offset(
                    (random.random() * 2 - 1) * 7,
                    (random.random() * 2 - 1) * 5,
                )
                yield 0.03

            container.position = base

        scheduler.spawn(shake())

    def _trigger_enrage_transition(self) -> None:
        self.enrage_line_pending = True
        self.hard_locked = False
        self.animation_locked = True
        self._stop_animation()
        self.sprite.image = data.ENRAGE_TRANSITION_FACE_BOONE if self.config.screams else data.ENRAGE_TRANSITION_FACE
        self._play_expression_jump()
        self.hard_locked = True

        self.gui.glass_shock.visible = True
        self.gui.glass_shock.image_transparency = 0.0
        self.gui.glass_shock.background_transparency = 0.9
        self._shake_ui()

        theme = self.theme
        self._cancel_theme_volume_tween()
        if theme:
            theme.volume = 0

        def stop_theme(*_):
            if theme and self.theme is theme:
                theme.stop()
                theme.volume = 1
                self.theme = None

        self._play_clone(self.glass_sound).ended.once(stop_theme)

    def _tween_bg_fade(self, shown: bool) -> Tween:
        if shown:
            goals: Look = {"background_transparency": 0.95, "image_transparency": 0.2}
        else:
            goals = {"background_transparency": 1.0, "image_transparency": 1.0}

        return tween_service.create(self.gui.bg_fade, TweenInfo(0.45, "Quad", "Out"), goals).play()

    def _start_bg_siren(self) -> None:
        self.bg_fade_tween = tween_service.play(
            self.gui.bg_fade,
            TweenInfo(0.8, "Sine", "InOut", -1, True),
            color=data.SIREN_COLOR,
        )

    def _update_bg_mood_color(self) -> None:
        shown_mood = "Enraged" if self.unsettled else self.mood
        enraged = shown_mood == "Enraged"
        if enraged and self.siren_on:
            return

        if self.bg_fade_tween:
            self.bg_fade_tween.cancel()

        self.siren_on = enraged

        def start_siren(state):
            if state == "Completed" and self.siren_on:
                self._start_bg_siren()

        tween = tween_service.create(
            self.gui.bg_fade, TweenInfo(0.8, "Quad", "Out"), {"color": data.BG_COLORS[shown_mood]}
        )
        self.bg_fade_tween = tween
        if enraged:
            tween.completed.once(start_siren)

        tween.play()

    # // show and hide

    def _show_yandere(self) -> Routine:
        gui = self.gui
        enraged = self.mood == "Enraged"
        self.entering_enraged = enraged
        gui.eyes.visible = False
        gui.container.visible = True
        self.sprite.visible = True
        gui.yandere_attack.visible = False
        self._reset_sprite_visibility()

        gui.glass_shock.visible = False
        gui.attack_frame.visible = False
        gui.speed_lines.visible = False
        gui.glass_shock.image_transparency = 1.0
        gui.glass_shock.background_transparency = 0.9
        gui.glass_attack.visible = False
        gui.glass_attack.image_transparency = 1.0
        gui.glass_attack.background_transparency = 0.9
        gui.bg_fade.background_transparency = 1.0
        gui.bg_fade.image_transparency = 1.0
        gui.heart_container.transparency = 1.0

        shown_mood = "Enraged" if self.unsettled else self.mood
        if self.bg_fade_tween:
            self.bg_fade_tween.cancel()
            self.bg_fade_tween = None

        self.siren_on = shown_mood == "Enraged"
        gui.bg_fade.color = data.BG_COLORS[shown_mood]
        if self.siren_on:
            self._start_bg_siren()

        self._tween_bg_fade(True)
        tween_service.play(gui.heart_container, TweenInfo(0.45, "Quad", "Out"), transparency=0.0)
        self.sprite.position = HIDDEN_POSITION
        self._start_petals()
        if enraged:
            self._stop_animation()
            self.sprite.image = data.TALK["Enraged"][0]
        else:
            self._update_state_portrait()

        theme = self.themes[self.mood]
        if self.theme is theme and theme.playing:
            self._fade_theme_volume(1, 0.6)
        else:
            self._start_theme(theme)

        if self.unsettled:
            self._fade_theme_volume(0, 1.5)

        yield self._tween_sprite(REST_POSITION)
        if enraged:
            self._update_state_portrait()
            gui.eyes.position = self.sprite.position
            gui.eyes.visible = True
            self.entering_enraged = False

        yield 0.25

    def _hide_yandere(self, parting: bool = True) -> Routine:
        self.hiding = True
        self.asking = False
        scheduler.cancel(self.aside_thread)
        self.aside_thread = None
        while self.attacking:
            yield None

        scheduler.cancel(self.ignore_thread)
        self.ignore_thread = None
        if parting and self.opens_dm and self.use_pc is not None and self.use_pc("OpenDm"):
            self.opens_dm = False
            yield from self._speak(self.bags.draw(her_pc.DM_LINES[self.mood]))
            yield 2

        self.unsettled = False
        self._cancel_sprite_fade()
        self._stop_animation()
        self._stop_talk_bounce()
        yield from self.dialogue.hide()

        gui = self.gui

        def hide_glass_shock(*_):
            gui.glass_shock.visible = False

        self._tween_bg_fade(False)
        tween_service.play(gui.heart_container, TweenInfo(0.45, "Quad", "Out"), transparency=1.0)
        glass_fade = TweenInfo(0.6, "Quad", "Out")
        tween_service.play(
            gui.glass_shock, glass_fade, image_transparency=1.0, background_transparency=1.0
        ).completed.once(hide_glass_shock)
        tween_service.play(gui.glass_attack, glass_fade, image_transparency=1.0, background_transparency=1.0)
        scheduler.cancel(self.petal_spawner)
        self.petal_spawner = None

        petal_fade = self._fade_petal_layer(1, 0.8)
        yield self._tween_sprite(HIDDEN_POSITION)
        yield petal_fade

        self._stop_petals()
        self._stop_current_theme()
        gui.container.visible = False
        gui.glass_attack.visible = False
        self.hard_locked = False
        self.animation_locked = False
        self._reset_sprite_visibility()
        self.hiding = False
        self.hidden.fire(parting)

    # // mood

    def _start_unsettled(self) -> None:
        self.unsettled = True
        self._fade_theme_volume(0, 1.5)
        self._update_bg_mood_color()
        self._update_petal_mood_color()
        self._update_state_portrait()

    def _end_unsettled(self) -> bool:
        if not self.unsettled:
            return False

        self.unsettled = False
        self.sprite.position = REST_POSITION

        return True

    def _set_mood(self, mood: str) -> None:
        self.enraged = mood == "Enraged"
        self.happy = mood == "Happy"
        self.mood = mood
        self._update_bg_mood_color()
        self._update_petal_mood_color()
        self._update_state_portrait()

    def _update_mood(self) -> None:
        was_enraged = self.mood == "Enraged"
        holding = was_enraged and self.config.beyond_the_game
        self._set_mood(data.compute_mood(self.happiness, self.passion, self.anger, self.sadness, enraged=holding))
        if self.enraged and not was_enraged:
            self._trigger_enrage_transition()
            if self.config.beyond_the_game:
                self.snapped.fire()

    def _relieve_anger(self, changes: dict[str, int]) -> dict[str, int]:
        happiness = changes["Happiness"]
        if happiness <= 0 or not self.config.beyond_the_game:
            return changes

        anger_calmed = 3 if self.enraged else happiness // 2
        anger_left = max(0, self.anger + changes["Anger"])
        return {**changes, "Anger": changes["Anger"] - min(anger_calmed, anger_left)}

    def _change_stats(self, changes: dict[str, int]) -> None:
        self.happiness += changes["Happiness"]
        self.passion += changes["Passion"]
        self.anger += changes["Anger"]
        self.sadness += changes["Sadness"]

    # // buttons

    def _cancel_tweens(self, button: Button) -> None:
        for tween in self.button_tweens[button]:
            tween.cancel()

        self.button_tweens[button] = []

    def _set_look(self, button: Button, look: Look, info: TweenInfo, scale_info: TweenInfo | None = None) -> Tween:
        self._cancel_tweens(button)
        goals = {name: look[name] for name in LOOK_NAMES if name in look}
        look_tween = tween_service.create(button, info, goals)
        scale_tween = tween_service.create(
            button, scale_info or info, {"scale": look.get("scale", self.button_bases[button].scale)}
        )
        self.button_tweens[button] = [look_tween, scale_tween]
        look_tween.play()
        scale_tween.play()

        return look_tween

    def _build_looks(self, button: Button) -> tuple[Look, Look, Look]:
        base = self.button_bases[button]
        normal: Look = {
            "scale": base.scale,
            "background_transparency": _clamp(base.background_transparency + 0.15, 0, 1),
            "background_color": base.background_color,
            "text_transparency": base.text_transparency,
            "text_color": base.text_color,
            "stroke_transparency": 0,
            "z_index": base.z_index,
        }
        hovered: Look = {
            "scale": base.scale * 1.14,
            "background_transparency": _clamp(base.background_transparency - 0.1, 0, 1),
            "background_color": lerp_color(base.background_color, WHITE, 0.12),
            "text_transparency": _clamp(base.text_transparency, 0, 1),
            "text_color": lerp_color(base.text_color, WHITE, 0.4),
            "stroke_transparency": 0,
            "z_index": base.z_index + 2,
        }
        dimmed: Look = {
            "scale": base.scale * 0.85,
            "background_transparency": _clamp(base.background_transparency + 0.15 + 0.35, 0, 1),
            "background_color": lerp_color(base.background_color, (0.05, 0.05, 0.1), 0.4),
            "text_transparency": _clamp(base.text_transparency + 0.3, 0, 1),
            "stroke_transparency": 0,
            "z_index": base.z_index - 1,
        }
        return normal, hovered, dimmed

    def _enter_buttons(self) -> None:
        self.button_version += 1
        version = self.button_version
        self.hover_enabled = False
        self.hovered = None
        for button in self.gui.buttons:
            if button not in self.armed:
                self._cancel_tweens(button)
                button.visible = False
                button.collapse = 0.0

        for button in self.gui.buttons:
            if button in self.armed:
                self._cancel_tweens(button)
                button.visible = True
                button.collapse = 0.0
                button.background_transparency = 1.0
                button.text_transparency = 1.0
                button.stroke_transparency = 1.0
                button.scale = self.button_bases[button].scale * 0.25

        def enter():
            count = 0
            for button in self.gui.buttons:
                if button in self.armed:
                    count += 1
                    if count > 1:
                        yield 0.055

                    if version != self.button_version:
                        return

                    self._set_look(button, self._build_looks(button)[0], TweenInfo(0.38, "Back", "Out"))

            yield 0.38
            if version != self.button_version:
                return

            self.hover_enabled = True

        self._keep(scheduler.spawn(enter()))

    def _exit_buttons(self, keep: Button | None = None) -> None:
        self.button_version += 1
        version = self.button_version
        self.hover_enabled = False
        self.hovered = None
        leaving = [button for button in self.gui.buttons if button.visible and button is not keep]
        if not leaving:
            return

        def leave():
            for index, button in enumerate(leaving):
                if index > 0:
                    yield 0.045

                if version != self.button_version:
                    return

                base = self.button_bases[button]
                self._set_look(
                    button,
                    {
                        "background_transparency": 1,
                        "text_transparency": 1,
                        "stroke_transparency": 1,
                        "scale": base.scale * 0.25,
                        "z_index": base.z_index,
                    },
                    TweenInfo(0.18, "Quad", "In"),
                )

            yield 0.23
            if version != self.button_version:
                return

            for button in leaving:
                self._collapse(button)

        self._keep(scheduler.spawn(leave()))

    def _collapse(self, button: Button) -> None:
        self._cancel_tweens(button)
        button.visible = False
        button.collapse = 1.0
        self.button_tweens[button] = [tween_service.play(button, TweenInfo(0.2, "Quad", "Out"), collapse=0.0)]

    def _spawn_select_ring(self, button: Button, color: Color) -> None:
        ring = SelectRing(color)
        button.rings.append(ring)

        def remove(*_):
            button.rings.remove(ring)

        tween_service.play(ring, TweenInfo(0.5, "Quad", "Out"), scale=1.7)
        tween_service.play(ring, TweenInfo(0.5, "Quad", "Out"), background_transparency=1.0).completed.once(remove)

    def _selection_tint(self, effects: dict[str, int]) -> Color:
        if effects.get("Happiness", 0) > 0:
            return rgb(255, 214, 64)

        if effects.get("Anger", 0) > 0:
            return rgb(255, 40, 40)

        if effects.get("Sadness", 0) > 0:
            return rgb(90, 150, 255)

        return data.BG_COLORS[self.mood]

    def _selection_animation(self, button: Button, tint: Color) -> Routine:
        base = self.button_bases[button]
        yield self._set_look(
            button,
            {"scale": base.scale * 0.87, "background_transparency": _clamp(base.background_transparency - 0.15, 0, 1)},
            TweenInfo(0.08, "Sine", "In"),
        )

        self._set_look(
            button,
            {
                "text_transparency": 0,
                "scale": base.scale * 1.26,
                "background_transparency": _clamp(base.background_transparency - 0.4, 0, 1),
                "background_color": lerp_color(lerp_color(base.background_color, tint, 0.55), WHITE, 0.3),
                "text_color": WHITE,
                "z_index": base.z_index + 4,
            },
            TweenInfo(0.2, "Back", "Out"),
        )
        self._spawn_select_ring(button, tint)
        yield 0.2

        yield self._set_look(
            button,
            {
                "scale": base.scale * 1.04,
                "background_color": lerp_color(base.background_color, tint, 0.55),
                "text_color": lerp_color(base.text_color, WHITE, 0.25),
            },
            TweenInfo(0.18, "Quad", "Out"),
        )
        yield self._set_look(
            button,
            {"background_transparency": 1, "text_transparency": 1, "stroke_transparency": 1, "scale": base.scale * 0.9},
            TweenInfo(0.32, "Quad", "In"),
        )
        self._collapse(button)

    def _consume_selection(self, button: Button, effects: dict[str, int]) -> None:
        self.hover_enabled = False
        self.hovered = None
        self._keep(scheduler.spawn(self._selection_animation(button, self._selection_tint(effects))))
        self._exit_buttons(button)

    def _refresh_hover(self, leaving: bool = False) -> None:
        info = TweenInfo(0.16, "Quad", "Out")
        scale_info = TweenInfo(0.21, "Quad", "InOut") if leaving else TweenInfo(0.16, "Back", "Out")
        for button in self.gui.buttons:
            if button.visible and button in self.armed:
                normal, hovered, dimmed = self._build_looks(button)
                if button is self.hovered:
                    self._set_look(button, hovered, info, scale_info)
                elif self.hovered is not None:
                    self._set_look(button, dimmed, info, scale_info)
                else:
                    self._set_look(button, normal, info, scale_info)

    # // popups

    def _show_stat_changes(self, changes: dict[str, int]) -> None:
        def remove(popup):
            self.gui.popups.remove(popup)

        for name, change in changes.items():
            if change == 0:
                continue

            popup = StatPopup(("+" if change > 0 else "") + str(change) + " " + name, data.STAT_COLORS[name])
            self.gui.popups.append(popup)
            fade = tween_service.play(
                popup,
                TweenInfo(2, "Quad", "Out"),
                text_transparency=1.0,
                stroke_transparency=1.0,
            )
            fade.completed.once(lambda *_, popup=popup: remove(popup))

    # // attack

    def _play_attack(self, line: str | None, hurt: bool = True, closing: bool = False) -> Routine:
        gui = self.gui
        self.attacking = True
        self.animation_locked = True
        self.hover_enabled = False
        self.hovered = None
        for button in gui.buttons:
            button.visible = False
            button.collapse = 0.0

        self._stop_animation()
        self._stop_talk_bounce()
        self._fade_petal_layer(1, 0.4)
        self.sprite.visible = False

        attack, speed_lines = gui.yandere_attack, gui.speed_lines
        attack.position = ATTACK_START
        attack.image = data.ATTACK_FRAMES[0]
        attack.visible = True
        speed_lines.image = data.SPEED_LINES[0]
        speed_lines.image_transparency = 1.0
        speed_lines.visible = True
        self.voice_sounds.append(self._play_clone(self.laugh_sound))

        line_done = not line

        def say_line(line):
            nonlocal line_done
            yield from self._speak(line, no_bounce=True)
            line_done = True

        if line:
            self._keep(scheduler.spawn(say_line(line)))

        # // lunge

        started_at = scheduler.now
        while scheduler.now - started_at < 1.5:
            elapsed = scheduler.now - started_at
            attack.image = data.ATTACK_FRAMES[int(elapsed // 0.15) % len(data.ATTACK_FRAMES)]
            speed_lines.image = data.SPEED_LINES[int(elapsed // 0.1) % len(data.SPEED_LINES)]
            speed_lines.image_transparency = _clamp(min(elapsed, 1.5 - elapsed) / 0.3, 0, 1) * -0.2 + 1
            lunge = ATTACK_START.lerp(ATTACK_END, ease(_clamp(elapsed / 0.1, 0, 1), "Quad", "In"))
            attack.position = lunge + UDim2.from_offset(random.randint(-4, 4), random.randint(-4, 4))
            gui.attack_frame.visible = elapsed >= 1.4
            yield None

        # // hit

        gui.attack_frame.visible = False
        attack.visible = False
        speed_lines.visible = False
        self._shake_ui()
        if closing:
            self.send({"Action": "CloseApp"})

        if hurt:
            gui.glass_attack.image_transparency = 0.0
            gui.glass_attack.background_transparency = 0.9
            gui.glass_attack.visible = True
            self._play_clone(self.glass_sound)
            self.send({"Action": "DamagePlayer", "Amount": 1})

        while not line_done:
            yield None

        # // back

        if not hurt:
            if not self.hard_locked:
                self.animation_locked = False
                self._update_state_portrait()

            yield from self._slide_back()

        self.attacking = False

    def _slide_back(self) -> Routine:
        self.sprite.position = HIDDEN_POSITION
        self.sprite.visible = True
        self._fade_petal_layer(0, 0.8)
        yield self._tween_sprite(REST_POSITION)

    # // answers

    def _send_stats(self) -> None:
        self.send(
            {
                "Passion": self.passion,
                "Anger": self.anger,
                "Sadness": self.sadness,
                "Happiness": self.happiness,
                "Enraged": self.enraged,
            }
        )

    def _on_answer_click(self, number: int, button: Button, answer: Answer) -> Routine:
        if self.answered:
            return

        self.answered = True
        self.asking = False
        scheduler.cancel(self.aside_thread)
        self.aside_thread = None
        scheduler.cancel(self.ignore_thread)
        self.ignore_thread = None
        self._cancel_sprite_fade()
        self._tween_sprite_transparency(0)
        self.send({"Action": "Answer", "AnswerIndex": number})

        changes = self._relieve_anger(_stat_changes(answer["Effects"]))
        self._consume_selection(button, changes)
        self._show_stat_changes(changes)
        self._change_stats(changes)

        was_unsettled = self._end_unsettled()
        self._update_mood()
        if was_unsettled and self.mood != "Enraged":
            self._fade_theme_volume(1, 1.5)

        closing = False
        if answer.get("Close") == "now":
            closing = yield from self._will_close()

        if self.enraged and answer["Result"] == "Angry":
            yield from self._respond(answer["Response"], closing=closing)
        else:
            self._reaction(answer["ReactionImage"])
            if self.enrage_line_pending:
                self.enrage_line_pending = False
                line = self._get_enrage_line()
            else:
                line = answer["Response"]

            yield from self._speak(line, no_bounce=True)
            if closing:
                yield from self._play_attack(None, hurt=False, closing=True)

        shown = False
        tried_file = False
        if answer.get("BrushOff") and self.shows_file and not self.enraged and self.use_pc is not None:
            tried_file = True
            yield 2
            shown = self.use_pc("ShowFile")
            if shown:
                self.shows_file = False
                yield from self._speak(self.bags.draw(her_pc.SHOW_FILE_LINES))

        follow_up = None
        if not shown:
            follow_up = yield from self._ask_for_follow_up(answer["Result"] == "Angry", "Close" in answer)

        if shown or not tried_file:
            yield 2

        self._update_state_portrait()
        if not self.hard_locked:
            self.animation_locked = False
            self._update_state_portrait()

        self._send_stats()
        if isinstance(follow_up, dict):
            yield from self._run_command(follow_up)
        elif self.current_question:
            yield from self._hide_yandere()

    def _handle_ignored_question(self, late: float = 0.0) -> Routine:
        if self.answered:
            return

        self.answered = True
        self.asking = False
        scheduler.cancel(self.aside_thread)
        self.aside_thread = None
        self._cancel_sprite_fade()
        self._tween_sprite_transparency(0)
        self.send({"Action": "Ignored"})
        self._exit_buttons()

        slept = late >= 6
        active = self.config.beyond_the_game and self.idle_time is not None and not slept and self.idle_time() < 6
        anger, happiness, sadness = 5, -10, 13
        if self.mood == "Enraged":
            happiness, anger = -18, 25
        elif self.mood == "Upset":
            anger, sadness = 17, 9
        elif self.mood == "Happy":
            anger, sadness = 12, 9
        elif self.mood == "InLove":
            happiness, anger, sadness = -3, 50, 5

        changes = {"Passion": -10, "Happiness": happiness, "Anger": anger, "Sadness": sadness}
        if active:
            changes = {name: round(change * 1.5) for name, change in changes.items()}

        if self.ignore_streak > 0:
            changes["Anger"] += 3

        first_strike = self.config.beyond_the_game and self.mood == "InLove" and self.ignore_streak == 0
        if first_strike:
            changes["Anger"] = min(changes["Anger"], max(0, FIRST_STRIKE_ANGER - self.anger))

        self._change_stats(changes)
        self._end_unsettled()
        self._update_mood()
        lines = visit.ACTIVE_IGNORED_LINES if active else game.IGNORED_LINES
        yield from self._respond(self.bags.draw(lines[self.mood]), ignored=True)

        self._reaction(data.IDLE[self.mood]["Idle"][0])
        yield 2
        if not self.hard_locked:
            self.animation_locked = False
            self._update_state_portrait()

        self._send_stats()
        yield from self._hide_yandere()

    def _start_ignore_timer(self) -> None:
        ends_at = scheduler.now + 8

        def ignore():
            self.ignore_thread = None
            if not self.answered:
                return self._handle_ignored_question(scheduler.now - ends_at)

        scheduler.cancel(self.ignore_thread)
        self.ignore_thread = self._keep(scheduler.delay(8, ignore))

    # // gifts

    def _ask_director(self, message: dict, reply_action: str, timeout: float) -> Routine:
        reply = Signal()
        finished = False

        def finish(result):
            nonlocal finished
            if finished:
                return

            finished = True
            self.result_event.disconnect(connection)
            reply.fire(result)

        def on_result(result):
            if result.get("Action") == reply_action:
                finish(result)

        connection = self.result_event.connect(on_result)
        scheduler.delay(timeout, finish, None)
        self.send(message)
        result = yield reply

        return result

    def _will_close(self) -> Generator[object, object, bool]:
        reply = yield from self._ask_director({"Action": "WillClose"}, "WillClose", 1)

        return isinstance(reply, dict) and reply.get("Closing") is True

    def _request_cheat_outcome(self) -> Routine:
        outcome = yield from self._ask_director({"Action": "GiftChoice", "Choice": "Cheat"}, "CheatOutcome", 5)

        return isinstance(outcome, dict) and outcome.get("Success") is True

    def _ask_for_follow_up(self, angry: bool, close: bool) -> Routine:
        if not self.config.beyond_the_game:
            return None

        self._send_stats()
        reply = yield from self._ask_director({"Action": "FollowUp", "Angry": angry, "Close": close}, "FollowUp", 1)

        return reply.get("Command") if isinstance(reply, dict) else None

    def _on_gift_click(self, choice: str, button: Button, responses: GiftResponses) -> Routine:
        if self.answered:
            return

        self.answered = True
        scheduler.cancel(self.ignore_thread)
        self.ignore_thread = None
        self._cancel_sprite_fade()
        self._tween_sprite_transparency(0)
        was_unsettled = self._end_unsettled()

        cheat_succeeded = False
        if choice == "Cheat":
            cheat_succeeded = yield from self._request_cheat_outcome()
        else:
            self.send({"Action": "GiftChoice", "Choice": choice})

        yes, no, cheat = responses["Yes"], responses["No"], responses["Cheat"]
        if choice == "Yes":
            gift_happiness, gift_passion = (5, 13) if self.happy else (13, 5)
            changes = {"Anger": 0, "Sadness": 0, "Happiness": gift_happiness, "Passion": gift_passion}
        elif choice == "No":
            changes = {
                "Happiness": no.get("Happiness", 0),
                "Passion": no.get("Passion", 0),
                "Anger": no.get("Anger", 0),
                "Sadness": no.get("Sadness", 0),
            }
        elif cheat_succeeded:
            changes = {"Happiness": 10, "Passion": 0, "Anger": 0, "Sadness": 0}
        else:
            changes = {
                "Happiness": cheat.get("Happiness", 0),
                "Passion": cheat.get("Passion", 0),
                "Anger": cheat.get("Anger", 10),
                "Sadness": cheat.get("Sadness", 0),
            }

        changes = self._relieve_anger(changes)
        self._consume_selection(button, changes)

        # // yes

        if choice == "Yes":
            self._change_stats(changes)
            self._show_stat_changes(changes)
            self._update_mood()
            self._reaction(yes["ReactionImage"])
            yield from self._speak(yes["Happy"], no_bounce=True)

        # // no

        elif choice == "No":
            self._show_stat_changes(changes)
            self._change_stats(changes)
            self._update_mood()
            self._reaction(no["ReactionImage"])
            yield from self._respond(no["Text"])

        # // cheat

        elif cheat_succeeded:
            self._reaction(cheat["SuccessReactionImage"])
            yield from self._speak(cheat["Success"], no_bounce=True)
            self._show_stat_changes(changes)
            self._change_stats(changes)
            self._update_mood()
        else:
            self._reaction(cheat["FailReactionImage"])
            self._show_stat_changes(changes)
            self._change_stats(changes)
            self._update_mood()
            yield from self._respond(cheat["Fail"])

        if was_unsettled and self.mood != "Enraged":
            self._fade_theme_volume(1, 1.5)

        follow_up = yield from self._ask_for_follow_up(choice == "No", False)
        yield 2
        if not self.hard_locked:
            self.animation_locked = False
            self._update_state_portrait()

        self._send_stats()
        if isinstance(follow_up, dict):
            yield from self._run_command(follow_up)
        else:
            yield from self._hide_yandere()

    def _run_gift_request(self, gift_type: str) -> Routine:
        self.answered = False
        self.asking = False
        self._exit_buttons()
        self.armed.clear()
        responses = game.GIFT_RESPONSES[self.mood]
        yield from self._speak("Did you bring me a gift?")
        self._schedule_sprite_fade()
        for choice, button in zip(game.GIFT_CHOICES, self.gui.buttons, strict=False):
            button.text = f"Yes (-1 {gift_type})" if choice == "Yes" else choice
            self.armed.add(button)
            button.once_click(
                lambda choice=choice, button=button: self._keep(
                    scheduler.spawn(self._on_gift_click(choice, button, responses))
                )
            )

        self._enter_buttons()
        self._start_ignore_timer()

    def _run_inlove_gift(self, gift_type: str) -> Routine:
        self.answered = True
        self._exit_buttons()
        self._update_state_portrait()
        yield from self._speak(game.INLOVE_GIFTS[gift_type]["Text"])
        yield 2

        self.send({"Action": "InLoveGiftGiven"})
        yield from self._speak("For you.")
        follow_up = (yield from self._ask_for_follow_up(False, False)) if self.round > 1 else None
        yield 1.5
        if not self.hard_locked:
            self.animation_locked = False
            self._update_state_portrait()

        if isinstance(follow_up, dict):
            yield from self._run_command(follow_up)
        else:
            yield from self._hide_yandere()

    # // questions

    def _ask_random_question(self) -> Routine:
        encounter = self.encounter
        if encounter["Type"] == "Gift":
            yield from self._run_gift_request(encounter["GiftType"])

            return

        if encounter["Type"] == "InLoveGift":
            yield from self._run_inlove_gift(encounter["GiftType"])

            return

        self._exit_buttons()
        self.armed.clear()
        self.answered = False
        if "Question" in encounter:
            question = encounter["Question"]
        else:
            questions = beyond.QUESTIONS if encounter.get("Beyond") else game.QUESTIONS
            question = questions[encounter["QuestionMood"]][encounter["QuestionIndex"] - 1]

        self.current_question = question
        self.asking = True
        if self.mood == "InLove" and question["Question"] == game.INLOVE_UNSETTLED_QUESTION:
            self._start_unsettled()

        frames = [data.UNSETTLED_FACE] if self.unsettled else data.QUESTION_FRAMES[self.mood]
        self._play_frame_loop(frames, 0.25, True)
        yield from self._speak(question["Question"])
        self._schedule_sprite_fade()
        for number, (answer, button) in enumerate(zip(question["Answers"], self.gui.buttons, strict=False), 1):
            button.text = answer["Text"]
            self.armed.add(button)
            button.once_click(
                lambda number=number, button=button, answer=answer: self._keep(
                    scheduler.spawn(self._on_answer_click(number, button, answer))
                ),
            )

        self._enter_buttons()
        self._start_ignore_timer()

    # // checkup

    def _say_checkup(self) -> Routine:
        if "MoodBefore" in self.encounter:
            self._update_mood()
            self.enrage_line_pending = False
            yield 0.6
        elif self.config.beyond_the_game and self.enraged:
            self.snapped.fire()

        yield from self._speak(self.encounter["Line"])
        closing = yield from self._will_close()
        hurt = self.config.beyond_the_game and self.enraged
        if hurt or closing:
            yield from self._play_attack(None, hurt, closing)

        yield 2
        yield from self._hide_yandere()

    # // goodbye

    def _say_goodbye(self) -> Routine:
        yield from self._speak(random.choice(visit.QUIT_LINES[self.mood]))
        yield 0.15
        self._fade_theme_volume(0, 1.2)
        yield from self._hide_yandere(parting=False)

    def _say_refusal(self) -> Routine:
        yield from self._speak(self.bags.draw(visit.REFUSE_LINES[self.mood]))
        yield 2
        yield from self._hide_yandere(parting=False)

    def _say_bedtime(self) -> Routine:
        yield from self._speak(self.encounter["Line"])
        yield 2
        yield from self._hide_yandere()

    def _say_aside(self, line: str) -> Routine:
        while self.talking or self.attacking:
            yield None

        question = self.current_question
        if self.asking:
            scheduler.cancel(self.ignore_thread)
            self.ignore_thread = None

        self._cancel_sprite_fade()
        self._tween_sprite_transparency(0)
        yield from self._speak(line, no_bounce=True)
        yield 2
        if self.asking and question is not None:
            yield from self._speak(question["Question"], no_bounce=True)
            self._schedule_sprite_fade()
            self._start_ignore_timer()

        self.aside_thread = None

    def _start_cut_in(self, routine: Routine, quiet: bool = False) -> None:
        scheduler.cancel(self.cut_in_thread)
        self.cut_in_thread = self._keep(scheduler.spawn(self._cut_in(routine, quiet)))

    def _cut_in(self, routine: Routine, quiet: bool) -> Routine:
        while self.attacking:
            yield None

        for thread in self.visit_threads:
            scheduler.cancel(thread)

        self.visit_threads = []
        self.ignore_thread = None
        self.aside_thread = None
        self.answered = True
        self.asking = False
        self.entering_enraged = False
        if not self.hard_locked:
            self.animation_locked = False

        self._cancel_sprite_fade()
        self._tween_sprite_transparency(0)
        if not quiet:
            self._send_stats()

        self._exit_buttons()

        def come_back():
            self._update_state_portrait()
            yield from self._slide_back()
            yield from routine

        self._keep(scheduler.spawn(routine if quiet or self.sprite.visible else come_back()))

    def _sync(self, message: dict) -> None:
        stats = message["Stats"]
        self.happiness = stats["Happiness"]
        self.passion = stats["Passion"]
        self.anger = stats["Anger"]
        self.sadness = stats["Sadness"]

        mood = message["Mood"]
        self.mood = mood
        self.enraged = mood == "Enraged"
        self.happy = mood == "Happy"
        self.enrage_line_pending = False
        self.encounter = message["Encounter"]
        self.round = message["Round"]
        self.ignore_streak = message.get("IgnoreStreak", 0)
        if self.round == 1:
            self.opens_dm = message.get("OpenDm") is True
            self.shows_file = message.get("ShowFile") is True
            self.pull_back_said = False

    # // frame

    def _jitter_loop(self) -> Routine:
        while True:
            while True:
                yield 0.2 if self.unsettled else 0.08
                if (
                    (self.mood == "Enraged" or self.unsettled)
                    and self.gui.container.visible
                    and self.sprite.visible
                    and self.at_rest
                    and not self.talking
                ):
                    break

            shake = 2 if self.unsettled else 3
            self.sprite.position = REST_POSITION + UDim2.from_offset(
                random.randint(-shake, shake),
                random.randint(-shake, shake),
            )

    def _run_command(self, message: dict) -> Routine:
        self._sync(message)
        theme = self.themes[self.mood]
        if self.round > 1 and self.theme is not theme:
            self._start_theme(theme, 0)
            self._fade_theme_volume(1, 1)

        if self.round > 1 and self.encounter["Type"] == "SignOff":
            yield from self._speak(self.encounter["Line"])
            yield 2
            yield from self._hide_yandere()

            return

        if self.round > 1:
            if "Opener" in message:
                yield from self._speak(message["Opener"])
                yield 2

            yield from self._ask_random_question()

            return

        mood_before = self.encounter.get("MoodBefore")
        if mood_before is not None:
            self.mood = mood_before
            self.happy = mood_before == "Happy"

        self.unsettled = message.get("Unsettled", False)
        yield from self._show_yandere()

        if self.encounter["Type"] == "Goodbye":
            yield from self._say_goodbye()

            return

        if self.encounter["Type"] == "Checkup":
            yield from self._say_checkup()

            return

        if self.encounter["Type"] == "Refuse":
            yield from self._say_refusal()

            return

        if self.encounter["Type"] == "Bedtime":
            yield from self._say_bedtime()

            return

        if "Opener" in message:
            line = message["Opener"]
        else:
            greetings = game.GREETINGS[self.mood]
            if self.config.beyond_the_game:
                greetings = [line for line in greetings if line not in visit.CALL_ONLY_GREETINGS]
                greetings += visit.BEYOND_GREETINGS[self.mood]

            if "Name" in message and random.random() < 1 / 3:
                greetings = watch_questions.name_greetings(self.mood, message["Name"]) or greetings

            line = self.bags.draw(greetings)

        self._update_state_portrait()
        yield from self._speak(line)
        yield 2
        yield from self._ask_random_question()

    @property
    def on_screen(self) -> bool:
        return self.gui.container.visible and not self.hiding

    def on_command(self, message: dict) -> None:
        self._keep(scheduler.spawn(self._run_command(message)))

    def say_goodbye(self) -> None:
        self._start_cut_in(self._say_goodbye())

    def refuse_quit(self) -> None:
        self._start_cut_in(self._say_refusal())

    def leave_quietly(self) -> None:
        def leave():
            self._fade_theme_volume(0, 0.5)
            yield from self._hide_yandere(parting=False)

        self._start_cut_in(leave(), quiet=True)

    def say_pulled_back(self) -> None:
        if self.pull_back_said or not self.on_screen:
            return

        self.pull_back_said = True
        self.aside_thread = self._keep(scheduler.spawn(self._say_aside(self.bags.draw(her_pc.PULL_BACK_LINES))))

    def can_click(self, button: Button) -> bool:
        return (
            button.visible
            and button in self.armed
            and bool(button.click_handlers)
            and not self.answered
            and button.text_transparency < 0.99
        )

    def on_mouse_enter(self, button: Button) -> None:
        if not (self.hover_enabled and button.visible):
            return

        if self.hovered is button:
            return

        self.hovered = button
        self._refresh_hover()

    def on_mouse_leave(self, button: Button) -> None:
        if self.hovered is not button:
            return

        self.hovered = None
        if self.hover_enabled:
            self._refresh_hover(leaving=True)

    def debug_enrage(self) -> None:
        self.send({"Action": "DebugEnrage"})
        self.anger = max(self.anger, 50)
        if self.gui.container.visible:
            self._update_mood()
            self.enrage_line_pending = False

    def die(self) -> None:
        for thread in self.visit_threads:
            scheduler.cancel(thread)

        self.visit_threads = []
        self.ignore_thread = None
        self.aside_thread = None
        self.asking = False
        self._cancel_sprite_fade()
        self._stop_animation()
        self._stop_talk_bounce()
        scheduler.cancel(self.petal_spawner)
        self.petal_spawner = None
        self.heart_flash.stop()
        self.hover_enabled = False
        self.hovered = None

        for sound in self.voice_sounds:
            sound.stop()

        self.voice_sounds = []
        self._cancel_theme_volume_tween()
        if self.theme:
            self.theme.stop()
            self.theme.volume = 1
            self.theme = None

        for theme, fade in self.theme_fades.items():
            fade.cancel()
            theme.stop()
            theme.volume = 1

        self.theme_fades.clear()

    def clear(self) -> None:
        gui = self.gui
        scheduler.spawn(self.dialogue.hide())
        gui.dialogue_box.visible = False
        gui.container.visible = False
        gui.glass_shock.visible = False
        gui.glass_attack.visible = False
        gui.eyes.visible = False
        gui.heart_container.transparency = 1.0
        self.heart_flash.stop()
        self._stop_petals()
        self._reset_sprite_visibility()
        self.current_question = None
        self.asking = False
        self.attacking = False
        self.hiding = False
        self.talking = False
        self.hard_locked = False
        self.animation_locked = False
        self.unsettled = False
        self.enrage_line_pending = False

    def update(self, delta: float) -> None:
        self._update_petals(delta)
        eyes_shown = (
            self.mood == "Enraged"
            and not self.entering_enraged
            and self.gui.container.visible
            and self.sprite.visible
            and not (self.talking or self.attacking)
            and self.sprite.image in data.IDLE["Enraged"]["Idle"]
        )
        self.gui.eyes.visible = eyes_shown
        if eyes_shown:
            self.gui.eyes.position = self.sprite.position
