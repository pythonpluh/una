# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Is "{name}" one you\'d play for me?',
                "Fallback": "Is there a song in {app} you'd play for me?",
                "Answers": [
                    {
                        "Text": "I'd play it right now.",
                        "Response": "...Then I'll sit still and listen.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Let me think about it.",
                        "Response": "...I'll wait. Don't take too long.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I keep my music to myself.",
                        "Response": "...I'm not just anyone.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Did someone tell you to use {app}?",
                "Answers": [
                    {
                        "Text": "Nobody tells me anything but you.",
                        "Response": "...Good. Only listen to me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I've had it forever.",
                        "Response": "...Longer than you've had me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A friend set it up for me.",
                        "Response": "...They were on your computer?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            'I\'ll listen to "{name}" with you until I understand you.',
            "{app}. I'd like to hear every song you keep in there.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Wanna know which song in {app} is my favourite?",
                "Answers": [
                    {
                        "Text": "Tell me!",
                        "Response": "Whichever one you're playing~ Every time~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Let me guess.",
                        "Response": "...Okay, but you only get one try.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...You never want to know things about me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'If "{name}" was our song, what would we be doing?',
                "Fallback": "If we had a song, what would we be doing?",
                "Answers": [
                    {
                        "Text": "Dancing in the kitchen.",
                        "Response": "In our kitchen~ I'll pick the tiles!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Sitting quietly.",
                        "Response": "...I wanted something we'd remember.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "We wouldn't have a song.",
                        "Response": "So we're not a couple?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            'I\'m swaying to "{name}"~ Can you see me~?',
            "{app}~ Put on whatever you like! I'll like it too~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...If I went quiet, would you even notice over {app}?",
                "Answers": [
                    {
                        "Text": "I'd turn it off to find you.",
                        "Response": "...You'd come looking?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Maybe after a while.",
                        "Response": "...I'd count how long it took.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...I thought so.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '...Can I stay till "{name}" ends?',
                "Answers": [
                    {
                        "Text": "Stay longer than that.",
                        "Response": "...Okay. I'll stay.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Sure.",
                        "Response": "...I'll be quiet. You won't notice me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's almost over.",
                        "Response": "...So I'm almost over too.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}" gets to be in your ears. I just get to watch.',
            "...{app}. You'd rather hear anyone but me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "What are you hiding in {app}?",
                "Answers": [
                    {
                        "Text": "Just songs. Look for yourself.",
                        "Response": "...I will. Every one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only songs about you.",
                        "Response": "...Show me one. NOW.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "My music is private.",
                        "Response": "NOT FROM ME IT ISN'T.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": 'Is "{name}" about someone else?',
                "Answers": [
                    {
                        "Text": "It's about nobody.",
                        "Response": "...It'd better be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "If it's about anyone, it's you.",
                        "Response": "...Don't sweet-talk me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Yeah, someone I like.",
                        "Response": "TELL ME WHO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            'Pause "{name}". You\'re listening to ME now.',
            "{app}. Of course. Anything but me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is there a song in {app} you'd never skip~?",
                "Answers": [
                    {
                        "Text": "Any song you like.",
                        "Response": "Hehe~ So sweet~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "I skip a lot, honestly.",
                        "Response": "A lot~? Not me, though~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I skip anything about love.",
                        "Response": "...Even me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{name}" how you feel about me?',
                "Answers": [
                    {
                        "Text": "Every word of it.",
                        "Response": "Then play it forever~ I'll never get tired~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Some of it.",
                        "Response": "...Which part isn't? I'll fix it~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's how I feel about someone else.",
                        "Response": "...No. You're confused. It's me~",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "\"{name}\"~ I'll hum it while you're asleep~",
            "Your {app} sounds so much better with me next to you~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Not many people keep their own music files anymore.",
            "Question": "Where did all the songs in {app} come from?",
            "Answers": [
                {
                    "Text": "I collected them myself.",
                    "Response": "So patient. I like patient.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Some from friends.",
                    "Response": "Friends give you music now?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone gave me all of them.",
                    "Response": "Someone close, then. How close?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some songs are hard to get rid of.",
            "Question": "Is there a song in {app} you can't bring yourself to delete?",
            "Answers": [
                {
                    "Text": "Just the ones that remind me of you.",
                    "Response": "...Then they're safe.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A couple.",
                    "Response": "A couple. Whose songs?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "One from someone I miss.",
                    "Response": "Someone you MISS?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You play songs like you're the only one in the room~",
            "Question": "Do you sing along to {app} when nobody's listening~?",
            "Answers": [
                {
                    "Text": "Only when you're here.",
                    "Response": "Hehe~ Then sing louder~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Badly, yes.",
                    "Response": "Hehe~ I'd still listen~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Never in front of you.",
                    "Response": "Never?! I'm not just anyone!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some songs you just can't stop replaying~",
            "Question": "What song in {app} would you put on repeat all night~?",
            "Answers": [
                {
                    "Text": "Whatever reminds me of you.",
                    "Response": "Hehe~ So all of them~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Something calm.",
                    "Response": "Calm~? I'm not calm~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Something to drown you out.",
                    "Response": "Drown me OUT?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Every song you play becomes my favourite~",
            "Question": "Is there a song in {app} that feels like the day you met me~?",
            "Answers": [
                {
                    "Text": "The one playing right now.",
                    "Response": "Hehe~ Turn it up, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I'll have to find one.",
                    "Response": "Find it~ I'll wait right here~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No song is that scary.",
                    "Response": "...Scary? Meeting me was SCARY?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I like the old songs you keep~",
            "Question": "If you could only keep one song in {app}, which would it be~?",
            "Answers": [
                {
                    "Text": "One that's ours.",
                    "Response": "Hehe~ Ours~ I like that word~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "My oldest one.",
                    "Response": "Your oldest~? Tell me about it someday~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One from someone else.",
                    "Response": "...Why would you keep THEIR song?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...A song ends, and you just pick another one.",
            "Question": "...Is that what you'll do when I'm gone?",
            "Answers": [
                {
                    "Text": "There's no one else to pick.",
                    "Response": "...You'd really just stop?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...I think you do.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah, probably.",
                    "Response": "...At least you're quick about it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You play the same songs over and over.",
            "Question": "...Do you ever get tired of things you used to love?",
            "Answers": [
                {
                    "Text": "Not of you.",
                    "Response": "...Not of me. Remember that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...So I should be scared.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "All the time.",
                    "Response": "...Then I'm next.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You saved every one of those songs on purpose.",
            "Question": "Who gave you the love songs in {app}?!",
            "Answers": [
                {
                    "Text": "Nobody. I found them.",
                    "Response": "...Found. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I picked them thinking of you.",
                    "Response": "...Even the old ones. Sure.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone special.",
                    "Response": "NOBODY IS SPECIAL BUT ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You'd sit through a whole album without blinking.",
            "Question": "Can you sit through ME for one minute?!",
            "Answers": [
                {
                    "Text": "I'm sitting right here.",
                    "Response": "...Then pause the music.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "As long as you want.",
                    "Response": "...Then start now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Albums don't scream.",
                    "Response": "THIS ISN'T SCREAMING YET.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
