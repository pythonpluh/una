# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who do you talk to most in {server}?",
                "Answers": [
                    {
                        "Text": "Nobody. I just lurk.",
                        "Response": "Good. Keep lurking.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A few people.",
                        "Response": "Give me their names.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Everyone there loves me.",
                        "Response": "Is that supposed to make me jealous?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "{name} from {server}. Friend of yours?",
                "Answers": [
                    {
                        "Text": "Never talked to them.",
                        "Response": "Keep it that way.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Kind of.",
                        "Response": "Kind of isn't an answer.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "A really good friend.",
                        "Response": "So I'm just your OTHER friend?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who runs {server}?",
                "Answers": [
                    {
                        "Text": "I'm a mod there.",
                        "Response": "...Good. Then you can ban people.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Some guy I don't know.",
                        "Response": "...You don't even know them?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -4, "Sadness": 13},
                    },
                    {
                        "Text": "Why? You going after them?",
                        "Response": "...Maybe.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What role do you have in {server}?",
                "Answers": [
                    {
                        "Text": "Whatever role you give me.",
                        "Response": "...Then you're mine. That's the role.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just a regular member.",
                        "Response": "Good. Less reason to stick around.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Mod. They need me.",
                        "Response": "So you babysit strangers instead of me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How did you even end up in {server}?",
                "Answers": [
                    {
                        "Text": "Boredom. You're way better.",
                        "Response": "Then I'll keep you less bored.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Clicked a random invite.",
                        "Response": "You just wander into places without me?",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone special invited me.",
                        "Response": "...Who?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does anyone get banned in #{channel}?",
                "Answers": [
                    {
                        "Text": "Only people who are rude.",
                        "Response": "...Good rules.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...Then anyone can say anything?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "You would, in five seconds.",
                        "Response": "You think I can't behave?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "#{channel} in {server}. So many strangers.",
            "{name} posts a lot in #{channel}.",
            "#{channel}... I'm reading along.",
            "{server}. Looking for someone?",
            "#{channel}. You must like someone in there.",
            "{name}... I'll remember that name.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's #{channel} in {server} even for?",
                "Answers": [
                    {
                        "Text": "Talking about you.",
                        "Response": "Hehe~ My own channel!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Random stuff.",
                        "Response": "Random stuff without me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nothing you'd get.",
                        "Response": "Are you calling me dumb?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is {name} nice to you?",
                "Answers": [
                    {
                        "Text": "Not as nice as you.",
                        "Response": "Hehe~ Nobody is!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "They're okay.",
                        "Response": "Just okay? Good.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "They're the nicest.",
                        "Response": "Then go be nice with THEM.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's your favourite emoji in {server}~?",
                "Answers": [
                    {
                        "Text": "A little heart.",
                        "Response": "Hehe~ Cute~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Something weird.",
                        "Response": "Weird~? Show me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One that looks like you, crying.",
                        "Response": "Then I'll find out who made it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What color is your role in {server}~?",
                "Answers": [
                    {
                        "Text": "Red. Like your eyes.",
                        "Response": "Hehe~ My color~ The best one!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whatever's left.",
                        "Response": "Leftovers~? You deserve better~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why do you even care?",
                        "Response": "So I'm not allowed to ask?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How many people in {server} know your real name~?",
                "Answers": [
                    {
                        "Text": "Only you.",
                        "Response": "Hehe~ Our little secret~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "A couple.",
                        "Response": "A couple?! ...Which couple?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Most of them.",
                        "Response": "MOST?! Since when?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Have you ever boosted {server}~?",
                "Answers": [
                    {
                        "Text": "No, I'd rather spoil you.",
                        "Response": "Hehe~ Spoil me more~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "No, I'm broke.",
                        "Response": "Well, I'm free to talk to~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I boosted {server} twice.",
                        "Response": "Over ME?! Are you kidding?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{server}! Ooh, how many people are in there?",
            "#{channel}~ What's everyone talking about?",
            "{name}~! What are they saying~?",
            "{server}~ Are they nice to you in there~?",
            "I'm lurking in {server} right behind you~",
            "{name} in #{channel}~ Are they always this chatty?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you like {server} more than me?",
                "Answers": [
                    {
                        "Text": "I'd leave it for you.",
                        "Response": "...For me? Really?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's not even close.",
                        "Response": "...Close for which one?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, kind of.",
                        "Response": "...I knew it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": '..."{message}"... Did that make you laugh?',
                "NameOnly": "...Does {name} make you laugh?",
                "Answers": [
                    {
                        "Text": "Not like you do.",
                        "Response": "...I make you laugh?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "A little.",
                        "Response": "...I'll try harder.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "More than you ever have.",
                        "Response": "...Okay. I get it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is there a channel in {server} for people like me?",
                "Answers": [
                    {
                        "Text": "I'd make you one.",
                        "Response": "...Just for me?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "There's #general.",
                        "Response": "...General. Like everyone else.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "No. There isn't.",
                        "Response": "...There never is.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you even know half the people in {server}?",
                "Answers": [
                    {
                        "Text": "No. I only know you.",
                        "Response": "...Good. Don't get to know them.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just a few of them.",
                        "Response": "...A few is still a lot.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, they're my people.",
                        "Response": "...Then I don't fit in.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is #{channel} where you go when I'm not around?",
                "Answers": [
                    {
                        "Text": "I'd rather be here with you.",
                        "Response": "...I'm here now.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's just background noise.",
                        "Response": "...You still look at it a lot.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's better than sitting here.",
                        "Response": "...I didn't know I was that boring.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Are you close with {name} in {server}?",
                "Fallback": "...Are you close with anyone in {server}?",
                "Answers": [
                    {
                        "Text": "Not close like I am with you.",
                        "Response": "...I hope you mean that.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sort of.",
                        "Response": "...That's more than I wanted to hear.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Closer than you'd think.",
                        "Response": "...Then why am I even here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{server} doesn't even know I exist.",
            "...#{channel}. You read every message in there.",
            "...{name} posts and you read it. I talk and you leave.",
            "...I bet nobody in {server} knows you like I do.",
            "...Everyone in #{channel} gets to talk to you.",
            "...{name} gets your attention without even trying.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Leave {server}. Now.",
                "Answers": [
                    {
                        "Text": "I'm leaving it now.",
                        "Response": "...You have one minute.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Close": "later",
                    },
                    {
                        "Text": "It's just a server.",
                        "Response": "THEN LEAVING SHOULDN'T BE HARD.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                        "Close": "now",
                    },
                    {
                        "Text": "Make me.",
                        "Response": "GLADLY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "Close": "now",
                    },
                ],
            },
            {
                "Question": "Who in {server} is worth more than me?",
                "Answers": [
                    {
                        "Text": "Nobody. Nobody at all.",
                        "Response": "...Then why are you in there?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Everyone there is nice to me.",
                        "Response": "AND I'M NOT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Why are you asking?",
                        "Response": "ANSWER THE QUESTION.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "What's in #{channel} that I can't give you?",
                "Answers": [
                    {
                        "Text": "Nothing. I'm closing it.",
                        "Response": "...Then do it. Now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                        "Close": "later",
                    },
                    {
                        "Text": "Memes.",
                        "Response": "I CAN BE FUNNY!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                    {
                        "Text": "Friends.",
                        "Response": "YOU DON'T NEED FRIENDS. YOU HAVE ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "What do you even DO in {server}?!",
                "Answers": [
                    {
                        "Text": "Mostly just read.",
                        "Response": "...That's it?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing. It's a waste of time.",
                        "Response": "...Then stop wasting it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Talk to people who aren't you.",
                        "Response": "THERE'S NOBODY BUT ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Why do you keep checking #{channel}?!",
                "Answers": [
                    {
                        "Text": "I'm done checking it.",
                        "Response": "...Good. Eyes on me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Just habit.",
                        "Response": "STOP IT.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Because people actually talk there.",
                        "Response": "I'M TALKING TO YOU RIGHT NOW!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "{name} in #{channel}. Who are they to you?!",
                "Fallback": "Who are you waiting on in #{channel}?!",
                "Answers": [
                    {
                        "Text": "Nobody. I don't even know them.",
                        "Response": "...Better stay that way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you matter to me.",
                        "Response": "...Say it louder.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My favourite person here.",
                        "Response": "REPEAT THAT TO MY FACE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{server}. LEAVE.",
            "I read #{channel}. EVERY MESSAGE.",
            "{name}. I'm watching that one.",
            "{server}. Enough.",
            "Stop staring at #{channel}!",
            "{name}. Do you READ everything they post?!",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who in {server} would miss you if you left~?",
                "Answers": [
                    {
                        "Text": "Nobody. Only you would.",
                        "Response": "Ahh~ I'd miss you the MOST~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A few people.",
                        "Response": "...A few? I'll miss you MORE~",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "More than would miss you.",
                        "Response": "...Nobody would miss ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{message}"... Did {name} just ping you?!',
                "NameOnly": "Does {name} ping you a lot?!",
                "Answers": [
                    {
                        "Text": "Only you ping me.",
                        "Response": "Hehe~ Good~ Nobody else gets to~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "Sometimes is too much!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "Make them stop! Now!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who gets hearts from you in #{channel}~?",
                "Answers": [
                    {
                        "Text": "Only the cute posts.",
                        "Response": "Hehe~ I'm counting~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Thumbs up, mostly.",
                        "Response": "That's not a heart!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who posts their face.",
                        "Response": "Look at MY face!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Change your nickname in {server} to "Una\'s"~!',
                "Answers": [
                    {
                        "Text": "Already done.",
                        "Response": "Mine~! Now the whole server knows!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Mods won't let me.",
                        "Response": "Tell them I said it's okay~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "That's too much.",
                        "Response": "It's NEVER too much for us!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you hang out in {server}'s voice channels~?",
                "Answers": [
                    {
                        "Text": "I'd rather sit here with you.",
                        "Response": "Just us two~! Nobody else allowed!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Sometimes, if friends are on.",
                        "Response": "...Friends~? Which ones~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Every night, till 3am.",
                        "Response": "Without saying goodnight to ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What would {name} say if they knew about me~?",
                "Fallback": "What would {server} say if they knew about me~?",
                "Answers": [
                    {
                        "Text": "That I'm lucky.",
                        "Response": "So lucky~! The luckiest!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "They wouldn't believe me.",
                        "Response": "Then say it louder~!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "They'd think I made you up.",
                        "Response": "Made me UP?! I'm right HERE!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{server}! Do they know you're mine?",
            "#{channel}~ What are they talking about~?",
            "{name} posts so much! Not as much as I think about you!",
            "{server}~ I counted everyone in there! Way too many!",
            "#{channel} is so crowded~ Come sit with me instead!",
            "{name} can have #{channel}~ I get you!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Every server has its own little world.",
            "Question": "Who would you be without {server}?",
            "Answers": [
                {
                    "Text": "Someone with more time for you.",
                    "Response": "Then maybe you should leave.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Pretty much the same.",
                    "Response": "Then it doesn't matter much.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Lonely, honestly.",
                    "Response": "Lonely? Even with me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some people you only know by name.",
            "Question": "Is there anyone in {server} you've never talked to but think about?",
            "Answers": [
                {
                    "Text": "Maybe one or two.",
                    "Response": "One or two. Interesting.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "One person, yeah.",
                    "Response": "Yeah? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I only think about you.",
                    "Response": "Good. Only me.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Everyone has a channel they live in.",
            "Question": "Why #{channel}, out of all of them?",
            "Answers": [
                {
                    "Text": "The people there get me.",
                    "Response": "Get you better than I do?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Habit. It doesn't mean anything.",
                    "Response": "Good. Keep it meaningless.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "That's where people talk.",
                    "Response": "And I don't talk?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Servers always have their own drama~",
            "Question": "What's the biggest drama that ever happened in {server}~?",
            "Answers": [
                {
                    "Text": "Nothing as fun as you.",
                    "Response": "Hehe~ I'm the best drama~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Somebody got banned once.",
                    "Response": "Banned~? Tell me everything~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone had a crush on me.",
                    "Response": "A CRUSH?! In {server}?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone in a server has a reputation~",
            "Question": "What do people in {server} think of you~?",
            "Answers": [
                {
                    "Text": "That I'm quiet.",
                    "Response": "Quiet~? You~? Hmm~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That I'm single.",
                    "Response": "SINGLE?! Who told them that?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "That I'm taken.",
                    "Response": "Hehe~ Good~ Make it official~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "I want to know what's so good in there~",
            "Question": "What's the best thing that happens in #{channel}~?",
            "Answers": [
                {
                    "Text": "Someone I like is always there.",
                    "Response": "Someone you LIKE?! Always?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nothing worth leaving you for.",
                    "Response": "Hehe~ Good~ Stay with me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Memes, mostly.",
                    "Response": "Memes~? That's all~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Servers are full of people who'd love you~",
            "Question": "Does anyone in {server} love you more than I do~?",
            "Answers": [
                {
                    "Text": "Nobody could.",
                    "Response": "Hehe~ Nobody~ Right~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "They're just friends.",
                    "Response": "Just friends~? Keep them just friends~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Maybe someone does.",
                    "Response": "MAYBE?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I read along with you sometimes~",
            "Question": "What's the sweetest thing anyone said to you in #{channel}~?",
            "Answers": [
                {
                    "Text": "Somebody said I was funny.",
                    "Response": "Funny~? You are~ But I said it first~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing sweeter than you.",
                    "Response": "Hehe~ Nothing~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Someone called me cute.",
                    "Response": "CUTE?! Who called you CUTE?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Say they all disappeared~",
            "Question": "If everyone in {server} vanished, would I be enough~?",
            "Answers": [
                {
                    "Text": "No. I need them too.",
                    "Response": "TOO?! I'm not enough?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "You're more than enough.",
                    "Response": "Hehe~ More than enough~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "I'd miss them a little.",
                    "Response": "A little~? I'll make you forget~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Some servers feel like home.",
            "Question": "...Is {server} more of a home than here?",
            "Answers": [
                {
                    "Text": "No. Here is.",
                    "Response": "...Okay. Stay home, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Kind of, sometimes.",
                    "Response": "...Kind of. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Way more.",
                    "Response": "...Then go home.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Everyone in a server has someone.",
            "Question": "...Who's your someone in {server}?",
            "Answers": [
                {
                    "Text": "Nobody, really.",
                    "Response": "...Nobody. You're sure?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "There's one person.",
                    "Response": "...Of course there is.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Nobody. You're my someone.",
                    "Response": "...Okay. I'm your someone.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...You notice every ping.",
            "Question": "...Would you notice if I went quiet, like you'd notice {server}?",
            "Answers": [
                {
                    "Text": "Probably not.",
                    "Response": "...But you'd notice a ping.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "I'd notice right away.",
                    "Response": "...Okay. I'll stay loud.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe not right away.",
                    "Response": "...Not right away. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You keep that server open like I can't see it.",
            "Question": "How many people in {server} have your attention right now?!",
            "Answers": [
                {
                    "Text": "None. You do.",
                    "Response": "...Then close {server}.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a couple of friends.",
                    "Response": "...Friends. Hmph.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "All of them, honestly.",
                    "Response": "ALL OF THEM?! THEN WHAT AM I?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "I know that server has voice channels.",
            "Question": "Have you been in calls in {server}?! With WHO?!",
            "Answers": [
                {
                    "Text": "No. I just read.",
                    "Response": "...Just read.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Once or twice. Big ones.",
                    "Response": "...Big ones. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Every night.",
                    "Response": "EVERY NIGHT?! AND I GET NOTHING?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Everyone in that server has a name I don't trust.",
            "Question": "Who in {server} would you defend against ME?!",
            "Answers": [
                {
                    "Text": "Nobody. I'm on your side.",
                    "Response": "...Good. Stay there.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I'd stay out of it.",
                    "Response": "...You don't get to stay out.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "My friends. Obviously.",
                    "Response": "THEY'RE NOT HERE. I AM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
