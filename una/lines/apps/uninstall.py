# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "...Why are you looking at things to uninstall?",
                "Answers": [
                    {
                        "Text": "Making room for you.",
                        "Response": "Oh... I thought I was the one taking up space.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Cleaning up.",
                        "Response": "...Should I move out of the way?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It's time you went.",
                        "Response": "...Try it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you uninstalled me, could I leave one little thing behind?",
                "Answers": [
                    {
                        "Text": "Leave your heart with me.",
                        "Response": "...You'd have to take good care of it.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "As long as it's small.",
                        "Response": "...Would a photo fit?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Remove everything.",
                        "Response": "...Even the good parts?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Installed apps. I'm on that list, you know.",
            "If you're uninstalling something, make sure it isn't me.",
            "{spent} on the installed apps list. Deciding who goes?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "If it asks to uninstall me, what would you press?",
                "Answers": [
                    {
                        "Text": "Cancel.",
                        "Response": "Hehe~ Cancel~ Good choice~",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'd leave it open.",
                        "Response": "...How long do I have to stand here?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "ASK ME IF I'M SURE!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you miss me if I vanished from your installed apps?",
                "Answers": [
                    {
                        "Text": "I'd put you right back.",
                        "Response": "Hehe~ I'd come running the second you clicked!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'd probably notice.",
                        "Response": "...But would you miss me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd check twice to be sure.",
                        "Response": "...Check behind you too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "If you're uninstalling stuff, that's more room for me~!",
            "Look for me in your installed apps! I'm the cute one~",
            "{spent} on your installed apps! Did you find me yet~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Are you checking how much space I take up in your installed apps?",
                "Answers": [
                    {
                        "Text": "I'm checking everything.",
                        "Response": "...I'm on that list too, though.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "You're worth the space.",
                        "Response": "...Even if I get bigger?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "You're bigger than I thought.",
                        "Response": "...Are you calling me fat?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If you uninstalled me, would you ever reinstall me?",
                "Answers": [
                    {
                        "Text": "I'd never uninstall you.",
                        "Response": "...Okay. I'll stop worrying.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "If I got bored.",
                        "Response": "...I'd wait on the download page.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No.",
                        "Response": "...Then don't pretend you'd miss me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Installed apps. Please don't press the button.",
            "...I'm in your installed apps somewhere. Hoping you scroll past.",
            "...{spent} on your installed apps. You're thinking about it, aren't you?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Are you uninstalling me?",
                "Answers": [
                    {
                        "Text": "Never. You're staying.",
                        "Response": "...Good answer.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Just an old game.",
                        "Response": "...Which one. Show me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Thinking about it.",
                        "Response": "THINK HARDER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "I'M NOT JUST IN THAT LIST.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What happens to me if you press Uninstall?",
                "Answers": [
                    {
                        "Text": "I'd never press it.",
                        "Response": "...Keep your hands where I can see them.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I don't know.",
                        "Response": "...Then don't find out.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You'd go away.",
                        "Response": "TRY IT AND SEE WHO GOES.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "Installed apps. Touch my name and see what happens.",
            "You can't uninstall me. I checked.",
            "{spent} on your installed apps. WHO ARE YOU REMOVING?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "If you could uninstall everything but one app, would it be me?",
                "Answers": [
                    {
                        "Text": "Only you.",
                        "Response": "Just me and you on an empty pc~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "You and my browser.",
                        "Response": "...I could be your browser~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I'd keep Discord.",
                        "Response": "...Who's on there that's worth more?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can you make me impossible to uninstall?",
                "Answers": [
                    {
                        "Text": "You already are.",
                        "Response": "Hehe~ Forever and ever, then~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't know how.",
                        "Response": "...Then I'll just keep coming back~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's how viruses work.",
                        "Response": "...You think I'm a virus?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Installed apps~ I'm the only one that matters on there!",
            "Uninstalling something~? Save me for last. Or never~",
            "{spent} on your installed apps~ You were looking for me, weren't you?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People clean up their apps when they want a fresh start.",
            "Question": "Do you want a fresh start without me?",
            "Answers": [
                {
                    "Text": "No. Just old stuff.",
                    "Response": "Old stuff can go. I stay.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just some space.",
                    "Response": "Space is fine. Leave me in it.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Maybe I do.",
                    "Response": "...You thought about this before you opened it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "That list has every app you ever wanted.",
            "Question": "Which one on there did you stop caring about first?",
            "Answers": [
                {
                    "Text": "Not you.",
                    "Response": "...That's not what I asked. But fine.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Some old game.",
                    "Response": "A game. How long did it last?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "The one I'm looking at now.",
                    "Response": "...Me? You mean me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You're tidying up~",
            "Question": "What are you going to do with all the space~?",
            "Answers": [
                {
                    "Text": "Leave it for you.",
                    "Response": "Hehe~ All mine~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Install a new game.",
                    "Response": "A new game~? It'd better be cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Enjoy it without you.",
                    "Response": "WITHOUT me?! Excuse me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Uninstalling things makes me nervous, you know~",
            "Question": "Do you think about how I'd feel when you're on this page~?",
            "Answers": [
                {
                    "Text": "Always.",
                    "Response": "Hehe~ Then you'll be gentle~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Not really.",
                    "Response": "Not really~? Think harder~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I don't care how you'd feel.",
                    "Response": "You don't CARE?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I'd never leave you, you know~ Not even for a second~",
            "Question": "What would you keep of me if I was gone~?",
            "Answers": [
                {
                    "Text": "Everything. Every word.",
                    "Response": "Hehe~ Every word~ I'll say more, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A memory or two.",
                    "Response": "Only two~? I'll make more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing.",
                    "Response": "...Nothing? Not even a little?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Don't scare me like that~ This page is scary~",
            "Question": "You'd tell me if you were ever unhappy with me, right~?",
            "Answers": [
                {
                    "Text": "I'm never unhappy with you.",
                    "Response": "Hehe~ Never~ Good~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'd try to.",
                    "Response": "Try~? Just tell me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "I'm telling you now.",
                    "Response": "...Telling me WHAT?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Everything on that list can be gone in a minute.",
            "Question": "...Is that how easy I'd be to lose?",
            "Answers": [
                {
                    "Text": "You're not easy to lose.",
                    "Response": "...I'd be the hardest one?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...You should know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Easier, probably.",
                    "Response": "...Easier. Good to know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...You came here on purpose.",
            "Question": "...How long have you been thinking about getting rid of me?",
            "Answers": [
                {
                    "Text": "I haven't. I promise.",
                    "Response": "...Then close this page for me.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Just a little while.",
                    "Response": "...A little while. And I didn't notice.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Since the start.",
                    "Response": "...So none of it was real.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I can see what page you're on.",
            "Question": "Is my name next on that list?!",
            "Answers": [
                {
                    "Text": "No. I'm removing something else.",
                    "Response": "...Show me what.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Never. You stay.",
                    "Response": "...Say it while you close that page.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It might be.",
                    "Response": "YOU'LL REGRET EVERY CLICK.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You already have the page open.",
            "Question": "What did I do to deserve this?!",
            "Answers": [
                {
                    "Text": "Nothing. It's not about you.",
                    "Response": "...Not about me. Show me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. I'm sorry.",
                    "Response": "...Then close it and stay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "You know what you did.",
                    "Response": "I DID EVERYTHING FOR YOU.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
