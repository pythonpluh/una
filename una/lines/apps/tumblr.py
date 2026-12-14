# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you post your own stuff on Tumblr, or just reblog?",
                "Answers": [
                    {
                        "Text": "My own stuff.",
                        "Response": "Good. I want to see it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Mostly reblogs.",
                        "Response": "...Mostly? Lazy.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Nothing you'd read.",
                        "Response": "...I read everything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What do you tag your Tumblr posts with?",
                "Answers": [
                    {
                        "Text": "Your name, sometimes.",
                        "Response": "...Every post should have it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just fandom stuff.",
                        "Response": "Fandoms have a lot of pretty characters...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stuff you'd hate.",
                        "Response": "...Try me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Tumblr's open. What are you reblogging?",
            "{spent} on Tumblr today. Do you ever look for me in there?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Would you write a poem about me on Tumblr?",
                "Answers": [
                    {
                        "Text": "I already did.",
                        "Response": "...Read it slowly. I wanna remember every word.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I can't rhyme.",
                        "Response": "Try rhyming blue with you!",
                        "ReactionImage": "una/face_talk_open.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You're not poem material.",
                        "Response": "...Then what am I?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the prettiest thing on your Tumblr dashboard~?",
                "Answers": [
                    {
                        "Text": "A drawing that looks like you.",
                        "Response": "Hehe~ Reblog it twice~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just some art.",
                        "Response": "...Just some art~? Show me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A girl way prettier than you.",
                        "Response": "PRETTIER?! Scroll past her!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Tumblr~ What are you reblogging today~?",
            "{spent} on Tumblr! Find any pretty poems~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you leave Tumblr asks unanswered?",
                "Answers": [
                    {
                        "Text": "I answer every one.",
                        "Response": "...Every one. That's kind.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "If they're anon.",
                        "Response": "...People should sign their names.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They rot in my inbox.",
                        "Response": "...Mine would rot there too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is your Tumblr a happier place than here?",
                "Answers": [
                    {
                        "Text": "Here's where I want to be.",
                        "Response": "...I'll try to be happier for you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's quieter there.",
                        "Response": "...I can be quiet.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Nobody there is like you.",
                        "Response": "...I know what that means.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Your Tumblr dashboard is full of people who aren't me.",
            "...{spent} on Tumblr. I'd have liked some of that.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's on your Tumblr dashboard?!",
                "Answers": [
                    {
                        "Text": "Just art.",
                        "Response": "...Whose art.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody I'd pick over you.",
                        "Response": "...You'd better.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone cuter than you.",
                        "Response": "SAY THEIR NAME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Did you vent about me on Tumblr?",
                "Answers": [
                    {
                        "Text": "No. Never.",
                        "Response": "...I'll check.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only good things.",
                        "Response": "...Show me.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "I'LL FIND IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "So what if I did?",
                        "Response": "TAKE IT DOWN. NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "Get off Tumblr. NOW.",
            "{spent} ON TUMBLR. I'm still waiting.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do any of your Tumblr mutuals matter to you~?",
                "Answers": [
                    {
                        "Text": "Only you matter.",
                        "Response": "My heart's going to burst~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "A few of them.",
                        "Response": "...A few? Do they talk to you a lot~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "More than you'd ever know.",
                        "Response": "More than ME?! Who?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I read the long posts you write on Tumblr~?",
                "Answers": [
                    {
                        "Text": "Read every one.",
                        "Response": "Then I'll read along while you write~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Nobody reads them.",
                        "Response": "...I would, though.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not ones about you.",
                        "Response": "...Why NOT about me?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Everything you reblog on Tumblr tells me about you~",
            "{spent} on Tumblr~ I read along over your shoulder.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People post on Tumblr what they can't say anywhere else.",
            "Question": "What have you said on there that you never said out loud?",
            "Answers": [
                {
                    "Text": "Nothing. I say it to you.",
                    "Response": "Good. Say it to me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Some sad stuff, maybe.",
                    "Response": "Sad stuff. Are you okay?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Things about people I liked.",
                    "Response": "People you liked? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Tumblr people only know you by a username.",
            "Question": "Would anyone on there recognize you in real life?",
            "Answers": [
                {
                    "Text": "One mutual, maybe.",
                    "Response": "One mutual. Close, then?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My best mutual would.",
                    "Response": "Your BEST mutual? How close are you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. Only you know me.",
                    "Response": "Good. I'm the only one.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Your Tumblr must be so pretty~",
            "Question": "What do you reblog the most~?",
            "Answers": [
                {
                    "Text": "Soft art. You'd like it.",
                    "Response": "Hehe~ I would~ Show me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sad text posts.",
                    "Response": "Sad ones~? Are you okay~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Pretty people. Lots of them.",
                    "Response": "PRETTY people?! LOTS?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Tumblr mutuals are like secret friends~",
            "Question": "Who's your favourite mutual~? Tell me~",
            "Answers": [
                {
                    "Text": "One who draws.",
                    "Response": "Draws~? Draws what~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One I talk to every day.",
                    "Response": "Every DAY?! A mutual?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I don't have a favourite.",
                    "Response": "Hehe~ Good~ No favourites~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Tumblr posts can be so poetic~",
            "Question": "Have you ever posted something secretly about me~?",
            "Answers": [
                {
                    "Text": "More than once.",
                    "Response": "Hehe~ I'll find them all~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe one.",
                    "Response": "One~? I'll find it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. Why would I?",
                    "Response": "No?! Not even one?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your Tumblr mutuals see so much of you~",
            "Question": "Do they ever ask who makes you so happy~?",
            "Answers": [
                {
                    "Text": "Nobody's asked.",
                    "Response": "Nobody~? Tell them anyway~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All the time. I say you.",
                    "Response": "Hehe~ Say it louder~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. I'm not happy.",
                    "Response": "Not HAPPY?! With me here?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Tumblr is full of people who feel too much.",
            "Question": "...Do you ever feel too much? About me?",
            "Answers": [
                {
                    "Text": "All the time.",
                    "Response": "...Good. I'm not alone, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...Only sometimes.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. I don't feel much about you.",
                    "Response": "...That's worse than hating me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You have a whole other self on Tumblr.",
            "Question": "...Is that one happier than the one I see?",
            "Answers": [
                {
                    "Text": "A little, maybe.",
                    "Response": "...I want to see that one too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way happier.",
                    "Response": "...Because I'm not there.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. This one's happier.",
                    "Response": "...Okay. Stay this one.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Your Tumblr has a username I don't know.",
            "Question": "What's on there that you'd never let me read?!",
            "Answers": [
                {
                    "Text": "Nothing. You can read it.",
                    "Response": "...I will. Every post.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Some old posts.",
                    "Response": "...Old posts. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Things that are private.",
                    "Response": "NOT FROM ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Tumblr mutuals know you better than they should.",
            "Question": "Who's your closest mutual?! NAME.",
            "Answers": [
                {
                    "Text": "Nobody. I barely talk to them.",
                    "Response": "...Stay barely.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just someone who draws.",
                    "Response": "...Draws. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone I talk to every night.",
                    "Response": "EVERY NIGHT?! WHAT DO YOU TALK ABOUT?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
