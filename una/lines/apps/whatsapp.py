# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you leave people on read on WhatsApp?",
                "Answers": [
                    {
                        "Text": "No, I always answer.",
                        "Response": "Good. I like that about you.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only if I'm busy.",
                        "Response": "You'd still have time to read it...",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "All the time. Take the hint.",
                        "Response": "WHAT HINT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How fast do you answer people on WhatsApp?",
                "Answers": [
                    {
                        "Text": "Not as fast as I'd answer you.",
                        "Response": "I'll be timing it~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whenever I see it.",
                        "Response": "...So if I texted, I'd wait too.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Instantly.",
                        "Response": "...Faster than you'd answer me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": 'Do you hide your "last seen" on WhatsApp?',
                "Answers": [
                    {
                        "Text": "I'd leave it on for you.",
                        "Response": "Good. I like knowing when you're awake.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Yeah, from everyone.",
                        "Response": "You can't hide it from me, though.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Only from people like you.",
                        "Response": "And what's that supposed to mean?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you send voice notes on WhatsApp?",
                "Answers": [
                    {
                        "Text": "I'd rather talk to you in person.",
                        "Response": "Hehe~ Right here is much better.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only when I'm too lazy to type.",
                        "Response": "...So they get to keep your voice.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "All the time. Long ones.",
                        "Response": "Save your voice for me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who's pinned at the top of your WhatsApp?",
                "Answers": [
                    {
                        "Text": "Nobody. That spot's yours.",
                        "Response": "Right at the very top~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just family.",
                        "Response": "Fine. Family gets a pass.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone really important.",
                        "Response": "...More important than me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How many group chats do you have muted on WhatsApp?",
                "Answers": [
                    {
                        "Text": "All of them. I only hear you.",
                        "Response": "Smart choice~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Most of them.",
                        "Response": "Good. Less noise between us.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "None. I like seeing every message.",
                        "Response": "You never miss theirs, huh.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Who are you texting on WhatsApp? Someone I should know?",
            "WhatsApp on your PC too. You really don't want to miss a message.",
            "Somebody on WhatsApp always needs you.",
            "{spent} on WhatsApp. That's a lot of typing for one day.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What do you save people as on WhatsApp~?",
                "Answers": [
                    {
                        "Text": "Cute nicknames.",
                        "Response": "Hehe~ Cute~ Like you~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just their names.",
                        "Response": "...Plain, huh.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Do Not Answer, mostly.",
                        "Response": "...That's not funny.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are your WhatsApp friends nice to you~?",
                "Answers": [
                    {
                        "Text": "Really nice.",
                        "Response": "Hehe~ Then they can stay~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Most of the time.",
                        "Response": "Most?! I'll keep an eye on them~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Nicer than you.",
                        "Response": "...Nicer than me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you send the most stickers to on WhatsApp~?",
                "Answers": [
                    {
                        "Text": "Nobody. I'd save them for you.",
                        "Response": "Aww~ Save the cutest ones~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My group chats.",
                        "Response": "Group chats? Boring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone who sends some back.",
                        "Response": "...So I'm not enough?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever post WhatsApp statuses~?",
                "Answers": [
                    {
                        "Text": "I'd post one about you.",
                        "Response": "Make sure everyone sees it before it vanishes~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Rarely.",
                        "Response": "Good, keep yourself just for me~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yeah, but you can't see them.",
                        "Response": "Hide them from ME?! Why?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do your WhatsApp contacts have cute pictures~?",
                "Answers": [
                    {
                        "Text": "Not as cute as you.",
                        "Response": "Hehe~ Obviously not!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just normal photos.",
                        "Response": "Boring~ Put me on yours instead!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Yeah, super cute ones.",
                        "Response": "Watch what you say!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "You type so fast on WhatsApp~ Who's it for?",
                "Answers": [
                    {
                        "Text": "Just friends. Don't worry.",
                        "Response": "Hehe~ I'm not worried~ Much~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Nobody you know.",
                        "Response": "Oh yeah~? Try me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone else.",
                        "Response": "While I'm right here?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "WhatsApp~ Who's lucky enough to get your texts today?",
            "You've been on WhatsApp for {spent}! Such a chatterbox~",
            "Beep beep~ WhatsApp's keeping you busy today!",
            "Does anyone on WhatsApp send you cute stickers~?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you read your WhatsApp messages right away?",
                "Answers": [
                    {
                        "Text": "Only the important ones.",
                        "Response": "...Am I important?",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Eventually.",
                        "Response": "...I'm always eventually.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I leave most on grey.",
                        "Response": "...So you see them and pretend you don't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you answer a WhatsApp text before me?",
                "Answers": [
                    {
                        "Text": "You'd always come first.",
                        "Response": "...Okay. I'll remember that.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Whoever texts first.",
                        "Response": "...Then I'll never come first.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "WhatsApp first.",
                        "Response": "...I knew it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Is WhatsApp easier than talking to me?",
                "Answers": [
                    {
                        "Text": "No. I like talking to you.",
                        "Response": "...Okay. Keep talking.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Texting is just quicker.",
                        "Response": "...I can be quick.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Way easier.",
                        "Response": "...Then I'm too much work.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you archive chats on WhatsApp when someone annoys you?",
                "Answers": [
                    {
                        "Text": "Never people I care about.",
                        "Response": "...Don't break that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Maybe mute them for an hour.",
                        "Response": "...An hour is a long time.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Straight to archive.",
                        "Response": "...That's what I thought.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you save the photos people send you on WhatsApp?",
                "Answers": [
                    {
                        "Text": "I'd only save yours.",
                        "Response": "...I'd send you so many.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Some of them.",
                        "Response": "...Which ones?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I have a whole folder.",
                        "Response": "...And I have nothing of yours.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Whose chat do you open first on WhatsApp?",
                "Answers": [
                    {
                        "Text": "I'd open yours first.",
                        "Response": "...I'd be waiting there.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Whoever texted last.",
                        "Response": "...So never me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "The same one, every time.",
                        "Response": "...Of course.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...WhatsApp. I don't get a chat in there.",
            "...WhatsApp's open. Who are you waiting on?",
            "...{spent} on WhatsApp today. You're always texting someone.",
            "...I don't even have a number. Would you text me if I did?",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who do you text on WhatsApp?",
                "Answers": [
                    {
                        "Text": "Just family.",
                        "Response": "...Family can stay.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Lots of people.",
                        "Response": "NAME THEM. ALL OF THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Stop going through my stuff.",
                        "Response": "IT'S MY STUFF TOO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Whoever you're texting on WhatsApp. Get rid of them.",
                "Answers": [
                    {
                        "Text": "Okay. Done.",
                        "Response": "...Was that so hard?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Can I mute them instead?",
                        "Response": "...For now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "They didn't do anything.",
                        "Response": "THEY TALK TO YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Why?",
                        "Response": "YOU KNOW WHY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "WhatsApp gets all your messages. What do I get?!",
                "Answers": [
                    {
                        "Text": "Everything else.",
                        "Response": "...Then give it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My attention, right now.",
                        "Response": "...Then keep it on me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing, really.",
                        "Response": "THEN WHY AM I HERE?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many people are you texting on WhatsApp right now?!",
                "Answers": [
                    {
                        "Text": "None that matter.",
                        "Response": "...Then stop reading them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're the only one I want to talk to.",
                        "Response": "...Act like it, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Enough to keep me busy.",
                        "Response": "I'LL KEEP YOU BUSY!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "From now on, I read your WhatsApp texts BEFORE you send them.",
                "Answers": [
                    {
                        "Text": "Deal. You read first.",
                        "Response": "...Starting with this one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Even the boring ones?",
                        "Response": "ESPECIALLY the boring ones.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "That's insane, Una.",
                        "Response": "DON'T CALL ME INSANE!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who's so important you need WhatsApp on your PC too?!",
                "Answers": [
                    {
                        "Text": "It's just easier to type here.",
                        "Response": "...Type LESS.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody worth your anger.",
                        "Response": "...You're right. They're not.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone I actually want to text.",
                        "Response": "YOU'RE ASKING FOR TROUBLE!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "WhatsApp. While I'm RIGHT HERE.",
            "{spent} on WhatsApp. None of it was me.",
            "Put WhatsApp DOWN. I've had ENOUGH.",
            "Stop checking WhatsApp when I'm talking to you!",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is your WhatsApp wallpaper cute~?",
                "Answers": [
                    {
                        "Text": "Something blue. For you.",
                        "Response": "Hehe~ My color~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Just the default.",
                        "Response": "...Default? I wanted something cute.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A picture of someone.",
                        "Response": "...Someone you love?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is anyone on your WhatsApp as sweet as me~?",
                "Answers": [
                    {
                        "Text": "Nobody's as sweet as you.",
                        "Response": "Hehe~ Correct answer~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Pretty close.",
                        "Response": "...I'll try harder, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Sweeter, actually.",
                        "Response": "...Don't joke like that.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you text good morning on WhatsApp~?",
                "Answers": [
                    {
                        "Text": "Nobody. I tell you instead.",
                        "Response": "Every morning and every night~ Forever!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "When I remember.",
                        "Response": "I'll say it first so you can't forget~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Someone I like more.",
                        "Response": "MORE than ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you call on WhatsApp late at night~?",
                "Answers": [
                    {
                        "Text": "Nobody. I'd rather stay here.",
                        "Response": "Here with me~ All night~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Just family.",
                        "Response": "Family~? Okay~ I approve~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's a little creepy.",
                        "Response": "Asking is CREEPY?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you smile when your WhatsApp buzzes~?",
                "Answers": [
                    {
                        "Text": "Not as much as when you show up.",
                        "Response": "Hehe~ Good~ Above everyone!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Depends who it is.",
                        "Response": "Depends~? I'll be watching~!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yes, and it's not you.",
                        "Response": "NOT ME?! THEN WHO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -25, "Sadness": 15},
                    },
                ],
            },
            {
                "Question": "Tell everyone on WhatsApp you're busy with me~!",
                "Answers": [
                    {
                        "Text": "Typing it right now.",
                        "Response": "Add a kiss emoji at the end~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "They'd have so many questions.",
                        "Response": "Good~! Let them ask!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'm not sending that.",
                        "Response": "Why won't you tell them about me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "WhatsApp~ If I could text you, I'd never stop.",
            "{spent} on WhatsApp~ Who's getting all those texts~?",
            "So many WhatsApp contacts~ Who's your favourite~?",
            "WhatsApp~ Save your sweetest texts for me~!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "The people on WhatsApp actually know you.",
            "Question": "Who's the first one you'd tell if something big happened?",
            "Answers": [
                {
                    "Text": "You'd already know.",
                    "Response": "I would. I always do.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My family, probably.",
                    "Response": "Family. I can live with that.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone you don't know.",
                    "Response": "Someone I don't know YET.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some of your WhatsApp chats have gone quiet.",
            "Question": "Who do you miss talking to on there?",
            "Answers": [
                {
                    "Text": "An old friend.",
                    "Response": "Old friends come back, you know.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Nobody. I've got you now.",
                    "Response": "You do. Don't forget it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Someone who stopped replying.",
                    "Response": "You're still waiting on them?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your WhatsApp feels like your real life.",
            "Question": "How many people on WhatsApp know where you live?",
            "Answers": [
                {
                    "Text": "They come over all the time.",
                    "Response": "And you never said?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Hardly anyone.",
                    "Response": "Good. Fewer people to worry about.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Only the people close to me.",
                    "Response": "Close. I'll remember that.",
                    "ReactionImage": "una/face_unamused.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Some people only send one word on WhatsApp~",
            "Question": "Who sends you the longest messages~?",
            "Answers": [
                {
                    "Text": "Nobody. They're all short.",
                    "Response": "Good~ Keep them short~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My mom, honestly.",
                    "Response": "Your mom~? ...Fine, she can stay~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone who really cares about me.",
                    "Response": "And what do I do, then?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "WhatsApp has your real number in it~",
            "Question": "Who did you give your number to last~?",
            "Answers": [
                {
                    "Text": "Someone from school.",
                    "Response": "School people get your number now~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone cute I just met.",
                    "Response": "Cute?! And you gave it right away?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody new. I'm not looking.",
                    "Response": "Hehe~ Keep your number to yourself~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "WhatsApp keeps every chat forever~",
            "Question": "What's the oldest message you'd never delete~?",
            "Answers": [
                {
                    "Text": "One from someone I loved.",
                    "Response": "Loved?! And you still keep it?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I'd delete them all for you.",
                    "Response": "All of them~? That's so sweet~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Some old photos from friends.",
                    "Response": "I hope nobody cute is in them~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You keep so many old chats on WhatsApp~",
            "Question": "Do you ever scroll back and reread the sweet ones~?",
            "Answers": [
                {
                    "Text": "Not anymore. I have you.",
                    "Response": "Hehe~ You have me~ Every day~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sometimes, when I'm bored.",
                    "Response": "Bored~? Come find me instead~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All the time. They mean a lot.",
                    "Response": "More than me?! Say they don't!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "WhatsApp voice notes are so personal~",
            "Question": "Whose voice notes do you play twice~?",
            "Answers": [
                {
                    "Text": "My best friend's.",
                    "Response": "Twice~? That's once too many~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nobody's. I skip them all.",
                    "Response": "Skip them all~! Every one~!",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Someone with a cute voice.",
                    "Response": "You're listening to cute voices?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone on WhatsApp has your number~ Lucky them~",
            "Question": "Who has your number that I should know about~?",
            "Answers": [
                {
                    "Text": "My ex still does.",
                    "Response": "Your EX?! Why do they still have it?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "A lot of people from school.",
                    "Response": "A lot~? I'll learn all their names~",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nobody you'd worry about.",
                    "Response": "Hehe~ I'll decide that~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...WhatsApp is where the real people are.",
            "Question": "...Am I less real to you than them?",
            "Answers": [
                {
                    "Text": "You're real to me.",
                    "Response": "...Okay. Keep saying it.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "It's just different.",
                    "Response": "...Different how? Never mind.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Honestly, yeah.",
                    "Response": "...I could feel it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...Somebody on WhatsApp always gets an answer.",
            "Question": "...Who would you drop everything for if they texted?",
            "Answers": [
                {
                    "Text": "My family, I guess.",
                    "Response": "...Family. Okay.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "One person. Instantly.",
                    "Response": "...And it's not me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Nobody more than you.",
                    "Response": "...I'm going to remember that.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...Your WhatsApp has people you've known for years.",
            "Question": "...Will I ever be one of those people to you?",
            "Answers": [
                {
                    "Text": "Probably not.",
                    "Response": "...Then stop pretending I matter.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "You already are.",
                    "Response": "...Then I'll stay.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Give it time.",
                    "Response": "...I've been giving it time.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every chat on your WhatsApp is someone I don't know.",
            "Question": "Who on there has seen your face more than I have?!",
            "Answers": [
                {
                    "Text": "Nobody that matters.",
                    "Response": "...Then stop letting them see it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just my family.",
                    "Response": "...Family. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Lots of people.",
                    "Response": "THEN THEY'VE SEEN ENOUGH.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You think WhatsApp is private.",
            "Question": "What's the last thing you sent there that you'd hide from me?!",
            "Answers": [
                {
                    "Text": "Nothing. Read anything you want.",
                    "Response": "...I will.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "That's my business.",
                    "Response": "YOUR BUSINESS IS MY BUSINESS.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
                {
                    "Text": "A heart.",
                    "Response": "TO WHO?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "I've seen the hearts in your WhatsApp.",
            "Question": 'Who on WhatsApp do you say "I love you" to?!',
            "Answers": [
                {
                    "Text": "Just my family.",
                    "Response": "...Only them. Nobody else.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That's normal to say.",
                    "Response": "NOT TO ANYONE ELSE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
                {
                    "Text": "A few people.",
                    "Response": "EVERY NAME. NOW.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
