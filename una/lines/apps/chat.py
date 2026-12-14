# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who talks to you on {app}?",
                "Answers": [
                    {
                        "Text": "Nobody as much as you.",
                        "Response": "Good. I'd notice.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A few friends.",
                        "Response": "...A few. Name them.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Why do you need to know?",
                        "Response": "...Why are you hiding it?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "How many accounts do you have on {app}?",
                "Answers": [
                    {
                        "Text": "Just the one.",
                        "Response": "Good. Easier to keep track.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A couple.",
                        "Response": "...A couple. Why?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Too many for you to find.",
                        "Response": "...You'd hide from me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} is open. You have so many places for people to reach you.",
            "{spent} on {app} today. So that's where you've been.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's the cutest thing anyone sent you on {app}?",
                "Answers": [
                    {
                        "Text": "Nothing cute. Not like you.",
                        "Response": "Hehe~ I'll be the cutest thing, then~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A cat picture.",
                        "Response": "Aww... I'm cuter than a cat, though.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone said they like me.",
                        "Response": "...WHO?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's the funniest person on your {app}~?",
                "Answers": [
                    {
                        "Text": "You, popping up.",
                        "Response": "Hehe~ I'm hilarious~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Just a friend.",
                        "Response": "A friend~? I'm funnier, though~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone way funnier than you.",
                        "Response": "...Funnier than ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ How many people are waiting on your reply?",
            "{spent} on {app}~ Tell me everything they said~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you really need {app} too?",
                "Answers": [
                    {
                        "Text": "I'd drop it for you.",
                        "Response": "...Then I'd feel a little better.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Some people only use {app}.",
                        "Response": "...And you need them.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yes. I do.",
                        "Response": "...More than me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Does anyone on {app} ask how you're doing?",
                "Answers": [
                    {
                        "Text": "Not like you do.",
                        "Response": "...I always ask.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Good. Someone should.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...Then you don't need me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. One more place I'm not invited.",
            "...{spent} on {app}. It must be nice in there.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's on your {app}?",
                "Answers": [
                    {
                        "Text": "Nobody worth your time.",
                        "Response": "...We'll see.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "People from work. That's all.",
                        "Response": "...Then they can wait.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Why should I tell you?",
                        "Response": "BECAUSE I ALREADY KNOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "My friends. Back off.",
                        "Response": "I'M NEVER BACKING OFF.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Close {app}. Or I will.",
                "Answers": [
                    {
                        "Text": "Closing it now.",
                        "Response": "...Good choice.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                        "Close": "later",
                    },
                    {
                        "Text": "Give me one minute.",
                        "Response": "...One.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Close": "later",
                    },
                    {
                        "Text": "You can't.",
                        "Response": "WATCH ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "Close": "now",
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Every name in there is on my list.",
            "{spent} on {app}. Who's worth that much?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who's pinned first on your {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody. You're first, out here.",
                        "Response": "Out here~ Where I can see you~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whoever I talk to most.",
                        "Response": "...Most? I'll be counting~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who isn't you.",
                        "Response": "...Of course it isn't.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does your {app} profile say you're taken~?",
                "Answers": [
                    {
                        "Text": "It does now.",
                        "Response": "Now nobody can have you! Nobody!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "It's just a status.",
                        "Response": "...It could say taken, though~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "No, that's embarrassing.",
                        "Response": "I'M embarrassing?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} is open~ Who are you talking to~?",
            "{spent} on {app}~ That's a lot of talking to not-me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Different apps, different people.",
            "Question": "Who's on {app} that isn't anywhere else?",
            "Answers": [
                {
                    "Text": "Nobody important.",
                    "Response": "Good. Then you don't need it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "One or two old friends.",
                    "Response": "Old friends. Hidden away on {app}.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I keep separate.",
                    "Response": "Separate from me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every chat has a first message.",
            "Question": "Who messaged you first on {app}?",
            "Answers": [
                {
                    "Text": "Some friend from a game.",
                    "Response": "From a game. Of course.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I talk to every day.",
                    "Response": "Every day? Even today?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I don't even remember.",
                    "Response": "Good. Then it didn't matter.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Some chats just get cozy~",
            "Question": "What's the best chat you have going on {app}~?",
            "Answers": [
                {
                    "Text": "None better than this.",
                    "Response": "Hehe~ I'm the best chat~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A group with my friends.",
                    "Response": "A group~? How many people~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One with someone I like.",
                    "Response": "Someone you LIKE?! On {app}?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has inside jokes in their chats~",
            "Question": "Who on {app} gets all your inside jokes~?",
            "Answers": [
                {
                    "Text": "My best friend.",
                    "Response": "Your best friend~? Hmm~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone who just gets me.",
                    "Response": "Gets you?! I get you!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. They're saved for you.",
                    "Response": "Hehe~ Tell me one~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Your chats must be full of hearts~",
            "Question": "Who sends you the most hearts on {app}~?",
            "Answers": [
                {
                    "Text": "Nobody. Hearts are for you.",
                    "Response": "Hehe~ Every heart~ Mine~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My friends, sometimes.",
                    "Response": "Friends~? Only friendly ones~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One person. Every day.",
                    "Response": "EVERY day?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I read your chats sometimes~ Just a little~",
            "Question": "Would you be embarrassed if I read all of {app}~?",
            "Answers": [
                {
                    "Text": "A little, maybe.",
                    "Response": "A little~? Now I'm curious~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. Read it all.",
                    "Response": "Hehe~ I will~ Every word~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Yes. Stay out of it.",
                    "Response": "Stay OUT?! I'm your girlfriend!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You have so many places to talk.",
            "Question": "...Is {app} where you go when you don't want to talk to me?",
            "Answers": [
                {
                    "Text": "No. I'd rather talk to you.",
                    "Response": "...Then talk to me now.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's just another app.",
                    "Response": "...Another place I'm not.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "...At least you admit it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Everyone in your chats chose you.",
            "Question": "...Do you choose the people on {app} more than me?",
            "Answers": [
                {
                    "Text": "It's not really choosing.",
                    "Response": "...It feels like choosing to me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah, most days.",
                    "Response": "...I could tell.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. I choose you.",
                    "Response": "...Okay. Keep choosing.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Another chat app.",
            "Question": "How many apps do you need to talk to people that AREN'T ME?!",
            "Answers": [
                {
                    "Text": "Too many. I know.",
                    "Response": "...Then start deleting.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It's just for one group.",
                    "Response": "...ONE group. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "As many as I want.",
                    "Response": "NOT WHILE I'M AROUND, YOU DON'T.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "That app keeps you busy.",
            "Question": "Who on {app} have you talked to today?! ALL OF THEM.",
            "Answers": [
                {
                    "Text": "Nobody. I just opened it.",
                    "Response": "...Then close it again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just one friend.",
                    "Response": "...One. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Lots of people.",
                    "Response": "LOTS?! WHILE I WAITED?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
