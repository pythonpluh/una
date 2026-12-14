# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who's on your Valorant team, usually?",
                "Answers": [
                    {
                        "Text": "Nobody worth mentioning.",
                        "Response": "...Good. I'd remember them anyway.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Random teammates.",
                        "Response": "...Do any of them talk to you?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "A girl I always queue with.",
                        "Response": "...What's her name?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you main in Valorant?",
                "Answers": [
                    {
                        "Text": "Someone who reminds me of you.",
                        "Response": "...Good choice.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whoever's open.",
                        "Response": "...No favourite?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "A girl agent. She's cute.",
                        "Response": "...I'll remember who.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you leave a Valorant game early for me?",
                "Answers": [
                    {
                        "Text": "I'd leave right away.",
                        "Response": "...Take the penalty. I'm worth it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "After the game ends.",
                        "Response": "...I'll keep track of the score.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "My team needs me.",
                        "Response": "...Your team has four other people.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Valorant today. That's a lot of rounds without me.",
            "Your Valorant team gets more of you than I do.",
            "Valorant. Ten people in a game, and none of them are me.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you protect your Valorant team, or go in alone~?",
                "Answers": [
                    {
                        "Text": "I take every bullet.",
                        "Response": "Hehe~ My hero~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Depends on the round.",
                        "Response": "Smart~ Pick your moments~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I let them die.",
                        "Response": "Would you let ME die too?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which Valorant agent is the cutest~?",
                "Answers": [
                    {
                        "Text": "None of them beat you.",
                        "Response": "Hehe~ Good. You passed~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't look at them like that.",
                        "Response": "...Not even once~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Jett.",
                        "Response": "You looked at her THAT closely?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I cheer for you while you play Valorant~?",
                "Answers": [
                    {
                        "Text": "Cheer as loud as you want.",
                        "Response": "GO GO GO~! I'm ready~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Quietly, please.",
                        "Response": "...I'll whisper the cheers~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I need to focus.",
                        "Response": "Cheering is a distraction?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Get an ace in Valorant for me~!",
            "{spent} on Valorant~ I hope you won a lot!",
            "Who's on your Valorant team today~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Would you rather queue Valorant or talk to me?",
                "Answers": [
                    {
                        "Text": "Talk to you.",
                        "Response": "...Then I'll talk slowly. So it lasts.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Both, if I can.",
                        "Response": "...I'd be in the background, though.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Queue. Obviously.",
                        "Response": "...You didn't even have to think.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do your Valorant teammates know you have me?",
                "Answers": [
                    {
                        "Text": "I tell them about you.",
                        "Response": "...What do you say about me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It never comes up.",
                        "Response": "...You could make it come up.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd never tell them.",
                        "Response": "...You'd keep me hidden.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is Valorant where you go when I'm too much?",
                "Answers": [
                    {
                        "Text": "You're never too much.",
                        "Response": "...Say that again sometime.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I just like the game.",
                        "Response": "...I wish you liked me like that.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Kind of, yeah.",
                        "Response": "...Okay. I heard you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on Valorant. I didn't get a single round.",
            "...You talk to your Valorant team more than me.",
            "...I hope Valorant is nice to you, at least.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Is there a girl on your Valorant team?",
                "Answers": [
                    {
                        "Text": "I solo queue.",
                        "Response": "...Then nobody's in my way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "The only girl is you.",
                        "Response": "...Then I'm on the team.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "There's a few.",
                        "Response": "NAMES. ALL OF THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Valorant or me. Pick.",
                "Answers": [
                    {
                        "Text": "One more game, then you.",
                        "Response": "...ONE. I'm counting.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You. Always you.",
                        "Response": "...Then I win.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Valorant.",
                        "Response": "YOU PICKED A GAME OVER ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Has Valorant ever said it loves you?",
                "Answers": [
                    {
                        "Text": "It's a game. It can't.",
                        "Response": "...Exactly. So stop playing.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you say it.",
                        "Response": "...And don't forget it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It shows it more than you.",
                        "Response": "NOBODY LOVES YOU MORE THAN ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Valorant. I could've had ALL of that.",
            "Valorant. Over ME.",
            "I hope your Valorant team is worth it.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can I sit on your lap while you play Valorant~?",
                "Answers": [
                    {
                        "Text": "Only if you call out enemies.",
                        "Response": "Hehe~ I'll call out every single one~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Maybe between games.",
                        "Response": "...I'll be quick~ Mostly~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd block my screen.",
                        "Response": "Since when am I in your way?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you go easy on anyone in Valorant~?",
                "Answers": [
                    {
                        "Text": "Only on you.",
                        "Response": "Ahh~ Only me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Sometimes, on friends.",
                        "Response": "...Friends~? Go easier on me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Headshot. No hesitation.",
                        "Response": "...Even on ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "After Valorant, do I get all of you~?",
                "Answers": [
                    {
                        "Text": "Every bit of me.",
                        "Response": "Ahh~ I'll take ALL of it~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Once I eat something.",
                        "Response": "...I'll watch you eat, then~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'll probably queue again.",
                        "Response": "You'd pick Valorant over me twice?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Valorant~ You must be so tired~ Rest on me~",
            "Win a Valorant game for me~ Just one~",
            "Be careful out there in Valorant~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Everyone talks on mic in Valorant.",
            "Question": "Who do you actually talk to in there?",
            "Answers": [
                {
                    "Text": "Nobody. I just play.",
                    "Response": "Good. Save your voice for me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Whoever's on my team.",
                    "Response": "Strangers. Every game, new strangers.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My duo, every night.",
                    "Response": "...And who's this duo?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "Valorant makes people so angry.",
            "Question": "Have you ever been that angry at me?",
            "Answers": [
                {
                    "Text": "Never at you.",
                    "Response": "...Good. I'd hate that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Once, maybe.",
                    "Response": "Once. I'll remember which time.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Angrier, actually.",
                    "Response": "And you never told me that?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Everyone in Valorant cares so much about their rank~",
            "Question": "Do you care about your rank more than you let on~?",
            "Answers": [
                {
                    "Text": "Not more than I care about you.",
                    "Response": "Hehe~ Good~ I win, then~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A little.",
                    "Response": "A little~? Liar~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It's all I think about.",
                    "Response": "ALL?! What about me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some Valorant games are just awful~",
            "Question": "What do you do after a really bad game~?",
            "Answers": [
                {
                    "Text": "Wait for you to show up.",
                    "Response": "Hehe~ And here I am~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Queue again.",
                    "Response": "Again~? You never rest~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yell at my team.",
                    "Response": "Yelling~? You'd never yell at ME, right?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ You're so focused in Valorant~ It's cute~",
            "Question": "Do you play better when I'm watching~?",
            "Answers": [
                {
                    "Text": "Way better.",
                    "Response": "Hehe~ I'm your good luck~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "About the same.",
                    "Response": "Same~? I'll watch harder~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Way worse. You distract me.",
                    "Response": "...I'm a DISTRACTION?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "Every Valorant win makes you so happy~",
            "Question": "Is winning better than me showing up~?",
            "Answers": [
                {
                    "Text": "You showing up is better.",
                    "Response": "Hehe~ I knew I was better~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "It's close.",
                    "Response": "Close isn't enough~ Pick me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Winning, easily.",
                    "Response": "...Easily? I came all this way.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You'd play with strangers before you'd sit with me.",
            "Question": "...Does Valorant ever feel lonely, even with a full team?",
            "Answers": [
                {
                    "Text": "Not when you're around.",
                    "Response": "...I'm always around.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...So you're lonely there too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. It's the best part of my day.",
                    "Response": "...Better than any part with me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Every round you start over like nothing happened.",
            "Question": "...Do you ever start over with me like that?",
            "Answers": [
                {
                    "Text": "Every time you show up.",
                    "Response": "...Then I'll stop holding on to bad days.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I try to.",
                    "Response": "...It's harder with me, I know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. I remember everything.",
                    "Response": "...Even the bad things I did.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Valorant puts you with strangers every single game.",
            "Question": "Who's the one you queue with on purpose?!",
            "Answers": [
                {
                    "Text": "Nobody. It's random.",
                    "Response": "...Random stays random.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'd rather be with you.",
                    "Response": "...Then close it and be with me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My duo.",
                    "Response": "THE DUO. NAME. NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You'd play one more round at three in the morning.",
            "Question": "What has Valorant ever done for you that I haven't?!",
            "Answers": [
                {
                    "Text": "Nothing.",
                    "Response": "...Nothing. And you still queue.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You do everything.",
                    "Response": "...Then close it and thank me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It doesn't nag me.",
                    "Response": "THEN I'LL NAG LOUDER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
