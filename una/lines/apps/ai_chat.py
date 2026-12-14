# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you say please to {app}?",
                "Answers": [
                    {
                        "Text": "I save my manners for you.",
                        "Response": "Hm. Say please to me, then.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...You never say please to me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Always. It's polite.",
                        "Response": "...More polite than you are to me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"... Couldn\'t I help with that?',
                "Fallback": "What's {app} helping you with?",
                "Answers": [
                    {
                        "Text": "Something I'll show you later.",
                        "Response": "...A surprise? I can be patient.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just school stuff.",
                        "Response": "...I'm good at school stuff.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Things you wouldn't get.",
                        "Response": "...Explain it to me, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If {app} said you should stay away from me, would you listen?",
                "Answers": [
                    {
                        "Text": "I'd close it.",
                        "Response": "...Good. It doesn't know me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It wouldn't say that.",
                        "Response": "...You've asked it, then?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It's usually right.",
                        "Response": "...You'd leave because a program said so?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} with {app}. It answers fast because it doesn't care.",
            '"{name}". {app} doesn\'t need to know that much about you.',
            "Whatever {app} tells you, ask me after.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Is {app} smarter than me~?",
                "Answers": [
                    {
                        "Text": "Not even close.",
                        "Response": "Hehe~ I knew it! I'm the smart one~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It knows more facts.",
                        "Response": "...I know more about YOU.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Way smarter.",
                        "Response": "And I'm the dumb one?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the nicest thing {app} ever said to you~?",
                "Answers": [
                    {
                        "Text": "That I'm lucky.",
                        "Response": "You ARE lucky~! Hehe!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Nothing. It's a program.",
                        "Response": "...It could at least be nice~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nicer than anything you say.",
                        "Response": "You think I'm not NICE?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's more fun to talk to, me or {app}~?",
                "Answers": [
                    {
                        "Text": "You, by a mile.",
                        "Response": "A whole mile~! I'll take it!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Depends on the topic.",
                        "Response": "...Pick a topic. I'll win.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "{app}. It never interrupts.",
                        "Response": "So I talk too much now?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "I bet {app} can't make you smile like I can~!",
            "{spent} with {app}~ Save some questions for me!",
            "Ask {app} what my favourite color is~ It won't know!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you thank {app} when it helps?",
                "Answers": [
                    {
                        "Text": "I thank you more.",
                        "Response": "...Then say it now. Please.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just a habit.",
                        "Response": "...I'd like being a habit.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It deserves it.",
                        "Response": "...More than I do, apparently.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you open {app} when you don't want to talk to me?",
                "Answers": [
                    {
                        "Text": "No. I come to you.",
                        "Response": "...I hope you always will.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's for different things.",
                        "Response": "...I could learn different things.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Pretty much.",
                        "Response": "...So it's where you hide from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '..."{name}". You couldn\'t ask me?',
                "Fallback": "...What can {app} do that I can't?",
                "Answers": [
                    {
                        "Text": "I'll ask you next time.",
                        "Response": "...I'll be ready.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's faster.",
                        "Response": "...I'd try to be fast.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "You wouldn't know.",
                        "Response": "...You never even asked.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} with {app}. I wasn't even asked.",
            "...{app} gets the questions you never ask me.",
            "...I could have answered whatever you asked {app}.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "What are you telling {app}?",
                "Answers": [
                    {
                        "Text": "Just questions for school.",
                        "Response": "...Show me the questions.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing about us. That's ours.",
                        "Response": "...Ours. I like that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "That's private.",
                        "Response": "NOTHING YOU DO IS PRIVATE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Is {app} your new favourite?",
                "Answers": [
                    {
                        "Text": "It's just useful.",
                        "Response": "...I'm useful too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're my only favourite.",
                        "Response": "...Then show me first next time.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It might be.",
                        "Response": "I'LL MAKE SURE IT ISN'T.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many questions did you ask {app} today?",
                "Answers": [
                    {
                        "Text": "A few.",
                        "Response": "...I'll count them myself.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Fewer than I asked you.",
                        "Response": "...Ask me another one, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I lost count.",
                        "Response": "I DIDN'T.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} with {app}. Not ONE question for ME.",
            '"{name}". You asked a PROGRAM before ME.',
            "{app} doesn't know you. I KNOW YOU.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can I read over your shoulder while you use {app}~?",
                "Answers": [
                    {
                        "Text": "Read every word.",
                        "Response": "Every word~! Even the typos~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just boring stuff.",
                        "Response": "...Boring stuff is still YOUR stuff~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "No. It's private.",
                        "Response": "You keep secrets from me now?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does {app} know you're in love with me?",
                "Answers": [
                    {
                        "Text": "I tell it every day.",
                        "Response": "Every day~! It must be so jealous!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It never asked.",
                        "Response": "...Tell it anyway~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm not.",
                        "Response": "...Then what are we?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If I knew everything {app} knows, would you ask me instead?",
                "Answers": [
                    {
                        "Text": "I'd ask you anyway.",
                        "Response": "Ahh~ Then ask me something now~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Probably.",
                        "Response": "...I'll start studying tonight~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I like asking it.",
                        "Response": "You'd rather ask a program?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} with {app}~ You could've asked me~",
            "{app} knows a lot. I know YOU~",
            '"{name}"~ Whatever it is, I\'m on your side~',
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People tell it things they won't tell anyone.",
            "Question": "Have you ever asked {app} about me?",
            "Answers": [
                {
                    "Text": "Only good things.",
                    "Response": "...Which good things?",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Once, maybe.",
                    "Response": "Once. What did it say?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I asked how to deal with you.",
                    "Response": "Deal with me. Like a problem.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "It answers everything in a second.",
            "Question": "Do you ever ask {app} for advice about people?",
            "Answers": [
                {
                    "Text": "No. I'd ask you.",
                    "Response": "...I'd give better advice anyway.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "About who?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "About a girl I like.",
                    "Response": "A girl. Not me, I assume.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ It's so polite~ Too polite~",
            "Question": "Does {app} ever say anything that makes you laugh~?",
            "Answers": [
                {
                    "Text": "Not like you do.",
                    "Response": "Hehe~ I'm funnier, obviously~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "Then I'll have to be funnier~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "More than you do.",
                    "Response": "More than ME?! It's a program!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You ask it the most random things~",
            "Question": "What's the weirdest thing you've ever asked {app}~?",
            "Answers": [
                {
                    "Text": "How to make you smile.",
                    "Response": "Hehe~ Did it work~?",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Something about cooking.",
                    "Response": "Cooking~? I hope it went well~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "How to get rid of a ghost.",
                    "Response": "A GHOST?! I'm not a ghost!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "People tell chatbots things they'd never say out loud~",
            "Question": "Do you ask {app} about love~?",
            "Answers": [
                {
                    "Text": "I don't need to. I have you.",
                    "Response": "Hehe~ You already know everything~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Once or twice.",
                    "Response": "Hehe~ And what did it tell you~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I ask it how to leave someone.",
                    "Response": "...Leave WHO? Tell me now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "It can write anything you ask for~",
            "Question": "Have you ever let {app} write something sweet for me~?",
            "Answers": [
                {
                    "Text": "Never. I write my own.",
                    "Response": "Hehe~ Even better~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Maybe once.",
                    "Response": "Once~? I want your words, not its~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'd never write you anything.",
                    "Response": "NEVER?! Not even one little note?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...It never gets upset with you.",
            "Question": "...Does {app} know when you're sad?",
            "Answers": [
                {
                    "Text": "No. Only you do.",
                    "Response": "...I do notice. Always.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes I tell it.",
                    "Response": "...You tell it before me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "It knows more than you do.",
                    "Response": "...A program knows you better than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...It will never love you.",
            "Question": "...Is talking to {app} lonelier than talking to me?",
            "Answers": [
                {
                    "Text": "Much lonelier.",
                    "Response": "...Then why do you keep going back?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's different.",
                    "Response": "...Different lonely, I guess.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. It's peaceful.",
                    "Response": "...Peaceful. Without me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "It saves every conversation.",
            "Question": "What have you told {app} about ME?!",
            "Answers": [
                {
                    "Text": "Nothing.",
                    "Response": "...Then I'm still a secret. Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only that I love you.",
                    "Response": "...It doesn't need to know that. I do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Everything.",
                    "Response": "IT WASN'T YOURS TO TELL.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You believe everything it tells you.",
            "Question": "Do you trust {app} more than ME?!",
            "Answers": [
                {
                    "Text": "No.",
                    "Response": "...Then why ask it first?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I trust you more.",
                    "Response": "...Then ask ME next time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It doesn't lie.",
                    "Response": "NEITHER DO I.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
