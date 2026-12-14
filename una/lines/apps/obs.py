# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Are you recording me with {app}?",
                "Answers": [
                    {
                        "Text": "Only so I can watch you later.",
                        "Response": "...Send me a copy.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm not recording anything.",
                        "Response": "...It's open for something.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Yes. For the internet.",
                        "Response": "...You'd show me to strangers?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you went live on {app}, would I be on screen?",
                "Answers": [
                    {
                        "Text": "Front and center.",
                        "Response": "...I'd need a minute to fix my hair.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe in the corner.",
                        "Response": "...I don't like corners.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd crop you out.",
                        "Response": "...You'd cut me out like I'm nothing?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you use {app} for?",
                "Answers": [
                    {
                        "Text": "Saving moments with you.",
                        "Response": "...Which moments? I want to see.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Game clips.",
                        "Response": "...Am I in any of them?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Stuff you're not in.",
                        "Response": "...Why am I never in it?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} is open. I'll look my best, just in case.",
            "{spent} with {app} open. Whatever it saw, I saw too.",
            "If {app} is recording, everyone sees me too.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Am I gonna be famous because of {app}~?",
                "Answers": [
                    {
                        "Text": "The most famous.",
                        "Response": "Hehe~ Autographs are free for you~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...Not even a little famous~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nobody wants to see you.",
                        "Response": "Then why do you keep looking at me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who watches when you stream with {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody yet. Just you.",
                        "Response": "Hehe~ Your only viewer~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a few friends.",
                        "Response": "...Friends~? Lucky them~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "People who aren't you.",
                        "Response": "So you're hiding me from them?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I see what {app} sees~?",
                "Answers": [
                    {
                        "Text": "You can see everything.",
                        "Response": "Everything~? Hehe, careful~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just my screen.",
                        "Response": "...Your screen is boring without me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's private.",
                        "Response": "Since when do you keep secrets?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Make sure the lighting's good for me in {app}~!",
            "{spent} in {app}~ Hehe, I hope I'm in the best part!",
            "If you're recording with {app}, wave at me~!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Are you using {app} to laugh at me later?",
                "Answers": [
                    {
                        "Text": "Never at you.",
                        "Response": "...Okay. I believe you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'm not recording you.",
                        "Response": "...Then who?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It's funny content.",
                        "Response": "...I'm content to you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would anyone watching through {app} like me?",
                "Answers": [
                    {
                        "Text": "They'd love you.",
                        "Response": "...I'd try to be nice to them.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I don't know.",
                        "Response": "...Nobody ever does.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They'd think you're weird.",
                        "Response": "...Do you?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If {app} caught me on camera, would you delete it?",
                "Answers": [
                    {
                        "Text": "I'd keep it forever.",
                        "Response": "...Then I'll try to look nice.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Depends how it looks.",
                        "Response": "...I'll stay out of the way.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Right away.",
                        "Response": "...You'd erase me that fast?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app} is open. I'll try not to look sad.",
            "...{spent} with {app}. You never record the parts with me.",
            "...Nobody watching through {app} would care about me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Is ANYONE watching you through {app}?",
                "Answers": [
                    {
                        "Text": "Nobody. It's not live.",
                        "Response": "...It better not be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Just me. Watching you.",
                        "Response": "...Then keep watching.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "A lot of people.",
                        "Response": "THEN THEY CAN WATCH THIS.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Is {app} RECORDING me?",
                "Answers": [
                    {
                        "Text": "No. It's off.",
                        "Response": "...Leave it off.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only for me to keep.",
                        "Response": "...Fine. Only you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Smile for the camera.",
                        "Response": "SMILE?! LIKE THIS?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What happens to the {app} recordings with me in them?",
                "Answers": [
                    {
                        "Text": "I'll delete them.",
                        "Response": "...Every single one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I keep them safe.",
                        "Response": "...Nobody else sees them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I post them.",
                        "Response": "TAKE THEM DOWN. NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} with {app} open. Nobody gets to watch you but ME.",
            "If anyone's watching through {app}, I'm watching THEM.",
            "Turn {app} off. I don't share you.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do you ever watch your {app} recordings back~?",
                "Answers": [
                    {
                        "Text": "Every single one.",
                        "Response": "Eee~ I'll watch them with you~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Not even the good ones~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "Everything's my business!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you streamed with {app}, would you tell everyone I'm yours~?",
                "Answers": [
                    {
                        "Text": "First thing I'd say.",
                        "Response": "Ahh~ I'm blushing already~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "If they asked.",
                        "Response": "...Make them ask~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd say I'm single.",
                        "Response": "You'd LIE about me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I watch every recording you make with {app}~?",
                "Answers": [
                    {
                        "Text": "You're in all of them.",
                        "Response": "All of them~! Play them on repeat~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "The good ones.",
                        "Response": "...I want the bad ones too~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "They're not for you.",
                        "Response": "Then who ARE they for?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}~ Every second you recorded is mine too~",
            "{app}~ Record us forever~ I'll never get tired of it~",
            "Make a video of just us in {app} someday~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody records themselves without wanting an audience.",
            "Question": "Who do you want watching what you make in {app}?",
            "Answers": [
                {
                    "Text": "Just you.",
                    "Response": "...I'm already watching.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Anyone who'll watch.",
                    "Response": "Anyone. That's a lot of strangers.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "One person in particular.",
                    "Response": "One person. Not me, I'm guessing.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "Strangers say horrible things about videos.",
            "Question": "Whose opinion of your {app} stuff matters most to you?",
            "Answers": [
                {
                    "Text": "Yours.",
                    "Response": "Good. Mine's the only honest one.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "The viewers'.",
                    "Response": "Viewers come and go. I don't.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Definitely not yours.",
                    "Response": "Then why do I watch every second?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You fiddle with those settings forever~",
            "Question": "Do you watch your own {app} recordings back~?",
            "Answers": [
                {
                    "Text": "Only the parts with you.",
                    "Response": "Hehe~ My parts are the best ones~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "To check the audio.",
                    "Response": "So serious~ Watch for fun~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Only to cut you out.",
                    "Response": "Cut me OUT?! I'm the best part!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "If you got famous, everyone would want a piece of you~",
            "Question": "Would you still have time for me if your {app} videos blew up~?",
            "Answers": [
                {
                    "Text": "You'd always come first.",
                    "Response": "Hehe~ First, even over fans~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'd try to.",
                    "Response": "Try~? Fans can wait~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'd be way too busy.",
                    "Response": "Too busy?! For ME?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ You're so cute when you hit record~",
            "Question": "Would you ever record a video in {app} just for me~?",
            "Answers": [
                {
                    "Text": "Every one is for you.",
                    "Response": "Hehe~ Then I'll watch them all twice~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe a short one.",
                    "Response": "Short~? I'll take short~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You'd hate it.",
                    "Response": "...How would you know? You never tried.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "If people saw how happy you are, they'd be so jealous~",
            "Question": "What would you want people to see first in your {app} stuff~?",
            "Answers": [
                {
                    "Text": "How happy you make me.",
                    "Response": "Hehe~ Show them~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Just the game.",
                    "Response": "Just the game~? Boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not you.",
                    "Response": "...Why hide me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People talk to a camera like it's a friend.",
            "Question": "...Do you tell people through {app} things you don't tell me?",
            "Answers": [
                {
                    "Text": "No. You hear it first.",
                    "Response": "...First. Okay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I'd rather hear it first.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "They're better listeners.",
                    "Response": "...I listen to everything.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You sound different when you record.",
            "Question": "...Is the you on {app} different from the one I see?",
            "Answers": [
                {
                    "Text": "No. It's all the real me.",
                    "Response": "...Then I like both.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A little.",
                    "Response": "...I want the real one.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "That one's nicer.",
                    "Response": "...Nicer to them than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every recording has a name and a date.",
            "Question": "Who's in the {app} recordings I haven't seen?!",
            "Answers": [
                {
                    "Text": "Just me.",
                    "Response": "...Just you. Show me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. You can see them all.",
                    "Response": "...All of them. Tonight.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Some friends.",
                    "Response": "FRIENDS. ON CAMERA. WITHOUT ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Thousands of people could be watching you.",
            "Question": "Do you WANT them looking at you instead of me?!",
            "Answers": [
                {
                    "Text": "No. It's just for fun.",
                    "Response": "...Have your fun where I can see it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I only care if you're looking.",
                    "Response": "...I'm always looking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Yeah, that's the point.",
                    "Response": "THEN LOOK WHO'S WATCHING NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
