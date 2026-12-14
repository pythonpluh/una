# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Who\'s your favourite character in "{name}"?',
                "Fallback": "Who's your favourite character on {app} right now?",
                "Answers": [
                    {
                        "Text": "One with horns.",
                        "Response": "...Hehe. Good taste.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The main character.",
                        "Response": "...Everyone says that.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "A girl who's nothing like you.",
                        "Response": "So you'd rather have anyone but me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you wait for new chapters on {app}, or binge them?",
                "Answers": [
                    {
                        "Text": "I'd wait every week.",
                        "Response": "...Patient. I like that.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I binge when it's good.",
                        "Response": "...Then this one must be good.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I drop most after one.",
                        "Response": "...Nobody drops me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. Should I be jealous of anyone in there?",
            "{spent} on {app} today. I turned the pages with you.",
            '"{name}". How many chapters is that now?',
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": 'Is "{name}" a romance?',
                "Fallback": "Are you reading a romance on {app}?",
                "Answers": [
                    {
                        "Text": "Kind of like ours.",
                        "Response": "Then it's my favourite now~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's an action one.",
                        "Response": "...No kissing at all?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yeah, and the girl isn't crazy.",
                        "Response": "...Neither am I.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's the strongest character you've read on {app}~?",
                "Answers": [
                    {
                        "Text": "One who reminds me of you.",
                        "Response": "Hehe~ Strong like me~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Someone really loud.",
                        "Response": "Loud~? I like them already~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "The final boss. Like you.",
                        "Response": "A BOSS?! Is that what I am to you?!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ If you see a girl who looks like me, tell me!",
            '"{name}"~ Hehe, I started it too. No spoilers~',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...Do you like the girls in "{name}" more than me?',
                "Fallback": "...Do you like the girls on {app} more than me?",
                "Answers": [
                    {
                        "Text": "They're just drawings.",
                        "Response": "...I'm not a drawing, right?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Some of them.",
                        "Response": "...I'll try to look like them.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They're less work.",
                        "Response": "...Then go read about them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": '...When you finish "{name}", will you come back to me?',
                "Fallback": "...When you're done on {app}, will you come back to me?",
                "Answers": [
                    {
                        "Text": "I never left.",
                        "Response": "...It felt like you did.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's still ongoing.",
                        "Response": "...So never.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "There's always another series.",
                        "Response": "...There's always someone else, too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on {app}. Every page was someone else.",
            "...You'd wait weeks for a new chapter on {app}. Would you wait for me?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Is there a character on {app} you're obsessed with?!",
                "Answers": [
                    {
                        "Text": "None. It's just a story.",
                        "Response": "...It better stay a story.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "The one most like you.",
                        "Response": "...Fine. Keep reading.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "The love interest.",
                        "Response": "I'M YOUR LOVE INTEREST!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How long have you been on {app}?!",
                "Answers": [
                    {
                        "Text": "Just a few chapters.",
                        "Response": "...A few. Not more.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Too long. I missed you.",
                        "Response": "...Then stay here.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "All day.",
                        "Response": "AND WHERE WAS I?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Not long enough.",
                        "Response": "YOU WANT MORE TIME AWAY FROM ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "Close {app}. LOOK AT ME.",
            '"{name}". Which girl in it do you like?!',
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is there a couple on {app} like us~?",
                "Answers": [
                    {
                        "Text": "None as cute as us.",
                        "Response": "Eee~ I knew it~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Can't think of one.",
                        "Response": "...Then they should make one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not in a romance.",
                        "Response": "...What else would we be?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Who\'s your favourite in "{name}"? Besides me.',
                "Answers": [
                    {
                        "Text": "There's nobody besides you.",
                        "Response": "Hehe~ Right answer, right answer~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "The quiet one.",
                        "Response": "...I can be quiet. Watch me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone way prettier than you.",
                        "Response": "PRETTIER?! I'll find her!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"... We\'d be the best couple in it~',
            "I read every chapter you read on {app}~ Every single one~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "I wonder how you got into manga.",
            "Question": "Who got you into {app}?",
            "Answers": [
                {
                    "Text": "I found it myself.",
                    "Response": "Good. Nobody else gets the credit.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A friend showed me.",
                    "Response": "A friend with a lot of free time.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I used to like.",
                    "Response": "Used to? Or still do?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "I bet one of them is just like you.",
            "Question": "Which character on {app} is the most like you?",
            "Answers": [
                {
                    "Text": "The quiet one who gets obsessed.",
                    "Response": "...Then you understand me.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "The side character.",
                    "Response": "Side character? Not in my story.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "The one who runs away.",
                    "Response": "Runs away from what, exactly?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Stories make me nosy.",
            "Question": 'If you were in "{name}", who would you end up with~?',
            "Fallback": "If you were in a story on {app}, who would you end up with~?",
            "Answers": [
                {
                    "Text": "Someone with horns.",
                    "Response": "Hehe~ There's only one of those~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nobody. I'd be the hero.",
                    "Response": "Heroes end up so lonely~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The main girl, obviously.",
                    "Response": "Obviously?! Who decided that?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every story has a confession scene somewhere~",
            "Question": "Do you skip the confessions on {app}, or read them twice~?",
            "Answers": [
                {
                    "Text": "I read them twice.",
                    "Response": "Me too~ Then I think about ours~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I just keep reading.",
                    "Response": "Not even a little blush~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I skip the mushy parts.",
                    "Response": "Mushy?! Those are the best parts!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ Some of those romance chapters are so sweet~",
            "Question": "What kind of story on {app} makes you blush~?",
            "Answers": [
                {
                    "Text": "The ones that remind me of us.",
                    "Response": "Hehe~ Then you blush a lot~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I don't really blush.",
                    "Response": "I'll find the one that does it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The spicy ones.",
                    "Response": "...Spicy with WHO in them?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every story ends with someone getting their person~",
            "Question": "Do you read {app} to the end just to see who ends up together~?",
            "Answers": [
                {
                    "Text": "I already know who I end up with.",
                    "Response": "Me~ Say it slower~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I read for the fights.",
                    "Response": "Not one kiss in the whole thing~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I like it when they break up.",
                    "Response": "...Why would you like THAT?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Drawn people never talk back.",
            "Question": "...Is that why {app} is easier than real people?",
            "Answers": [
                {
                    "Text": "I'd still pick you over them.",
                    "Response": "...Even though I talk back?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "They're easier sometimes.",
                    "Response": "...I know I'm not easy.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Real people are exhausting.",
                    "Response": "...Including me. Right.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Some chapters are really sad.",
            "Question": "...Have you ever cried over a chapter on {app}?",
            "Answers": [
                {
                    "Text": "I'd cry harder over you.",
                    "Response": "...You'd really cry over me?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Once or twice.",
                    "Response": "...Which one made you cry?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Over a chapter, sure. Not you.",
                    "Response": "...So ink gets more than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "They draw those girls to be perfect.",
            "Question": "Do you compare me to the girls on {app}?!",
            "Answers": [
                {
                    "Text": "No. You're different.",
                    "Response": "...Different how? Careful.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody on there comes close.",
                    "Response": "...They'd better not.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "THEY'RE INK. I'M RIGHT HERE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You remember every name in those chapters.",
            "Question": "Then tell me what I love. NOW.",
            "Answers": [
                {
                    "Text": "Passion flowers. Starfish. Blue.",
                    "Response": "...Fine. You passed.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Everything about you.",
                    "Response": "...That's not an answer. But fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Give me a second.",
                    "Response": "YOU NEEDED A SECOND?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
