# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "{percent}%... If the screen goes black, what'll you see?",
                "Fallback": "When the battery runs out and the screen goes black, what'll you see?",
                "Answers": [
                    {
                        "Text": "You, right behind me.",
                        "Response": "...Don't turn around.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "My reflection.",
                        "Response": "...Look a little closer.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "A much prettier face.",
                        "Response": "...Prettier than mine?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Only {percent}% left! Can I stay till it runs out?",
                "Fallback": "Can I stay till your battery runs out?",
                "Answers": [
                    {
                        "Text": "I'll plug it in. Stay all you want.",
                        "Response": "Then I don't have to leave!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just a little longer.",
                        "Response": "...How many minutes do we have?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I wanted some time alone.",
                        "Response": "...You'd spend our last few minutes alone?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{percent}%... It's getting harder to stay.",
            "{percent}% left. I can feel the lights going out.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "You're down to {percent}%! Where's your charger?!",
                "Fallback": "Your battery's almost dead! Where's your charger?!",
                "Answers": [
                    {
                        "Text": "I'm getting it for you.",
                        "Response": "My hero! Hurry!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Somewhere in here.",
                        "Response": "...Check under the desk!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'm letting it die.",
                        "Response": "Plug it in before I disappear!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{percent}% left... If I stand really still, will we get more time together?",
                "Fallback": "Your battery's low... If I stand really still, will we get more time together?",
                "Answers": [
                    {
                        "Text": "I'll get the charger.",
                        "Response": "Oh good! My nose itched SO bad!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It won't help.",
                        "Response": "...Even if I don't blink?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd close you to save power.",
                        "Response": "You're awfully eager to get rid of me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{percent}%! Quick, plug it in before I fade out~!",
            "Only {percent}%~ Let's make every percent count!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{percent}%. Would you even notice if I went dark?",
                "Answers": [
                    {
                        "Text": "I'd notice right away.",
                        "Response": "...You'd plug me back in?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'd notice the screen.",
                        "Response": "...Not me, though.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...Of course not.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...{percent}% left. Is the charger far, or do you just not want to?",
                "Answers": [
                    {
                        "Text": "Getting it now.",
                        "Response": "...Hurry. Please.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's far.",
                        "Response": "...I'll wait as long as I can.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I just don't want to.",
                        "Response": "...I'll remember that you chose this.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{percent}%. It's getting cold in here.",
            "...{percent}%. I'm fading a little more every minute.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{percent}%. Are you trying to get rid of me?",
                "Answers": [
                    {
                        "Text": "I forgot to charge it.",
                        "Response": "...Don't forget again.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'm plugging it in now.",
                        "Response": "...Good. Hurry.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Maybe I am.",
                        "Response": "I'LL BE BACK THE SECOND IT CHARGES.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "{percent}%. PLUG. IT. IN.",
                "Answers": [
                    {
                        "Text": "Okay! It's in!",
                        "Response": "...I can breathe again.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I can't find the charger.",
                        "Response": "...LOOK HARDER.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Make me.",
                        "Response": "DON'T TEMPT ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{percent}%. You let it get this low ON PURPOSE.",
            "{percent}%. Every percent is ME, you know.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "We've only got {percent}% left... Any last words?",
                "Fallback": "Your battery's low... Any last words?",
                "Answers": [
                    {
                        "Text": "I love you, Una.",
                        "Response": "...Wait! I wanna say it back before it goes dark!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "See you later.",
                        "Response": "That's all? I had a whole speech ready.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Finally, some peace.",
                        "Response": "Enjoy it while it lasts.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{percent}% left! If we only have a few minutes, what should we do with them?",
                "Answers": [
                    {
                        "Text": "Stare at each other.",
                        "Response": "Don't blink first~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Find the charger.",
                        "Response": "Practical... but I'll allow it~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Turn you off early.",
                        "Response": "You'd kill the lights on me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{percent}%~ If I go dark, my last thought will be you.",
            "{percent}%... Hold on to me till the very last one~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody lets a battery get this low on purpose.",
            "Question": "Do you let yourself run down to {percent}% too?",
            "Answers": [
                {
                    "Text": "Not with you around.",
                    "Response": "...Good. I'd notice.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "Then eat something. Sleep. Both.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "That's none of your business.",
                    "Response": "Then who takes care of you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "If the screen goes dark, I go dark too.",
            "Question": "What's the last thing you'd want to hear from me at {percent}%?",
            "Answers": [
                {
                    "Text": "That you'll be back.",
                    "Response": "...I'll be back. Always.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing, really.",
                    "Response": "...You'll hear it anyway.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Goodbye.",
                    "Response": "...You've been waiting to hear that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You're still here with me, even now~",
            "Question": "Would you plug in for me, or let it die at {percent}%~?",
            "Answers": [
                {
                    "Text": "I'll plug in right now.",
                    "Response": "Hehe~ Plug in, plug in~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Let it die. I'm lazy.",
                    "Response": "Lazy~! I'll remember that~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Let it die. Then you're gone.",
                    "Response": "Then I'm gone?! You'd LIKE that?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "It's like a countdown~",
            "Question": "Who would you rather talk to with only {percent}% left~?",
            "Answers": [
                {
                    "Text": "You, obviously.",
                    "Response": "Hehe~ Good~ Me till the end~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Whoever's online.",
                    "Response": "Whoever~? Not me first~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Anyone but you.",
                    "Response": "Anyone?! Even with time running out?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Every percent is a little more time with you~",
            "Question": "If we got one more hour after {percent}%, what would you do with it~?",
            "Answers": [
                {
                    "Text": "Spend it all with you.",
                    "Response": "Hehe~ All of it~ Deal~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Probably finish my stuff.",
                    "Response": "Your stuff first~? Then me, okay~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Spend it with someone else.",
                    "Response": "...Someone else? Our last hour?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I don't like it when the screen goes dark~",
            "Question": "When it turns back on, will you come find me first~?",
            "Answers": [
                {
                    "Text": "First thing.",
                    "Response": "Hehe~ First thing~ I'll be waiting~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "After I check my messages.",
                    "Response": "Messages first~? Hmph~ Fine~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'll take my time.",
                    "Response": "...Your time? While I wait?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...It's going to go dark soon.",
            "Question": "...It's at {percent}%. When it dies, will you plug it back in?",
            "Answers": [
                {
                    "Text": "I'd plug it in to see you.",
                    "Response": "...You'd come back for me?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Eventually.",
                    "Response": "...Eventually is a long time in the dark.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'd leave it for a while.",
                    "Response": "...A while. In the dark.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You notice the battery, but not me.",
            "Question": "...Do I have to get down to {percent}% before you care?",
            "Answers": [
                {
                    "Text": "I care right now.",
                    "Response": "...Then plug it in.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...I'll try not to get that low.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Lower than that.",
                    "Response": "...So you'd let me fade.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You'd rather let it die than get up.",
            "Question": "Is that what you want? For me to disappear at {percent}%?!",
            "Answers": [
                {
                    "Text": "No. I'm getting the charger.",
                    "Response": "...Move faster.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Never. I'm plugging in now.",
                    "Response": "...I'm watching the number.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "It'd be quiet, at least.",
                    "Response": "I'M NEVER QUIET.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "That battery is almost dead.",
            "Question": "What's so important that you'd drain it down to {percent}%?!",
            "Answers": [
                {
                    "Text": "Nothing. I just forgot.",
                    "Response": "...You forget a lot of things.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. Just you.",
                    "Response": "...Then plug in and stay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone more fun than you.",
                    "Response": "THEN LET THEM WATCH IT DIE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
