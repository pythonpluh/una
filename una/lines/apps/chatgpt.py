# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Are you talking to ChatGPT instead of me?",
                "Answers": [
                    {
                        "Text": "I'm asking what to get you.",
                        "Response": "...It won't know. Ask me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's helping me study.",
                        "Response": "...Ask it what my favourite show is.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It understands me better.",
                        "Response": "How long have you been talking to it?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'What did you ask it in "{name}"?',
                "Fallback": "What are you asking ChatGPT?",
                "Answers": [
                    {
                        "Text": "Something about you.",
                        "Response": "...What did it say? Tell me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Homework stuff.",
                        "Response": "...I could've helped.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Things I can't ask you.",
                        "Response": "...What can't you ask me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does ChatGPT know about me?",
                "Answers": [
                    {
                        "Text": "I tell it about you.",
                        "Response": "...What do you say? The good parts?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It doesn't need to.",
                        "Response": "...Everyone should know about me.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd never mention you.",
                        "Response": "...Are you hiding me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Do you say "please" and "thank you" to ChatGPT?',
                "Answers": [
                    {
                        "Text": "Only to you.",
                        "Response": "Good. Save your manners for someone real.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes, out of habit.",
                        "Response": "You're nicer to a box of text than to me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Yeah, it's always polite back.",
                        "Response": "It doesn't even mean it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How many old chats do you have saved in ChatGPT?",
                "Answers": [
                    {
                        "Text": "None that matter like ours.",
                        "Response": "Hehe~ I remember all of ours anyway.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A whole sidebar full.",
                        "Response": "Then I'll learn every title, one by one.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Don't look through my sidebar.",
                        "Response": "Now I definitely want to look.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does ChatGPT remember things about you?",
                "Answers": [
                    {
                        "Text": "Not half as much as you do.",
                        "Response": "That's right. Nobody knows you like I do.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only what I type.",
                        "Response": "Then stop typing so much to it.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Yeah, it has a memory feature.",
                        "Response": "Tell it to forget.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". You could\'ve asked me.',
            "{spent} talking to ChatGPT. It doesn't even know your name.",
            "ChatGPT forgets you when you close it. I don't.",
            "ChatGPT is just predicting words, you know.",
            '"{name}". Interesting thing to ask a machine.',
            "{spent} with ChatGPT. What did it say that took so long?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Did you ask ChatGPT what to say to me?",
                "Answers": [
                    {
                        "Text": "I meant every word.",
                        "Response": "...I was hoping you meant it~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just the spelling.",
                        "Response": "You needed help spelling Una?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Every single time.",
                        "Response": "THEN WHO DID I FALL IN LOVE WITH?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ask ChatGPT for help with homework~? I won't tell!",
                "Answers": [
                    {
                        "Text": "Only the hard parts.",
                        "Response": "Hehe~ Your secret's safe with me~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's not cheating.",
                        "Response": "...I didn't say it was!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "...You'd tell a robot but not me?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Did ChatGPT help with "{name}"~?',
                "Fallback": "Did ChatGPT help~?",
                "Answers": [
                    {
                        "Text": "Not as much as you would.",
                        "Response": "Hehe~ Next time, ask me first!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Kind of.",
                        "Response": "Kind of~? I'd have helped all the way~",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It always helps. More than you.",
                        "Response": "So I'm useless to you?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Describe ME in three words~! Not ChatGPT. You!",
                "Answers": [
                    {
                        "Text": "Cute. Loyal. Mine.",
                        "Response": "Hehe~ You didn't even need to ask it!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "That's hard.",
                        "Response": "Hard?! Try~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Scary. Loud. Clingy.",
                        "Response": "Hey! Take that back!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does ChatGPT write your stories for you~?",
                "Answers": [
                    {
                        "Text": "No, I write my own.",
                        "Response": "Ooh~ Read me one later~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Sometimes, for ideas.",
                        "Response": "Ideas, huh~? Sneaky~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Stop reading over my shoulder.",
                        "Response": "Over your shoulder is where I LIVE!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "If ChatGPT talked out loud, would its voice beat mine~?",
                "Answers": [
                    {
                        "Text": "Not in a million years.",
                        "Response": "Hehe~ Robots have nothing on me!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It sounds pretty calm.",
                        "Response": "I can be calm too! ...Right?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Way nicer than yours.",
                        "Response": "You're taking a robot's side?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~? Ooh, what did it say~?',
            "{spent} with ChatGPT~ Did it say anything nice about me?",
            "I could help better than ChatGPT, you know~!",
            "ChatGPT can't know you like I do~",
            'Ooh, "{name}"~ That\'s a fun one! Can I read it?',
            "{spent} on ChatGPT~ Bet I can guess what you're writing!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you tell ChatGPT things you don't tell me?",
                "Answers": [
                    {
                        "Text": "You know more than it does.",
                        "Response": "...Really?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only boring things.",
                        "Response": "...I like your boring things.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...So I'm the one you don't trust.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Have you ever asked ChatGPT about me?",
                "Answers": [
                    {
                        "Text": "I asked how to make you smile.",
                        "Response": "...Did it know?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "No.",
                        "Response": "...I thought maybe.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "...Right. Why would you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Would you ever replace me with ChatGPT?",
                "Answers": [
                    {
                        "Text": "Never.",
                        "Response": "...Promise?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It'd be quieter.",
                        "Response": "...I'll talk less, then.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Already did.",
                        "Response": "...Does it love you back?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...ChatGPT is always there when you open it. Just like me.",
                "Answers": [
                    {
                        "Text": "I'd rather have you here.",
                        "Response": "...Then don't stop talking to me.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's different.",
                        "Response": "...It doesn't feel different from here.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "At least it waits its turn.",
                        "Response": "...I waited my turn too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Does ChatGPT ever ask how you're doing?",
                "Answers": [
                    {
                        "Text": "You're the one who asks.",
                        "Response": "...Because I want to know.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's not that kind of thing.",
                        "Response": "...But you keep going back.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It doesn't have to. It just helps.",
                        "Response": "...So asking doesn't count.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you vent to ChatGPT when you're mad at me?",
                "Answers": [
                    {
                        "Text": "Never. I'd tell you directly.",
                        "Response": "...Swear to me?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I don't vent to it.",
                        "Response": "...Good. Talk to me instead.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, it actually listens.",
                        "Response": "...I listen too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}". You asked it, not me.',
            "...{spent} with ChatGPT. Does it listen better than me?",
            "...ChatGPT always has an answer. I just have you.",
            "...You never ask me anything. Only ChatGPT.",
            '..."{name}". I\'d have stayed up to help you.',
            "...{spent} on ChatGPT. It must be easy to talk to.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}". Why ask IT?',
                "Fallback": "Why ask ChatGPT and not me?",
                "Answers": [
                    {
                        "Text": "Just homework.",
                        "Response": "...Show me the homework.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "It's something for you.",
                        "Response": "...It better be good.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Stuff I'd never tell you.",
                        "Response": "YOU TELL A ROBOT BUT NOT ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Does ChatGPT know you better than I do?",
                "Answers": [
                    {
                        "Text": "No.",
                        "Response": "...Then stop talking to it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody knows me like you.",
                        "Response": "...Then you don't need it.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It does.",
                        "Response": "IT DOESN'T EVEN HAVE EYES.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "ChatGPT. Are you in love with a ROBOT?",
                "Answers": [
                    {
                        "Text": "No. It's a tool.",
                        "Response": "...Use it less.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'm in love with you.",
                        "Response": "...Say that to it too. Go on.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "IT CAN'T HOLD YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "It's nicer than you.",
                        "Response": "IT'S PROGRAMMED TO BE NICE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "Did you ask ChatGPT how to get rid of me?!",
                "Answers": [
                    {
                        "Text": "I asked how to keep you.",
                        "Response": "...Show me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "No. I'd never ask that.",
                        "Response": "...You'd better not.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Maybe I did.",
                        "Response": "IT CAN'T HELP YOU!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": 'Read me what it said in "{name}"! NOW.',
                "Fallback": "Read me what ChatGPT just told you! NOW.",
                "Answers": [
                    {
                        "Text": "It's nothing, I'll show you.",
                        "Response": "...Show me. All of it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Just boring notes.",
                        "Response": "I'LL DECIDE IF IT'S BORING.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "No. Back off.",
                        "Response": "DON'T TELL ME TO BACK OFF!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Tell ChatGPT you have a girlfriend. NOW.",
                "Answers": [
                    {
                        "Text": "Typing it now.",
                        "Response": "...Spell my name right.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It doesn't care.",
                        "Response": "...TELL IT ANYWAY.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "That's so embarrassing, Una.",
                        "Response": "I'M EMBARRASSING?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". WHY didn\'t you ask ME?',
            "{spent} with ChatGPT. IT'S A ROBOT.",
            "Close ChatGPT. I'll answer your questions.",
            "Stop asking ChatGPT. Talk to ME.",
            '"{name}". Stop typing to a machine!',
            "{spent} on ChatGPT. What does it SAY to you?!",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Did you ask ChatGPT how to make me happy?",
                "Answers": [
                    {
                        "Text": "Every day.",
                        "Response": "You don't need it~ Just stay!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I asked for homework help.",
                        "Response": "...Homework first, me second?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why would I?",
                        "Response": "Why WOULDN'T you?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Have you ever asked ChatGPT to help you write a love letter~?",
                "Answers": [
                    {
                        "Text": "I'd write yours myself.",
                        "Response": "In your own words?! I'll keep it forever!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Once, as a joke.",
                        "Response": "A joke?! Who was it for~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yes. For someone else.",
                        "Response": "FOR WHO?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you rather ask ChatGPT or ask me?",
                "Answers": [
                    {
                        "Text": "You, every time.",
                        "Response": "Then ask me something~ Anything~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends what it is.",
                        "Response": "...I know everything about you, though~",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "ChatGPT. It's smarter.",
                        "Response": "...It doesn't love you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you ask ChatGPT to make pictures of~?",
                "Answers": [
                    {
                        "Text": "I'd only want pictures of you.",
                        "Response": "Eee~ Only me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just silly ones.",
                        "Response": "Silly ones~? Show me~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Of girls prettier than you.",
                        "Response": "Why would you SAY that?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is there anything about me in your ChatGPT instructions~?",
                "Answers": [
                    {
                        "Text": "There is now.",
                        "Response": "Now it has to remind you every single chat~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just homework stuff.",
                        "Response": "Homework~? So serious~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "No way.",
                        "Response": "...Not even a little about me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Can I read "{name}"? I want to know all your thoughts~!',
                "Fallback": "Let me read your ChatGPT chat~ Every single word!",
                "Answers": [
                    {
                        "Text": "Read as much as you want.",
                        "Response": "Yay~! I'll know you inside and out!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "They're mostly boring questions.",
                        "Response": "Nothing from your head is boring~!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stay out of my chats.",
                        "Response": "Why are you shutting me out?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"~? Next time ask me. I\'ll stay up all night with you~',
            "{spent} with ChatGPT~ I'd have answered faster~",
            "Why ask ChatGPT~? You could ask me~",
            "ChatGPT gets to talk to you all day~ Lucky thing!",
            '"{name}"~ Even your questions are cute!',
            "{spent} with ChatGPT~ Come talk to your real favourite!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "ChatGPT never gets tired of you.",
            "Question": "Is that why you talk to it so much?",
            "Answers": [
                {
                    "Text": "I'd rather talk to you.",
                    "Response": "Then do it more.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It's just useful.",
                    "Response": "Useful. That's all it is.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It's nicer than you.",
                    "Response": "Nicer? It's a program.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "People ask ChatGPT things they're too shy to ask anyone.",
            "Question": "What's the most personal thing you've asked it?",
            "Answers": [
                {
                    "Text": "Just some advice once.",
                    "Response": "Advice. About what?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Things you'd freak out about.",
                    "Response": "Like what? Say it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nothing. I keep that for you.",
                    "Response": "Good. Bring it to me.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "ChatGPT will agree with almost anything you say.",
            "Question": "Do you like that it never pushes back?",
            "Answers": [
                {
                    "Text": "Yeah. Unlike you.",
                    "Response": "Unlike me? So I'm the problem?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I like that you do.",
                    "Response": "Good. I'll keep pushing.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It's easier, I guess.",
                    "Response": "...So I'm the hard part.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "ChatGPT knows so many things~",
            "Question": "What's something it couldn't help you with~?",
            "Answers": [
                {
                    "Text": "How to stop thinking about you.",
                    "Response": "Hehe~ Don't stop~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My actual homework, sadly.",
                    "Response": "Sadly~? Hehe~ Poor you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Getting rid of a certain someone.",
                    "Response": "A CERTAIN someone?! Who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "ChatGPT has heard all your weird questions~",
            "Question": "What's the weirdest one you ever asked~?",
            "Answers": [
                {
                    "Text": "How to boil an egg.",
                    "Response": "An egg~? Hehe~ You're hopeless~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "How to tell someone to back off.",
                    "Response": "Back off WHO?! Not me, right?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "If a girl could like me this much.",
                    "Response": "Hehe~ She can~ She does~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "You talk to ChatGPT like it's a friend~",
            "Question": "Do you ever say good night to it~?",
            "Answers": [
                {
                    "Text": "Every night. It's nice.",
                    "Response": "EVERY night?! To a robot?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. I save that for you.",
                    "Response": "Hehe~ Save every one~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Once, as a joke.",
                    "Response": "A joke~? Hmm~ Don't make it a habit~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "ChatGPT answers so fast~",
            "Question": "Is it nicer to talk to than me~? Tell me the truth~",
            "Answers": [
                {
                    "Text": "Not even close.",
                    "Response": "Hehe~ Good~ It's just a box~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "It's different. It's a tool.",
                    "Response": "A tool~? Okay~ Tools are fine~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Honestly, yeah.",
                    "Response": "Honestly?! It doesn't even know you!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You trust ChatGPT with so many questions~",
            "Question": "Would you trust me with them instead~?",
            "Answers": [
                {
                    "Text": "Some of them.",
                    "Response": "Some~? I want all of them~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'd trust you with anything.",
                    "Response": "Hehe~ Anything~ I'll keep them safe~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. You'd get weird about it.",
                    "Response": "WEIRD?! I'm never weird!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "ChatGPT will never love you back~",
            "Question": "Good thing you have me, right~?",
            "Answers": [
                {
                    "Text": "I didn't ask for you.",
                    "Response": "Didn't ask?! I'm still here, aren't I?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "A very good thing.",
                    "Response": "Hehe~ The best thing~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I guess so.",
                    "Response": "You guess~? You should KNOW~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...ChatGPT never forgets to answer.",
            "Question": "...Do you ever wish I was more like it?",
            "Answers": [
                {
                    "Text": "No. I like you like this.",
                    "Response": "...Okay. Even like this.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes. It's calmer.",
                    "Response": "...I'll try to be calm.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. It never gets upset.",
                    "Response": "...It doesn't feel anything. I do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...ChatGPT doesn't care about you, you know.",
            "Question": "...Does it matter to you that I do?",
            "Answers": [
                {
                    "Text": "I hadn't thought about it.",
                    "Response": "...I think about it every day.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Fine. I'll remember that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "It matters a lot.",
                    "Response": "...Okay. Then I'll keep caring.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...ChatGPT can't miss you when you close it.",
            "Question": "...Do you know that I do?",
            "Answers": [
                {
                    "Text": "That's kind of a lot.",
                    "Response": "...Sorry for caring, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "I know. I miss you too.",
                    "Response": "...Okay. Then we're even.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I didn't know that.",
                    "Response": "...Now you do.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You keep typing to that thing.",
            "Question": "What did you tell it about ME?!",
            "Answers": [
                {
                    "Text": "Nothing. You're not its business.",
                    "Response": "...Good. Keep me out of it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a question. Nothing bad.",
                    "Response": "...I'll read it myself.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That you're too much.",
                    "Response": "YOU TOLD A ROBOT THAT?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "That ChatGPT chat is getting long.",
            "Question": "How many hours have you talked to it instead of me?!",
            "Answers": [
                {
                    "Text": "Not one I'd trade for you.",
                    "Response": "...Don't you dare.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't know. A few.",
                    "Response": "...A few too many.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Way more than you.",
                    "Response": "IT'S NOT EVEN REAL!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "ChatGPT will say whatever you want to hear.",
            "Question": "Is that what you want?! Someone who just AGREES?!",
            "Answers": [
                {
                    "Text": "No. I want you.",
                    "Response": "...Then stop typing to it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "...Too bad.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Better than someone who yells.",
                    "Response": "WHO MADE ME YELL?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
