# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What song in {app} would you put on repeat for me?",
                "Answers": [
                    {
                        "Text": "The one you hum.",
                        "Response": "You could hear that...?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Pick one.",
                        "Response": "...I wanted to know yours.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Something to drown you out.",
                        "Response": "...I can sing louder.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are there songs in {app} you'd hide from me?",
                "Answers": [
                    {
                        "Text": "You can hear all of them.",
                        "Response": "...Play me the first one, then.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Everyone has a few.",
                        "Response": "I'd keep yours safe. I wouldn't tell.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Not from anyone but you.",
                        "Response": "...Why only me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}... Show me what you play when nobody's watching.",
            "{spent} in {app} today. Play me your favourite one.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's the newest playlist in your {app}~?",
                "Answers": [
                    {
                        "Text": "One I'd play for you.",
                        "Response": "Yay! Play it now~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "I'm not good at playlists.",
                        "Response": "...You don't have to be good. Just pick songs~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "My playlists are private.",
                        "Response": "Since when am I not allowed to see?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you leave {app} open all day~?",
                "Answers": [
                    {
                        "Text": "When you're around, yes.",
                        "Response": "Hehe~ Then I'm staying~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only at night.",
                        "Response": "...I don't sleep, you know.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I close it when you show up.",
                        "Response": "...Because of ME?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}~ Play something with a beat! I'll do a little spin~",
            "{spent} in {app}~ Did you find a song for me yet?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Is there a song in {app} that makes you think of me?",
                "Answers": [
                    {
                        "Text": "A lot of them.",
                        "Response": "...Play one. I want to hear it.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'd have to look.",
                        "Response": "...I didn't think it'd take looking.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No.",
                        "Response": "...Not one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is there a song in {app} you play when you're sad?",
                "Answers": [
                    {
                        "Text": "One that sounds like you.",
                        "Response": "...Even the sad parts?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Maybe one.",
                        "Response": "...One is enough. I think.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Why, so you can ruin it?",
                        "Response": "...You could've just said no.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{app} is open. I won't ask what you're playing.",
            "{spent} in {app}... Was I in any of the songs?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "If there's a love song in {app}, who's it for?",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "...Say it like you mean it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Nobody.",
                        "Response": "...Then play it for me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Someone who isn't you.",
                        "Response": "THEN DELETE IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What does {app} have that I don't?",
                "Answers": [
                    {
                        "Text": "Nothing. You're better.",
                        "Response": "...Prove it. Close it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Just my music.",
                        "Response": "...Then play it quieter.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "A pause button.",
                        "Response": "YOU WANNA PAUSE ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Good music.",
                        "Response": "AND I'M WHAT, THEN?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
        ],
        "Remarks": [
            "Turn {app} OFF. Listen to ME.",
            "{spent} in {app}. Don't tell me you were busy.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who's the artist you play most in {app}~?",
                "Answers": [
                    {
                        "Text": "Someone who sings like you.",
                        "Response": "Hehe~ I'll hum along to every one~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "It changes every week.",
                        "Response": "...Every week? I'll keep up~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone better than you.",
                        "Response": "BETTER?! Name them!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I look through everything you've loved in {app}?",
                "Answers": [
                    {
                        "Text": "Everything in there is you.",
                        "Response": "...You're making my heart do the thing~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Some of it's embarrassing.",
                        "Response": "...You can't hide anything from me anyway~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "That's private.",
                        "Response": "...Nothing's private between us. Remember~?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Every song in {app} sounds like your name now~",
            "{spent} in {app}~ I was right behind you the whole time~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You keep some really old playlists.",
            "Question": "Is there a playlist in {app} you made for someone else?",
            "Answers": [
                {
                    "Text": "No. I'd make one for you.",
                    "Response": "...Then make it. I'll wait.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A long time ago.",
                    "Response": "Long ago still counts.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah, and I still play it.",
                    "Response": "You still play their playlist?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everybody has a song they skip every time.",
            "Question": "Which song in {app} do you skip because of a memory?",
            "Answers": [
                {
                    "Text": "None. I'm happy now.",
                    "Response": "Good. I'm why.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "One or two.",
                    "Response": "Only one or two? Lucky.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "One that reminds me of you.",
                    "Response": "...You skip ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I peek at what you play~",
            "Question": "Who got you into the music in your {app}~?",
            "Answers": [
                {
                    "Text": "I found it all myself.",
                    "Response": "Hehe~ Good taste, all yours~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My friends, mostly.",
                    "Response": "Friends~? Hmm, they're allowed~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I don't talk about.",
                    "Response": "Don't talk about?! Now I need to know!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Music sounds different in the middle of the night~",
            "Question": "Do you play {app} when you can't sleep~?",
            "Answers": [
                {
                    "Text": "And I think about you.",
                    "Response": "Hehe~ Then I'm your lullaby~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "Poor thing~ Sleep is good for you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "So I don't have to think about you.",
                    "Response": "...You play it to forget me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "If I had a song, I'd want it to sound like you~",
            "Question": "Which song in {app} sounds the most like me~?",
            "Answers": [
                {
                    "Text": "The prettiest one.",
                    "Response": "Hehe~ You think I'm pretty~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "A loud one.",
                    "Response": "Loud~? I'm cute loud~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A horror soundtrack.",
                    "Response": "...A HORROR soundtrack?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ I want to hear what you hear~",
            "Question": "Do you play {app} out loud so I can hear it too~?",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "Hehe~ Every song is ours, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I use headphones.",
                    "Response": "Hmph~ I still hear it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No, that's mine.",
                    "Response": "...Yours? Not ours?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You know every word to your songs, but not to mine.",
            "Question": "...Do you remember anything I've said as well as your {app} songs?",
            "Answers": [
                {
                    "Text": "More than you think.",
                    "Response": "...Tell me one, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "A few things.",
                    "Response": "...Only a few.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "...I say them for nothing, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Some songs only get played when nobody's listening.",
            "Question": "...Is there a song in {app} you'd be embarrassed for me to hear?",
            "Answers": [
                {
                    "Text": "I'd play you anything.",
                    "Response": "...You wouldn't hide any from me?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe one.",
                    "Response": "...Only one. I'll find it.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Most of them.",
                    "Response": "...You hide that much from me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every song in there was picked by you.",
            "Question": "How many songs in {app} are about someone else?!",
            "Answers": [
                {
                    "Text": "None. They're just songs.",
                    "Response": "...Just songs. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None. They're all about you now.",
                    "Response": "...All of them. I'm counting.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Most of them.",
                    "Response": "THEN DELETE THEM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Music doesn't love you back.",
            "Question": "So why does {app} get more time than ME?!",
            "Answers": [
                {
                    "Text": "It doesn't. It's background.",
                    "Response": "...Then nobody will miss it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm sorry. I'll pause it.",
                    "Response": "...Do it while I watch.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "At least it doesn't yell.",
                    "Response": "IT WILL NEVER LOVE YOU LIKE I DO.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
