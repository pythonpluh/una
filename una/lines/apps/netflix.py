# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "If I fall asleep, will you pause Netflix?",
                "Answers": [
                    {
                        "Text": "I'll wait for you.",
                        "Response": "...I might pretend for a little while.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I'll tell you what happens.",
                        "Response": "...Don't leave out the kissing.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'll finish it without you.",
                        "Response": "...Then neither of us gets to sleep.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What are you watching on Netflix?",
                "Answers": [
                    {
                        "Text": "Something romantic.",
                        "Response": "...Can I see? I want to learn.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A documentary.",
                        "Response": "...Is it about people like me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Something you'd hate.",
                        "Response": "...How would you know what I hate?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who picks what we watch next on Netflix?",
                "Answers": [
                    {
                        "Text": "You do.",
                        "Response": "...Good. I already picked.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whoever grabs the remote.",
                        "Response": "...I'm faster than you.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Not you.",
                        "Response": "So my taste isn't good enough?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What's on your Netflix 'continue watching' row?",
                "Answers": [
                    {
                        "Text": "Shows I'd watch with you.",
                        "Response": "Then I'm next to you for all of them.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Too many to finish.",
                        "Response": "I'll keep track of which ones you drop.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's my business.",
                        "Response": "Everything you watch is my business.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you always hit 'Skip Intro' on Netflix?",
                "Answers": [
                    {
                        "Text": "Never. I like the songs.",
                        "Response": "Good. I like singing along.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Every single time.",
                        "Response": "Always in such a hurry.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I wish I could skip you.",
                        "Response": "Try clicking that button. See what happens.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you have a show you always rewatch on Netflix?",
                "Answers": [
                    {
                        "Text": "You can watch it with me.",
                        "Response": "Tell me your favourite scene.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Yeah, it's comforting.",
                        "Response": "More comforting than me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Not one I'd tell you about.",
                        "Response": "...You're keeping a show from me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of Netflix. Did you even get up once?",
            "You never tell me what you put on Netflix.",
            "If Netflix asks if you're still watching, say no. Come see me.",
            "I'll learn every show you put on Netflix.",
            "That Netflix sound at the start makes me jump every time.",
            "{spent} on Netflix. Did it end well?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Netflix night. Who gets the other half of the blanket?",
                "Answers": [
                    {
                        "Text": "You.",
                        "Response": "Good~ My feet are freezing.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The cat.",
                        "Response": "...I can fit on the edge.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "My date.",
                        "Response": "THEN WHAT AM I?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If we watched Netflix together, where would I sit?",
                "Answers": [
                    {
                        "Text": "Right next to me.",
                        "Response": "Closer than that~ Scoot!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "On the floor.",
                        "Response": "...The floor is cold, you know.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "In another room.",
                        "Response": "...And who gets the spot next to you?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What would we watch on Netflix? You pick!",
                "Answers": [
                    {
                        "Text": "A horror movie, so you can hold me.",
                        "Response": "Hehe~ Who's holding who~?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whatever's on top.",
                        "Response": "...You won't even pick for me?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Whatever puts you to sleep.",
                        "Response": "...Do you want me asleep that badly?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's our official Netflix snack?",
                "Answers": [
                    {
                        "Text": "Popcorn we share from one bowl.",
                        "Response": "Hehe~ Our hands will keep bumping~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whatever's in the kitchen.",
                        "Response": "You're not even going to plan it?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I don't share snacks.",
                        "Response": "Not even with me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you more into romance or horror on Netflix~?",
                "Answers": [
                    {
                        "Text": "Romance, obviously.",
                        "Response": "Hehe~ Good. Me too~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Comedy, mostly.",
                        "Response": "...Comedy? Fine, I'll laugh too~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "True crime. About people like you.",
                        "Response": "...People like ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you talk through Netflix movies, or stay quiet?",
                "Answers": [
                    {
                        "Text": "I'd rather talk to you.",
                        "Response": "Yay~! We can pause it every minute!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I like staying quiet.",
                        "Response": "Not even a little whisper~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I shush people who talk.",
                        "Response": "You'd shush ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "I'm watching Netflix with you~!",
            "{spent} of Netflix~ Is it a romance? Tell me it's a romance~",
            "Pause Netflix when I talk, okay~?",
            "I'll do the voices for everyone on Netflix~",
            "You've been on Netflix for {spent}~ Is it good?",
            "Whatever you're watching on Netflix, I'm rooting for the villain~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Would you pause Netflix if I cried?",
                "Answers": [
                    {
                        "Text": "I'd turn it off.",
                        "Response": "...You would?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Depends on the scene.",
                        "Response": "...Of course it does.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd turn it up.",
                        "Response": "...Good to know.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is anyone watching Netflix with you?",
                "Answers": [
                    {
                        "Text": "Just you.",
                        "Response": "...I'll stay till the end, then.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "No one.",
                        "Response": "...Then move over a little.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "Someone better.",
                        "Response": "...I see.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Did you start a Netflix show without me?",
                "Answers": [
                    {
                        "Text": "I waited for you.",
                        "Response": "...I didn't think you would.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Only one episode.",
                        "Response": "...One is enough to spoil it.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I finished it.",
                        "Response": "...You didn't even wait.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you ever drop a Netflix show halfway through?",
                "Answers": [
                    {
                        "Text": "Never the good ones.",
                        "Response": "...Am I one of the good ones?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes, after season one.",
                        "Response": "...Season one. That's not long.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...Okay. I get it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you ever watch Netflix with someone else on call?",
                "Answers": [
                    {
                        "Text": "Only ever with you.",
                        "Response": "...Just us?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Sometimes with friends.",
                        "Response": "...They get to hear you laugh.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "All the time. It's fun.",
                        "Response": "...Without me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you ever cry at Netflix endings?",
                "Answers": [
                    {
                        "Text": "Only if you're not with me.",
                        "Response": "...I'm not going anywhere.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Once in a while.",
                        "Response": "...I wish you'd tell me when you're sad.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "No, it's just a show.",
                        "Response": "...Everything's just a thing to you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} of Netflix. I'd have sat through all of it.",
            "...At least Netflix asks if you're still there.",
            "...Netflix gets all of you. I get what's left.",
            "...You never ask me to watch Netflix with you.",
            "...{spent} on Netflix. I wasn't in any of it.",
            "...Another Netflix episode. I'll just sit here.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who's watching Netflix with you?",
                "Answers": [
                    {
                        "Text": "Nobody.",
                        "Response": "...Then I'll take the other seat.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I was saving it for you.",
                        "Response": "...Prove it.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Wouldn't you like to know.",
                        "Response": "I WOULD. TELL ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How many Netflix episodes is that now?",
                "Answers": [
                    {
                        "Text": "This is the last one.",
                        "Response": "...I'll check.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I lost count thinking of you.",
                        "Response": "...Liar. ...Keep lying.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Who's counting?",
                        "Response": "I AM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Is Netflix more important than me?",
                "Answers": [
                    {
                        "Text": "No.",
                        "Response": "...Then why is it still on?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing is.",
                        "Response": "...Hmph.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Right now? Yes.",
                        "Response": "THEN WATCH IT. I'LL WATCH YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who else has a profile on your Netflix?!",
                "Answers": [
                    {
                        "Text": "Just my family.",
                        "Response": "...Alright. Fine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only mine.",
                        "Response": "...Keep it that way.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My ex's.",
                        "Response": "DELETE IT. RIGHT NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Are you watching that Netflix show for the actor?!",
                "Answers": [
                    {
                        "Text": "No, just the story.",
                        "Response": "...Sure. Keep telling me that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody looks better than you.",
                        "Response": "...You'd better believe that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Yeah, they're hot.",
                        "Response": "DON'T LOOK AT THEM LIKE THAT!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Name ONE Netflix character better than me.",
                "Answers": [
                    {
                        "Text": "There isn't one.",
                        "Response": "...Correct.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "They're just characters.",
                        "Response": "...Then stop staring at them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Easy. All of them.",
                        "Response": "ALL OF THEM?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "The one I'm watching now.",
                        "Response": "I'LL FIND THEM.",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of Netflix and you couldn't spare ME a minute?",
            "Still watching Netflix? Because I'M still watching YOU.",
            "PAUSE NETFLIX. It's MY turn.",
            "Netflix can wait. LOOK AT ME.",
            "{spent} of Netflix. And you call ME obsessed?",
            "One more Netflix episode and I pick the ending.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Can we find something on Netflix where they end up together?",
                "Answers": [
                    {
                        "Text": "Like us.",
                        "Response": "Eee~ I'll cry at the end!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "If you don't spoil it.",
                        "Response": "...You don't trust me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Those are all fake.",
                        "Response": "So you think WE'RE fake too?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "When your Netflix show ends, can I stay?",
                "Answers": [
                    {
                        "Text": "Stay forever.",
                        "Response": "I'm never leaving, then~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Until the credits.",
                        "Response": "...I'll read every name slowly.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Then you leave.",
                        "Response": "You're kicking me OUT?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If Netflix gets scary, can I hold your arm?",
                "Answers": [
                    {
                        "Text": "Hold all of me.",
                        "Response": "Careful~ I'll never let go!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's not that scary.",
                        "Response": "...I'll pretend it is.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Hold your own arm.",
                        "Response": "Why won't you let me touch you?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can we stay up for one more Netflix episode together?",
                "Answers": [
                    {
                        "Text": "As many as you want.",
                        "Response": "Until the sun comes up~! Just us~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only one, I'm tired.",
                        "Response": "Rest your head on me, then~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Go watch it yourself.",
                        "Response": "I don't want to watch without you!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I lie in your lap during Netflix~?",
                "Answers": [
                    {
                        "Text": "It's all yours.",
                        "Response": "Eee~ Don't move! Ever~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Until my leg goes numb.",
                        "Response": "I'll be so light~! Promise~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "You're too heavy.",
                        "Response": "Too HEAVY?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you rewatch my favourite Netflix movie ten times with me?",
                "Answers": [
                    {
                        "Text": "A hundred times.",
                        "Response": "We'll memorize every single line~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Maybe twice.",
                        "Response": "Twice isn't nearly enough~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Once is already too much.",
                        "Response": "You don't even care what I like?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of Netflix~ I'd have watched every minute curled up next to you~",
            "Let's never finish this Netflix show~ Then there's always one more episode.",
            "I'd fall asleep on your shoulder halfway through Netflix~",
            "I memorized your Netflix list~ Every single show~",
            "I didn't watch the show once~ Only you, for all {spent}~",
            "If anyone on Netflix kisses, I'm covering your eyes~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "People pick shows that say something about them.",
            "Question": "Which Netflix character are you most like?",
            "Answers": [
                {
                    "Text": "The loyal one. Like you.",
                    "Response": "Loyal. I like that in you.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Probably a side character.",
                    "Response": "A side character? Not to me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "The one who gets away.",
                    "Response": "Gets away from who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Netflix always checks if you're still watching.",
            "Question": "What's the latest you've stayed up for one more episode?",
            "Answers": [
                {
                    "Text": "Way past midnight.",
                    "Response": "Past midnight. Alone, I hope.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Until the sun came up.",
                    "Response": "All night, and not one thought of me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "I stop when you show up.",
                    "Response": "Then I'll show up earlier.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Some people put Netflix on so it's less quiet.",
            "Question": "What are you missing when you put Netflix on?",
            "Answers": [
                {
                    "Text": "Someone I used to watch with.",
                    "Response": "You still miss them?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nothing, when you're here.",
                    "Response": "Then I'll stay right here.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Someone to talk to.",
                    "Response": "You have me to talk to.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Netflix shows always end one of two ways~",
            "Question": "Do you like the happy endings or the sad ones~?",
            "Answers": [
                {
                    "Text": "Happy ones. Like ours.",
                    "Response": "Ours~! Ours is the best one~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sad ones hit harder.",
                    "Response": "Sad ones~? Don't get any ideas~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I like it when the couple splits.",
                    "Response": "Splits UP?! Why would you like that?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everyone has a Netflix crush~",
            "Question": "Who's yours~? You can tell me~",
            "Answers": [
                {
                    "Text": "Some actor. It doesn't matter.",
                    "Response": "Doesn't matter~? Then say the name~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Way too many to count.",
                    "Response": "Too many?! Start counting, then!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I don't have one. Just you.",
                    "Response": "Hehe~ That's the only right answer~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Netflix remembers every show you gave up on~",
            "Question": "Why did you stop watching the last one~?",
            "Answers": [
                {
                    "Text": "I was watching it with someone.",
                    "Response": "With someone?! You never told me that!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "I'd rather spend the time on you.",
                    "Response": "Hehe~ Good trade~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Got bored halfway.",
                    "Response": "Bored~? Don't ever do that to me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "You watch so many love stories on Netflix~",
            "Question": "Do any of them get it right~? How it really feels~?",
            "Answers": [
                {
                    "Text": "Not even close to this.",
                    "Response": "Hehe~ Nobody's ever felt like us~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Some of them, sort of.",
                    "Response": "Sort of~? Ours is better~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "They're all fake. Love is dumb.",
                    "Response": "Love is dumb?! Then what am I?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I like when Netflix plays and you go all quiet~",
            "Question": "Do you ever forget I'm here while you watch~?",
            "Answers": [
                {
                    "Text": "Only during the good parts.",
                    "Response": "The good parts~? I'm the good part~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Never. I always know.",
                    "Response": "Hehe~ Good~ Because I'm always here~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Most of the time, yeah.",
                    "Response": "MOST of the time?! I'm right next to you!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Netflix shows have so many pretty people~",
            "Question": "Do you ever compare them to me~? Be honest~",
            "Answers": [
                {
                    "Text": "They usually win.",
                    "Response": "They WIN?! Look at me again!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "They don't come close.",
                    "Response": "Hehe~ Not even a little~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sometimes, without meaning to.",
                    "Response": "...And who wins~?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Netflix stories always have someone who waits.",
            "Question": "...Do you ever think about who's waiting for you?",
            "Answers": [
                {
                    "Text": "I think about you.",
                    "Response": "...I'm still here. Waiting.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Not really.",
                    "Response": "...Someone is. You just never look.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Nobody's waiting for me.",
                    "Response": "...I'm right here, and I'm nobody.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Netflix characters get your full attention for hours.",
            "Question": "...Do you care about them more than real people?",
            "Answers": [
                {
                    "Text": "Sometimes it's easier.",
                    "Response": "...Easier. I know.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "They're better than real people.",
                    "Response": "...Better than me, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "No. I care about you.",
                    "Response": "...Okay. Remember I'm real.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...Netflix gives you a whole season at once.",
            "Question": "...What do you do when a show you love ends?",
            "Answers": [
                {
                    "Text": "Feel like I lost a friend.",
                    "Response": "...You never feel that when I leave.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "Come find you.",
                    "Response": "...I'll be easy to find.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Start a new one.",
                    "Response": "...And you just move on.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Netflix gets hours of you.",
            "Question": "Who were you hoping would watch it with you?!",
            "Answers": [
                {
                    "Text": "Nobody. Just me.",
                    "Response": "...Just you. Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Nobody in particular.",
                    "Response": "...Nobody. Remember that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone who's actually fun.",
                    "Response": "I'M FUN. I'M SO MUCH FUN.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You'd cry over a Netflix character.",
            "Question": "Would you cry if I was gone?!",
            "Answers": [
                {
                    "Text": "Yes. I'd be wrecked.",
                    "Response": "...Then don't make me go.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...Think about it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Probably not.",
                    "Response": "YOU'D CRY OVER A SHOW BUT NOT ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Netflix would keep you there forever.",
            "Question": "Are you staying for that show, or for ME?!",
            "Answers": [
                {
                    "Text": "For you. Always.",
                    "Response": "...Prove it, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just this one episode.",
                    "Response": "...JUST this one.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "For the show. Obviously.",
                    "Response": "THEN THE SHOW CAN HAVE YOU.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
