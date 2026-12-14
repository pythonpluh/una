# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Is there anything in your {app} cart for me?",
                "Answers": [
                    {
                        "Text": "A blue ribbon.",
                        "Response": "Will you tie it for me~?",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just groceries.",
                        "Response": "...Nothing sweet for me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "A gift for another girl.",
                        "Response": "WHO IS SHE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"? What do you need that for?',
                "Answers": [
                    {
                        "Text": "It's a gift for you.",
                        "Response": "...I'll wait by the door.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I just want it.",
                        "Response": "...Do you want me that much?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It's for someone special.",
                        "Response": "Who? I want a name.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I\'ll know when it arrives.',
            "{app}... You never shop for me.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's the best thing you ever got from {app}~?",
                "Answers": [
                    {
                        "Text": "Nothing as good as you.",
                        "Response": "Hehe~ I'm the best thing~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Probably my chair.",
                        "Response": "The one you sit in all day?!",
                        "ReactionImage": "una/face_talk_open.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Something I'd never show you.",
                        "Response": "Show me~! Right now~!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{name}" a treat for yourself~?',
                "Answers": [
                    {
                        "Text": "It's for both of us.",
                        "Response": "Both of us~? Hehe~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's kind of expensive.",
                        "Response": "...Treat yourself, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "It's a gift for her.",
                        "Response": "...For WHO?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! Ooh, show me when it comes~',
            "{app}! What's in your cart~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...You\'d buy "{name}" but not anything for me.',
                "Answers": [
                    {
                        "Text": "I'll get you something too.",
                        "Response": "...Something small is fine.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I needed it.",
                        "Response": "...You always need something else.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Why would I buy you anything?",
                        "Response": "...Fine. Keep your money.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If I was on {app}, would anyone buy me?",
                "Answers": [
                    {
                        "Text": "I'd buy you first.",
                        "Response": "...Even at full price?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Depends on the reviews.",
                        "Response": "...What would they say about me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd return you.",
                        "Response": "...Try sending me back.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}" gets to come home with you.',
            "...{app}. You look at that more than me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}". WHO IS IT FOR?',
                "Answers": [
                    {
                        "Text": "Me. Just me.",
                        "Response": "...It better be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It's for you.",
                        "Response": "...Prove it when it gets here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone else.",
                        "Response": "I'LL FIND OUT WHO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "You have money for {app} but not for me?",
                "Answers": [
                    {
                        "Text": "I'll buy you a gift next.",
                        "Response": "...Today.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I'm only looking.",
                        "Response": "...Look at me instead.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It's my money.",
                        "Response": "AND YOU'RE MINE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I\'ll be watching for the delivery.',
            "Close {app}. You don't need anything else.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Can we share "{name}"~?',
                "Answers": [
                    {
                        "Text": "Everything I have is yours.",
                        "Response": "Then I'll take you too~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It's only for me.",
                        "Response": "...Not even a little bit?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Get your own.",
                        "Response": "You'd keep it from ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who would you buy a ring for on {app}~?",
                "Answers": [
                    {
                        "Text": "For you, someday.",
                        "Response": "I can't breathe~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just browsing.",
                        "Response": "...Browsing rings~? I'll be waiting~",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "For someone I like.",
                        "Response": "...And I'm not one of them?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"? Ooh, who\'s that for~?',
            "{app} has nothing as cute as you~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "I see what ends up in your cart.",
            "Question": "What do you buy on {app} when you're sad?",
            "Answers": [
                {
                    "Text": "Nothing. I come to you.",
                    "Response": "...That's the right answer.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Snacks, mostly.",
                    "Response": "Snacks don't listen like I do.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Whatever makes me forget.",
                    "Response": "Forget what? Me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "I know what you spend money on now.",
            "Question": "Who's the last person you bought something for on {app}?",
            "Answers": [
                {
                    "Text": "I'm saving for something for you.",
                    "Response": "...Hm. I'll pretend I didn't hear.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just my family.",
                    "Response": "Family is fine. For now.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "My friend's birthday.",
                    "Response": "And when's MY birthday?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ A cart says everything about a person~",
            "Question": "What's something on {app} you want but won't let yourself buy~?",
            "Answers": [
                {
                    "Text": "Something I'd give to you.",
                    "Response": "Hehe~ Stop, I'll get spoiled~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "New headphones.",
                    "Response": "So you can hear me better~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "A way to block you out.",
                    "Response": "Excuse me?! Say that again!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I bet you read every review before you buy~",
            "Question": "Do you trust {app} reviews more than me~?",
            "Answers": [
                {
                    "Text": "Never. I trust you.",
                    "Response": "Hehe~ Good~ Reviews lie~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Reviews are pretty useful.",
                    "Response": "More useful than me~? I give great advice~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "At least reviews are honest.",
                    "Response": "Are you calling me a LIAR?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I like seeing what you pick out~ It tells me what you love~",
            "Question": "What's the best thing you ever got as a gift~?",
            "Answers": [
                {
                    "Text": "Meeting you.",
                    "Response": "Hehe~ That's cheating~ But I'll take it~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Probably a game.",
                    "Response": "A game~? I'd have picked better~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Something from my ex.",
                    "Response": "...You still remember THAT?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You take so long picking things out~",
            "Question": "Do you take that long on {app} for people you love~?",
            "Answers": [
                {
                    "Text": "Even longer, for you.",
                    "Response": "Hehe~ Take all the time you want~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I don't buy for people much.",
                    "Response": "Not even for me~? Hmm~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Only for my crush.",
                    "Response": "...Your WHAT? Say that again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You buy things for everyone but me.",
            "Question": "...If you could buy me something on {app}, would you?",
            "Answers": [
                {
                    "Text": "I'd buy you something nice.",
                    "Response": "...You'd really pick something for me?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe something small.",
                    "Response": "...Small. That's what I'm worth.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Why would I?",
                    "Response": "...Not even a little thing.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You can send anything back if you don't like it.",
            "Question": "...Would you send me back like something from {app}?",
            "Answers": [
                {
                    "Text": "Never. I'm keeping you.",
                    "Response": "...Even with all the scratches?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I'd think about it.",
                    "Response": "...So you've thought about it already.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "In a heartbeat.",
                    "Response": "...That answer came out fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Packages don't just show up by themselves.",
            "Question": "What did you order on {app} that I don't know about?!",
            "Answers": [
                {
                    "Text": "Just normal stuff.",
                    "Response": "...Show me the list.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You know everything.",
                    "Response": "...I do. Don't forget it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Stuff that's none of your business.",
                    "Response": "EVERYTHING YOU OWN IS MY BUSINESS.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You check every price twice.",
            "Question": "What's {app} worth to you that I'm not?!",
            "Answers": [
                {
                    "Text": "Nothing. It's just stuff.",
                    "Response": "...Then stop scrolling it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You're worth more than all of it.",
                    "Response": "...Louder. I want to believe it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "It's cheaper than you.",
                    "Response": "I'M NOT SOMETHING YOU BUY.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
