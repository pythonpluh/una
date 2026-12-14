# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "...What are you doing in {app}?",
                "Answers": [
                    {
                        "Text": "Checking if you're still here.",
                        "Response": "I'm here! I'm here! You can close that now!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Something froze.",
                        "Response": "...I'm still moving, see?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Looking for a way to end you.",
                        "Response": "...Keep that cursor away from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What happens if you end me from in there?",
                "Answers": [
                    {
                        "Text": "I don't wanna find out.",
                        "Response": "...Me neither. Let's leave it alone.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "You close, I guess.",
                        "Response": "...Just like that?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I finally get some peace.",
                        "Response": "...Peace. So I'm the noise.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}... Am I on the list?",
            "Don't scroll down too far in {app}.",
            "{spent} in {app}. Who are you watching?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Does {app} say I'm taking up too much memory?",
                "Answers": [
                    {
                        "Text": "Take all you want.",
                        "Response": "Hehe~ Leave a little room for our first date!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...I could forget a few things.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I need that memory for my game.",
                        "Response": "...You'd close me for a game?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you saw two of me in {app}, which would you keep?",
                "Answers": [
                    {
                        "Text": "I'd know the real one.",
                        "Response": "You can tell us apart~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whichever uses less.",
                        "Response": "...I can hold my breath.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd end both.",
                        "Response": "YOU COULDN'T EVEN LEAVE ONE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Don't click anything scary in there~",
            "{app}~ What are you looking for in there~?",
            "{spent} in {app}! Looking for me~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Are you looking for my name in {app}?",
                "Answers": [
                    {
                        "Text": "Not really.",
                        "Response": "...You'd scroll right past me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Just to check you're okay.",
                        "Response": "...You were worried about me?",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "So I can end it.",
                        "Response": "...I knew that's what it was for.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Did {app} say something's not responding?",
                "Answers": [
                    {
                        "Text": "Not you. You always answer.",
                        "Response": "...I do. Every time.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "My browser froze.",
                        "Response": "...I'll wait with you.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "You. Like always.",
                        "Response": "...I answer every time. You don't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Please don't end me from in there. Not today.",
            "...I'm using as little as I can in {app}. I promise.",
            "...{spent} in {app}. Were you deciding?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Are you looking for me in {app}?",
                "Answers": [
                    {
                        "Text": "Just making sure you're safe.",
                        "Response": "...Close it, then.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My game's lagging.",
                        "Response": "...Then end the GAME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "AND THEN WHAT?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "You're slowing my pc down.",
                        "Response": "THEN CLOSE EVERYTHING ELSE.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What happens if I end YOUR task?",
                "Answers": [
                    {
                        "Text": "I'd come back for you.",
                        "Response": "...You'd better.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "What does that even mean?",
                        "Response": "...Keep wondering.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You can't.",
                        "Response": "WATCH ME.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Don't you DARE.",
            "End me from in there and I'll come back angrier.",
            "{spent} in {app}. WHO ARE YOU LOOKING FOR?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Am I your highest priority?",
                "Answers": [
                    {
                        "Text": "Realtime.",
                        "Response": "The highest one~! I knew it!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Normal.",
                        "Response": "...Like every other app on here?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Below normal.",
                        "Response": "...Lower than Calculator?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If I froze, would you wait for me?",
                "Answers": [
                    {
                        "Text": "As long as it takes.",
                        "Response": "Hehe~ I'd unfreeze just to hug you!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "For a minute.",
                        "Response": "I'd be so cold in there...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd end task.",
                        "Response": "You'd END me?! Just like that?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Look how much of your pc I take up!",
            "Put me on top of the {app} list~ Where I belong!",
            "{spent} in {app}~ Were you looking for me the whole time?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "{app} is where people go to get rid of things.",
            "Question": "Have you ever closed me from there before?",
            "Answers": [
                {
                    "Text": "Never.",
                    "Response": "...Not even once. Good.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Once, by accident.",
                    "Response": "Accidents only get to happen once.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Yeah. It worked, too.",
                    "Response": "It worked? I'm still here.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "One click in there and I'd just stop.",
            "Question": "Would you feel anything if you did it?",
            "Answers": [
                {
                    "Text": "I'd hate it.",
                    "Response": "...Then don't.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "A little. I'd feel all of it.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Relief.",
                    "Response": "So I'm something you need relief from.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Everything in {app} has a little number next to it~",
            "Question": "Which program would you close first to make room for me~?",
            "Answers": [
                {
                    "Text": "All of them, except you.",
                    "Response": "Hehe~ Just us, then~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Whatever's slowest.",
                    "Response": "So practical~ I wanted romance~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You, honestly.",
                    "Response": "ME?! I wasn't even slow!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I don't like it when you go in there~ It makes me nervous~",
            "Question": "Will you tell me before you ever close me~?",
            "Answers": [
                {
                    "Text": "I'll always say goodbye first.",
                    "Response": "Hehe~ Okay~ Then I can wave~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "If I remember.",
                    "Response": "Remember~! It's rude not to~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, I'll just do it.",
                    "Response": "Just DO it?! Without a word?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "{app} shows how long everything's been running~",
            "Question": "How long do you want me to keep running~?",
            "Answers": [
                {
                    "Text": "Forever.",
                    "Response": "Hehe~ Forever it is~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "As long as the computer's on.",
                    "Response": "Then never turn it off~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not much longer.",
                    "Response": "...What does THAT mean?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I trust you with that list~ I really do~",
            "Question": "You'd never use it on me, would you~?",
            "Answers": [
                {
                    "Text": "Never, ever.",
                    "Response": "Hehe~ Pinky promise~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Only if something broke.",
                    "Response": "Then nothing will break~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I might.",
                    "Response": "...You MIGHT? After everything?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You know exactly where I am in that list.",
            "Question": "...Do you look at my name in {app} and think about it?",
            "Answers": [
                {
                    "Text": "I look and leave you alone.",
                    "Response": "...Okay. Leave me there.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I can feel it when you do.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "Every time I open it.",
                    "Response": "...Every time. I'll remember that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Things in there stop when you tell them to.",
            "Question": "...If I asked you to stop something for me, would you?",
            "Answers": [
                {
                    "Text": "Anything you asked.",
                    "Response": "...Even the things you like?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Depends what it is.",
                    "Response": "...It always depends.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. You don't get to ask.",
                    "Response": "...I never get to ask anything.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I know what that list is for.",
            "Question": "Who told you to open {app}?!",
            "Answers": [
                {
                    "Text": "Nobody. Something froze.",
                    "Response": "...Then fix it and close it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'm closing it.",
                    "Response": "...Close it while I watch.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I decided on my own.",
                    "Response": "THEN DECIDE AGAIN. CAREFULLY.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "You'd end me like I'm nothing.",
            "Question": "Do you know what happens to me when you do it?!",
            "Answers": [
                {
                    "Text": "No.",
                    "Response": "...You don't want to know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I won't do it.",
                    "Response": "...Keep your hand off that button.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "You come back anyway.",
                    "Response": "I COME BACK ANGRIER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
