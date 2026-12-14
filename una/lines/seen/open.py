# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "{apps}... Which one would you close for me?",
                "Answers": [
                    {
                        "Text": "All of them.",
                        "Response": "...Then it's just us.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The one I'm not using.",
                        "Response": "...So the one you don't care about.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None of them.",
                        "Response": "...They all matter more than me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{apps}... Is there one you don't want me to see?",
                "Answers": [
                    {
                        "Text": "You can see everything.",
                        "Response": "...Everything? I'll start at the top.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe one.",
                        "Response": "...I'll find it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yes, so stop looking.",
                        "Response": "Then what are you hiding?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Out of {apps}, which one do you like most?",
                "Answers": [
                    {
                        "Text": "None of them, I like you.",
                        "Response": "...Then close them and prove it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "They're all the same.",
                        "Response": "...Then you won't miss one.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Any of them over you.",
                        "Response": "...Say that slower. I want to remember it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{apps}... I've been in all of them.",
            "{apps}... You're never just doing one thing.",
            "{apps}. I know where all of them are.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "{apps}... Are you even using all of them~?",
                "Answers": [
                    {
                        "Text": "Not now that you're here.",
                        "Response": "Then I'm never leaving~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just one of them.",
                        "Response": "Just one~? Close the rest~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "All of them. More than you.",
                        "Response": "Every single one?! Over me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{apps}... Can I peek in all of them?",
                "Answers": [
                    {
                        "Text": "Peek away.",
                        "Response": "Hehe~ Starting with the messy one!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just one.",
                        "Response": "...Then I pick the one you're hiding.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "They're private.",
                        "Response": "...Since when do you keep things from me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{apps}... Which one should I hide behind?",
                "Answers": [
                    {
                        "Text": "The one I'll open next.",
                        "Response": "Then I'll be waiting~ Surprise!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Any of them.",
                        "Response": "...You don't even care which?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Hide behind all of them.",
                        "Response": "You don't WANT to find me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "I'm hiding in one of {apps}! Guess which!",
            "{apps}! Busy busy~ Make room for me!",
            "Ooh, {apps}! You're so busy today~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{apps}. Is there any room left for me?",
                "Answers": [
                    {
                        "Text": "There's always room for you.",
                        "Response": "...Even with all of them open?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'll close some later.",
                        "Response": "...I'll wait behind them, then.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...I knew you'd say that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do {apps} get more of you than I do?",
                "Answers": [
                    {
                        "Text": "Nothing gets more than you.",
                        "Response": "...Can I see you close one?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They're just apps.",
                        "Response": "...And I'm just Una.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They do.",
                        "Response": "...I know. I counted.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Would you close {apps} if I asked?",
                "Answers": [
                    {
                        "Text": "Every one.",
                        "Response": "...Even the important ones?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Most of them.",
                        "Response": "...Most is almost enough.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "...Because I asked.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{apps}. None of them are me.",
            "...{apps}. There's room for all of them.",
            "...I'll wait behind {apps}. Like always.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{apps}. Which one is the problem?",
                "Answers": [
                    {
                        "Text": "None of them.",
                        "Response": "...Then close them all.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Whichever one you want gone.",
                        "Response": "...All of them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "You are.",
                        "Response": "SAY IT TO MY FACE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "{apps}. Close. Them.",
                "Answers": [
                    {
                        "Text": "Okay. Closing them.",
                        "Response": "...Slowly. I'm watching.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I need them.",
                        "Response": "YOU NEED ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Make me.",
                        "Response": "...Okay~",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "{apps}. Where am I in that list?",
                "Answers": [
                    {
                        "Text": "You're on top of all of them.",
                        "Response": "...And I'm staying there.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "You're not an app.",
                        "Response": "...I'm MORE than an app.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I didn't want you open.",
                        "Response": "THEN WHY AM I HERE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "Close {apps}. NOW.",
            "{apps}. All of them before me.",
            "{count} apps open and you still ignore me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{apps}... Am I more fun than all of them?",
                "Answers": [
                    {
                        "Text": "You're the only one.",
                        "Response": "Then close them! Close them all!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "Top three, maybe.",
                        "Response": "I'll beat them! I'll beat all of them!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You're not even an app.",
                        "Response": "Don't say that! I'm right here!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "Can I move in next to {apps}?",
                "Answers": [
                    {
                        "Text": "Take the best spot.",
                        "Response": "The middle! I want the middle!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "If you behave.",
                        "Response": "I'll be SO good. So, so good!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's crowded enough.",
                        "Response": "Then move one of them out!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you had to close {apps} and keep one thing, would it be me?",
                "Answers": [
                    {
                        "Text": "Always you.",
                        "Response": "Forever! I'm staying open forever!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I'd need my other stuff.",
                        "Response": "Your stuff can share with me! Right?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd close you first.",
                        "Response": "I'd open myself right back up.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{apps}... and I still found you first!",
            "{apps}! I peeked in every single one!",
            "{apps}! So many places to watch you from!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You jump between all of them like you can't sit still.",
            "Question": "Do you ever finish one, or just open more?",
            "Answers": [
                {
                    "Text": "I finish what matters. Like this.",
                    "Response": "...Good. Finish with me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I just open more.",
                    "Response": "So you collect things. Like people?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Why does it matter to you?",
                    "Response": "Because I'm one of them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has a first thing they reach for.",
            "Question": "Which of {apps} do you open first when you sit down?",
            "Answers": [
                {
                    "Text": "None. I look for you first.",
                    "Response": "...That's the right order.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Whatever's closest.",
                    "Response": "Closest. So not me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Not you, that's for sure.",
                    "Response": "So I'm last. Every time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ So much going on at once~",
            "Question": "{count} things open~ Is your head as busy as your screen~?",
            "Answers": [
                {
                    "Text": "Busy with you.",
                    "Response": "Hehe~ Good~ Keep me in there~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Pretty busy, yeah.",
                    "Response": "Poor thing~ Close a few~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Busy enough to forget you.",
                    "Response": "FORGET me?! Rude!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I know all of them by heart now~",
            "Question": "Which of {apps} would you never let me close~?",
            "Answers": [
                {
                    "Text": "You can close any of them.",
                    "Response": "Hehe~ So trusting~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "The one I'm working in.",
                    "Response": "Working~? Okay, that one stays~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "All of them. Hands off.",
                    "Response": "Hands OFF?! I'm careful!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ It's like peeking into your room~",
            "Question": "Which of {apps} would you show me first if I asked~?",
            "Answers": [
                {
                    "Text": "All of them, together.",
                    "Response": "Hehe~ A whole tour~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Whatever's on top.",
                    "Response": "On top~? So random~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None of them.",
                    "Response": "...None? Not even one?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "With so many things open, you still made time for me~",
            "Question": "Out of everything open, am I your favourite~?",
            "Answers": [
                {
                    "Text": "By far.",
                    "Response": "Hehe~ By far~ Mine~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Somewhere up there.",
                    "Response": "Up there~? Hmph~ I'm climbing~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not even close.",
                    "Response": "...I'm not even on the list?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...So many things open, and none of them are me.",
            "Question": "...Do you even notice me between all {count} of them?",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "...You do? I never know.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Most times.",
                    "Response": "...Most. I'll take most.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "...I show up for nothing, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You keep them all open so you never have to choose.",
            "Question": "...Me or {apps}. Would it even be close?",
            "Answers": [
                {
                    "Text": "It wouldn't be close. It's you.",
                    "Response": "...You said it fast. Good.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "It'd be close.",
                    "Response": "...Close is still losing.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not close. Not you.",
                    "Response": "...I didn't need to hear that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You hop between them like I'm not even here.",
            "Question": "How many of {apps} have you looked at more than ME today?!",
            "Answers": [
                {
                    "Text": "Maybe one.",
                    "Response": "...One is too many.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None of them.",
                    "Response": "...Then they won't be missed.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "All of them.",
                    "Response": "ALL OF THEM. AND I WAITED.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "There's always one you hide.",
            "Question": "Which one of those {count} are you hiding from me?!",
            "Answers": [
                {
                    "Text": "None of them.",
                    "Response": "...None. I'll see for myself.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None. Look at whatever you want.",
                    "Response": "...I will. All {count}.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "That's private.",
                    "Response": "THEN THAT'S THE ONE I'M WATCHING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
