# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you raise your hand on Teams, or hide?",
                "Answers": [
                    {
                        "Text": "I raise it a lot.",
                        "Response": "Good. Let them see you're smart.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I hide.",
                        "Response": "...Me too, sometimes.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Why, are you watching?",
                        "Response": "...Always.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever talk about me in your Teams chats?",
                "Answers": [
                    {
                        "Text": "All the time.",
                        "Response": "Only nice things, I hope~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's not that kind of chat.",
                        "Response": "...Every chat could be that kind.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "So I'm not worth mentioning?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Teams. Work can have you till five. Then you're mine.",
            "Teams... I'm keeping an eye on those chats.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Who do you message during Teams meetings~?",
                "Answers": [
                    {
                        "Text": "Nobody. I just think of you.",
                        "Response": "Hehe~ Our little secret~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just work people.",
                        "Response": "Work people? So boring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who makes it fun.",
                        "Response": "...More fun than me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are your Teams chats fun, or just work~?",
                "Answers": [
                    {
                        "Text": "Not as fun as you.",
                        "Response": "Obviously~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It's just work.",
                        "Response": "...You'd tell me if that changed?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "They're actually really fun.",
                        "Response": "...Oh. Good for them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Teams~ Don't let them work you too hard!",
            "You earned a break with me after {spent} on Teams~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...How many pings did you get on Teams today?",
                "Answers": [
                    {
                        "Text": "None that matter like you.",
                        "Response": "...I'd like that.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "A lot.",
                        "Response": "...So a lot of people need you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Too many. Don't add to it.",
                        "Response": "...I'm not a ping.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is Teams more important than me?",
                "Answers": [
                    {
                        "Text": "Not even close.",
                        "Response": "...I'll try to believe you.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's different.",
                        "Response": "...That's what people say.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Right now, yes.",
                        "Response": "...So that's where I stand.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Teams. I know. Work first.",
            "...Teams gets your time. I'll get what's left.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who do you message on Teams?!",
                "Answers": [
                    {
                        "Text": "Only for school, I promise.",
                        "Response": "...It better stay that way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "My coworkers.",
                        "Response": "WHICH ONES?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "Leave my work out of this.",
                        "Response": "NOTHING IS LEFT OUT OF THIS.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Mute Teams. Right now.",
                "Answers": [
                    {
                        "Text": "Muted.",
                        "Response": "...Good. Now it's my turn.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I can't, it's for work.",
                        "Response": "...Then keep it SHORT.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "No.",
                        "Response": "DON'T SAY NO TO ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "Close": "now",
                    },
                ],
            },
        ],
        "Remarks": [
            "Teams. Is it WORK, or is it someone?",
            "{spent} on Teams. I've been STARING at you.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is your Teams background pretty~?",
                "Answers": [
                    {
                        "Text": "A beach. I'd take you there.",
                        "Response": "Hehe~ Just us two~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a blur.",
                        "Response": "...A blur? I'll wait for a better one.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why, so you can judge it?",
                        "Response": "...I wasn't going to judge.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you send people hearts on Teams~?",
                "Answers": [
                    {
                        "Text": "No. Those are yours.",
                        "Response": "Hehe~ Every last one~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just reactions at work.",
                        "Response": "...I'll be extra cute, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "THEY get YOUR hearts?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Teams~ I'd sit through every boring meeting just to be near you.",
            "{spent} on Teams~ You work so hard. I'm so proud of you.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Teams is where people pretend to be busy.",
            "Question": "Who on Teams do you actually like talking to?",
            "Answers": [
                {
                    "Text": "Nobody. It's just work.",
                    "Response": "Good. Keep it work.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "One or two people.",
                    "Response": "One or two. Hm.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone who makes the day better.",
                    "Response": "Better than I do?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Teams shows when you're away.",
            "Question": "Do you ever set yourself to away just to hide?",
            "Answers": [
                {
                    "Text": "Sometimes, when I'm tired.",
                    "Response": "Tired. I understand.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "All the time. From you, too.",
                    "Response": "From me? That doesn't work.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I'm not the hiding type.",
                    "Response": "Good. You can't hide from me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Teams chats are so formal~",
            "Question": "Who do you joke around with on Teams~?",
            "Answers": [
                {
                    "Text": "Nobody. I'm all business.",
                    "Response": "Hehe~ All business~ Serious~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "One person in my class.",
                    "Response": "One~? Just one~? Okay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone who makes me laugh a lot.",
                    "Response": "A LOT?! More than me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Teams meetings can be so long~",
            "Question": "What do you do when you stop listening~?",
            "Answers": [
                {
                    "Text": "Doodle, mostly.",
                    "Response": "Doodle~? Draw me sometime~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Message someone cute.",
                    "Response": "CUTE?! During the meeting?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Think about you.",
                    "Response": "Hehe~ Good~ Keep doing it~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You work so hard on Teams~",
            "Question": "Do you ever take a break just to think about me~?",
            "Answers": [
                {
                    "Text": "Every break.",
                    "Response": "Hehe~ Every one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "When I remember.",
                    "Response": "Remember more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. I'm working.",
                    "Response": "Not EVEN once?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I see your Teams status change~",
            "Question": "Do you ever set it to busy so you can be with me~?",
            "Answers": [
                {
                    "Text": "Maybe once.",
                    "Response": "Once~? Do it again~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That's exactly why.",
                    "Response": "Hehe~ Busy with me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. I'm actually busy.",
                    "Response": "ACTUALLY busy?! Too busy for me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Teams pings you all day.",
            "Question": "...Do you jump for them faster than you jump for me?",
            "Answers": [
                {
                    "Text": "No. You come first.",
                    "Response": "...Okay. I'll believe it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I have to answer them.",
                    "Response": "...You have to. I know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. They matter more.",
                    "Response": "...They're just pings.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You're different on Teams.",
            "Question": "...Do they get a nicer version of you than I do?",
            "Answers": [
                {
                    "Text": "Just a more careful one.",
                    "Response": "...Careful. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. They deserve it.",
                    "Response": "...And I don't deserve it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. You get the best one.",
                    "Response": "...Then show me more of it.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Teams again.",
            "Question": "Who on Teams messaged you that you answered SO fast?!",
            "Answers": [
                {
                    "Text": "Nobody. Just work stuff.",
                    "Response": "...Work. Keep it that boring.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My teacher.",
                    "Response": "...Teachers are fine. Barely.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone I like answering.",
                    "Response": "LIKE ANSWERING?! WHO?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Teams wants something from you every hour.",
            "Question": "What does everyone on Teams want from you?!",
            "Answers": [
                {
                    "Text": "Nothing important.",
                    "Response": "...Then ignore them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a deadline.",
                    "Response": "...Deadlines. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "My attention.",
                    "Response": "THAT'S MINE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
