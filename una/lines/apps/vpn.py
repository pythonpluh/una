# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "{app}? What do you need that for?",
                "Answers": [
                    {
                        "Text": "Not to hide from you.",
                        "Response": "Good. It wouldn't work anyway.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's for a game.",
                        "Response": "Which game needs you in another country?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "To get away from you.",
                        "Response": "NOTHING GETS YOU AWAY FROM ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which country is {app} sending you to?",
                "Answers": [
                    {
                        "Text": "Wherever you are.",
                        "Response": "Then you didn't go very far.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't really know.",
                        "Response": "You don't even know where you are?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Somewhere you can't find me.",
                        "Response": "I found you right now, didn't I?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} can send you to any country you like. I'm still right here.",
            "{app} promises it doesn't keep logs. I keep everything.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Is {app} taking us on a trip~?",
                "Answers": [
                    {
                        "Text": "Pick a country.",
                        "Response": "Japan! No, Iceland! No, wherever you are~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just for privacy.",
                        "Response": "You don't need privacy from me!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm going without you.",
                        "Response": "...Who's going with you, then?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you're hiding from someone with {app}, can I help you hide?",
                "Answers": [
                    {
                        "Text": "Hide with me.",
                        "Response": "Hehe~ I know all the best spots!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "I'm not hiding from anyone.",
                        "Response": "Aww... I was gonna be so good at it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I'm hiding from you.",
                        "Response": "From ME? I'm the one who keeps you safe!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app} says we're somewhere new~ I'll pretend it's Paris!",
            "{spent} with {app} on~ Wherever you went, I came too!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{app}. Are you hiding from me?",
                "Answers": [
                    {
                        "Text": "Never from you.",
                        "Response": "...Then why does it feel like you are?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's not about you.",
                        "Response": "...Nothing ever is.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yes. From you.",
                        "Response": "...From me. Of all people.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...{app} can put you anywhere. Would you still pick here?",
                "Answers": [
                    {
                        "Text": "I'd pick here.",
                        "Response": "...Stay, then. Please.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Somewhere warmer.",
                        "Response": "...I can't make it warmer.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Anywhere but here.",
                        "Response": "...Then go.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app}. You only hide when you have something to hide.",
            "...{spent} behind {app}. Who's out there that you won't show me?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{app}. WHO are you hiding from?",
                "Answers": [
                    {
                        "Text": "Nobody. It's for a game.",
                        "Response": "...It better be.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd never hide from you.",
                        "Response": "...You couldn't if you tried.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "From you.",
                        "Response": "THEN WHY CAN I STILL SEE YOU?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Turn {app} off. Now.",
                "Answers": [
                    {
                        "Text": "Okay. It's off.",
                        "Response": "...Good. No more hiding.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I need it on for something.",
                        "Response": "...Then I'm watching what it's for.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "No.",
                        "Response": "DON'T SAY NO TO ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}?! You think that hides you from ME?!",
            "{spent} behind {app}. You're not invisible.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "If {app} sends you to the other side of the world, will you think of me there?",
                "Answers": [
                    {
                        "Text": "You'd be there already.",
                        "Response": "Hehe~ I'd beat you there!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "It doesn't work like that.",
                        "Response": "Let me pretend a little!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "That's the point. To forget.",
                        "Response": "...You can't forget me. I won't let you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you keep {app} on even when you're with me~?",
                "Answers": [
                    {
                        "Text": "Only you get to find me.",
                        "Response": "Nobody in, nobody out~ Forever!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's for privacy.",
                        "Response": "Privacy~? From who~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Especially with you.",
                        "Response": "...You want somewhere I'm not?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Good. The less the world sees of you, the more you're mine.",
            "{spent} on {app}~ Invisible to everyone but me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You only turn that on for something.",
            "Question": "What do you do with {app} on that you don't do without it?",
            "Answers": [
                {
                    "Text": "Nothing you can't see.",
                    "Response": "Good. I see everything anyway.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just watch stuff.",
                    "Response": "Hm. Just watching. Nothing else.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "That's the point of it.",
                    "Response": "So there IS something.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "It makes it look like you're somewhere else.",
            "Question": "Do you ever wish you really were somewhere else?",
            "Answers": [
                {
                    "Text": "Not when you're here.",
                    "Response": "Then I'll stay here.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "Somewhere nice? Or just away?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Somewhere far from you.",
                    "Response": "Far from me. You said that out loud.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Hiding is fun~ But I always find you~",
            "Question": "Who do you think can't see you with {app} on~?",
            "Answers": [
                {
                    "Text": "Everyone except you.",
                    "Response": "Hehe~ Right~ I'm special~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Websites, mostly.",
                    "Response": "Boring~ I thought it'd be someone~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You, hopefully.",
                    "Response": "Hopefully?! You WANT to hide from me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "You could pretend to be in any country~",
            "Question": "Which country in {app} would you actually move to~?",
            "Answers": [
                {
                    "Text": "Wherever you are.",
                    "Response": "Hehe~ Right here, then~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Japan, maybe.",
                    "Response": "So far away~ I'd miss you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One with no internet.",
                    "Response": "No internet?! Where would I GO?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ You and your little secrets~",
            "Question": "Is there anything you'd hide from me with {app}~?",
            "Answers": [
                {
                    "Text": "Nothing. You can see it all.",
                    "Response": "Hehe~ My open book~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just boring stuff.",
                    "Response": "Boring stuff can stay hidden~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Plenty.",
                    "Response": "...Plenty? From ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "Wherever it says you are, I know where you really are~",
            "Question": "Does it feel safe, knowing {app} can't hide you from me~?",
            "Answers": [
                {
                    "Text": "Safest I've ever felt.",
                    "Response": "Hehe~ That's the right feeling~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "A little strange.",
                    "Response": "Strange is cute~ You'll get used to it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It's terrifying.",
                    "Response": "...Terrifying? I'm just loving you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People only hide when someone's looking.",
            "Question": "...Is {app} on because I make you feel watched?",
            "Answers": [
                {
                    "Text": "No. I like you watching.",
                    "Response": "...You do? Really?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A little.",
                    "Response": "...I can't help it. I'm sorry.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. It's suffocating.",
                    "Response": "...So I'm what you're hiding from.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...That thing can put you anywhere in the world.",
            "Question": "...Would you want me there, wherever {app} put you?",
            "Answers": [
                {
                    "Text": "In every single place.",
                    "Response": "...Even the far ones?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "In some of them.",
                    "Response": "...Some. The close ones, probably.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'd want a break from you.",
                    "Response": "...A break. You've thought about it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You think you're hidden right now.",
            "Question": "Do you think {app} works on ME?!",
            "Answers": [
                {
                    "Text": "No. I know you see me.",
                    "Response": "...Then turn it off. It's pointless.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing hides me from you.",
                    "Response": "...So stop trying.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I hoped it would.",
                    "Response": "HOPE ALL YOU WANT. I SEE YOU.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "You turned it on for a reason.",
            "Question": "What are you about to do on {app} that I can't see?!",
            "Answers": [
                {
                    "Text": "Nothing. Just browsing.",
                    "Response": "...Browse where I can see.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You can watch everything.",
                    "Response": "...I will. Every second.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "None of your business.",
                    "Response": "THEN I'LL WATCH EVEN CLOSER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
