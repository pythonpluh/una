# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What language are you learning on {app}?",
                "Answers": [
                    {
                        "Text": "Whatever you speak.",
                        "Response": "I only speak yours.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Spanish, for school.",
                        "Response": "...Will you still talk to me in English?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "One you'll never understand.",
                        "Response": "You think I CAN'T learn it?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you keep your streak for {app} or for me?",
                "Answers": [
                    {
                        "Text": "For you, obviously.",
                        "Response": "Then don't ever break it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "For {app}.",
                        "Response": "...I want a streak too.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why would it be for you?",
                        "Response": "...You don't have to sound so sure.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            '{app}. Learned how to say "stay" yet?',
            "{spent} on {app} today. You never study me that long.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Say something to me in what you learned on {app}!",
                "Answers": [
                    {
                        "Text": "Te quiero.",
                        "Response": "Hehe~ I'll pretend I know what that means!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I only know 'apple'.",
                        "Response": "...You'd better practise more, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Adios.",
                        "Response": "Don't you DARE say bye to me!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is {app} hard~? You look so serious!",
                "Answers": [
                    {
                        "Text": "Not when you're here.",
                        "Response": "Hehe~ I'm good luck~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It's hard with you watching.",
                        "Response": "...I'd sit really still.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I study better alone.",
                        "Response": "...You do everything better without me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Studying on {app}? Learn a pet name for me~",
            "{spent} on {app}! Teach me what you learned~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you only open {app} because it nags you?",
                "Answers": [
                    {
                        "Text": "No, I want to learn.",
                        "Response": "...I wish you wanted to see me like that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Maybe, when it spams me.",
                        "Response": "...Should I nag too?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd mute it. Like you.",
                        "Response": "...You'd shut me up that easily.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is {app} easier than talking to me?",
                "Answers": [
                    {
                        "Text": "Talking to you is easy.",
                        "Response": "...Then keep talking.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Both are hard.",
                        "Response": "...I'm trying to be easy.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Way easier.",
                        "Response": "...Then don't bother with me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app} gets your streak. I get nothing.",
            "...{spent} on {app}. You'd learn a whole language before you learn me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "WHO are you learning that language on {app} for?",
                "Answers": [
                    {
                        "Text": "Myself.",
                        "Response": "...It better stay that way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "So I can say things to you.",
                        "Response": "...Say one now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone who lives there.",
                        "Response": "WHERE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Your streak on {app} ends today unless you look at me.",
                "Answers": [
                    {
                        "Text": "I'm looking.",
                        "Response": "...Keep looking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Don't touch my streak.",
                        "Response": "TRY ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "I'll do my lesson first.",
                        "Response": "WRONG ORDER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} can wait. I CAN'T.",
            "{spent} on {app} and NOT ONE WORD TO ME.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Would you finish {app} if I cheered you on every lesson~?",
                "Answers": [
                    {
                        "Text": "I'd get a perfect score.",
                        "Response": "Hehe~ I'd give you extra hearts!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'd need practice.",
                        "Response": "...Then practise on me every day.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd quit after a lesson.",
                        "Response": "...Even with me cheering?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Teach me the cutest word you know on {app}!",
                "Answers": [
                    {
                        "Text": "Your name.",
                        "Response": "Eee~! I'm blushing!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Bonjour.",
                        "Response": "...Is that the cutest you've got?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I don't know any cute words.",
                        "Response": "You're not even TRYING for me!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Learn to say my name in every accent!",
            "{spent} on {app}~ You're so smart, my love.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You keep your streak going, huh.",
            "Question": "Who are you learning on {app} for?",
            "Answers": [
                {
                    "Text": "For me. And you.",
                    "Response": "...I'll accept that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "For a trip.",
                    "Response": "A trip where? With who?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "For someone who speaks it.",
                    "Response": "Who speaks it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "That app reminds you every single day.",
            "Question": "Do you ever open {app} just so it stops nagging?",
            "Answers": [
                {
                    "Text": "I'd rather open it for you.",
                    "Response": "Hm. Then prove it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "So it nags you. I could nag too.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "It's better than you nagging me.",
                    "Response": "So I'm a nag now?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You get so focused on your lessons~ It's cute~",
            "Question": "What will you say first when you're fluent~?",
            "Answers": [
                {
                    "Text": "Something to you.",
                    "Response": "Hehe~ I'll practice my blush~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Probably where's the bathroom.",
                    "Response": "Hehe~ So practical~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "How to say goodbye.",
                    "Response": "...Why would you learn THAT first?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some lessons make you say the words out loud~",
            "Question": "Do you practice {app} out loud when nobody's around~?",
            "Answers": [
                {
                    "Text": "Only when you're around.",
                    "Response": "Hehe~ I'm always around~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "I want to hear it once~ Just once~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I wait for you to leave.",
                    "Response": "You hide from me to practice?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You'll know so many words for love soon~",
            "Question": "Which one will you say to me first~?",
            "Answers": [
                {
                    "Text": "All of them.",
                    "Response": "Hehe~ Greedy~ I love it~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "The easy one.",
                    "Response": "The easy one~? Fine~ For now~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None of them.",
                    "Response": "...You'd learn them and never say them?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I wonder what your voice sounds like in another language~",
            "Question": "Would you sing to me in it someday~?",
            "Answers": [
                {
                    "Text": "I'd sing it badly for you.",
                    "Response": "Badly is perfect~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe once.",
                    "Response": "Once is enough~ I'll replay it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not even in English.",
                    "Response": "...You'd never sing to me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You'll learn a whole language, but not how I feel.",
            "Question": "...Do you think you could learn me too?",
            "Answers": [
                {
                    "Text": "I'm trying to.",
                    "Response": "...Keep trying. Please.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...So I'm harder than a language.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "You're too much work.",
                    "Response": "...More work than a whole language?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Your lessons never stop reminding you.",
            "Question": "...Would you remember me if I didn't remind you?",
            "Answers": [
                {
                    "Text": "Every day.",
                    "Response": "...Really? Every day?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'd try.",
                    "Response": "...Trying isn't enough.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "Probably not.",
                    "Response": "...Then I'll keep reminding you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You never forget a lesson.",
            "Question": "So why do you forget ME the second {app} opens?!",
            "Answers": [
                {
                    "Text": "I don't forget you.",
                    "Response": "...Then why are you still on it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm sorry. I'm here now.",
                    "Response": "...Look at me while you say it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Because it's more fun.",
                    "Response": "FUN. YOU CALL THAT FUN?",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Every new word you learn is for someone.",
            "Question": "Who do you want to TALK to in that language?!",
            "Answers": [
                {
                    "Text": "Nobody. It's for fun.",
                    "Response": "...Fun. Sure.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only you.",
                    "Response": "...Then say it to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone who isn't you.",
                    "Response": "WHO. SAY IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
