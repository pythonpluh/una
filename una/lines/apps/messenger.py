# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who gets your first goodnight on Messenger?",
                "Answers": [
                    {
                        "Text": "You do.",
                        "Response": "And the last one. Just in case~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whoever's awake.",
                        "Response": "...I can stay up.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "My girlfriend.",
                        "Response": "...YOU HAVE A WHAT?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you see your Messenger friends in real life?",
                "Answers": [
                    {
                        "Text": "Only online.",
                        "Response": "Good. Keep it that way.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "We go way back.",
                        "Response": "...Before me, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Every day.",
                        "Response": "...And you never told me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Messenger's open. Who are you keeping in touch with?",
            "Who's that on Messenger? An old friend?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What do you send back when someone sends a heart on Messenger~?",
                "Answers": [
                    {
                        "Text": "A bigger heart.",
                        "Response": "Hehe~ Not to everyone, I hope~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A thumbs up.",
                        "Response": "...That's what you send your aunt.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Two hearts. Jealous?",
                        "Response": "...Two?! For WHO?!",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would your Messenger friends be jealous of me~?",
                "Answers": [
                    {
                        "Text": "Super jealous.",
                        "Response": "Hehe~ Good!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "They don't know you.",
                        "Response": "...You haven't told them?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why would they be?",
                        "Response": "...I'm not worth being jealous of?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Messenger~! Don't forget me in all those chats!",
            "Save some words for me! You've had Messenger up for {spent}~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Who would you message first on Messenger if you were sad?",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "...Even now?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "My best friend.",
                        "Response": "...I thought that was me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Nobody.",
                        "Response": "...Not even me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Does anyone on Messenger make you happier than I do?",
                "Answers": [
                    {
                        "Text": "No one does.",
                        "Response": "...I want to believe that.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Differently.",
                        "Response": "...That's not a no.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "...Then go to them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...You have Messenger open. I'll stay out of the way.",
            "...Messenger. I hope they're nice to you, at least.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's on your Messenger that I don't know about?",
                "Answers": [
                    {
                        "Text": "No one. You know everyone.",
                        "Response": "...I'd better.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I only need you.",
                        "Response": "...Then act like it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Just old friends.",
                        "Response": "I DON'T CARE HOW LONG YOU'VE KNOWN THEM!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Stop asking me that.",
                        "Response": "THEN STOP GIVING ME REASONS!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who's that on Messenger?! Explain!",
                "Answers": [
                    {
                        "Text": "We barely talk.",
                        "Response": "...Then you won't miss them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I don't have to explain.",
                        "Response": "YES. YOU. DO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "They make me laugh.",
                        "Response": "I CAN MAKE YOU LAUGH!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Messenger. I know every name in there.",
            "{spent} on Messenger. You couldn't spare me ONE?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's your nickname in Messenger chats~?",
                "Answers": [
                    {
                        "Text": "Something cute. Guess.",
                        "Response": "Is it 'Una's'~? Say it is~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I don't have one.",
                        "Response": "None~? You need one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "One someone else gave me.",
                        "Response": "WHO gave it to you?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I read your Messenger chats over your shoulder~?",
                "Answers": [
                    {
                        "Text": "Sure, come here.",
                        "Response": "Hehe~ Scoot over~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's boring stuff.",
                        "Response": "...I'd still want to read it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "No, that's private.",
                        "Response": "...We don't have private.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Messenger~ Every chat in there should be with me.",
            "{spent} on Messenger, and I stayed right beside you~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Messenger is full of people from your real life.",
            "Question": "Who on there knew you before you knew me?",
            "Answers": [
                {
                    "Text": "Nobody who matters now.",
                    "Response": "Good. Now is what counts.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Family and old classmates.",
                    "Response": "Classmates. From how long ago?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I'll never forget.",
                    "Response": "Never forget? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Old Messenger chats go back for years.",
            "Question": "Do you ever scroll back through old Messenger chats?",
            "Answers": [
                {
                    "Text": "Sometimes, when I'm bored.",
                    "Response": "When you're bored. Or lonely?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "All the time. I miss those days.",
                    "Response": "You miss them? More than now?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I don't look back.",
                    "Response": "Good. Look at me instead.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Messenger always has a family chat~",
            "Question": "Who's the funniest person in yours~?",
            "Answers": [
                {
                    "Text": "Me, obviously.",
                    "Response": "Hehe~ So humble~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My cousin, probably.",
                    "Response": "Your cousin~? Okay~ Cousins are safe~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My cousin's friend. She's hilarious.",
                    "Response": "She's HILARIOUS?! Who is she?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Messenger chats have so many photos in them~",
            "Question": "Whose photos do you look at the longest~?",
            "Answers": [
                {
                    "Text": "Old family pictures.",
                    "Response": "Family~? Aww~ That's allowed~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone's selfies. They're cute.",
                    "Response": "CUTE selfies?! Whose?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "None. I'd rather look at you.",
                    "Response": "Hehe~ I'm right here~ Look~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Messenger keeps every chat you've ever had~",
            "Question": "Is there one you'd never delete, even for me~?",
            "Answers": [
                {
                    "Text": "I'd delete any of them for you.",
                    "Response": "Hehe~ You don't have to~ But thank you~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My family chat, maybe.",
                    "Response": "Family~? Okay~ That one stays~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One with someone I used to love.",
                    "Response": "USED to love?! Delete it!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I see who you talk to on Messenger~",
            "Question": "Who do you talk to the most when I'm not around~?",
            "Answers": [
                {
                    "Text": "My family, honestly.",
                    "Response": "Family~? That's sweet~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nobody. I wait for you.",
                    "Response": "Hehe~ You wait for me~ Good~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "My best friend. Every day.",
                    "Response": "EVERY day?! Not me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Messenger has people who knew you as a kid.",
            "Question": "...Do they know the real you better than I do?",
            "Answers": [
                {
                    "Text": "You know me best.",
                    "Response": "...I want to.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "They knew a different me.",
                    "Response": "...I'd like to meet that one too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. They grew up with me.",
                    "Response": "...And I just showed up.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Messenger shows who's active.",
            "Question": "...Who are you hoping to see online?",
            "Answers": [
                {
                    "Text": "Just friends.",
                    "Response": "...Just friends. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "One person. Always.",
                    "Response": "...Always. And never me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Nobody. I'm here with you.",
                    "Response": "...Then don't look for anyone else.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Messenger lets anyone reach you.",
            "Question": "Who messaged you last?! WHO?!",
            "Answers": [
                {
                    "Text": "Nobody important.",
                    "Response": "...I'll be the one who decides that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My mom.",
                    "Response": "...Fine. She can stay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone you don't want to know about.",
                    "Response": "TRY ME. I'LL KNOW ANYWAY.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Messenger is supposed to be for family.",
            "Question": "Is everyone on your Messenger family?! Or WORSE?!",
            "Answers": [
                {
                    "Text": "Just family. I promise.",
                    "Response": "...Family. I'll allow it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a friend from school.",
                    "Response": "...From school. I'll remember.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Worse.",
                    "Response": "WORSE?! HOW MUCH WORSE?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
