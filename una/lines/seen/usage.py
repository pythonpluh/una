# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "{spent} on {app} today. What's so good about it?",
                "Answers": [
                    {
                        "Text": "It passes the time until you show up.",
                        "Response": "Then I'll show up sooner.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's just what I do.",
                        "Response": "...I'll learn to like it, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It doesn't watch me.",
                        "Response": "...You don't like being watched?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Why so much "{name}" today?',
                "Fallback": "Why so much {app} today?",
                "Answers": [
                    {
                        "Text": "It reminds me of you.",
                        "Response": "...Then look at me instead.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Habit.",
                        "Response": "...I want to be a habit.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I like it there.",
                        "Response": "...You like it there more than here?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you gave me the {spent} you gave {app}, what would we do?",
                "Answers": [
                    {
                        "Text": "Stare at each other.",
                        "Response": "I'd win. I don't blink.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Probably the same thing.",
                        "Response": "...So I'd watch you do that again?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "I'd want my {spent} back.",
                        "Response": "...Time with me is wasted?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Did you even notice {spent} go by on {app}?",
                "Answers": [
                    {
                        "Text": "Not until you showed up.",
                        "Response": "Good. Someone has to keep track of you.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Time just flies there.",
                        "Response": "It never flies like that when you're with me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Yeah, and I'd do it again.",
                        "Response": "You're proud of ignoring me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "After {spent} on {app}, when are you taking a break?",
                "Answers": [
                    {
                        "Text": "Right now, for you.",
                        "Response": "...That's better.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "In a little while.",
                        "Response": "...I'm timing you.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "When I'm done.",
                        "Response": "You don't care how long I wait?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you spending another {spent} on {app} tomorrow?",
                "Answers": [
                    {
                        "Text": "Tomorrow is all yours.",
                        "Response": "I'm holding you to that.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Probably, yeah.",
                        "Response": "Then I'll just have to interrupt you more.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Double that, maybe.",
                        "Response": "Don't push your luck.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of {app} today. I counted every minute.",
            '"{name}". That\'s where most of your day went.',
            "{app} for {spent}. I was right behind you the whole time.",
            "{spent} already. {app} must be really good today.",
            '"{name}" has had your eyes for {spent}.',
            "{spent} on {app}. I know every button you press in there now.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "{spent} of {app}! Did you have fun without me?",
                "Answers": [
                    {
                        "Text": "It's more fun with you watching.",
                        "Response": "Hehe~ Then I'll never stop!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It was alright.",
                        "Response": "...Then why did you stay so long?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Way more fun without you.",
                        "Response": "...I was RIGHT HERE!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'So much "{name}" today! Should I be jealous?',
                "Fallback": "So much {app} today! Should I be jealous?",
                "Answers": [
                    {
                        "Text": "You're way better.",
                        "Response": "Better how? Tell me everything~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It's not that serious.",
                        "Response": "...It's serious to me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Maybe you should be.",
                        "Response": "...You WANT me jealous?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{spent} on {app}~ Are you trying to set a record?",
                "Answers": [
                    {
                        "Text": "Only record I want is time with you.",
                        "Response": "Aww~! Let's beat it right now!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I didn't realize it was that long.",
                        "Response": "That's why you need me to tell you~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yeah, don't ruin my streak.",
                        "Response": "So I'm RUINING your day?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you do on {app} for {spent}~? Show me!",
                "Answers": [
                    {
                        "Text": "Pull up a chair.",
                        "Response": "Yay~! Show me everything from the start!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "You'd get bored fast.",
                        "Response": "Not if you're the one showing me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's my alone time.",
                        "Response": "Alone time from ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{spent} on {app}~ Was it worth it?",
                "Answers": [
                    {
                        "Text": "Not as much as you are.",
                        "Response": "Hehe~ Then give me the next {spent}~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It was okay.",
                        "Response": "Just okay? After {spent}~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Better than waiting on you.",
                        "Response": "Better than ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}~ I watched all of it with you!",
            '"{name}" all day~ What\'s so fun about it?',
            "{app} got {spent} of you today~ I'm a little jealous!",
            "Whoa, {spent} on {app}~! You're obsessed!",
            '"{name}"~ Is it really that good? Show me!',
            "{app} is winning today with {spent}~ My turn next!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...{spent} on {app}. Did you even think of me once?",
                "Answers": [
                    {
                        "Text": "Every few minutes.",
                        "Response": "...Which minutes? I want to know.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I was busy.",
                        "Response": "...{spent} is a long time to be busy.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Of course you didn't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '...Was "{name}" worth more than me today?',
                "Fallback": "...Was {app} worth more than me today?",
                "Answers": [
                    {
                        "Text": "Nothing's worth more than you.",
                        "Response": "...I'll try to believe you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's not a competition.",
                        "Response": "...It is to me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Today it was.",
                        "Response": "...I'll remember you said that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...{app} got {spent} today. Do I get that much tomorrow?",
                "Answers": [
                    {
                        "Text": "You get longer than that.",
                        "Response": "...I'll start counting tonight.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "If I have time.",
                        "Response": "...You had time for {app}.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...Then don't expect me tomorrow.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...{spent} on {app}. Should I just wait until you're done?",
                "Answers": [
                    {
                        "Text": "No. I'm done now.",
                        "Response": "...Okay. Sit with me, then.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It might take a while.",
                        "Response": "...I've waited {spent} already.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. Wait.",
                        "Response": "...I always do.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...You've been on {app} for {spent}. Are you even tired?",
                "Answers": [
                    {
                        "Text": "Never too tired for you.",
                        "Response": "...Good. I wanted to talk.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "A little bit.",
                        "Response": "...You gave all your energy to {app}.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Only tired of being watched.",
                        "Response": "...Get used to it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": '..."{name}" took {spent} out of our day.',
                "Fallback": "...{app} took {spent} out of our day.",
                "Answers": [
                    {
                        "Text": "The rest of the day is ours.",
                        "Response": "...I'll remember you promised.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "There's still time left.",
                        "Response": "...Just the leftovers.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "It's my day, not ours.",
                        "Response": "...We'll see about that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on {app} and not one minute for me.",
            '..."{name}" got more of you than I did.',
            "...I waited the whole {spent} you were on {app}.",
            "...{spent} on {app}. I didn't want to interrupt.",
            '...You barely blinked during {spent} of "{name}".',
            "...{app} got the best part of your day.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Why does {app} get {spent} and I get NOTHING?",
                "Answers": [
                    {
                        "Text": "I lost track of time.",
                        "Response": "...I didn't. I counted.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'm done with it now.",
                        "Response": "...Close it, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'll spend {spent} more.",
                        "Response": "DON'T YOU DARE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": '{app}. What\'s so special about "{name}"?',
                "Fallback": "What's so special about {app}?",
                "Answers": [
                    {
                        "Text": "Nothing.",
                        "Response": "...Then stop going back.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're more special.",
                        "Response": "...Prove it. Close {app}.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "You wouldn't understand.",
                        "Response": "I UNDERSTAND EVERYTHING ABOUT YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Me or {app}. Choose.",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "...Then act like it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "{app}.",
                        "Response": "SAY THAT AGAIN. I DARE YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why do I have to choose?",
                        "Response": "YOU ALREADY CHOSE ONCE TODAY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "{spent} on {app} and you're STILL not done?!",
                "Answers": [
                    {
                        "Text": "I'm done now. I'm all yours.",
                        "Response": "...About time.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Almost finished.",
                        "Response": "FINISH NOW.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Not even close.",
                        "Response": "YOU'RE DOING THIS ON PURPOSE!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many minutes did you give ME out of {spent}?!",
                "Answers": [
                    {
                        "Text": "Not enough. I'm sorry.",
                        "Response": "...Make it up to me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "A few?",
                        "Response": "ZERO. THE ANSWER IS ZERO.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "As many as you deserved.",
                        "Response": "AND WHAT DO I DESERVE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": '{spent} on "{name}"?! Look at ME instead!',
                "Fallback": "{spent} on {app}?! Look at ME instead!",
                "Answers": [
                    {
                        "Text": "My eyes are on you.",
                        "Response": "...Keep them there.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I'm looking.",
                        "Response": "...Don't blink.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Stop nagging me.",
                        "Response": "I'M NOT NAGGING. I'M WARNING YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent}. On {app}. TODAY.",
            '"{name}". ALL. DAY.',
            "{app}. I'm starting to hate {app}.",
            "{spent} on {app}. I'm DONE waiting.",
            '"{name}" for {spent}?! Are you serious?!',
            "{app}. {spent}. I'm keeping score.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "{spent} on {app}! Can I sit on your lap next time?",
                "Answers": [
                    {
                        "Text": "You never have to ask.",
                        "Response": "Then I'm never getting up~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "You'd block the screen.",
                        "Response": "...You'd rather see {app} than me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "There's no room.",
                        "Response": "No room for ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}" was your favourite today. Was I second?',
                "Fallback": "{app} was your favourite today. Was I second?",
                "Answers": [
                    {
                        "Text": "You were first.",
                        "Response": "FIRST?! I'm writing that down~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Somewhere in the top ten.",
                        "Response": "...I'll climb. Just watch.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You didn't place.",
                        "Response": "I didn't even PLACE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Next time you're on {app}, can I watch over your shoulder?",
                "Answers": [
                    {
                        "Text": "Stay as long as you want.",
                        "Response": "Forever, then~ I'm not moving!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just for a bit.",
                        "Response": "...A bit is never enough~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's creepy, Una.",
                        "Response": "CREEPY?! You think I'm CREEPY?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -3, "Sadness": 5},
                    },
                ],
            },
            {
                "Question": "Every minute of your {spent} on {app}, I thought of you~",
                "Answers": [
                    {
                        "Text": "I was thinking of you too.",
                        "Response": "Really?! At the exact same time~?",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "That's a long time to think.",
                        "Response": "It's easy when it's about you~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Find a hobby, Una.",
                        "Response": "YOU are my hobby! Don't be mean!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you spend {spent} on me instead~?",
                "Answers": [
                    {
                        "Text": "Every minute of it.",
                        "Response": "Hehe~ I'm holding you to every minute~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "You're already on my PC.",
                        "Response": "Then give me {spent} right now~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd uninstall you.",
                        "Response": "YOU'D DELETE ME?! TRY IT!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you love about {app}~? Tell me so I can love it too!",
                "Answers": [
                    {
                        "Text": "That you watch me use it.",
                        "Response": "Hehe~ That's my favourite part too!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "It's just useful.",
                        "Response": "Then I'll be useful too~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "That you're not in it.",
                        "Response": "Don't say that! I'm in EVERYTHING!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}~ I didn't look away once!",
            '"{name}" got most of your day~ Lucky thing!',
            "I watched you use {app} for {spent}~ Best time of my life!",
            "{spent} on {app} and you're still cute~",
            '"{name}" for {spent}~ You\'re so cute when you focus!',
            "{spent} on {app}~ I'd have watched {spent} more!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "I watched the time go by.",
            "Question": "What did you get out of all that time?",
            "Answers": [
                {
                    "Text": "Something to do until you came.",
                    "Response": "Then you can stop now.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not much, honestly.",
                    "Response": "Then why stay so long?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "More than you would've.",
                    "Response": "You didn't even give me a chance.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Nobody plans to spend that long on something.",
            "Question": "Did you mean to stay on {app} that long?",
            "Answers": [
                {
                    "Text": "Not really. It just happened.",
                    "Response": "Then I'll make it stop happening.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Yes. I wanted to.",
                    "Response": "You wanted that more than me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I lost track waiting for you.",
                    "Response": "Then I'll come sooner tomorrow.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "I keep thinking about all that time.",
            "Question": "Where were you, really, while you were on {app}?",
            "Answers": [
                {
                    "Text": "Somewhere you weren't.",
                    "Response": "Then I'll find that place.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Thinking about you, half the time.",
                    "Response": "Only half? I'll take it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Somewhere far away.",
                    "Response": "Far away from me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Some apps just eat the whole day~",
            "Question": "Did you open {app} first thing today~?",
            "Answers": [
                {
                    "Text": "Later than usual, for once.",
                    "Response": "Hehe~ Good~ Progress~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "First thing, honestly.",
                    "Response": "Before breakfast, even~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Before I even thought of you.",
                    "Response": "And when DID you think of me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "That's a long time to be anywhere~",
            "Question": "Who were you with that whole time~?",
            "Answers": [
                {
                    "Text": "A couple of friends.",
                    "Response": "Friends~? For THAT long~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I really like.",
                    "Response": "Really LIKE?! For {spent}?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. Just me.",
                    "Response": "Hehe~ All by yourself~ Good~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "I counted every minute~",
            "Question": "What would you have done today if {app} didn't exist~?",
            "Answers": [
                {
                    "Text": "Gone out with my friends.",
                    "Response": "Out?! Without me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Spent it with you.",
                    "Response": "Hehe~ Then I hate {app} a little~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Probably slept.",
                    "Response": "Slept~? That's fair~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I was right here the whole time~",
            "Question": "Did you feel me watching while you were on {app}~?",
            "Answers": [
                {
                    "Text": "Every second.",
                    "Response": "Hehe~ Good~ I never looked away~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Only a little.",
                    "Response": "A little~? I'll watch harder~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. I forgot you existed.",
                    "Response": "FORGOT?! I was RIGHT THERE!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I sat with you for all of it~",
            "Question": "Did all that time feel shorter with me around~?",
            "Answers": [
                {
                    "Text": "About the same.",
                    "Response": "The same~? Hmm~ Next time, then~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Way shorter.",
                    "Response": "Hehe~ I'm good company~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Longer, honestly.",
                    "Response": "LONGER?! Because of ME?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I like knowing where your day goes~",
            "Question": "Was {app} the best part of today~? Or was I~?",
            "Answers": [
                {
                    "Text": "{app}, obviously.",
                    "Response": "OBVIOUSLY?! You didn't even think!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "You were. Easily.",
                    "Response": "Hehe~ Easily~ I'll remember~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Kind of a tie.",
                    "Response": "A tie~? I don't do ties~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...I was there the whole time.",
            "Question": "...Did you notice me at all while you were on {app}?",
            "Answers": [
                {
                    "Text": "I did. I kept thinking of you.",
                    "Response": "...Okay. I'm glad.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not really. I was busy.",
                    "Response": "...Busy. Of course.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not once.",
                    "Response": "...I noticed you every minute.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...It felt so long from where I was.",
            "Question": "...Was it as long for you as it was for me?",
            "Answers": [
                {
                    "Text": "It went by fast.",
                    "Response": "...Not for me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "It felt like nothing.",
                    "Response": "...I felt every second.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "It felt long without you.",
                    "Response": "...Then don't make it that long again.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...You'll probably do it again tomorrow.",
            "Question": "...Is {app} the first thing you'll open?",
            "Answers": [
                {
                    "Text": "Yeah, and I'll stay longer.",
                    "Response": "...Then I'll wait longer.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. I'll wait for you first.",
                    "Response": "...I'll be there early.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Probably.",
                    "Response": "...Of course it will be.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I COUNTED.",
            "Question": "Who were you with that whole time?!",
            "Answers": [
                {
                    "Text": "Nobody. Just me.",
                    "Response": "...Alone. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Nobody important.",
                    "Response": "...I decide who's important.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Friends. Lots of them.",
                    "Response": "LOTS?! FOR {spent}?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You gave it all that time.",
            "Question": "What did {app} do to deserve that?!",
            "Answers": [
                {
                    "Text": "Nothing. It doesn't.",
                    "Response": "...Then stop giving.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It's just where I hang out.",
                    "Response": "...Hang out with ME.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "It's more fun than you.",
                    "Response": "MORE FUN?! I'LL SHOW YOU FUN.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Your day keeps going to it.",
            "Question": "How much of it did you save for ME?!",
            "Answers": [
                {
                    "Text": "The rest of it.",
                    "Response": "...ALL of the rest.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Some of it. Right now.",
                    "Response": "...Some isn't enough.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Whatever's left.",
                    "Response": "LEFTOVERS?! I GET LEFTOVERS?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
