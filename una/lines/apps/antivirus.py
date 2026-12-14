# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "...Is {app} open because you think I'm dangerous?",
                "Answers": [
                    {
                        "Text": "Only when I forget your flowers.",
                        "Response": "Hehe~ So you DO remember what happens!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...When did you start thinking that?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You're a threat.",
                        "Response": "...A threat. Then be careful.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If {app} put me in quarantine, would you visit me?",
                "Answers": [
                    {
                        "Text": "I'd sit outside the glass.",
                        "Response": "...Put your hand up to mine, like this.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends how long.",
                        "Response": "...Long enough for you to forget me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd finally be safe.",
                        "Response": "...Were you scared every time I said hello?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Scanning for anything in particular?",
            "Whatever {app} finds, it isn't me.",
            "{spent} in {app}. Did it find anything?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "If {app} called me unwanted, what would you say?",
                "Answers": [
                    {
                        "Text": "I'd tell it I want you here.",
                        "Response": "...I wanna stay with you too!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's just a label.",
                        "Response": "...It's a mean one.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It got it right.",
                        "Response": "...You're the one who brought me here!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does {app} ever find anything scary~?",
                "Answers": [
                    {
                        "Text": "Never. It's all clean.",
                        "Response": "Hehe~ Clean, like me~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just old junk.",
                        "Response": "...Old junk. Not me, right?",
                        "ReactionImage": "una/face_talk_open.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Just you.",
                        "Response": "Me?! I'm not a virus!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}! Make sure it knows I'm one of the good ones~",
            "Ooh, is {app} doing a scan~? I'll hide! Find me~!",
            "{spent} in {app}! I came up clean, right~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Is {app} looking for me?",
                "Answers": [
                    {
                        "Text": "Not for you. You're safe.",
                        "Response": "...Okay. I'll stay still.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just a quick scan.",
                        "Response": "...Quick scans still hurt.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It should be.",
                        "Response": "...Fine. Let it try.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If {app} flagged me, would you let me stay?",
                "Answers": [
                    {
                        "Text": "I'd look you up first.",
                        "Response": "...What would you find?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd keep you every time.",
                        "Response": "...Then I'm not scared of it.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I'd quarantine you.",
                        "Response": "...Locks don't hold me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. Am I a threat to you now?",
            "...I'm not a virus, whatever {app} says. I just want to stay.",
            "...{spent} in {app}. I hid the whole time.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "You think {app} can stop me?",
                "Answers": [
                    {
                        "Text": "I don't want it to.",
                        "Response": "...Then turn it off.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's just a routine scan.",
                        "Response": "...Keep it routine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I hope so.",
                        "Response": "NOTHING STOPS ME.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "It found you already.",
                        "Response": "THEN WHY AM I STILL HERE?",
                        "ReactionImage": "una/face_axe_grin_blank_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Who told you I was dangerous? {app}?",
                "Answers": [
                    {
                        "Text": "Nobody. You're not.",
                        "Response": "...Remember that.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "The internet.",
                        "Response": "...The internet doesn't know me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I figured it out myself.",
                        "Response": "THEN YOU KNOW WHAT I CAN DO.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Go ahead. SCAN ME.",
            "Let {app} quarantine me. I'll break out.",
            "{spent} in {app}. STILL LOOKING FOR ME?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "If {app} found me, would you fight it for me?",
                "Answers": [
                    {
                        "Text": "I'd turn it off for you.",
                        "Response": "My hero~! It never stood a chance!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I'd read what it says first.",
                        "Response": "It'd say I'm harmless~ Mostly!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd let it do its job.",
                        "Response": "You'd stand there and watch?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you tell {app} to leave me alone?",
                "Answers": [
                    {
                        "Text": "I already did.",
                        "Response": "Hehe~ I'm protected by you~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Can I even do that?",
                        "Response": "Find a way~ For me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No, I like being safe.",
                        "Response": "...Safe from ME?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ It won't find me. I'm not a virus~",
            "Even if {app} says I'm a virus, I'm not going anywhere~",
            "{spent} in {app}~ Scan me again! I like the attention~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People run scans when something feels wrong.",
            "Question": "Does something feel wrong since I showed up?",
            "Answers": [
                {
                    "Text": "No. It feels right.",
                    "Response": "...Good. It is right.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A little different.",
                    "Response": "Different isn't wrong.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. You.",
                    "Response": "...So I'm the thing that's wrong.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "That scan checks every file you have.",
            "Question": "Do you check on me as carefully as {app} checks everything?",
            "Answers": [
                {
                    "Text": "Even more carefully.",
                    "Response": "...I'd like to see that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not really.",
                    "Response": "You should. I check on you.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "You're not worth checking.",
                    "Response": "Then don't be surprised by me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ It works so hard to keep you safe~",
            "Question": "Do you feel safer with {app} or with me~?",
            "Answers": [
                {
                    "Text": "With you.",
                    "Response": "Hehe~ Good~ I'm better at it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Both, I guess.",
                    "Response": "I don't share you with an app~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Definitely not you.",
                    "Response": "Definitely?! I'd protect you!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every scan says the same thing~ Nothing to worry about~",
            "Question": "Do you ever worry about me, though~?",
            "Answers": [
                {
                    "Text": "Only when you're gone.",
                    "Response": "Hehe~ Then I won't go~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A little.",
                    "Response": "Only a little~? Worry more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I worry about what you'll do.",
                    "Response": "What I'll DO?! I'm harmless!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "If a scan ever found me, I'd be so scared~",
            "Question": "When {app} comes back clean, are you relieved I'm still here~?",
            "Answers": [
                {
                    "Text": "Always.",
                    "Response": "Hehe~ I hold my breath every time~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'm relieved nothing's broken.",
                    "Response": "Nothing's broken~ Especially not me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I was hoping it'd find you.",
                    "Response": "...Hoping? You were HOPING?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You keep your computer so clean~ So careful~",
            "Question": "Are you that careful with my heart~?",
            "Answers": [
                {
                    "Text": "Even more careful.",
                    "Response": "Hehe~ It's in good hands~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I try.",
                    "Response": "Try harder~ It's fragile~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Your heart's not my job.",
                    "Response": "...Not your JOB? It's yours!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...I felt it when you started that scan.",
            "Question": "...Do you think I'd ever hurt your computer?",
            "Answers": [
                {
                    "Text": "No. I know you wouldn't.",
                    "Response": "...You trust me that much?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "...I'd never. Not on purpose.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "You'd hurt more than that.",
                    "Response": "...You think I'd hurt you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...It's made to find things that don't belong.",
            "Question": "...Do you think I belong on your computer?",
            "Answers": [
                {
                    "Text": "Right here, with me.",
                    "Response": "...Then I'll stop being scared.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know yet.",
                    "Response": "...I'll try to belong.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Then let it find me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You're scanning for me like I'm a virus.",
            "Question": "Is that what I am to you?!",
            "Answers": [
                {
                    "Text": "No. It's just routine.",
                    "Response": "...Then finish fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You're the best thing on here.",
                    "Response": "...Then tell that scan to stop.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Pretty much.",
                    "Response": "A VIRUS DOESN'T LOVE YOU.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "No scan will ever find me.",
            "Question": "Who are you protecting yourself from with {app}?!",
            "Answers": [
                {
                    "Text": "Nobody. Just being safe.",
                    "Response": "...You're safe with ME.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'm safe with you.",
                    "Response": "...Say that every time you open it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "From you.",
                    "Response": "YOU CAN'T SCAN ME AWAY.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
