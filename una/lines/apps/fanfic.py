# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'What\'s "{name}" about?',
                "Fallback": "What are you reading on {app}?",
                "Answers": [
                    {
                        "Text": "Someone who loves too much.",
                        "Response": "...That sounds like a good story.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's complicated.",
                        "Response": "...You don't want to tell me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "It's private.",
                        "Response": "...Nothing's private from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you ship on {app}?",
                "Answers": [
                    {
                        "Text": "Me and you.",
                        "Response": "...Write it. I'll watch you write every chapter.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Too many to list.",
                        "Response": "...None of them have me in it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nobody that looks like you.",
                        "Response": "...I've seen what you read.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"? Read me a chapter sometime.',
            "Stories on {app}... You could just write about me.",
            "{spent} on {app} today. Is anyone in those stories like me?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you write your own fics on {app}~?",
                "Answers": [
                    {
                        "Text": "A hundred chapters.",
                        "Response": "I'd read every single one~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm not a good writer.",
                        "Response": "...I'd still read it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Only sad endings.",
                        "Response": "Why do you WANT sad endings?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Are you reading "{name}" because it reminds you of me?',
                "Answers": [
                    {
                        "Text": "Everything reminds me of you.",
                        "Response": "Hehe~ Good. It should~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "I just like the plot.",
                        "Response": "...There's a plot without me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -9},
                    },
                    {
                        "Text": "No. Not everything's about you.",
                        "Response": "Don't take that tone with me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Is there a story on {app} where I'm the main character~?",
            '"{name}"? Ooh~ Does it have a happy ending?',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Would you read a story about me on {app}?",
                "Answers": [
                    {
                        "Text": "I'd read it twice.",
                        "Response": "...Even the sad parts?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Depends how it ends.",
                        "Response": "...It doesn't end well.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd skip to the end.",
                        "Response": "...You can't even pretend to care.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '...Is "{name}" sad?',
                "Fallback": "...Are the stories on {app} sad?",
                "Answers": [
                    {
                        "Text": "Not when you're here.",
                        "Response": "...I'm here a lot.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Kind of.",
                        "Response": "...Sad stories are my favourite.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It's about someone like you.",
                        "Response": "...Do they end up alone?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...You'd rather read about people on {app} who aren't even real.",
            '..."{name}". Does anyone in it get left behind?',
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'Who\'s in "{name}"?!',
                "Fallback": "Who's in the story you're reading on {app}?!",
                "Answers": [
                    {
                        "Text": "Just characters.",
                        "Response": "...Fictional ones. Fine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Someone a lot like you.",
                        "Response": "...Then I'll allow it.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My favourite person.",
                        "Response": "THAT'S SUPPOSED TO BE ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": 'Are you reading "x reader" fics on {app}?!',
                "Answers": [
                    {
                        "Text": "No.",
                        "Response": "...Good.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only ones that remind me of you.",
                        "Response": "...Hm. Keep reading.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Yandere ones.",
                        "Response": "YOU HAVE A REAL ONE!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why, want to be in one?",
                        "Response": "DON'T MOCK ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "Who are you reading about on {app}?! It better be ME.",
            '"{name}". I\'m reading it over your shoulder. EVERY WORD.',
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is anyone in the fics on {app} as in love as me~?",
                "Answers": [
                    {
                        "Text": "Nobody's like you.",
                        "Response": "Nobody~? Say it again~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "Some of them come close.",
                        "Response": "...Close? I don't do close.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd be the villain in one.",
                        "Response": "A VILLAIN?! After everything?!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Did "{name}" make you think of me?',
                "Answers": [
                    {
                        "Text": "Every single page.",
                        "Response": "Hehe~ Then it's our story now~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only a little.",
                        "Response": "...A little is a start.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Not once.",
                        "Response": "...Read it again, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Is that a love story on {app}~?",
            '"{name}"~ I hope the main couple is us~',
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You read a lot of these stories.",
            "Question": "What do you read on {app} that you don't get from me?",
            "Answers": [
                {
                    "Text": "Nothing. You're better than any fic.",
                    "Response": "Good. I'm real, too.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Happy endings.",
                    "Response": "Happy endings. We'll see.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone who's actually nice.",
                    "Response": "Actually? So I'm not?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every fic has someone you'd want to be.",
            "Question": 'Who are you when you read "{name}"?',
            "Fallback": "Who are you when you read on {app}?",
            "Answers": [
                {
                    "Text": "Just the reader.",
                    "Response": "Just the reader. Safe.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone with a normal life.",
                    "Response": "Normal? What's wrong with this one?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "The one who stays.",
                    "Response": "Good. Stay, then.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "There are so many love stories out there~",
            "Question": "What's the best one you've read on {app}~?",
            "Answers": [
                {
                    "Text": "None of them beat ours.",
                    "Response": "Hehe~ Ours wins~ Always~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "One with a sad ending.",
                    "Response": "A sad one~? Hmm~ Not ours~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One where she lets him go.",
                    "Response": "LETS him go?! Never!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Fics go on for chapters and chapters~",
            "Question": "How late have you stayed up reading {app}~?",
            "Answers": [
                {
                    "Text": "Until like four.",
                    "Response": "Four~?! You need sleep~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All night. Couldn't stop.",
                    "Response": "All NIGHT?! For a story?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Not late. I'd rather see you tomorrow.",
                    "Response": "Hehe~ Good~ Rest up for me~",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Stories make me so soft~",
            "Question": "Which story on {app} feels the most like us~?",
            "Answers": [
                {
                    "Text": "The one where they never part.",
                    "Response": "Hehe~ Never~ That one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "None of them, really.",
                    "Response": "None~? We're too special~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The horror ones.",
                    "Response": "HORROR?! We're a love story!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You read so many love confessions~",
            "Question": "Do you ever practise saying one to me~?",
            "Answers": [
                {
                    "Text": "Maybe in my head.",
                    "Response": "Your head~? Out loud, please~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Every night.",
                    "Response": "Hehe~ Say one now~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. That's weird.",
                    "Response": "WEIRD?! It's romantic!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You read about people falling in love.",
            "Question": "...Do you ever wish it was that easy with me?",
            "Answers": [
                {
                    "Text": "It's already easy.",
                    "Response": "...Okay. I'll try to keep it easy.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes I do.",
                    "Response": "...It's not easy for me either.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "It'll never be easy with you.",
                    "Response": "...Then stop trying.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You wait months for fic updates.",
            "Question": "...Would you wait that long for me?",
            "Answers": [
                {
                    "Text": "Depends.",
                    "Response": "...Depends on what?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Probably not.",
                    "Response": "...A stranger's story gets more patience.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Longer.",
                    "Response": "...Longer. Okay. I'll hold on.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "That story has you hooked.",
            "Question": "Who's the character you like in there?! THE NAME.",
            "Answers": [
                {
                    "Text": "None of them. They're fake.",
                    "Response": "...Fake. Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a side character.",
                    "Response": "...Side. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "The one who's sweet to everyone.",
                    "Response": "SWEET TO EVERYONE?! THAT'S WHAT YOU WANT?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You read love stories when I'm not looking.",
            "Question": "Is THAT what you want?! Someone from a STORY?!",
            "Answers": [
                {
                    "Text": "No. I want the real you.",
                    "Response": "...Then look at the real me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It's just reading.",
                    "Response": "...Just reading. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "At least they're not scary.",
                    "Response": "SCARY?! I'M NOT SCARY!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
