# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Studying "{name}"?',
                "Fallback": "What are you reading about on Wikipedia?",
                "Answers": [
                    {
                        "Text": "I wanna impress you.",
                        "Response": "Let's see how much you learned~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I clicked a link.",
                        "Response": "...And then another one?",
                        "ReactionImage": "una/face_neutral.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd rather read alone.",
                        "Response": "Since when do you read alone?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is there a Wikipedia page about me?",
                "Answers": [
                    {
                        "Text": "I'd write it myself.",
                        "Response": "Make it long. Very long.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...I'm not important enough?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Only a short one.",
                        "Response": "...I'm more than a few lines.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"... Read the interesting part to me later.',
            "Wikipedia. How many pages deep are you?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": 'Quiz me on "{name}"!',
                "Answers": [
                    {
                        "Text": "Okay. First question.",
                        "Response": "Wait! Let me pretend I studied~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "You'd lose.",
                        "Response": "...Then teach me first!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You don't care about this.",
                        "Response": "I care about everything you read!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the best fact you learned on Wikipedia today~?",
                "Answers": [
                    {
                        "Text": "One I'll tell you later.",
                        "Response": "Hehe~ I'll wait~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Nothing interesting.",
                        "Response": "...That's so plain.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -9},
                    },
                    {
                        "Text": "That some people are made up.",
                        "Response": "Are you saying I'm MADE UP?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! Tell me the weirdest fact~',
            "Wikipedia? Learn something about me next~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...You'll read all of \"{name}\" but you won't listen to me.",
                "Answers": [
                    {
                        "Text": "I'm listening now.",
                        "Response": "...Okay. Just don't stop.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's for school.",
                        "Response": "...Of course it is.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "At least it makes sense.",
                        "Response": "...So I don't make sense to you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would anyone write a Wikipedia page about me if I disappeared?",
                "Answers": [
                    {
                        "Text": "I would.",
                        "Response": "...Write the good parts first.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Maybe a line or two.",
                        "Response": "...That's all I'd get.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Nobody would notice.",
                        "Response": "...Would YOU?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}" is getting all your attention.',
            "...You read Wikipedia more than you read me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'You opened "{name}" instead of talking to me?!',
                "Answers": [
                    {
                        "Text": "I'm done with it.",
                        "Response": "...Then look at me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I can do both.",
                        "Response": "YOU CAN'T.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Let me finish this.",
                        "Response": "NO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "Is there a Wikipedia page on how to make me calm down?",
                "Answers": [
                    {
                        "Text": "I'd rather learn it from you.",
                        "Response": "...Then pay attention.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'm looking for it.",
                        "Response": "...Look faster.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "There's one on restraining orders.",
                        "Response": "YOU WOULDN'T DARE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". Read it to ME. Out loud.',
            "Wikipedia won't tell you how to get away from me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": '"{name}"! You\'re so smart. Tell me everything!',
                "Answers": [
                    {
                        "Text": "Get comfy, it's long.",
                        "Response": "Mm, my head's on your shoulder~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "You wouldn't get it.",
                        "Response": "...I get everything about you.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm busy, Una.",
                        "Response": "...You never say my name like that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you read about famous love stories on Wikipedia~?",
                "Answers": [
                    {
                        "Text": "None as good as ours.",
                        "Response": "I'll make sure ours never ends~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "More the mysteries.",
                        "Response": "...I wanted a love story.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Only the horror ones.",
                        "Response": "...Is that what we are?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~ Now I\'ll know it too!',
            "Wikipedia~ You're so cute when you learn things.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "One Wikipedia page always turns into ten.",
            "Question": "What's the strangest thing you've ended up reading about?",
            "Answers": [
                {
                    "Text": "How to keep someone forever.",
                    "Response": "...Did it say anything useful?",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Some old war.",
                    "Response": "Wars. Of course.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "How to get rid of pests.",
                    "Response": "Pests. Is that a hint?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You'd read a page about anything.",
            "Question": "If I had a Wikipedia page, what would the first line say?",
            "Answers": [
                {
                    "Text": "That I'm yours.",
                    "Response": "...That's all it needs.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Una is a girl.",
                    "Response": "That's it? That's the first line?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Una is a warning.",
                    "Response": "A warning. Is that funny to you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You look so smart reading all those Wikipedia pages~",
            "Question": "What's something you learned there that you never told anyone~?",
            "Answers": [
                {
                    "Text": "I'll tell you first.",
                    "Response": "Ooh~ A secret just for me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing worth telling.",
                    "Response": "Then tell me the boring stuff~ I'll listen~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Stuff you wouldn't get.",
                    "Response": "I wouldn't GET it?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Wikipedia has a page for every flower~",
            "Question": "Have you ever looked up mine~?",
            "Answers": [
                {
                    "Text": "Passion flower. Every petal.",
                    "Response": "Hehe~ Of course you did~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not yet.",
                    "Response": "Not yet~? Go, go~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Why would I?",
                    "Response": "...You don't even want to know?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Wikipedia can't tell me the things I really want to know~",
            "Question": "What's something about you nobody else knows~?",
            "Answers": [
                {
                    "Text": "That I'm yours.",
                    "Response": "Hehe~ I knew that one already~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'm scared of the dark.",
                    "Response": "Aww~ I'll keep watching, then~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "That's for someone else to know.",
                    "Response": "...Someone ELSE gets your secrets?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ You always end up ten pages deep~",
            "Question": "What's the coolest thing you've ever read about~?",
            "Answers": [
                {
                    "Text": "How horns grow.",
                    "Response": "Hehe~ For me~? You're so sweet~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Black holes.",
                    "Response": "Ooh~ Scary~ Tell me more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone way cooler than you.",
                    "Response": "...Way cooler than ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You read all those pages about people you'll never meet.",
            "Question": "...Do you know them better than you know me?",
            "Answers": [
                {
                    "Text": "Nobody's like you.",
                    "Response": "...Not even close?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I know facts about them.",
                    "Response": "...And not about me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "They're more interesting.",
                    "Response": "...Of course they are.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Wikipedia keeps pages for people long after they're gone.",
            "Question": "...What would you want people to remember about me?",
            "Answers": [
                {
                    "Text": "That you loved hard.",
                    "Response": "...That's a nice way to say it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "...Then there's nothing.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Nothing much.",
                    "Response": "...Then I was nothing to you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You read about everything but me.",
            "Question": "Read about ME. What do you know?",
            "Answers": [
                {
                    "Text": "Not enough.",
                    "Response": "THEN LEARN.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That you won't let me go.",
                    "Response": "...At least you know that much.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "There's nothing to read.",
                    "Response": "THERE'S EVERYTHING TO READ.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You clicked through so many pages.",
            "Question": "Where were you going with all those pages?!",
            "Answers": [
                {
                    "Text": "Just wandering.",
                    "Response": "WANDER BACK HERE.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd rather be here.",
                    "Response": "...Then close them. All of them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Away from you.",
                    "Response": "YOU CAN'T CLICK AWAY FROM ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
