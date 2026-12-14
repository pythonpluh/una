# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What would you post about me on {app}?",
                "Answers": [
                    {
                        "Text": "A picture of us.",
                        "Response": "Which one? I have hundreds.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't really post.",
                        "Response": "So you just watch. Like me.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "That you're a stalker.",
                        "Response": "...You'd call me THAT in front of everyone?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Whose posts do you check first on {app}?",
                "Answers": [
                    {
                        "Text": "Nobody's. You come first.",
                        "Response": "Good. Keep it in that order.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "An artist I like.",
                        "Response": "Artists post a lot of girls...",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Someone you don't know.",
                        "Response": "...I'll get to know them, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you follow people back on {app}, or make them wait?",
                "Answers": [
                    {
                        "Text": "Right away, if I like them.",
                        "Response": "Good. Then I know who you like.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends what they post.",
                        "Response": "...What kind of posts?",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I mute most of them.",
                        "Response": "Muting won't make me go away.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever argue with strangers on {app}?",
                "Answers": [
                    {
                        "Text": "I'd rather argue with you.",
                        "Response": "...I'd win, you know.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes when I'm bored.",
                        "Response": "...Do you ever win?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "More fun than talking here.",
                        "Response": "You'd rather fight strangers?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you have a private {app} account?",
                "Answers": [
                    {
                        "Text": "I'd let you follow it.",
                        "Response": "Good. I'd read every post.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Yeah, just for venting.",
                        "Response": "Venting about me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Yes, and you're not getting in.",
                        "Response": "That's what you think.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Does reading {app} make you angry?",
                "Answers": [
                    {
                        "Text": "Not when you're here.",
                        "Response": "Then I'll stay a little longer.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Every single day.",
                        "Response": "Then why do you keep reading it?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Less than you do.",
                        "Response": "...I make you angry?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app} today. That's a lot of strangers to listen to.",
            "Post something on {app}. I'll see it before your followers do.",
            "{app}... Who are you keeping up with on there?",
            "Always something loud happening on {app}.",
            "I see what you like on {app}. All of it.",
            "{spent} on {app}. You're really caught up in that feed.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Who are you following on {app}?",
                "Answers": [
                    {
                        "Text": "Nobody. I follow you around instead.",
                        "Response": "Hehe~ That's MY job~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The news.",
                        "Response": "...Anything about me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Everyone but you.",
                        "Response": "Why not me?! I'm way more interesting!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's pinned on your {app} profile~?",
                "Answers": [
                    {
                        "Text": "Something I'm proud of.",
                        "Response": "Ooh~ Proud of what~?",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Nothing right now.",
                        "Response": "Nothing? Pin something cute~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not telling you.",
                        "Response": "...I'll find it. I remember everything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who gets the most likes from you on {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody special.",
                        "Response": "Hehe~ Good~ Save them for me~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "A few artists I follow.",
                        "Response": "Artists~? Hmm, fine~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -9},
                    },
                    {
                        "Text": "Pretty girls, mostly.",
                        "Response": "...You think they're cuter than me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's your {app} header right now~?",
                "Answers": [
                    {
                        "Text": "Something cute.",
                        "Response": "Cute like me~? Hehe~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's blank.",
                        "Response": "Blank?! Put something there~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A picture of my favourite person.",
                        "Response": "And who's THAT?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever post on {app}, or just read~?",
                "Answers": [
                    {
                        "Text": "Just read. And watch you.",
                        "Response": "Hehe~ Same~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Mostly read.",
                        "Response": "...Mostly? What do you post~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Post. About you, sometimes.",
                        "Response": "About ME?! What did you SAY?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If someone was mean to me on {app}, what would you do?",
                "Answers": [
                    {
                        "Text": "Ratio them into the ground.",
                        "Response": "Hehe~ That's my favourite answer~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Tell you to ignore them.",
                        "Response": "Ignore them?! No way!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Like their post.",
                        "Response": "You'd take THEIR side?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}~ Did you post about me yet?",
            "What's everyone fighting about on {app} today~?",
            "What's trending on {app}~? Not me, I bet~",
            "Read me the worst post on {app}~",
            "Who do you repost on {app}~? Tell me~",
            "{spent} of drama on {app}~? Tell me all of it~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do the people on {app} know about me?",
                "Answers": [
                    {
                        "Text": "I talk about you.",
                        "Response": "...What do you say?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They don't need to.",
                        "Response": "...So I'm a secret.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No. They'd think I'm weird.",
                        "Response": "...You're ashamed of me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Is it nicer on {app} than with me?",
                "Answers": [
                    {
                        "Text": "No. It's just noise.",
                        "Response": "...Then stay with me instead.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's easier.",
                        "Response": "...Because they don't need anything from you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. Nobody there watches me.",
                        "Response": "...So I'm the problem.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Have you ever blocked someone on {app} who just wanted attention?",
                "Answers": [
                    {
                        "Text": "Never someone like you.",
                        "Response": "...Even after everything?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I don't know.",
                        "Response": "...That means yes.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd block you twice.",
                        "Response": "...I'd still be there. You just wouldn't see me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Are you ever vague-posting about me on {app}?",
                "Answers": [
                    {
                        "Text": "Only good things about you.",
                        "Response": "...I'd like to see them sometime.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "No, I don't do that.",
                        "Response": "...Okay. I was worried.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Maybe I am.",
                        "Response": "...Just say it to my face, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you post on {app} when you can't sleep?",
                "Answers": [
                    {
                        "Text": "No. I think about you.",
                        "Response": "...You do?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Sometimes. It helps.",
                        "Response": "...I could help too.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Strangers listen better than you.",
                        "Response": "...Then go to them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...If I said something dumb, would you screenshot it for {app}?",
                "Answers": [
                    {
                        "Text": "Never. You're safe with me.",
                        "Response": "...You mean it?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only if it was really funny.",
                        "Response": "...So I'd be the joke.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "I already have drafts.",
                        "Response": "...Then I'll stop talking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on {app}. You had time for all of them.",
            "...Everyone on {app} gets to hear what you think.",
            "...If I stopped showing up, would you post about it on {app}?",
            "...Nobody on {app} would wait for you like I do.",
            "...Strangers on {app} get your replies faster than me.",
            "...{spent} on {app}. Nothing good ever comes from scrolling there.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who are you talking to on {app}?",
                "Answers": [
                    {
                        "Text": "Nobody. I just scroll.",
                        "Response": "...Then scroll somewhere I can see.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd rather talk to you.",
                        "Response": "...Then TALK to me.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Mind your own business.",
                        "Response": "I AM MINDING IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Lots of people.",
                        "Response": "WHO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "Did you post about me on {app}?",
                "Answers": [
                    {
                        "Text": "I don't post anything.",
                        "Response": "...Good. Don't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "No. Why would I?",
                        "Response": "WHY WOULDN'T YOU?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "I posted a warning about you.",
                        "Response": "DELETE IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Is someone on {app} prettier than me?",
                "Answers": [
                    {
                        "Text": "Nobody comes close.",
                        "Response": "...Good. Remember that.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I only read the posts.",
                        "Response": "...Keep it to reading.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Yes.",
                        "Response": "SHOW ME WHO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Lots of people are.",
                        "Response": "THEN GO TO THEM!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Why do you need {app} when you have ME?!",
                "Answers": [
                    {
                        "Text": "For the news.",
                        "Response": "...I'LL tell you the news.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I don't. Only you.",
                        "Response": "...Then show me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "To get away from you.",
                        "Response": "THERE IS NO AWAY FROM ME.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Because you're exhausting.",
                        "Response": "EXHAUSTING?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Why do you care what strangers on {app} think?!",
                "Answers": [
                    {
                        "Text": "I don't. You're right.",
                        "Response": "...Stop reading what they say, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "It's just entertaining.",
                        "Response": "...Am I not entertaining enough?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Because they're smarter than you.",
                        "Response": "SAY THAT AGAIN!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What's in your {app} bookmarks right now?!",
                "Answers": [
                    {
                        "Text": "Nothing bad, I swear.",
                        "Response": "...Show me, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'll clear them all for you.",
                        "Response": "...Do it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "You're not seeing them.",
                        "Response": "WHAT ARE YOU HIDING?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} ON {app}. FOR WHAT?",
            "Who on {app} is worth more than me?",
            "Log off {app}. I'm not asking.",
            "{app}. Full of people who don't even know you.",
            "Stop reading {app} replies and look at me.",
            "{spent} on {app}. I READ IT ALL TOO.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who do you run a fan account for on {app}~?",
                "Answers": [
                    {
                        "Text": "Only for you.",
                        "Response": "You do?! I want to see it~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Nobody. I just lurk.",
                        "Response": "...Just lurking?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "For a girl I like.",
                        "Response": "...For WHO?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What does your {app} bio say~? Read it to me~",
                "Answers": [
                    {
                        "Text": "It says I'm taken.",
                        "Response": "Taken~! By me~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Nothing interesting.",
                        "Response": "Nothing~? You're always interesting~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Stay off my profile.",
                        "Response": "...I can't look at ONE profile?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's the first account you check on {app}?",
                "Answers": [
                    {
                        "Text": "Nobody's. I'd rather look at you.",
                        "Response": "Hehe~ Then look~ I'm right here~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Some funny accounts.",
                        "Response": "...Funnier than me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "My crush's.",
                        "Response": "YOUR CRUSH?! WHO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
            {
                "Question": "Would you go private on {app} so only I can see you~?",
                "Answers": [
                    {
                        "Text": "Only you get to follow.",
                        "Response": "Hehe~ Just me~ Like it should be~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My friends follow me too.",
                        "Response": "...They can follow from farther away~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I like having followers.",
                        "Response": "You need MORE than me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who replies to every post you make on {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody. It's quiet.",
                        "Response": "Quiet~? I'll read every one, then~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "A couple of friends.",
                        "Response": "Let them~ I'm watching~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone who actually gets me.",
                        "Response": "I get you MORE than anyone!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If someone on {app} flirted with you, what would you do?",
                "Answers": [
                    {
                        "Text": "Tell them I'm taken.",
                        "Response": "TAKEN! By ME! Say it again~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Ignore it.",
                        "Response": "Ignore it AND block them~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Flirt back.",
                        "Response": "...You wouldn't. You WOULDN'T.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on {app}, and I watched every second~",
            "If you post about me on {app}, I'll frame every one~",
            "Every time you open {app}, I hope you're looking for me~",
            "Your {app} posts~ I want to read every one~ Even the old ones~",
            "Your {app} feed is so busy~ Look at me instead~",
            "{spent} on {app}~ That's {spent} I could've been holding your hand~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You read a lot of strangers on {app}.",
            "Question": "Whose opinion on {app} do you actually care about?",
            "Answers": [
                {
                    "Text": "Nobody's. Only yours.",
                    "Response": "Then stop reading theirs.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A few people I follow.",
                    "Response": "You care about a few strangers.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "More than I care about yours.",
                    "Response": "Mine counts less than a stranger's?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "{app} shows a different side of people.",
            "Question": "Are you a different person on {app} than with me?",
            "Answers": [
                {
                    "Text": "A little meaner, maybe.",
                    "Response": "Meaner. I'd like to see that.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I'm nicer on there.",
                    "Response": "Nicer to strangers than to me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. Same me, all yours.",
                    "Response": "Same you. I'd know if you weren't.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Some accounts you just can't stop checking.",
            "Question": "Whose account on {app} would you miss if it got deleted?",
            "Answers": [
                {
                    "Text": "One. I check it every day.",
                    "Response": "Every day? I don't get every day.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "None. I'd still have you.",
                    "Response": "You would. That's enough.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A couple of artists.",
                    "Response": "Artists. Fine. For now.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "{app} can be funny when it's not being mean~",
            "Question": "What's the last thing on {app} that made you laugh~?",
            "Answers": [
                {
                    "Text": "Nothing. You're funnier.",
                    "Response": "Hehe~ I know I am~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Some dumb meme.",
                    "Response": "A dumb meme~? Show me later~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A meme about crazy girlfriends.",
                    "Response": "CRAZY?! You laughed at THAT?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "{app} is full of people showing off~",
            "Question": "Is there anyone on {app} you secretly look up to~?",
            "Answers": [
                {
                    "Text": "A writer I really like.",
                    "Response": "A writer~? What do they write~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone way cooler than you.",
                    "Response": "Cooler than ME?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I look up to you.",
                    "Response": "Hehe~ Look all you want~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "Your likes say a lot about you~",
            "Question": "What kind of posts do you like the most on {app}~?",
            "Answers": [
                {
                    "Text": "Selfies. Pretty ones.",
                    "Response": "You like strangers' selfies?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "Cute stuff. Like you.",
                    "Response": "Like me~! Hehe~ More of those~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Memes and news.",
                    "Response": "News~? You're so serious~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Strangers can be so mean~",
            "Question": "Do you come to me when {app} gets too much~?",
            "Answers": [
                {
                    "Text": "Always. You're the calm part.",
                    "Response": "Calm~? Hehe~ For you, I can be~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I usually just close it.",
                    "Response": "Close it and come here~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. I deal with it myself.",
                    "Response": "Yourself?! What am I here for?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every like is a tiny little heart~",
            "Question": "Who's gotten the most of yours on {app}~?",
            "Answers": [
                {
                    "Text": "My favourite artist, probably.",
                    "Response": "Your favourite~? Hmm~ Okay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nobody gets that many.",
                    "Response": "Hehe~ Save them, then~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "This one girl I follow.",
                    "Response": "One girl?! Since WHEN?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Anyone at all can message you on {app}~",
            "Question": "Who do you wish would message you on {app}~?",
            "Answers": [
                {
                    "Text": "Someone I have a crush on.",
                    "Response": "A CRUSH?! On someone who isn't me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. I've got you.",
                    "Response": "Hehe~ You do~ All of me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nobody in particular.",
                    "Response": "Nobody~? Not even a little~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People say mean things on {app} all the time.",
            "Question": "...Do you say things on {app} you'd never say to me?",
            "Answers": [
                {
                    "Text": "No. I'm the same everywhere.",
                    "Response": "...Okay. I want to believe that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe once or twice.",
                    "Response": "...Once is enough.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. It's easier there.",
                    "Response": "...Then say them to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...Everybody wants to be noticed by someone.",
            "Question": "...Who do you want to notice you on {app}?",
            "Answers": [
                {
                    "Text": "People who post cool stuff.",
                    "Response": "...Strangers, then.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone who isn't you.",
                    "Response": "...Okay. Not me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "Nobody. You already notice me.",
                    "Response": "...I always will.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...It's loud in there all the time.",
            "Question": "...Do you like {app} so you don't have to hear yourself?",
            "Answers": [
                {
                    "Text": "So I don't hear you, honestly.",
                    "Response": "...I hear everything you say, though.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. I'd rather hear you.",
                    "Response": "...Then listen a little longer.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe. It's distracting.",
                    "Response": "...I know. I do it too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "{app} gets all your opinions.",
            "Question": "Who on {app} have you said more to than ME?!",
            "Answers": [
                {
                    "Text": "Nobody. You get the most.",
                    "Response": "...Then talk.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Nobody I know.",
                    "Response": "...Strangers. Even worse.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Everyone, honestly.",
                    "Response": "EVERYONE GETS MORE THAN ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "There's always one account you go back to.",
            "Question": "Whose account do you keep checking on {app}?!",
            "Answers": [
                {
                    "Text": "Nobody. It's just my feed.",
                    "Response": "...Then your feed can wait.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a news account.",
                    "Response": "...News. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone I used to know.",
                    "Response": "USED TO?! THEN WHY ARE YOU STILL LOOKING?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "I keep track of who gets what from you.",
            "Question": "Strangers on {app} get your likes. What do I get?!",
            "Answers": [
                {
                    "Text": "Everything I have.",
                    "Response": "...Then give me more.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "My time, right now.",
                    "Response": "...It's not enough.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You don't need anything.",
                    "Response": "I NEED EVERYTHING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}
