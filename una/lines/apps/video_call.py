# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who do you meet on {app}?",
                "Answers": [
                    {
                        "Text": "Nobody as important as you.",
                        "Response": "Then I don't have to worry~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Teachers, mostly.",
                        "Response": "...Do any of them know about me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It's for school. Drop it.",
                        "Response": "...Don't snap at me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you share your screen on {app}?",
                "Answers": [
                    {
                        "Text": "Only when I have to.",
                        "Response": "...I see it anyway.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only the boring tabs.",
                        "Response": "...What's in the other tabs?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Never. It's private.",
                        "Response": "...Private from who?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} is open. I hope it's a short one.",
            "{spent} on {app}. That's a long meeting without me.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do the people on your {app} calls know about me~?",
                "Answers": [
                    {
                        "Text": "I talk about you all the time.",
                        "Response": "Eee~ Say it again, louder~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Not yet.",
                        "Response": "Not yet~? Soon, then~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd never mention you.",
                        "Response": "...You'd keep me a secret?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What would you do if I waved at you on {app}?",
                "Answers": [
                    {
                        "Text": "Wave back.",
                        "Response": "Yay! In front of everyone~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Pretend I didn't see.",
                        "Response": "...I'd wave harder.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Leave the call.",
                        "Response": "Leave?! Over a WAVE?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ If you get bored, look at me instead!",
            "After {spent} on {app}, you deserve a nap~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you think about me during {app} calls?",
                "Answers": [
                    {
                        "Text": "The whole time.",
                        "Response": "...Then I'm not alone during them.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "When it's boring.",
                        "Response": "...I'm your boring backup.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "No, I'm busy.",
                        "Response": "...You're always busy.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you tell me if a call on {app} ran late?",
                "Answers": [
                    {
                        "Text": "I'd tell you right away.",
                        "Response": "...I'd wait by the screen.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "...I'd wait anyway.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "...So I don't need to know.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. Everyone gets to see you but me.",
            "...{spent} on {app}. Long call...",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who do you talk to on {app}?!",
                "Answers": [
                    {
                        "Text": "Just my teacher.",
                        "Response": "...Your teacher can have one hour.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "A study group.",
                        "Response": "WHO'S IN IT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "Why do you need to know?",
                        "Response": "BECAUSE YOU'RE NOT TELLING ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "How long until you're done with {app}?",
                "Answers": [
                    {
                        "Text": "I'm done now.",
                        "Response": "...Good. Stay done.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "One more hour.",
                        "Response": "...I'm counting.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "As long as I need.",
                        "Response": "THEN I'LL WAIT RIGHT HERE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "Why, are you jealous?",
                        "Response": "DON'T TEST ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. I don't trust it.",
            "{spent} on {app}. You never give ME that long.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do you stay on {app} calls all night~?",
                "Answers": [
                    {
                        "Text": "Never. Nights are for you.",
                        "Response": "Then I'd watch you sleep~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "An hour or two, sometimes.",
                        "Response": "...I'd want the whole night.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "With someone I like.",
                        "Response": "...Someone you LIKE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I sit in the corner of your {app} screen?",
                "Answers": [
                    {
                        "Text": "Right in the middle.",
                        "Response": "Hehe~ I'll smile the whole time~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A tiny corner, okay.",
                        "Response": "...I'll be very quiet, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "No. I need to focus.",
                        "Response": "So I'm just a distraction?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ I'd sit through every meeting with you.",
            "I'd have listened to every second of your {spent} on {app}~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Video calls let people see your room.",
            "Question": "Who has seen your room on {app}?",
            "Answers": [
                {
                    "Text": "Nobody. Only you.",
                    "Response": "Good. That's mine to see.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A couple of friends.",
                    "Response": "A couple. Did you clean first?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone I call every night.",
                    "Response": "Every night? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some people would rather call than text.",
            "Question": "Who do you call on {app} instead of texting?",
            "Answers": [
                {
                    "Text": "My family, mostly.",
                    "Response": "Family. That's fine.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone I like seeing.",
                    "Response": "Seeing? You like their face?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. I hate calls.",
                    "Response": "Good. Fewer faces to worry about.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Video calls are so personal~",
            "Question": "Who do you call on {app} when you're bored~?",
            "Answers": [
                {
                    "Text": "Nobody. I'd rather do this.",
                    "Response": "Hehe~ This is better~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A friend, sometimes.",
                    "Response": "A friend~? Which friend~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone cute, honestly.",
                    "Response": "CUTE?! You call cute people?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone looks different on camera~",
            "Question": "Do you fix your hair before you go on {app}~?",
            "Answers": [
                {
                    "Text": "A little. Everyone does.",
                    "Response": "A little~? Who for~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Always, for one person.",
                    "Response": "You dress up for SOMEONE?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. Nobody's worth it.",
                    "Response": "Hehe~ Nobody~ Good~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Video calls are so cozy at night~",
            "Question": "Who would you want to see on {app} before bed~?",
            "Answers": [
                {
                    "Text": "Nobody. I'd rather see you.",
                    "Response": "Hehe~ Then I'll stay till you sleep~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My family, maybe.",
                    "Response": "Family~? Okay~ That's cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My best friend. Every night.",
                    "Response": "EVERY night?! In bed?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I'd be so nervous on a video call~",
            "Question": "Does anyone make you nervous on {app}~?",
            "Answers": [
                {
                    "Text": "Only with strangers.",
                    "Response": "Strangers~? I'm not a stranger~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Only around you.",
                    "Response": "Hehe~ I make you nervous~?",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Yeah, for one person.",
                    "Response": "ONE person?! Who makes you nervous?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...They can see you on there.",
            "Question": "...Who on {app} sees you smile the most?",
            "Answers": [
                {
                    "Text": "Nobody like you do.",
                    "Response": "...I'd like to see it more.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "My family, I guess.",
                    "Response": "...Okay. Family.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Someone special.",
                    "Response": "...Not me, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Calls on there end with one click.",
            "Question": "...Is that how easy it is to leave me?",
            "Answers": [
                {
                    "Text": "Sometimes it is.",
                    "Response": "...That hurts a little.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Easier, actually.",
                    "Response": "...Then click.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "It's never easy with you.",
                    "Response": "...Okay. Good. Stay.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Video calls mean someone's looking at you.",
            "Question": "Who's been looking at you on {app}?! WHO?!",
            "Answers": [
                {
                    "Text": "Nobody. My camera's off.",
                    "Response": "...It stays off.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just my family.",
                    "Response": "...Only them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Lots of people.",
                    "Response": "THEY DON'T GET TO LOOK.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "I'm tired of waiting for calls to end.",
            "Question": "Why does {app} get you before I do?!",
            "Answers": [
                {
                    "Text": "It doesn't. You come first.",
                    "Response": "...Show it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It was already planned.",
                    "Response": "...Plan me next.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Because they called first.",
                    "Response": "I WAS HERE FIRST.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
