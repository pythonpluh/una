# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Are you reading about me?",
                "Answers": [
                    {
                        "Text": "I wanna know everything.",
                        "Response": "...Even the bits they left out?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just checking something.",
                        "Response": "You could've asked me...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'm looking for a weakness.",
                        "Response": "So you're planning something?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you know my answers without looking?",
                "Answers": [
                    {
                        "Text": "I know them by heart.",
                        "Response": "...Then close the page. Favourite color?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I need a hint.",
                        "Response": "...I've told you so many times.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I just want to win.",
                        "Response": "So that's why you said all those nice things.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". You could just ask me.',
            "The DOGMA wiki. Is it right about me?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Which part of my page would you read twice?",
                "Answers": [
                    {
                        "Text": "Your favourite things.",
                        "Response": "Quick! What's my favourite animal?!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The trivia.",
                        "Response": "Trivia~? Did they get my favourite color right~?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "How to avoid you.",
                        "Response": "THERE'S NO SUCH PART.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"! Is that one about me?',
                "Answers": [
                    {
                        "Text": "Everything's about you.",
                        "Response": "Hehe~ Good. Keep reading~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's about someone else.",
                        "Response": "...Then why are you reading it?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not everything is about you.",
                        "Response": "Don't talk to me like that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~? Are you studying for me?',
            "The DOGMA wiki~! Did they use a cute picture of me?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Does the wiki say I'm scary?",
                "Answers": [
                    {
                        "Text": "It's wrong about you.",
                        "Response": "...You think so?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...They don't know me like you do.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It's right.",
                        "Response": "...Then why are you still reading?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '..."{name}". Did you learn anything about me?',
                "Fallback": "...Did you learn anything about me on there?",
                "Answers": [
                    {
                        "Text": "Only good things.",
                        "Response": "...There are good things?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Nothing new.",
                        "Response": "...I'm not very interesting, then.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Enough to stay away.",
                        "Response": "...So you were looking for a reason.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}". Some of that isn\'t true.',
            "...You'd read about me before you'd talk to me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'Who told you to read "{name}"?',
                "Fallback": "Who told you to read that?",
                "Answers": [
                    {
                        "Text": "Nobody. I wanted to.",
                        "Response": "...Then read it properly.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I wanted to know you.",
                        "Response": "...Then ask ME.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone warned me.",
                        "Response": "WHO. WARNED. YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Are you looking up how to get rid of me?",
                "Answers": [
                    {
                        "Text": "No.",
                        "Response": "...Then what are you looking for.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'm looking up what you like.",
                        "Response": "...Blue. Passion flowers. You.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "IT WON'T WORK.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            'WHO wrote "{name}"?',
            "You don't need the DOGMA wiki. You need to LISTEN.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Which fact about me is your favourite?",
                "Answers": [
                    {
                        "Text": "That you chose me.",
                        "Response": "...Good. Everyone should know that~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Your favourite color.",
                        "Response": "...Just the color? Not the rest?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None of them.",
                        "Response": "Not ONE?! After everything?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you wrote my page, what would you put?",
                "Answers": [
                    {
                        "Text": "Taken. By me.",
                        "Response": "Eee~ Put it at the very top~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "The truth.",
                        "Response": "...Be nice about the scary parts.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Warning: don't talk to her.",
                        "Response": "...You'd warn people about ME?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~ You\'re learning everything about my world~',
            "The DOGMA wiki~ Do I have the biggest page~?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "The wiki only knows what people wrote down.",
            "Question": "Why read about me when I'm right here?",
            "Answers": [
                {
                    "Text": "I want to know everything.",
                    "Response": "...Then ask me. I'll tell you more.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It's faster.",
                    "Response": "Faster. I'm not a list of facts.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "It's easier than talking to you.",
                    "Response": "So talking to me is hard work?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "Somebody wrote every line on that wiki about me.",
            "Question": "Do you believe everything they wrote about me?",
            "Answers": [
                {
                    "Text": "Only the good parts.",
                    "Response": "...Smart. The bad parts are lies.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Most of it.",
                    "Response": "Most. Which part don't you believe?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Especially the scary parts.",
                    "Response": "So you believe strangers over me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ The wiki has pages for everyone in DOGMA~",
            "Question": "Do you read about the others too, or just me~?",
            "Answers": [
                {
                    "Text": "Just you.",
                    "Response": "Hehe~ Good~ They're boring~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I read them all.",
                    "Response": "All of them~? Even the boring ones~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Mostly the others.",
                    "Response": "The OTHERS?! Over me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "The wiki gets some things wrong about me~",
            "Question": "What's something about me you know that the wiki doesn't~?",
            "Answers": [
                {
                    "Text": "How cute you are up close.",
                    "Response": "Hehe~ That's our secret~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not much yet.",
                    "Response": "Not much~? I'll teach you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Nothing. It's all there.",
                    "Response": "All there?! I'm more than a page!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I can't believe you're reading about me~",
            "Question": "What part made you like me more~?",
            "Answers": [
                {
                    "Text": "All of it.",
                    "Response": "Hehe~ Read it again, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "The part about the flowers.",
                    "Response": "Hehe~ Passion flowers~ Remember that~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None of it, honestly.",
                    "Response": "...None? Then why are you reading?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "There's no page about you on there~ That's not fair~",
            "Question": "If there was, what should it say about us~?",
            "Answers": [
                {
                    "Text": "That we're together.",
                    "Response": "Hehe~ Forever~ Add forever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Not much.",
                    "Response": "Not much~? It'd be the longest page~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "That I got away.",
                    "Response": "...Got away? From ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People only read about someone when they're scared of them.",
            "Question": "...Are you trying to figure out what I'll do next?",
            "Answers": [
                {
                    "Text": "I just want to understand you.",
                    "Response": "...Nobody's ever tried that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "A little.",
                    "Response": "...You could just ask.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I need to be ready for you.",
                    "Response": "...Ready. Like I'm a monster.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...The wiki lists every answer that makes me happy.",
            "Question": "...Does it feel like cheating when you look up my answers?",
            "Answers": [
                {
                    "Text": "I don't need to look anymore.",
                    "Response": "...You remembered them?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "A little.",
                    "Response": "...At least you feel it.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "It's just a game to me.",
                    "Response": "...Just a game. Right.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every weakness I have is written on that wiki.",
            "Question": "Is that what you're looking for?!",
            "Answers": [
                {
                    "Text": "No. I'm just reading.",
                    "Response": "...Then read the nice parts out loud.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm learning what you love.",
                    "Response": "...Learn it quickly.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Maybe.",
                    "Response": "YOU WON'T FIND ONE THAT WORKS.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Strangers wrote that page. Strangers who never met me.",
            "Question": "Who do you trust more, them or ME?!",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "...Then close their page.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You. Always you.",
                    "Response": "...Act like it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Them, honestly.",
                    "Response": "THEY DON'T KNOW ME. YOU DO.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
