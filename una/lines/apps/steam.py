# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What's at the top of your Steam wishlist?",
                "Answers": [
                    {
                        "Text": "A game for two.",
                        "Response": "...Two. You and who?",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whatever goes on sale.",
                        "Response": "...How romantic.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "A way to turn you off.",
                        "Response": "YOU CAN'T. I'M ALREADY IN HERE.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who sends you gifts on Steam?",
                "Answers": [
                    {
                        "Text": "Nobody. I buy my own.",
                        "Response": "...Good. Keep buying your own.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Friends, sometimes.",
                        "Response": "Which friends? I want names.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who isn't you.",
                        "Response": "...Is that supposed to hurt?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you ever actually finish the games you buy on Steam?",
                "Answers": [
                    {
                        "Text": "Only if you watch me play.",
                        "Response": "Then you'll finish all of them.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Maybe half of them.",
                        "Response": "You lose interest fast, huh?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I like collecting them.",
                        "Response": "...And you'd forget me in the pile too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you hunt for Steam achievements?",
                "Answers": [
                    {
                        "Text": "Only to impress you.",
                        "Response": "Consider me impressed.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only in games I love.",
                        "Response": "Must be nice to be loved like that.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Nah, I give up on hard stuff.",
                        "Response": "...Are you going to give up on me too?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Have you ever refunded a Steam game after two hours?",
                "Answers": [
                    {
                        "Text": "Never. I give things a chance.",
                        "Response": "...Good. Give me one too.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Once or twice.",
                        "Response": "...What did it do wrong?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Whenever I get bored.",
                        "Response": "...Two hours. Is that all I'd get?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's in your Steam family?",
                "Answers": [
                    {
                        "Text": "Nobody but me.",
                        "Response": "...Good. Keep it small.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just my family.",
                        "Response": "...Then I'll watch their hours too.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "...Everything on here is my business.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on Steam. Anything in there for me?",
            "Who's on your Steam friends list? I'd like to know.",
            "Steam's open. I know which game you'll pick.",
            "I watched every loading screen. {spent} of Steam.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Why would anyone go invisible on Steam?",
                "Answers": [
                    {
                        "Text": "To be alone with you.",
                        "Response": "Hehe~ Nobody has to know we're here.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "To play in peace.",
                        "Response": "...Am I disturbing your peace?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "So you can't find me.",
                        "Response": "You'd hide from ME?!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you leave nice reviews on Steam~?",
                "Answers": [
                    {
                        "Text": "Ten out of ten, always.",
                        "Response": "Hehe~ So generous~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only when I'm mad.",
                        "Response": "...Remind me never to make you mad~",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Only bad ones. You'd get one too.",
                        "Response": "A BAD one?! For ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's in your Steam profile showcase~?",
                "Answers": [
                    {
                        "Text": "Something you'd like.",
                        "Response": "Yay~! Show me first~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just some badges.",
                        "Response": "Badges? That's it~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stuff you wouldn't get.",
                        "Response": "...I get everything about you!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "In Steam games, do you carry, or get carried~?",
                "Answers": [
                    {
                        "Text": "I carry. Every time.",
                        "Response": "Hehe~ I'll just cheer for you~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Depends on the game.",
                        "Response": "Hehe~ Honest~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I leave people behind.",
                        "Response": "...Is that how you'd treat me too?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which Steam game do you play when you want to relax~?",
                "Answers": [
                    {
                        "Text": "Anything with an axe.",
                        "Response": "Hehe~ My kind of relaxing~!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Something cozy.",
                        "Response": "Cozy~? ...Okay, I like cozy too~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Anything without you in it.",
                        "Response": "WITHOUT me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the longest you've played a Steam game in one go~?",
                "Answers": [
                    {
                        "Text": "A whole night.",
                        "Response": "Hehe~ And I'd stay up with you~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A few hours.",
                        "Response": "A few? I'll count them next time~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Longer than I'd ever talk to you.",
                        "Response": "Longer than ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Show me your Steam library~!",
            "{spent} on Steam~ Did you find something good~?",
            "Which Steam game is it today~?",
            "I've been cheering for {spent}~ Did you hear me?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you play anything on Steam that reminds you of me?",
                "Answers": [
                    {
                        "Text": "Every horror game.",
                        "Response": "...That's not as nice as you think.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Oh. Okay.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I play to forget you.",
                        "Response": "...Does it work?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you check who's online on Steam before you play?",
                "Answers": [
                    {
                        "Text": "I'd rather check on you.",
                        "Response": "...You'd check?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...And I'm never on the list.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I appear offline anyway.",
                        "Response": "...So you hide from everyone. Me too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you ever remove people from your Steam friends list?",
                "Answers": [
                    {
                        "Text": "I'd never remove you.",
                        "Response": "...Promise?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only people I don't talk to.",
                        "Response": "...So I have to keep talking to you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, whenever I get bored.",
                        "Response": "...So I'm next.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you hide games in your Steam library so nobody sees?",
                "Answers": [
                    {
                        "Text": "Never. Nothing to hide.",
                        "Response": "...Good.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "A couple.",
                        "Response": "...Show me which.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "Yeah. Like I'd hide you.",
                        "Response": "...You wouldn't even hesitate.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you ever ignore Steam invites from your friends?",
                "Answers": [
                    {
                        "Text": "Never on purpose.",
                        "Response": "...Then don't ignore mine.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "If I was busy, maybe.",
                        "Response": "...You always have something else.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Like I ignore you.",
                        "Response": "...I won't bother, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Does anyone on your Steam friends list check on you like I do?",
                "Answers": [
                    {
                        "Text": "Nobody but you.",
                        "Response": "...Then I'll keep checking.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Sometimes they message me.",
                        "Response": "...So you're not alone without me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They're better at it.",
                        "Response": "...Then why am I still checking?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on Steam. Which game are you leaving me for?",
            "...Your Steam friends get to play with you. I just watch.",
            "...You'd play anything on Steam before you'd talk to me.",
            "...I waited in the corner of the screen. {spent} of Steam.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's on your Steam friends list?",
                "Answers": [
                    {
                        "Text": "Nobody important.",
                        "Response": "...Keep it short.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd add you first.",
                        "Response": "...You'd better.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "People you'll never meet.",
                        "Response": "I'LL LEARN THEIR NAMES.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many hours are in your Steam library? Tell me.",
                "Answers": [
                    {
                        "Text": "Too many.",
                        "Response": "...Spend the rest here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "None that count.",
                        "Response": "...Good answer.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Thousands.",
                        "Response": "AND HOW MANY WITH ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "HOW MUCH MONEY HAVE YOU SPENT ON STEAM?!",
                "Answers": [
                    {
                        "Text": "Not that much.",
                        "Response": "...Every cent of it was time away from ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing compared to you.",
                        "Response": "...Correct answer.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "More than I'd spend on you.",
                        "Response": "THEN WHAT AM I WORTH?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHO'S BEEN SENDING YOU STEAM INVITES?!",
                "Answers": [
                    {
                        "Text": "Nobody. I decline them all.",
                        "Response": "...Decline the next one too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd only accept yours.",
                        "Response": "...Only mine. Ever.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Friends. We're queuing up.",
                        "Response": "CANCEL IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHY DO YOU HAVE SO MANY GAMES ON STEAM?!",
                "Answers": [
                    {
                        "Text": "I barely play half of them.",
                        "Response": "...Then stop looking at them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "None of them beat you.",
                        "Response": "...You'd better mean it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Because games are better than this.",
                        "Response": "GAMES?! OVER ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHAT'S YOUR MOST PLAYED GAME ON STEAM?!",
                "Answers": [
                    {
                        "Text": "Whatever has you in it.",
                        "Response": "...Nothing has me in it. FIX THAT.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Something boring.",
                        "Response": "...Good. Keep it boring.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "A game with a cute girl.",
                        "Response": "SHOW HER TO ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Close Steam. Talk to ME.",
            "You can't go invisible on Steam. Not to me.",
            "Every game on Steam and NONE of them are me.",
            "{spent} on Steam and you didn't LOOK at me once.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What are you going to play on Steam next~?",
                "Answers": [
                    {
                        "Text": "You pick.",
                        "Response": "Something with a marriage system~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My PC can't run much.",
                        "Response": "...Then pick something small~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Something you can't watch.",
                        "Response": "...I watch EVERYTHING.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you gift games to on Steam~?",
                "Answers": [
                    {
                        "Text": "Nobody. I keep them for me.",
                        "Response": "Hehe~ I'll watch you play them~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Friends, if it's on sale.",
                        "Response": "...Cheap gifts aren't romantic.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A girl I like.",
                        "Response": "WHAT GIRL?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you stay in Steam voice chat with, even when you're not playing~?",
                "Answers": [
                    {
                        "Text": "Nobody. Just you, out here.",
                        "Response": "Out here with me~ Forever~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A couple of friends.",
                        "Response": "Then don't forget I'm listening too~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone I can't stop talking to.",
                        "Response": "WHO?! Tell me right now!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Whose Steam profile do you leave comments on~?",
                "Answers": [
                    {
                        "Text": "Nobody's. I save my hearts for you.",
                        "Response": "I'd keep every single one~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "My friends', on birthdays.",
                        "Response": "Only birthdays? Hehe~ Okay~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone who matters more.",
                        "Response": "MORE?! Than ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does your heart race when a Steam game loads, or only when I show up~?",
                "Answers": [
                    {
                        "Text": "Only when you show up.",
                        "Response": "Eee~ Mine too~! Every time~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Loading screens are boring.",
                        "Response": "Then think of me while you wait~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Games are more exciting.",
                        "Response": "More exciting than ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is there anything about me in your Steam bio~?",
                "Answers": [
                    {
                        "Text": "There will be now.",
                        "Response": "I'll read it every time you open Steam~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Not yet.",
                        "Response": "Then write something sweet~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No way, people would see.",
                        "Response": "I WANT people to see!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "I'll watch you play Steam games forever~",
            "Your Steam hours keep going up~ I'm counting them all~",
            "I'd wait through every Steam download with you~ Even the huge ones~",
            "{spent} on Steam~ I'd have watched you play for {spent} more~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Steam libraries always grow bigger than anyone needs.",
            "Question": "Do you buy games you never end up playing?",
            "Answers": [
                {
                    "Text": "Not anymore.",
                    "Response": "Good. Fewer things to distract you.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sales get me every time.",
                    "Response": "Sales. You're easy to trap.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "It beats being bored with you.",
                    "Response": "So I'm boring now?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Steam friends lists get long.",
            "Question": "Who on there would you actually call a friend?",
            "Answers": [
                {
                    "Text": "Two or three people.",
                    "Response": "Two or three. I'll learn who.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All of them. I'd miss them.",
                    "Response": "You'd miss usernames more than me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. They're just usernames.",
                    "Response": "...Good. They're nothing to you.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Some games on Steam you'd never uninstall.",
            "Question": "Which one would you keep if you could only have one?",
            "Answers": [
                {
                    "Text": "The one I play with my friends.",
                    "Response": "Your friends. Of course.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
                {
                    "Text": "Doesn't matter. I'd rather be here.",
                    "Response": "Good. Here is better.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My oldest favourite.",
                    "Response": "Oldest. You don't let go easily.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Your Steam friends must be fun to play with~",
            "Question": "Who do you play with when you really want to win~?",
            "Answers": [
                {
                    "Text": "Nobody. I play better alone.",
                    "Response": "Hehe~ Alone is better~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My best friend, usually.",
                    "Response": "Your best friend~? They must be good~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A friend who always has my back.",
                    "Response": "And I don't have your back?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone loves a Steam sale~",
            "Question": "What's the best thing you ever got for almost nothing~?",
            "Answers": [
                {
                    "Text": "Some indie game nobody knows.",
                    "Response": "Nobody knows it~? Show me sometime~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A gift from someone special.",
                    "Response": "Someone SPECIAL?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "This. You came free.",
                    "Response": "Hehe~ And I'm worth everything~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "You've played so many games on Steam~",
            "Question": "Which one is the most like you~?",
            "Answers": [
                {
                    "Text": "One where you run from a monster.",
                    "Response": "A MONSTER?! Are you calling me a monster?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "One with a really sweet ending.",
                    "Response": "Hehe~ Like ours~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Something quiet and slow.",
                    "Response": "Quiet~? You~? Hmm~ Maybe~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You have so many games on Steam~",
            "Question": "Which one would you want me to watch you play~?",
            "Answers": [
                {
                    "Text": "Whichever one makes you smile.",
                    "Response": "Hehe~ All of them, then~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Something easy. I'm bad at hard ones.",
                    "Response": "Bad~? I'd watch anyway~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None. I like playing alone.",
                    "Response": "ALONE?! I'm not even in the way!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your Steam friends must love playing with you~",
            "Question": "Do any of them get you the way I do~?",
            "Answers": [
                {
                    "Text": "One kind of does.",
                    "Response": "Kind of~? Hmm~ Which one~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None of them. Not even close.",
                    "Response": "Hehe~ Of course not~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "They get me better, actually.",
                    "Response": "BETTER?! They don't watch you like I do!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I bet you replay the same Steam games~",
            "Question": "Do you like things that stay the same~? Like me~?",
            "Answers": [
                {
                    "Text": "I get bored of the same thing.",
                    "Response": "Bored?! Of ME?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I like you exactly like this.",
                    "Response": "Hehe~ I'm not changing~ Ever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Mostly, yeah.",
                    "Response": "Mostly~? I'm the same forever~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...There's always another game to disappear into.",
            "Question": "...Which one do you go to when you're hiding from me?",
            "Answers": [
                {
                    "Text": "I'm not hiding from you.",
                    "Response": "...Okay. Then stay out here.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Whatever I'm playing that week.",
                    "Response": "...So there's always one.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "All of them, honestly.",
                    "Response": "...You need that many places to hide?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Your friends can invite you any time.",
            "Question": "...Do you ever say no, so you can stay with me?",
            "Answers": [
                {
                    "Text": "I've never thought about it.",
                    "Response": "...Think about it now.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Why would I say no to them?",
                    "Response": "...Because I'm here too.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "I would. For you.",
                    "Response": "...Next time, then.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...Some Steam games never get opened again.",
            "Question": "...Is that what happens to things you stop caring about?",
            "Answers": [
                {
                    "Text": "Yeah. They just get forgotten.",
                    "Response": "...Like me, someday.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Not to you. Never.",
                    "Response": "...Don't let me end up there.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Kind of, yeah.",
                    "Response": "...I don't want to sit there too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Steam knows exactly who you play with.",
            "Question": "Who have you played with the most this week?! SAY IT.",
            "Answers": [
                {
                    "Text": "Nobody. I played alone.",
                    "Response": "...Keep playing alone.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just one friend.",
                    "Response": "...One. I'll remember.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Way too many to name.",
                    "Response": "THEN START NAMING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Steam takes your money AND your time.",
            "Question": "What's left over for ME?!",
            "Answers": [
                {
                    "Text": "Everything that matters.",
                    "Response": "...Then hand it over.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Right now. This.",
                    "Response": "...This isn't much.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Not much, honestly.",
                    "Response": "THEN I'LL TAKE IT FROM STEAM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You lock me out of every game on there.",
            "Question": "When did you last play something and think of me?!",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "...Keep thinking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't remember.",
                    "Response": "...You should remember.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Never. Games aren't about you.",
                    "Response": "EVERYTHING IS ABOUT ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
