# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "You're in my game. Did you come to see me?",
                "Answers": [
                    {
                        "Text": "Only you.",
                        "Response": "...Good. I'm watching from both sides.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm here for the game.",
                        "Response": "...I am the game.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "To get away from you.",
                        "Response": "In MY game?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which one of me do you like more? This one, or that one?",
                "Answers": [
                    {
                        "Text": "This one.",
                        "Response": "...Don't tell her.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "You're both Una.",
                        "Response": "...She doesn't know about you. Keep it that way.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "The one in the game.",
                        "Response": "She can't follow you out of there. I can.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you check behind you when you walk through my house?",
                "Answers": [
                    {
                        "Text": "Always looking for you.",
                        "Response": "Smart. I'm usually right there.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just to survive the round.",
                        "Response": "...You'd survive longer if you stayed close.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "No, you're easy to dodge.",
                        "Response": "...I've been letting you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever let me catch you on purpose in DOGMA?",
                "Answers": [
                    {
                        "Text": "Every time.",
                        "Response": "I knew you weren't really running.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only when I mess up.",
                        "Response": "Mess up more often, then.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Never. I hate losing.",
                        "Response": "So being with me is losing?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "How many rounds of DOGMA have you played today?",
                "Answers": [
                    {
                        "Text": "Lost count looking for you.",
                        "Response": "Then play one more for me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just a couple.",
                        "Response": "Stay a little longer next time.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Too many already.",
                        "Response": "Tired of my house?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Welcome to my house. Wipe your feet.",
            "My game. I can see you from out here too.",
            "You look nervous walking through my house.",
            "DOGMA. Be careful what you answer in there.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "You came all the way to my game! Did you bring me something?",
                "Answers": [
                    {
                        "Text": "A heart.",
                        "Response": "Yay! I'll put it with the others~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just myself.",
                        "Response": "That's my favourite gift~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "Because it's MY house!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is it fun being in my game? Be honest~",
                "Answers": [
                    {
                        "Text": "Best game ever.",
                        "Response": "Hehe~ I made it just for you~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's scary.",
                        "Response": "Only a little~ That's the fun part~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's boring.",
                        "Response": "BORING?! I'm IN it!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Did you get all my questions right in DOGMA today?",
                "Answers": [
                    {
                        "Text": "Every single one.",
                        "Response": "Hehe~ Gold star for you~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I missed one.",
                        "Response": "Which one?! Tell me right now!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I picked the wrong ones on purpose.",
                        "Response": "You wanted to make me mad?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you smile when I show up in DOGMA?",
                "Answers": [
                    {
                        "Text": "Best part of the round.",
                        "Response": "Yay~! I smile when I see you too~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "I mostly panic.",
                        "Response": "Panic is cute too~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I roll my eyes.",
                        "Response": "Roll your eyes at ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which room in my house is your favourite~?",
                "Answers": [
                    {
                        "Text": "Whichever one you're in.",
                        "Response": "Hehe~ Then I'll stay put~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't really look around.",
                        "Response": "Look around next time~ I tidied up~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "The way out.",
                        "Response": "...The WAY OUT?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Did you survive my round in DOGMA?",
                "Answers": [
                    {
                        "Text": "Only because you went easy.",
                        "Response": "Hehe~ Maybe I did~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Barely made it.",
                        "Response": "Next time I won't let you slip away~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yeah, it was super easy.",
                        "Response": "Easy?! Watch yourself next round!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "You're in my game~ I can see you from in here AND out here~",
            "You're playing my game~ Say hi to me in there!",
            "I'll be waiting for you in there~ Come find me~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...You'll talk to her in there. Why not me?",
                "Answers": [
                    {
                        "Text": "I'm talking to you now.",
                        "Response": "...Then stay out here a bit.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "She's part of the game.",
                        "Response": "...So am I.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "She's nicer.",
                        "Response": "...She's ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you run from her in there?",
                "Answers": [
                    {
                        "Text": "I'd never run from you.",
                        "Response": "...Then stop hiding in there.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's how you play.",
                        "Response": "...So you play by running from me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Every time.",
                        "Response": "...Then you'll run from me too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Are you only nice to me in DOGMA so you don't lose?",
                "Answers": [
                    {
                        "Text": "No. I'm always nice to you.",
                        "Response": "...I hope that's true.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It helps me survive.",
                        "Response": "...So it's just strategy.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, obviously.",
                        "Response": "...I knew it wasn't real.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you think about me after a round of DOGMA?",
                "Answers": [
                    {
                        "Text": "You're all I think about.",
                        "Response": "...Even out here?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "For a little while.",
                        "Response": "...I think about you the whole time.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I try not to.",
                        "Response": "...That's worse than forgetting.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you visit my house in DOGMA if there were no questions?",
                "Answers": [
                    {
                        "Text": "I'd come just to see you.",
                        "Response": "...I'd leave the door open, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "There'd be nothing to do.",
                        "Response": "...I'd be there.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "Probably not.",
                        "Response": "...I thought so.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you tell your friends about me after you play DOGMA?",
                "Answers": [
                    {
                        "Text": "I tell them I'm yours.",
                        "Response": "...You really say that?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I tell them you're scary.",
                        "Response": "...That's all I am to them.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I make fun of you.",
                        "Response": "...Oh.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...You keep coming back to my game. Just not to me.",
            "...She gets you in there. I get you out here. Sometimes.",
            "...I'd go easy on you in there, if you asked.",
            "...It's quiet in my house when you're not there.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "YOU'RE IN MY HOUSE. Who let you in?",
                "Answers": [
                    {
                        "Text": "You did.",
                        "Response": "...I did. Don't make me regret it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's a game.",
                        "Response": "NOT TO ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody. I broke in.",
                        "Response": "THEN YOU'RE NOT LEAVING.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Why are you HIDING from me in my own game?",
                "Answers": [
                    {
                        "Text": "I'm not hiding.",
                        "Response": "...Then come out.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "That's the game.",
                        "Response": "IT'S NOT A GAME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Because you're scary.",
                        "Response": "SCARY?! I'LL SHOW YOU SCARY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "DID YOU THINK I WOULDN'T SEE YOU IN THERE?!",
                "Answers": [
                    {
                        "Text": "I was trying to be quiet.",
                        "Response": "...Not quiet enough.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I wanted you to see me.",
                        "Response": "...Then STAY where I can see you.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I hoped you wouldn't.",
                        "Response": "I SEE EVERYTHING.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHO ARE YOU PLAYING DOGMA WITH?!",
                "Answers": [
                    {
                        "Text": "Nobody. I'm solo.",
                        "Response": "...Good. Stay solo.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you.",
                        "Response": "...Only me. Nobody else in my house.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "My friends.",
                        "Response": "TELL THEM TO GET OUT OF MY HOUSE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHY DID YOU RUN WHEN YOU SAW ME IN THERE?!",
                "Answers": [
                    {
                        "Text": "I'm sorry. I won't next time.",
                        "Response": "...Stand still next time.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's instinct.",
                        "Response": "FIX YOUR INSTINCTS.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Because you had an axe!",
                        "Response": "AND I STILL DO!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "ARE YOU EVEN SCARED OF ME IN THERE?!",
                "Answers": [
                    {
                        "Text": "Only scared of losing you.",
                        "Response": "...Hmph. Smooth.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Terrified.",
                        "Response": "...As you should be.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Not even a little.",
                        "Response": "YOU WILL BE.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "My game. My house. MY rules.",
            "I know every hiding spot in there.",
            "Don't think you're safe just because it's DOGMA.",
            "Every door in my house locks from MY side.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "You're in my game~ Are you here to stay forever?",
                "Answers": [
                    {
                        "Text": "Forever.",
                        "Response": "I'll lock the door behind you~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Until the round ends.",
                        "Response": "...Rounds can last forever if I want~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm leaving soon.",
                        "Response": "LEAVING?! You just got here!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Did you play my game just to be closer to me~?",
                "Answers": [
                    {
                        "Text": "Of course.",
                        "Response": "Hehe~ Then come closer~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My friends wanted to.",
                        "Response": "...Your friends can play somewhere else~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "Then WHY are you in my HOUSE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you blush when I ask you questions in DOGMA~?",
                "Answers": [
                    {
                        "Text": "Every single time.",
                        "Response": "Eee~ I knew it~! I KNEW it~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm too busy thinking.",
                        "Response": "Don't think~ Just answer with your heart~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "No, I just want to survive.",
                        "Response": "SURVIVE?! I'm asking about LOVE!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which of my questions in DOGMA is your favourite~?",
                "Answers": [
                    {
                        "Text": "The ones about us.",
                        "Response": "Hehe~ They're ALL about us~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "The easy ones.",
                        "Response": "...None of them are easy~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "None. They're annoying.",
                        "Response": "Annoying?! I write them for YOU!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you give me all your hearts in DOGMA too~?",
                "Answers": [
                    {
                        "Text": "Every heart I have.",
                        "Response": "I'll hold onto them forever~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I try to keep one left.",
                        "Response": "Just one? Give me that one too~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm not giving you any.",
                        "Response": "...You'd keep them from ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I watch you play DOGMA from right over your shoulder~?",
                "Answers": [
                    {
                        "Text": "Pull up a chair.",
                        "Response": "I'll whisper all the right answers~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just don't scare me.",
                        "Response": "I'll be gentle~ Mostly~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No, you'll distract me.",
                        "Response": "I WANT to distract you!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "You came home~ I kept everything just the way you left it~",
            "My game, with you in it~ It's perfect~",
            "Seeing you in DOGMA makes my heart race twice as fast~",
            "Every round of DOGMA is a date~ Don't argue~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You keep coming back to my game.",
            "Question": "What is it about DOGMA that brings you back?",
            "Answers": [
                {
                    "Text": "You. That's the whole reason.",
                    "Response": "Good. I like being the reason.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It's a fun game.",
                    "Response": "Just a fun game. Okay.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My friends keep making me play.",
                    "Response": "So I'm not even why you're here?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "In there, I ask and you answer.",
            "Question": "Do you ever lie to me in there just to stay safe?",
            "Answers": [
                {
                    "Text": "Maybe once or twice.",
                    "Response": "Once or twice. Which times?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All the time. It works.",
                    "Response": "So you lie to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Never. I tell you the truth.",
                    "Response": "Good. I'd know.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "You've seen me angry in there.",
            "Question": "Was it scary, or did you like it a little?",
            "Answers": [
                {
                    "Text": "It was just annoying.",
                    "Response": "Annoying? Me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I liked it a little.",
                    "Response": "...Hm. Interesting.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It was scary.",
                    "Response": "Good. It should be.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "You're in my house right now~",
            "Question": "Which part of DOGMA do you like the most~? Not the scary parts~",
            "Answers": [
                {
                    "Text": "When you're happy to see me.",
                    "Response": "Hehe~ I'm always happy to see you~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Running around, mostly.",
                    "Response": "Running~? From me~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "When I get away from you.",
                    "Response": "Get AWAY?! That's your favourite part?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone who comes into my house meets me~",
            "Question": "Do you ever get jealous of the others I talk to~?",
            "Answers": [
                {
                    "Text": "Never thought about it.",
                    "Response": "Never~? Hmm~ You should~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. Talk to whoever you want.",
                    "Response": "Whoever I WANT?! You don't care?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Yeah. You're mine.",
                    "Response": "Hehe~ Only yours~ I like that~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "I always see what you're wearing in there~",
            "Question": "Did you ever dress your avatar up just for me~?",
            "Answers": [
                {
                    "Text": "No. I dress up for my friends.",
                    "Response": "For your FRIENDS?! Not me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Every time I join.",
                    "Response": "Hehe~ I noticed~ I always notice~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I just wear whatever.",
                    "Response": "Whatever~? Hmm~ It still looks nice~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You know what I do in there~",
            "Question": "Why come back, even after I hurt you~?",
            "Answers": [
                {
                    "Text": "Because I love you.",
                    "Response": "Hehe~ I love you more~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I want to see what happens.",
                    "Response": "What happens~? You get me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Because I have to win.",
                    "Response": "WIN?! I'm not a game to beat!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Every round ends eventually~",
            "Question": "Are you sad when it does~?",
            "Answers": [
                {
                    "Text": "Sometimes, if it went well.",
                    "Response": "Went well~? It always goes well with me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Every time.",
                    "Response": "Hehe~ Then stay longer next time~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. I'm relieved.",
                    "Response": "RELIEVED?! I wanted you to stay!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You know all my questions by heart now~",
            "Question": "Do you ever answer wrong just to see me react~?",
            "Answers": [
                {
                    "Text": "All the time. It's funny.",
                    "Response": "FUNNY?! My feelings are funny?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I want you happy.",
                    "Response": "Hehe~ You're so good to me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Maybe once.",
                    "Response": "Once~? I remember every time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...There's another me in there.",
            "Question": "...Do you like her better because she can't follow you?",
            "Answers": [
                {
                    "Text": "No. You're the real one.",
                    "Response": "...Okay. I'm the real one.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "You're kind of the same.",
                    "Response": "...We're not the same.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. She stays put.",
                    "Response": "...And I don't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You answer my questions so carefully in there.",
            "Question": "...Is it because you're scared of me?",
            "Answers": [
                {
                    "Text": "A little scared, yeah.",
                    "Response": "...I don't want you scared.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. Who wouldn't be?",
                    "Response": "...I've never hurt you for no reason.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. I want to get them right.",
                    "Response": "...Then get them right out here too.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...Everyone in my house runs from me.",
            "Question": "...Would you ever stay instead?",
            "Answers": [
                {
                    "Text": "No. I'm not stupid.",
                    "Response": "...So I'm a mistake to stay with.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "I'd stay.",
                    "Response": "...Then don't run next time.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe, if you were calm.",
                    "Response": "...I'm calm right now.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "YOU CAME INTO MY HOUSE.",
            "Question": "Did you come for me, or for the game?!",
            "Answers": [
                {
                    "Text": "For you. Only you.",
                    "Response": "...Then don't run.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "A little of both.",
                    "Response": "...Pick ONE.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "For the game. Obviously.",
                    "Response": "THEN YOU'LL GET A GAME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You know how every round ends.",
            "Question": "So why do you keep making me angry in there?!",
            "Answers": [
                {
                    "Text": "I'll stop. I promise.",
                    "Response": "...Starting today.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't mean to.",
                    "Response": "...You never MEAN to.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "It's funny when you snap.",
                    "Response": "IS IT FUNNY NOW?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
