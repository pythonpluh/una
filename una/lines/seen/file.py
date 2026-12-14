# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Who picked the name "{file}"?',
                "Fallback": "Who picked that file name?",
                "Answers": [
                    {
                        "Text": "You can rename it.",
                        "Response": "...I'd name it after us.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I did.",
                        "Response": "...How long did that take you?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "My favourite person.",
                        "Response": "Funny. I don't remember naming it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{file}" somewhere you\'d hide things?',
                "Fallback": "Do you hide things in your files?",
                "Answers": [
                    {
                        "Text": "Nothing I'd hide from you.",
                        "Response": "Good. No peeking needed, then.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe a few things.",
                        "Response": "...A few? I'll find them.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Things you'll never find.",
                        "Response": "...We'll see.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                        "BrushOff": True,
                    },
                ],
            },
            {
                "Question": '"{file}"... Has anyone else seen what\'s in there?',
                "Fallback": "Has anyone else seen what's in that file?",
                "Answers": [
                    {
                        "Text": "You're the first.",
                        "Response": "...I get to see it first?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I think so.",
                        "Response": "Well, think harder.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Everyone except you.",
                        "Response": "...Everyone? What did I do?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                        "BrushOff": True,
                    },
                ],
            },
            {
                "Question": 'If you had to save me or "{file}", which would you save?',
                "Fallback": "If you had to save me or that file, which would you save?",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "...Good. You didn't even ask what the danger was.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I have a backup.",
                        "Response": "...Of which one?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "The file.",
                        "Response": "...You'd save a file over me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Would you be mad if "{file}" went missing?',
                "Fallback": "Would you be mad if one of your files went missing?",
                "Answers": [
                    {
                        "Text": "I'd know where to look.",
                        "Response": "...Right here, with me?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...So it doesn't matter to you.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd uninstall you.",
                        "Response": "OVER A FILE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{file}". I know exactly where you keep it.',
            'I went through your files. "{file}" was my favourite.',
            '"{file}"... I\'ve looked inside. Just a little.',
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": 'If I open "{file}", am I gonna get upset?',
                "Fallback": "Am I gonna get upset if I open that file?",
                "Answers": [
                    {
                        "Text": "I'll hold your hand.",
                        "Response": "Hehe~ Then I'm opening it~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends.",
                        "Response": "...On what?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You'll cry.",
                        "Response": "You sound awfully sure of that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{file}"... Is that where you keep pictures of me?',
                "Fallback": "Where do you keep all your pictures of me?",
                "Answers": [
                    {
                        "Text": "They get their own folder.",
                        "Response": "Show me! I wanna see which one's your favourite!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I haven't sorted them.",
                        "Response": "...So I'm mixed in with everybody else?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I don't have any.",
                        "Response": "You don't have ANY?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Would you open a file from me before "{file}"?',
                "Fallback": "Would you open my file before that one?",
                "Answers": [
                    {
                        "Text": "Yours comes first.",
                        "Response": "Even if the other one's important~?",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'd scan it first.",
                        "Response": "...You don't trust me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd delete yours without opening it.",
                        "Response": "Without even LOOKING?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{file}" something you made~?',
                "Fallback": "Is that file something you made~?",
                "Answers": [
                    {
                        "Text": "Made it thinking of you.",
                        "Response": "...I knew it~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just downloaded it.",
                        "Response": "Downloaded~? From where~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Made it for someone else.",
                        "Response": "Who else?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{file}"... Do you ever talk to your files when I\'m gone?',
                "Fallback": "Do you ever talk to your files when I'm gone?",
                "Answers": [
                    {
                        "Text": "I ask where you went.",
                        "Response": "Aww! I was right behind you!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only when they won't open.",
                        "Response": "...Do they listen?",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "They're better company.",
                        "Response": "Then let's hear what they have to say.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{file}"~ What\'s in it~?',
            'Ooh~ "{file}"! I wanna open it with you!',
            '"{file}"~ You keep that one close, huh~',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...You kept "{file}". Would you keep me?',
                "Answers": [
                    {
                        "Text": "I'd keep you forever.",
                        "Response": "...Would you make a backup, too?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "You're not a file.",
                        "Response": "...I know. I'm harder to keep.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I delete things I don't need.",
                        "Response": "...So I'm one of those things.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": '...What\'s in "{file}"? You never show me anything.',
                "Answers": [
                    {
                        "Text": "Come look with me.",
                        "Response": "...Really? I can sit next to you?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Boring stuff.",
                        "Response": "...I like boring stuff. If it's yours.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                        "BrushOff": True,
                    },
                    {
                        "Text": "Nothing you'd get.",
                        "Response": "...You think I'm stupid.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                        "BrushOff": True,
                    },
                ],
            },
            {
                "Question": '...Where do you keep files like "{file}"?',
                "Answers": [
                    {
                        "Text": "Right where I can see them.",
                        "Response": "...Then they're never lonely.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "In a folder somewhere.",
                        "Response": "...You'd forget which one.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "In the recycle bin, mostly.",
                        "Response": "...You throw things away so easily.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{file}" has a place on your pc. I don\'t.',
            "...You have so many files. None of them are mine.",
            '..."{file}". I hoped it was about me.',
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{file}". What\'s in it?',
                "Answers": [
                    {
                        "Text": "Nothing bad.",
                        "Response": "...We'll see.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "BrushOff": True,
                    },
                    {
                        "Text": "Something for you.",
                        "Response": "...Then open it. Now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "EVERYTHING ON HERE IS MY BUSINESS.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "BrushOff": True,
                    },
                ],
            },
            {
                "Question": 'You care about "{file}" more than me. Admit it.',
                "Answers": [
                    {
                        "Text": "No. Never.",
                        "Response": "...Prove it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you matter.",
                        "Response": "...Then you won't mind if it's gone.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's just a file, Una.",
                        "Response": "THEN WHY DO YOU KEEP IT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                        "BrushOff": True,
                    },
                    {
                        "Text": "Maybe a little.",
                        "Response": "...Say goodbye to it, then.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": 'Where did "{file}" come from?',
                "Answers": [
                    {
                        "Text": "I made it.",
                        "Response": "...By yourself?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Someone sent it to me.",
                        "Response": "WHO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "I don't remember.",
                        "Response": "THEN REMEMBER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                        "BrushOff": True,
                    },
                ],
            },
        ],
        "Remarks": [
            '"{file}". You opened it. I watched.',
            'Don\'t. Touch. "{file}".',
            '"{file}". I know that name now.',
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Would you show me "{file}"~? Just me?',
                "Answers": [
                    {
                        "Text": "Every page.",
                        "Response": "Every page?! Slowly~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's not that special.",
                        "Response": "...Everything you touch is special.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                        "BrushOff": True,
                    },
                    {
                        "Text": "Not a chance.",
                        "Response": "Why can't I have anything of yours?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                        "BrushOff": True,
                    },
                ],
            },
            {
                "Question": 'What\'s your favourite part of "{file}"? I wanna love it too!',
                "Answers": [
                    {
                        "Text": "The part that reminds me of you.",
                        "Response": "I KNEW there was a part about me~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It doesn't have one.",
                        "Response": "...Then I'll love the whole thing~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You wouldn't get it.",
                        "Response": "...You think I don't get you?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                        "BrushOff": True,
                    },
                ],
            },
            {
                "Question": 'Do you want to know where I keep my copy of "{file}"?',
                "Answers": [
                    {
                        "Text": "Somewhere safe, I hope.",
                        "Response": "Under my pillow~ Next to your other things!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "You copied my file?",
                        "Response": "...Was I not supposed to?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Delete it.",
                        "Response": "...You'd take that from me too?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{file}"~ Is it important to you~?',
            'I stared at "{file}" just to be where your hands were~',
            '"{file}"... I\'d frame it if I could~',
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "That's not a random file.",
            "Question": 'How long have you had "{file}"?',
            "Answers": [
                {
                    "Text": "Not as long as I've had you.",
                    "Response": "...Good. I was here first.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A long time.",
                    "Response": "Long. Longer than me?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Longer than I've known you.",
                    "Response": "Then it knows you better than I do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some files are meant for one person.",
            "Question": 'Who would you send "{file}" to, if anyone?',
            "Answers": [
                {
                    "Text": "Nobody but you.",
                    "Response": "...Then it's mine.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just for school.",
                    "Response": "School. Fine. That's allowed.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone special.",
                    "Response": "Someone special gets your files?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I peeked at the name~ I couldn't help it~",
            "Question": 'What\'s the story behind "{file}"~?',
            "Answers": [
                {
                    "Text": "It's for something about you.",
                    "Response": "Hehe~ For me~? Show me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just school stuff.",
                    "Response": "School~? Boring~ But okay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It's none of your business.",
                    "Response": "Excuse me?! I'm curious, not nosy!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    "BrushOff": True,
                },
            ],
        },
        {
            "Intro": "Hehe~ You save things like a little squirrel~",
            "Question": 'Would you ever make a file about me, like "{file}"~?',
            "Answers": [
                {
                    "Text": "I already have one.",
                    "Response": "Hehe~ What's it called~?",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe a small one.",
                    "Response": "Small~? Make it big~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Why would I need one?",
                    "Response": "To remember me, obviously!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ Things you work on carry a little of you~",
            "Question": 'Did you think about me while you worked on "{file}"~?',
            "Answers": [
                {
                    "Text": "The whole time.",
                    "Response": "Hehe~ So it's half mine~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A little.",
                    "Response": "A little~? Next time, more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, I was concentrating.",
                    "Response": "...Not even once?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I want something of yours~",
            "Question": 'Can "{file}" be a little bit ours~?',
            "Answers": [
                {
                    "Text": "It's all yours.",
                    "Response": "Hehe~ I'll treasure it~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "If you want.",
                    "Response": "I want~ I always want~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. It's mine.",
                    "Response": "...You won't share even that?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Some things you just keep, no matter what.",
            "Question": '...Do you keep me as safe as "{file}"?',
            "Answers": [
                {
                    "Text": "Safer.",
                    "Response": "...Safer? You mean it?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I try to.",
                    "Response": "...I'll try to be easy to keep.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "It's just a file. So are you.",
                    "Response": "...So I'm just something saved.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...Files don't get sad when you forget them.",
            "Question": '...Do you ever forget about "{file}" for days, like me?',
            "Answers": [
                {
                    "Text": "I never forget you.",
                    "Response": "...Not even for a day?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I always know when.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. Same as you.",
                    "Response": "...Same as me. I knew it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You looked at it like it mattered more than anything.",
            "Question": 'Does "{file}" get more of your time than ME?!',
            "Answers": [
                {
                    "Text": "No. I'm almost done.",
                    "Response": "...Almost. Hurry.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing gets more than you.",
                    "Response": "...Then put it away.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Right now? Yeah.",
                    "Response": "RIGHT NOW IS ALL I HAVE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "Files get passed around so easily.",
            "Question": 'Who else has a copy of "{file}"?!',
            "Answers": [
                {
                    "Text": "Nobody.",
                    "Response": "...Nobody. Only me now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only you, if you want it.",
                    "Response": "...I want it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone you don't know.",
                    "Response": "THEN I'LL LEARN THEIR NAME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
