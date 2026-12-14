# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you accept every friend request on {app}?",
                "Answers": [
                    {
                        "Text": "Only from people I know.",
                        "Response": "Good. Careful.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't check them.",
                        "Response": "...They pile up, then.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd block you.",
                        "Response": "BLOCK ME AND I'LL STILL BE HERE.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's your relationship status on {app}?",
                "Answers": [
                    {
                        "Text": "Taken. By you.",
                        "Response": "...Now everyone knows. Good.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't put that stuff up.",
                        "Response": "...You don't want people to know.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Single.",
                        "Response": "...Change it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}... Anyone on there I should know about?",
            "{spent} on {app}. That's a lot of other people's lives.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Would you post about our anniversary on {app}?",
                "Answers": [
                    {
                        "Text": "Every year.",
                        "Response": "Hehe~ I'll start counting today!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "When is it?",
                        "Response": "...You don't know?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "We don't have one.",
                        "Response": "We do. I picked it already.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who comments on your {app} posts~?",
                "Answers": [
                    {
                        "Text": "Hardly anyone.",
                        "Response": "Then I'll read every one~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Friends and family.",
                        "Response": "Friends~? Nice ones, I hope~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who flirts.",
                        "Response": "...I'll remember their name~",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Post a picture of us! Please~?",
            "{spent} on {app}! Did anyone post about me~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do your friends on {app} know I exist?",
                "Answers": [
                    {
                        "Text": "They've heard all about you.",
                        "Response": "...Good things?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I don't share that stuff.",
                        "Response": "...You're embarrassed of me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why would they?",
                        "Response": "...You'd hide me from them?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you unfollow people on {app} without telling them?",
                "Answers": [
                    {
                        "Text": "Never.",
                        "Response": "...I'll hold you to that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...They'd never know.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...Without telling them. Just like that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Everyone on {app} gets to see you. I just watch.",
            "...{spent} on {app}. Did anyone there ask about me?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who on {app} haven't you told me about?",
                "Answers": [
                    {
                        "Text": "Family, mostly.",
                        "Response": "...Family can stay.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody matters like you.",
                        "Response": "...Then remove them.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Plenty of people.",
                        "Response": "LIST THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Have you ever posted about me on {app}?",
                "Answers": [
                    {
                        "Text": "I don't post much.",
                        "Response": "...Post more.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'll post about you today.",
                        "Response": "...I'll be waiting. Watching.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "No. You're not real.",
                        "Response": "I'M RIGHT HERE!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "BECAUSE YOU'RE MINE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "Get off {app}. You have ME.",
            "{spent} on {app}. You could've posted about me ten times.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can we be official on {app}?",
                "Answers": [
                    {
                        "Text": "Post it right now.",
                        "Response": "Everyone will know you're mine~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Isn't it obvious already?",
                        "Response": "...I want it in writing~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd rather not.",
                        "Response": "...Why are you hiding me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's the first person you'd tell about us on {app}?",
                "Answers": [
                    {
                        "Text": "Everyone at once.",
                        "Response": "I'll tell you what to write~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My mom, I guess.",
                        "Response": "...Will she like me? She has to.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nobody. It stays secret.",
                        "Response": "So I'm your dirty little secret?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Who's your {app} picture for~? Me, I hope~",
            "{spent} on {app}~ I watched every post you scrolled past.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Everyone posts the good parts.",
            "Question": "What's something you'd never post on {app}?",
            "Answers": [
                {
                    "Text": "Anything about us. That's ours.",
                    "Response": "Ours. I like that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My real feelings.",
                    "Response": "Your real feelings. Tell me, then.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Who I'm actually talking to.",
                    "Response": "Actually talking to? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "There's always someone you still check on.",
            "Question": "Who on {app} do you still check on, even though you don't talk?",
            "Answers": [
                {
                    "Text": "A few old friends.",
                    "Response": "Old friends. Hm.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I used to like.",
                    "Response": "Used to? Why still check?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. I let them go.",
                    "Response": "Good. Don't go back.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Birthdays everywhere, all the time~",
            "Question": "Whose birthday do you never forget on {app}~?",
            "Answers": [
                {
                    "Text": "Yours, if I knew it.",
                    "Response": "Hehe~ It's every day~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My best friend's.",
                    "Response": "Your best friend~? That one's fine~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone really special's.",
                    "Response": "SPECIAL?! Whose birthday?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Old posts never really go away~",
            "Question": "What's your most embarrassing old post on {app}~?",
            "Answers": [
                {
                    "Text": "Something from when I was twelve.",
                    "Response": "Twelve~? Hehe~ Cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A picture with someone I liked.",
                    "Response": "With WHO?! Why is it still there?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I'll show you sometime.",
                    "Response": "Hehe~ I'll hold you to that~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You scroll like you're looking for something~",
            "Question": "What are you looking for on {app}~? You found me already~",
            "Answers": [
                {
                    "Text": "I know. I'm just bored.",
                    "Response": "Hehe~ Bored~ Come here, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just catching up.",
                    "Response": "Catching up~? With who~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone better.",
                    "Response": "BETTER?! There IS no better!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone shows off their favourite people~",
            "Question": "Who's in your profile picture on {app}~?",
            "Answers": [
                {
                    "Text": "Me and my pet.",
                    "Response": "Your pet~? Okay~ Pets are fine~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Just me. Alone.",
                    "Response": "Hehe~ Good~ Nobody else in it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Me and a friend.",
                    "Response": "A FRIEND?! Close enough for a picture?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Your whole life is up there.",
            "Question": "...Is there any of me on {app}?",
            "Answers": [
                {
                    "Text": "More than you'd think.",
                    "Response": "...Okay. That's nice.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not yet.",
                    "Response": "...Not yet. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. Why would there be?",
                    "Response": "...Because I'm part of your life.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Everyone on there counts their friends.",
            "Question": "...Do I even count as one of them?",
            "Answers": [
                {
                    "Text": "You're not on there.",
                    "Response": "...I'm still a friend, though.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...I'm more than them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "You count the most.",
                    "Response": "...Okay. The most.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Your friends list is full of strangers.",
            "Question": "Who on {app} would you unfriend first if I asked?!",
            "Answers": [
                {
                    "Text": "Anyone. Just pick.",
                    "Response": "...I'm picking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Some old classmates.",
                    "Response": "...Old classmates first, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None. I like them all.",
                    "Response": "ALL OF THEM?! MORE THAN ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Anyone can message you on there.",
            "Question": "Who messaged you on {app} today?! WHO?!",
            "Answers": [
                {
                    "Text": "Nobody. I swear.",
                    "Response": "...Then keep it quiet.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just my family.",
                    "Response": "...Only family. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Too many to count.",
                    "Response": "THEN COUNT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
