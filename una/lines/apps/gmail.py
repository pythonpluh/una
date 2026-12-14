# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who's writing to you on Gmail?",
                "Answers": [
                    {
                        "Text": "I wish it was you.",
                        "Response": "...You mean that?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's a receipt.",
                        "Response": "Oh! Did you buy me something?",
                        "ReactionImage": "una/face_talk_open.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "A secret admirer.",
                        "Response": "...That wasn't me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"... Who sent you that?',
                "Answers": [
                    {
                        "Text": "Just an ad.",
                        "Response": "Then delete it~ For me~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Someone from school.",
                        "Response": "...Do they write to you a lot?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Stop reading my email.",
                        "Response": "...Then stop hiding things in it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Gmail's open. So many people want your attention.",
            '"{name}"... Should I be worried about that one?',
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Which Gmail emails do you star~?",
                "Answers": [
                    {
                        "Text": "Only the sweet ones.",
                        "Response": "Hehe~ Gold stars for sweet ones~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Stuff to read later.",
                        "Response": "...Later. You always say later.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "The ones you'd hate.",
                        "Response": "Why would I hate them?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"~? Are you going to answer that one?',
                "Answers": [
                    {
                        "Text": "Right after you.",
                        "Response": "Hehe~ Sign it nicely~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It doesn't need an answer.",
                        "Response": "...Good. Less typing~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Stop reading my email.",
                        "Response": "Since when is your email off limits?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Gmail~ Mark everything as read and come play with me!",
            '"{name}"~ That\'s going in my notes about you!',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Does anyone ever write to your Gmail just to say hi?",
                "Answers": [
                    {
                        "Text": "Only you would.",
                        "Response": "...Then I'll say hi. Every day.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...That's kind of sad.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, lots of people.",
                        "Response": "...Then you don't need mine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '...Will you still be here after "{name}"?',
                "Answers": [
                    {
                        "Text": "I'm right here.",
                        "Response": "...Okay. Stay there.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "After I reply.",
                        "Response": "...I'll wait until you're done.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'm busy.",
                        "Response": "...You always are.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Gmail. Everyone else gets to write to you.",
            '..."{name}". I hope it\'s good news, at least.',
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who keeps emailing you on Gmail?!",
                "Answers": [
                    {
                        "Text": "Just ads and school stuff.",
                        "Response": "...Fine. Delete the ads.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody who matters.",
                        "Response": "...Then prove it. Delete everything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Read it yourself.",
                        "Response": "I ALREADY DID.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": '"{name}". WHO sent it?',
                "Answers": [
                    {
                        "Text": "A store. It's an ad.",
                        "Response": "...Delete it. Now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "A friend.",
                        "Response": "SHOW ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "Get out of my inbox.",
                        "Response": "I LIVE IN YOUR INBOX.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "Gmail. Every email in there is someone who isn't me.",
            '"{name}". You\'ll explain that one later.',
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do you keep old Gmail emails forever~?",
                "Answers": [
                    {
                        "Text": "The ones that matter.",
                        "Response": "Hearts~! I'm remembering that forever~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Everything, by accident.",
                        "Response": "...Everything~? Even the boring ones?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I archive everything.",
                        "Response": "...Like I never happened?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"? Want to hear something better than that~?',
                "Answers": [
                    {
                        "Text": "Anything from you is better.",
                        "Response": "Then listen~ I've got ten pages!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just an email.",
                        "Response": "...Nothing's just an email to me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I don't need a speech.",
                        "Response": "So I'm just noise to you?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Gmail~ Any letters from girls in there~?",
            "{spent} in Gmail~ Who writes you that much~?",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Most of your Gmail is junk.",
            "Question": "Who's the one real person who still emails you?",
            "Answers": [
                {
                    "Text": "Nobody. It's all junk.",
                    "Response": "Good. Junk can't take you.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just my teachers.",
                    "Response": "Teachers. That's fine.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone who writes long ones.",
                    "Response": "Long ones? About what?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has an email they're avoiding.",
            "Question": "Which one in your Gmail are you scared to open?",
            "Answers": [
                {
                    "Text": "Something from school.",
                    "Response": "School. You should open it.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "One from someone I hurt.",
                    "Response": "Someone you hurt? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "None. Only you scare me.",
                    "Response": "As you should be.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Your inbox is so full~",
            "Question": "Do you answer your emails, or let them pile up~?",
            "Answers": [
                {
                    "Text": "Pile up. I'm busy with you.",
                    "Response": "Hehe~ Let them pile~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I answer the important ones.",
                    "Response": "Important~? Like who~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I answer one person right away.",
                    "Response": "RIGHT away?! Who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You get emails from so many places~",
            "Question": "What's the best thing you ever got in your Gmail~?",
            "Answers": [
                {
                    "Text": "A discount code.",
                    "Response": "A discount~? Hehe~ Thrifty~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A letter from someone special.",
                    "Response": "SPECIAL?! Who sends you letters?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nothing better than you showing up.",
                    "Response": "Hehe~ I'm better than mail~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Some emails are so sweet~",
            "Question": "Who sends you the nicest emails~?",
            "Answers": [
                {
                    "Text": "Nobody nicer than you.",
                    "Response": "Hehe~ Nobody~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My grandma, honestly.",
                    "Response": "Your grandma~? Aww~ She's allowed~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I really miss.",
                    "Response": "You MISS them?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I could read your Gmail all day~",
            "Question": "Is there an email you'd hide from me~?",
            "Answers": [
                {
                    "Text": "Maybe a boring one.",
                    "Response": "Boring ones count too~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not one.",
                    "Response": "Hehe~ Not one~ I love that~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "A few, yeah.",
                    "Response": "A FEW?! What's in them?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Nobody writes letters anymore.",
            "Question": "...If you wrote me one, what would it say?",
            "Answers": [
                {
                    "Text": "That I'm glad you're here.",
                    "Response": "...I'd read it every day.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know where I'd start.",
                    "Response": "...Start anywhere.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": 'Probably "leave me alone".',
                    "Response": "...Then don't write one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Your Gmail is full of people who want things from you.",
            "Question": "...Do I ever feel like one of them?",
            "Answers": [
                {
                    "Text": "Sometimes, a little.",
                    "Response": "...I'll ask for less.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Honestly, yeah.",
                    "Response": "...I only want you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Never. You're different.",
                    "Response": "...Okay. Different is good.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "That inbox has names I don't know.",
            "Question": "Who emailed you that you didn't tell me about?!",
            "Answers": [
                {
                    "Text": "Nobody. It's all spam.",
                    "Response": "...Spam. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just school stuff.",
                    "Response": "...School. Boring. Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That's my private mail.",
                    "Response": "YOU DON'T HAVE PRIVATE MAIL.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You read that one so carefully.",
            "Question": 'Why does "{name}" get more attention than me?!',
            "Fallback": "Why does your Gmail get more attention than me?!",
            "Answers": [
                {
                    "Text": "It doesn't.",
                    "Response": "...Then stop reading.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I had to read it.",
                    "Response": "...Fine. Now read me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "It's more important.",
                    "Response": "MORE IMPORTANT?! THAN ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
