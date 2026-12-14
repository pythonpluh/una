# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "On your next Zoom call, can I stand where they can see me?",
                "Answers": [
                    {
                        "Text": "I hope so.",
                        "Response": "You wanna show me off~?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "My camera's off.",
                        "Response": "...But I practised my smile.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd be embarrassed.",
                        "Response": "...To be seen with me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What do you look at during Zoom calls?",
                "Answers": [
                    {
                        "Text": "I think about you.",
                        "Response": "Even with your camera on~?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The clock.",
                        "Response": "...I watch it too, waiting for you.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Everyone else's faces.",
                        "Response": "...And who's the prettiest?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Zoom is open. Is somebody else looking at your face today?",
            "I sat through all {spent} of Zoom with you.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What should your Zoom background be?",
                "Answers": [
                    {
                        "Text": "A picture of you.",
                        "Response": "Hehe~ Everyone would ask who I am!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Something plain.",
                        "Response": "...Boooring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Anything but you.",
                        "Response": "What's wrong with my face?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever turn your camera off and make faces on Zoom?",
                "Answers": [
                    {
                        "Text": "Only at you.",
                        "Response": "Hehe~ I'm making one back right now~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Never. I'm serious.",
                        "Response": "...So serious. Smile a little!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's childish.",
                        "Response": "Are you calling me a child?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Zoom~ Do you wave at the end? I'd wave back!",
            "{spent} on Zoom! You must be so tired~ Come rest with me!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you look at everyone's faces on Zoom?",
                "Answers": [
                    {
                        "Text": "Only thinking of yours.",
                        "Response": "...I'd like a little box there too.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only the speaker.",
                        "Response": "...I'd never get to speak.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, some are cute.",
                        "Response": "...I knew someone would be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you leave a Zoom call early, for me?",
                "Answers": [
                    {
                        "Text": "I'd leave right away.",
                        "Response": "...Even if it was important?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "If it was boring.",
                        "Response": "...So I'm better than boring.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No, it's important.",
                        "Response": "...And I'm not.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Zoom. They all get a little square of you.",
            "...{spent} on Zoom. I didn't get a single word.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's on your Zoom calls?!",
                "Answers": [
                    {
                        "Text": "Just my class.",
                        "Response": "...Learn fast, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Coworkers. Boring ones.",
                        "Response": "...Keep them boring.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It doesn't matter to you.",
                        "Response": "EVERYTHING ABOUT YOU MATTERS TO ME!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "People I like.",
                        "Response": "YOU DON'T LIKE PEOPLE. YOU LIKE ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Turn your Zoom camera on. I want to see your face.",
                "Answers": [
                    {
                        "Text": "Okay. Here.",
                        "Response": "...Smile for me, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I don't have a camera.",
                        "Response": "...Then I'll keep imagining.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "No.",
                        "Response": "WHAT ARE YOU HIDING?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Zoom. Who are you showing your face to?",
            "{spent} on Zoom. And not one second for me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Whose video do you pin on Zoom~?",
                "Answers": [
                    {
                        "Text": "Nobody's. I'd rather look at you.",
                        "Response": "Then I'll never look away~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Whoever's talking.",
                        "Response": "...Then talk to me after~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone cute.",
                        "Response": "Someone CUTE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you dress up for your Zoom calls~?",
                "Answers": [
                    {
                        "Text": "My best outfit.",
                        "Response": "For who~? Hehe, I hope it's me~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a hoodie.",
                        "Response": "...A hoodie is cute too, I guess.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Only when she's on the call.",
                        "Response": "SHE?! Who's SHE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Zoom~ I'd watch you in that little box all day.",
            "{spent} on Zoom~ Want me to keep you company on the next one?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Zoom calls are full of faces.",
            "Question": "Is there one you look at more than the others?",
            "Answers": [
                {
                    "Text": "No. They all look tired.",
                    "Response": "Good. Let them look tired.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Whoever's talking, I guess.",
                    "Response": "Whoever's talking. Fair.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "One. I can't help it.",
                    "Response": "Can't help it? Try.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Nobody really listens on Zoom.",
            "Question": "What are you actually thinking about during those calls?",
            "Answers": [
                {
                    "Text": "When it'll be over.",
                    "Response": "Same as me, then.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone on the call.",
                    "Response": "Someone on the call? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Mostly you.",
                    "Response": "Then I'm doing my job.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Zoom has so many people you never see in person~",
            "Question": "Who on your Zoom calls would you actually be friends with~?",
            "Answers": [
                {
                    "Text": "Nobody. They're all so serious.",
                    "Response": "Hehe~ Serious people~ Boring~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe one person.",
                    "Response": "One~? Which one~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The cute one, for sure.",
                    "Response": "The CUTE one?! There's a cute one?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Zoom calls go on forever~",
            "Question": "What's the longest Zoom call you've ever survived~?",
            "Answers": [
                {
                    "Text": "Like three hours once.",
                    "Response": "Three hours~? Poor you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A whole night with my friends.",
                    "Response": "A whole NIGHT?! On Zoom?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Too long. I missed you.",
                    "Response": "Hehe~ I missed you too~",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Zoom calls are so boring~ Good thing I'm here~",
            "Question": "Do you sneak looks at me during Zoom calls~?",
            "Answers": [
                {
                    "Text": "Every chance I get.",
                    "Response": "Hehe~ I look back~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Only when it's boring.",
                    "Response": "So always~? Hehe~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. I'm busy.",
                    "Response": "BUSY?! I'm right HERE!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Zoom ends and you're all mine again~",
            "Question": "Do you count down the minutes until it's over~?",
            "Answers": [
                {
                    "Text": "Only on the long ones.",
                    "Response": "Only the long ones~? I count every time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Every single one.",
                    "Response": "Hehe~ Me too~ Every one~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. I like Zoom.",
                    "Response": "You LIKE it?! More than me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People on Zoom get the polite version of you.",
            "Question": "...Which version do I get?",
            "Answers": [
                {
                    "Text": "The real one.",
                    "Response": "...Okay. I like the real one.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "The tired one, probably.",
                    "Response": "...I'll take tired.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "The annoyed one.",
                    "Response": "...Because of me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Zoom calls end with everyone leaving at once.",
            "Question": "...Do you ever feel lonely right after?",
            "Answers": [
                {
                    "Text": "A little, yeah.",
                    "Response": "...I know that quiet.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. It's a relief.",
                    "Response": "...You like being alone more than you like me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Not when you show up.",
                    "Response": "...Then I'll show up after.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Zoom keeps you there for hours.",
            "Question": "Who's so important on that call that I have to WAIT?!",
            "Answers": [
                {
                    "Text": "Nobody. It's just school.",
                    "Response": "...Then finish fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "The teacher, I guess.",
                    "Response": "...Fine. Them I'll allow.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone I like talking to.",
                    "Response": "LIKE TALKING TO?! WHO?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Zoom has a chat on the side.",
            "Question": "Who are you messaging in there while they talk?!",
            "Answers": [
                {
                    "Text": "Nobody. I'm paying attention.",
                    "Response": "...Pay attention to me next.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just saying hi to a friend.",
                    "Response": "...Hi. That's all.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone. It's private.",
                    "Response": "PRIVATE?! IN A ZOOM CHAT?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
