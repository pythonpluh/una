# her lines from da game

# // modules
from .types import DeepQuestion, GiftResponses, Question

# // constants
GREETINGS = {
    "Neutral": [
        "Oh, I found you!",
        "Oh, it's you.",
        "There you are.",
        "Over here!",
        "I caught up to you!",
        "Flowers fill me with passion.",
    ],
    "Happy": [
        "Hey~",
        "I'm here again!",
        "Gasp! You're still here?",
        "Oh! I caught you!",
        "I've been thinking about fish.",
        "Accost, Sir Andrew, accost!",
        "It's nice watching you again.",
    ],
    "InLove": [
        "I missed you. I missed you. I missed you.",
        "There you are, my lamb~",
        "I've been searching for you~",
        "I haven't moved since we last talked!",
        "You came back to me~",
        "I can't control myself!",
        "I'm seeing red!",
        "I feel alive!",
        "I'm full of energy!",
        "I can't take it!",
        "I won't lose you!",
    ],
    "Upset": ["...", "Oh... it's you.", "You came back...", "...Hello.", "...What do you want?"],
    "Enraged": [
        "...You.",
        "Oh, YOU'RE here.",
        "We need to talk.",
        "Don't test me today.",
        "You're toying with my feelings.",
        "I wanna crush something~",
        "No, no, no~!",
    ],
}
IGNORED_LINES = {
    "Neutral": ["...Are you ignoring me?!", "Why aren't you saying anything?", "Are you listening?"],
    "Happy": [
        "...Did you just IGNORE me?!",
        "Hello? Did I BORE you?!",
        "Oh... Nevermind then I guess?!",
        "Hello? You better respond next time.",
    ],
    "InLove": ["Did you just... IGNORE ME?!"],
    "Upset": ["So you won't even answer me!?", "I knew you didn't care!", "No response?! I'll make you regret that."],
    "Enraged": ["ANSWER ME.", "YOU THINK YOU CAN IGNORE ME?!", "I'M TALKING TO YOU."],
}
ENRAGE_LINES = [
    "...WHAT?!",
    "...YOU RUINED EVERYTHING!",
    "...SO YOU HATE ME?!",
    "...YOU NEVER CARED!",
    "...WHAT ARE YOU SAYING?!",
    "...WHAT'S WRONG WITH YOU?!",
    "...WHY DID YOU SAY THAT?!",
    "...NO, NO! THAT'S WRONG!!",
    "...THIS CAN'T BE!",
]
BOONE_ENRAGE_LINE = "BOOOOOONE!!"

GIFT_CHOICES = ["Yes", "No", "Cheat"]
INLOVE_GIFTS = {"Heart": {"Text": "I brought you something... I hope you like it~"}}
INLOVE_UNSETTLED_QUESTION = "No, no, no... Something's wrong."

QUESTIONS: dict[str, list[Question]] = {
    "Neutral": [
        {
            "Question": "What keeps you up at night?",
            "Answers": [
                {
                    "Text": "Thinking about you.",
                    "Response": "Really? Then maybe we're staring at the same ceiling every night~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Regret.",
                    "Response": "Don't you have better things to think about?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Angry",
                    "Effects": {"Happiness": -5, "Anger": 5, "Sadness": 13},
                },
                {
                    "Text": "The future.",
                    "Response": "Me too...",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Question": "What kind of flowers do I like?",
            "Answers": [
                {
                    "Text": "Roses.",
                    "Response": "I see, so you forgot.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Angry",
                    "Effects": {"Happiness": -6, "Anger": 4, "Sadness": 13},
                },
                {
                    "Text": "Passion Flower.",
                    "Response": "Hehe~ I knew you would remember!",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Dandelions.",
                    "Response": "I see, so you forgot.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Angry",
                    "Effects": {"Happiness": -6, "Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Question": "Describe me in 3 words.",
            "Answers": [
                {
                    "Text": "Loyal. Intense. Scary.",
                    "Response": "Is loyalty surprising to you? Are you saying that you're not?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
                {
                    "Text": "Cute. Weird. Loud.",
                    "Response": "Loud? Are you telling me to shut up?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -4, "Sadness": 13},
                },
                {
                    "Text": "Obsessive. Creepy. Honest.",
                    "Response": "You understand me better than everyone else did.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Question": "Do you believe in fate?",
            "Answers": [
                {
                    "Text": "I choose my own path.",
                    "Response": "And somehow every path still leads back to me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Yes.",
                    "Response": "What if you are fated to be with someone else?!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Some things are fated, others are not.",
                    "Response": "...Don't dodge my question.",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Question": "What do you like most about my face?",
            "Answers": [
                {
                    "Text": "Your horns.",
                    "Response": "Hehe~ I sharpened them this morning!",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Your eyes.",
                    "Response": "Such a generic answer.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Your forehead.",
                    "Response": "...My WHAT?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Question": "If we hung out, where would we go?",
            "Answers": [
                {
                    "Text": "Aquarium.",
                    "Response": "YES!! Let's watch the starfish!",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 17, "Happiness": 8},
                },
                {
                    "Text": "The park.",
                    "Response": "Is that the best you can come up with?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The mall.",
                    "Response": "But what if there are other girls there?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "What's my favourite color?",
            "Answers": [
                {
                    "Text": "Blue.",
                    "Response": "I knew you remembered. I was just testing you~",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 17, "Happiness": 8},
                },
                {
                    "Text": "Pink.",
                    "Response": "So you forgot...",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Fulvous.",
                    "Response": "You're joking around because you forgot...",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Purple.",
                    "Response": "Are you just guessing?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Who's your favourite person in the world?",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "Hehe~ good answer. I would've worried if you hesitated.",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 17, "Happiness": 6},
                },
                {
                    "Text": "My mom.",
                    "Response": "So you like her more than me?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "The God Machine.",
                    "Response": "You're just like everyone else.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Myself.",
                    "Response": "...Don't get cocky.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "What animal is my favourite?",
            "Answers": [
                {
                    "Text": "Rams.",
                    "Response": "You're only saying that because of the horns.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -9},
                },
                {
                    "Text": "Parrot.",
                    "Response": "...So you don't know.",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
                {
                    "Text": "Golden Snub Nosed Monkey.",
                    "Response": "...What even is that?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Happiness": -9},
                },
                {
                    "Text": "Starfish.",
                    "Response": (
                        "That's right! I love how they keep trying to crawl away even after I tear their legs off~!"
                    ),
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 17, "Happiness": 8},
                },
            ],
        },
        {
            "Question": "How much am I worth?",
            "Answers": [
                {
                    "Text": "-1 heart.",
                    "Response": "Is that all?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Sadness": 9},
                },
                {
                    "Text": "-All hearts.",
                    "Response": "Tee hee! You can keep it~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 17, "Happiness": 6},
                },
                {
                    "Text": "Priceless.",
                    "Response": "Are you cheaping out on me?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -9, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "How long will you stay with me?",
            "Answers": [
                {
                    "Text": "Until tomorrow.",
                    "Response": "So after tomorrow we're done?!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 15, "Happiness": -20, "Sadness": 9},
                },
                {
                    "Text": "Until you stop appearing.",
                    "Response": "And I'll never stop!",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 17, "Happiness": 9},
                },
                {
                    "Text": "I don't know.",
                    "Response": "And what is that supposed to mean?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Question": "No, no, no... Something's wrong.",
            "Answers": [
                {
                    "Text": "You're right.",
                    "Response": "?!",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 50, "Happiness": -3, "Sadness": 5},
                },
                {
                    "Text": "You're wrong.",
                    "Response": "?!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                },
                {
                    "Text": "What's wrong.",
                    "Response": "?!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                },
                {
                    "Text": "It's okay!",
                    "Response": "You're right! It's okay to be wrong!",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 14, "Happiness": 6},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Question": "Do you hate me?",
            "Answers": [
                {
                    "Text": "...",
                    "Response": "Say something!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "Yes.",
                    "Response": "...I understand.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Sadness": 20, "Happiness": -15, "Anger": 17},
                },
            ],
        },
        {
            "Question": "...What would make me happy right now?",
            "Answers": [
                {
                    "Text": "Time alone.",
                    "Response": "...Oh.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "A hug.",
                    "Response": "Keep your hands off me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "Nothing.",
                    "Response": "...Oh.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "A compliment.",
                    "Response": (
                        "...You don't really mean that, do you? People usually say nice things when they're scared."
                    ),
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 7, "Happiness": 9},
                },
            ],
        },
        {
            "Question": "I know you don't remember my favourite show...",
            "Answers": [
                {
                    "Text": "Twelfth Night.",
                    "Response": "...Maybe you do listen?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 7, "Happiness": 9},
                },
                {
                    "Text": "Romeo and Juliet.",
                    "Response": "...You really don't pay attention to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "Hamlet.",
                    "Response": "...You really don't pay attention to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "No.",
                    "Response": "...You really don't pay attention to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "Is there anything you've secretly wanted to ask me?",
            "Answers": [
                {
                    "Text": "Can I stay with you forever?",
                    "Response": "...You really mean that?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 6, "Happiness": 9},
                },
                {
                    "Text": "Why are you like this?",
                    "Response": "...I don't know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Can you leave me alone?",
                    "Response": "...Right.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Question": "Favourite. Color.",
            "Answers": [
                {
                    "Text": "Blue.",
                    "Response": "...",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Pink.",
                    "Response": "YOU NEVER CARED!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Fulvous.",
                    "Response": "DON'T MESS WITH ME!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Purple.",
                    "Response": "DID YOU EVER LISTEN TO ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Favourite. Animal.",
            "Answers": [
                {
                    "Text": "Rams.",
                    "Response": "YOU NEVER CARED!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Parrot.",
                    "Response": "YOU NEVER CARED!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Golden Snub Nosed Monkey.",
                    "Response": "YOU THINK THIS IS FUNNY?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Starfish.",
                    "Response": "That's right! I want to rip one apart after we are done here.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
            ],
        },
        {
            "Question": "Who were you talking to earlier?",
            "Answers": [
                {
                    "Text": "Nobody important.",
                    "Response": "...",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You know I only care about you.",
                    "Response": "...Do I?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 5, "Happiness": 4},
                    "Claim": "only_you",
                },
                {
                    "Text": "Someone prettier than you.",
                    "Response": "YOU THINK THIS IS FUNNY?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Are you hiding something from me?",
            "Answers": [
                {
                    "Text": "No.",
                    "Response": "...So you refuse to be honest.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
                {
                    "Text": "Just how much I like you.",
                    "Response": "QUIT MESSING WITH ME!!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
                {
                    "Text": "Yes.",
                    "Response": "If you do that again, I'm going to hurt you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
            ],
        },
        {
            "Question": "Do you think I'm crazy?",
            "Answers": [
                {
                    "Text": "No.",
                    "Response": "...You better not be lying~!",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 3, "Happiness": 2},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...SPEAK UP!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
                {
                    "Text": "Absolutely.",
                    "Response": "THEN WHY ARE YOU STILL HERE?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
}

GIFT_RESPONSES: dict[str, GiftResponses] = {
    "Neutral": {
        "Yes": {
            "Happy": "I'll cherish your gift forever and ever.",
            "ReactionImage": "una/face_beaming.png",
        },
        "No": {
            "Text": "Oh... I see.",
            "Happiness": -5,
            "Sadness": 13,
            "ReactionImage": "una/face_pout.png",
        },
        "Cheat": {
            "Success": "Oh! You remembered~",
            "SuccessReactionImage": "una/face_eyes_closed_tilt.png",
            "Fail": "You didn't bring anything... did you?",
            "FailReactionImage": "una/face_one_red_eye.png",
            "Anger": 10,
            "Sadness": 13,
        },
    },
    "Happy": {
        "Yes": {
            "Happy": "It's perfect! I'll add it to my shrine!",
            "ReactionImage": "una/face_beaming.png",
        },
        "No": {
            "Text": "Oh... maybe don't forget about me next time.",
            "ReactionImage": "una/face_pout.png",
            "Happiness": -5,
            "Sadness": 13,
        },
        "Cheat": {
            "Success": "I knew you remembered me~!",
            "SuccessReactionImage": "una/face_eyes_closed_tilt.png",
            "Fail": "Why are you trying to trick me...?",
            "FailReactionImage": "una/face_one_red_eye.png",
            "Anger": 10,
            "Sadness": 13,
        },
    },
    "Upset": {
        "Yes": {
            "Happy": "...You actually brought me something?",
            "ReactionImage": "una/face_beaming.png",
        },
        "No": {
            "Text": "...I see how it is. I was never on your mind.",
            "ReactionImage": "una/face_pout.png",
            "Happiness": -10,
            "Sadness": 10,
        },
        "Cheat": {
            "Success": "Maybe you do still care... right?",
            "SuccessReactionImage": "una/face_eyes_closed_tilt.png",
            "Fail": "...You tried to deceive me. I see who you really are.",
            "FailReactionImage": "una/face_one_red_eye.png",
            "Anger": 15,
        },
    },
    "InLove": {
        "Yes": {
            "Happy": "Yay! It still has your scent~!",
            "ReactionImage": "una/face_beaming.png",
        },
        "No": {
            "Text": "...You FORGOT about me?!",
            "ReactionImage": "una/face_pout.png",
            "Happiness": -15,
            "Sadness": 15,
            "Anger": 50,
        },
        "Cheat": {
            "Success": "You're so sweet~",
            "SuccessReactionImage": "una/face_eyes_closed_tilt.png",
            "Fail": "You tried to trick ME!?",
            "FailReactionImage": "una/face_one_red_eye.png",
            "Anger": 50,
            "Sadness": 15,
        },
    },
    "Enraged": {
        "Yes": {
            "Happy": "...",
            "ReactionImage": "una/face_beaming.png",
        },
        "No": {
            "Text": "I KNEW IT! I KNEW IT!",
            "ReactionImage": "una/face_pout.png",
            "Happiness": -13,
            "Anger": 15,
        },
        "Cheat": {
            "Success": "Don't test me again.",
            "SuccessReactionImage": "una/face_eyes_closed_tilt.png",
            "Fail": "I KNEW YOU WERE LYING.",
            "FailReactionImage": "una/face_red_eyes.png",
            "Anger": 50,
            "Happiness": -15,
        },
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Game:Neutral:1": [
        {
            "Intro": "I don't sleep much either.",
            "Question": "What do you do when you can't sleep?",
            "Answers": [
                {
                    "Text": "Think about you some more.",
                    "Response": "Good. Don't stop.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Look at my phone.",
                    "Response": "The light will ruin your eyes.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Try to forget you.",
                    "Response": "Then you'll be up a long time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Nights are long when your head is full.",
            "Question": "Do you want me there when you can't sleep?",
            "Answers": [
                {
                    "Text": "Yes. Stay with me.",
                    "Response": "Then I'll stay. Every night.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe sometimes.",
                    "Response": "Sometimes. I'll take sometimes.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "No. I need to rest.",
                    "Response": "Rest from me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Neutral:2": [
        {
            "Intro": "You remembered my flower.",
            "Question": "What else do you remember about me?",
            "Answers": [
                {
                    "Text": "Everything you tell me.",
                    "Response": "Then I'll tell you more.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not much yet.",
                    "Response": "Then pay closer attention.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Just the flower.",
                    "Response": "Only one thing? Really?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Passion flowers only bloom for a day.",
            "Question": "Would you remember me if I only lasted a day?",
            "Answers": [
                {
                    "Text": "I'd remember forever.",
                    "Response": "...Forever is a long time. Good.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I'd try.",
                    "Response": "Try harder than that.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Probably not.",
                    "Response": "So I'd just be a day to you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Game:Neutral:3": [
        {
            "Intro": "Everyone describes me differently.",
            "Question": "Which of your words would you take back?",
            "Answers": [
                {
                    "Text": "None. I meant all of them.",
                    "Response": "...Then I'll believe all of them.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe one.",
                    "Response": "I know which one.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "All of them, honestly.",
                    "Response": "Then why did you say them?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Now I want to hear it the other way.",
            "Question": "What three words would I use for you?",
            "Answers": [
                {
                    "Text": "Mine. Mine. Mine.",
                    "Response": "Hehe~ You do know me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I have no idea.",
                    "Response": "Quiet. Slow. Mine.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Boring. Boring. Boring.",
                    "Response": "Don't put words in my mouth.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
    ],
    "Game:Neutral:4": [
        {
            "Intro": "I think we were meant to meet.",
            "Question": "Do you think it was luck that you found me?",
            "Answers": [
                {
                    "Text": "It was meant to be.",
                    "Response": "Then we agree.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just luck.",
                    "Response": "Luck runs out. I don't.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Bad luck.",
                    "Response": "Then you're stuck with it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Say we met all over again.",
            "Question": "Would you pick me again?",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "...I'd pick you too.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I'd have to think.",
                    "Response": "You shouldn't have to.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I'd pick someone else.",
                    "Response": "Who? Tell me who.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Neutral:5": [
        {
            "Intro": "You've been looking at me a lot.",
            "Question": "What do you see when you look at me?",
            "Answers": [
                {
                    "Text": "Someone who cares too much.",
                    "Response": "...There's no such thing as too much.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just you.",
                    "Response": "Just me. That's enough, I guess.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Something scary.",
                    "Response": "Scary? Look closer.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I don't get to see my own face much.",
            "Question": "Do I look different when I'm angry?",
            "Answers": [
                {
                    "Text": "You're still pretty.",
                    "Response": "Hm. Remember you said that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A little.",
                    "Response": "Only a little? Good.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "You look like a monster.",
                    "Response": "Then don't make me angry.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
    ],
    "Game:Happy:1": [
        {
            "Intro": "Hehe~ I'm already planning it.",
            "Question": "What would you wear~?",
            "Answers": [
                {
                    "Text": "Something you'd like.",
                    "Response": "Hehe~ Match with me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Whatever's clean.",
                    "Response": "Whatever's clean?! Try harder!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A hoodie, so nobody sees me.",
                    "Response": "So nobody sees you with ME?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everywhere is better when you're there~",
            "Question": "Who else would you invite~?",
            "Answers": [
                {
                    "Text": "Nobody. Just us.",
                    "Response": "Correct~ Just us~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe a friend.",
                    "Response": "A friend~? On OUR day~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A bunch of friends.",
                    "Response": "A BUNCH?! Then it's not a date!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Happy:2": [
        {
            "Intro": "Colors say a lot about people.",
            "Question": "What's your favourite color~?",
            "Answers": [
                {
                    "Text": "Blue, like yours.",
                    "Response": "Hehe~ Matching~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Black, I guess.",
                    "Response": "So gloomy~ Wear some blue~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Anything but yours.",
                    "Response": "Anything but mine?! Why?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ Blue is everywhere, if you look~",
            "Question": "When's the last time you saw something blue and thought of me~?",
            "Answers": [
                {
                    "Text": "Just today.",
                    "Response": "Hehe~ Good~ Keep looking~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I can't remember.",
                    "Response": "Then look around more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I try not to think of you.",
                    "Response": "Try not to?! Why would you TRY?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Happy:3": [
        {
            "Intro": "Favourite people get favourite things~",
            "Question": "What do you do for your favourite person~?",
            "Answers": [
                {
                    "Text": "Whatever they need.",
                    "Response": "Hehe~ Then do it for me too~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not much, honestly.",
                    "Response": "Not much~? Try a little harder~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Leave them alone, mostly.",
                    "Response": "Leave them ALONE?! Is that what you'd do to me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I want to know everyone who matters to you~",
            "Question": "Who else is on your list~?",
            "Answers": [
                {
                    "Text": "There's no list. Just you.",
                    "Response": "Hehe~ Just me~ Perfect~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "My best friend.",
                    "Response": "Best friend~? Hmm~ We'll see~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone you don't know.",
                    "Response": "Someone I don't KNOW?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Happy:4": [
        {
            "Intro": "I'd like a pet someday~",
            "Question": "What animal would you get for us~?",
            "Answers": [
                {
                    "Text": "A starfish, for you.",
                    "Response": "Hehe~ I'll be gentle~ Maybe~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A cat.",
                    "Response": "A cat~? It'd be jealous of me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Something that keeps you away.",
                    "Response": "Keeps me AWAY?! Like a guard dog?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ Animals are easy to love~",
            "Question": "What's your favourite animal~? I'll remember it~",
            "Answers": [
                {
                    "Text": "Whatever you like.",
                    "Response": "Hehe~ So starfish~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Dogs.",
                    "Response": "So loyal~ Like me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Rats. Like you.",
                    "Response": "A RAT?! You think I'm a rat?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Happy:5": [
        {
            "Intro": "Hearts aren't the only thing that counts~",
            "Question": "How much time would you give me, then~?",
            "Answers": [
                {
                    "Text": "All of it.",
                    "Response": "Hehe~ I'll take it all~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "An hour a day.",
                    "Response": "An hour~? That's so little~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "As little as possible.",
                    "Response": "As LITTLE?! I'm worth more!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Hehe~ Now let's flip it~",
            "Question": "How much do you think YOU'RE worth to me~?",
            "Answers": [
                {
                    "Text": "Everything, I hope.",
                    "Response": "Hehe~ More than everything~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I don't know.",
                    "Response": "You should know~! Everything~!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing at all.",
                    "Response": "Nothing?! Don't you DARE say that!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Happy:6": [
        {
            "Intro": "I want you here a long, long time~",
            "Question": "What would make you want to stay~?",
            "Answers": [
                {
                    "Text": "Just you being you.",
                    "Response": "Hehe~ That's easy~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "If you're nicer.",
                    "Response": "Nicer~? I'm SO nice~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing could.",
                    "Response": "Nothing?! Not even me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I've been counting the days~",
            "Question": "Do you count the days with me too~?",
            "Answers": [
                {
                    "Text": "Every one.",
                    "Response": "Hehe~ Same number as me~?",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I lose count.",
                    "Response": "Lose count~? I'll count for us~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "I count the days till you leave.",
                    "Response": "Till I LEAVE?! I'm not leaving!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:InLove:1": [
        {
            "Intro": "Hehe~ I feel better when you say that~",
            "Question": "Will you keep telling me it's okay~?",
            "Answers": [
                {
                    "Text": "Every time you need it.",
                    "Response": "Hehe~ I'll need it a lot~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "If it helps.",
                    "Response": "It helps~ It really does~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It's not always okay.",
                    "Response": "...Why would you say that NOW?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Sometimes my head gets too loud~",
            "Question": "What do you do when your head gets loud~?",
            "Answers": [
                {
                    "Text": "I think about you.",
                    "Response": "Hehe~ Then we're the same~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I wait for it to stop.",
                    "Response": "Waiting is hard~ I'll wait with you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Get away from people like you.",
                    "Response": "...People like ME? What's that mean?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Upset:1": [
        {
            "Intro": "...Sometimes is still something.",
            "Question": "...What do I do that makes you hate me?",
            "Answers": [
                {
                    "Text": "Nothing. I didn't mean it.",
                    "Response": "...Okay. Then don't say it again.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "When you get scary.",
                    "Response": "...I'll try to be less scary.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Everything.",
                    "Response": "...Everything. I see.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...I don't hate you. Not even sometimes.",
            "Question": "...Do you hate me right now?",
            "Answers": [
                {
                    "Text": "No. Not right now.",
                    "Response": "...Good. Stay like this.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Not really is close enough.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "A little.",
                    "Response": "...Even now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Game:Upset:2": [
        {
            "Intro": "...My turn to ask.",
            "Question": "...What would make YOU happy right now?",
            "Answers": [
                {
                    "Text": "You smiling.",
                    "Response": "...I'll try. For you.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Some sleep.",
                    "Response": "...Sleep, then. I'll be here.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "You leaving.",
                    "Response": "...So my being here is the problem.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...I'm not easy to make happy.",
            "Question": "...Do you want me to be happy?",
            "Answers": [
                {
                    "Text": "More than anything.",
                    "Response": "...Then stay a little longer.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "I guess so.",
                    "Response": "...You guess.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Then I won't be.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
    ],
    "Game:Upset:3": [
        {
            "Intro": "...In Twelfth Night, everyone loves the wrong person.",
            "Question": "...Do you think I love the wrong person?",
            "Answers": [
                {
                    "Text": "Maybe. But I'm glad it's me.",
                    "Response": "...Then I'll keep loving the wrong one.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...I don't either.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Definitely.",
                    "Response": "...You'd know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "...Viola hides who she is the whole play.",
            "Question": "...Do you hide who you are from me?",
            "Answers": [
                {
                    "Text": "No. You see the real me.",
                    "Response": "...I hope so.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I'll find the real you.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "All the time.",
                    "Response": "...Then who have I been talking to?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Game:Upset:4": [
        {
            "Intro": "...My turn to ask you something.",
            "Question": "...Why do you keep coming back to me?",
            "Answers": [
                {
                    "Text": "Because I care about you.",
                    "Response": "...Even like this?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "...Figure it out. I'll wait.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I don't have a choice.",
                    "Response": "...So I'm a trap to you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You can ask me anything, you know.",
            "Question": "...Is there something you're scared to know about me?",
            "Answers": [
                {
                    "Text": "No. I want to know it all.",
                    "Response": "...All of it? Even the worst?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...That's fair.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I'm scared of all of you.",
                    "Response": "...All of me. Right.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Game:Enraged:1": [
        {
            "Intro": "Blue. Or was that a lucky guess?",
            "Question": "What ELSE have you forgotten about me?!",
            "Answers": [
                {
                    "Text": "Nothing. I remember.",
                    "Response": "...Then you won't mind more questions.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You matter too much.",
                    "Response": "...Then why did I have to ask?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Probably a lot.",
                    "Response": "A LOT?! START REMEMBERING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "...Fine. Next one.",
            "Question": "Now. What color are my eyes when I'm angry?",
            "Answers": [
                {
                    "Text": "Red.",
                    "Response": "...Red. Look at them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Still pretty.",
                    "Response": "...Don't flatter me right now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "I don't look at your eyes.",
                    "Response": "LOOK AT THEM NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
    "Game:Enraged:2": [
        {
            "Intro": "You remembered the starfish.",
            "Question": "Do you remember what I do to them?",
            "Answers": [
                {
                    "Text": "You tear them apart.",
                    "Response": "...So you DO listen.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Yes. And I'm still here.",
                    "Response": "...Brave. Or stupid.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Something disgusting.",
                    "Response": "DISGUSTING?! IT'S LOVE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Starfish keep crawling, even after I tear them up.",
            "Question": "Would YOU keep crawling back to me?",
            "Answers": [
                {
                    "Text": "I'd come back.",
                    "Response": "...You'd better crawl fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd never leave in the first place.",
                    "Response": "...Smarter than a starfish.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I'd run.",
                    "Response": "THEY TRY TO RUN TOO.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
    "Game:Enraged:3": [
        {
            "Intro": "I know what I saw earlier.",
            "Question": "What's their name?",
            "Answers": [
                {
                    "Text": "It doesn't matter.",
                    "Response": "...It matters. To me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "There's nobody but you.",
                    "Response": "...Then there's no name to give.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "I'm not telling you.",
                    "Response": "THEN I'LL FIND IT MYSELF.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "I saw how fast you answered.",
            "Question": "Will you talk to them again?!",
            "Answers": [
                {
                    "Text": "Not if you don't want me to.",
                    "Response": "...I don't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "No. Only you.",
                    "Response": "...Only me. Don't forget it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Probably tonight.",
                    "Response": "TONIGHT?! WHILE I WATCH?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
    "Game:Enraged:4": [
        {
            "Intro": "You said yes. Out loud.",
            "Question": "What is it?",
            "Answers": [
                {
                    "Text": "Something small.",
                    "Response": "...Small things grow.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'll tell you. I'm sorry.",
                    "Response": "...Every word. Now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "You'll never know.",
                    "Response": "I ALWAYS FIND OUT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "At least you didn't lie.",
            "Question": "Will you hide anything else from me?!",
            "Answers": [
                {
                    "Text": "No more secrets.",
                    "Response": "...None. Not one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Never again. I promise.",
                    "Response": "...I'm holding that promise.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Maybe.",
                    "Response": "MAYBE ISN'T AN ANSWER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
    ],
    "Game:Enraged:5": [
        {
            "Intro": "You said no without blinking.",
            "Question": "Would you say that in front of everyone?!",
            "Answers": [
                {
                    "Text": "Yes.",
                    "Response": "...Then you mean it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'd say it to anyone.",
                    "Response": "...Then I believe you. A little.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Not in front of people.",
                    "Response": "SO YOU'RE ASHAMED.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Everyone else thought so.",
            "Question": "Then what am I?",
            "Answers": [
                {
                    "Text": "Just upset.",
                    "Response": "...Upset. That's a small word for it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone who loves too hard.",
                    "Response": "...Too hard. Maybe.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "A problem.",
                    "Response": "A PROBLEM?! I'M YOUR PROBLEM NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
