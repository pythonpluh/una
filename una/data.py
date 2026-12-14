# // stdlib
from typing import NotRequired, TypedDict
import re

# // modules
from .lines import beyond, call, game
from .roblox import Color, rgb

# // constants

IDLE: "dict[str, Idle]" = {
    "Neutral": {
        "Idle": [
            "una/face_neutral.png",
            "una/face_neutral_lean_left.png",
            "una/face_neutral.png",
            "una/face_neutral_lean_right.png",
        ],
        "Durations": [6, 10, 6, 10],
    },
    "InLove": {"Idle": ["una/face_heart_eyes.png"]},
    "Happy": {
        "Idle": [
            "una/face_neutral.png",
            "una/face_neutral_lean_left.png",
            "una/face_neutral.png",
            "una/face_neutral_lean_right.png",
        ]
    },
    "Enraged": {"Idle": ["una/face_axe_grin_blank_eyes.png"]},
    "Upset": {"Idle": ["una/face_unamused.png"]},
}
TALK = {
    "Neutral": [
        "una/face_talk_open.png",
        "una/face_talk_half_open.png",
        "una/face_talk_open.png",
        "una/face_neutral.png",
    ],
    "Happy": [
        "una/face_talk_open.png",
        "una/face_talk_half_open.png",
        "una/face_talk_open.png",
        "una/face_neutral.png",
    ],
    "InLove": ["una/face_heart_eyes.png"],
    "Upset": ["una/face_unamused.png"],
    "Enraged": ["una/face_axe_grin.png"],
}
QUESTION_FRAMES = {
    "Neutral": ["una/face_smug.png", "una/face_smug.png"],
    "Happy": ["una/face_smug.png", "una/face_smug.png"],
    "InLove": ["una/face_heart_eyes.png"],
    "Upset": ["una/face_unamused.png"],
    "Enraged": ["una/face_axe_grin.png"],
}
ATTACK_FRAMES = ["attack/lunge_1.png", "attack/lunge_2.png", "attack/lunge_3.png"]
SPEED_LINES = ["attack/speed_lines_1.png", "attack/speed_lines_2.png", "attack/speed_lines_3.png"]

UNSETTLED_FACE = "una/face_red_eyes.png"
ENRAGE_TRANSITION_FACE = "una/face_red_eyes_wide.png"
ENRAGE_TRANSITION_FACE_BOONE = "una/face_red_eyes.png"

EYES_IMAGE = "una/eyes.png"
BG_FADE_IMAGE = "effects/bg_fade.png"
GLASS_IMAGE = "effects/cracked_glass.png"
HEART_GIVEN_IMAGE = "effects/heart_given.png"
ATTACK_FLASH_IMAGE = "attack/slash.png"
DIALOGUE_BACKGROUND_IMAGE = "dialogue/background.png"

HEART_COG_IMAGE = "hearts/cog.png"
HEART_BACKGROUNDS = [
    "hearts/background_1.png",
    "hearts/background_2.png",
    "hearts/background_3.png",
    "hearts/background_4.png",
]
HEART_IMAGES = ["hearts/heart_1.png", "hearts/heart_2.png", "hearts/heart_3.png", "hearts/heart_4.png"]
BROKEN_HEART_IMAGES = [
    "hearts/heart_broken_1.png",
    "hearts/heart_broken_2.png",
    "hearts/heart_broken_3.png",
    "hearts/heart_broken_4.png",
]

SPRITE_HIDDEN_Y = 12.0
SPRITE_REST_Y = 2.6

RAGE_HOLD_ANGER = 35

BG_COLORS: dict[str, Color] = {
    "Neutral": rgb(140, 8, 255),
    "Happy": rgb(252, 255, 97),
    "InLove": rgb(255, 5, 188),
    "Upset": rgb(53, 130, 255),
    "Enraged": rgb(255, 0, 4),
}
PETAL_COLORS: dict[str, Color] = {
    "Neutral": rgb(244, 199, 255),
    "Happy": rgb(255, 253, 192),
    "InLove": rgb(255, 189, 230),
    "Upset": rgb(193, 217, 255),
    "Enraged": rgb(255, 0, 4),
}
SIREN_COLOR = rgb(119, 0, 255)
STAT_COLORS: dict[str, Color] = {
    "Happiness": rgb(255, 226, 120),
    "Passion": rgb(255, 120, 180),
    "Anger": rgb(255, 80, 80),
    "Sadness": rgb(120, 170, 255),
}

PETAL_IMAGES = ["effects/petal.png"]
PETAL_SPAWN_INTERVAL = (0.6, 1.4)
PETAL_LIFETIME = (10, 16)
PETAL_SIZE = (14, 26)
PETAL_SWAY_RATE = (0.15, 0.35)
PETAL_SPIN_RATE = (8, 20)

GLASS_SOUND = "effects/glass_smash.mp3"
CRUMBLE_SOUND = "effects/crumble.mp3"
LAUGH_SOUND = "effects/laugh.mp3"
SFX_VOLUME = 0.5

THEMES = {
    "InLove": "music/theme_inlove.mp3",
    "Neutral": "music/theme_neutral.mp3",
    "Happy": "music/theme_happy.mp3",
    "Upset": "music/theme_upset.mp3",
    "Enraged": "music/theme_enraged.mp3",
}
ENRAGED_THEME_STARTS = [0.0, 17.436]

NORMAL_VOICE = [
    "voice/normal_1.mp3",
    "voice/normal_2.mp3",
    "voice/normal_3.mp3",
    "voice/normal_4.mp3",
    "voice/normal_5.mp3",
    "voice/normal_6.mp3",
    "voice/normal_7.mp3",
    "voice/normal_8.mp3",
    "voice/normal_9.mp3",
    "voice/normal_10.mp3",
    "voice/normal_11.mp3",
    "voice/normal_12.mp3",
    "voice/normal_13.mp3",
    "voice/normal_14.mp3",
    "voice/normal_15.mp3",
    "voice/normal_16.mp3",
    "voice/normal_17.mp3",
]
WHISPER_VOICE = [
    "voice/whisper_1.mp3",
    "voice/whisper_2.mp3",
    "voice/whisper_3.mp3",
    "voice/whisper_4.mp3",
    "voice/whisper_5.mp3",
    "voice/whisper_6.mp3",
    "voice/whisper_7.mp3",
    "voice/whisper_8.mp3",
    "voice/whisper_9.mp3",
    "voice/whisper_10.mp3",
    "voice/whisper_11.mp3",
    "voice/whisper_12.mp3",
]
ANGRY_VOICE = [
    "voice/angry_1.mp3",
    "voice/angry_2.mp3",
    "voice/angry_3.mp3",
    "voice/angry_4.mp3",
    "voice/angry_5.mp3",
    "voice/angry_6.mp3",
    "voice/angry_7.mp3",
    "voice/angry_8.mp3",
    "voice/angry_9.mp3",
    "voice/angry_10.mp3",
    "voice/angry_11.mp3",
    "voice/angry_12.mp3",
    "voice/angry_13.mp3",
    "voice/angry_14.mp3",
    "voice/angry_15.mp3",
    "voice/angry_16.mp3",
    "voice/angry_17.mp3",
    "voice/angry_18.mp3",
    "voice/angry_19.mp3",
    "voice/angry_20.mp3",
    "voice/angry_21.mp3",
]
VOICE_SETS = {
    "Neutral": (NORMAL_VOICE, 0.5),
    "Happy": (NORMAL_VOICE, 0.5),
    "Upset": (WHISPER_VOICE, 0.5),
    "InLove": (WHISPER_VOICE, 0.5),
    "Enraged": (ANGRY_VOICE, 1.0),
}


# // types


class Idle(TypedDict):
    Idle: list[str]
    Durations: NotRequired[list[int]]


# // api


def compute_mood(happiness: int, passion: int, anger: int, sadness: int, enraged: bool = False) -> str:
    if anger >= 50 or (enraged and anger >= RAGE_HOLD_ANGER):
        return "Enraged"

    if passion >= 50 and happiness >= 25:
        return "InLove"

    if happiness >= 25 and sadness < happiness and passion < 50:
        return "Happy"

    if sadness >= 15 and happiness <= sadness and anger < 50:
        return "Upset"

    return "Neutral"


def scream(name: str) -> str:
    letters = name.upper()
    run = (
        re.search(r"([AEIOU])\1*", letters)
        or re.search(r"(Y)\1*", letters)
        or re.search(r"([A-Z])\1*(?!.*[A-Z])", letters)
    )
    if run is None:
        return f"{letters}!!"

    return f"{letters[: run.start()]}{run[1] * max(6, len(run[0]))}{letters[run.end() :]}!!"


def all_image_paths() -> list[str]:
    paths = {*ATTACK_FRAMES, *SPEED_LINES, *PETAL_IMAGES, *HEART_BACKGROUNDS, *HEART_IMAGES, *BROKEN_HEART_IMAGES}
    paths.update(
        {
            UNSETTLED_FACE,
            ENRAGE_TRANSITION_FACE,
            ENRAGE_TRANSITION_FACE_BOONE,
            EYES_IMAGE,
            BG_FADE_IMAGE,
            GLASS_IMAGE,
            HEART_GIVEN_IMAGE,
            ATTACK_FLASH_IMAGE,
            DIALOGUE_BACKGROUND_IMAGE,
            HEART_COG_IMAGE,
        }
    )
    for idle in IDLE.values():
        paths.update(idle["Idle"])

    for frames in (*TALK.values(), *QUESTION_FRAMES.values()):
        paths.update(frames)

    for questions in (
        *game.QUESTIONS.values(),
        *beyond.QUESTIONS.values(),
        *call.QUESTIONS.values(),
        *beyond.FOLLOW_UPS.values(),
    ):
        for question in questions:
            paths.update(answer["ReactionImage"] for answer in question["Answers"])

    for responses in game.GIFT_RESPONSES.values():
        paths.update(
            {
                responses["Yes"]["ReactionImage"],
                responses["No"]["ReactionImage"],
                responses["Cheat"]["SuccessReactionImage"],
                responses["Cheat"]["FailReactionImage"],
            }
        )

    return sorted(paths)
