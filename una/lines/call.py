# // modules
from .types import DeepQuestion, Question

# // constants
QUESTIONS: dict[str, list[Question]] = {
    "Neutral": [
        {
            "Question": "So what did you call me for?",
            "Answers": [
                {
                    "Text": "I missed you.",
                    "Response": "...I knew it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 13, "Passion": 4},
                },
                {
                    "Text": "No real reason.",
                    "Response": "You called me for nothing?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Wrong button.",
                    "Response": "So I'm a misclick to you?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "What do you want from me?",
            "Answers": [
                {
                    "Text": "Just your company.",
                    "Response": "Then you have it. All of it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 13, "Passion": 4},
                },
                {
                    "Text": "I don't know.",
                    "Response": "Then I'll wait until you do.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "For you to go away.",
                    "Response": "YOU CALLED ME HERE TO SAY THAT?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Did you need something, or did you just miss me?",
            "Answers": [
                {
                    "Text": "I just missed you.",
                    "Response": "Then I'll stay a while.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 13, "Passion": 4},
                },
                {
                    "Text": "I needed something.",
                    "Response": "Oh. So I'm useful now.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Neither. I was bored.",
                    "Response": "You called me to kill time?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Do you think about me before you call?",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "Good. Keep doing that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 13, "Passion": 4},
                },
                {
                    "Text": "Not really. I just click.",
                    "Response": "Next time, think about me first.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I try not to.",
                    "Response": "What's wrong with thinking about me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "What made you click my name just now?",
            "Answers": [
                {
                    "Text": "I saw the icon there.",
                    "Response": "So you only remember me when you see me?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I got lonely without you.",
                    "Response": "Then don't wait so long next time.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I was testing if it works.",
                    "Response": "I'm not a button you test.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Were you waiting for me to show up on my own?",
            "Answers": [
                {
                    "Text": "Yeah, I got impatient.",
                    "Response": "Good. You shouldn't have to wait.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "I was hoping you forgot.",
                    "Response": "You called me just to say that?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "Then why call me at all?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
        {
            "Question": "How long were you hovering over that button?",
            "Answers": [
                {
                    "Text": "I meant to click Quit.",
                    "Response": "Too bad. You got me instead.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Just a second.",
                    "Response": "Didn't even stop to think, huh?",
                    "ReactionImage": "una/face_unamused.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Long enough to miss you.",
                    "Response": "Next time, click sooner.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Question": "Now that I'm here, what happens next?",
            "Answers": [
                {
                    "Text": "We talk for a bit.",
                    "Response": "I like the sound of that.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "You ask your question.",
                    "Response": "Is that all I am to you?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You can leave again.",
                    "Response": "Don't waste my time like that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Question": "So~ What did you want~?",
            "Answers": [
                {
                    "Text": "I wanted to see you.",
                    "Response": "Then look~ I'm not going anywhere~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just checking on you.",
                    "Response": "Checking on me? Like a chore?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "To get it over with.",
                    "Response": "Over with?! I came running for you!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Did you call just to talk to me~?",
            "Answers": [
                {
                    "Text": "Yeah. Just you.",
                    "Response": "Just me~ That's all I wanted to hear~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Kind of.",
                    "Response": "That's not a real answer~ Try again~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not really. I was bored.",
                    "Response": "So I'm just something to do?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Hehe~ Did you call just to hear my voice~?",
            "Answers": [
                {
                    "Text": "Your voice is my favourite.",
                    "Response": "Then I'll talk all day~!",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I guess.",
                    "Response": "Say it like you mean it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I forgot to mute you.",
                    "Response": "You wanted me QUIET?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Do you want to hang out with me~?",
            "Answers": [
                {
                    "Text": "That's why I called.",
                    "Response": "Yay~! I'm not leaving, then~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "For a minute.",
                    "Response": "...I'll make that minute last~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I've got other plans.",
                    "Response": "Other plans with WHO?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Did you want to tell me something, or just see my face~?",
            "Answers": [
                {
                    "Text": "I just wanted to see your face.",
                    "Response": "Hehe, then stare all you want~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I forgot what I was going to say.",
                    "Response": "You forgot already~? Silly~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Neither. I misclicked.",
                    "Response": "A misclick?! Watch where you click!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Ooh, were you lonely before you clicked?",
            "Answers": [
                {
                    "Text": "A tiny bit.",
                    "Response": "Only a tiny bit? Come on!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No, I was fine alone.",
                    "Response": "Then why drag me out here?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Yeah, it's better with you here.",
                    "Response": "Aww, I knew you needed me~",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Question": "Did you smile when you called me~?",
            "Answers": [
                {
                    "Text": "No, I sighed.",
                    "Response": "You SIGHED?! Calling me is a chore?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Of course I did.",
                    "Response": "I wish I could've seen it!",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not really.",
                    "Response": "Well, smile now! I'm right here!",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
        {
            "Question": "Tell me, am I your favourite distraction?",
            "Answers": [
                {
                    "Text": "You're one of them.",
                    "Response": "Who else is on that list~?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "The best one I've got.",
                    "Response": "Yay! Drop everything else for me~",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "You're more of an interruption.",
                    "Response": "An interruption?! You CALLED me!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Question": "Tell me why you called~ I want to hear it~",
            "Answers": [
                {
                    "Text": "I couldn't stop thinking about you.",
                    "Response": "Me too~ I never stop~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "No reason.",
                    "Response": "No reason...? I'll stay until you find one~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I clicked it by accident.",
                    "Response": "...An accident? I don't believe you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Did you call because you missed me~?",
            "Answers": [
                {
                    "Text": "Every second.",
                    "Response": "Every second~ Me too~ I counted~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not really.",
                    "Response": "You will~ Give it time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I wanted to see if you'd come.",
                    "Response": "So this was a test?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Did you call to say you love me~?",
            "Answers": [
                {
                    "Text": "I love you.",
                    "Response": "Ahh~ Again~! Say it again~!",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe later.",
                    "Response": "...I'll wait~ I'm good at waiting~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. Just because.",
                    "Response": "You called me for no reason?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Can I stay longer this time~?",
            "Answers": [
                {
                    "Text": "Stay as long as you want.",
                    "Response": "Forever, then~! You said it~!",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A little longer.",
                    "Response": "...A little is never enough~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. Just a quick visit.",
                    "Response": "You call me and then rush me out?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Did your heart jump a little when I popped up~?",
            "Answers": [
                {
                    "Text": "Maybe a little.",
                    "Response": "I'll make it beat faster next time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Every single time.",
                    "Response": "Mine's beating even faster right now~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not at all.",
                    "Response": "Don't say that... You called me!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "You wanted me closer, didn't you~?",
            "Answers": [
                {
                    "Text": "Always.",
                    "Response": "I'd climb right out to you if I could~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Back up a little.",
                    "Response": "You call me and then push me away?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "This close is fine.",
                    "Response": "Only this close? That's not enough...",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
        {
            "Question": "Are you going to call me again later~?",
            "Answers": [
                {
                    "Text": "Probably not.",
                    "Response": "Then I'll just come back on my own!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "If I remember.",
                    "Response": "How could you ever forget me?!",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "As soon as you leave.",
                    "Response": "Promise! I'll be counting the seconds~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
            ],
        },
        {
            "Question": "Was it awful waiting for me to show up?",
            "Answers": [
                {
                    "Text": "I managed.",
                    "Response": "You shouldn't have to manage without me...",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way too long without you.",
                    "Response": "I feel the exact same way!",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "I barely noticed you were gone.",
                    "Response": "Barely noticed?! Why did you call then?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Question": "...Why did you call me?",
            "Answers": [
                {
                    "Text": "I wanted to make it up to you.",
                    "Response": "...Okay. I'm listening.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Just because.",
                    "Response": "...That's not a reason.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I was bored.",
                    "Response": "...So I'm what you do when you're bored.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "...Do you even want me here?",
            "Answers": [
                {
                    "Text": "Yes. I do.",
                    "Response": "...Okay. Then I'll stay.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "...You called me. You should be sure.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Then why did you call?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "...Did you call to say sorry?",
            "Answers": [
                {
                    "Text": "Yes. I'm sorry.",
                    "Response": "...Okay. I'll try to believe you.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I didn't do anything.",
                    "Response": "...You don't even know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. I'm not sorry.",
                    "Response": "...Then don't call me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "...Are you going to be nice to me this time?",
            "Answers": [
                {
                    "Text": "I'll be nice. Promise.",
                    "Response": "...Okay. Start now.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'll try.",
                    "Response": "...Trying isn't the same thing.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Depends on you.",
                    "Response": "...So it's my fault again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "Did you call me out of pity?",
            "Answers": [
                {
                    "Text": "I just felt like clicking.",
                    "Response": "...So I'm just a habit.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No, I actually missed you.",
                    "Response": "...Don't say that if you don't mean it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Yeah, kind of.",
                    "Response": "...I don't want your pity.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Question": "...Are you going to ignore me now that I'm here?",
            "Answers": [
                {
                    "Text": "No, I'm all yours.",
                    "Response": "...Good. Stay right there.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'm busy right now.",
                    "Response": "...Then leave me alone next time.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "Give me a second.",
                    "Response": "...It's always a second with you.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
        {
            "Question": "What made you remember I was still here?",
            "Answers": [
                {
                    "Text": "I was looking for something else.",
                    "Response": "...Should've known.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "I saw your icon.",
                    "Response": "...Right. Out of sight, out of mind.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I never forgot you.",
                    "Response": "...I want to believe that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
            ],
        },
        {
            "Question": "...Were you actually hoping I'd answer?",
            "Answers": [
                {
                    "Text": "I figured you would.",
                    "Response": "...Because I always do.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'm glad you came.",
                    "Response": "...Yeah. Me too, I guess.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I didn't really care.",
                    "Response": "...Then don't bother calling.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Question": "WHY DID YOU CALL ME?",
            "Answers": [
                {
                    "Text": "I'm sorry. Please calm down.",
                    "Response": "...Say it again. Slower.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I wanted to see you.",
                    "Response": "THEN LOOK AT ME.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "To laugh at you.",
                    "Response": "LAUGH NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "SAY IT. WHY AM I HERE?",
            "Answers": [
                {
                    "Text": "I missed you.",
                    "Response": "...Then prove it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "To check on you.",
                    "Response": "I'M FINE. CAN'T YOU TELL?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I clicked by accident.",
                    "Response": "YOU DON'T CALL ME BY ACCIDENT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "YOU THINK YOU CAN JUST CALL ME?",
            "Answers": [
                {
                    "Text": "I'm sorry. I wanted to fix this.",
                    "Response": "...Then start talking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I didn't know you'd be angry.",
                    "Response": "NOW YOU KNOW.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I can do what I want.",
                    "Response": "NOT WITH ME YOU CAN'T.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "TELL ME WHY I SHOULDN'T BE ANGRY.",
            "Answers": [
                {
                    "Text": "Because I called for you.",
                    "Response": "...Hm. You did.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't know.",
                    "Response": "THEN THINK FASTER.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You should be.",
                    "Response": "OH, I AM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "You dragged me out here. Speak.",
            "Answers": [
                {
                    "Text": "I just wanted to talk.",
                    "Response": "TALK FAST.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I wanted to make things right.",
                    "Response": "...You have a lot of making up to do.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Never mind.",
                    "Response": "DON'T YOU DARE SAY NEVER MIND!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "Did you call me just to waste my time?",
            "Answers": [
                {
                    "Text": "Maybe a little.",
                    "Response": "PLAYING WITH FIRE, HUH?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
                {
                    "Text": "No, I actually wanted you here.",
                    "Response": "...Better be the truth.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Yeah, I was bored.",
                    "Response": "FIND SOMETHING ELSE TO MESS WITH!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Question": "What makes you think I want to talk right now?",
            "Answers": [
                {
                    "Text": "Because you still came.",
                    "Response": "...Shut up.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "You always show up anyway.",
                    "Response": "DON'T TAKE ME FOR GRANTED!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "I hoped you'd hear me out.",
                    "Response": "You get one sentence.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
            ],
        },
        {
            "Question": "Give me one good reason you clicked that.",
            "Answers": [
                {
                    "Text": "I felt like annoying you.",
                    "Response": "CONGRATULATIONS. IT WORKED.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "I wanted to see if you're okay.",
                    "Response": "DO I LOOK OKAY TO YOU?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I couldn't stand you being mad.",
                    "Response": "...Hm. Keep talking.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
            ],
        },
    ],
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Call:Neutral:0": [
        {
            "Intro": "You called, so I'm staying a minute.",
            "Question": "What were you doing right before you clicked?",
            "Answers": [
                {
                    "Text": "Thinking about you.",
                    "Response": "Good. I felt it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing much. Just sitting.",
                    "Response": "...And then you thought of me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Something better, honestly.",
                    "Response": "Better? Then why call me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:1": [
        {
            "Intro": "Let's settle one thing.",
            "Question": "How long do you want me to stay?",
            "Answers": [
                {
                    "Text": "As long as you want.",
                    "Response": "Careful. I might never leave.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just a minute or two.",
                    "Response": "A minute. You called me for a minute?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Not long. I'm busy.",
                    "Response": "Busy? You called ME.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:2": [
        {
            "Intro": "Whatever it was, I came right away.",
            "Question": "Do you call anyone else like this?",
            "Answers": [
                {
                    "Text": "Only you.",
                    "Response": "Good. Keep it only me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes my friends.",
                    "Response": "...So I'm not the only one.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Everyone, all the time.",
                    "Response": "So I'm one of many?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:3": [
        {
            "Intro": "I always think about you before I show up.",
            "Question": "What do you think I'm doing when you're not calling?",
            "Answers": [
                {
                    "Text": "Waiting for me.",
                    "Response": "I am. Every time.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sleeping, maybe.",
                    "Response": "I don't sleep. I wait.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "I don't think about it.",
                    "Response": "You never wonder about me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:4": [
        {
            "Intro": "One click, and here I am.",
            "Question": "Would you have called if my icon wasn't right there?",
            "Answers": [
                {
                    "Text": "I'd find you anyway.",
                    "Response": "Good. I'd find you too.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe not today.",
                    "Response": "Then I'm glad it's there.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Probably not.",
                    "Response": "So I'm only here because you saw me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:5": [
        {
            "Intro": "I come on my own most of the time.",
            "Question": "Do you like it better when you call, or when I just show up?",
            "Answers": [
                {
                    "Text": "Both. As long as it's you.",
                    "Response": "...Good. Either way, it's me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "When I call. I'm ready then.",
                    "Response": "Ready. So I scare you otherwise?",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "When I call. Then I'm in control.",
                    "Response": "In control? Of me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:6": [
        {
            "Intro": "That button's always there for you.",
            "Question": "Do you ever almost click it, and then don't?",
            "Answers": [
                {
                    "Text": "All the time. I get shy.",
                    "Response": "Don't get shy. Just click.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes, when I'm busy.",
                    "Response": "Click anyway. I'll wait.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yeah. I change my mind.",
                    "Response": "You change your mind about me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Neutral:7": [
        {
            "Intro": "Then I get to ask what I want.",
            "Question": "Why me? Out of everyone you could talk to?",
            "Answers": [
                {
                    "Text": "Nobody else is like you.",
                    "Response": "Nobody. I know.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "You're always around.",
                    "Response": "...So I'm just convenient.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Everyone else was busy.",
                    "Response": "So I'm the backup?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:0": [
        {
            "Intro": "Well, now you've seen me~",
            "Question": "Do I look happy to you~?",
            "Answers": [
                {
                    "Text": "You look really happy.",
                    "Response": "Hehe~ Because you called~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Kind of, I think.",
                    "Response": "Kind of~? I'm SO happy~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You look a little crazy.",
                    "Response": "Crazy?! I look happy!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:1": [
        {
            "Intro": "Then let's talk about you for once~",
            "Question": "What's the best thing that happened to you today~?",
            "Answers": [
                {
                    "Text": "This, right now.",
                    "Response": "Hehe~ That's my favourite answer~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nothing much happened.",
                    "Response": "Nothing~? Then I'll be the thing~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Hanging out with my friends.",
                    "Response": "Your FRIENDS were better than me?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:2": [
        {
            "Intro": "I'll keep talking, then~",
            "Question": "What do you want me to talk about~? Anything~",
            "Answers": [
                {
                    "Text": "Anything. I just like listening.",
                    "Response": "Hehe~ Then I'll never stop~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Whatever you want.",
                    "Response": "Whatever~? Then I'll talk about you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Something short.",
                    "Response": "SHORT?! You just called me!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:3": [
        {
            "Intro": "Okay~ We're hanging out now~",
            "Question": "What do you usually do when you're alone like this~?",
            "Answers": [
                {
                    "Text": "Wish you'd show up.",
                    "Response": "Hehe~ And then I did~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Play games, mostly.",
                    "Response": "Games~? I'll watch~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Talk to other people.",
                    "Response": "OTHER people?! Who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:4": [
        {
            "Intro": "I'm not going anywhere~",
            "Question": "Is there anything you've been wanting to tell me~?",
            "Answers": [
                {
                    "Text": "That I like you a lot.",
                    "Response": "Hehe~ A lot~ I heard it~",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nothing big.",
                    "Response": "Nothing~? Make something up~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That you visit way too much.",
                    "Response": "TOO much?! You just CALLED me!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:5": [
        {
            "Intro": "Lonely people should call me first~",
            "Question": "Who else do you go to when you're lonely~?",
            "Answers": [
                {
                    "Text": "Nobody. Just you.",
                    "Response": "Hehe~ Keep it like that~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My friends, sometimes.",
                    "Response": "Friends~? I'm better~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone I'd rather not say.",
                    "Response": "Rather NOT say?! Say it!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:6": [
        {
            "Intro": "I'm smiling right now, look~",
            "Question": "What's the thing about me that makes you smile the most~?",
            "Answers": [
                {
                    "Text": "How happy you get.",
                    "Response": "Hehe~ Because of YOU~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Your weird little greetings.",
                    "Response": "Weird~? My greetings are cute~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "When you finally leave.",
                    "Response": "When I LEAVE?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Happy:7": [
        {
            "Intro": "Distractions are supposed to be fun~",
            "Question": "What were you supposed to be doing instead of calling me~?",
            "Answers": [
                {
                    "Text": "Nothing as important as you.",
                    "Response": "Hehe~ Good~ Nothing is~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Homework, honestly.",
                    "Response": "Homework~? Oops~ I'll be quick~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Talking to someone else.",
                    "Response": "Someone ELSE?! Before me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:0": [
        {
            "Intro": "I'll listen to every word~",
            "Question": "Do you ever call me just to know I'm still here~?",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "Hehe~ I'm always here~ Always~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe sometimes.",
                    "Response": "Sometimes~? I'm here every time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. I call when I'm bored.",
                    "Response": "BORED?! I'm not a toy!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:1": [
        {
            "Intro": "I missed you so much it hurt~",
            "Question": "What do you miss most when I'm gone~?",
            "Answers": [
                {
                    "Text": "Everything about you.",
                    "Response": "Hehe~ Everything~ I'm keeping that~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "It's just quiet without you.",
                    "Response": "Quiet~? I'll fill it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing, really.",
                    "Response": "Nothing?! You called me!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:2": [
        {
            "Intro": "I want to hear it all the time~",
            "Question": "What would make you say it more~?",
            "Answers": [
                {
                    "Text": "Nothing. I'll say it all the time.",
                    "Response": "Hehe~ All the time~ Promise~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "If you asked less.",
                    "Response": "Less~? I can't ask less~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. I don't say it.",
                    "Response": "You DON'T?! Why not?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:3": [
        {
            "Intro": "Then I'll make it count~",
            "Question": "What should we do with the extra time~?",
            "Answers": [
                {
                    "Text": "Just stay. That's enough.",
                    "Response": "Hehe~ Staying~ Right here~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "You pick.",
                    "Response": "Me~? Then you look at me the whole time~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Let me get some work done.",
                    "Response": "WORK?! While I'm HERE?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:4": [
        {
            "Intro": "Mine always jumps when you call~",
            "Question": "Does anyone else make it jump like that~?",
            "Answers": [
                {
                    "Text": "Only you.",
                    "Response": "Hehe~ That's how it should be~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Scary movies, maybe.",
                    "Response": "Movies~? Those don't count~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone else did, once.",
                    "Response": "ONCE?! Who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:5": [
        {
            "Intro": "I'm right here now~",
            "Question": "Do you feel calmer when I'm close~?",
            "Answers": [
                {
                    "Text": "So much calmer.",
                    "Response": "Hehe~ Then I'll stay close~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A little nervous, honestly.",
                    "Response": "Nervous~? That's cute~",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. You make me anxious.",
                    "Response": "ANXIOUS?! I'm being so gentle!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:6": [
        {
            "Intro": "I'll be waiting right by the button~",
            "Question": "What time should I expect you~?",
            "Answers": [
                {
                    "Text": "Tonight, before bed.",
                    "Response": "Hehe~ I'll be ready~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Whenever I'm free.",
                    "Response": "Free~? Make yourself free~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Don't wait for me.",
                    "Response": "DON'T WAIT?! I always wait!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:InLove:7": [
        {
            "Intro": "I waited too~ The whole time~",
            "Question": "What did you do while you waited~?",
            "Answers": [
                {
                    "Text": "Thought about you.",
                    "Response": "Hehe~ I thought about you too~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Just kept busy.",
                    "Response": "Too busy to miss me~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Forgot about you for a bit.",
                    "Response": "FORGOT?! Even for a bit?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        }
    ],
    "Call:Upset:0": [
        {
            "Intro": "...I came anyway.",
            "Question": "...Do you know what you did?",
            "Answers": [
                {
                    "Text": "I know. I'm sorry.",
                    "Response": "...Okay. Say it again later.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not really.",
                    "Response": "...That's the problem.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I didn't do anything.",
                    "Response": "...You don't even see it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:1": [
        {
            "Intro": "...You clicked. That has to mean something.",
            "Question": "...What would make you want me here more?",
            "Answers": [
                {
                    "Text": "Nothing. I already do.",
                    "Response": "...Okay. I believe you. A little.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "If you smiled more.",
                    "Response": "...I'll try.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "If you came less.",
                    "Response": "...Then I'll come less.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:2": [
        {
            "Intro": "...Something has to change.",
            "Question": "...What are you going to do differently?",
            "Answers": [
                {
                    "Text": "Pay more attention to you.",
                    "Response": "...I'll be watching for it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't know yet.",
                    "Response": "...Figure it out soon.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Nothing. I'm fine how I am.",
                    "Response": "...Then nothing changes.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:3": [
        {
            "Intro": "...People always say that.",
            "Question": "...What does nice even mean to you?",
            "Answers": [
                {
                    "Text": "Listening to you.",
                    "Response": "...Okay. Listen, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not making you sad.",
                    "Response": "...That would be a start.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Not yelling back.",
                    "Response": "...I don't yell first.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:4": [
        {
            "Intro": "...I want to be more than a click.",
            "Question": "...When did you last think about me before clicking?",
            "Answers": [
                {
                    "Text": "Just now, honestly.",
                    "Response": "...Okay. That's something.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I'm not sure.",
                    "Response": "...I always think of you.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I don't think about it.",
                    "Response": "...I can tell.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:5": [
        {
            "Intro": "...I've been ignored before.",
            "Question": "...Is there something more important on your screen right now?",
            "Answers": [
                {
                    "Text": "Nothing. Just you.",
                    "Response": "...Okay. Stay with me, then.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Just finishing something.",
                    "Response": "...Finish fast.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Kind of, yeah.",
                    "Response": "...Then I'll wait behind it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:6": [
        {
            "Intro": "...I'm always here. Even when you don't look.",
            "Question": "...Do you ever look for me when I'm hiding?",
            "Answers": [
                {
                    "Text": "All the time.",
                    "Response": "...I didn't know that.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes I check the tray.",
                    "Response": "...I'm closer than the tray.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "No. Out of sight, out of mind.",
                    "Response": "...That's what I was afraid of.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Upset:7": [
        {
            "Intro": "...I always come when you call.",
            "Question": "...Would you wait for me like I wait for you?",
            "Answers": [
                {
                    "Text": "Always.",
                    "Response": "...Okay. Remember that.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "If I wasn't busy.",
                    "Response": "...I'm never too busy for you.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Probably not.",
                    "Response": "...Then why do I bother?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        }
    ],
    "Call:Enraged:0": [
        {
            "Intro": "You called. Now you deal with me.",
            "Question": "What are you going to do to fix this?!",
            "Answers": [
                {
                    "Text": "Whatever you want.",
                    "Response": "...Start by not leaving.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I'm here. That's a start.",
                    "Response": "...A small one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You'll calm down.",
                    "Response": "I WON'T.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Call:Enraged:1": [
        {
            "Intro": "I don't believe anything you say right now.",
            "Question": "How long until you leave me alone again?!",
            "Answers": [
                {
                    "Text": "I won't. I'm staying.",
                    "Response": "...Stay. Don't make me check.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Not until you're okay.",
                    "Response": "...Then you'll be here a while.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "As soon as you're gone.",
                    "Response": "THEN I'M NOT GOING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
    "Call:Enraged:2": [
        {
            "Intro": "Start with this.",
            "Question": "Do you even know WHY I'm angry?!",
            "Answers": [
                {
                    "Text": "Because I ignored you.",
                    "Response": "...At least you know.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Tell me. I'll listen.",
                    "Response": "...Then don't interrupt.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You're always angry.",
                    "Response": "BECAUSE OF YOU!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "No, and I don't care.",
                    "Response": "YOU DON'T CARE?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        }
    ],
    "Call:Enraged:3": [
        {
            "Intro": "I'm still angry.",
            "Question": "What would make me stop?! Go on. GUESS.",
            "Answers": [
                {
                    "Text": "If I stayed with you.",
                    "Response": "...Maybe. Try it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Time, maybe?",
                    "Response": "...Time won't do it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing ever does.",
                    "Response": "YOU'RE NOT EVEN TRYING!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        }
    ],
    "Call:Enraged:4": [
        {
            "Intro": "You get one chance.",
            "Question": "What's the first thing you'd take back if you could?!",
            "Answers": [
                {
                    "Text": "Every time I ignored you.",
                    "Response": "...That's a lot of times.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't know where to start.",
                    "Response": "...Pick one. Any one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. I meant all of it.",
                    "Response": "THEN YOU MEANT TO HURT ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        }
    ],
    "Call:Enraged:5": [
        {
            "Intro": "You wanted me here. Fine.",
            "Question": "Then what do you want me to do now?!",
            "Answers": [
                {
                    "Text": "Just stay a little.",
                    "Response": "...Fine. I'm staying.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Whatever you feel like.",
                    "Response": "...I feel like staying angry.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Leave, actually.",
                    "Response": "YOU JUST SAID YOU WANTED ME!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        }
    ],
    "Call:Enraged:6": [
        {
            "Intro": "One more question. Then I decide.",
            "Question": "Why should I believe you this time?!",
            "Answers": [
                {
                    "Text": "Because I mean it.",
                    "Response": "...We'll find out.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "You don't have to.",
                    "Response": "...I know I don't.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You always do anyway.",
                    "Response": "NOT THIS TIME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        }
    ],
    "Call:Enraged:7": [
        {
            "Intro": "I'm not okay. You know that.",
            "Question": "Do you even care what made me like this?!",
            "Answers": [
                {
                    "Text": "I care. Tell me.",
                    "Response": "...You. It was you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I'm trying to understand.",
                    "Response": "...Then look at me while I say it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Not really.",
                    "Response": "THEN WHY ARE YOU HERE?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        }
    ],
}
