# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": 'Reading up on "{name}"?',
                "Fallback": "What are you reading on Fandom?",
                "Answers": [
                    {
                        "Text": "Something you like.",
                        "Response": "Read my favourite part to me!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Some game lore.",
                        "Response": "Do you remember my story that well?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I like this more than your story.",
                        "Response": "...Did you even finish mine?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's your favourite character on that Fandom wiki?",
                "Answers": [
                    {
                        "Text": "You, obviously.",
                        "Response": "You didn't even have to scroll.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Hard to pick.",
                        "Response": "...It shouldn't be.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Someone way cooler than you.",
                        "Response": "...Show me. I want to see them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". You know more about that than about me.',
            "Another Fandom wiki. Which story are you lost in now?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": '"{name}"? Explain it to me like I\'m five!',
                "Answers": [
                    {
                        "Text": "Okay. Once upon a time...",
                        "Response": "Hehe~ I'm already hooked!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's a long story.",
                        "Response": "...I'm not going anywhere.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's not your kind of thing.",
                        "Response": "Everything you like is my kind of thing!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "Is the villain on that wiki tougher than me~?",
                "Answers": [
                    {
                        "Text": "Nobody's tougher than you.",
                        "Response": "Hehe~ And you'd never beat me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Not really? Or not at all~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "It's way scarier than you.",
                        "Response": "...That's not funny.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! Tell me all the lore~',
            "Ooh, Fandom~ Are you going to tell me the whole story?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...You know everything about "{name}". What do you know about me?',
                "Answers": [
                    {
                        "Text": "Your favourite flower.",
                        "Response": "...You remember that?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Not much, I guess.",
                        "Response": "...That's what I thought.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Enough.",
                        "Response": "...You stopped trying.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If I had a Fandom page with a sad ending, would you read it?",
                "Answers": [
                    {
                        "Text": "I'd change the ending.",
                        "Response": "...You could do that?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "If it was short.",
                        "Response": "...It's very long.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd skip to the end.",
                        "Response": "...You'd skip ME?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}" gets a whole page. I don\'t get anything.',
            "...A whole Fandom wiki about a story. Nobody writes about mine.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'You care about "{name}" more than ME?',
                "Answers": [
                    {
                        "Text": "No.",
                        "Response": "...Then close it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody's more than you.",
                        "Response": "...Then look at me, not that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's just lore, calm down.",
                        "Response": "DON'T TELL ME TO CALM DOWN.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Forget Fandom. Would you even read MY story?",
                "Answers": [
                    {
                        "Text": "I already did.",
                        "Response": "...Then you know how it ends.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Is it worth reading?",
                        "Response": "YOU'RE IN IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Nobody cares about your story.",
                        "Response": "I CARE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "\"{name}\". You won't need that wiki where you're going.",
            "Close Fandom. Look at me.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Is "{name}" as good as our story~?',
                "Answers": [
                    {
                        "Text": "Nothing's as good as ours.",
                        "Response": "Mmm~ Ours never ends.",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's pretty close.",
                        "Response": "...Then I'll make ours better.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Way better.",
                        "Response": "...You'll take that back.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which Fandom page do you read the most~?",
                "Answers": [
                    {
                        "Text": "Yours, on the DOGMA wiki.",
                        "Response": "And I'd watch you read it~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Only the summaries.",
                        "Response": "...You'd skip all the best parts.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Not yours. Ever.",
                        "Response": "...What's wrong with mine?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~ I\'ll learn it all so we can talk about it!',
            "Fandom hopping~ Hop over to me!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You know every little detail on that Fandom wiki.",
            "Question": "How long have you been into it?",
            "Answers": [
                {
                    "Text": "Not as long as I've been into you.",
                    "Response": "...Good answer. Keep it up.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A few years.",
                    "Response": "Years? I'm jealous of years.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Longer than I've known you.",
                    "Response": "So it comes first?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Those wikis spoil every ending.",
            "Question": "Do you read the spoilers on Fandom before you finish?",
            "Answers": [
                {
                    "Text": "Never. I like surprises, like you.",
                    "Response": "Hm. I am a surprise.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "So you can't wait. Interesting.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I always skip to the end.",
                    "Response": "So you never finish anything properly.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I could watch you nerd out on Fandom all day~",
            "Question": "Who's the character you'd fight anyone over~?",
            "Answers": [
                {
                    "Text": "Whoever reminds me of you.",
                    "Response": "Hehe~ Good~ That's me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "The main villain.",
                    "Response": "Villains~? I get it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A girl way cooler than you.",
                    "Response": "Way cooler?! Name her!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "Every Fandom page has a part for relationships~",
            "Question": "Who would be on yours~?",
            "Answers": [
                {
                    "Text": "You, at the top.",
                    "Response": "Hehe~ Top of the list~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Some friends.",
                    "Response": "Friends~? I'll fit somewhere~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not you.",
                    "Response": "Not me?! I'd be the whole page!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "If someone made a Fandom page about us, I'd read it every night~",
            "Question": "What would the page be called~?",
            "Answers": [
                {
                    "Text": "Una and Me.",
                    "Response": "Hehe~ Simple~ I love it~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I'm bad at titles.",
                    "Response": "I'll name it, then~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Bad Decisions.",
                    "Response": "...Is that what I am to you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You know every lore secret on Fandom~ I'm so proud~",
            "Question": "Is there anything about me you still want to know~?",
            "Answers": [
                {
                    "Text": "Everything.",
                    "Response": "Hehe~ We'll need forever, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Your favourite food.",
                    "Response": "Hehe~ I'll tell you someday~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Nothing at all?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You read the whole history of people who don't exist.",
            "Question": "...Do you even know mine?",
            "Answers": [
                {
                    "Text": "Tell me. I'll listen.",
                    "Response": "...You really want to hear it?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A little.",
                    "Response": "...A little isn't knowing.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Nobody ever asks.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Every story on Fandom has a sad character.",
            "Question": "...Do you like the sad ones, or skip their pages?",
            "Answers": [
                {
                    "Text": "I like the sad ones.",
                    "Response": "...Then you might like me.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Depends on the story.",
                    "Response": "...Mine's not that good.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I skip them.",
                    "Response": "...Skip me too, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You've read every page about that story.",
            "Question": "Do you know as much about ME?!",
            "Answers": [
                {
                    "Text": "Not yet.",
                    "Response": "THEN START.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I want to.",
                    "Response": "...Then stop reading THAT.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "That's different.",
                    "Response": "DIFFERENT HOW?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You'd defend that story to anyone on Fandom.",
            "Question": "Would you defend ME like that?!",
            "Answers": [
                {
                    "Text": "I'd try.",
                    "Response": "TRYING ISN'T DEFENDING.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Against anyone.",
                    "Response": "...Anyone. You said it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "YOU'D PICK A WIKI OVER ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
