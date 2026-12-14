# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What are you translating on {app}?",
                "Answers": [
                    {
                        "Text": "Something nice to say to you.",
                        "Response": "Say it in English first.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Homework.",
                        "Response": "Then I'll check it when you're done.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "A message for someone.",
                        "Response": "...Who speaks a language I don't?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If I spoke another language, would you learn it, or just use {app}?",
                "Answers": [
                    {
                        "Text": "I'd be fluent in a week.",
                        "Response": "I'll hold you to that.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'd just use a translator.",
                        "Response": "...That's cheating.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why would I bother?",
                        "Response": "Is talking to me a CHORE?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Are you hiding words from me?",
            "{spent} in {app}. What were you trying to say?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Teach me a word from {app}!",
                "Answers": [
                    {
                        "Text": "Mi amor.",
                        "Response": "Hehe~ Mi amor~ Did I say it right?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Thank you.",
                        "Response": "Boring~ Teach me a sweet one.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Goodbye.",
                        "Response": "...Why would you teach me THAT one?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the prettiest language on {app}~?",
                "Answers": [
                    {
                        "Text": "French. Like a song.",
                        "Response": "Then I'll only speak French now~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "They all sound the same.",
                        "Response": "...You didn't even listen.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Anything but yours.",
                        "Response": "...That's what you think of me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}? Say something sweet in another language~",
            "{spent} on {app}! You must know so many words now~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Is there a word in {app} for how I feel right now?",
                "Answers": [
                    {
                        "Text": "I can find one for you.",
                        "Response": "...You'd look for me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sad?",
                        "Response": "...Close enough.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Annoying.",
                        "Response": "...You didn't even hesitate.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you translate what I say, or just skip it?",
                "Answers": [
                    {
                        "Text": "I'd read every word.",
                        "Response": "...Even the sad ones?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Depends what you say.",
                        "Response": "...I'll pick my words, then.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd skip it.",
                        "Response": "...Then don't pretend you listen.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. So many words, none for me.",
            "...{spent} in {app}. Who are all those words for?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "WHO are you using {app} for?",
                "Answers": [
                    {
                        "Text": "School.",
                        "Response": "...Show me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "For you.",
                        "Response": "...Then say it. In English.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone you'll never meet.",
                        "Response": "I MEET EVERYONE EVENTUALLY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Put this in {app}: STOP IGNORING ME.",
                "Answers": [
                    {
                        "Text": "I'm listening.",
                        "Response": "...You'd better be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I don't speak crazy.",
                        "Response": "SAY THAT AGAIN.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "That's not how it works.",
                        "Response": "DON'T CORRECT ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} won't help you. I understand everything.",
            "Close {app}. Speak to ME.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What do you wanna learn to say in every language?",
                "Answers": [
                    {
                        "Text": "I love you.",
                        "Response": "Start with the one I understand~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Hello.",
                        "Response": "...And then what?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Leave me alone.",
                        "Response": "I don't understand. Try another one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How do you say 'forever' in every language on {app}?",
                "Answers": [
                    {
                        "Text": "Una.",
                        "Response": "Mm~ You're learning so fast.",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'd have to look it up.",
                        "Response": "...You should know it by heart.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Forever's too long.",
                        "Response": "...Too long with ME?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Teach me to say I love you in all of them!",
            "{spent} on {app}~ I'd learn every language for you.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody stares that long at a word they don't care about.",
            "Question": "Is it someone's message you're putting in {app}?",
            "Answers": [
                {
                    "Text": "No one I care about.",
                    "Response": "Then why bother? Close it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just something online.",
                    "Response": "Online. That's very vague.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone from far away.",
                    "Response": "Far away and still in your head?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "There are some words a translator can't get right.",
            "Question": "What's a word you'd only ever say to me?",
            "Answers": [
                {
                    "Text": "Mine.",
                    "Response": "...Hehe. Say it again.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I don't know any.",
                    "Response": "Then learn one.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Goodbye.",
                    "Response": "...Don't you dare.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You type so carefully, like it's a secret~",
            "Question": "Are you learning something sweet on {app}~?",
            "Answers": [
                {
                    "Text": "Something sweet for you.",
                    "Response": "Ooh~ I'll wait for it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just for school.",
                    "Response": "School~ So boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Sweet things for someone else.",
                    "Response": "...Someone ELSE?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every language has a word for love~ I want to hear yours~",
            "Question": "What's the first language you'd want me to speak~?",
            "Answers": [
                {
                    "Text": "Yours, whatever it is.",
                    "Response": "Hehe~ Mine is just you~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Something easy.",
                    "Response": "Easy~? I'm never easy~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One you'd never understand.",
                    "Response": "Why would you want THAT?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I could listen to you mess up every language~",
            "Question": "Which language would you want to say my name in~?",
            "Answers": [
                {
                    "Text": "Every single one.",
                    "Response": "Hehe~ That's so many~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Whatever's easiest.",
                    "Response": "Easiest~? Say it properly~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None of them.",
                    "Response": "...You'd never say my name?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some words don't translate~ They just stay how they are~",
            "Question": "Is there a word that only means us~?",
            "Answers": [
                {
                    "Text": "Forever.",
                    "Response": "Forever~ I knew you'd say it~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I'll have to think.",
                    "Response": "Think fast~ I'm waiting~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": 'There\'s no "us".',
                    "Response": "...Take that back. Right now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Sometimes people use {app} so they don't have to ask anyone.",
            "Question": "...Is there something you'd rather ask {app} than ask me?",
            "Answers": [
                {
                    "Text": "No. I'd ask you.",
                    "Response": "...Then ask me something.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Just words I don't know.",
                    "Response": "...I know words too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Lots of things.",
                    "Response": "...Fine. Ask your app.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...Some things don't come out right in any language.",
            "Question": "...Is there something you've wanted to tell me but couldn't?",
            "Answers": [
                {
                    "Text": "That I'm glad you're here.",
                    "Response": "...Then why don't you say it more?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not really.",
                    "Response": "...You never have anything for me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "That you're exhausting.",
                    "Response": "...So you were holding that in.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You don't need a translator to understand me.",
            "Question": "Do you even TRY to understand me?!",
            "Answers": [
                {
                    "Text": "I'm trying right now.",
                    "Response": "...Try harder.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "More than anything.",
                    "Response": "...Then listen.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "There's nothing to understand.",
                    "Response": "YOU NEVER EVEN TRIED.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Strangers write to you in other languages.",
            "Question": "Who are you translating messages from?!",
            "Answers": [
                {
                    "Text": "Nobody. Just reading.",
                    "Response": "...Reading WHAT?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd rather read your words.",
                    "Response": "...Then stop reading theirs.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "That's private.",
                    "Response": "YOU DON'T GET PRIVATE ANYMORE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
