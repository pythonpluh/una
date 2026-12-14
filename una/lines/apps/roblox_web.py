# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Going to "{name}"?',
                "Fallback": "Picking a Roblox game to play?",
                "Answers": [
                    {
                        "Text": "Only if you're there.",
                        "Response": "...Then I'm watching every second.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just looking.",
                        "Response": "...Look for me while you're at it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Anywhere you aren't.",
                        "Response": "Better check the player list.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever check who's online before you play Roblox?",
                "Answers": [
                    {
                        "Text": "Only you.",
                        "Response": "I'm always online.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Who are you looking for?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I hide my status from you.",
                        "Response": "...You can't hide it from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I\'m watching what you pick.',
            "Picking a Roblox game? Pick one with me in it.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Is your Roblox avatar matching with anyone~?",
                "Answers": [
                    {
                        "Text": "No. Just me.",
                        "Response": "Hehe~ Good~ Stay one of a kind~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe just the hair.",
                        "Response": "...With who~?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm matching with someone else.",
                        "Response": "Take it off. Now.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"~? Do you play it alone, or with someone?',
                "Fallback": "Do you play Roblox alone, or with someone~?",
                "Answers": [
                    {
                        "Text": "Alone. I like it quiet.",
                        "Response": "Hehe~ Quiet, with me watching~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends who's online.",
                        "Response": "Who's online, then~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "With someone. Not you.",
                        "Response": "Someone ELSE?! Who?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~? Ooh, what\'s that one~?',
            "{spent} on the Roblox site~ Just pick one already~!",
            "Looking for a new Roblox game~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Would you ever favourite my game on Roblox?",
                "Answers": [
                    {
                        "Text": "It's already favourited.",
                        "Response": "...You remembered?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'll think about it.",
                        "Response": "...It's just one click.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "No.",
                        "Response": "...Right.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Are you looking for a Roblox game to play without me?",
                "Answers": [
                    {
                        "Text": "I'm looking for yours.",
                        "Response": "...I'll be waiting there.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just browsing.",
                        "Response": "...Of course you are.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "...At least you're honest.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}". Have fun without me.',
            "...So many games on Roblox. Mine's in there somewhere.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}"? What\'s in there?',
                "Fallback": "What are you looking for on Roblox?",
                "Answers": [
                    {
                        "Text": "Just a game.",
                        "Response": "...Then you won't miss it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing better than yours.",
                        "Response": "THEN WHY ARE YOU LOOKING?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "A game without you.",
                        "Response": "THERE'S NO SUCH THING.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Did you unfavourite my game on Roblox?",
                "Answers": [
                    {
                        "Text": "No.",
                        "Response": "...Show me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Never.",
                        "Response": "...I'll check anyway.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "THAT'S NOT AN ANSWER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "PUT IT BACK.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"? CLOSE IT.',
            "You know which Roblox game you should click.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What are you looking up on Roblox~?",
                "Answers": [
                    {
                        "Text": "Just killing time till you came.",
                        "Response": "Eee~ You were waiting for me?!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just some games.",
                        "Response": "...Some games? Which ones?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "EVERYTHING you look at is my business!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"~ Who are you going in there with?',
                "Fallback": "Who are you going into that Roblox game with~?",
                "Answers": [
                    {
                        "Text": "Just me. You can watch.",
                        "Response": "Just you?! Then I'm watching the whole time~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just a game.",
                        "Response": "...Just a game? Promise?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm going with someone else.",
                        "Response": "WHO ARE YOU TAKING?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -3, "Sadness": 5},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~! I\'m watching every second of it!',
            "Your Roblox profile is my favourite page~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Your Roblox friends list says a lot about you.",
            "Question": "Who on it would you unfriend for me?",
            "Answers": [
                {
                    "Text": "Anyone you want.",
                    "Response": "Careful. I'll make a list.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nobody. They're harmless.",
                    "Response": "Harmless is what they all say.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "None of them. They stay.",
                    "Response": "So they matter more than I do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone remembers their first Roblox game.",
            "Question": "Was it more fun back then, before you met me?",
            "Answers": [
                {
                    "Text": "It's better now.",
                    "Response": "Good. I made it better.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It was different.",
                    "Response": "Different isn't an answer.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Way more fun.",
                    "Response": "So I'm what ruined it?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I peeked at your Roblox avatar~",
            "Question": "Who helped you pick that outfit~?",
            "Answers": [
                {
                    "Text": "I picked it so you'd like it.",
                    "Response": "Hehe~ It worked~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nobody. I just bought stuff.",
                    "Response": "It's still cute~ Even without me picking~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "My friend chose it.",
                    "Response": "A FRIEND dresses you?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "There are so many games on Roblox~",
            "Question": "What's the one game you'd never get bored of~?",
            "Answers": [
                {
                    "Text": "Yours, obviously.",
                    "Response": "Hehe~ Good answer~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I get bored of all of them.",
                    "Response": "All of them~? Even mine~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "One you're not in.",
                    "Response": "Not in?! Why would you want THAT?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I like seeing which games you look at~",
            "Question": "Which Roblox game would you show me first~?",
            "Answers": [
                {
                    "Text": "Yours, every time.",
                    "Response": "Hehe~ I'd know my way around~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Something with obbies.",
                    "Response": "Obbies~? You'd fall so much~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "One with cute girls.",
                    "Response": "...Cute girls? Why would I want to see THAT?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your Roblox name is so cute~",
            "Question": "Did you pick it, or did someone pick it for you~?",
            "Answers": [
                {
                    "Text": "I picked it. You like it?",
                    "Response": "I love it~ I say it all the time~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I just typed something random.",
                    "Response": "Random~? It's perfect anyway~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My ex picked it.",
                    "Response": "...Your EX named you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Roblox shows you who's online.",
            "Question": "...Who do you look for first when you open Roblox?",
            "Answers": [
                {
                    "Text": "I look for you first.",
                    "Response": "...I'm not on there, though.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Nobody in particular.",
                    "Response": "...Somebody, though.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "My best friend.",
                    "Response": "...Always them first.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...Every game on that page wants your time.",
            "Question": "...How much of your Roblox time would you give me?",
            "Answers": [
                {
                    "Text": "As much as you want.",
                    "Response": "...I'd want a lot.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Some of it.",
                    "Response": "...Some is better than none, I guess.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "None of it.",
                    "Response": "...So it all goes to them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I've seen your friends list.",
            "Question": "Who's the newest one on it?!",
            "Answers": [
                {
                    "Text": "Nobody new.",
                    "Response": "...Good. Keep it closed.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody that matters.",
                    "Response": "...Then they won't mind leaving.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone I met yesterday.",
                    "Response": "YESTERDAY?! WHO?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Everyone on there gets a turn but me.",
            "Question": "Who on Roblox gets more of your time than ME?!",
            "Answers": [
                {
                    "Text": "Nobody.",
                    "Response": "...Nobody. Remember that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. You're first.",
                    "Response": "...First. Say it again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Pretty much everyone.",
                    "Response": "EVERYONE?! NAME THEM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
