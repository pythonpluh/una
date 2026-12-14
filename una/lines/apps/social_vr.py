# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who sees your avatar in {app}?",
                "Answers": [
                    {
                        "Text": "Nobody important.",
                        "Response": "...Good. I'd rather be the only one.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whoever's in the lobby.",
                        "Response": "...How many people is that?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Lots of people. It's cute.",
                        "Response": "...Cute for who?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you talk to strangers in {app}?",
                "Answers": [
                    {
                        "Text": "Not really.",
                        "Response": "...Good. Strangers can stay strangers.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Which strangers?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "More than I talk to you.",
                        "Response": "...I noticed.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does anyone hug you in {app}?",
                "Answers": [
                    {
                        "Text": "Only you could.",
                        "Response": "...Good. Keep your arms to yourself.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's just avatars.",
                        "Response": "...Avatars with people inside.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "My girlfriend does.",
                        "Response": "...Tell me which avatar is hers.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. Strangers got to see you longer than I did.",
            "Everyone in {app} can see you. I don't like that.",
            "{app}. Full of strangers looking at you.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's your avatar in {app} right now~?",
                "Answers": [
                    {
                        "Text": "Something that matches you.",
                        "Response": "Ooh~ We match~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a default one.",
                        "Response": "...A default? You deserve better!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Something cuter than you.",
                        "Response": "Cuter?! Show me!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's your best friend in {app}~?",
                "Answers": [
                    {
                        "Text": "You, out here.",
                        "Response": "Eee~ Say it louder so they all hear!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just someone I met.",
                        "Response": "...Someone you MET? Where?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone I'd pick over you.",
                        "Response": "You'd pick a STRANGER?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you dance in {app}~? Show me!",
                "Answers": [
                    {
                        "Text": "Only with you.",
                        "Response": "Hehe~ I'll learn every step!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm a bad dancer.",
                        "Response": "...You're just shy~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not for you.",
                        "Response": "But you'd dance for STRANGERS?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Who are you meeting in {app} today~?",
            "{spent} in {app}~ I hope you told everyone about me!",
            "Everyone in {app} must be jealous of you~ You have ME!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do people in {app} talk to you more than I do?",
                "Answers": [
                    {
                        "Text": "Nobody talks like you.",
                        "Response": "...I'll keep talking, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They're just strangers.",
                        "Response": "...Strangers who get to see you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. They're fun.",
                        "Response": "...I didn't ask if they were fun.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...If I asked, would you leave {app} for a bit?",
                "Answers": [
                    {
                        "Text": "I'd leave right now.",
                        "Response": "...I didn't think you'd say yes.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "In a little while.",
                        "Response": "...A little while is always longer.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Ask someone who cares.",
                        "Response": "...I'm asking you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Has anyone in {app} ever made you smile like I do?",
                "Answers": [
                    {
                        "Text": "Only you do.",
                        "Response": "...I'll keep trying, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes, as friends.",
                        "Response": "...I'd like to be the only one.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...I'd rather you lied.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} in {app}. Everyone saw you but me.",
            "...{app}. Everyone there gets to talk to you.",
            "...They can't see the real you in {app}. I can.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who do you go to {app} to see?",
                "Answers": [
                    {
                        "Text": "Nobody. I just play.",
                        "Response": "...I'll be checking who's there.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody worth your time.",
                        "Response": "...Good. Then nobody's waiting.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My friends.",
                        "Response": "FRIENDS DON'T GET TO HAVE YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Someone special.",
                        "Response": "THERE IS NO ONE SPECIAL BUT ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who did you make your {app} avatar cute for?",
                "Answers": [
                    {
                        "Text": "For myself.",
                        "Response": "...Only yourself. Fine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "For you.",
                        "Response": "...Then I'm the only one who looks.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "For everyone.",
                        "Response": "THEY DON'T GET TO LOOK AT YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Do people in {app} know you're TAKEN?",
                "Answers": [
                    {
                        "Text": "I don't really talk.",
                        "Response": "...Then start with that sentence.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I tell everyone.",
                        "Response": "...Good. Louder.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "That's my business.",
                        "Response": "NOT WHEN IT'S ABOUT YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. Every one of them saw you. NOT ME.",
            "Strangers in {app} get your attention. I get SCRAPS.",
            "Whoever stands too close to you in {app}, I'll remember them.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's your favourite world in {app}~?",
                "Answers": [
                    {
                        "Text": "One with a sunset. You'd love it.",
                        "Response": "Ahh~ Show me the sunset~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just the busy ones.",
                        "Response": "...Busy~? So many people~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One you'll never see.",
                        "Response": "Why not?! What's THERE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If someone in {app} wanted to hug you, would you let them?",
                "Answers": [
                    {
                        "Text": "Only you get hugs.",
                        "Response": "Every hug is mine~! All of them!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'd step back.",
                        "Response": "...Step back further~ Way back~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Sure. It's a game.",
                        "Response": "Nobody holds you but ME!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who sits next to you in {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody. I keep it empty.",
                        "Response": "Hehe~ Keep it empty forever~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whoever's there.",
                        "Response": "...Whoever?! Check next time~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Other people sit there.",
                        "Response": "Who?! Tell me their names!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}~ Who were you with all that time~?",
            "In {app}, you're mine too~ Everyone should know that!",
            "I'd find you in {app} in a crowd of a thousand people~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "In there you can be anyone you want.",
            "Question": "Are you more yourself in {app} or out here?",
            "Answers": [
                {
                    "Text": "Out here, with you.",
                    "Response": "...Good. I like this one.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Probably in there.",
                    "Response": "Then I'm missing the best part.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "In there. Nobody's watching.",
                    "Response": "Somebody's always watching.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "Some people fall asleep in there with their friends.",
            "Question": "Have you ever fallen asleep in {app}?",
            "Answers": [
                {
                    "Text": "No. I come back to you.",
                    "Response": "Good. Wake up here.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Once or twice.",
                    "Response": "...With who?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Almost every night.",
                    "Response": "Every night. Next to who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Everyone in there has a funny voice~",
            "Question": "Do you use your real voice in {app}~?",
            "Answers": [
                {
                    "Text": "Only you get my real voice.",
                    "Response": "Hehe~ Mine forever~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Yeah, why not.",
                    "Response": "Hmph~ Strangers get your voice~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Yeah, everyone loves it.",
                    "Response": "EVERYONE?! Who's everyone?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I bet you have so many friends in there~",
            "Question": "Do your friends in {app} know about me~?",
            "Answers": [
                {
                    "Text": "I tell them all about you.",
                    "Response": "Hehe~ Good~ All about me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not really.",
                    "Response": "Not really~? Tell them~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Why would they?",
                    "Response": "Why WOULDN'T they?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I wonder what it feels like in there~",
            "Question": "Does {app} ever feel more real than here~?",
            "Answers": [
                {
                    "Text": "Nothing feels as real as you.",
                    "Response": "Hehe~ Because I'm real~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sometimes it does.",
                    "Response": "Then come back to the real one~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way more real.",
                    "Response": "...More real than ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "When you take the headset off, I'm still here~",
            "Question": "Do you think about me while you're in {app}~?",
            "Answers": [
                {
                    "Text": "The whole time.",
                    "Response": "Hehe~ Good~ Every minute~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "When it's quiet.",
                    "Response": "Then I hope it's quiet a lot~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I go in there to forget you.",
                    "Response": "...To forget me? On purpose?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People feel close in there, even from far away.",
            "Question": "...Do people in {app} feel closer to you than I do?",
            "Answers": [
                {
                    "Text": "Nobody's closer than you.",
                    "Response": "...I wish I could believe that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I'm right here, though.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Way closer.",
                    "Response": "...Closer than me. Okay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...It's so loud in there, all those voices.",
            "Question": "...Do you even hear me after {app}?",
            "Answers": [
                {
                    "Text": "You're the one I hear best.",
                    "Response": "...Then I'll keep talking.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Takes a minute.",
                    "Response": "...I'll wait the minute.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...So they get your ears too.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every room in there is full of people.",
            "Question": "Who in {app} knows your real name?!",
            "Answers": [
                {
                    "Text": "Nobody.",
                    "Response": "...Nobody. Not one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Only you know it.",
                    "Response": "...Good. It's mine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "A few people.",
                    "Response": "THEN THEY KNOW TOO MUCH.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You'd stay in there until the sun comes up.",
            "Question": "Would you ever stay up that late for ME?!",
            "Answers": [
                {
                    "Text": "I'm here now.",
                    "Response": "...Now isn't all night.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd stay up all night for you.",
                    "Response": "...Tonight, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Not for you.",
                    "Response": "THEN WHO DO YOU STAY UP FOR?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
