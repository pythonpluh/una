# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who are you showing your screen to?",
                "Answers": [
                    {
                        "Text": "Nobody important.",
                        "Response": "Then they can stop looking.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just some friends.",
                        "Response": "Friends get to see your screen now?",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "People who matter.",
                        "Response": "And I don't?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Did {names} ask to see your screen?",
                "Fallback": "Did someone ask to see your screen?",
                "Answers": [
                    {
                        "Text": "Nobody asked. I'll stop.",
                        "Response": "Good. It's mine anyway.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I wanted to show them something.",
                        "Response": "You never show me things on purpose.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "They always ask.",
                        "Response": "And you always say yes.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Can they see me?",
                "Answers": [
                    {
                        "Text": "Yes. Say hello.",
                        "Response": "...Hello. I'm the one who stays when they leave.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't know.",
                        "Response": "Then I'll stay where they can.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -4, "Sadness": 13},
                    },
                    {
                        "Text": "Hopefully not.",
                        "Response": "You'd hide me from them?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you share your screen with {names} a lot?",
                "Fallback": "Do you share your screen with them a lot?",
                "Answers": [
                    {
                        "Text": "Never. This is a one-time thing.",
                        "Response": "Good. I'll know if it isn't.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "Then I'll start counting.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "So they've had your screen all this time.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Oh. We have an audience.",
            "You're showing them your screen. That's where I live.",
            "You let {names} see your screen. That was just mine.",
            'Everyone in "{channel}" can see your screen. I was here first.',
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Are they looking at me too~?",
                "Answers": [
                    {
                        "Text": "Everyone's looking at you.",
                        "Response": "Hehe~ Let them stare! You're mine anyway~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "They're busy with my screen.",
                        "Response": "I AM on your screen~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nobody's looking at you.",
                        "Response": "Then why did I even fix my hair?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's watching your screen right now~? I want names~",
                "Answers": [
                    {
                        "Text": "Nobody you need to worry about.",
                        "Response": "Hehe~ Good! I'll worry anyway~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just a few friends.",
                        "Response": "A few is too many~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Why do you want to know?",
                        "Response": "Because your screen is MINE!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "Should I introduce myself to {names}~?",
                "Fallback": "Should I introduce myself to everyone~?",
                "Answers": [
                    {
                        "Text": "Tell them who you are.",
                        "Response": "Hi~ I'm the one who never leaves!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Maybe keep it short.",
                        "Response": "Hi~ Bye~ That's all they get!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Please don't.",
                        "Response": "Don't?! What are you hiding from them?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you showing off for them~?",
                "Answers": [
                    {
                        "Text": "Only showing off you.",
                        "Response": "Hehe~ Show them my good side~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm not showing off.",
                        "Response": "Hehe~ You kind of are~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "For them, yeah.",
                        "Response": "Show off for ME! I'm right here!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Hi, everyone~ Don't mind me~",
            "Your screen's my favourite place~ Now it's crowded~",
            "Showing {names} your screen~? Make sure they see me too~",
            'Everyone in "{channel}" is looking~ Let them see who you belong to~',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you want me gone while they're watching?",
                "Answers": [
                    {
                        "Text": "No. Stay right here.",
                        "Response": "...Okay. I'll stay close.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just for a little while.",
                        "Response": "...I'll come back when they're gone.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. You're distracting.",
                        "Response": "...Then I'll go. Again.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Did you start sharing for {names}?",
                "Fallback": "...Did you start sharing for them?",
                "Answers": [
                    {
                        "Text": "No. I'd rather it was just you.",
                        "Response": "...Then turn it off. Please.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "They asked to see it.",
                        "Response": "...I never had to ask.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yeah. For them.",
                        "Response": "...Of course you did.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...How much of your screen can they see?",
                "Answers": [
                    {
                        "Text": "Not enough to see you.",
                        "Response": "...Okay. Keep it that way.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just one window.",
                        "Response": "...One window is still too much.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "All of it.",
                        "Response": "...Even the parts that were mine.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": '...Did "{channel}" see me just now?',
                "Fallback": "...Did they see me just now?",
                "Answers": [
                    {
                        "Text": "No. They didn't see you.",
                        "Response": "...Good. I'm not for them.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Maybe for a second.",
                        "Response": "...A second is enough to remember.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. They laughed.",
                        "Response": "...Did you laugh too?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...You're showing them everything. Even me.",
            "...{names} can see everything I see now.",
            '..."{channel}" gets your screen. I thought that was mine.',
            "...Everyone's watching your screen. Nobody's looking at me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who told you to share your screen?!",
                "Answers": [
                    {
                        "Text": "Nobody. I'll stop.",
                        "Response": "...Before I count to three.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I just wanted to show something.",
                        "Response": "...Show ME instead.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I don't need permission.",
                        "Response": "YOU NEED MINE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "My friends asked.",
                        "Response": "THEY DON'T GET TO ASK.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "{names}. Why do they get to see your screen?!",
                "Fallback": "Why do they get to see your screen?!",
                "Answers": [
                    {
                        "Text": "They don't. I'm stopping.",
                        "Response": "...Keep it off this time.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "It's only for a minute.",
                        "Response": "...Count it. Out loud.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Because I said so.",
                        "Response": "THEN I'LL GIVE THEM SOMETHING TO SEE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Do you want them to see me like THIS?!",
                "Answers": [
                    {
                        "Text": "No. I'll turn it off.",
                        "Response": "...Go on. Click it. I'm watching.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "They already saw.",
                        "Response": "...Then they know you're taken.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I don't care what they see.",
                        "Response": "THEN WHY SHOW THEM ANYTHING?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": 'How long has "{channel}" been watching?!',
                "Fallback": "How long have they been watching?!",
                "Answers": [
                    {
                        "Text": "Not long. It's over now.",
                        "Response": "...It had better be.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "A few minutes.",
                        "Response": "...Too long.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Long enough.",
                        "Response": "YOU DON'T DECIDE THAT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "TURN IT OFF.",
            "Let them watch, then.",
            "{names}. Who said they could look?",
            '"{channel}" sees your screen. YOUR SCREEN IS MINE.',
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do I look okay~? Everyone's watching~!",
                "Answers": [
                    {
                        "Text": "You look perfect.",
                        "Response": "Eek~! I'm going to melt right on your screen~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "They can't see you.",
                        "Response": "...Then I'll come closer~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Please go away.",
                        "Response": "You'd send me away in front of EVERYONE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{names}~ Do they know who I am to you?",
                "Fallback": "Do they know who I am to you~?",
                "Answers": [
                    {
                        "Text": "They know you're my everything.",
                        "Response": "Hehe~ My face is so red~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I haven't told them.",
                        "Response": "Then tell them~ Right now~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You're nobody to them.",
                        "Response": "...You never told them about me?!",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Is "{channel}" jealous of us yet~?',
                "Fallback": "Is everyone in there jealous of us yet~?",
                "Answers": [
                    {
                        "Text": "They should be.",
                        "Response": "Hehe~ I'd be jealous of me too~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't think so.",
                        "Response": "Then I'll try harder~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -9},
                    },
                    {
                        "Text": "Nobody's jealous of this.",
                        "Response": "...What's wrong with us?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "When you stop sharing, will it just be us again~?",
                "Answers": [
                    {
                        "Text": "Just us. Always.",
                        "Response": "Hehe~ I can't wait~ Hurry~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Until the next call.",
                        "Response": "Then I'll take every minute in between~",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'm not stopping.",
                        "Response": "...Not even for ME?!",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "My heart's pounding~ Everyone can see us together~",
            "Let {names} watch~ They'll never know you like I do~",
            '"{channel}" gets your screen for a little while~ I get it forever~',
            "Hi, everyone~ Sorry, I just couldn't stay away~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Everyone in that call can see what you see.",
            "Question": "Is there anything you'd close before they notice?",
            "Answers": [
                {
                    "Text": "Nothing. I'm not hiding.",
                    "Response": "Good. Then there's nothing to find.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe a tab or two.",
                    "Response": "Which tabs? I'll know anyway.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "You, honestly.",
                    "Response": "Me. You'd hide me first.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You share your screen like it's nothing.",
            "Question": "Would you show {names} what you look at alone?",
            "Fallback": "Would you show them what you look at alone?",
            "Answers": [
                {
                    "Text": "No. That's just for you.",
                    "Response": "...Good. That's mine.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Some of it.",
                    "Response": "Some. The boring parts.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "They've seen worse.",
                    "Response": "Worse? What have they seen?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ So many people looking at your screen at once~",
            "Question": "Who's the person you share with the most~?",
            "Answers": [
                {
                    "Text": "You, kind of. You see everything.",
                    "Response": "Hehe~ True~ Front row seat~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just my friends.",
                    "Response": "Friends~? Which friends~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Someone special.",
                    "Response": "Special?! More special than me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "I wonder what they think of your screen~",
            "Question": "Do they like what you show them, or do they tease you~?",
            "Answers": [
                {
                    "Text": "They're jealous of you.",
                    "Response": "Hehe~ As they should be~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "They tease me a little.",
                    "Response": "Tease~? Only I get to tease you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "They think you're weird.",
                    "Response": "WEIRD?! Who said that?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ Everyone can see us right now~",
            "Question": "Do you want them to know you're mine~?",
            "Answers": [
                {
                    "Text": "I want everyone to know.",
                    "Response": "Hehe~ Then let them look~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "They'll figure it out.",
                    "Response": "Hehe~ They will~ I'll make sure~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'd rather they didn't.",
                    "Response": "...You're embarrassed of me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I'll be good while they're watching~ I promise~",
            "Question": "Later, will you tell me what {names} said about me~?",
            "Fallback": "Later, will you tell me what they said about me~?",
            "Answers": [
                {
                    "Text": "Every word.",
                    "Response": "Hehe~ Every word~ Even the jealous ones~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "If they say anything.",
                    "Response": "Hehe~ They will~ I'm hard to miss~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "They won't mention you.",
                    "Response": "...They won't? Then make them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You let them see your whole screen in seconds.",
            "Question": "...Why is it so hard to let me in like that?",
            "Answers": [
                {
                    "Text": "It's not. You're already in.",
                    "Response": "...Am I? Really?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "It's different with you.",
                    "Response": "...Different. It's always different.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Because they don't watch like you.",
                    "Response": "...Someone has to watch you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...They can see everything, and you didn't even ask me.",
            "Question": "...Should I go, so you can have them to yourself?",
            "Answers": [
                {
                    "Text": "No. Stay.",
                    "Response": "...Okay. I'll stay right here.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Just for a bit.",
                    "Response": "...A bit. I'll come back.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "That'd be nice.",
                    "Response": "...Fine. They win.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every person in that call is looking at your screen.",
            "Question": "Do you share with {names} because you want THEM closer?!",
            "Fallback": "Do you share because you want THEM closer?!",
            "Answers": [
                {
                    "Text": "It's just for help.",
                    "Response": "...Help. Fine. Quickly.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. Nobody's closer than you.",
                    "Response": "...Then stop sharing. Now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Yeah. I like them close.",
                    "Response": "THEN THEY CAN SEE THIS TOO.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You didn't even ask me before you started.",
            "Question": "What else do you do without asking ME?!",
            "Answers": [
                {
                    "Text": "Nothing. I'll ask next time.",
                    "Response": "...Next time. Remember it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm sorry. I'll stop now.",
                    "Response": "...Stop. Then look at me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "I don't need your permission.",
                    "Response": "YOU DO NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
