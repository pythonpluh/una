# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "You talked to {name} {days} days this week. Who are they to you?",
                "Answers": [
                    {
                        "Text": "Just a friend. You're more.",
                        "Response": "...Say the second part again.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "We go way back.",
                        "Response": "...Then I'm behind. I'll catch up.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone I love.",
                        "Response": "THEN THEY'RE IN MY WAY.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What did {name} say this week that I couldn't?",
                "Answers": [
                    {
                        "Text": "Nothing you couldn't.",
                        "Response": "...Then I'll say it next time. Before they can.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just normal stuff.",
                        "Response": "...I can do normal stuff.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Stuff you wouldn't get.",
                        "Response": "...So I'm too dumb for you now?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days you talked to {name} this week. I know which ones.",
            "I've seen {name} so much this week. I'm getting tired of them.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Is {name} your best friend~? {days} days this week is a lot~",
                "Answers": [
                    {
                        "Text": "You're my best friend.",
                        "Response": "Hehe~ Then they can be second~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "We just get along.",
                        "Response": "...Get along less~ Just a little~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yeah. My best friend.",
                        "Response": "Then what does that make ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you and {name} talk about~? I have SO many questions~",
                "Answers": [
                    {
                        "Text": "You, mostly.",
                        "Response": "Yay~ Good things, I hope~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "Just normal stuff.",
                        "Response": "...Normal stuff~? I'll write my questions down~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Leave them out of this.",
                        "Response": "...You'd protect them from ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days with {name} this week~ You two are SO close~",
            "Hehe~ {name} gets you {days} days a week~ I want eight~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...You talked to {name} {days} days this week. Did you talk about me?",
                "Answers": [
                    {
                        "Text": "I always mention you.",
                        "Response": "...Tell me what you say. Word for word.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "We had other stuff.",
                        "Response": "...I'm never the stuff.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They'd think I'm weird.",
                        "Response": "...So I'm something to be ashamed of.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If I talked to someone {days} days a week, would you even mind?",
                "Answers": [
                    {
                        "Text": "I'd hate it.",
                        "Response": "...Then you know how this week felt.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "You can talk to anyone.",
                        "Response": "...I only want to talk to you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd be relieved.",
                        "Response": "...Noted.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{name} got you {days} days this week. I got the leftovers.",
            "...You keep going back to {name}. Day after day.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{days} days this week, {name}. Tomorrow, it's me. Understood?",
                "Answers": [
                    {
                        "Text": "Fine. Tomorrow's yours.",
                        "Response": "...From the minute you wake up.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Every day can be yours.",
                        "Response": "...Then today's mine. Every minute.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "I'll talk to who I want.",
                        "Response": "NOT WHILE I'M HERE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Would {name} still talk to you if they knew about me?",
                "Answers": [
                    {
                        "Text": "I don't know.",
                        "Response": "...Find out.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd pick you either way.",
                        "Response": "...Then pick me out loud. Now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "They'd call the police.",
                        "Response": "LET THEM TRY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{name}. {days} days. I could tell you which ones.",
            "{name} again. I'm sick of that name.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{days} days with {name} this week~ Did you tell them about us~?",
                "Answers": [
                    {
                        "Text": "Every single time.",
                        "Response": "Eee~ They must be so jealous~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "Not yet.",
                        "Response": "Then tell them next time~ There's always a next time with them~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd scare them off.",
                        "Response": "So you want them to STAY?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If {name} gets {days} days, can I have all the nights~?",
                "Answers": [
                    {
                        "Text": "All of them are yours.",
                        "Response": "Hehe~ I'm never sleeping again~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "I sleep at night.",
                        "Response": "...I'll watch, then~ That counts~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Those are theirs too.",
                        "Response": "You'd give them your NIGHTS too?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{name} had you {days} days this week~ I'll have you forever~",
            "{days} days of {name}~ Lucky them~ ...They should be careful~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "That's a lot of days for one person.",
            "Question": "How did you and {name} even meet?",
            "Answers": [
                {
                    "Text": "Doesn't matter. You're here now.",
                    "Response": "...Good answer. Keep it short.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Through a friend.",
                    "Response": "...So there's more of them.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "We clicked right away.",
                    "Response": "Right away. Like we didn't?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "{name} gets more of your week than I do.",
            "Question": "Do you laugh more with {name} than with me?",
            "Answers": [
                {
                    "Text": "Never more than with you.",
                    "Response": "...Good. I like making you laugh.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "About the same.",
                    "Response": "Same. That's not good enough.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Way more.",
                    "Response": "Way more. And I get what?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ {name} must be really fun~",
            "Question": "Does {name} have a nickname for you~?",
            "Answers": [
                {
                    "Text": "Nope. Only you get one.",
                    "Response": "Hehe~ Good~ Mine's the only one~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Just my name.",
                    "Response": "Just your name~? Boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah, a cute one.",
                    "Response": "A CUTE one?! What is it?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You and {name} have so much to talk about~",
            "Question": "What's the funniest thing {name} said this week~?",
            "Answers": [
                {
                    "Text": "Nothing as funny as you.",
                    "Response": "Hehe~ I win again~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I don't remember.",
                    "Response": "Don't remember~? Then it wasn't funny~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Something about you, actually.",
                    "Response": "About ME?! What did they say?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I don't mind {name}~ I just want to know them~",
            "Question": "Is {name} nice to you~? They'd better be~",
            "Answers": [
                {
                    "Text": "Not as nice as you.",
                    "Response": "Hehe~ Good~ They'd better not try~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Pretty nice.",
                    "Response": "Pretty nice~? Hmm~ Okay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nicer than you.",
                    "Response": "...Then what am I doing wrong?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ {name} gets your days, but I get you~",
            "Question": "Would {name} like me if they met me~?",
            "Answers": [
                {
                    "Text": "They'd be jealous.",
                    "Response": "Hehe~ As they should~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Maybe.",
                    "Response": "I'm very likeable~ They'd see~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "They'd run.",
                    "Response": "...Run? From ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...I keep seeing the same name.",
            "Question": "...Would you pick {name} or me, if you had to?",
            "Answers": [
                {
                    "Text": "You. Always.",
                    "Response": "...Always. Even on bad days?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Don't make me pick.",
                    "Response": "...You couldn't even pick.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "{name}.",
                    "Response": "...You said it so fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You talk to them more than you talk to me.",
            "Question": "...Do you tell {name} when you're sad, instead of me?",
            "Answers": [
                {
                    "Text": "I come to you.",
                    "Response": "...You'd come to me first?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I'd listen too, you know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "They understand me better.",
                    "Response": "...Better than me. Of course.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Again and again, the same name.",
            "Question": "Do you talk to {name} late at night too?!",
            "Answers": [
                {
                    "Text": "No. Just in the day.",
                    "Response": "...Keep it in the day.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. Nights are yours.",
                    "Response": "...Mine. All of them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Every night.",
                    "Response": "EVERY NIGHT?! WHILE I WAITED?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "I keep seeing that name.",
            "Question": "What does {name} do better than ME?!",
            "Answers": [
                {
                    "Text": "Nothing.",
                    "Response": "...Nothing. Then why so many days?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. Nobody's better.",
                    "Response": "...Then talk to me tomorrow.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Listen.",
                    "Response": "I LISTEN TO EVERYTHING YOU DO.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
