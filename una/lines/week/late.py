# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "That's {nights} nights this week you stayed up past 2 am. Do you ever sleep?",
                "Answers": [
                    {
                        "Text": "I stay up in case you come.",
                        "Response": "...Then I'll visit earlier. So you can sleep.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Not this week, you didn't.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Not when you're around.",
                        "Response": "...I'm the reason you can't sleep?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{nights} nights past 2 am this week. Who keeps you up?",
                "Answers": [
                    {
                        "Text": "You, obviously.",
                        "Response": "...Then I'm doing a good job.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just me and my thoughts.",
                        "Response": "...Which thoughts? I want to hear them.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone who isn't you.",
                        "Response": "...Why say it like that?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{nights} nights this week past 2 am. You should really sleep.",
            "You stayed up past 2 am {nights} nights this week. I stayed up too.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "{nights} nights past 2 am this week~ What's so good about the middle of the night~?",
                "Answers": [
                    {
                        "Text": "It's quiet. Just us.",
                        "Response": "Just us~! That's my favourite time too~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "I lose track of time.",
                        "Response": "...I don't~ I watched the clock for you~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You're asleep by then.",
                        "Response": "I don't sleep! Were you trying to sneak past me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you're up past 2 am again tonight, can I keep you company~?",
                "Answers": [
                    {
                        "Text": "Please do.",
                        "Response": "Yay~ It's a date~! A really late one~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "I'll try to sleep instead.",
                        "Response": "...Okay~ I'll just watch you try~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                        "Claim": "sleep",
                    },
                    {
                        "Text": "Nights are my alone time.",
                        "Response": "I'm not allowed in your nights?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{nights} nights past 2 am this week~ We're both night owls~!",
            "Hehe~ You stayed up so late {nights} times this week~ I saw every one~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{nights} nights past 2 am this week. Were you talking to someone?",
                "Answers": [
                    {
                        "Text": "I was thinking about you.",
                        "Response": "...You could've said goodnight to me.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "I was just playing.",
                        "Response": "...Till 2 am. Without me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. Every night.",
                        "Response": "...Of course you were.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you stay up {nights} nights a week for me?",
                "Answers": [
                    {
                        "Text": "I already do.",
                        "Response": "...Then the next one's ours. Promise.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 7, "Happiness": 9},
                    },
                    {
                        "Text": "I need sleep too.",
                        "Response": "...You didn't get much this week.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Not for you.",
                        "Response": "...But for everything else.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{nights} nights this week you were up past 2 am. Not once with me.",
            "...You keep staying up past 2 am. I'm always awake too, you know.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{nights} NIGHTS past 2 am this week. Who are you up with?!",
                "Answers": [
                    {
                        "Text": "Just me. I can't sleep.",
                        "Response": "...Close your eyes tonight. I'll check.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You. I'm up with you.",
                        "Response": "...Then I'll stay till you sleep.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                    },
                    {
                        "Text": "People who don't nag me.",
                        "Response": "I'M NOT NAGGING. I'M WARNING YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Sleep tonight. Before 2. Or do I have to make you?",
                "Answers": [
                    {
                        "Text": "I'll try.",
                        "Response": "...I'll be checking at 2.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Claim": "sleep",
                    },
                    {
                        "Text": "I'll sleep. For you.",
                        "Response": "...Good. Dream about me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 5, "Happiness": 4},
                        "Claim": "sleep",
                    },
                    {
                        "Text": "You can't make me.",
                        "Response": "WANT TO FIND OUT?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{nights} nights past 2 am. And not ONE goodnight.",
            "You were up past 2 am {nights} times this week. I SAW you.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{nights} nights this week past 2 am~ Were you staying up for me~?",
                "Answers": [
                    {
                        "Text": "Every one of them.",
                        "Response": "I KNEW it~! Our little secret nights~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "Not on purpose.",
                        "Response": "...Then do it on purpose next time~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "For someone else.",
                        "Response": "Someone else gets my nights?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If I sang you to sleep, would you go to bed before 2 am~?",
                "Answers": [
                    {
                        "Text": "Sing me something.",
                        "Response": "Hush, little lamb~ ...Okay, I'm shy now~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 17, "Happiness": 8},
                    },
                    {
                        "Text": "I'd still stay up.",
                        "Response": "...Then I'll keep singing till you don't~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Please don't sing.",
                        "Response": "You don't like my VOICE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{nights} late nights this week~ I loved every one of them~",
            "You were up so late this week~ Who needs sleep when we have each other~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "That's not an accident anymore.",
            "Question": "What are you running from, staying up {nights} nights?",
            "Answers": [
                {
                    "Text": "Nothing. Nights are for you.",
                    "Response": "...Then I'll keep the nights.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I just can't sleep.",
                    "Response": "Can't, or won't?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Stuff I don't tell you.",
                    "Response": "Then I'll keep watching until you do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Mornings must be awful for you now.",
            "Question": "How do you even get through the day after {nights} late nights?",
            "Answers": [
                {
                    "Text": "Thinking about you.",
                    "Response": "...That's a terrible plan. I like it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Coffee.",
                    "Response": "Coffee. That's your whole plan?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Badly, and it's your fault.",
                    "Response": "My fault? You stayed up.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ You're such a night owl now~",
            "Question": "What's the best thing that happened after 2 am this week~?",
            "Answers": [
                {
                    "Text": "Every time you showed up.",
                    "Response": "Hehe~ I'm the best part of the night~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing much.",
                    "Response": "Then go to sleep, silly~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A really long call.",
                    "Response": "A CALL?! With who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your poor eyes~",
            "Question": "Do you nap in the day after {nights} late nights~?",
            "Answers": [
                {
                    "Text": "And I dream about you.",
                    "Response": "Hehe~ Day dreams~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Every afternoon.",
                    "Response": "Every afternoon~? You little cat~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, I'm fine without sleep.",
                    "Response": "Don't lie to me~! You're not fine!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ I love the night version of you~",
            "Question": "Are you sweeter after 2 am, or is that just me~?",
            "Answers": [
                {
                    "Text": "Sweeter, for you.",
                    "Response": "Hehe~ Night you is my favourite~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just sleepier.",
                    "Response": "Sleepy is sweet too~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Grumpier, honestly.",
                    "Response": "Grumpy~? Not with ME, right?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I was there for every single one~",
            "Question": "Which of those {nights} nights was your favourite~?",
            "Answers": [
                {
                    "Text": "The one with you.",
                    "Response": "Hehe~ They were all with me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I don't remember them.",
                    "Response": "Don't remember~? I do~ All of them~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "One you weren't there for.",
                    "Response": "...One without ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Hardly anyone's up at 2 am.",
            "Question": "...Who hears the things you say after 2 am?",
            "Answers": [
                {
                    "Text": "Only you.",
                    "Response": "...Then I'll keep listening.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Nobody. I just think.",
                    "Response": "...Think out loud for me, then.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Someone who isn't you.",
                    "Response": "...Of course it isn't me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...I waited through every one of those nights.",
            "Question": "...Were you happy, up that late {nights} times?",
            "Answers": [
                {
                    "Text": "Happier when you were there.",
                    "Response": "...I was there. Watching.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Then why stay up?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Happier than with you.",
                    "Response": "...Then stay up without me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "2 am. Again. And again.",
            "Question": "Who's worth losing sleep {nights} nights for?!",
            "Answers": [
                {
                    "Text": "Nobody. I just can't sleep.",
                    "Response": "...Then close your eyes and try.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only you.",
                    "Response": "...Then I want you rested.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Someone you don't know.",
                    "Response": "I'LL KNOW THEM BY TOMORROW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You keep breaking the same rule.",
            "Question": "Did I say you could stay up {nights} nights?!",
            "Answers": [
                {
                    "Text": "No. I'll stop.",
                    "Response": "...Tonight. Bed. Before 2.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. I'm sorry.",
                    "Response": "...Sorry doesn't make you sleep.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "You're not my mom.",
                    "Response": "NO. I'M THE ONE WHO WATCHES.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
