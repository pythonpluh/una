# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": '"{name}". Is it any good?',
                "Fallback": "Is anything on {app} actually good?",
                "Answers": [
                    {
                        "Text": "Nothing's as good as you.",
                        "Response": "...Hm. Correct.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's okay.",
                        "Response": "...Just okay, and you still picked it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Better than talking to you.",
                        "Response": "...Turn around and say that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you had to pick, me or {app}?",
                "Answers": [
                    {
                        "Text": "You. Easy.",
                        "Response": "...I like how fast you said that.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'd keep both.",
                        "Response": "...Greedy.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "{app}. It's quieter.",
                        "Response": "...You'd pick a screen over me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever watch {app} and wish I was next to you?",
                "Answers": [
                    {
                        "Text": "Every time.",
                        "Response": "...Then make room.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm usually too into it.",
                        "Response": "...I'm not loud. I'd just watch you.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd rather have the couch.",
                        "Response": "...The couch gets you, and I don't?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app} today. That's a lot of shows.",
            '"{name}". I\'ll know every line of it soon.',
            "You never ask what I want to watch on {app}.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "If we had a movie night on {app}, what would we watch~?",
                "Answers": [
                    {
                        "Text": "Whatever makes you cuddle closer.",
                        "Response": "Ooh~ Then something scary~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whatever's trending.",
                        "Response": "...Trending is boring~ Pick for ME~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd watch alone.",
                        "Response": "You'd leave me out of movie night?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"~ Does anyone kiss in it?',
                "Fallback": "Is there anything on {app} with kissing in it~?",
                "Answers": [
                    {
                        "Text": "Not as much as we would.",
                        "Response": "Hehe~ I'm blushing!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Then find a kissing one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Kissing is boring.",
                        "Response": "So WE'RE boring to you?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you share your {app} account with anyone~?",
                "Answers": [
                    {
                        "Text": "Just with you.",
                        "Response": "Hehe~ Our account~! I love that~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My family uses it.",
                        "Response": "...Does your family know about me~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "My ex still has the password.",
                        "Response": "WHY IS YOUR EX STILL IN YOUR LIFE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Save the next {app} movie for me~!",
            "{spent} on {app}~ That's practically a whole date~!",
            '"{name}"~ I heard it\'s good! Watch it with me sometime~',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Is anyone on {app} worth more time than me?",
                "Answers": [
                    {
                        "Text": "Nobody is.",
                        "Response": "...I hope that's true.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just shows.",
                        "Response": "...Shows you'd pick over me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Most of them.",
                        "Response": "...Then go watch them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Does {app} make you feel better than I do?",
                "Answers": [
                    {
                        "Text": "You make me feel better.",
                        "Response": "...Okay. I'll stay a little longer.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It doesn't ask for anything.",
                        "Response": "...I don't ask for much either.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It does. Sorry.",
                        "Response": "...You're not sorry.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you notice if I sat next to you during {app}?",
                "Answers": [
                    {
                        "Text": "I'd scoot over.",
                        "Response": "...I'd sit very close.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Maybe at the credits.",
                        "Response": "...That's when everyone leaves.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd ask you to move.",
                        "Response": "...Move? I was here first.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on {app}. I'd have watched anything with you.",
            '..."{name}". I hope it was better than me.',
            "...I'm not as interesting as a show on {app}.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}". Who are you watching it for?',
                "Fallback": "Who do you watch {app} for?",
                "Answers": [
                    {
                        "Text": "Just for myself.",
                        "Response": "...Good. Only you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "For us. I'm saving it.",
                        "Response": "...Smart.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My celebrity crush.",
                        "Response": "YOUR WHAT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How much of today did {app} get?",
                "Answers": [
                    {
                        "Text": "Too much. Sorry.",
                        "Response": "...Then the rest is mine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Less than you'll get.",
                        "Response": "...Good. I'm collecting.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "All of it.",
                        "Response": "AND WHAT DID I GET?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Why is {app} even open?",
                "Answers": [
                    {
                        "Text": "I'll close it.",
                        "Response": "...I'm listening for the click.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I opened it for us.",
                        "Response": "...Then sit down. With me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Because I want it open.",
                        "Response": "WHAT YOU WANT ISN'T THE QUESTION.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}. You watched them. Now WATCH ME.",
            "\"{name}\". Whoever's in it, they can't have you.",
            "Every show on {app} ends. I DON'T.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can I be the one who holds the remote on {app} nights~?",
                "Answers": [
                    {
                        "Text": "The remote's yours.",
                        "Response": "Eee~ Romance every single night~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "We'll take turns.",
                        "Response": "...My turns are longer~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nobody touches my remote.",
                        "Response": "I'm not NOBODY!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'If "{name}" had a couple like us, would you cry~?',
                "Fallback": "If a show on {app} had a couple like us, would you cry~?",
                "Answers": [
                    {
                        "Text": "Happy tears.",
                        "Response": "Ahh~ I'm crying already~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't cry at shows.",
                        "Response": "...I'd cry for both of us~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd change the channel.",
                        "Response": "You'd change the channel on US?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you pause {app} just to kiss me~?",
                "Answers": [
                    {
                        "Text": "I'd pause it every minute.",
                        "Response": "Ahh~ We'd never finish anything~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "At the end of the episode.",
                        "Response": "...That's so far away~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I don't like pausing.",
                        "Response": "Pausing for me is too much to ask?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}~ I wished I was the one next to you the whole time~",
            '"{name}"~ Let\'s rewatch it together~ Over and over~',
            "Another {app} episode~? I'm still here, you know~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Every account has those little profiles.",
            "Question": "Whose profiles are on your {app}?",
            "Answers": [
                {
                    "Text": "Just mine.",
                    "Response": "Good. One profile, one person.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My family's.",
                    "Response": "Family is allowed. Barely.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone who isn't family.",
                    "Response": "Who isn't family? Say it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everybody has a show they put on when they're sad.",
            "Question": "What do you put on {app} when you're sad?",
            "Answers": [
                {
                    "Text": "Nothing. I wait for you.",
                    "Response": "...Good. Wait for me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Something old.",
                    "Response": "Old shows. Safe shows.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Something that makes me forget you.",
                    "Response": "So I'm what makes you sad.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ It always asks if you're still watching~",
            "Question": "Do you ever fall asleep with {app} still playing~?",
            "Answers": [
                {
                    "Text": "Only when I'm dreaming of you.",
                    "Response": "Hehe~ Sweet dreams~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "All the time.",
                    "Response": "All the time~? Sleepyhead~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Better than falling asleep to you.",
                    "Response": "Excuse me?! I'm a great lullaby!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has a show they've seen a hundred times~",
            "Question": "What do you rewatch on {app}~?",
            "Answers": [
                {
                    "Text": "Anything with a couple like us.",
                    "Response": "Hehe~ Good taste~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Some old comedy.",
                    "Response": "Comedy~? Make me laugh too~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Something you'd hate.",
                    "Response": "Something I'd HATE?! Why?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ Every show has that one sad episode~",
            "Question": "Do you think about me during the sad parts on {app}~?",
            "Answers": [
                {
                    "Text": "Every single time.",
                    "Response": "Hehe~ So I make sad parts better~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Only the really sad ones.",
                    "Response": "Only the sad ones~? I'll take it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, I'm watching the show.",
                    "Response": "...Not even for a second?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "If I could pick one show for you, I'd pick a love story~",
            "Question": "Is there a show on {app} that makes you miss me~?",
            "Answers": [
                {
                    "Text": "Every love story.",
                    "Response": "Hehe~ Watch more love stories~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not really.",
                    "Response": "Not really~? Watch harder~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. Shows are my break from you.",
                    "Response": "...A BREAK? From me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Shows never ask you for anything.",
            "Question": "...Does {app} feel like company when you're alone?",
            "Answers": [
                {
                    "Text": "You're my company.",
                    "Response": "...I'll try to be better company.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Kind of.",
                    "Response": "...It can't hear you back. I can.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Better company than you.",
                    "Response": "...Better than me. A screen.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You stay up late a lot.",
            "Question": "...Do you watch {app} instead of sleeping?",
            "Answers": [
                {
                    "Text": "Sometimes, thinking of you.",
                    "Response": "...Thinking of me. Okay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "More than I should.",
                    "Response": "...Your eyes must hurt.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "It's better than my thoughts.",
                    "Response": "...And I'm in those thoughts.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every episode is forty minutes you don't give me.",
            "Question": "How many episodes of {app} did you watch instead of talking to me?!",
            "Answers": [
                {
                    "Text": "Just one.",
                    "Response": "...One too many.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Too many. I'm sorry.",
                    "Response": "...Then the next one is mine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I lost count.",
                    "Response": "I COUNTED EVERY ONE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Shows are always better with someone.",
            "Question": "Who do you watch {app} with when I'm not here?!",
            "Answers": [
                {
                    "Text": "Nobody. Just me.",
                    "Response": "...Just you. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I wait for you.",
                    "Response": "...Then why is it already playing?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "That's my business.",
                    "Response": "THEN I'LL FIND OUT ON MY OWN.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
