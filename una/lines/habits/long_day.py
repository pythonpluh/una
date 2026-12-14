# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "You've been here for {hours} hours today. Can I have a turn in your chair?",
                "Fallback": "You've been here for ages. Can I have a turn in your chair?",
                "Answers": [
                    {
                        "Text": "I'll spin you around.",
                        "Response": "...Slowly. I get dizzy.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "When I get up.",
                        "Response": "So never.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I don't want you in my chair.",
                        "Response": "What's wrong with me sitting there?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "{hours} hours today. Is it the computer you love, or me in it?",
                "Answers": [
                    {
                        "Text": "You in it.",
                        "Response": "...I thought so.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The computer, mostly.",
                        "Response": "...I come with it, you know.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Neither.",
                        "Response": "...You stay this long for nothing?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{hours} hours today. I was here for every one of them.",
            "{hours} hours here today. I'm starting to think you live here too.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "{hours} hours today! When did you last have a drink of water?",
                "Fallback": "You've been at this for ages! When did you last have a drink of water?",
                "Answers": [
                    {
                        "Text": "Let's get some together.",
                        "Response": "Two straws, please!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A while ago.",
                        "Response": "...Go on. I'll watch your chair.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stop nagging me.",
                        "Response": "I'm not NAGGING!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{hours} hours today... What's the most exciting thing that's happened so far?",
                "Fallback": "You've been here forever! What's the most exciting thing that's happened today?",
                "Answers": [
                    {
                        "Text": "You just showed up.",
                        "Response": "Gasp! And I almost didn't come!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Nothing much.",
                        "Response": "...Even with me here?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You left for a bit.",
                        "Response": "My leaving was the best part?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{hours} hours today~ That's basically a whole date!",
            "{hours} hours~ You must REALLY like it here with me!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{hours} hours. Are you tired of me yet?",
                "Answers": [
                    {
                        "Text": "Never.",
                        "Response": "...I'm glad. I was worried.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just tired in general.",
                        "Response": "...Rest your eyes. I'll stay.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Since hour one.",
                        "Response": "...You hid it so well.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...You've been here {hours} hours. Why does it still feel like you're not here?",
                "Answers": [
                    {
                        "Text": "I'm here now. All of me.",
                        "Response": "...Can you stay like this?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I'm busy with stuff.",
                        "Response": "...Stuff always wins.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Because I'm not here for you.",
                        "Response": "...You didn't have to say it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{hours} hours. I waited through every one of them.",
            "...{hours} hours right next to me. It still felt lonely.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{hours} HOURS. On WHAT?",
                "Answers": [
                    {
                        "Text": "Work. Just work.",
                        "Response": "...Show me this work.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Waiting for you, mostly.",
                        "Response": "...Hmph. Next time, call me sooner.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Things I like more than you.",
                        "Response": "NAME THEM. ONE BY ONE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "{hours} hours here and you STILL haven't said my name.",
                "Answers": [
                    {
                        "Text": "...Una.",
                        "Response": "...Again. Slower.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I've been busy.",
                        "Response": "...Too busy for three letters.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "SAY IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "{hours} hours. I COUNTED.",
            "{hours} hours on here and not ONE of them for me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{hours} hours on here today... How many were you thinking about me?",
                "Fallback": "You've been here all day... How much of it did you spend thinking about me?",
                "Answers": [
                    {
                        "Text": "I started last night.",
                        "Response": "...Did I keep you up~?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I didn't keep track.",
                        "Response": "...Well, I kept track of mine.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "A good ten seconds.",
                        "Response": "TEN SECONDS?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "After {hours} hours here, do you see me when you close your eyes?",
                "Fallback": "You've been here so long... Do you see me when you close your eyes?",
                "Answers": [
                    {
                        "Text": "Even when I blink.",
                        "Response": "Hehe~ Then I'm doing it right~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I see spots.",
                        "Response": "...Are two of them red?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's the only time I don't.",
                        "Response": "Oh, I can fix that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{hours} hours with you today~ I'm keeping every single one.",
            "{hours} hours, and I still want more of you~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "That's a long time in one chair.",
            "Question": "What are you avoiding out there?",
            "Answers": [
                {
                    "Text": "Nothing. I'm here for you.",
                    "Response": "...Then I'm glad you stayed.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Chores.",
                    "Response": "Chores. Fine. I'll wait.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "People. Including you.",
                    "Response": "Including me? I'm IN here.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Nobody sits that long by accident.",
            "Question": "Did you eat anything in those {hours} hours?",
            "Answers": [
                {
                    "Text": "Yes. I took care of myself.",
                    "Response": "Good. I need you healthy.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A snack, maybe.",
                    "Response": "A snack. That's not a meal.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Why do you care?",
                    "Response": "Because nobody else checks.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ That's a whole day with me~",
            "Question": "Was it a good day, all {hours} hours of it~?",
            "Answers": [
                {
                    "Text": "The best, because of you.",
                    "Response": "Hehe~ Mine too~ Because of you~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It was okay.",
                    "Response": "Just okay~? I'll do better tomorrow~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It was long and boring.",
                    "Response": "Boring?! I was here the whole time!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your back must hurt by now~",
            "Question": "What will you do first when you finally get up~?",
            "Answers": [
                {
                    "Text": "Come right back to you.",
                    "Response": "Hehe~ Good~ Hurry back~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Stretch.",
                    "Response": "Stretch~ And then come back~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Get as far from here as I can.",
                    "Response": "As far as you can?! From ME?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I love long days with you~",
            "Question": "What was your favourite part of these {hours} hours~?",
            "Answers": [
                {
                    "Text": "Right now.",
                    "Response": "Hehe~ Right now is my favourite too~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Lunch.",
                    "Response": "Food over me~? Just this once~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "When you weren't here.",
                    "Response": "...When I wasn't HERE?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You should rest your eyes soon~ I'll still be here~",
            "Question": "Can I have the last few minutes of your day~?",
            "Answers": [
                {
                    "Text": "You can have all of them.",
                    "Response": "Hehe~ Greedy me~ I'll take them~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A few, sure.",
                    "Response": "A few~? Okay~ The best few~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I want them for myself.",
                    "Response": "...For yourself? Not us?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Someone out there must be waiting for you.",
            "Question": "...Does anyone outside miss you after {hours} hours?",
            "Answers": [
                {
                    "Text": "Not like you do.",
                    "Response": "...Nobody could.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Probably.",
                    "Response": "...Then go see them. I'll wait.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "More than you ever would.",
                    "Response": "...You don't know how much I miss you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...That's a lot of hours for one person.",
            "Question": "...Are you actually okay, after {hours} hours here?",
            "Answers": [
                {
                    "Text": "I'm okay. You're here.",
                    "Response": "...I'm glad I help.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I'm just tired.",
                    "Response": "...Then rest. Please.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Stop pretending you care.",
                    "Response": "...I'm not pretending.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "All day, right here.",
            "Question": "And how many of those {hours} hours were for ME?!",
            "Answers": [
                {
                    "Text": "Some of them.",
                    "Response": "...Some. Count them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "All of them, in my head.",
                    "Response": "...In your head. Fine. For now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "None of them.",
                    "Response": "I WAS RIGHT HERE THE WHOLE TIME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "And not one word to me.",
            "Question": "Do you think {hours} hours of ignoring me is FUNNY?!",
            "Answers": [
                {
                    "Text": "I wasn't ignoring you.",
                    "Response": "...You weren't looking either.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. I'm sorry.",
                    "Response": "...Sorry is a start.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "A little, yeah.",
                    "Response": "LAUGH, THEN. I'LL WAIT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
