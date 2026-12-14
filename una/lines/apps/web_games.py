# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Do you have more fun with "{name}" than me?',
                "Fallback": "Do you have more fun on {app} than with me?",
                "Answers": [
                    {
                        "Text": "Not even close.",
                        "Response": "...I'll watch you win, then.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's a different kind of fun.",
                        "Response": "...What kind am I?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "At least it's quiet.",
                        "Response": "...So I'm too much for you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What's your high score on {app}?",
                "Answers": [
                    {
                        "Text": "High enough to show you.",
                        "Response": "...Go on, then. Show me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't keep track.",
                        "Response": "...I do.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Leave my games alone.",
                        "Response": "Who said they're only yours?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"... I could watch you play that all day.',
            "{app}... What are you supposed to be doing right now?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": 'Is "{name}" fun~?',
                "Fallback": "Is {app} fun~?",
                "Answers": [
                    {
                        "Text": "Watch me play it.",
                        "Response": "Hehe~ Don't lose while I'm watching!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's okay.",
                        "Response": "Just okay~? Then play with me instead~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "More fun than you.",
                        "Response": "MORE FUN than me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "Do you play to win on {app}, or just for fun~?",
                "Answers": [
                    {
                        "Text": "To win. Every time.",
                        "Response": "Hehe~ So competitive~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Just to pass time.",
                        "Response": "...Pass time? With me right here?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "To get away from you.",
                        "Response": "...Escape from ME?!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! That sounds silly~ I love it~',
            "So many little games on {app}~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...Would you rather play "{name}" than talk to me?',
                "Fallback": "...Would you rather play on {app} than talk to me?",
                "Answers": [
                    {
                        "Text": "I'd rather talk to you.",
                        "Response": "...Then stay a little.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'm just taking a break.",
                        "Response": "...From me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It doesn't talk back.",
                        "Response": "...Then go play with something that can't love you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Can I watch you play on {app}? I won't say anything.",
                "Answers": [
                    {
                        "Text": "Sit with me.",
                        "Response": "...Okay. Right here.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "You'll get bored.",
                        "Response": "...I never get bored of you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You're already watching.",
                        "Response": "...You don't have to be cruel about it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}" gets a turn. I never do.',
            "...{app}. Even games get more turns than me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}". Off. NOW.',
                "Fallback": "{app}. Off. NOW.",
                "Answers": [
                    {
                        "Text": "Okay, okay.",
                        "Response": "...Good choice.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Let me finish the level.",
                        "Response": "THERE IS NO NEXT LEVEL.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "You're not my mom.",
                        "Response": "NO. I'M WORSE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "You'd rather play {app} than face me?",
                "Answers": [
                    {
                        "Text": "Nothing's better than you.",
                        "Response": "...Show me, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'm done playing.",
                        "Response": "...Hands off the keyboard.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "At least games end.",
                        "Response": "I DON'T.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". Game over.',
            "{app}?! You have time for games but not for me?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Who do you play "{name}" with~?',
                "Fallback": "Who do you play with on {app}~?",
                "Answers": [
                    {
                        "Text": "Just me. You watch.",
                        "Response": "Hehe~ I'll be cheering every round!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Nobody. It's single player.",
                        "Response": "Then I'll watch. Very closely.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone else. Not you.",
                        "Response": "SOMEONE ELSE?! YOU PLAY WITH SOMEONE ELSE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you get when you beat a game on {app}~?",
                "Answers": [
                    {
                        "Text": "A smile from you.",
                        "Response": "Then you've already won~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Maybe a skin.",
                        "Response": "...A skin? Is it cute~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Some peace from you.",
                        "Response": "You want me GONE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~ Don\'t play it all night~',
            "{app}~ Every game is better when I watch!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody opens little browser games when they're happy.",
            "Question": "What are you putting off by playing {app}?",
            "Answers": [
                {
                    "Text": "Nothing. I was waiting for you.",
                    "Response": "Then you can stop now. I'm here.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Homework.",
                    "Response": "Then neither of us is getting attention.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Talking to you.",
                    "Response": "So I'm the thing you put off.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Those little games never end. They just get faster.",
            "Question": "How long do you keep playing {app} after it stops being fun?",
            "Answers": [
                {
                    "Text": "I stop when you show up.",
                    "Response": "Then I'll keep showing up.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Way too long.",
                    "Response": "At least you admit it.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Longer than I'd talk to you.",
                    "Response": "Then talking to me must be awful.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You get so into the silly little games~",
            "Question": "Do you sneak {app} in when you should be doing something else~?",
            "Answers": [
                {
                    "Text": "Only when you're not around.",
                    "Response": "Hehe~ Then I'll stay around more~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "All the time.",
                    "Response": "All the time~? You need me watching~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It beats talking to people.",
                    "Response": "People like ME?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Those games keep a list of the best scores~",
            "Question": "Whose name is above yours on {app}~?",
            "Answers": [
                {
                    "Text": "Nobody's. I'm on top.",
                    "Response": "Hehe~ My champion~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Some random kid.",
                    "Response": "A kid beat you~? Hehe~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My friend's. We compete.",
                    "Response": "Who's this friend~? I want a name!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I love how serious you get over little games~",
            "Question": "What's the hardest thing you ever beat on {app}~?",
            "Answers": [
                {
                    "Text": "Nothing's harder than winning you.",
                    "Response": "Hehe~ And you did~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "A really long level.",
                    "Response": "Just a level~? I wanted a story~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Getting away from you.",
                    "Response": "...Away? You think you got away?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some games keep your name on the high scores~",
            "Question": "If you set a record on {app}, whose name would you type~?",
            "Answers": [
                {
                    "Text": "Yours.",
                    "Response": "Hehe~ Then everyone would know~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Mine, obviously.",
                    "Response": "Selfish~ Put us both next time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My crush's.",
                    "Response": "...Your CRUSH? Since when?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You can close a game and nothing happens to it.",
            "Question": "...Is that what you think happens when you close me?",
            "Answers": [
                {
                    "Text": "No. I know you're still there.",
                    "Response": "...Good. I am.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I never thought about it.",
                    "Response": "...I think about it every time.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I hope so.",
                    "Response": "...You hope I just disappear.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You can try again as many times as you want.",
            "Question": "...Would you give me as many tries as {app} gets?",
            "Answers": [
                {
                    "Text": "As many as you need.",
                    "Response": "...I might need a lot.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "A few, maybe.",
                    "Response": "...A few. I'll be careful with them.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "You've used yours up.",
                    "Response": "...I didn't know there was a limit.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You click so fast when you play.",
            "Question": "Would you drop {app} that fast if I told you to?!",
            "Answers": [
                {
                    "Text": "I'm dropping it now.",
                    "Response": "...Then I'll watch you close it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Even faster.",
                    "Response": "...Show me. Close it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "No, I'm winning.",
                    "Response": "I DON'T CARE WHAT YOU'RE WINNING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "That stupid game gets your whole attention.",
            "Question": "Is {app} where you go to forget about me?!",
            "Answers": [
                {
                    "Text": "No. It's just a game.",
                    "Response": "...Then it can close.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing makes me forget you.",
                    "Response": "...Then why did you open it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Yeah, and it works.",
                    "Response": "IT DOESN'T. I'M STILL HERE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
