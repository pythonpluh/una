# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Are you going to "{name}"?',
                "Answers": [
                    {
                        "Text": "Only if you come.",
                        "Response": "Save me the window seat.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just looking.",
                        "Response": "I'll look too. Every day.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You can't come.",
                        "Response": "I wasn't asking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you ran away, would you show me where on {app}?",
                "Answers": [
                    {
                        "Text": "I'd send you the pin.",
                        "Response": "I'd be there before you parked.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't know.",
                        "Response": "Then I'll check every map you open.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's the point of running.",
                        "Response": "Then I'd better start looking now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I\'ll remember where that is.',
            "{app}... Planning to go somewhere?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Where is {app} taking us?",
                "Answers": [
                    {
                        "Text": "To the aquarium.",
                        "Response": "The aquarium?! I want to see the jellyfish~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm going home.",
                        "Response": "...Can I come home with you?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Somewhere you can't find me.",
                        "Response": "Ooh! How much of a head start do you want~?",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{name}" a date spot~?',
                "Answers": [
                    {
                        "Text": "It is now.",
                        "Response": "Yay! I'm picking the table~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just an errand.",
                        "Response": "Errands can be dates too!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's where my friends hang out.",
                        "Response": "Which friends?! Write me a list.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! Take me with you~',
            "{app}~ Are we going somewhere~? I'll pack~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '..."{name}"? Were you going to tell me?',
                "Answers": [
                    {
                        "Text": "I was going to invite you.",
                        "Response": "...I'd have said yes.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's not a big deal.",
                        "Response": "...Then tell me anyway.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "No.",
                        "Response": "...You'd just leave. Without a word.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...If {app} took you far away, would you still let me watch?",
                "Answers": [
                    {
                        "Text": "I'd take you with me.",
                        "Response": "...I'd fit in your pocket.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I'm not moving.",
                        "Response": "...Not yet.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's why I'd move.",
                        "Response": "...So it's me you're running from.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}". Somewhere without me.',
            "...Where is {app} taking you this time?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'Are you meeting someone at "{name}"?',
                "Answers": [
                    {
                        "Text": "No. It's just a place.",
                        "Response": "...Then you won't mind if I go look.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Friends.",
                        "Response": "WHICH FRIENDS.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why do you care?",
                        "Response": "YOU KNOW WHY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Where was {app} taking you?",
                "Answers": [
                    {
                        "Text": "Nowhere without you.",
                        "Response": "...Remember you said that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Just the store.",
                        "Response": "...Come straight back.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Far from here.",
                        "Response": "I'D FOLLOW YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". You\'re not going.',
            "{app}?! WHERE DO YOU THINK YOU'RE GOING?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Is "{name}" where you\'ll take me~?',
                "Answers": [
                    {
                        "Text": "First thing tomorrow.",
                        "Response": "I won't sleep at all tonight~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's not that kind of place.",
                        "Response": "...Then find me one that is.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'm going alone.",
                        "Response": "...You'd leave me behind?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is there a pin in {app} for your favourite place~?",
                "Answers": [
                    {
                        "Text": "Right here, with you.",
                        "Response": "Then I'm never moving out~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just home.",
                        "Response": "...Just home~? Nice~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Somewhere I go to be alone.",
                        "Response": "ALONE?! From me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"? I\'d follow you there~',
            "{app}~ Where are you going~? Not far, right~?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody looks a place up for no reason.",
            "Question": 'Does someone you know live near "{name}"?',
            "Fallback": "Does someone you know live where you're looking on {app}?",
            "Answers": [
                {
                    "Text": "Nobody. I was just curious.",
                    "Response": "Good. Nobody to visit, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just a friend.",
                    "Response": "A friend you'd drive all that way for?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone special.",
                    "Response": "...More special than me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "A map shows you the way back too, you know.",
            "Question": "If you went away, would you look up the way back to me?",
            "Answers": [
                {
                    "Text": "I'd never need to.",
                    "Response": "...Good. Then don't go.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I'd have my phone.",
                    "Response": "Your phone doesn't have me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I wouldn't come back.",
                    "Response": "So I'm somewhere you'd leave behind.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Everyone has a spot on the map they keep going back to~",
            "Question": "Where's the place you always end up looking at on {app}~?",
            "Answers": [
                {
                    "Text": "Somewhere quiet, for us.",
                    "Response": "Ooh~ Quiet sounds perfect~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My old neighbourhood.",
                    "Response": "Old~? Were you happier there?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "My ex's street.",
                    "Response": "...Why do you still KNOW that street?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Houses look so tiny from all the way up there~",
            "Question": "Do you ever look up your own house on {app}~?",
            "Answers": [
                {
                    "Text": "Yeah. It's where you are.",
                    "Response": "Hehe~ Our house, then~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not really.",
                    "Response": "Not even once~? Boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Only to plan a way out.",
                    "Response": "A way out?! Of where?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I keep track of every place you look up~",
            "Question": "Which one of them made you smile the most~?",
            "Answers": [
                {
                    "Text": "None. You did.",
                    "Response": "Hehe~ I'm keeping that one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Probably home.",
                    "Response": "Home~? I hope I'm part of home~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "One I won't tell you about.",
                    "Response": "...You're keeping a place from me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "If you ever got lost, I'd want to be the one you think of~",
            "Question": "Who would you want next to you if you got lost~?",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "Then getting lost sounds nice~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Someone who knows the way.",
                    "Response": "...I'd rather be the one you need~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "My best friend.",
                    "Response": "...Your best friend gets you, and I don't?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Every place on that map is somewhere I can't follow.",
            "Question": "...When you go out, do you think about me at all?",
            "Answers": [
                {
                    "Text": "The whole time.",
                    "Response": "...Even when it's fun out there?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...Only when it's boring, I bet.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I go out to stop thinking.",
                    "Response": "...Thinking about me, you mean.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Everything looks so close on a map.",
            "Question": "...Is there anywhere on {app} far enough that you'd stop coming back?",
            "Answers": [
                {
                    "Text": "No. I'd always come back.",
                    "Response": "...Promise it, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...So you've thought about it.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I've already looked.",
                    "Response": "...Of course you have.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You can find anyone's street these days.",
            "Question": "Whose street have you looked up on {app}?!",
            "Answers": [
                {
                    "Text": "Just mine.",
                    "Response": "...Yours. Only yours.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody's. I swear.",
                    "Response": "...Swear it again. Louder.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "That's my business.",
                    "Response": "NOT ANYMORE IT ISN'T.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Every road on that map leads away from here.",
            "Question": "Are you planning to LEAVE?!",
            "Answers": [
                {
                    "Text": "No. I'm staying.",
                    "Response": "...Then close that map.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Not without you.",
                    "Response": "...Then you're not going anywhere.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Maybe I am.",
                    "Response": "THEN I'LL WATCH EVERY STEP.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
