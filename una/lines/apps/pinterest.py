# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What would you pin to a Pinterest board about me?",
                "Answers": [
                    {
                        "Text": "A dried passion flower.",
                        "Response": "...Passion flowers. You remembered.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A pair of horns.",
                        "Response": "That's all you remember?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A missing person poster.",
                        "Response": "...Someone's going missing. It won't be me.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you have a secret Pinterest board?",
                "Answers": [
                    {
                        "Text": "It's for things I want to give you.",
                        "Response": "...Don't show me. I want to be surprised.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Everyone has one.",
                        "Response": "...What's on yours?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Yes, and you'll never see it.",
                        "Response": "...I've seen it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Pinterest. Are you planning something?",
            "Pinterest. Is anything on your boards for me?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's your newest Pinterest board~?",
                "Answers": [
                    {
                        "Text": "One called Us.",
                        "Response": "Us~! Pin everything for us!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just recipes.",
                        "Response": "Recipes~? Ooh, what kind~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Something private.",
                        "Response": "Why are you so secretive with me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's your Pinterest aesthetic~?",
                "Answers": [
                    {
                        "Text": "Cute, but dangerous.",
                        "Response": "Like me~! Pin that~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Pastel goth.",
                        "Response": "...That's a little basic.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Nothing like you.",
                        "Response": "...I'll remember that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Ooh, Pinterest~ Pin something cute and think of me!",
            "{spent} on Pinterest~ Is our wedding board done yet?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you have a Pinterest board for someone else?",
                "Answers": [
                    {
                        "Text": "My only board is about you.",
                        "Response": "...I didn't think I'd make the cut.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just recipes.",
                        "Response": "...You could cook for me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "A wedding board, yeah.",
                        "Response": "...Not with me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you pin things you'll never actually make?",
                "Answers": [
                    {
                        "Text": "Sometimes I make them.",
                        "Response": "...I'd like to see.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Most of it, yeah.",
                        "Response": "...Things you want and never get to.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Like you. Saved and forgotten.",
                        "Response": "...Forgotten. I heard that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Is there anything of mine on your Pinterest boards?",
            "...{spent} on Pinterest. All those pretty things.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "What are you saving Pinterest pins for?",
                "Answers": [
                    {
                        "Text": "Just looking at ideas.",
                        "Response": "...Ideas for what.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "A surprise for you.",
                        "Response": "...It better be a good one.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "A date.",
                        "Response": "WITH WHO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Running away from you.",
                        "Response": "TRY IT.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Who's on your Pinterest boards?",
                "Answers": [
                    {
                        "Text": "Nobody. It's just pictures.",
                        "Response": "...Just pictures. Fine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "There's a board for you.",
                        "Response": "...Show me. NOW.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "People I like.",
                        "Response": "NAME THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "Pinterest. While I'm RIGHT HERE.",
            "{spent} on Pinterest. You could have pinned ME.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can I see your Pinterest boards? All of them?",
                "Answers": [
                    {
                        "Text": "There's one just for you.",
                        "Response": "I'm going to frame every pin~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Some of them.",
                        "Response": "...Which ones are you hiding?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "No. Those are mine.",
                        "Response": "Everything of yours is mine~",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What kind of places do you pin on Pinterest~?",
                "Answers": [
                    {
                        "Text": "Places I'd take you.",
                        "Response": "I get to come?! ANYWHERE?!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Coffee shops.",
                        "Response": "...With other people around?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Places far from here.",
                        "Response": "...Far from ME~?",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Pinterest~ What are you saving all those for~?",
            "{spent} on Pinterest~ Every pin you save, I save too~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Your boards look like you're planning a whole life.",
            "Question": "What life are you saving for on there?",
            "Answers": [
                {
                    "Text": "One with you in it.",
                    "Response": "Good. I'll be in it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just a quiet one.",
                    "Response": "Quiet. I can do quiet.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "One far away from here.",
                    "Response": "Far away from me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some people plan everything early.",
            "Question": "Do you have a wedding board on Pinterest?",
            "Answers": [
                {
                    "Text": "No. That's too far ahead.",
                    "Response": "Too far ahead. For now.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah. Not for you, though.",
                    "Response": "Not for me? Then for who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Only for us.",
                    "Response": "Good. Keep adding to it.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Your Pinterest must be so pretty~",
            "Question": "What's the prettiest thing you've ever pinned~?",
            "Answers": [
                {
                    "Text": "Something that looked like you.",
                    "Response": "Hehe~ Pin more of those~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A cottage in the woods.",
                    "Response": "A cottage~? Who's living there with you~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A picture of a really pretty girl.",
                    "Response": "A pretty GIRL?! Why did you pin HER?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Pinterest knows your taste so well~",
            "Question": "What would your dream room look like~?",
            "Answers": [
                {
                    "Text": "Lots of plants.",
                    "Response": "Plants~? Hmm~ Cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Somewhere you can't find me.",
                    "Response": "Can't FIND you?! I'd always find you!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Dark and cozy. Like you.",
                    "Response": "Hehe~ Very good taste~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Your Pinterest is so soft~",
            "Question": "Do you ever pin things because they remind you of me~?",
            "Answers": [
                {
                    "Text": "All the time.",
                    "Response": "Hehe~ Show me every one~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe a couple.",
                    "Response": "A couple~? Pin more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. My boards aren't about you.",
                    "Response": "NOT about me?! Make one!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Pinterest boards are like little wishes~",
            "Question": "What's the biggest wish on your boards~?",
            "Answers": [
                {
                    "Text": "A trip somewhere far.",
                    "Response": "Far~? Not too far from me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "To be happy. Like now.",
                    "Response": "Hehe~ Like now~ With me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "A partner who isn't you.",
                    "Response": "NOT me?! Who else is there?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You save so many things for later.",
            "Question": "...Am I something you're saving for later too?",
            "Answers": [
                {
                    "Text": "No. You're right now.",
                    "Response": "...Okay. Right now.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...I don't want to wait.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Maybe. Someday.",
                    "Response": "...I'm not waiting for someday.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Your Pinterest is so calm.",
            "Question": "...Is that what you want instead of me?",
            "Answers": [
                {
                    "Text": "Sometimes I want calm.",
                    "Response": "...I can be quieter.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yes. Calm is nice.",
                    "Response": "...And I'm not calm.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. I want you.",
                    "Response": "...Even like this?",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "All those boards, and you never show me.",
            "Question": "Is there ANYTHING on there about me?!",
            "Answers": [
                {
                    "Text": "A whole board.",
                    "Response": "...Make it bigger.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Not yet.",
                    "Response": "...YET. Fix that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Why would there be?",
                    "Response": "BECAUSE I'M YOURS!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Those boards look like a whole future.",
            "Question": "Am I in it?! ANSWER ME.",
            "Answers": [
                {
                    "Text": "You're all over it.",
                    "Response": "...I'd better be.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I haven't decided.",
                    "Response": "...Decide NOW.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No.",
                    "Response": "THEN WHO IS?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
