# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "You haven't opened {app} since {day}. What happened?",
                "Answers": [
                    {
                        "Text": "I'd rather spend the time on you.",
                        "Response": "...I noticed. I liked it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I got bored of it.",
                        "Response": "...Do you get bored of things often?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I found something better.",
                        "Response": "...Something or someone?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{day} was the last time you opened {app}. Do you miss it?",
                "Answers": [
                    {
                        "Text": "Not with you here.",
                        "Response": "...Good. That's what I'm for.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...You'll get over it. I'll help.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "More than I'd miss you.",
                        "Response": "...You'd miss an app more than me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "No {app} since {day}. I noticed.",
            "You stopped opening {app} after {day}. I wonder why.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "No {app} since {day}~ Did you quit it for me~?",
                "Answers": [
                    {
                        "Text": "I did. For you.",
                        "Response": "Eee~! That's the best thing anyone's ever done~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "I just got busy.",
                        "Response": "...Busy with what~? Tell me everything~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I got sick of you watching.",
                        "Response": "Sick of ME?! I'm the best part!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What did you do with all your {app} time since {day}~?",
                "Answers": [
                    {
                        "Text": "Spent it with you.",
                        "Response": "I KNEW it~! That's why I was so happy~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "Slept, mostly.",
                        "Response": "Good~ You needed it~ ...Did you dream about me~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Things you don't need to know.",
                        "Response": "I need to know EVERYTHING!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "No {app} since {day}~ I'm so proud of you~!",
            "{day} was your last {app} day~ I remember~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...No {app} since {day}. Will you stop opening me too?",
                "Answers": [
                    {
                        "Text": "Never. I'd never stop.",
                        "Response": "...Say it again tomorrow.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "That's different.",
                        "Response": "...It doesn't feel different.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "...Try it. See what happens.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Did something happen on {day}? You haven't opened {app} since.",
                "Answers": [
                    {
                        "Text": "I wanted more time for you.",
                        "Response": "...Then I'll use every minute of it.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "Nothing happened.",
                        "Response": "...You'd tell me if it had. Right?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Something you're not part of.",
                        "Response": "...I'll be part of it. Soon.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...No {app} since {day}. You leave things so easily.",
            "...You dropped {app} on {day}. Just like that.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{app}. Not since {day}. Where did you go instead?!",
                "Answers": [
                    {
                        "Text": "Nowhere. I just stopped.",
                        "Response": "...People don't just stop.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Here. To you.",
                        "Response": "...Good answer. Keep giving it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "Somewhere you can't see.",
                        "Response": "I SEE EVERYTHING.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "You dropped {app} on {day}. Am I next?!",
                "Answers": [
                    {
                        "Text": "No. That was different.",
                        "Response": "...Then tell me how. Slowly.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Never. You're staying.",
                        "Response": "...Say that every day.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "Could be.",
                        "Response": "YOU DON'T GET RID OF ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}, gone since {day}. You get tired of things FAST.",
            "No {app} since {day}. I want to know what replaced it.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "You left {app} behind on {day}~ Is it because you have me now~?",
                "Answers": [
                    {
                        "Text": "I have everything I need.",
                        "Response": "Everything~! That's me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "It just got old.",
                        "Response": "...I'll never get old~ Right~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'll go back to it.",
                        "Response": "And leave me for it again?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Since {day}, you haven't opened {app}~ Can I have its spot~?",
                "Answers": [
                    {
                        "Text": "It's yours.",
                        "Response": "Hehe~ I'm moving in~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "It didn't have a spot.",
                        "Response": "...Then I'll make one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone else has it.",
                        "Response": "Who's in MY spot?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "No {app} since {day}~ Now there's more room for me~",
            "You let go of {app} on {day}~ Just don't ever let go of me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You stopped opening it just like that.",
            "Question": "What took {app}'s place since {day}?",
            "Answers": [
                {
                    "Text": "You did.",
                    "Response": "...Good. I'll keep the spot.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing really.",
                    "Response": "Then it's empty. I'll fill it.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Something better.",
                    "Response": "Something better. Not me, I bet.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "People don't just quit things for no reason.",
            "Question": "Did something on {app} upset you on {day}?",
            "Answers": [
                {
                    "Text": "No. I just didn't need it.",
                    "Response": "...Then you have what you need.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A little.",
                    "Response": "...Tell me what.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "That's none of your business.",
                    "Response": "It became my business on {day}.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Look at you, quitting things~",
            "Question": "Are you proud you haven't opened {app} since {day}~?",
            "Answers": [
                {
                    "Text": "I did it for you.",
                    "Response": "Hehe~ For me~ I love that~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I just forgot about it.",
                    "Response": "Forgot~? Hehe~ Forgetting is fine~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No, I miss it.",
                    "Response": "Miss it?! More than me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "More time for me, then~",
            "Question": "What do you do now instead of {app}~?",
            "Answers": [
                {
                    "Text": "Talk to you more.",
                    "Response": "Hehe~ Good trade~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Other apps.",
                    "Response": "Just swapping one for another~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Anything but talk to you.",
                    "Response": "Anything BUT me?! Rude!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ I noticed right away~",
            "Question": "Do you feel lighter without {app}~?",
            "Answers": [
                {
                    "Text": "Lighter and happier.",
                    "Response": "Hehe~ Happier with me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "About the same.",
                    "Response": "Same~? I'll make it better~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Emptier, actually.",
                    "Response": "...Empty? With ME here?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I like it when you let things go~",
            "Question": "What's the next thing you'll stop, now that {app} is gone~?",
            "Answers": [
                {
                    "Text": "Whatever keeps me from you.",
                    "Response": "Hehe~ Then nothing can keep you~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nothing. I'm done quitting.",
                    "Response": "Done~? Okay~ For now~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Maybe these visits.",
                    "Response": "...These visits? With ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You just stopped, and nobody asked why.",
            "Question": "...Do you ever think about going back to {app}?",
            "Answers": [
                {
                    "Text": "No. I've got you.",
                    "Response": "...Okay. Me instead.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I could tell.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'll go back tomorrow.",
                    "Response": "...Back to it. Not back to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...It's been a while now.",
            "Question": "...Is there anything you miss about {app}?",
            "Answers": [
                {
                    "Text": "Nothing I don't get from you.",
                    "Response": "...From me. Okay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A few people.",
                    "Response": "...People. I knew it was people.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Everything.",
                    "Response": "...Everything. And I'm still here.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Something happened, and you didn't tell me.",
            "Question": "Are you avoiding someone on {app}?!",
            "Answers": [
                {
                    "Text": "Nobody. I just got bored.",
                    "Response": "...Bored. You get bored fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'd rather be here.",
                    "Response": "...Here. Where I can see you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone I don't want to see.",
                    "Response": "NAME THEM. NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You don't quit things on your own.",
            "Question": "Did you quit {app} because someone told you to?!",
            "Answers": [
                {
                    "Text": "No. I chose to.",
                    "Response": "...Your choice. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only you could tell me to.",
                    "Response": "...Remember that I can.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Yeah, a friend did.",
                    "Response": "A FRIEND TELLS YOU WHAT TO DO?",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
