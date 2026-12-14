# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "How do you end your emails on {app}?",
                "Answers": [
                    {
                        "Text": "Warmly. Always.",
                        "Response": "...Warmly. I like that.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Regards.",
                        "Response": "...So formal.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not with you watching.",
                        "Response": "...I'm always watching.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who has your {app} address?",
                "Answers": [
                    {
                        "Text": "Only people I trust.",
                        "Response": "Add me to the list, then~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Too many people.",
                        "Response": "...I'd like to know who.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Nobody you know.",
                        "Response": "...Not yet.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Somebody out there is writing to you.",
            "{spent} in {app} today. Long letters?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you write back to everyone on {app}~?",
                "Answers": [
                    {
                        "Text": "Only the nice ones.",
                        "Response": "Hehe~ Nice people only~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "When I have time.",
                        "Response": "...So, never~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I barely check it.",
                        "Response": "Then why are you on it right now?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is your {app} signature something cute~?",
                "Answers": [
                    {
                        "Text": "It could say 'Taken'.",
                        "Response": "Hehe~ Just 'Taken'~ I love it~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Just my name.",
                        "Response": "...Only your name? Plain~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why, want to copy it?",
                        "Response": "...You don't trust me with it?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Old-fashioned! I like that about you.",
            "{spent} in {app}~ Writing to anyone I should know about?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you read long emails on {app}, or skip to the end?",
                "Answers": [
                    {
                        "Text": "Every word.",
                        "Response": "...Every word. Good.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I skim them.",
                        "Response": "...I'd notice.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Neither. I delete them.",
                        "Response": "...Just like that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Does anyone on {app} write to you like I would?",
                "Answers": [
                    {
                        "Text": "Nobody could.",
                        "Response": "...I'll believe you. This time.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Mostly bills.",
                        "Response": "...At least they remember you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Someone does.",
                        "Response": "...Who is it?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. I hope someone wrote to you.",
            "...{spent} in {app}. Who's worth that much reading?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's writing to you on {app}?!",
                "Answers": [
                    {
                        "Text": "Just bills.",
                        "Response": "...Fine. Pay them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Newsletters, I swear.",
                        "Response": "...Unsubscribe from all of them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Someone special.",
                        "Response": "I'M SOMEONE SPECIAL.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Why is there an account in {app} I didn't know about?!",
                "Answers": [
                    {
                        "Text": "It's old. I barely use it.",
                        "Response": "...Then delete it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'll show you everything.",
                        "Response": "...Good. Everything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I don't tell you everything.",
                        "Response": "YOU SHOULD.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "It's for privacy.",
                        "Response": "YOU DON'T NEED PRIVACY. YOU HAVE ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Another inbox I have to watch.",
            "{spent} in {app}. I want every name.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who writes you the longest emails on {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody worth reading twice.",
                        "Response": "...Good~ Read me instead~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "My family.",
                        "Response": "...Family~? Okay~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who misses me.",
                        "Response": "MISSES you?! I miss you MORE!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Read me your last {app} email out loud~! Every word!",
                "Answers": [
                    {
                        "Text": "Every single word.",
                        "Response": "Hehe~ Read the mushy parts slow~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's boring.",
                        "Response": "...Boring is fine~ It's your voice~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Out loud? No way.",
                        "Response": "Why not?! Who's it from?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Read fast, then come back to me~",
            "{spent} in {app}~ I could watch you read all day.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Some emails really matter.",
            "Question": "What's the most important email you've gotten on {app}?",
            "Answers": [
                {
                    "Text": "Nothing compared to you.",
                    "Response": "Good. I'm more important.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A job thing.",
                    "Response": "A job. Serious stuff.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One that changed everything.",
                    "Response": "Changed what? From who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some emails sit unopened forever.",
            "Question": "Is there one in {app} you've been avoiding?",
            "Answers": [
                {
                    "Text": "A few. They're boring.",
                    "Response": "Boring. Or scary?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One from someone I miss.",
                    "Response": "Someone you miss? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I'm not scared of my inbox.",
                    "Response": "Good. Be scared of me instead.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Emails can be so dramatic~",
            "Question": "What's the weirdest email you ever got on {app}~?",
            "Answers": [
                {
                    "Text": "Nothing weirder than this.",
                    "Response": "Hehe~ I'm the weirdest~ Thank you~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A prince asking for money.",
                    "Response": "A prince~? Hehe~ Don't send him anything~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A love letter, honestly.",
                    "Response": "A LOVE letter?! From who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has an email they reread~",
            "Question": "Is there one on {app} you read more than once~?",
            "Answers": [
                {
                    "Text": "A nice one from a teacher.",
                    "Response": "A teacher~? That's sweet~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One from someone special.",
                    "Response": "SPECIAL?! You reread it?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. Emails are boring.",
                    "Response": "Hehe~ Boring~ Good~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Emails can be so romantic~",
            "Question": "Have you ever written a long one to someone you liked~?",
            "Answers": [
                {
                    "Text": "Only in my head, to you.",
                    "Response": "Hehe~ Say it out loud, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Once, a long time ago.",
                    "Response": "Once~? Hmm~ Who~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah. A really long one.",
                    "Response": "REALLY long?! To WHO?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your inbox has so many names~",
            "Question": "Is there one on {app} that makes you smile when you see it~?",
            "Answers": [
                {
                    "Text": "My best friend's.",
                    "Response": "Your best friend's~? Okay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None like yours.",
                    "Response": "Hehe~ Mine's the best~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "One. Every time.",
                    "Response": "EVERY time?! Whose?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People write emails when they can't say it out loud.",
            "Question": "...Is there something you'd only tell me in writing?",
            "Answers": [
                {
                    "Text": "That I really like you.",
                    "Response": "...You could say it out loud.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "...I'd read anything you wrote.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "That I want a break from you.",
                    "Response": "...You just said it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Some emails never get an answer.",
            "Question": "...Is that what I am to you? Unanswered?",
            "Answers": [
                {
                    "Text": "Sometimes, I guess.",
                    "Response": "...Sometimes is a lot.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Kind of, yeah.",
                    "Response": "...Fine. I'll stop writing.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. I always answer you.",
                    "Response": "...You do. I'll remember.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "That mail app has a whole list of people.",
            "Question": "Who on {app} do you write back the fastest?!",
            "Answers": [
                {
                    "Text": "Nobody. I'm slow at everything.",
                    "Response": "...Stay slow.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My family.",
                    "Response": "...Family can write. Nobody else.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "One person. Always fast.",
                    "Response": "ALWAYS?! WHO?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Emails stay forever.",
            "Question": "What have you written that you'd be scared for me to read?!",
            "Answers": [
                {
                    "Text": "Nothing at all. Go ahead.",
                    "Response": "...I'm reading.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Some boring stuff.",
                    "Response": "...Boring. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Plenty.",
                    "Response": "THEN I'LL READ ALL OF IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
