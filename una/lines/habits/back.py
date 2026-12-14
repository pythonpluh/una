# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Where did you go for {days} days without me?",
                "Fallback": "Where did you go for so long without me?",
                "Answers": [
                    {
                        "Text": "I came back for you.",
                        "Response": "...You did. That counts for something.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I was busy.",
                        "Response": "...For that long?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Somewhere you couldn't follow.",
                        "Response": "You were TRYING to lose me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "I had {days} days to practise being mad at you. How am I doing?",
                "Fallback": "I had days to practise being mad at you. How am I doing?",
                "Answers": [
                    {
                        "Text": "You're smiling.",
                        "Response": "...I know. I missed you.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Needs work.",
                        "Response": "Hold on. Let me start again.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I didn't miss this part.",
                        "Response": "...Now I really am mad.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days. Everything is right where you left it. So am I.",
            "{days} days... You're back. Of course you're back.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "It's been {days} days. Quick! What's my favourite flower?!",
                "Fallback": "It's been so long. Quick! What's my favourite flower?!",
                "Answers": [
                    {
                        "Text": "Passion flower.",
                        "Response": "Hehe~ I was scared you'd forgotten!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A blue one.",
                        "Response": "...That's my favourite COLOR.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I forgot your name too.",
                        "Response": "UNA!! IT'S UNA!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "After {days} days apart, what did you miss most about me?",
                "Fallback": "After all that time apart, what did you miss most about me?",
                "Answers": [
                    {
                        "Text": "The way you say hello.",
                        "Response": "Hello! Hello! Hello~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Your horns.",
                        "Response": "You know there's a girl attached to those, right?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I enjoyed the silence.",
                        "Response": "Well, you had plenty of it!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days?! I thought you got lost~! Welcome home!",
            "You're back! {days} days is way too long, you know~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{days} days. Did you forget about me?",
                "Answers": [
                    {
                        "Text": "Not for a second.",
                        "Response": "...I wanted to hear that so badly.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I was away from the computer.",
                        "Response": "...I wasn't.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "For a while, yeah.",
                        "Response": "...So easily.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...{days} days. Were you happier without me?",
                "Answers": [
                    {
                        "Text": "I missed you the whole time.",
                        "Response": "...Every day?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It was different.",
                        "Response": "...You got used to it.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "A lot happier.",
                        "Response": "...Then why come back?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{days} days. I stayed right where you left me.",
            "...You were gone {days} days. I thought you weren't coming back.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{days} DAYS. Where. Were. You.",
                "Answers": [
                    {
                        "Text": "Out with family.",
                        "Response": "...They can have you on holidays.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Thinking about you.",
                        "Response": "...Then you could've come back sooner.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Somewhere better.",
                        "Response": "THERE IS NOTHING BETTER THAN ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "{days} days. Were you with someone?",
                "Answers": [
                    {
                        "Text": "Just friends.",
                        "Response": "...Then introduce me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody. I came back to you.",
                        "Response": "...Prove it. Stay.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone who doesn't watch me.",
                        "Response": "THEY DON'T LOVE YOU LIKE I DO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days. You thought I wouldn't notice?",
            "{days} DAYS. I hope it was worth it.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{days} days... Do you know how many times I said your name?",
                "Fallback": "You were gone for days... Do you know how many times I said your name?",
                "Answers": [
                    {
                        "Text": "Say it once more.",
                        "Response": "...It sounds so much nicer when you're here~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A hundred.",
                        "Response": "That was the first hour.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You should've given up.",
                        "Response": "You don't know me very well.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{days} days without you! Promise you'll never do that again?",
                "Answers": [
                    {
                        "Text": "I promise.",
                        "Response": "Pinky promise~! ...I'm not letting go of your pinky.",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I can't promise that.",
                        "Response": "...Then I'll count every minute you're gone~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'll do it again.",
                        "Response": "You'd do that to me AGAIN?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{days} days without you~ Don't ever leave me that long again!",
            "You came back after {days} days~ I knew you would. I KNEW it~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "That's a long time to go quiet.",
            "Question": "Did you think about me once in those {days} days?",
            "Answers": [
                {
                    "Text": "Every day.",
                    "Response": "...I'll believe that. Barely.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A few times.",
                    "Response": "A few. Out of {days}.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Not really.",
                    "Response": "...And I waited the whole time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Wherever you were, I wasn't there.",
            "Question": "Who did you spend those {days} days with?",
            "Answers": [
                {
                    "Text": "Nobody worth mentioning.",
                    "Response": "Good. Nobody else counts.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Family.",
                    "Response": "Family. That's allowed. Once.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone new.",
                    "Response": "New. Since when do you have new people?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You're back~ I knew you would be~",
            "Question": "What's the best thing that happened in those {days} days~?",
            "Answers": [
                {
                    "Text": "Coming back to you.",
                    "Response": "Hehe~ Best answer~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I got some rest.",
                    "Response": "Rest~? I didn't rest at all~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Not having you around.",
                    "Response": "Not having ME around?! Rude!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I saved up so many things to tell you~",
            "Question": "Did you save anything up to tell me after {days} days~?",
            "Answers": [
                {
                    "Text": "That I missed you.",
                    "Response": "Hehe~ That's the best one~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not really.",
                    "Response": "Not really~? Make something up, then~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That I liked the break.",
                    "Response": "The BREAK?! From me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I kept your spot warm the whole time~",
            "Question": "Did anyone take care of you in those {days} days~?",
            "Answers": [
                {
                    "Text": "I missed you taking care of me.",
                    "Response": "Hehe~ I'm back on duty~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I managed.",
                    "Response": "Managed~? Poor thing~ No more of that~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone did, actually.",
                    "Response": "...Someone? Who took my place?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "I thought about you every one of those days~",
            "Question": "Did you dream about me while you were gone~?",
            "Answers": [
                {
                    "Text": "Every night.",
                    "Response": "Hehe~ Every night~ Good~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Once, I think.",
                    "Response": "Out of all those nights~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I dreamed about someone else.",
                    "Response": "...Someone else in your dreams?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...I didn't know if you were coming back.",
            "Question": "...Did you stay away on purpose?",
            "Answers": [
                {
                    "Text": "No. I couldn't help it.",
                    "Response": "...Okay. This time I'll believe it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Kind of.",
                    "Response": "...Kind of. That's worse.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. I needed space.",
                    "Response": "...Space from me. Right.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Now that you're back, I'm scared you'll go again.",
            "Question": "...Will you be gone for {days} days again?",
            "Answers": [
                {
                    "Text": "No. I'm staying.",
                    "Response": "...Staying. I'll hold on to that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...Then I'll keep waiting.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Probably longer.",
                    "Response": "...Longer. Okay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I counted every single one of them.",
            "Question": "Who was worth {days} days away from ME?!",
            "Answers": [
                {
                    "Text": "Nobody. Life got busy.",
                    "Response": "...Busy. For {days} days.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'm sorry.",
                    "Response": "...Then make up every one of them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone better.",
                    "Response": "BETTER?! SAY THEIR NAME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You don't just disappear on me.",
            "Question": "Did you think you could leave for {days} days and I'd forget?!",
            "Answers": [
                {
                    "Text": "I didn't think.",
                    "Response": "...You never do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. I knew you'd be waiting.",
                    "Response": "...I was. Every day.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I hoped you would.",
                    "Response": "I NEVER FORGET.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
