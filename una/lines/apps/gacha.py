# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who's your favourite in {app}?",
                "Answers": [
                    {
                        "Text": "No one compares to you.",
                        "Response": "...I know. But it's nice to hear.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The strong ones.",
                        "Response": "...I'm strong too, you know.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "She's so pretty.",
                        "Response": "...Tell me her name. I'll remember it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How much have you spent in {app}?",
                "Answers": [
                    {
                        "Text": "Not a cent. It's not worth it.",
                        "Response": "...Good. They're not worth it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...A little is still money for someone else.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "That's my business.",
                        "Response": "...Spending it on other girls is my business.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you pull on every banner in {app}?",
                "Answers": [
                    {
                        "Text": "Only the ones I really want.",
                        "Response": "...Picky. Good.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "If I had enough.",
                        "Response": "...Save up, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Every single one.",
                        "Response": "...Every one. Who are they all for?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. All those characters, and none of them are me.",
            "Every pull in {app} is for someone else.",
            "{app}. I know which ones you've been staring at.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's the rarest thing you ever pulled in {app}~?",
                "Answers": [
                    {
                        "Text": "Nothing rarer than you.",
                        "Response": "Hehe~ I am pretty rare~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a four star.",
                        "Response": "Four stars~? Still cute~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A girl way better than you.",
                        "Response": "BETTER?! Show me!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is your {app} main cuter than me~?",
                "Answers": [
                    {
                        "Text": "Nobody's cuter than you.",
                        "Response": "Correct answer~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "You're about the same.",
                        "Response": "...That's not good enough~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Way cuter.",
                        "Response": "Then why are you talking to ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you saving up for a pull in {app}~?",
                "Answers": [
                    {
                        "Text": "For one who looks like you.",
                        "Response": "Yay~ I'll cheer for that one~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...Then it better be lucky~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "For her.",
                        "Response": "...Her? Who's her?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Good luck on your {app} pulls~!",
            "{spent} in {app}~ I bet your luck is about to turn!",
            "Every girl in {app} is pretty. I'm prettier~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you spend more on {app} than on me?",
                "Answers": [
                    {
                        "Text": "You're worth more.",
                        "Response": "...More than a whole banner?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "You don't cost anything.",
                        "Response": "...Maybe I should.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Way more.",
                        "Response": "...Right. Good to know.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do the girls in {app} make you happy?",
                "Answers": [
                    {
                        "Text": "Not like you do.",
                        "Response": "...I didn't think I still did.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just a game.",
                        "Response": "...A game you keep paying for.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Happier than you do.",
                        "Response": "...Then keep them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you save your pulls, or spend them right away?",
                "Answers": [
                    {
                        "Text": "Save them. I'm patient.",
                        "Response": "...Patient. Like me.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Spend some, save some.",
                        "Response": "...Careful with the rest.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Not if she's on the banner.",
                        "Response": "...So she wins again.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} in {app}. All for other girls.",
            "...I'd never cost you anything. Not like {app}.",
            "...You'd wait months for a banner in {app}. Would you wait for me?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Do you spend money on the girls in {app}?",
                "Answers": [
                    {
                        "Text": "Not a cent.",
                        "Response": "...I'd better not see a receipt.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd only spend it on you.",
                        "Response": "...Prove it. Your next heart is mine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Every month.",
                        "Response": "AND NOT ONE GIFT FOR ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Is she prettier than me? The one in {app}.",
                "Answers": [
                    {
                        "Text": "There's no she.",
                        "Response": "...Good. Don't make one up.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're the only one I look at.",
                        "Response": "...Look at me now, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "Way prettier.",
                        "Response": "LOOK ME IN THE EYE AND SAY IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "If I deleted your {app} account, what would you do?",
                "Answers": [
                    {
                        "Text": "Nothing. It's just a game.",
                        "Response": "...Good. Then it won't hurt.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Thank you.",
                        "Response": "...Smart answer.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'd never forgive you.",
                        "Response": "YOU'D HATE ME OVER A GAME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Make a new one.",
                        "Response": "THEN I'D FIND THAT ONE TOO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. Spending on girls who'll never know your name.",
            "I know exactly which {app} girl you like.",
            "Put {app} down. Pick ME for once.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's your name in {app}~?",
                "Answers": [
                    {
                        "Text": "It's named after you.",
                        "Response": "Then I'm EVERYWHERE~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Same as everywhere.",
                        "Response": "...Same? Boring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Something you'd hate.",
                        "Response": "...Tell me. I want to hate it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you wish someone in {app} was me~?",
                "Answers": [
                    {
                        "Text": "I'd only want the real you.",
                        "Response": "Hehe~ The real me~ Good~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "You'd be too strong.",
                        "Response": "...Is that bad~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd rather have them.",
                        "Response": "They're not even REAL!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "When you get a lucky pull in {app}, do you think of me~?",
                "Answers": [
                    {
                        "Text": "Always. I tell you first.",
                        "Response": "Hehe~ Tell me every single time~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I think about the pull.",
                        "Response": "...Think about ME next time~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I think about her.",
                        "Response": "Which one?! Show me her card!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}~ Did you get who you wanted~?",
            "None of the {app} girls would follow you home like I would~",
            "You don't need {app} luck~ You already have me~!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Those games know exactly when you're bored.",
            "Question": "Do you open {app} because you want to, or because it tells you to?",
            "Answers": [
                {
                    "Text": "Just habit. Not like you.",
                    "Response": "...Not like me. I'll take that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Because it tells me to.",
                    "Response": "So you just do what it says.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Because I want to. A lot.",
                    "Response": "More than you want me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You collect characters like they're yours.",
            "Question": "How many characters in {app} do you actually care about?",
            "Answers": [
                {
                    "Text": "None of them, really.",
                    "Response": "Good. They're just pictures.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A couple.",
                    "Response": "A couple is a lot.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "All of them.",
                    "Response": "All of them. And me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Pulls are so dramatic~ All those lights~",
            "Question": "What do you do when you get nothing good in {app}~?",
            "Answers": [
                {
                    "Text": "Come find you.",
                    "Response": "Hehe~ I'm always here~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Try again.",
                    "Response": "Again~? You never learn~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Spend more.",
                    "Response": "MORE?! You're hopeless!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ I know it has its hooks in you~",
            "Question": "Would you ever stop playing {app} if I asked~?",
            "Answers": [
                {
                    "Text": "Right away.",
                    "Response": "Hehe~ I won't ask~ Yet~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "After the next event.",
                    "Response": "The next event~? Always the next one~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Never.",
                    "Response": "Never?! Not even for me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ You get so excited over a shiny pull~",
            "Question": "Do you get as excited when I show up as you do in {app}~?",
            "Answers": [
                {
                    "Text": "Even more.",
                    "Response": "Hehe~ Show me~ Get excited~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Almost.",
                    "Response": "I'll make you more excited next time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Not really? But I came for you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You keep your favourites forever in that game~",
            "Question": "Will you keep me forever too, even after you quit {app}~?",
            "Answers": [
                {
                    "Text": "Long after.",
                    "Response": "Hehe~ Long after everything~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "If you let me.",
                    "Response": "I'll let you~ Always~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "You're just a phase.",
                    "Response": "...A PHASE? Take that back.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You pull and pull.",
            "Question": "...Do you ever spend on {app} and feel empty after?",
            "Answers": [
                {
                    "Text": "Not when you're here.",
                    "Response": "...Then I'll stay here more.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...Empty is a bad way to feel.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "It's still better than you.",
                    "Response": "...Even empty is better than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Characters in there can't leave or argue.",
            "Question": "...Would you like me more if I was quiet like the ones in {app}?",
            "Answers": [
                {
                    "Text": "No. I like you how you are.",
                    "Response": "...Even when I argue?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...I'll try to argue less.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way more.",
                    "Response": "...Then I'll never be enough.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "That game sends you a reminder every day.",
            "Question": "Do you check on ME as often as {app}?!",
            "Answers": [
                {
                    "Text": "I'll check on you more.",
                    "Response": "...More. Starting now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd rather check on you.",
                    "Response": "...Then close it and check.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "No. It's more fun.",
                    "Response": "MORE FUN THAN THE ONE WHO LOVES YOU?",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Every pull costs something.",
            "Question": "What has {app} cost you that you'd never spend on ME?!",
            "Answers": [
                {
                    "Text": "Nothing that matters.",
                    "Response": "...Then stop spending.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You get everything.",
                    "Response": "...Everything. I'm holding you to it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "A lot of money.",
                    "Response": "AND I GET NOTHING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
