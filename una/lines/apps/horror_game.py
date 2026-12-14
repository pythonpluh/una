# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What's scarier, {app} or me?",
                "Answers": [
                    {
                        "Text": "Nothing's scarier than you.",
                        "Response": "...I'll take that as a compliment.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It has jumpscares.",
                        "Response": "...I could do jumpscares.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You're not scary at all.",
                        "Response": "...Turn around.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which monster in {app} do you like best?",
                "Answers": [
                    {
                        "Text": "The one with horns.",
                        "Response": "...Hm. I wonder who that reminds you of.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "None. They're gross.",
                        "Response": "...Some of them are kind of cute.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "The pretty one.",
                        "Response": "...You have a type, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If something chased you in {app}, would you hide behind me?",
                "Answers": [
                    {
                        "Text": "Every time.",
                        "Response": "...Good. Stay close.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'd just run.",
                        "Response": "...Running never works in those games.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd push you toward it.",
                        "Response": "...You'd feed me to it?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} getting scared by {app} today. None of it is even real.",
            "The monsters in {app} only follow you in the game.",
            "Nothing in {app} wants you as much as I do.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "If you get scared in {app}, can I hold your hand~?",
                "Answers": [
                    {
                        "Text": "Hold it the whole time.",
                        "Response": "Hehe~ Even when it's not scary~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't get scared.",
                        "Response": "...Not even a little~? Liar~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Your hands are scarier.",
                        "Response": "You're scared of ME now?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you play {app} with the lights off~?",
                "Answers": [
                    {
                        "Text": "Only if you're watching.",
                        "Response": "Hehe~ I'm always watching~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "No way. Lights on.",
                        "Response": "Lights on~? That's cheating~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I quit before it gets dark.",
                        "Response": "Running away already?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does {app} make you scream~?",
                "Answers": [
                    {
                        "Text": "Only when you're not there.",
                        "Response": "Then I'll keep you brave~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm not a screamer.",
                        "Response": "...I'll find out myself one day~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Only when you show up.",
                        "Response": "So I'm a JUMPSCARE to you?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Scary games like {app} are my favourite~!",
            "{spent} in {app} today~ You're so brave! Braver than me, maybe~",
            "If {app} gets too scary, hold onto me~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Am I like the monsters in {app} to you?",
                "Answers": [
                    {
                        "Text": "You're nothing like them.",
                        "Response": "...I hoped you'd say that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...Which part?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Exactly like them.",
                        "Response": "...So that's how you see me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you play {app} alone in the dark?",
                "Answers": [
                    {
                        "Text": "Not with you around.",
                        "Response": "...I'd keep the lights on for you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's a solo thing.",
                        "Response": "...Most things are, with you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Alone. Without you.",
                        "Response": "...Then play alone. Like always.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you run from me like you run in {app}?",
                "Answers": [
                    {
                        "Text": "I'd stay.",
                        "Response": "...Even if I looked scary?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It'd depend.",
                        "Response": "...On how I looked, I guess.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "As fast as I could.",
                        "Response": "...You wouldn't get far.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} in {app} today. You'd rather be scared than be with me.",
            "...The monsters in {app} get more of your attention than I do.",
            "...At least the things in {app} let you leave.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "You think {app} is scary?",
                "Answers": [
                    {
                        "Text": "Not really.",
                        "Response": "...Good. Save the screaming for me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Not compared to you.",
                        "Response": "...Keep thinking that way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Scarier than you.",
                        "Response": "YOU HAVEN'T SEEN ME SCARY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Want to see something scarier than {app} ever was?",
                "Answers": [
                    {
                        "Text": "No. I believe you.",
                        "Response": "...Good. Remember it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I only want to see you.",
                        "Response": "...Careful what you wish for.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Go ahead. Show me.",
                        "Response": "YOU'RE NOT READY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "If I came for you like in {app}, where would you hide?",
                "Answers": [
                    {
                        "Text": "I wouldn't hide.",
                        "Response": "...Good. Stay where I can see you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "In your arms.",
                        "Response": "...That's the only right answer.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Somewhere you'd never find me.",
                        "Response": "I'D FIND YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app} today. If you want scary, LOOK AT ME.",
            "Every monster in {app} is a joke next to me.",
            "{app} can't hurt you. I CAN.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "If something in {app} scares you, can I protect you~?",
                "Answers": [
                    {
                        "Text": "You're my hero.",
                        "Response": "I'd fight every one of them for you~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I can handle it.",
                        "Response": "...Let me handle it anyway~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd scare me more.",
                        "Response": "But I'm the one who LOVES you!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you play {app} with me cuddled up next to you~?",
                "Answers": [
                    {
                        "Text": "Closer, actually.",
                        "Response": "Ahh~ I'll never move again~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "You'd make me jump.",
                        "Response": "...Only a little~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Go sit somewhere else.",
                        "Response": "You're sending me AWAY?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you can't sleep after {app}, can I stay with you~?",
                "Answers": [
                    {
                        "Text": "Stay all night.",
                        "Response": "All night~! I'll keep watch~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I sleep fine.",
                        "Response": "...I'll stay anyway~ Just in case~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd keep me up.",
                        "Response": "Is that how you see me? A bad dream?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app} today~ If anything scared you, I'd tear it apart~",
            "Nothing in {app} would dare touch you while I'm here~",
            "Let {app} scare you~ I'll be the one who holds you after~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People play horror games because they like being scared.",
            "Question": "Is that why you keep me around too?",
            "Answers": [
                {
                    "Text": "I keep you because I like you.",
                    "Response": "...Like. Okay. I'll take like.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "So I'm a thrill. Interesting.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Yeah. You're the scariest thing here.",
                    "Response": "Scary. That's all you see?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "Monsters in games always have a reason.",
            "Question": "What do you think my reason is?",
            "Answers": [
                {
                    "Text": "You love too much.",
                    "Response": "...That's the only reason I need.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I don't know.",
                    "Response": "You should figure it out. Soon.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "You're just broken.",
                    "Response": "Broken. Is that what you see?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ It's so dark in there~",
            "Question": "Do you turn all the lights on after {app}~?",
            "Answers": [
                {
                    "Text": "No, I just think of you.",
                    "Response": "Hehe~ I'm your nightlight~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Every single one.",
                    "Response": "Every one~? Scaredy cat~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "So I don't see you in the dark.",
                    "Response": "See ME?! I'm not the monster!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone's scared of something real too~",
            "Question": "What scares you more than {app} does~?",
            "Answers": [
                {
                    "Text": "Losing you.",
                    "Response": "Hehe~ You won't~ Ever~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Spiders.",
                    "Response": "They're so small, though~ Silly~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "You, honestly.",
                    "Response": "Me?! I'm sweet!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ I watched through my fingers the whole time~",
            "Question": "Do you play {app} so you have a reason to stay up~?",
            "Answers": [
                {
                    "Text": "I stay up for you.",
                    "Response": "Hehe~ Then stay up with me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "It's just fun.",
                    "Response": "Fun~? It's terrifying~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "So I don't dream of you.",
                    "Response": "...Dreaming of me is BAD?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Nothing in there could ever take you from me~",
            "Question": "When {app} gets too scary, who do you think about~?",
            "Answers": [
                {
                    "Text": "You, every time.",
                    "Response": "Hehe~ I'm your safe place~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nobody. I just quit.",
                    "Response": "Quit~? Think of me next time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Someone who'd protect me.",
                    "Response": "...Someone else protects you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You sit through every jump scare.",
            "Question": "...But you can't sit with me when I'm upset?",
            "Answers": [
                {
                    "Text": "I'm sitting with you now.",
                    "Response": "...Stay a bit longer.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "It's harder with you.",
                    "Response": "...I know. I'm sorry.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Jump scares end.",
                    "Response": "...And I don't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...At the end of those games, the monster always loses.",
            "Question": "...Do you want me to lose like that?",
            "Answers": [
                {
                    "Text": "No. I want you to stay.",
                    "Response": "...Even if I'm the monster?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...You had to think about it.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Kind of.",
                    "Response": "...Then I'm already losing.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Those monsters can't even touch you.",
            "Question": "Do you think I'm as harmless as the ones in {app}?!",
            "Answers": [
                {
                    "Text": "No. I know you're real.",
                    "Response": "...Good. Don't forget it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You're the only one I take seriously.",
                    "Response": "...As you should.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Yeah, pretty much.",
                    "Response": "HARMLESS?! LOOK AT ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Those games want you scared.",
            "Question": "Are you scared right now?!",
            "Answers": [
                {
                    "Text": "A little.",
                    "Response": "...Good. Stay facing me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. I trust you.",
                    "Response": "...Brave. Stay that way.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Why would I be scared of you?",
                    "Response": "YOU SHOULD BE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
