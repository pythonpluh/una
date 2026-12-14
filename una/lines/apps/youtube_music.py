# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'If I sang "{name}", would you listen to my version?',
                "Answers": [
                    {
                        "Text": "I'd only listen to yours.",
                        "Response": "...Then I'd better learn the words.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends how you sing.",
                        "Response": "...I'll practise until it's right.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "The original's better.",
                        "Response": "You haven't even heard me sing!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you play YouTube Music so the room isn't quiet?",
                "Answers": [
                    {
                        "Text": "It's never quiet with you around.",
                        "Response": "...Is that a good thing?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I like having something on.",
                        "Response": "I could be the something.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It doesn't talk back.",
                        "Response": "So I talk back too much?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            'I looked up the lyrics to "{name}". Some of them made me jealous.',
            "YouTube Music is open. Play me something next.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": 'Can we dance to "{name}"?',
                "Fallback": "Can we dance to this one on YouTube Music?",
                "Answers": [
                    {
                        "Text": "Give me your hand.",
                        "Response": "...Don't let go when it stops.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't dance.",
                        "Response": "You can just sway a little...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I have a partner.",
                        "Response": "NOT FOR LONG.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What should we put on YouTube Music next?",
                "Answers": [
                    {
                        "Text": "A love song for you.",
                        "Response": "Yes! The sappiest one they have~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whatever it suggests.",
                        "Response": "...But I wanted you to pick.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Something without you in it.",
                        "Response": "...Good luck finding one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            'Is "{name}" stuck in your head too~? It\'s stuck in mine now!',
            "YouTube Music~ Put on something we can both hum~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...Is "{name}" about leaving someone?',
                "Answers": [
                    {
                        "Text": "No. It's about staying.",
                        "Response": "...Stay, then. Please.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I don't know the words.",
                        "Response": "...Then don't learn them.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yes. It's about you.",
                        "Response": "...So you want me gone.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you even need me with YouTube Music on?",
                "Answers": [
                    {
                        "Text": "More than any song.",
                        "Response": "...Then turn it down a little.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's just background noise.",
                        "Response": "...Is that what I am too?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Fine. Keep your music.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}". I hope it\'s not about someone else.',
            "...YouTube Music. It gets more of you than I do.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'Did someone send you "{name}"?',
                "Answers": [
                    {
                        "Text": "No. I found it.",
                        "Response": "...You'd better have.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd only take songs from you.",
                        "Response": "...Then start asking me for some.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "GIVE ME A NAME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "What's it to you?",
                        "Response": "EVERYTHING!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "It's YouTube Music or me. Pick!",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "...Then close it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Can't I have both?",
                        "Response": "NO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "YouTube Music.",
                        "Response": "THEN ENJOY IT WHILE YOU CAN.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I HATE this song.',
            "One more song on YouTube Music and I'm pulling the plug.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Have you seen the music video for "{name}"~?',
                "Fallback": "Do you watch the music videos on YouTube Music~?",
                "Answers": [
                    {
                        "Text": "Only with you watching.",
                        "Response": "Then I'm not looking away once~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Just the song.",
                        "Response": "...Just the song~? Okay~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yes. The girl in it is cute.",
                        "Response": "CUTE?! Cuter than ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which song on YouTube Music would you play for me~?",
                "Answers": [
                    {
                        "Text": "This one, right now.",
                        "Response": "You were thinking about me~! I knew it~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I'd have to think.",
                        "Response": "...You should already know~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None. They're not for you.",
                        "Response": "Not for ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}" sounds like us~ Can you hear it~?',
            "Put YouTube Music on shuffle~ Every song will be about us~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Some songs make you think of someone.",
            "Question": 'Who does "{name}" remind you of?',
            "Fallback": "Who does the music on YouTube Music remind you of?",
            "Answers": [
                {
                    "Text": "You, now.",
                    "Response": "...Good. It's mine, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nobody. I just like it.",
                    "Response": "Then I'll make it remind you of me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone I used to know.",
                    "Response": "Then why do you still play it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You put YouTube Music on and stop hearing everything else.",
            "Question": "Do you stop hearing me too?",
            "Answers": [
                {
                    "Text": "I always hear you.",
                    "Response": "...Good. Turn it down, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "Then turn it down when I'm here.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "That's the point.",
                    "Response": "So you play it to drown me out?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I can tell what mood you're in by what you play~",
            "Question": 'What mood is "{name}"~?',
            "Fallback": "What mood is your YouTube Music in right now~?",
            "Answers": [
                {
                    "Text": "In love.",
                    "Response": "Hehe~ Me too~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just chill.",
                    "Response": "Chill~? I'm never chill~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Leave me alone mood.",
                    "Response": "That's not a mood! That's an insult!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has that one song they replay a hundred times~",
            "Question": "What's the song you replay the most on YouTube Music~?",
            "Answers": [
                {
                    "Text": "One that sounds like you.",
                    "Response": "Hehe~ What do I sound like~?",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "It changes every week.",
                    "Response": "Every week~? So fickle~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One my ex sent me.",
                    "Response": "Your EX'S song?! On repeat?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I listen to everything you play~ Every single song~",
            "Question": "Do you ever play love songs and think of me~?",
            "Answers": [
                {
                    "Text": "Every single one.",
                    "Response": "Hehe~ Every one~? I'm blushing~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not every time.",
                    "Response": "Not every time~? I'll work on it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I think of someone else.",
                    "Response": "Someone ELSE gets my love songs?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I wonder what you play when I'm gone~",
            "Question": "What would you play on YouTube Music if you missed me~?",
            "Answers": [
                {
                    "Text": "Nothing. I'd just wait for you.",
                    "Response": "Hehe~ I'd come running~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Something loud.",
                    "Response": "Loud~? To cover up the quiet~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I wouldn't miss you.",
                    "Response": "...Don't say that. Not even joking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You put music on whenever it gets quiet.",
            "Question": "...When you put YouTube Music on, are you trying to feel better?",
            "Answers": [
                {
                    "Text": "You make me feel better.",
                    "Response": "...More than the music?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I wish I could do that.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "It's better company than you.",
                    "Response": "...A playlist. Better company than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...I hope some songs stay with you.",
            "Question": '...Will "{name}" make you think of me after I\'m gone?',
            "Fallback": "...Will any song on YouTube Music make you think of me after I'm gone?",
            "Answers": [
                {
                    "Text": "Every time it plays.",
                    "Response": "...Even years from now?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe.",
                    "Response": "...I hope it does.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'll skip it.",
                    "Response": "...Just skip me. Like a song.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I heard what you've been playing.",
            "Question": "Who do YOU play love songs for?!",
            "Answers": [
                {
                    "Text": "Nobody. I just listen.",
                    "Response": "...Listen to me instead.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "For you.",
                    "Response": "...Then play one now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Someone you'd hate.",
                    "Response": "I ALREADY HATE THEM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "That music is louder than me right now.",
            "Question": "Is that song more important than ME?!",
            "Answers": [
                {
                    "Text": "No. It's background.",
                    "Response": "...Background. Like me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing's more important.",
                    "Response": "...Pause it, then. Now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Right now? Yeah.",
                    "Response": "THEN LISTEN TO IT ALONE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
