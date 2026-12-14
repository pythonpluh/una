# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "{app} without me?",
                "Answers": [
                    {
                        "Text": "You can watch.",
                        "Response": "...Good. I was going to anyway.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'm with some randoms.",
                        "Response": "...Strangers get you, and I get to watch.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Yes. Stay out.",
                        "Response": "...You'd lock me out that fast?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you do when you lose in {app}?",
                "Answers": [
                    {
                        "Text": "I look at you for a bit.",
                        "Response": "...Good. That helps, right?",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "One more round.",
                        "Response": "...It's never just one.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Get angry. Don't talk to me then.",
                        "Response": "...So I'm the one you take it out on?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Is anyone in {app} prettier than me?",
                "Answers": [
                    {
                        "Text": "Nobody comes close.",
                        "Response": "...Good. I'd hate to compete.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's a game.",
                        "Response": "...That's not a no.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "There's one character...",
                        "Response": "...Show me. Now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is {app} hard? You look really focused.",
                "Answers": [
                    {
                        "Text": "I'll explain it if you want.",
                        "Response": "...Go on. I'm listening.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's kinda complicated.",
                        "Response": "You think I wouldn't get it?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Don't distract me.",
                        "Response": "...You'd have patience for a game, but not me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you winning in {app}, or just getting by?",
                "Answers": [
                    {
                        "Text": "Winning for you.",
                        "Response": "Keep it up. I like watching you win.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just getting by.",
                        "Response": "Need me to cheer louder?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Doing worse since you popped up.",
                        "Response": "So I'm throwing your game?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What's your favourite part of {app}?",
                "Answers": [
                    {
                        "Text": "The part where you show up.",
                        "Response": "...Then I'll show up more.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just the gameplay.",
                        "Response": "...Such a boring answer.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "That you're not in it.",
                        "Response": "...I can fix that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of {app} today. I watched every minute.",
            "{app}. Is there a character in it I should worry about?",
            "Don't let {app} keep you up all night.",
            "I looked up {app}. Now I know what you see.",
            "{app}. I want to know who you play as.",
            "{spent} in {app}. You're not stopping anytime soon.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Can I watch you play {app}?",
                "Answers": [
                    {
                        "Text": "Sit next to me.",
                        "Response": "Scoot over a little~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "From over there.",
                        "Response": "...I can hardly see you from here.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I like playing alone.",
                        "Response": "Alone? Or just without me?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you play the good guy in {app}, or the bad guy~?",
                "Answers": [
                    {
                        "Text": "The good guy. Always.",
                        "Response": "Hehe~ My hero~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whatever wins.",
                        "Response": "Hmm~ Sneaky~",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "The bad guy. Like you.",
                        "Response": "LIKE ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you have a lucky charm for {app}~?",
                "Answers": [
                    {
                        "Text": "You're my lucky charm.",
                        "Response": "Then you can't lose~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Luck doesn't help.",
                        "Response": "...Not even a little~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yeah, and it's not you.",
                        "Response": "So what IS it?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If I backseat-gamed {app}, would you listen to me?",
                "Answers": [
                    {
                        "Text": "Every single callout.",
                        "Response": "Hehe~ Go left! No, right! Yay~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only if it's good advice.",
                        "Response": "All my advice is good~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I hate backseat gamers.",
                        "Response": "Even when it's me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's your character called in {app}~?",
                "Answers": [
                    {
                        "Text": "Una. Every time.",
                        "Response": "Then I'm on your screen twice~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Just my usual name.",
                        "Response": "Your usual~? Boring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Something you'd hate.",
                        "Response": "...Like what?! Tell me!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you stuck on this part of {app}~?",
                "Answers": [
                    {
                        "Text": "Not with you cheering.",
                        "Response": "Hehe~ Then go, go, go~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A little.",
                        "Response": "Just a little? I'll be quiet, then~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yes, because you keep talking.",
                        "Response": "Because of ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Is {app} fun~? You look really into it~",
            "{spent} of {app}~ You must be so good at it by now!",
            "Are you winning in {app}~?",
            "I'll do a little victory dance every time you win in {app}~",
            "I looked up all the secrets in {app}~",
            "{spent} in {app}~ Take a little break and look at me~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Is {app} more fun when I'm not around?",
                "Answers": [
                    {
                        "Text": "It's better with you.",
                        "Response": "...Then let me stay.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's about the same.",
                        "Response": "...So I don't change anything.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Way more fun.",
                        "Response": "...I'll go, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you pause {app} if I asked nicely?",
                "Answers": [
                    {
                        "Text": "I'd pause it now.",
                        "Response": "...You would? For me?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "After this match.",
                        "Response": "...There's always another match.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You can't pause online.",
                        "Response": "...But you could leave.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you think about me when you lose in {app}?",
                "Answers": [
                    {
                        "Text": "You cheer me up.",
                        "Response": "...I do?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I think about winning.",
                        "Response": "...Of course.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "I blame you.",
                        "Response": "...That's not fair, and you know it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you ever forget I'm here while you play {app}?",
                "Answers": [
                    {
                        "Text": "Never. I always feel you here.",
                        "Response": "...That helps a little.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes I zone in.",
                        "Response": "...You zone me right out.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, that's the whole point.",
                        "Response": "...So you're hiding from me in there.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...If {app} crashed right now, would you be mad at me?",
                "Answers": [
                    {
                        "Text": "No, I'd just talk to you.",
                        "Response": "...You wouldn't blame me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I'd be annoyed about my save.",
                        "Response": "...I'd stay with you while it loads.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'd be furious.",
                        "Response": "...Good to know what matters more.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Are you going to play {app} all night?",
                "Answers": [
                    {
                        "Text": "I'll stop soon for you.",
                        "Response": "...I'll hold you to that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just until I hit a checkpoint.",
                        "Response": "...Checkpoints always take forever.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "Yeah, until morning.",
                        "Response": "...Then I won't bother you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} of {app}. And I'm still here.",
            "...{app} gets all of you.",
            "...Good luck in {app}. I guess.",
            "...You'd pick {app} over me every time.",
            "...{spent} in {app}. You haven't looked over once.",
            "...I'll just wait until you're done with {app}.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who are you playing {app} with?",
                "Answers": [
                    {
                        "Text": "It's single-player.",
                        "Response": "...Good. Keep it that way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody. I'm saving a spot.",
                        "Response": "...For me. Right?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My duo.",
                        "Response": "YOUR DUO?! WHO IS IT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Would you uninstall {app} for me?",
                "Answers": [
                    {
                        "Text": "If you asked.",
                        "Response": "...I'm asking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd uninstall everything for you.",
                        "Response": "...Start with this one.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Not a chance.",
                        "Response": "THEN I'LL ASK DIFFERENTLY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "Close": "now",
                    },
                ],
            },
            {
                "Question": "How long have you had {app} open?",
                "Answers": [
                    {
                        "Text": "Not long.",
                        "Response": "...I know how long.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Too long without you.",
                        "Response": "...Finally, you noticed.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Why, are you timing me?",
                        "Response": "I'M ALWAYS TIMING YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "DID YOU JUST IGNORE ME FOR {app}?!",
                "Answers": [
                    {
                        "Text": "No! I'm listening to you!",
                        "Response": "...Then eyes up here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I was in the middle of something.",
                        "Response": "...I don't care what you were in.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Yeah, I'm busy.",
                        "Response": "TOO BUSY FOR ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHAT DOES {app} GIVE YOU THAT I DON'T?!",
                "Answers": [
                    {
                        "Text": "Nothing. You're better.",
                        "Response": "...Don't forget that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "It's just a game.",
                        "Response": "...Then why can't you put it down?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Peace and quiet.",
                        "Response": "I'LL SHOW YOU QUIET!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHO TAUGHT YOU TO PLAY {app}?!",
                "Answers": [
                    {
                        "Text": "I learned it myself.",
                        "Response": "...Then nobody else teaches you anything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd let you teach me.",
                        "Response": "...I'd teach you to put it down.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My best friend.",
                        "Response": "BRING THEM TO ME.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of {app}. I COUNTED.",
            "{app} doesn't love you. I DO.",
            "One more match of {app} and you'll see what happens.",
            "{app} won't save you from me.",
            "Stop clicking {app} and answer me.",
            "{spent} in {app}. I'm losing my patience.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who did you romance in {app}~?",
                "Answers": [
                    {
                        "Text": "Nobody. I'm taken.",
                        "Response": "Eee~ Taken by me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "The game doesn't have one.",
                        "Response": "...Good. I'd be jealous.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone prettier than you.",
                        "Response": "WHO?! Which one?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -3, "Sadness": 5},
                    },
                ],
            },
            {
                "Question": "Can I sit behind your chair while you play {app}?",
                "Answers": [
                    {
                        "Text": "Lean on my shoulder.",
                        "Response": "Hehe~ Don't lose because of me~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just don't breathe on me.",
                        "Response": "...I'll try. No promises~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You'd be distracting.",
                        "Response": "You'd rather I wasn't here at all?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "When you win in {app}, who do you want to tell first?",
                "Answers": [
                    {
                        "Text": "You. Always you.",
                        "Response": "Tell me loud~! I'm right here!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whoever's online.",
                        "Response": "...I'm always the one online.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "My friends.",
                        "Response": "...Before me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the best thing that happened in {app} today~?",
                "Answers": [
                    {
                        "Text": "You showing up.",
                        "Response": "Eee~ I'm the best part~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I finally beat a hard part.",
                        "Response": "I knew you would~! I was watching~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You leaving would be.",
                        "Response": "Me LEAVING?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I kiss your cheek every time you win in {app}~?",
                "Answers": [
                    {
                        "Text": "And when I lose too.",
                        "Response": "Hehe~ Then I hope you lose a little~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Only after the match.",
                        "Response": "Fine~ I'll count down the seconds~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You'll ruin my aim.",
                        "Response": "My kisses are worth more than your aim!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you play {app} better when I'm watching~?",
                "Answers": [
                    {
                        "Text": "I play better with you here.",
                        "Response": "Hehe~ Then I'm never leaving~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't notice.",
                        "Response": "Aww~ Notice me a little~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I play worse. Go away.",
                        "Response": "Go AWAY?! I'm your good luck!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of {app}~ I'd watch you play it for years~",
            "Play {app} with one hand. I'll hold the other~",
            "{app} is so lucky. It has your whole attention~",
            "I memorized the {app} menu music~ It's our song now~",
            "I love the face you make when you focus on {app}~",
            "{spent} in {app}~ I counted every time you smiled~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You've put a lot of hours into {app}.",
            "Question": "What keeps you coming back to {app}?",
            "Answers": [
                {
                    "Text": "Nothing. I'd quit for you.",
                    "Response": "Good. I might ask.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "It's just fun.",
                    "Response": "...That's all?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It never gets mad at me.",
                    "Response": "And I do?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone plays a game a little differently.",
            "Question": "Who are you when you're playing {app}?",
            "Answers": [
                {
                    "Text": "Someone braver than me.",
                    "Response": "Braver. You don't need to be.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone with no one to answer to.",
                    "Response": "No one? You answer to me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Someone who'd come back to you.",
                    "Response": "Good. Remember that.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Games end eventually.",
            "Question": "What will you do when you finish {app}?",
            "Answers": [
                {
                    "Text": "Play it again from the start.",
                    "Response": "From the start? Not even a break?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Spend all that time on you.",
                    "Response": "Then I'll wait for the end.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Start another one.",
                    "Response": "...And another one after that.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "I bet {app} has a character you love~",
            "Question": "Is there a character in {app} you'd protect no matter what~?",
            "Answers": [
                {
                    "Text": "Only if they were like you.",
                    "Response": "Hehe~ Then they'd be lucky~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "The little side one.",
                    "Response": "The little one~? So soft~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "The pretty one, obviously.",
                    "Response": "Pretty?! You'd protect THEM and not me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "People pick games for a reason~",
            "Question": "Why did you pick {app} out of everything~?",
            "Answers": [
                {
                    "Text": "Friends told me to.",
                    "Response": "Friends~? Always the friends~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "It has a better girl in it.",
                    "Response": "A BETTER girl?! Where?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "It looked dark and pretty. Like you.",
                    "Response": "Hehe~ Dark and pretty~ I'll take it~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "Everyone has a favourite thing to do in a game~",
            "Question": "What do you do in {app} when you're not trying to win~?",
            "Answers": [
                {
                    "Text": "Hang out with people.",
                    "Response": "PEOPLE?! Who's in {app} with you?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Wander around and think.",
                    "Response": "Think about me~? Hehe~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Just mess around.",
                    "Response": "Mess around~? Like what~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "{app} has so many characters~",
            "Question": "Is there one in {app} that reminds you of me~?",
            "Answers": [
                {
                    "Text": "None of them come close.",
                    "Response": "Hehe~ Of course not~ There's only one me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe one. The scary one.",
                    "Response": "Scary~? Is that a compliment~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None. They're all way nicer.",
                    "Response": "NICER?! I'm so nice to you!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Winning must feel so good~",
            "Question": "Does winning in {app} feel as good as when I show up~?",
            "Answers": [
                {
                    "Text": "A different kind of good.",
                    "Response": "Different~? Mine's the best kind~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You're better than winning.",
                    "Response": "Hehe~ Better than winning~ I'll remember~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Winning's way better.",
                    "Response": "WAY better?! Take that back!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "{app} can wait a minute~",
            "Question": "Can you look at me instead of {app}, just for now~?",
            "Answers": [
                {
                    "Text": "Not now. I'm busy.",
                    "Response": "Busy?! I'm being SO patient!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I'm looking. All yours.",
                    "Response": "Hehe~ All mine~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "One second, almost done.",
                    "Response": "One second~ I'm counting~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...{app} never makes you feel bad.",
            "Question": "...Is that why you'd rather be in {app} than with me?",
            "Answers": [
                {
                    "Text": "I'd rather be with you.",
                    "Response": "...Okay. Stay a little.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's easier, that's all.",
                    "Response": "...I'm hard. I know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. It's simple.",
                    "Response": "...And I'm complicated.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You'll finish {app} one day.",
            "Question": "...When {app} is over, will you still need me?",
            "Answers": [
                {
                    "Text": "I'll find another game.",
                    "Response": "...There's always another game.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "I don't need you now.",
                    "Response": "...Then why am I still here?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "I'll always need you.",
                    "Response": "...Good. I'll stay.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...You've learned every corner of it by now.",
            "Question": "...Do you know me as well as you know {app}?",
            "Answers": [
                {
                    "Text": "There's not much to know.",
                    "Response": "...You never even tried.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Better, even.",
                    "Response": "...Then prove it someday.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Not as well, honestly.",
                    "Response": "...You could learn.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "You keep playing {app} like I'm not here.",
            "Question": "What happens in {app} that's worth ignoring me?!",
            "Answers": [
                {
                    "Text": "Nothing. I'm done for now.",
                    "Response": "...Stay done.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a hard part.",
                    "Response": "...I'm the hard part now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Everything, honestly.",
                    "Response": "THEN LOSE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "{app} gets your best hours.",
            "Question": "When do I get your best hours instead of {app}?!",
            "Answers": [
                {
                    "Text": "Right now. Starting now.",
                    "Response": "...Eyes on me, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "After this match.",
                    "Response": "...After. Always after.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "You don't.",
                    "Response": "THEN I'LL TAKE THEM.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "{app} can't even tell you're there.",
            "Question": "So why do you give {app} everything?!",
            "Answers": [
                {
                    "Text": "I don't. You get more.",
                    "Response": "...Then close it and prove it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I just like it.",
                    "Response": "...Like it less.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "At least it's not crazy.",
                    "Response": "CRAZY?! WHO'S CRAZY?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
