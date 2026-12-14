# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Is there a day on your {app} for me?",
                "Answers": [
                    {
                        "Text": "Every day.",
                        "Response": "Then write me in every box.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'll find one.",
                        "Response": "...I'll check if you did.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "It's full.",
                        "Response": "Full of who?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What are you planning in {app}?",
                "Answers": [
                    {
                        "Text": "Something with you.",
                        "Response": "Write it in. In pen.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just school stuff.",
                        "Response": "...Boring. Where's my name?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Things you're not invited to.",
                        "Response": "...Why am I not invited?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Am I in there anywhere?",
            "{spent} in {app}. Planning your whole life without me?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Whose birthday is coming up in your {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody's as important as you.",
                        "Response": "Hehe~ I'll remember you said that~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A friend's.",
                        "Response": "...A friend? What are you getting them?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why, so you can show up?",
                        "Response": "...Maybe I just want to know!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "Which day in your {app} is our anniversary?",
                "Answers": [
                    {
                        "Text": "Every day we talk.",
                        "Response": "Then we've had so many~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "We don't have one.",
                        "Response": "...Then pick a day. Now.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I'd have to check.",
                        "Response": "...You don't even remember?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Is there a date with me in your {app}~?",
            "{spent} in {app}! So many plans~ Any with me~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Is there time for me in your {app} this week?",
                "Answers": [
                    {
                        "Text": "I'll make time.",
                        "Response": "...Okay. I'll hold you to it.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's a busy week.",
                        "Response": "...They're all busy.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "No.",
                        "Response": "...You didn't even look.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you show up to everything in your {app}?",
                "Answers": [
                    {
                        "Text": "Early, every time.",
                        "Response": "...Then don't be late for me.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "If I remembered.",
                        "Response": "...I'd remind you. A lot.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I decline most of it.",
                        "Response": "...Like everything else.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...So many days in {app}. None of them are mine.",
            "...{spent} in {app}. You plan everything but me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's on your {app} this week?",
                "Answers": [
                    {
                        "Text": "Just school.",
                        "Response": "...Show me the whole week.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you.",
                        "Response": "...I'm checking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "People.",
                        "Response": "NAMES. NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Clear your {app}. You're spending it with ME.",
                "Answers": [
                    {
                        "Text": "Okay.",
                        "Response": "...That's better.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It was already clear for you.",
                        "Response": "...Then why is your calendar open?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I have plans.",
                        "Response": "CANCEL THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}?! WHAT ARE YOU PLANNING.",
            "{spent} in {app}. Planning your escape?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's the most important day in your {app}~?",
                "Answers": [
                    {
                        "Text": "Every day with you.",
                        "Response": "Eee~ Every day~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Exam day.",
                        "Response": "...School can share with me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None with you in it.",
                        "Response": "Don't say that!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How many days in your {app} until you're mine forever?",
                "Answers": [
                    {
                        "Text": "Zero. I already am.",
                        "Response": "Ahh~ Say it one more time!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Let me check my calendar.",
                        "Response": "...You shouldn't need a calendar for that.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Never.",
                        "Response": "NEVER?! Take that back!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Every box should have a heart in it!",
            "{spent} in {app}~ Planning our future?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Your whole week is in there.",
            "Question": "Whose name shows up in your {app} the most?",
            "Answers": [
                {
                    "Text": "Nobody's. Just mine.",
                    "Response": "Good. Just you, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My boss's.",
                    "Response": "Your boss can have the mornings.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "My friend's. We hang out a lot.",
                    "Response": "And where am I in all that?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "It's all work and chores in there.",
            "Question": "When's the last time your {app} had something fun in it?",
            "Answers": [
                {
                    "Text": "When you showed up.",
                    "Response": "...Hm. That one counts.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I can't remember.",
                    "Response": "Then you need me more than you think.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Last weekend, without you.",
                    "Response": "You had fun AND left me out.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ So many little boxes~",
            "Question": "Which day in your {app} are you most excited for~?",
            "Answers": [
                {
                    "Text": "Any day you show up.",
                    "Response": "Hehe~ That's every day~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "The weekend.",
                    "Response": "The weekend~? Doing what~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The day I'm away from here.",
                    "Response": "Why would you be excited for THAT?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I read it like it's your diary~",
            "Question": "Is there a day in your {app} you'd keep from me~?",
            "Answers": [
                {
                    "Text": "No. You can read all of it.",
                    "Response": "Hehe~ Already did~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Maybe one or two.",
                    "Response": "Ooh~ I'll find them~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Lots of them.",
                    "Response": "Lots?! What are you hiding?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I wish my name was in every little square~",
            "Question": "What day in your {app} would you give me if I asked~?",
            "Answers": [
                {
                    "Text": "Every single one.",
                    "Response": "Hehe~ I'm keeping all of them~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "A Sunday, maybe.",
                    "Response": "One Sunday~? I'll make it count~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I don't have days to spare.",
                    "Response": "...Not even one for me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ Next year's pages are still so empty~",
            "Question": "Will I still be in your {app} next year~?",
            "Answers": [
                {
                    "Text": "Every page of it.",
                    "Response": "Hehe~ Every page~ I'll check~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Probably.",
                    "Response": "I'll take that as a yes~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Probably not.",
                    "Response": "...Don't joke about that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Everyone else gets a little box.",
            "Question": "...Would you ever put my name in your {app}?",
            "Answers": [
                {
                    "Text": "I'll put it in today.",
                    "Response": "...You'd really do that?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe someday.",
                    "Response": "...Someday never comes.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "There's no room for you.",
                    "Response": "...You made room for everyone else.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You write things down so you won't forget them.",
            "Question": "...Would you have to write me down to remember me?",
            "Answers": [
                {
                    "Text": "I'd never forget you.",
                    "Response": "...Not even on a busy day?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe on busy days.",
                    "Response": "...Busy days are every day.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'd forget anyway.",
                    "Response": "...So I'm that easy to lose.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every time slot has a name next to it.",
            "Question": "Whose names are in your {app} this week?!",
            "Answers": [
                {
                    "Text": "Just work people.",
                    "Response": "...Keep it at work.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody that matters to me.",
                    "Response": "...Keep them unimportant.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "None of your business.",
                    "Response": "THEN I'LL READ IT MYSELF.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Every hour you have belongs to something.",
            "Question": "Which hour in your {app} belongs to ME?!",
            "Answers": [
                {
                    "Text": "This one. Right now.",
                    "Response": "...Then don't waste it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Every one I have free.",
                    "Response": "...Free isn't enough. But fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "None of them.",
                    "Response": "THEN MAKE ONE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
