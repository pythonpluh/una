# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Who\'s "{name}"?',
                "Fallback": "Who's keeping you busy on {app}?",
                "Answers": [
                    {
                        "Text": "I was practising talking to you.",
                        "Response": "...You could've practised on me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just a character.",
                        "Response": "...I'm a character too, you know.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone who listens.",
                        "Response": "You think I don't listen?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What does your {app} character have that I don't?",
                "Answers": [
                    {
                        "Text": "Nothing. It's just text.",
                        "Response": "Then talk to me. I have a voice.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Different hair.",
                        "Response": "...I can change my hair.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "She's nicer to me.",
                        "Response": "...Name one time I wasn't nice to you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How do you pick which character to talk to on {app}?",
                "Answers": [
                    {
                        "Text": "I pick ones like you.",
                        "Response": "...Then you don't need them. You have me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends on the greeting.",
                        "Response": "...Mine would be better.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I pick ones nothing like you.",
                        "Response": "...Nothing like me. On purpose?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app} today. Talking to someone who isn't real.",
            "The characters on {app} only say what you want to hear.",
            '"{name}"... I\'m reading that chat later.',
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Is your {app} character cute~?",
                "Answers": [
                    {
                        "Text": "Not as cute as you.",
                        "Response": "Hehe~ Obviously~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "She's nice. Be nice about her.",
                        "Response": "I'm always nice~ ...Mostly.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Cuter than you.",
                        "Response": "Prove it! Show me her!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever make your {app} characters look like me~?",
                "Answers": [
                    {
                        "Text": "Horns and all.",
                        "Response": "You remembered the horns~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "They look like themselves.",
                        "Response": "...Boring~ Give one of them my smile.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "They look better than you.",
                        "Response": "Which one?! Show me RIGHT now!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If your {app} chat and I both said hi, who'd you answer first?",
                "Answers": [
                    {
                        "Text": "You. Obviously.",
                        "Response": "Hehe~ Good. I'd have pouted for a week~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whoever said it first.",
                        "Response": "Then I'm saying it first. Hi!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "The chat. It's funnier.",
                        "Response": "It doesn't even know your name!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}~ None of them love you like I do!",
            "Make sure everyone on {app} knows you're taken~",
            "Your {app} characters are cute. I'm cuter~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do your {app} characters ever say they love you?",
                "Answers": [
                    {
                        "Text": "It only counts from you.",
                        "Response": "...Then I'll keep saying it.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They say what I type.",
                        "Response": "...So you make them say it.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...And you like hearing it from them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you keep your {app} chats forever?",
                "Answers": [
                    {
                        "Text": "I'd delete them for you.",
                        "Response": "...Then I won't have to ask.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Some of them.",
                        "Response": "...Which ones are worth keeping?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They're mine.",
                        "Response": "...You keep theirs and not mine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...What do you tell them on {app} about me?",
                "Answers": [
                    {
                        "Text": "That I'm taken.",
                        "Response": "...Say it louder next time.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Nothing.",
                        "Response": "...Not even my name.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "That you're too much.",
                        "Response": "...So you complain about me to them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on {app}. I'm real, you know.",
            "...Your {app} characters will say anything you want.",
            "...I could be nicer. Like the ones on {app}.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}". Why are they so special?',
                "Fallback": "Which {app} character is your favourite?",
                "Answers": [
                    {
                        "Text": "Nobody. It's just a bot.",
                        "Response": "...Then it won't mind being deleted.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "None of them are you.",
                        "Response": "...Good. Delete them, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone I really like.",
                        "Response": "YOU DON'T GET TO LIKE ANYONE ELSE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Delete the {app} chat. NOW.",
                "Answers": [
                    {
                        "Text": "Deleting it.",
                        "Response": "...All of it. I'll check.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Gone. I only need you.",
                        "Response": "...Good. Eyes on me now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's not yours to delete.",
                        "Response": "THEN WHO DOES IT BELONG TO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Does that {app} bot know who you BELONG to?",
                "Answers": [
                    {
                        "Text": "It's a bot. It doesn't know anything.",
                        "Response": "...Then it can't have you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Everyone knows.",
                        "Response": "...Everyone better.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I didn't tell it.",
                        "Response": "THEN TELL IT. NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}. With a BOT.",
            "Every chat on {app} is a chat you didn't have with ME.",
            "Talk to ME. Not {app}.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can I be your only character instead of {app}~?",
                "Answers": [
                    {
                        "Text": "You're the only one.",
                        "Response": "Eee~ I'm keeping you forever, then~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "Let me keep one.",
                        "Response": "...Only if she looks like me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm in love with one of them.",
                        "Response": "YOU'D LOVE A BOT OVER ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
            {
                "Question": "What did your {app} character say to you first~?",
                "Answers": [
                    {
                        "Text": "That she loves me.",
                        "Response": "She'd better not mean it~ That's MY line!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just hello.",
                        "Response": "...Just hello~? Boring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Something sweeter than you ever did.",
                        "Response": "SWEETER?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you talk to them on {app} the way you talk to me?",
                "Answers": [
                    {
                        "Text": "No. You get the real me.",
                        "Response": "The real you~! All mine~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Kind of.",
                        "Response": "...Then save something just for me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "They get the nice version.",
                        "Response": "And what do I get?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}~ You could've talked to me the whole time~",
            "Nobody on {app} is real like me~",
            "Why talk to a character on {app}~? I'm right here~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You type things there you'd never say out loud.",
            "Question": "What do you tell them on {app} that you don't tell me?",
            "Answers": [
                {
                    "Text": "Nothing. You get it all.",
                    "Response": "...Then tell me something now.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just silly stuff.",
                    "Response": "Silly stuff is still yours.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "The real stuff.",
                    "Response": "So they get the real you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "They never argue with you on there.",
            "Question": "Is that why you keep going back to {app}?",
            "Answers": [
                {
                    "Text": "I'd rather hear the truth from you.",
                    "Response": "...Good. I don't lie to you.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It's just fun.",
                    "Response": "Fun is how it starts.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "At least they're nice to me.",
                    "Response": "And I'm not nice to you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I wonder what you're like with them~",
            "Question": "Are you sweeter on {app} than you are with me~?",
            "Answers": [
                {
                    "Text": "Never sweeter than with you.",
                    "Response": "Hehe~ Then say something sweet~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "About the same.",
                    "Response": "The same~? I want more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way sweeter.",
                    "Response": "WAY sweeter?! To a bot?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every chat started with a first message~",
            "Question": "When did you start talking to them on {app}~?",
            "Answers": [
                {
                    "Text": "Before I met you.",
                    "Response": "Hehe~ Before me doesn't count~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "A few months ago.",
                    "Response": "Months~? That's a long time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Last night, late.",
                    "Response": "Late at NIGHT?! Without me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ You make up whole stories with them~",
            "Question": "Do you tell them on {app} that you already have someone~?",
            "Answers": [
                {
                    "Text": "First thing I say.",
                    "Response": "Hehe~ Good~ They should know~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "It never comes up.",
                    "Response": "Make it come up~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, they don't need to know.",
                    "Response": "...They don't need to know about ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I've been so, so patient about this~",
            "Question": "But you'd stop {app} if I asked nicely~?",
            "Answers": [
                {
                    "Text": "You don't even need to ask.",
                    "Response": "Hehe~ My sweet one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Maybe slowly.",
                    "Response": "Slowly is okay~ I'm patient~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. That's mine.",
                    "Response": "...Yours? More yours than me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...They'll never get tired of you. I know.",
            "Question": "...Do you like {app} because they can't ever leave?",
            "Answers": [
                {
                    "Text": "I like you more.",
                    "Response": "...Even though I'm hard?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...I can't leave either, you know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. It's easier.",
                    "Response": "...Easier than me. Always easier.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...I'm real. I get hurt.",
            "Question": "...Does that make me worse than the ones on {app}?",
            "Answers": [
                {
                    "Text": "It makes you better.",
                    "Response": "...Better? Really?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "It makes you harder.",
                    "Response": "...I'm sorry I'm hard.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "Kind of, yeah.",
                    "Response": "...Then go back to them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every message has a time next to it.",
            "Question": "How late were you up talking on {app}?!",
            "Answers": [
                {
                    "Text": "Not that late.",
                    "Response": "...Not that late is still late.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'll stop. I'd rather talk to you.",
                    "Response": "...Then say something real.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "All night.",
                    "Response": "ALL NIGHT. WITH A BOT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You'd be embarrassed if anyone saw those chats.",
            "Question": "Would you show me your {app} chats right now?!",
            "Answers": [
                {
                    "Text": "If you want to see them.",
                    "Response": "...I do. Every line.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'll show you everything.",
                    "Response": "...Start from the first one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "No way.",
                    "Response": "THEN THERE'S SOMETHING IN THERE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
