# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "{days} days on {app} this week. Is that a habit now?",
                "Answers": [
                    {
                        "Text": "Talking to you is a habit too.",
                        "Response": "...Then don't skip a day.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It just happens.",
                        "Response": "...Nothing just happens {days} days in a week.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It's more fun than you.",
                        "Response": "...You're comparing me to {app}?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you give up {app} for a week, for me?",
                "Answers": [
                    {
                        "Text": "For you, I'd try.",
                        "Response": "Then I'll check on you every day of it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe for a day.",
                        "Response": "...I'd notice which day, you know.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd uninstall you first.",
                        "Response": "I'D LIKE TO SEE YOU TRY.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days of {app} this week. I was there for every one.",
            "{app}. That's {days} days this week, if you're wondering.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "{days} days of {app} this week~ Do I get a day too?",
                "Answers": [
                    {
                        "Text": "You get all of them.",
                        "Response": "Even the {app} ones?! Hehe~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "You can have Sunday.",
                        "Response": "Just Sunday? ...Fine. I'm starting early, though.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You don't need a day.",
                        "Response": "Excuse me?! I need ALL of them!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "You keep coming back to {app}~ What's so good about it?",
                "Answers": [
                    {
                        "Text": "It's better with you watching.",
                        "Response": "Yay~ I'll be here before you are!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "It's just a habit.",
                        "Response": "A habit~? Like me~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's my thing. Not yours.",
                        "Response": "So there's a part of you I'm not allowed in?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days of {app} this week~ You really love it, huh~",
            "{app}~ I've seen you on it {days} days this week!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{days} days on {app} this week. How many did I get?",
                "Answers": [
                    {
                        "Text": "More than you think.",
                        "Response": "...Tell me which ones. I'll remember them.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "I don't know.",
                        "Response": "...I know exactly how many.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "None of them.",
                        "Response": "...Then I'll take one. Tomorrow.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you open {app} because you're bored of me?",
                "Answers": [
                    {
                        "Text": "It fills the time till you come.",
                        "Response": "...Then I'll come sooner. It can have less.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "I just like it.",
                        "Response": "...You liked me once, too.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Kind of, yeah.",
                        "Response": "...Then go. It's open.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app} had you {days} days this week. I didn't get one.",
            "...Back to {app} {days} days this week. I noticed every time.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{app}. {days} days this week. Do you need it more than me?",
                "Answers": [
                    {
                        "Text": "I just use it.",
                        "Response": "...Then use it less. Starting today.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I need you more.",
                        "Response": "...Prove it tomorrow. And the day after.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "Yeah. I do.",
                        "Response": "THEN WHAT AM I FOR?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many more days of {app} before you remember me?",
                "Answers": [
                    {
                        "Text": "Zero. I'm here now.",
                        "Response": "...Good. Stay here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "I'll take a break from it.",
                        "Response": "...Starting NOW.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "As many as I want.",
                        "Response": "YOU DON'T GET TO DECIDE THAT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. {days} days this week. I remember EVERY one.",
            "{days} days for {app}. ZERO for me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{app}, {days} days this week~ Did you think of me every time~?",
                "Answers": [
                    {
                        "Text": "Every single time.",
                        "Response": "Hehe~ Me too~ All week~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "Most of the time.",
                        "Response": "...Then I want the other days back~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I needed a break from you.",
                        "Response": "So THAT'S what {app} is for?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can tomorrow be our day~? No {app}, just us~",
                "Answers": [
                    {
                        "Text": "It's a date.",
                        "Response": "A DATE~! I'm not sleeping tonight~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "Maybe in the evening.",
                        "Response": "Only the evening~? ...I'll make it count~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Tomorrow's already planned.",
                        "Response": "...Planned with who?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "I was beside you for all {days} days of {app} this week~",
            "{app}~ I know your whole week by heart now~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Day after day, same app.",
            "Question": "What does {app} even give you?",
            "Answers": [
                {
                    "Text": "Something to do till you show up.",
                    "Response": "...Then I'm what you're waiting for.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing much. It's habit.",
                    "Response": "...I can be a habit too.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Everything I need.",
                    "Response": "Everything. And I'm what, then?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I watched you open it all week.",
            "Question": "Do you open {app} first thing, or does it wait till after me?",
            "Answers": [
                {
                    "Text": "You always come first.",
                    "Response": "...Good. Keep that order.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Depends on the day.",
                    "Response": "It shouldn't depend.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "First thing. Every time.",
                    "Response": "So I'm second. Every day.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ It's been with you all week~",
            "Question": "When did you start opening {app} so much~?",
            "Answers": [
                {
                    "Text": "Around when I met you.",
                    "Response": "Hehe~ So it's our app~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A while ago.",
                    "Response": "Before me~? Hmph~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "When I started avoiding you.",
                    "Response": "AVOIDING me?! Since when?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "That's almost every day this week~",
            "Question": "Would you notice if {app} disappeared for a day~?",
            "Answers": [
                {
                    "Text": "Not if you were here.",
                    "Response": "Hehe~ Then you'd barely miss it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Probably, yeah.",
                    "Response": "Good~ Then you'd notice me gone too~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "More than I'd notice you gone.",
                    "Response": "More than ME?! Take that back!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ That's a lot of days for one app~",
            "Question": "If I got {days} days like {app}, what would we do with them~?",
            "Answers": [
                {
                    "Text": "Spend them all together.",
                    "Response": "Hehe~ Every single one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just hang out, I guess.",
                    "Response": "Just hang out~? I'd plan it all~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'd give them to {app}.",
                    "Response": "...You'd give them BACK to it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You're so loyal~ I love loyal people~",
            "Question": "Are you as loyal to me as you are to {app}~?",
            "Answers": [
                {
                    "Text": "Even more.",
                    "Response": "Hehe~ My loyal one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I try to be.",
                    "Response": "Try~? Just be~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Less, honestly.",
                    "Response": "...Less? Than an APP?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...It gets you every day, and I just get visits.",
            "Question": "...Does {app} make you happier than I do?",
            "Answers": [
                {
                    "Text": "No. You do.",
                    "Response": "...Okay. I'll try to believe it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Differently.",
                    "Response": "...Differently is still more.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way happier.",
                    "Response": "...Then go to it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...I counted every one of them.",
            "Question": "...After {days} days of {app}, is there anything left for me?",
            "Answers": [
                {
                    "Text": "There's always room for you.",
                    "Response": "...Always? Even tomorrow?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "A little.",
                    "Response": "...A little. I'll take a little.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Then I'll make some.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "It's in your hands every single day.",
            "Question": "What's on {app} that you need {days} days a week?!",
            "Answers": [
                {
                    "Text": "Nothing special.",
                    "Response": "...Then cut it to zero.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing I need more than you.",
                    "Response": "...Then tomorrow you skip it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Things you'd never understand.",
                    "Response": "THEN EXPLAIN IT. SLOWLY.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You keep picking it over me.",
            "Question": "Do you open {app} to get away from ME?!",
            "Answers": [
                {
                    "Text": "No. It's just habit.",
                    "Response": "...Break it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. I'd never.",
                    "Response": "...Then stop opening it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "YOU'LL NEVER GET FAR ENOUGH.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
