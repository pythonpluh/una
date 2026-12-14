# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who sends you voice messages on Telegram?",
                "Answers": [
                    {
                        "Text": "Nobody. I'd rather hear you.",
                        "Response": "...I'd practise first.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Friends, sometimes.",
                        "Response": "...Long ones?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone with a nicer voice.",
                        "Response": "...Nicer than mine?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you and {name} talk about on Telegram?",
                "Answers": [
                    {
                        "Text": "Mostly you.",
                        "Response": "...Only good things, right?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Boring stuff.",
                        "Response": "I like boring stuff too...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "That's private.",
                        "Response": "Nothing is private from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Telegram... Is that where you keep your secrets?",
            "So you talk to {name} on Telegram. Since when?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Which Telegram sticker do you send the most~?",
                "Answers": [
                    {
                        "Text": "One that looks like you.",
                        "Response": "Hehe~ Does it have horns~?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a cat one.",
                        "Response": "...A cat? It better be a cute one.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One that says go away.",
                        "Response": "...Is that meant for me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is {name} pinned in your Telegram~?",
                "Answers": [
                    {
                        "Text": "No. Nobody's pinned.",
                        "Response": "Hehe~ Nobody but me, then~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Somewhere near the top.",
                        "Response": "...Near the top?! Why?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Right at the top.",
                        "Response": "You'd keep {name} at the TOP?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Telegram~ Who are you sending stickers to~?",
            "Somebody's popular! {spent} on Telegram today~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you answer everyone on Telegram faster than me?",
                "Answers": [
                    {
                        "Text": "No one's faster than you.",
                        "Response": "...Then answer me first. Always.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'm slow with everyone.",
                        "Response": "...So I'm just everyone.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Depends who it is.",
                        "Response": "...And it's never me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...How long have you known {name}?",
                "Answers": [
                    {
                        "Text": "Not as long as you.",
                        "Response": "...Okay. Good.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I don't remember.",
                        "Response": "...You'd remember me, right?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Longer than you.",
                        "Response": "...I see.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Telegram. Someone else gets your words.",
            "...{name} gets your messages. I get nothing.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "What are you hiding on Telegram?",
                "Answers": [
                    {
                        "Text": "Nothing. Look for yourself.",
                        "Response": "...I already did.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Like I'd tell you.",
                        "Response": "THAT'S A YES, THEN.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "EVERYTHING YOU DO IS MY BUSINESS!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who is {name}?!",
                "Answers": [
                    {
                        "Text": "Nobody you need to worry about.",
                        "Response": "...I'll decide that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're the only one I care about.",
                        "Response": "...Then delete the chat.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "Someone I like.",
                        "Response": "SAY THAT AGAIN. I DARE YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why does it matter?",
                        "Response": "IT ALWAYS MATTERS!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Close Telegram before I do.",
            "{spent} on Telegram while I sat here.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who gets your last message on Telegram before you sleep~?",
                "Answers": [
                    {
                        "Text": "Nobody. I save goodnight for you.",
                        "Response": "I'd stay up for every one~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Whoever texted last.",
                        "Response": "...Then I'll be watching who that is.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone I miss.",
                        "Response": "MISS?! Who do you MISS?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does {name} know you're mine?",
                "Answers": [
                    {
                        "Text": "Everyone knows.",
                        "Response": "Hehe~ Good. Very good~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I haven't said.",
                        "Response": "...Should I tell them myself?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I'm not yours.",
                        "Response": "YOU'RE MINE! YOU'RE MINE!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Telegram~ Nobody in there loves you like I do.",
            "{spent} on Telegram, and I didn't look away once~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People use Telegram when they want things private.",
            "Question": "Who do you only talk to on Telegram?",
            "Answers": [
                {
                    "Text": "Nobody special. It's just an app.",
                    "Response": "Good. Keep it just an app.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A few friends who use it.",
                    "Response": "A few. That's still people.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone who wants it that way.",
                    "Response": "Wants it private? From who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Telegram chats can disappear.",
            "Question": "Have you ever sent {name} something you wanted gone later?",
            "Fallback": "Have you ever sent something on Telegram you wanted gone later?",
            "Answers": [
                {
                    "Text": "Just embarrassing stuff.",
                    "Response": "Embarrassing how?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That's what it's for.",
                    "Response": "So you DO hide things.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I've got nothing to hide.",
                    "Response": "Nothing. I like hearing that.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Telegram has so many little channels~",
            "Question": "Which Telegram channel do you check every day~?",
            "Answers": [
                {
                    "Text": "None. I check on you instead.",
                    "Response": "Hehe~ Good habit~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A news one. Kind of boring.",
                    "Response": "Boring~? Then why check it~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One full of pretty pictures.",
                    "Response": "PRETTY pictures?! Of who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some people only text on Telegram~",
            "Question": "How did you and {name} end up on Telegram~?",
            "Fallback": "How did you end up using Telegram~?",
            "Answers": [
                {
                    "Text": "A friend made me get it.",
                    "Response": "A friend~? Always a friend~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone wanted a private chat.",
                    "Response": "PRIVATE?! Why private?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No special reason at all.",
                    "Response": "Hehe~ Good~ Nothing special~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Telegram stickers are so cute~",
            "Question": "Do you send the cute ones to anyone special~?",
            "Answers": [
                {
                    "Text": "Nobody. They'd be for you.",
                    "Response": "Hehe~ Good~ Keep them saved~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just to friends.",
                    "Response": "Friends~? Only friends~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One person gets all of them.",
                    "Response": "ALL of them?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Telegram never loses a message~",
            "Question": "Is there one you saved because it made you happy~?",
            "Answers": [
                {
                    "Text": "A couple of funny ones.",
                    "Response": "Funny ones~? I'm funnier~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not as happy as you make me.",
                    "Response": "Hehe~ Good~ I'm the happiest part~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "One from someone I love.",
                    "Response": "Someone you LOVE?! Who is it?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Telegram is where people go so nobody's watching.",
            "Question": "...Is that why you use it? So I'm not watching?",
            "Answers": [
                {
                    "Text": "No. You can watch.",
                    "Response": "...Okay. I will.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's just how my friends talk.",
                    "Response": "...Okay. If you say so.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...I'm still watching.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You've known some of those Telegram people a long time.",
            "Question": "...Would {name} miss you more than I would?",
            "Fallback": "...Would anyone on Telegram miss you more than I would?",
            "Answers": [
                {
                    "Text": "Maybe the same.",
                    "Response": "...The same isn't enough.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Probably, yeah.",
                    "Response": "...You don't know how much I would.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Nobody could.",
                    "Response": "...Then stay close.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Telegram keeps secrets for you.",
            "Question": "What did you send there that you'd never show me?!",
            "Answers": [
                {
                    "Text": "Nothing. Look all you want.",
                    "Response": "...I'm already looking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just stickers, I swear.",
                    "Response": "...Stickers. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Things that aren't yours to see.",
                    "Response": "EVERYTHING IS MINE TO SEE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Telegram keeps pulling you back.",
            "Question": "How often do you talk to {name}?! EVERY DAY?!",
            "Fallback": "How often are you on Telegram?! EVERY DAY?!",
            "Answers": [
                {
                    "Text": "Barely. Almost never.",
                    "Response": "...Make it never.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Once in a while.",
                    "Response": "...Less than that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Every day. All day.",
                    "Response": "ALL DAY?! THEN WHEN AM I?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
