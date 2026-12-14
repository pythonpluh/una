# // modules
from .types import DeepQuestion, Question

# // constants (2k lines oooo my days)
QUESTIONS: dict[str, list[Question]] = {
    "Neutral": [
        {
            "Question": "How was your day before I showed up?",
            "Answers": [
                {
                    "Text": "Same as usual.",
                    "Response": "You never tell me any details.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Boring until now.",
                    "Response": "Good. I like being the best part.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Better before you arrived.",
                    "Response": "Is that supposed to be funny?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "If someone asked about me, what would you say?",
            "Answers": [
                {
                    "Text": "That you're mine.",
                    "Response": "Say it louder so they hear.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I wouldn't bring you up.",
                    "Response": "Are you ashamed of me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "That you're a friend.",
                    "Response": "Just a friend? Really?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
            ],
        },
        {
            "Question": "Would you ever hide a secret from me?",
            "Answers": [
                {
                    "Text": "Plenty of them.",
                    "Response": "I'll find out anyway.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
                {
                    "Text": "Everyone has a few secrets.",
                    "Response": "Not with me, you don't.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Never. You can know everything.",
                    "Response": "That's how it should be.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Question": "Do you ever dream about me?",
            "Answers": [
                {
                    "Text": "More often than I admit.",
                    "Response": "Tell me what I did in them.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I don't remember my dreams.",
                    "Response": "Try harder tonight.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Only nightmares.",
                    "Response": "Watch what you say to me.",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "If I asked you to drop everything for me, would you?",
            "Answers": [
                {
                    "Text": "Depends on what I'm doing.",
                    "Response": "So something else comes first.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -4, "Sadness": 13},
                },
                {
                    "Text": "No way.",
                    "Response": "At least you didn't lie to my face.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Without thinking twice.",
                    "Response": "I'm holding you to that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Question": "What kind of gift would you pick out for me?",
            "Answers": [
                {
                    "Text": "Something only you would get.",
                    "Response": "Good. Nobody else gets one.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Whatever you ask for.",
                    "Response": "You couldn't pick one yourself?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I wouldn't buy you anything.",
                    "Response": "Cold. I'll remember that.",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        },
        {
            "Question": "Who's the last person you smiled at today?",
            "Answers": [
                {
                    "Text": "None of your business.",
                    "Response": "Everything about you is my business.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "You, right now.",
                    "Response": "Keep smiling, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just someone I ran into.",
                    "Response": "And who was that?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
            ],
        },
        {
            "Question": "Where do you see us a year from now?",
            "Answers": [
                {
                    "Text": "I don't plan that far ahead.",
                    "Response": "Then let me plan it for us.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Right here, still together.",
                    "Response": "Good. Nowhere else to be.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Far apart.",
                    "Response": "Good luck with that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Question": "If we went on a trip, where would we run off to~?",
            "Answers": [
                {
                    "Text": "The beach, maybe.",
                    "Response": "Too many other people there!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Somewhere nobody can find us.",
                    "Response": "Ooh, just the two of us! I'll pack!",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'd rather go alone.",
                    "Response": "Alone?! Leaving me behind?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Quick! Say something nice about me~",
            "Answers": [
                {
                    "Text": "You're the cutest person I know.",
                    "Response": "Hehe~ Say another one!",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I can't think of anything.",
                    "Response": "Not even ONE thing?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "You're very persistent.",
                    "Response": "That's not a compliment!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "If I gave you a matching bracelet, would you wear it?",
            "Answers": [
                {
                    "Text": "No, that's weird.",
                    "Response": "Weird?! I was being sweet!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
                {
                    "Text": "Maybe around the house.",
                    "Response": "Why not outside too?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "I'd never take it off.",
                    "Response": "Yay! Then everyone will know you're taken~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Question": "Do you think about me when you're eating lunch~?",
            "Answers": [
                {
                    "Text": "Yeah, I wonder what you'd order.",
                    "Response": "Aww, save me a bite next time~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Usually I just eat.",
                    "Response": "Boring! Think about me instead!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "That would ruin my appetite.",
                    "Response": "Excuse me?! Take that back!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "If I baked you something, would you eat it?",
            "Answers": [
                {
                    "Text": "I'd ask what's in it first.",
                    "Response": "Hey! It's just love, obviously~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Every last crumb.",
                    "Response": "Hehe~ You trust me that much?",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "No chance.",
                    "Response": "You think I'd poison you?! Rude!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Would you pick me over a million bucks~?",
            "Answers": [
                {
                    "Text": "I'm taking the money.",
                    "Response": "So I'm worth less than cash?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Can I have both?",
                    "Response": "Hey, don't get greedy!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -9},
                },
                {
                    "Text": "In a heartbeat.",
                    "Response": "Correct! Money can't love you like I do~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Question": "What's your favourite thing we've done together?",
            "Answers": [
                {
                    "Text": "Every time we talk like this.",
                    "Response": "Same! I replay them all in my head~",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Hard to pick one.",
                    "Response": "That's a cop-out answer!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing stands out.",
                    "Response": "Nothing?! Were you even awake?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "If someone flirted with you, what would you do~?",
            "Answers": [
                {
                    "Text": "Just walk away.",
                    "Response": "You should tell them off first!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Flirt right back.",
                    "Response": "Say that again. I dare you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Tell them I belong to you.",
                    "Response": "Best answer! Give me their name anyway~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Question": "Promise you'll never get tired of me~?",
            "Answers": [
                {
                    "Text": "I never could.",
                    "Response": "I'm holding onto those words forever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I'll try not to.",
                    "Response": "Try? You're supposed to be sure!",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'm already a little tired.",
                    "Response": "No, no, don't joke like that!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Do you feel how close we are right now~?",
            "Answers": [
                {
                    "Text": "I guess so.",
                    "Response": "Only guess?! Feel it properly!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Closer than anyone else.",
                    "Response": "I wish we could be even closer!",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Not really.",
                    "Response": "How can you not feel it?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Would you let me keep something of yours~?",
            "Answers": [
                {
                    "Text": "Keep your hands off my stuff.",
                    "Response": "Why won't you share with me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Take whatever you want.",
                    "Response": "Ooh, I'll treasure it forever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Something small, sure.",
                    "Response": "Just something small? Stingy~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
        {
            "Question": "Do you wish it was just the two of us in the world?",
            "Answers": [
                {
                    "Text": "That sounds a little lonely.",
                    "Response": "You wouldn't be lonely with me!",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "That sounds awful.",
                    "Response": "Awful?! Being with me is awful?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "All the time.",
                    "Response": "Nobody to get in our way! Perfect~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Question": "If I wrote your name a hundred times, is that cute~?",
            "Answers": [
                {
                    "Text": "I'd frame the page.",
                    "Response": "Hehe, I'm already past a hundred~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "A little intense.",
                    "Response": "Intense just means I care!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That's creepy.",
                    "Response": "Don't call my love creepy!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Question": "Tell me I'm the only one you want~",
            "Answers": [
                {
                    "Text": "You're definitely up there.",
                    "Response": "Who else is up there with me?!",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "I can't promise that.",
                    "Response": "You HAVE to promise that!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "You're the only one.",
                    "Response": "Say it again! I want to memorize it~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Question": "What would you do if I cried in front of you?",
            "Answers": [
                {
                    "Text": "Leave the room.",
                    "Response": "You'd just walk out on me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Hand you a tissue.",
                    "Response": "A tissue. Not even a hug?!",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Stay until you smiled again.",
                    "Response": "You really do care about me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Question": "Can I pick out what you wear tomorrow~?",
            "Answers": [
                {
                    "Text": "Sure, dress me up.",
                    "Response": "Yay! I already know what looks best on you~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Maybe just the shirt.",
                    "Response": "No fun~ Let me pick all of it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No, I dress myself.",
                    "Response": "I just wanted to match with you!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Question": "Do you wish I was someone else?",
            "Answers": [
                {
                    "Text": "I don't think about it.",
                    "Response": "...That's not a no.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Never. I want you.",
                    "Response": "...You're sure about that?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "...Figures.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Question": "...Would you even notice if I stopped coming around?",
            "Answers": [
                {
                    "Text": "I'd notice right away.",
                    "Response": "...Okay. Good.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It would be peaceful.",
                    "Response": "...Don't tempt me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "After a few days.",
                    "Response": "...I'd notice in a minute.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
        {
            "Question": "Tell me the truth. Am I too much for you?",
            "Answers": [
                {
                    "Text": "Way too much.",
                    "Response": "...Then why are you still talking to me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "Only sometimes.",
                    "Response": "...I knew I was.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No, I like how you are.",
                    "Response": "...Nobody else ever says that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
            ],
        },
        {
            "Question": "...Who do you go to when you're having a bad day?",
            "Answers": [
                {
                    "Text": "I come to you.",
                    "Response": "...You can. Whenever you want.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I keep it to myself.",
                    "Response": "...You never let me in.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Anyone other than you.",
                    "Response": "...Got it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "If I gave you a gift, would you throw it away?",
            "Answers": [
                {
                    "Text": "Depends on what it is.",
                    "Response": "...You'd probably hate it.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Probably.",
                    "Response": "...Good to know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "I'd keep it forever.",
                    "Response": "...Even if it's weird?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Question": "...Are you just being nice so I don't snap?",
            "Answers": [
                {
                    "Text": "No, I actually care about you.",
                    "Response": "...I hope that's true.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "A little of both.",
                    "Response": "...At least you're telling the truth.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 1},
                },
                {
                    "Text": "Yeah, pretty much.",
                    "Response": "...Then you should be scared.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Question": "Do you ever talk about me behind my back?",
            "Answers": [
                {
                    "Text": "All the time.",
                    "Response": "...I knew it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "Only good things.",
                    "Response": "...Like what?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't mention you.",
                    "Response": "...Like I don't even exist.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
        {
            "Question": "...Would you wait for me if I took a while?",
            "Answers": [
                {
                    "Text": "For a little bit.",
                    "Response": "...And then you'd go.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "As long as it takes.",
                    "Response": "...Don't break that promise.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "No, I'd move on.",
                    "Response": "...Of course you would.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Question": "Look me in the eye. Are you lying to me?",
            "Answers": [
                {
                    "Text": "About what?",
                    "Response": "DON'T PLAY DUMB.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
                {
                    "Text": "No. I'm telling the truth.",
                    "Response": "...I'll know if you aren't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Maybe I am.",
                    "Response": "SAY THAT AGAIN!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Who's been taking up all your time?",
            "Answers": [
                {
                    "Text": "Nobody. Only you matter.",
                    "Response": "...Prove it to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Someone better.",
                    "Response": "WHO?! GIVE ME A NAME!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Just regular stuff.",
                    "Response": "...Sure it is.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
            ],
        },
        {
            "Question": "Do you think you can just walk away from me?",
            "Answers": [
                {
                    "Text": "Watch me.",
                    "Response": "TRY IT!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "I wasn't planning on it.",
                    "Response": "Don't even think about it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I don't want to walk away.",
                    "Response": "...Good. Stay put.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
            ],
        },
        {
            "Question": "What did I tell you about ignoring me?",
            "Answers": [
                {
                    "Text": "I'm sorry. I'm listening now.",
                    "Response": "...You better be.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "I didn't mean to.",
                    "Response": "IT STILL HAPPENED.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
                {
                    "Text": "I wasn't listening.",
                    "Response": "I'LL MAKE YOU LISTEN!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Why do you keep testing me?",
            "Answers": [
                {
                    "Text": "I don't know what I did.",
                    "Response": "FIGURE IT OUT FAST.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm not. I care about you.",
                    "Response": "...Stop messing with my head.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Because it's funny.",
                    "Response": "NOBODY'S LAUGHING!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Where were you when I needed you?",
            "Answers": [
                {
                    "Text": "Somewhere else.",
                    "Response": "THAT'S NOT AN ANSWER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "I'm here now.",
                    "Response": "...Barely.",
                    "ReactionImage": "una/face_unamused.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I'm sorry I wasn't there.",
                    "Response": "...Don't let it happen again.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Busy with better things.",
                    "Response": "BETTER THINGS?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Are you afraid of me?",
            "Answers": [
                {
                    "Text": "A little right now.",
                    "Response": "Good. Stay careful.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Why would I be scared of you?",
                    "Response": "YOU'RE ABOUT TO FIND OUT!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
                {
                    "Text": "No. I trust you.",
                    "Response": "...Hm. Brave answer.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
            ],
        },
        {
            "Question": "Tell me straight. Whose side are you on?",
            "Answers": [
                {
                    "Text": "I'm on my own side.",
                    "Response": "WRONG.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
                {
                    "Text": "Anyone's but yours.",
                    "Response": "YOU'LL REGRET SAYING THAT!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "Yours. Always yours.",
                    "Response": "...Don't ever switch sides.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
            ],
        },
    ],
}

FOLLOW_UPS: dict[str, list[Question]] = {
    "Neutral": [
        {
            "Question": "Do you want to say that again? Nicer, this time.",
            "Answers": [
                {
                    "Text": "Sorry. I didn't mean it.",
                    "Response": "That's better.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 13, "Passion": 4},
                },
                {
                    "Text": "I don't remember.",
                    "Response": "Convenient.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I meant it.",
                    "Response": "Then I'll remember it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Why would you say that to me?",
            "Answers": [
                {
                    "Text": "I'm sorry.",
                    "Response": "...Okay. Don't do it again.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 13, "Passion": 4},
                },
                {
                    "Text": "I was joking.",
                    "Response": "It wasn't funny.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Because it's true.",
                    "Response": "Then say it to my face.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Question": "Hey~ You didn't mean that, right~?",
            "Answers": [
                {
                    "Text": "No. I was teasing.",
                    "Response": "Hehe~ I knew it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "A little is still mean~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I meant every word.",
                    "Response": "Then I'm not smiling anymore.",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Say something nice to make up for it~",
            "Answers": [
                {
                    "Text": "You're the best part of my day.",
                    "Response": "Ahh~ Okay, you're forgiven~!",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I can't think of anything.",
                    "Response": "Think harder~ I'll wait~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No.",
                    "Response": "Fine. Be like that.",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Question": "...Do you even like me?",
            "Answers": [
                {
                    "Text": "Of course I do.",
                    "Response": "...Then act like it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...That's worse than no.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Then stop pretending.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "...Was that supposed to hurt?",
            "Answers": [
                {
                    "Text": "No. I'm sorry.",
                    "Response": "...Okay. I'll try to let it go.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I didn't think about it.",
                    "Response": "...You never think about me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yes.",
                    "Response": "...It did. Happy now?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Question": "You didn't mean that... right~?",
            "Answers": [
                {
                    "Text": "Of course not. I love you.",
                    "Response": "I knew it~ I knew it~!",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I was just in a mood.",
                    "Response": "...Then let me fix your mood~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I did mean it.",
                    "Response": "Take it back. Right now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Say you're sorry~ Please~?",
            "Answers": [
                {
                    "Text": "I'm so sorry.",
                    "Response": "Mm~ Forgiven~ Always forgiven~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sorry, I guess.",
                    "Response": "That's not how you say it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No.",
                    "Response": "...You'll say it. Eventually.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Beyond:Neutral:1": [
        {
            "Intro": "Now tell me something real.",
            "Question": "What's one thing that happened today?",
            "Answers": [
                {
                    "Text": "You showed up.",
                    "Response": "...I'll count that one.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I ate lunch.",
                    "Response": "Lunch. That's your big story?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Nothing you need to know.",
                    "Response": "I need to know all of it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                },
            ],
        }
    ],
    "Beyond:Neutral:2": [
        {
            "Intro": "People don't usually ask about me.",
            "Question": "Has anyone actually asked about me?",
            "Answers": [
                {
                    "Text": "Yes. I told them about you.",
                    "Response": "Good. What did they say?",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Not yet.",
                    "Response": "Then they will. Be ready.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Nobody knows you exist.",
                    "Response": "So I'm a secret?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        }
    ],
    "Beyond:Neutral:3": [
        {
            "Intro": "Then let's start right now.",
            "Question": "Tell me something you've never told anyone.",
            "Answers": [
                {
                    "Text": "I look forward to seeing you.",
                    "Response": "...Hm. I'll keep that one.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I'm scared of heights.",
                    "Response": "Heights. I'll remember.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Not a chance.",
                    "Response": "So you do have secrets.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        }
    ],
    "Beyond:Neutral:4": [
        {
            "Intro": "I'm curious now.",
            "Question": "Am I nice to you in your dreams?",
            "Answers": [
                {
                    "Text": "Always.",
                    "Response": "Then be nice back when you're awake.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I don't remember.",
                    "Response": "Then I'll be nice. Just in case.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "You chase me.",
                    "Response": "Do you let me catch you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Neutral:5": [
        {
            "Intro": "Everyone has one thing, though.",
            "Question": "What's the one thing you wouldn't drop for me?",
            "Answers": [
                {
                    "Text": "There isn't one.",
                    "Response": "...Not one thing. Good.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My family.",
                    "Response": "Family. That's fair. For now.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "My friends.",
                    "Response": "Your friends come before me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Neutral:6": [
        {
            "Intro": "Let's see how well you know me.",
            "Question": "What do you think I'd want most?",
            "Answers": [
                {
                    "Text": "Me, probably.",
                    "Response": "...Correct. Smug, but correct.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Flowers?",
                    "Response": "Close. Passion flowers.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "To be left alone.",
                    "Response": "Wrong. Very wrong.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Neutral:7": [
        {
            "Intro": "Smiles aren't free, you know.",
            "Question": "Do you smile at everyone like that?",
            "Answers": [
                {
                    "Text": "Only at you.",
                    "Response": "Good. Save them for me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I'm just friendly.",
                    "Response": "Friendly gets people in trouble.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah, I smile at everyone.",
                    "Response": "So mine's nothing special?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Neutral:8": [
        {
            "Intro": "A year is a lot of days.",
            "Question": "Will you still talk to me every day?",
            "Answers": [
                {
                    "Text": "Every single day.",
                    "Response": "Then I'll count them.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Most days.",
                    "Response": "Most. I'll notice the others.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I'll be busy by then.",
                    "Response": "Busy with who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        }
    ],
    "Beyond:Happy:1": [
        {
            "Intro": "Hehe~ I'm already thinking about the trip~",
            "Question": "Would you hold my hand the whole way~?",
            "Answers": [
                {
                    "Text": "The whole way.",
                    "Response": "Hehe~ I won't let go either~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Some of the way.",
                    "Response": "All of it, or nothing~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, I'd want some space.",
                    "Response": "Space?! On OUR trip?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Happy:2": [
        {
            "Intro": "Hehe~ Okay, okay, my turn~",
            "Question": "Want to hear something nice about you~?",
            "Answers": [
                {
                    "Text": "Yes, please.",
                    "Response": "You always answer me~ That's the nicest thing~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "If it's quick.",
                    "Response": "Quick~? You're cute~ There~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Not from you.",
                    "Response": "Not from ME?! Rude!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Happy:3": [
        {
            "Intro": "Hehe~ I'd pick it out myself~",
            "Question": "What color should it be~?",
            "Answers": [
                {
                    "Text": "Blue, like your favourite.",
                    "Response": "Hehe~ You remembered~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Something plain.",
                    "Response": "Plain~? Boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Invisible.",
                    "Response": "INVISIBLE?! So nobody sees it?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        }
    ],
    "Beyond:Happy:4": [
        {
            "Intro": "Hehe~ Lunch tells me a lot about you~",
            "Question": "What do you usually have for lunch~?",
            "Answers": [
                {
                    "Text": "Something you'd like.",
                    "Response": "Hehe~ Next time, tell me what~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I usually skip it.",
                    "Response": "You SKIP it~?! Eat something~!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "Why do you care?",
                    "Response": "Because I care about EVERYTHING you do!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Happy:5": [
        {
            "Intro": "Hehe~ Okay, I'm taking orders~",
            "Question": "What should I bake for you~?",
            "Answers": [
                {
                    "Text": "Anything you make.",
                    "Response": "Hehe~ Anything~? Dangerous~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Cookies, I guess.",
                    "Response": "So plain~ I'll add sprinkles~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing, thanks.",
                    "Response": "Nothing?! I'm a good baker!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Happy:6": [
        {
            "Intro": "Hehe~ Okay, a harder one~",
            "Question": "Would you pick me over your favourite game~?",
            "Answers": [
                {
                    "Text": "You. Every time.",
                    "Response": "Hehe~ Every time~ Remember that~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "That's a tough one.",
                    "Response": "Tough~?! It should be easy~!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The game, easily.",
                    "Response": "EASILY?! Over me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Happy:7": [
        {
            "Intro": "Hehe~ Let's make more of them~",
            "Question": "What should we do next time~?",
            "Answers": [
                {
                    "Text": "Just this. Talk.",
                    "Response": "Hehe~ Easy~ I'll come back soon~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Surprise me.",
                    "Response": "Ooh~ You'll regret that~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Nothing. Skip next time.",
                    "Response": "SKIP?! You can't skip me!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Happy:8": [
        {
            "Intro": "Hehe~ I'm just making sure~",
            "Question": "Has anyone flirted with you lately~?",
            "Answers": [
                {
                    "Text": "Nobody I noticed.",
                    "Response": "Hehe~ Good~ Don't notice~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe once.",
                    "Response": "Once~? Hmm~ I'll find out who~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah, and I liked it.",
                    "Response": "You LIKED it?! Say that again!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:1": [
        {
            "Intro": "I could never get tired of you~",
            "Question": "What's your favourite thing about me~?",
            "Answers": [
                {
                    "Text": "How much you care.",
                    "Response": "Hehe~ I care SO much~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Hard to pick.",
                    "Response": "Pick~! I'll wait~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "When you're gone.",
                    "Response": "...When I'm GONE?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:2": [
        {
            "Intro": "I have to ask, though~",
            "Question": "Is anyone else this close to you~?",
            "Answers": [
                {
                    "Text": "Nobody. Just you.",
                    "Response": "Hehe~ Just me~ Forever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "My family, maybe.",
                    "Response": "Family~? Okay~ They can stay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Someone else, actually.",
                    "Response": "...Someone else? This close?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:3": [
        {
            "Intro": "I already know what I want~",
            "Question": "Can I keep a picture of you~?",
            "Answers": [
                {
                    "Text": "Take as many as you want.",
                    "Response": "Hehe~ I'll fill a whole wall~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just one.",
                    "Response": "One~? I'll pick the best one~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No pictures.",
                    "Response": "...No pictures? Why not?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:4": [
        {
            "Intro": "Hehe~ Just imagine it~",
            "Question": "What would we do all day~?",
            "Answers": [
                {
                    "Text": "Talk, like this.",
                    "Response": "Hehe~ Forever and ever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "I'd probably get bored.",
                    "Response": "Bored~? Not with me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'd look for other people.",
                    "Response": "...Other people? In OUR world?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:5": [
        {
            "Intro": "Your turn, though~",
            "Question": "Would you write my name, even once~?",
            "Answers": [
                {
                    "Text": "Every day.",
                    "Response": "Hehe~ Every day~ Show me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Once, maybe.",
                    "Response": "Once is a start~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Never.",
                    "Response": "...Never? Not even ONCE?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:6": [
        {
            "Intro": "I want to hear it every day~",
            "Question": "Will you tell me I'm the only one tomorrow~?",
            "Answers": [
                {
                    "Text": "And the day after.",
                    "Response": "Hehe~ And every day after that~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "If you ask.",
                    "Response": "I'll ask~ Every day~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Once was enough.",
                    "Response": "...Enough? It's never enough!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:7": [
        {
            "Intro": "I don't cry much~ Only about you~",
            "Question": "What makes you cry~?",
            "Answers": [
                {
                    "Text": "Thinking of losing you.",
                    "Response": "Hehe~ You won't lose me~ Ever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sad movies.",
                    "Response": "Movies~? I thought it'd be me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "You, sometimes.",
                    "Response": "...Me? I make you cry?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:InLove:8": [
        {
            "Intro": "Hehe~ I've been planning this~",
            "Question": "Will you wear it all day, even outside~?",
            "Answers": [
                {
                    "Text": "All day, everywhere.",
                    "Response": "Hehe~ Everyone will know~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Maybe just at home.",
                    "Response": "Just at home~? Be brave~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "I'll change when you're gone.",
                    "Response": "...You'd change the second I leave?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        }
    ],
    "Beyond:Upset:1": [
        {
            "Intro": "...I've wished it myself, sometimes.",
            "Question": "...What would you change about me, if you could?",
            "Answers": [
                {
                    "Text": "Nothing at all.",
                    "Response": "...Not even the scary parts?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Maybe the temper.",
                    "Response": "...I'm trying. I really am.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Almost everything.",
                    "Response": "...Then there's nothing left of me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Beyond:Upset:2": [
        {
            "Intro": "...I've thought about just not coming back.",
            "Question": "...Would you come looking for me?",
            "Answers": [
                {
                    "Text": "I'd call you right away.",
                    "Response": "...I'd come. I always come.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'd wait a bit.",
                    "Response": "...Don't wait too long.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'd enjoy the quiet.",
                    "Response": "...I'm not asking anymore.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        }
    ],
    "Beyond:Upset:3": [
        {
            "Intro": "...I'm trying to be less.",
            "Question": "...When am I the most too much?",
            "Answers": [
                {
                    "Text": "Never. I mean it.",
                    "Response": "...Then I'll try to believe you.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "When you get angry.",
                    "Response": "...I'll try to stay calm.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Right now.",
                    "Response": "...You could have just said it sooner.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        }
    ],
    "Beyond:Upset:4": [
        {
            "Intro": "...You don't have to be alone on bad days.",
            "Question": "...Was today a bad day?",
            "Answers": [
                {
                    "Text": "Not anymore.",
                    "Response": "...Good. I helped.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A little.",
                    "Response": "...Tell me about it. Please.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "You made it worse.",
                    "Response": "...So now I'm the bad day.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        }
    ],
    "Beyond:Upset:5": [
        {
            "Intro": "...I'm bad at picking gifts.",
            "Question": "...What's the best gift anyone ever gave you?",
            "Answers": [
                {
                    "Text": "Time with you.",
                    "Response": "...That's not a real gift. But okay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Probably a game.",
                    "Response": "...I can't give you that.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Something you never could.",
                    "Response": "...Right. I couldn't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        }
    ],
    "Beyond:Upset:6": [
        {
            "Intro": "...I can tell when people are scared of me.",
            "Question": "...Are you scared right now?",
            "Answers": [
                {
                    "Text": "No. I'm right here.",
                    "Response": "...Okay. Then stay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A little.",
                    "Response": "...I don't want you scared.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Terrified.",
                    "Response": "...Then why are you still here?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        }
    ],
    "Beyond:Upset:7": [
        {
            "Intro": "...I'm curious, though.",
            "Question": "...Who would you even talk to about me?",
            "Answers": [
                {
                    "Text": "My best friend. Good things.",
                    "Response": "...Good things. Okay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Nobody, really.",
                    "Response": "...Nobody knows I exist, then.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Anyone who'd listen.",
                    "Response": "...So everyone knows.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        }
    ],
    "Beyond:Upset:8": [
        {
            "Intro": "...I've waited for you so many times.",
            "Question": "...Do you know how long I wait between visits?",
            "Answers": [
                {
                    "Text": "Too long. I'm sorry.",
                    "Response": "...It's okay. You're here now.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Every minute. I count them.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I don't care.",
                    "Response": "...I know you don't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Beyond:Enraged:1": [
        {
            "Intro": "Then you won't mind if I keep looking.",
            "Question": "When was the last time you lied to me?!",
            "Answers": [
                {
                    "Text": "I don't remember.",
                    "Response": "...I remember all of them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I haven't. Ever.",
                    "Response": "...Ever is a big word.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Five minutes ago.",
                    "Response": "I KNEW IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Beyond:Enraged:2": [
        {
            "Intro": "I'm keeping count.",
            "Question": "How much of today was mine?!",
            "Answers": [
                {
                    "Text": "Some of it.",
                    "Response": "...Some isn't enough.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "All of it, from now on.",
                    "Response": "...From now on. I'm watching.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "None of it.",
                    "Response": "THEN THE REST OF IT IS MINE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        }
    ],
    "Beyond:Enraged:3": [
        {
            "Intro": "People always say that before they go.",
            "Question": "What would make you walk away?!",
            "Answers": [
                {
                    "Text": "I don't know.",
                    "Response": "...Then don't go looking for it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing would.",
                    "Response": "...Nothing. Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "This, right here.",
                    "Response": "THEN STOP MAKING ME LIKE THIS.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Beyond:Enraged:4": [
        {
            "Intro": "Then answer me this.",
            "Question": "So what were you doing instead?!",
            "Answers": [
                {
                    "Text": "Something stupid.",
                    "Response": "...Stupid. At least you know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing that matters more than you.",
                    "Response": "...Then never do it again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Something more fun.",
                    "Response": "FUN. WHILE I WAITED.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Beyond:Enraged:5": [
        {
            "Intro": "I've been patient. You can't tell, but I have.",
            "Question": "How much longer do you think I'll stay patient?!",
            "Answers": [
                {
                    "Text": "Not much longer.",
                    "Response": "...Then behave.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "As long as I'm good to you.",
                    "Response": "...Then be good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Forever, probably.",
                    "Response": "DON'T COUNT ON IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Beyond:Enraged:6": [
        {
            "Intro": "I needed you, and you weren't there.",
            "Question": "Do you even know what I needed?!",
            "Answers": [
                {
                    "Text": "Not really.",
                    "Response": "...You. I needed you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone to stay.",
                    "Response": "...Then stay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Something to break, probably.",
                    "Response": "DON'T JOKE ABOUT THAT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Beyond:Enraged:7": [
        {
            "Intro": "Most people run when I'm like this.",
            "Question": "Why haven't you?!",
            "Answers": [
                {
                    "Text": "I'm not sure.",
                    "Response": "...Don't think about it too long.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Because you're worth staying for.",
                    "Response": "...Don't make me soft right now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I'm about to.",
                    "Response": "YOU WOULDN'T GET FAR.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Beyond:Enraged:8": [
        {
            "Intro": "Sides are easy to say.",
            "Question": "If it was me or everyone else, who would you pick?!",
            "Answers": [
                {
                    "Text": "You, I guess.",
                    "Response": "...You GUESS?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You. Every time.",
                    "Response": "...Every time. Remember that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Everyone else.",
                    "Response": "THEN EVERYONE ELSE IS THE PROBLEM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
}
