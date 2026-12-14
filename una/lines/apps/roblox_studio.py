# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you ever stay up late building in Roblox Studio?",
                "Answers": [
                    {
                        "Text": "Only if you keep me company.",
                        "Response": "...I always do.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes, when it's going well.",
                        "Response": "...And when it's not?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It beats talking to you.",
                        "Response": "...So you build to get away from me.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Who\'s going to play "{name}"?',
                "Fallback": "Who's going to play what you're building in Roblox Studio?",
                "Answers": [
                    {
                        "Text": "You'll be the first.",
                        "Response": "First? Then hurry up and finish it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whoever finds it.",
                        "Response": "...I found it.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "My friends.",
                        "Response": "And not me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is there a script in "{name}" I\'m not allowed to read?',
                "Fallback": "Is there a script in Roblox Studio I'm not allowed to read?",
                "Answers": [
                    {
                        "Text": "Read whatever you want.",
                        "Response": "Then show me the longest one.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's not finished.",
                        "Response": "That's not a no.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Stay out of my scripts.",
                        "Response": "What's in them that I can't see?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in Roblox Studio. Show me when it's done.",
            '"{name}". What are you building?',
            "I like watching you build in Roblox Studio.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What are you building in Roblox Studio~?",
                "Answers": [
                    {
                        "Text": "A little aquarium.",
                        "Response": "Ooh~ With glass tunnels?! Show me!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's a baseplate.",
                        "Response": "Just a baseplate~? Everyone starts somewhere~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Something for someone else.",
                        "Response": "For someone ELSE?! Who are you building it for?!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'When\'s "{name}" going to be done~?',
                "Fallback": "When's your Roblox game going to be done~?",
                "Answers": [
                    {
                        "Text": "Soon. You'll see it first.",
                        "Response": "Yay~ First! Don't forget you promised!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "When it's done.",
                        "Response": "And when's that?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why, so you can mess with it?",
                        "Response": "...You think I'd ruin it?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you test your Roblox game alone, or does someone help~?",
                "Answers": [
                    {
                        "Text": "Alone. You can watch.",
                        "Response": "Eee~ I'll watch every test~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A friend helps sometimes.",
                        "Response": "A friend? Which friend~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone I trust more than you.",
                        "Response": "You trust them MORE?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~! Ooh, what\'s it gonna be?',
            "{spent} in Roblox Studio~ You work so hard~",
            "Can I be the first to see your Roblox Studio build~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...Did you put anything of mine in "{name}"?',
                "Fallback": "...Did you put anything of mine in your Roblox game?",
                "Answers": [
                    {
                        "Text": "A little you, in the corner.",
                        "Response": "...You did? Where?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Not yet.",
                        "Response": "...I can wait. I'm good at it.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "...Forget I asked.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Will you still talk to me once your Roblox game is done?",
                "Answers": [
                    {
                        "Text": "I'll talk to you the whole time.",
                        "Response": "...Even while you build?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Probably.",
                        "Response": "...You'll forget about me.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'm working.",
                        "Response": "...Then don't let me bother you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '...How long have you been building "{name}"?',
                "Fallback": "...How long have you been in Roblox Studio?",
                "Answers": [
                    {
                        "Text": "Too long. Talk to me.",
                        "Response": "...Okay. I missed you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "A while.",
                        "Response": "...I noticed.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "Longer than I've known you.",
                        "Response": "...Oh. It matters more, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            '...{spent} building "{name}". Nothing for me.',
            "...You'd rather build in Roblox Studio than talk to me.",
            '..."{name}". I hope people come to it.',
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'Who is "{name}" for?',
                "Fallback": "Who's your Roblox game for?",
                "Answers": [
                    {
                        "Text": "Just me.",
                        "Response": "...Then lock it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It's for you.",
                        "Response": "...Then I'd better like it.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone you don't know.",
                        "Response": "I KNOW EVERYONE YOU KNOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What are you hiding in your Roblox game?",
                "Answers": [
                    {
                        "Text": "Nothing. It's just a game.",
                        "Response": "...Then show me all of it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only a surprise for you.",
                        "Response": "...Hmph. That's allowed.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Stuff you don't get to see.",
                        "Response": "I SEE EVERYTHING.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Would you delete your Roblox game if I asked?",
                "Answers": [
                    {
                        "Text": "Yes. Right now.",
                        "Response": "...I'm watching.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'd think about it.",
                        "Response": "...Think faster.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd rather build you something.",
                        "Response": "DON'T CHANGE THE SUBJECT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "Never.",
                        "Response": "THEN I'LL CLOSE IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "Close": "now",
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in Studio. WHO is it for?",
            '"{name}". Delete it.',
            "Close Roblox Studio before I add something.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's the biggest thing you've built in Roblox Studio~?",
                "Answers": [
                    {
                        "Text": "This one. It's for you.",
                        "Response": "For me?! Put up signs everywhere!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Something small.",
                        "Response": "Small? Show me anyway~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A house for my girlfriend.",
                        "Response": "A GIRLFRIEND?! Since WHEN?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -3, "Sadness": 5},
                    },
                ],
            },
            {
                "Question": 'What\'s your favourite room in "{name}"~?',
                "Fallback": "What's your favourite room in your Roblox game~?",
                "Answers": [
                    {
                        "Text": "The one I'm building now.",
                        "Response": "Ooh~ Build it slowly! I'm watching~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a couch room.",
                        "Response": "A couch? A small one! So it's cozy!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One with a lock on it.",
                        "Response": "Locked?! From who?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I sit on your desk while you build in Roblox Studio?",
                "Answers": [
                    {
                        "Text": "Right next to the keyboard.",
                        "Response": "I'll watch every single click~!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Don't touch anything.",
                        "Response": "Not even you?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd get in the way.",
                        "Response": "Am I in your way right now?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            'I\'m so proud of you for building "{name}"~',
            "{spent} in Roblox Studio. It's all for me, right? Right?",
            "Who's going to play your Roblox Studio game~?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People build games to be seen.",
            "Question": "Who do you want to notice what you're making in Roblox Studio?",
            "Answers": [
                {
                    "Text": "Just you.",
                    "Response": "...I noticed. Happy?",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Whoever plays it.",
                    "Response": "Strangers. That's a lot of people looking.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "A girl I like.",
                    "Response": "So you're building it for her.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Building something takes a lot out of a person.",
            "Question": "Does Roblox Studio ever make you want to quit?",
            "Answers": [
                {
                    "Text": "Sometimes. Then you show up.",
                    "Response": "...So I'm the reason you keep going.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "All the time.",
                    "Response": "Then quit. Talk to me instead.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Less than you do.",
                    "Response": "...I make you want to quit?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Every game starts as an empty baseplate~",
            "Question": 'What made you want to start "{name}"~?',
            "Fallback": "What made you want to start making games in Roblox Studio~?",
            "Answers": [
                {
                    "Text": "I wanted to make something you'd like.",
                    "Response": "Hehe~ I already like it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I was bored.",
                    "Response": "Bored~? I hoped it was for me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone dared me.",
                    "Response": "Someone?! Who dares you to do things?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everything in Studio has a little name~",
            "Question": "Do you name things in Roblox Studio after people you know~?",
            "Answers": [
                {
                    "Text": "One thing's named after you.",
                    "Response": "Hehe~ Which one~? Tell me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nah, they're all called Part.",
                    "Response": "Part~? So boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "After my ex, actually.",
                    "Response": "...Your ex has a PART in there?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "When something finally works in Studio, it's the best feeling~",
            "Question": "Do you ever build something in Roblox Studio just to make me smile~?",
            "Answers": [
                {
                    "Text": "Everything's for you.",
                    "Response": "Hehe~ Then I'm smiling~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Not yet.",
                    "Response": "Not yet~ I'll wait~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Why would I?",
                    "Response": "...You never even thought of it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Someday lots of people will play what you made~",
            "Question": "When they do, will you still have time for me~?",
            "Answers": [
                {
                    "Text": "Always more for you.",
                    "Response": "Hehe~ More than for them~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I'll try.",
                    "Response": "Try~? Promise properly~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'll be too busy.",
                    "Response": "...Too busy for ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You give everything in there so much attention.",
            "Question": "...Do you ever look at me the way you look at Roblox Studio?",
            "Answers": [
                {
                    "Text": "More, even.",
                    "Response": "...I don't believe you. But thank you.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's different.",
                    "Response": "...Different means no.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "You're not a project.",
                    "Response": "...Projects get your time, though.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...Games get updates when they're broken.",
            "Question": "...If something was broken with me, would you try to fix it?",
            "Answers": [
                {
                    "Text": "I'd stay and fix it with you.",
                    "Response": "...You'd stay through the broken parts?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Depends what's broken.",
                    "Response": "...You'd look first. That's fair.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'd just start a new place.",
                    "Response": "...A new one. Just like that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Studio shows who's editing with you.",
            "Question": "Who else is in Roblox Studio with you?!",
            "Answers": [
                {
                    "Text": "Nobody. Just me.",
                    "Response": "...Just you. Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'd rather have you.",
                    "Response": "...Then close it and look at me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My dev partner.",
                    "Response": "A PARTNER. YOU NEVER SAID.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You'll spend hours fixing one broken script.",
            "Question": "When did you last spend an hour on ME?!",
            "Answers": [
                {
                    "Text": "Right now.",
                    "Response": "...An hour. Starting now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'll give you the rest of my day.",
                    "Response": "...Every minute. I'm counting.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Scripts don't yell at me.",
                    "Response": "THEY DON'T LOVE YOU EITHER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
