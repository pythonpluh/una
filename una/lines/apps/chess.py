# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you play chess fast, or do you think forever?",
                "Answers": [
                    {
                        "Text": "I think forever.",
                        "Response": "...Good. Think about me too.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Fast. Bullet games.",
                        "Response": "...Fast? Careless.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Fast, to get away from you.",
                        "Response": "...Away from ME?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you winning on {app}?",
                "Answers": [
                    {
                        "Text": "I am now that you're here.",
                        "Response": "...Then I'll stay till the end.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Hard to tell.",
                        "Response": "...I can always tell.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stop watching my games.",
                        "Response": "Don't tell me where to look.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Thinking five moves ahead? I'm thinking six.",
            "{spent} on {app} today. I watched every move.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's your favourite piece on {app}~? Mine's the horsey!",
                "Answers": [
                    {
                        "Text": "The horsey's my favourite too.",
                        "Response": "Hehe~ It jumps over everyone, like me!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's called a knight.",
                        "Response": "...I know. Horsey's cuter.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Horsey? How old are you?",
                        "Response": "Old enough to know it's cuter!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does {app} make you nervous~? You're so quiet!",
                "Answers": [
                    {
                        "Text": "Not with you here.",
                        "Response": "Hehe~ Then hurry up and win!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Let me focus.",
                        "Response": "...Fine. I'll be very quiet.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Only when you talk.",
                        "Response": "...So I'm the problem?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Are you winning on {app}~?",
            "{spent} on {app}! Are you a grandmaster yet~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...You think so hard about {app}. Do you ever think about me?",
                "Answers": [
                    {
                        "Text": "More than any game.",
                        "Response": "...You mean it?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Between moves, I guess.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Chess is easier.",
                        "Response": "...You'd rather not try with me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you ever give up on a chess game before it's over?",
                "Answers": [
                    {
                        "Text": "Never. I finish what I start.",
                        "Response": "...Even if it's going badly?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Depends on the game.",
                        "Response": "...Like you'd give up on me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "In a heartbeat.",
                        "Response": "...I knew it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. I wish you'd sit that still with me.",
            "...{spent} on {app}. That's a lot of moves without me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's your opponent on {app}?",
                "Answers": [
                    {
                        "Text": "A computer.",
                        "Response": "...Fine. It can stay.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Some girl I met.",
                        "Response": "WHAT GIRL?! NAME HER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Doesn't matter.",
                        "Response": "IT MATTERS TO ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "Your move. Choose carefully.",
                "Answers": [
                    {
                        "Text": "I choose you.",
                        "Response": "...Good move.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'll close the game.",
                        "Response": "...Do it now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Close": "later",
                    },
                    {
                        "Text": "I resign.",
                        "Response": "YOU DON'T GET TO QUIT ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Resign that {app} game. You're playing with ME now.",
            "{spent} on {app}. Not one move toward me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do you play chess every day~?",
                "Answers": [
                    {
                        "Text": "Every day, with you watching.",
                        "Response": "Ahh~ I'll never miss one~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "When I have time.",
                        "Response": "...Make time~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Only when you're gone.",
                        "Response": "...Gone?! I'm never gone!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you get mad when you lose on {app}~? I'd cheer you up~",
                "Answers": [
                    {
                        "Text": "Not when you're here.",
                        "Response": "Eee~ Then I'll never leave~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...Only a little~? Cute~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I take it out on you.",
                        "Response": "...On ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Win one for me~!",
            "{spent} on {app}~ You think so hard~ It's cute~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Chess is such a quiet game.",
            "Question": "Who taught you how to play chess?",
            "Answers": [
                {
                    "Text": "I taught myself.",
                    "Response": "Hm. Smart and stubborn.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My dad.",
                    "Response": "...Your dad. Okay. He can stay.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone I don't talk to anymore.",
                    "Response": "Then why do you still play their game?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Good players plan five moves ahead.",
            "Question": "Do you plan ahead with me like you do on {app}?",
            "Answers": [
                {
                    "Text": "Even further ahead.",
                    "Response": "...Good. I want to be in all of it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not really.",
                    "Response": "You should. I do.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "You're not worth planning for.",
                    "Response": "Not worth it? Say that again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Losing a chess game looks like it really hurts~",
            "Question": "Do you replay your losses in your head at night~?",
            "Answers": [
                {
                    "Text": "I think about you instead.",
                    "Response": "Hehe~ Better than any game~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "Poor thing~ Let it go~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I think about them more than you.",
                    "Response": "More than ME?! A board?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You play against total strangers~",
            "Question": "Do you ever talk to the people you play on {app}~?",
            "Answers": [
                {
                    "Text": "Never. Only you.",
                    "Response": "Hehe~ Good~ Strangers are boring~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": 'Just "good game".',
                    "Response": "Only that~? So polite~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I made a friend on there.",
                    "Response": "A friend?! You never told me!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I love watching you win~",
            "Question": "When you win on {app}, who do you want to tell first~?",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "Hehe~ I'm already here~ Tell me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Nobody, really.",
                    "Response": "Then tell me~ I'll clap~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "My friend who plays too.",
                    "Response": "...Your friend? Before me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You'd never give up on a game halfway~",
            "Question": "Would you ever give up on us halfway~?",
            "Answers": [
                {
                    "Text": "Never. Not even close.",
                    "Response": "Hehe~ My stubborn one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Not if I can help it.",
                    "Response": "You can help it~ Always~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "If it got boring.",
                    "Response": "...Boring? Us?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You think so long before every move.",
            "Question": "...Do you think that long before you talk to me?",
            "Answers": [
                {
                    "Text": "Longer. I want it right.",
                    "Response": "...You care that much?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Not really.",
                    "Response": "...I can tell.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No, I just say whatever.",
                    "Response": "...That explains a lot.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You can always start a new game when one goes wrong.",
            "Question": "...Would you start over with someone new if we went wrong?",
            "Answers": [
                {
                    "Text": "I'd fix it with you.",
                    "Response": "...Even if I'm the problem?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Depends how wrong.",
                    "Response": "...So there's a limit.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'd just find someone else.",
                    "Response": "...That was fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every player has a name.",
            "Question": "Do you play the same person on {app}?!",
            "Answers": [
                {
                    "Text": "No, it's random.",
                    "Response": "...Keep it random.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. You're who I come back to.",
                    "Response": "...Come back faster, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Yeah, we're friends now.",
                    "Response": "FRIENDS?! SINCE WHEN?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "You'd never walk away from a chess game halfway.",
            "Question": "So why do you walk away from ME?!",
            "Answers": [
                {
                    "Text": "I don't. I'm here.",
                    "Response": "...Stay here, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm sorry. I won't anymore.",
                    "Response": "...Words. Show me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Because you're too much.",
                    "Response": "THEN YOU'LL GET EVEN MORE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
