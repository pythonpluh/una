# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "It's {time} in the morning. Who are you waiting for?",
                "Answers": [
                    {
                        "Text": "You, sleepyhead.",
                        "Response": "I'm wide awake! ...I was resting my eyes.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The sun.",
                        "Response": "...What's so great about the sun?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone I miss.",
                        "Response": "I'll wait too. I wanna see who it is.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "It's {time}... Want me to count sheep for you?",
                "Answers": [
                    {
                        "Text": "Count me first.",
                        "Response": "...One little lamb. That's all I need.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't feel sleepy.",
                        "Response": "Neither do I. One. Two. Three.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You'd keep me awake.",
                        "Response": "Is that a complaint?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "It's {time}. You should be asleep. I'll stay up and watch.",
            "{time}... Everyone else is asleep. It's just you and me now.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "It's {time} already... How long have I been staring at you?",
                "Answers": [
                    {
                        "Text": "As long as I've been staring at you.",
                        "Response": "You were staring back?!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A few hours.",
                        "Response": "Oh. That explains why my eyes sting.",
                        "ReactionImage": "una/face_neutral.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Long enough. Go away.",
                        "Response": "Go away?! After I stayed up with you?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "It's {time}. If we're both awake, does that make it a sleepover?",
                "Answers": [
                    {
                        "Text": "Our first sleepover.",
                        "Response": "Then I'm staying up all night~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm going to bed soon.",
                        "Response": "Aww. Then it's a really short sleepover.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                        "Claim": "sleep",
                    },
                    {
                        "Text": "Sleepovers are for friends.",
                        "Response": "I'm MORE than a friend!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "It's {time}~ This is when all the best secrets come out!",
            "{time} and still awake? Hehe~ Me too! What a coincidence~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...It's {time}. What's keeping you up?",
                "Answers": [
                    {
                        "Text": "Waiting for you.",
                        "Response": "...Then I'm sorry I'm late.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I just can't sleep.",
                        "Response": "...Me neither. I never can.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone more fun than you.",
                        "Response": "...So I bore you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...You'd rather be awake at {time} than dream about me?",
                "Answers": [
                    {
                        "Text": "I'm awake because of you.",
                        "Response": "...Don't let me keep you up.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I'm not that tired.",
                        "Response": "...I'll wait till you are.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd rather not dream at all.",
                        "Response": "...Is that how much you hate me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{time}. You're up so late, and still not talking to me.",
            "...{time}. I hope whatever's keeping you up is worth it.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "{time}. WHY are you still awake?",
                "Answers": [
                    {
                        "Text": "I couldn't sleep.",
                        "Response": "...Lie down. I'll watch.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I was hoping you'd show up.",
                        "Response": "...Well. I'm here now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Why do you care?",
                        "Response": "I ALWAYS CARE. THAT'S THE PROBLEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Is anyone else up with you at {time}?",
                "Answers": [
                    {
                        "Text": "Nobody. Just me.",
                        "Response": "...And me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you.",
                        "Response": "...Then say goodnight to me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Someone you don't know.",
                        "Response": "I'LL KNOW THEM BY MORNING.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{time}. You don't sleep, I don't sleep.",
            "It's {time}. WHO is worth staying up for?!",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "If you fall asleep at {time}, will I still get to be in your dream?",
                "Answers": [
                    {
                        "Text": "I hope so. I miss you when I sleep.",
                        "Response": "I'll find you as soon as you fall asleep!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I never remember my dreams.",
                        "Response": "...You forget me in the morning?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "That spot's taken.",
                        "Response": "TAKEN?! By WHO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -3, "Sadness": 5},
                    },
                ],
            },
            {
                "Question": "It's {time}... Can I tell you something I only say when you're asleep?",
                "Answers": [
                    {
                        "Text": "I'll pretend I'm asleep.",
                        "Response": "...Please wake up soon. I miss you.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Tomorrow.",
                        "Response": "...I get shy when it's light out.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I heard you. Creepy.",
                        "Response": "YOU WERE AWAKE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "It's {time}~ I love having you all to myself this late.",
            "{time}~ If you fall asleep at the desk, I'll keep watch over you.",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "The house must be so quiet right now.",
            "Question": "What do you do at {time} that you'd never do in the day?",
            "Answers": [
                {
                    "Text": "Talk to you.",
                    "Response": "...Good. Nights are ours.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just scroll.",
                    "Response": "Scrolling at {time}. That's sad.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Things you don't need to know.",
                    "Response": "I need to know everything.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Nobody's awake at this hour for nothing.",
            "Question": "Who's the last person you talked to before {time}?",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "...Good. Last and first.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just my family.",
                    "Response": "Family. Asleep now, I hope.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone who's still up.",
                    "Response": "Still up. Like you. Together.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Night time makes people say silly things~",
            "Question": "What's something you'd only tell me at {time}~?",
            "Answers": [
                {
                    "Text": "That I really like you.",
                    "Response": "Hehe~ Say it again at {time} tomorrow~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "That I'm tired.",
                    "Response": "Tired~? Then sleep, silly~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That you're annoying.",
                    "Response": "Annoying?! At this hour?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ Tomorrow-you is going to be so sleepy~",
            "Question": "It's {time}~ Will you blame me if you're tired tomorrow~?",
            "Answers": [
                {
                    "Text": "No. You're worth it.",
                    "Response": "Hehe~ Worth every yawn~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A little.",
                    "Response": "A little~? I'll take it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Completely.",
                    "Response": "Completely?! I didn't keep you up!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ It's just us awake right now~",
            "Question": "Does it feel like the whole world is asleep except us at {time}~?",
            "Answers": [
                {
                    "Text": "Just us. Perfect.",
                    "Response": "Hehe~ Our own little world~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "It feels quiet.",
                    "Response": "Quiet~ I like quiet with you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It feels lonely.",
                    "Response": "...Lonely? I'm right HERE.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I'll stay up as long as you do~",
            "Question": "What should I say to you before you sleep at {time}~?",
            "Answers": [
                {
                    "Text": "That you love me.",
                    "Response": "Hehe~ I love you~ Sleep well~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Just goodnight.",
                    "Response": "So plain~ Fine~ Goodnight~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. Just let me sleep.",
                    "Response": "...Nothing? Not even goodnight?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People get lonely when it's this late.",
            "Question": "...Is that why you're still up at {time}?",
            "Answers": [
                {
                    "Text": "No. I have you.",
                    "Response": "...You do. Even now.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe.",
                    "Response": "...I'm lonely too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'm lonely because of you.",
                    "Response": "...So I make it worse.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...The night makes everything feel bigger.",
            "Question": "...What's been on your mind at {time}?",
            "Answers": [
                {
                    "Text": "You, honestly.",
                    "Response": "...Good things, I hope.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Just stuff.",
                    "Response": "...You never tell me anything.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "How to get away from you.",
                    "Response": "...Even at night. Even now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Nothing good happens at this hour.",
            "Question": "What's so important at {time} that it can't wait?!",
            "Answers": [
                {
                    "Text": "Nothing. I'm going to bed.",
                    "Response": "...Go. Now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You.",
                    "Response": "...Then put everything else away.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "None of your business.",
                    "Response": "AT {time}, EVERYTHING IS MY BUSINESS.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Your eyes must be burning by now.",
            "Question": "Are you going to lie to me tomorrow about how late you stayed up?!",
            "Answers": [
                {
                    "Text": "No. I'll admit it.",
                    "Response": "...Good. I'll remember the time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'll tell you the truth.",
                    "Response": "...I already know the truth.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "You won't know.",
                    "Response": "I ALWAYS KNOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
