# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": '"{name}"... Is there a girl in it you like?',
                "Fallback": "Is there an anime girl on Crunchyroll you like?",
                "Answers": [
                    {
                        "Text": "None like you.",
                        "Response": "...Good. They're all drawings anyway.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe a side character.",
                        "Response": "...Which one? I'll watch closely.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "There's one I'd marry.",
                        "Response": "...Then I'll have to meet her.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do the anime girls on Crunchyroll ever remind you of me?",
                "Answers": [
                    {
                        "Text": "The cute ones do.",
                        "Response": "...Only the cute ones? Good.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...I'm my own show, I guess.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "The crazy ones.",
                        "Response": "...Choose your next word carefully.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you watch something on Crunchyroll with me?",
                "Answers": [
                    {
                        "Text": "You pick the show.",
                        "Response": "...Something with a wedding.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "If you don't talk through it.",
                        "Response": "...I'll only talk a little.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You wouldn't get it.",
                        "Response": "...Try explaining it, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Crunchyroll. Every girl in there is drawn. I'm real.",
            '"{name}". I hope the main girl isn\'t too pretty.',
            "Crunchyroll. You like your girls with big eyes, then.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you watch romance anime on Crunchyroll~?",
                "Answers": [
                    {
                        "Text": "Romance, mostly.",
                        "Response": "Hehe~ Me too~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Action, mostly.",
                        "Response": "Action~? Hehe~ So much yelling~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Ones with villains like you.",
                        "Response": "You think I'm the BAD guy?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Can I watch "{name}" with you~?',
                "Fallback": "Can I watch Crunchyroll with you~?",
                "Answers": [
                    {
                        "Text": "Sit right here.",
                        "Response": "Yay~ I'll be super quiet~ Mostly!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's a long show.",
                        "Response": "...Good~ More time with you~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd talk the whole time.",
                        "Response": "Is my voice that annoying to you?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's your favourite girl on Crunchyroll~? Besides me!",
                "Answers": [
                    {
                        "Text": "There's nobody besides you.",
                        "Response": "Hehe~ That's the only right answer~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "I like the main character.",
                        "Response": "...Main characters always win. Unfair~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Too many to pick.",
                        "Response": "You need a WHOLE LIST of them?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Find us something romantic on Crunchyroll~!",
            "{spent} on Crunchyroll~ You must know so many love confessions by now!",
            '"{name}"~ Ooh, tell me if they end up together!',
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Are the girls on Crunchyroll easier to love than me?",
                "Answers": [
                    {
                        "Text": "You're easy to love.",
                        "Response": "...Nobody's ever said that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They're not real.",
                        "Response": "...Neither am I, to most people.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Much easier.",
                        "Response": "...Then go love a drawing.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you finish the shows you start on Crunchyroll?",
                "Answers": [
                    {
                        "Text": "Every one, to the end.",
                        "Response": "...Even the sad episodes?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "If they get good.",
                        "Response": "...And if they don't?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I drop most after one episode.",
                        "Response": "...One episode. That's all they get.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Does anyone on Crunchyroll love their person like I love you?",
                "Answers": [
                    {
                        "Text": "Nobody does.",
                        "Response": "...I'm glad you noticed.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just anime.",
                        "Response": "...So it's only real when they do it.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Theirs is normal.",
                        "Response": "...And mine isn't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on Crunchyroll. I'm not drawn as nicely as them.",
            '..."{name}". I hope she\'s nice to you.',
            "...Crunchyroll. They always get a happy ending.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'WHO is the girl in "{name}"?',
                "Fallback": "Is there a Crunchyroll girl I should know about?",
                "Answers": [
                    {
                        "Text": "There's no girl.",
                        "Response": "...Good. Keep it boring.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "The only girl I see is you.",
                        "Response": "...Then prove it. Eyes on me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My waifu.",
                        "Response": "DON'T EVER CALL HER THAT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many anime girls on Crunchyroll have you liked more than me?",
                "Answers": [
                    {
                        "Text": "I don't keep count.",
                        "Response": "...Then start. It should be zero.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Zero. You're my only one.",
                        "Response": "...Fine. You can stay.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                        "Claim": "only_you",
                    },
                    {
                        "Text": "A few.",
                        "Response": "WHICH FEW?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Do you want a girl like the ones on Crunchyroll?",
                "Answers": [
                    {
                        "Text": "They're not my type.",
                        "Response": "...What's your type, then?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I want you, not them.",
                        "Response": "...Louder.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Yeah, exactly like them.",
                        "Response": "THEN WHY ARE YOU HERE WITH ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Crunchyroll. Every minute, staring at someone else.",
            '"{name}". I\'m watching it with you. And I HATE it.',
            "Crunchyroll can't love you back. Remember who does.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's the best love story you've seen on Crunchyroll~?",
                "Answers": [
                    {
                        "Text": "Not as good as ours.",
                        "Response": "Eee~ Ours is better~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "One that was too long.",
                        "Response": "...Too long? Love is supposed to be long~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One that ends with a breakup.",
                        "Response": "WHY would you like that one?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Can we cuddle while you watch "{name}"~?',
                "Fallback": "Can we cuddle while you watch Crunchyroll~?",
                "Answers": [
                    {
                        "Text": "Get under the blanket.",
                        "Response": "Ahh~ Warm~! I'm never leaving~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "At the boring parts.",
                        "Response": "...I'll make every part boring, then~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I need my space.",
                        "Response": "Space from ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you sing along to the openings on Crunchyroll~?",
                "Answers": [
                    {
                        "Text": "Every single day.",
                        "Response": "Hehe~ I'm singing too~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Only sometimes~? Sing louder~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Never. They're annoying.",
                        "Response": "Annoying?! They're SO cute!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Crunchyroll~ Every love story there reminds me of us~",
            '"{name}"~ I hope it ends with a kiss~',
            "Who's your best girl on Crunchyroll~? It better be me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Everyone has a friend who got them into anime.",
            "Question": "Who got you watching Crunchyroll?",
            "Answers": [
                {
                    "Text": "Nobody. I found it.",
                    "Response": "Good. All your own taste.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A friend from school.",
                    "Response": "A school friend. Do they still call?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I still watch with.",
                    "Response": "Still? Every episode?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some shows hit harder when you're alone.",
            "Question": "Do you watch Crunchyroll alone, or with someone?",
            "Answers": [
                {
                    "Text": "Alone. Well, with you.",
                    "Response": "...That's the right way.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Usually alone.",
                    "Response": "Usually. Not always.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "With someone, every week.",
                    "Response": "Every week. And I find out now?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Anime always has the most dramatic confessions~",
            "Question": "Have you ever cried at something on Crunchyroll~?",
            "Answers": [
                {
                    "Text": "Only at the love stories.",
                    "Response": "Hehe~ So soft~ I like that~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Never.",
                    "Response": "Not even a little tear~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah, over a girl in one.",
                    "Response": "You cried over a DRAWING?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You know all the openings by now, I bet~",
            "Question": "Do you skip the openings on Crunchyroll, or watch every second~?",
            "Answers": [
                {
                    "Text": "I watch every second.",
                    "Response": "Hehe~ Patient~ Like me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I skip them.",
                    "Response": "Skip~? The songs are the best part~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I skip anything slow. Like you.",
                    "Response": "Like ME?! I'm not slow!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I keep picking which anime couple is us~",
            "Question": "Which couple do you think we're most like~?",
            "Answers": [
                {
                    "Text": "The one that ends up together.",
                    "Response": "Hehe~ Forever, right~?",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "Not sure~? Watch more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The one where she's the villain.",
                    "Response": "...I'm the VILLAIN?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I love watching you watch things~",
            "Question": "What's the scene on Crunchyroll you'd want to show me first~?",
            "Answers": [
                {
                    "Text": "A confession scene.",
                    "Response": "Hehe~ Then do one after~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A big fight.",
                    "Response": "A fight~? Not a kiss~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. It's private.",
                    "Response": "...Private from ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Shows always end, even the long ones.",
            "Question": "...How do you feel when one of your Crunchyroll shows ends?",
            "Answers": [
                {
                    "Text": "Sad, until you show up.",
                    "Response": "...I'll keep showing up, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Empty, for a bit.",
                    "Response": "...I know empty.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Relieved. Like with you.",
                    "Response": "...Like with me. I heard that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Characters on Crunchyroll say I love you so easily.",
            "Question": "...Why is it so hard for you to say it to me?",
            "Answers": [
                {
                    "Text": "It's not. I love you.",
                    "Response": "...Again. I didn't hear it right.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'm working on it.",
                    "Response": "...I'll wait. I always wait.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Because I don't.",
                    "Response": "...Fine. Now I know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You'd talk about those shows for hours.",
            "Question": "Who do you talk to about Crunchyroll shows?!",
            "Answers": [
                {
                    "Text": "Nobody really.",
                    "Response": "...Then talk to me about them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only you.",
                    "Response": "...Then tell me about this one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My friends, all the time.",
                    "Response": "ALL THE TIME. BUT NOT WITH ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "It's always one more episode on Crunchyroll.",
            "Question": "Would you stop an episode halfway for ME?!",
            "Answers": [
                {
                    "Text": "Yes. I'm pausing it.",
                    "Response": "...Good. Keep it paused.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd stop the whole show.",
                    "Response": "...Stop it, then. Now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Not at the good part.",
                    "Response": "THERE IS NO GOOD PART WITHOUT ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
