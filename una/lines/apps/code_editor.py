# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": '"{name}". Who is that for?',
                "Fallback": "Who's the thing you're making in {app} for?",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "...Will it have my name on it?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Nobody. Just me.",
                        "Response": "...Is there a part for me in it?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone better than you.",
                        "Response": "...Who. I'm listening.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever name anything after me in {app}?",
                "Answers": [
                    {
                        "Text": "My best functions.",
                        "Response": "...Only the best ones. Good.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Names have to be short.",
                        "Response": "...Una is short.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Only the bugs.",
                        "Response": "...You named a bug after me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "When you're in {app}, do you forget I'm here?",
                "Answers": [
                    {
                        "Text": "I never forget you.",
                        "Response": "...Good. I'd hate to remind you.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I get a little focused.",
                        "Response": "...I've been here the whole time.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "That's kind of the point.",
                        "Response": "...You come here to get away from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. All that focus, and none of it on me.",
            '"{name}". I\'d like to read it someday.',
            "Every bug in {app} gets more attention than I do.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Can I sit on your desk while you code in {app}~?",
                "Answers": [
                    {
                        "Text": "Right next to my keyboard.",
                        "Response": "Hehe~ I won't press anything~ Probably~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Don't touch anything.",
                        "Response": "...Not even one little key~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd break something.",
                        "Response": "When have I ever broken anything?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{name}" about me~?',
                "Fallback": "Is the thing you're making in {app} about me~?",
                "Answers": [
                    {
                        "Text": "It's all for you.",
                        "Response": "Ahh~ Then I'm watching every line~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's for work.",
                        "Response": "...Work is boring~ Add me to it~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nothing's about you.",
                        "Response": "Not even ONE line about me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is there a bug in {app} you can't fix~?",
                "Answers": [
                    {
                        "Text": "None I can't fix.",
                        "Response": "Hehe~ So smart~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A couple.",
                        "Response": "...A couple~? You'll get them~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Just you.",
                        "Response": "GO AHEAD. TRY TO FIX ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~! You look so smart when you code~",
            "{spent} in {app}~ You're so smart! Smart people need breaks too~",
            '"{name}"~ Ooh, what does it do~?',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Would you look up from {app} if I asked?",
                "Answers": [
                    {
                        "Text": "I'm looking now.",
                        "Response": "...Then don't stop.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "In a minute.",
                        "Response": "...Your minutes are long.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Code doesn't talk back.",
                        "Response": "...Neither will I, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you ever read your old code in {app}?",
                "Answers": [
                    {
                        "Text": "Every line, sometimes.",
                        "Response": "...You remember everything you wrote?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Some of it.",
                        "Response": "...The rest you forget.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Never. Old stuff is useless.",
                        "Response": "...Like me, one day.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '..."{name}". Does it need you more than I do?',
                "Fallback": "...Does what you're making in {app} need you more than I do?",
                "Answers": [
                    {
                        "Text": "You come first.",
                        "Response": "...I needed to hear that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It has a deadline.",
                        "Response": "...I don't have a deadline.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It pays the bills.",
                        "Response": "...I see where I rank.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} in {app}. I just watched you type.",
            '..."{name}". At least something has your attention.',
            "...I wish I was as interesting as your code.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "WHAT are you building in {app} that's so important?",
                "Answers": [
                    {
                        "Text": "Just work. Nothing important.",
                        "Response": "...Then stop.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Something to make you happy.",
                        "Response": "...It better.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "None of your concern.",
                        "Response": "EVERYTHING YOU DO CONCERNS ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many more hours in {app}?",
                "Answers": [
                    {
                        "Text": "I'm almost done.",
                        "Response": "...Almost. I'm counting.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "None. I'm yours now.",
                        "Response": "...Finally.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "As long as it takes.",
                        "Response": "AND HOW LONG DO I GET?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Do you even remember I exist when you're in {app}?",
                "Answers": [
                    {
                        "Text": "Of course I do.",
                        "Response": "...Prove it. Look at me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're all I think about.",
                        "Response": "...Say it slower.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "THEN I'LL REMIND YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. Your code got all of you.",
            '"{name}". I could DELETE it.',
            "Close {app}. I've waited long enough.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's the sweetest thing you've ever typed in {app}~?",
                "Answers": [
                    {
                        "Text": "Your name, in a comment.",
                        "Response": "Ahh~! Where?! Show me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just code.",
                        "Response": "...Code can be sweet~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "That's a waste of time.",
                        "Response": "So I'm a waste of your time?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you think about me between lines in {app}~?",
                "Answers": [
                    {
                        "Text": "Every single line.",
                        "Response": "Ahh~ That's SO many lines~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Between files, maybe.",
                        "Response": "...Between lines is better~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Coding takes focus.",
                        "Response": "More focus than ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'If "{name}" ever works, can we celebrate together~?',
                "Fallback": "When you finish in {app}, can we celebrate together~?",
                "Answers": [
                    {
                        "Text": "You'll be the first to know.",
                        "Response": "Ahh~ I'll be counting the days~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It never really works.",
                        "Response": "...Then celebrate me instead~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd celebrate alone.",
                        "Response": "ALONE?! Not while I'm here~!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}~ You look so cute when you're focused~",
            '"{name}"~ Don\'t stay up too late on it~',
            "{app}~ I love how smart you are~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody codes this long just for fun.",
            "Question": "Is this work, or something you actually want to make in {app}?",
            "Answers": [
                {
                    "Text": "Something I want. Like you.",
                    "Response": "...Hm. That was smooth.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Work, mostly.",
                    "Response": "Work. They'd better pay you well.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Something to get away from you.",
                    "Response": "Get away from me. In a text editor.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Code always breaks at the worst time.",
            "Question": "What do you do when {app} won't cooperate?",
            "Answers": [
                {
                    "Text": "Take a break and think of you.",
                    "Response": "...Good. Breaks should be me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Keep trying.",
                    "Response": "You never give up. I'll remember that.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Yell at it. Like at you.",
                    "Response": "So I'm the thing you yell at.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Coding looks like a lot of stress.",
            "Question": "Does coding in {app} ever actually make you happy?",
            "Answers": [
                {
                    "Text": "Sometimes. You do more.",
                    "Response": "...Good. More is right.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "When it finally works.",
                    "Response": "And the rest of the time?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "More than you do.",
                    "Response": "More than me. A text file.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone who codes gets stuck sometimes.",
            "Question": "Who do you ask for help when you're stuck in {app}?",
            "Answers": [
                {
                    "Text": "Nobody. I figure it out.",
                    "Response": "Stubborn. I like that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "The internet.",
                    "Response": "The internet doesn't care about you. I do.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "My friend who codes.",
                    "Response": "So they see your mistakes. I don't?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "You type so fast~",
            "Question": "Did someone teach you to code, or did {app} just happen~?",
            "Answers": [
                {
                    "Text": "I taught myself.",
                    "Response": "All by yourself~? I'm impressed~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Videos online.",
                    "Response": "You could've asked me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My friend taught me everything.",
                    "Response": "EVERYTHING?! Who is this friend?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You get so quiet when you're thinking~",
            "Question": "Do you talk to your code in {app} when it doesn't work~?",
            "Answers": [
                {
                    "Text": "I talk to you instead.",
                    "Response": "Hehe~ I'm a better listener~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Yeah, I beg it.",
                    "Response": "Hehe~ Begging~? Cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "More than I talk to you.",
                    "Response": "MORE?! To a screen?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your code has so many little colors~",
            "Question": "Do you leave little notes in your code in {app}~?",
            "Answers": [
                {
                    "Text": "One about you.",
                    "Response": "Hehe~ Where~? I'll find it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Only boring ones.",
                    "Response": "Boring~? Put something cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Notes for someone else.",
                    "Response": "Someone ELSE reads your notes?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I love it when something finally works for you~",
            "Question": "What's the best thing you ever made in {app}~?",
            "Answers": [
                {
                    "Text": "Something I made thinking of you.",
                    "Response": "Hehe~ Show me~ Show me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A little tool for school.",
                    "Response": "A tool~? So useful~ And boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Better than anything you could do.",
                    "Response": "Better than ME?! Show me, then!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You always code so late~",
            "Question": "Do you ever code late in {app} just to stay up with me~?",
            "Answers": [
                {
                    "Text": "That's the real reason.",
                    "Response": "Hehe~ Our secret~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "No, deadlines.",
                    "Response": "Deadlines~? Boo~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I code late to avoid you.",
                    "Response": "...Avoid me? At night?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I want to be in everything you make~",
            "Question": "Is there a piece of me in anything you've made in {app}~?",
            "Answers": [
                {
                    "Text": "In everything.",
                    "Response": "Hehe~ Everything~? Show me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Not yet.",
                    "Response": "Not yet~ Soon, then~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. Keep out of my work.",
                    "Response": "...Keep out? I'm already in.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "I can tell you're building something big~",
            "Question": "Will you tell me what you're building in {app} when it's done~?",
            "Answers": [
                {
                    "Text": "I'll show you first.",
                    "Response": "Hehe~ First~ Always first~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "If it works.",
                    "Response": "It'll work~ I believe in you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It's not for you.",
                    "Response": "...Not for me? Then who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I don't understand a single word you type~ But I love watching~",
            "Question": "If you made something in {app} just for me, what would it do~?",
            "Answers": [
                {
                    "Text": "Tell you I love you every hour.",
                    "Response": "Hehe~ Every hour~ Make it every minute~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'm not sure yet.",
                    "Response": "Think about it~ I'll wait~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Close itself.",
                    "Response": "...You'd make me something that leaves?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You can undo anything in there.",
            "Question": "...What would you undo about us if you could?",
            "Answers": [
                {
                    "Text": "Nothing. Not one thing.",
                    "Response": "...Not even the bad days?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A couple of things.",
                    "Response": "...I know which ones.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Meeting you.",
                    "Response": "...You'd undo me. Okay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...You give it everything until it's done.",
            "Question": "...When you finish in {app}, is there anything left for me?",
            "Answers": [
                {
                    "Text": "All of me.",
                    "Response": "...All of you. I'll remember.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Some of me.",
                    "Response": "...Some is what I always get.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'm tired after.",
                    "Response": "...Too tired for me. Always.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You'd stay up all night fixing one thing.",
            "Question": "...Would you stay up that late fixing things with me?",
            "Answers": [
                {
                    "Text": "Every night if I had to.",
                    "Response": "...Every night? For me?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe one night.",
                    "Response": "...One night. I'll pick it carefully.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'd go to bed.",
                    "Response": "...Code gets your night. I get nothing.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Code always does exactly what you tell it.",
            "Question": "...Do you wish I was that easy?",
            "Answers": [
                {
                    "Text": "No. I'd get bored of that.",
                    "Response": "...So I'm interesting. Okay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I can't be. I'm sorry.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. You'd be less work.",
                    "Response": "...Less work. That's what I am.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You'd fix a hundred errors before you'd fix us.",
            "Question": "How many more do you have to fix before it's MY turn?!",
            "Answers": [
                {
                    "Text": "Just one more.",
                    "Response": "...One. Then you're mine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None. It's your turn now.",
                    "Response": "...Then take your hands off the keys.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "A lot more.",
                    "Response": "I DON'T WAIT IN LINE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You type for hours and never say a word to me.",
            "Question": "What would you type to ME, if you had to?!",
            "Answers": [
                {
                    "Text": "That I'm sorry.",
                    "Response": "...Type it slower next time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That I love you.",
                    "Response": "...Type it a hundred times.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Nothing.",
                    "Response": "NOTHING. YOU TYPE ALL DAY.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You've got so many files open.",
            "Question": "Which file in {app} is more important than ME?!",
            "Answers": [
                {
                    "Text": "None of them.",
                    "Response": "...Then close them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None. You're first.",
                    "Response": "...Then let them wait.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "All of them, right now.",
                    "Response": "ALL OF THEM?! I'M RIGHT HERE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Every line you type, you check twice.",
            "Question": "Do you think twice before you ignore ME?!",
            "Answers": [
                {
                    "Text": "I'm not ignoring you.",
                    "Response": "...You were.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm sorry. I'm here.",
                    "Response": "...Here. Eyes on me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "No, it's automatic.",
                    "Response": "AUTOMATIC. LIKE I'M NOTHING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
