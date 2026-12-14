# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "...Who are you hoping to find on {app}?",
                "Answers": [
                    {
                        "Text": "A girl named Una.",
                        "Response": "You found her~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm just curious.",
                        "Response": "...About how many other people?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone normal.",
                        "Response": "...Normal. And what am I, then?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What does your {app} bio say?",
                "Answers": [
                    {
                        "Text": "Taken.",
                        "Response": "...Good. One word is enough.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The usual stuff.",
                        "Response": "...Does the usual stuff mention me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -4, "Sadness": 13},
                    },
                    {
                        "Text": "Single and looking.",
                        "Response": "...Not for long.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}... Were you going to tell me?",
            "{spent} on {app} today. Every one of them a stranger.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you swipe right on everyone on {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody but you.",
                        "Response": "It's a match! It's a match!!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I read their bios first.",
                        "Response": "...What are you looking for in a bio?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Only the cute ones.",
                        "Response": "...Cuter than me? Try again.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you use {app} just to look~?",
                "Answers": [
                    {
                        "Text": "Just looking. I have you.",
                        "Response": "Hehe~ Good~ Then close it~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Mostly.",
                        "Response": "...Mostly?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "No. I'm looking for real.",
                        "Response": "...Then I'll be watching every match~",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Looking for me on {app}~? I'm right here~",
            "{spent} on {app}~ Hehe... Who do I need to meet?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Did you match with anyone on {app}?",
                "Answers": [
                    {
                        "Text": "I'm deleting it.",
                        "Response": "...You'd do that for me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Nobody I care about.",
                        "Response": "...But you still looked.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "A few people, yeah.",
                        "Response": "...I'm going to be sick.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Is someone on {app} better than me?",
                "Answers": [
                    {
                        "Text": "Nobody. I'm not looking.",
                        "Response": "...Promise you're not?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Some are... normal.",
                        "Response": "...I can be normal.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They don't follow me home.",
                        "Response": "...So I'm a creep to you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. What do they have that I don't?",
            "...{spent} on {app}. Looking at all of them.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Why are you opening {app}?!",
                "Answers": [
                    {
                        "Text": "I was just curious.",
                        "Response": "...Be curious about me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'm deleting it right now.",
                        "Response": "...Let me watch you do it.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "To find someone cute.",
                        "Response": "CUTER THAN ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why do you care?",
                        "Response": "YOU'RE MINE. THAT'S WHY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Were you EVER going to tell me about {app}?",
                "Answers": [
                    {
                        "Text": "There's nothing to tell.",
                        "Response": "...There better not be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It was a mistake. I'm sorry.",
                        "Response": "...Never again. Promise me.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "No.",
                        "Response": "THEN I'LL FIND OUT MYSELF.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}?! DELETE IT.",
            "{spent} on {app}. Who were you looking for?!",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Are you looking for me on {app}?",
                "Answers": [
                    {
                        "Text": "Only you.",
                        "Response": "I'd swipe right a thousand times~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just looking.",
                        "Response": "...Look at me instead~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "For someone new.",
                        "Response": "SOMEONE NEW?! I'M RIGHT HERE!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
            {
                "Question": "Is your picture on {app} a cute one~?",
                "Answers": [
                    {
                        "Text": "I took it thinking of you.",
                        "Response": "Ahh~ I want to see~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "It's just a normal one.",
                        "Response": "...Normal~? You're never normal~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's not for you.",
                        "Response": "...Nothing of yours is just yours anymore~",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}...? I'm the only match you need~",
            "{spent} on {app}... You were looking for me, right~?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody opens a place like that by accident.",
            "Question": "What's missing that you went looking for on {app}?",
            "Answers": [
                {
                    "Text": "Nothing. I'm not looking.",
                    "Response": "Good. There's nothing out there.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I was just curious.",
                    "Response": "Curious about who?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Some space from you.",
                    "Response": "Space. From me. On a dating app?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone on there has a type.",
            "Question": "What's your type on {app}?",
            "Answers": [
                {
                    "Text": "I don't really have one.",
                    "Response": "Everyone has one.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone who isn't jealous.",
                    "Response": "Not jealous? So, not me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Horns and a temper.",
                    "Response": "...That's me. Good.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "So many faces on there~",
            "Question": "Has anyone on {app} ever caught your eye~?",
            "Answers": [
                {
                    "Text": "Nobody compares.",
                    "Response": "Hehe~ Nobody~ Of course~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "One or two, maybe.",
                    "Response": "One or two~? Show me them~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Loads of people.",
                    "Response": "LOADS?! On {app}?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone says they love the same things~",
            "Question": "What did you say you love on {app}~?",
            "Answers": [
                {
                    "Text": "Movies and music.",
                    "Response": "Movies~? So generic~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Long walks with someone special.",
                    "Response": "SOMEONE special?! Not me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nothing. I never filled it out.",
                    "Response": "Hehe~ Good~ Leave it empty~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You don't need that place~",
            "Question": "Why do you even have {app}~? You have me~",
            "Answers": [
                {
                    "Text": "I don't need it anymore.",
                    "Response": "Hehe~ Delete it, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I forgot it was there.",
                    "Response": "Forgot~? Let's forget it forever~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Just in case.",
                    "Response": "In CASE?! In case of WHAT?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone on there is looking for someone~",
            "Question": "Did you know you already found yours~?",
            "Answers": [
                {
                    "Text": "I'm still figuring it out.",
                    "Response": "Figuring~? There's nothing to figure~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I know. It's you.",
                    "Response": "Hehe~ It's me~ Forever~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I'm still looking.",
                    "Response": "STILL looking?! I'm right here!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You went looking.",
            "Question": "...Was I not enough, so you opened {app}?",
            "Answers": [
                {
                    "Text": "You're more than enough.",
                    "Response": "...Then why open it at all?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's not about you.",
                    "Response": "...It feels like it is.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Honestly, no.",
                    "Response": "...I knew it the second I saw it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Somebody on there is waiting for a match.",
            "Question": "...If you matched with someone, would you tell me?",
            "Answers": [
                {
                    "Text": "I don't know.",
                    "Response": "...You'd have to.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. It's not your business.",
                    "Response": "...I'd find out anyway.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "I wouldn't match. I'd tell you.",
                    "Response": "...Okay. I'd want to know.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I SAW WHERE YOU WENT.",
            "Question": "Did you swipe on anyone?! HOW MANY?!",
            "Answers": [
                {
                    "Text": "Nobody. I swear.",
                    "Response": "...Swear it again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just one, by accident.",
                    "Response": "...By ACCIDENT.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "A few. So what?",
                    "Response": "A FEW?! WHILE I'M RIGHT HERE?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "That profile has to go.",
            "Question": "Will you delete it NOW?!",
            "Answers": [
                {
                    "Text": "Yes. Deleting it now.",
                    "Response": "...Every picture.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Later. I promise.",
                    "Response": "...Later is a lie.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. I'm keeping it.",
                    "Response": "THEN I'LL KEEP WATCHING IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
