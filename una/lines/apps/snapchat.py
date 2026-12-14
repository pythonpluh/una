# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you screenshot snaps when people aren't looking?",
                "Answers": [
                    {
                        "Text": "Only the cute ones.",
                        "Response": "...Which cute ones?",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "They'd get a notification.",
                        "Response": "...So you thought about it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Stop watching my snaps.",
                        "Response": "...You think I'd stop?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you have Snapchat streaks with?",
                "Answers": [
                    {
                        "Text": "Nobody important.",
                        "Response": "...Good.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just a friend.",
                        "Response": "...Which one? Name them.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone I'd never drop.",
                        "Response": "...Then drop them. Today.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Snapchat's open. I hope nobody's sending you pictures I wouldn't like.",
            "That's {spent} of Snapchat today. A lot of faces that aren't mine.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you ever let your Snapchat streaks die~?",
                "Answers": [
                    {
                        "Text": "Never.",
                        "Response": "Good~ So loyal~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "After a month, I forget.",
                        "Response": "...I'd cry on day thirty-one.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "When people get boring.",
                        "Response": "Boring?! Like who?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you use the funny Snapchat filters?",
                "Answers": [
                    {
                        "Text": "Only to make you laugh.",
                        "Response": "Hehe~ Do the puppy one!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "Aww. I wanted to see the dog ears...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Stop watching me.",
                        "Response": "Don't tell me what to do.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Snapchat~ Who are you sending selfies to~?",
            "{spent} on Snapchat~ Your streaks must be so long~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you save the snaps other people send you?",
                "Answers": [
                    {
                        "Text": "I only want yours.",
                        "Response": "...I'd send you a hundred.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Some of them.",
                        "Response": "...Which ones?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, all of them.",
                        "Response": "...You never save anything of mine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you open snaps right away, or let them sit?",
                "Answers": [
                    {
                        "Text": "Right away, if they matter.",
                        "Response": "...I'd matter, right?",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "After a while.",
                        "Response": "...They'd be checking the whole time.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I let most of them sit.",
                        "Response": "...Like always.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Snapchat. Everyone else gets your pictures.",
            "...{spent} on Snapchat. I'd have been happy with one minute.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who are you sending Snapchats to?!",
                "Answers": [
                    {
                        "Text": "Nobody. I just watch stories.",
                        "Response": "...Whose stories?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Friends. Why?",
                        "Response": "BECAUSE I'M NOT ONE OF THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "That's private.",
                        "Response": "YOU DON'T GET PRIVATE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Delete Snapchat. Now.",
                "Answers": [
                    {
                        "Text": "Okay. It's gone.",
                        "Response": "...Good.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Can I keep it if I don't use it?",
                        "Response": "...Don't let me catch you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "No.",
                        "Response": "YOU WILL. TODAY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "Snapchat. Nothing disappears from ME.",
            "{spent} on Snapchat. I WAITED.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who's in your Snapchat story today~?",
                "Answers": [
                    {
                        "Text": "Nobody. I'd rather look at you.",
                        "Response": "I'll stay right here, then~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just my friends.",
                        "Response": "...Friends~? Who's standing closest?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who's not you.",
                        "Response": "...Not me? Then who's in it?!",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you smile in your Snapchat selfies~?",
                "Answers": [
                    {
                        "Text": "The biggest smile.",
                        "Response": "Eee~ I want to see it~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A small one.",
                        "Response": "...Small is still cute~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Only for someone special.",
                        "Response": "Only for WHO?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Snapchat~ I'd never let a picture of you disappear.",
            "{spent} on Snapchat~ Snap less, look at me more~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Snapchat shows your face to people every day.",
            "Question": "Who sees your face more on there, them or me?",
            "Answers": [
                {
                    "Text": "You do. Always.",
                    "Response": "Good. I'd better.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Probably them.",
                    "Response": "Probably. I don't like that.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Them. They're on there every day.",
                    "Response": "Every day? And me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Snapchat has a map, you know.",
            "Question": "Who can see where you are on there?",
            "Answers": [
                {
                    "Text": "Just a few friends.",
                    "Response": "A few. I'd like to know which.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Everyone I've added.",
                    "Response": "Everyone knows where you are?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. I'm on ghost mode.",
                    "Response": "Good. Only I should know.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Snaps disappear so fast~",
            "Question": "What's the best snap anyone ever sent you~?",
            "Answers": [
                {
                    "Text": "Nothing better than this.",
                    "Response": "Hehe~ I'm better than a snap~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A friend's dog, honestly.",
                    "Response": "A dog~? Okay~ Dogs are allowed~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A really cute selfie.",
                    "Response": "CUTE?! From WHO?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone makes silly faces on Snapchat~",
            "Question": "Who gets your silliest snaps~?",
            "Answers": [
                {
                    "Text": "My best friend.",
                    "Response": "Your best friend~? Lucky~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I'm trying to impress.",
                    "Response": "IMPRESS?! Who are you impressing?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. I'm too shy.",
                    "Response": "Hehe~ Shy~ I like that~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I see you on Snapchat~",
            "Question": "Do you keep it open just in case someone snaps you~?",
            "Answers": [
                {
                    "Text": "No. I'd rather watch for you.",
                    "Response": "Hehe~ I'm always on my way~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "Sometimes~? Who are you waiting for~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah. For one person.",
                    "Response": "ONE person?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You've got so many friends on Snapchat~",
            "Question": "Which one would you drop first if I asked nicely~?",
            "Answers": [
                {
                    "Text": "I'd have to think.",
                    "Response": "Don't think too long~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Any of them. Just ask.",
                    "Response": "Hehe~ I'll make a list~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "None. They're my friends.",
                    "Response": "NONE?! Not even ONE?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Snapchat makes everything disappear.",
            "Question": "...Do you ever wish I'd disappear like a snap?",
            "Answers": [
                {
                    "Text": "Never. I want you to stay.",
                    "Response": "...Okay. I'm staying.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Only when you're mad.",
                    "Response": "...I'm not always mad.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "...I'm not a snap. I stay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Every snap someone sends you is just for you.",
            "Question": "...Who sends you the most?",
            "Answers": [
                {
                    "Text": "A couple of friends.",
                    "Response": "...A couple. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone who really likes me.",
                    "Response": "...More than I do?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Nobody really.",
                    "Response": "...Good. Keep it quiet.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Snaps disappear. I don't.",
            "Question": "What did you send that you didn't want me to see?!",
            "Answers": [
                {
                    "Text": "Nothing. I don't send anything.",
                    "Response": "...Don't start.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just dumb faces.",
                    "Response": "...Dumb faces. To who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That's why it disappears.",
                    "Response": "NOTHING DISAPPEARS FROM ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Snapchat keeps count of every streak.",
            "Question": "Who would you break a streak for?! ME?!",
            "Answers": [
                {
                    "Text": "You. I'd break all of them.",
                    "Response": "...Break them, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Maybe one of them.",
                    "Response": "...One is a start.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No way. Some are years long.",
                    "Response": "YEARS?! WITH WHO?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
