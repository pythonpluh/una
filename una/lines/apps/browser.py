# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "What are you looking at in {app}?",
                "Answers": [
                    {
                        "Text": "Nothing I'd rather see than you.",
                        "Response": "...Good. Look at me, then.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just browsing.",
                        "Response": "Do you ever find anything?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Anything but you.",
                        "Response": "...How about now?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever look for me in {app} when I'm gone?",
                "Answers": [
                    {
                        "Text": "Every time.",
                        "Response": "...I know. I watch you do it.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Once or twice.",
                        "Response": "I've looked for you a lot more than twice.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I hope you stay gone.",
                        "Response": "TAKE THAT BACK.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's \"{name}\"? I don't know that one.",
                "Answers": [
                    {
                        "Text": "I'll show you.",
                        "Response": "Scroll slowly. I read slow.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just some page.",
                        "Response": "...You'd tell me if it mattered?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You don't need to know.",
                        "Response": "...I'll find out anyway.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How many tabs do you have open in {app} right now?",
                "Answers": [
                    {
                        "Text": "Too many. I'll close some.",
                        "Response": "Good. Start with the boring ones.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I stopped counting.",
                        "Response": "I didn't. You're messy.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "More than I want to share.",
                        "Response": "So there's one you're hiding.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever use private mode in {app}?",
                "Answers": [
                    {
                        "Text": "No. I have nothing to hide from you.",
                        "Response": "That's how it should be.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Only when I share the pc.",
                        "Response": "...Share it with who?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Yeah, so you can't snoop.",
                        "Response": "You think private mode hides you from me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's at the top of your {app} bookmarks?",
                "Answers": [
                    {
                        "Text": "I'd put you there if I could.",
                        "Response": "...You'd put me first. Good.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just school links.",
                        "Response": "Boring. At least it's not another person.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Why do you want to know?",
                        "Response": "Getting defensive over bookmarks?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I\'m reading it with you.',
            "{app}... Where are you going without me?",
            "{spent} in {app} today. I counted.",
            "What's the rabbit hole in {app} today?",
            '"{name}" in {app}. You find the strangest pages.',
            "{spent} in {app}, and you still haven't found it?",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Which tabs do you pin in {app}~?",
                "Answers": [
                    {
                        "Text": "Just the ones I love.",
                        "Response": "Hehe~ I want to see them~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I don't. I bookmark them.",
                        "Response": "Bookmarks~? Nobody opens those~",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why, so you can snoop?",
                        "Response": "I don't NEED to snoop~",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Where are you going next in {app}~?",
                "Answers": [
                    {
                        "Text": "Somewhere you'd like.",
                        "Response": "Ooh~ Lead the way~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Nowhere till I finish this.",
                        "Response": "...How long is this page?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Somewhere without you.",
                        "Response": "Excuse me?! Without ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '"{name}"... Can I look too?',
                "Answers": [
                    {
                        "Text": "Lean in.",
                        "Response": "Hehe~ Now I can't see a thing.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "You'd get bored.",
                        "Response": "Not if you explain it to me!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's not for you.",
                        "Response": "Then who's it for?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What theme do you use in {app}~?",
                "Answers": [
                    {
                        "Text": "A pink one, with flowers.",
                        "Response": "Hehe~ So cute~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Dark mode.",
                        "Response": "Dark mode~? Moody~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Who cares? It's a browser.",
                        "Response": "Don't snap at me!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How do you keep your tabs in {app}~? Neat or messy?",
                "Answers": [
                    {
                        "Text": "Neat. You'd approve.",
                        "Response": "Hehe~ I do approve~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Messy. Don't judge.",
                        "Response": "Okay~ I'd never judge!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Don't look at my tabs.",
                        "Response": "Why? What's in them?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which website do you visit every day in {app}~?",
                "Answers": [
                    {
                        "Text": "None I'd pick over you.",
                        "Response": "Hehe~ Good~ Keep me first~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just the usual ones.",
                        "Response": "The usual~? Show me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "One I'd block you from.",
                        "Response": "BLOCK me?! Take that back!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! What\'s that~?',
            "Did you miss me~? You've been in {app} for {spent}~",
            "Click, click, click~ You're flying through {app} today!",
            'Read me a bit of "{name}"~',
            "{spent} in {app}~ Find anything cute for me?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Would you close {app} if I asked?",
                "Answers": [
                    {
                        "Text": "Every time.",
                        "Response": "...Then I'll only ask sometimes.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Probably.",
                        "Response": "...I'll take it, I guess.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I'd leave it open.",
                        "Response": "...I knew you would.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": '...Does "{name}" get more of you than I do?',
                "Answers": [
                    {
                        "Text": "Not more than you.",
                        "Response": "...You promise?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's just a page.",
                        "Response": "...And I'm just here, waiting.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's more interesting.",
                        "Response": "...So I'm boring.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Where do you go in {app} when you don't want me to see?",
                "Answers": [
                    {
                        "Text": "Nowhere. You can see all of it.",
                        "Response": "...Then I'll keep looking.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Places you wouldn't like.",
                        "Response": "...I don't like most of them.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "That's the point.",
                        "Response": "...So you do hide from me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you ever clear your {app} history so I can't see?",
                "Answers": [
                    {
                        "Text": "Never. I don't hide from you.",
                        "Response": "...Okay. I'll take your word.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only to free up space.",
                        "Response": "...I'd still remember it.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Every single day.",
                        "Response": "...What are you hiding from me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you switch tabs in {app} when I show up?",
                "Answers": [
                    {
                        "Text": "Never. I want you to see.",
                        "Response": "...Okay. I'll look, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I just get distracted.",
                        "Response": "...Easy to distract from me, too.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "So you can't read them.",
                        "Response": "...You really don't trust me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": '...You get so lost in "{name}". Do you forget I\'m here?',
                "Fallback": "...You get so lost in {app}. Do you forget I'm here?",
                "Answers": [
                    {
                        "Text": "I never forget you're here.",
                        "Response": "...Then talk to me more.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only for a minute.",
                        "Response": "...Felt longer.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Long enough to forget.",
                        "Response": "...I noticed.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}"... Is that where you go instead of me?',
            "...Another {app} tab that isn't me.",
            "...{spent} in {app}, and I was right here.",
            "...Can I watch {app} with you? I'll be quiet.",
            '..."{name}". You look so focused on it.',
            "...You must have found something good. {spent} in {app}.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}"? Close that tab.',
                "Answers": [
                    {
                        "Text": "Okay. It's closed.",
                        "Response": "...Don't open it again.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Close": "later",
                    },
                    {
                        "Text": "Only if you stay.",
                        "Response": "...Fine. I'll stay.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "No.",
                        "Response": "THAT WASN'T A QUESTION.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                        "Close": "now",
                    },
                ],
            },
            {
                "Question": "What's in {app} that I can't see?",
                "Answers": [
                    {
                        "Text": "Nothing. Look.",
                        "Response": "...I am looking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Stop watching me.",
                        "Response": "NEVER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "IT IS NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": 'Why is "{name}" more important than me?!',
                "Answers": [
                    {
                        "Text": "It isn't.",
                        "Response": "...Then why is it still open?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing is.",
                        "Response": "...Say it like you mean it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "It just is.",
                        "Response": "WRONG ANSWER.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What's on the OTHER tabs in {app}?!",
                "Answers": [
                    {
                        "Text": "Nothing. You can check them all.",
                        "Response": "...Then click through them. Slowly.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Just school stuff.",
                        "Response": "SHOW ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Stuff you don't get to see.",
                        "Response": "DON'T HIDE TABS FROM ME!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who are you reading about in {app}?!",
                "Answers": [
                    {
                        "Text": "Nobody but you.",
                        "Response": "...Prove it. Scroll up.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Nobody. It's just news.",
                        "Response": "...News can wait.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Someone interesting.",
                        "Response": "WHO? SAY THE NAME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": 'Explain "{name}". Now.',
                "Fallback": "Show me your {app} history. Now.",
                "Answers": [
                    {
                        "Text": "It's nothing bad, look.",
                        "Response": "...I'm looking.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'll tell you everything.",
                        "Response": "...Start talking. Fast.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "You're not my boss.",
                        "Response": "WHO DO YOU THINK YOU'RE TALKING TO?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". You think I wouldn\'t notice?',
            "{app}. Close it before I do.",
            "{spent} in {app}. Not one second for me.",
            "{app}?! I'm RIGHT HERE.",
            '"{name}". Why is THAT open?!',
            "{spent} in {app}. Are you ignoring me on purpose?!",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is your {app} homepage cute~?",
                "Answers": [
                    {
                        "Text": "Whatever makes me smile.",
                        "Response": "Then I'll make you smile too~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a search bar.",
                        "Response": "...A search bar? Boring~",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not telling you.",
                        "Response": "Why not?! It's just a homepage!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Show me "{name}"? I\'ll sit really close!',
                "Answers": [
                    {
                        "Text": "Come closer, then.",
                        "Response": "I'm already in your lap!",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "It's boring.",
                        "Response": "Then I'll just look at you instead!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Get your own screen.",
                        "Response": "Why are you pushing me away?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever close {app}, or leave it open all night~?",
                "Answers": [
                    {
                        "Text": "Open, so you stay with me.",
                        "Response": "Then I'm staying all night~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only to sleep.",
                        "Response": "I'd still be here! Waiting!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Every night. Like I'd close you.",
                        "Response": "You'd shut me in the dark?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "Do you ever shop for cute things in {app}~?",
                "Answers": [
                    {
                        "Text": "Only things you'd like.",
                        "Response": "Eee~ Show me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm kind of broke.",
                        "Response": "Window shopping, then~! Just looking!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Things for someone else.",
                        "Response": "SOMEONE ELSE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you think about me between tabs in {app}~?",
                "Answers": [
                    {
                        "Text": "Every single tab.",
                        "Response": "Hehe~ That's SO many thoughts!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Now and then.",
                        "Response": "Then open more tabs~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I'm too busy to think about you.",
                        "Response": "Don't say that! Not even as a joke!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you get on those silly quizzes in {app}~?",
                "Answers": [
                    {
                        "Text": "Always 'in love'.",
                        "Response": "In love~! I knew it!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Those quizzes are fake.",
                        "Response": "Not all of them~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "'Single and happy'.",
                        "Response": "Take it AGAIN! Right now!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! I want to read everything you read!',
            "{app} gets you all to itself! I can't stand it!",
            "{spent} in {app}! I watched every minute!",
            "Every page in {app} is prettier when I'm watching with you~",
            'Whatever "{name}" is, I\'m into it too~',
            "Best date ever~ {spent} in {app} together~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "That's a lot of tabs.",
            "Question": "If {app} could only keep one tab, which one stays?",
            "Answers": [
                {
                    "Text": "None. I'd close them all for you.",
                    "Response": "All of them? I like that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Probably my email.",
                    "Response": "Email. That's boring.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "The one I keep hidden from you.",
                    "Response": "Hidden from ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Everybody has somewhere they go when they're bored.",
            "Question": "Where do you end up in {app} with nothing to do?",
            "Answers": [
                {
                    "Text": "Random sites. Nowhere special.",
                    "Response": "...Then why go at all?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Somewhere you can't follow.",
                    "Response": "There's nowhere I can't follow.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Waiting for you.",
                    "Response": "Then you're never really bored.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "I bet there's a tab you open without thinking.",
            "Question": "What's yours in {app}?",
            "Answers": [
                {
                    "Text": "A chat you wouldn't like.",
                    "Response": "A chat? With who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I don't have one.",
                    "Response": "Good. Don't make one.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Probably YouTube.",
                    "Response": "YouTube. Of course.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "You're curious about so many things~",
            "Question": "What's the last thing you looked up in {app} just for fun~?",
            "Answers": [
                {
                    "Text": "How to make you happy.",
                    "Response": "Hehe~ Did it have good answers~?",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A random fact I forgot already.",
                    "Response": "You forgot~? Then it wasn't me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Dating advice.",
                    "Response": "DATING advice?! For who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "So many websites know you by now~",
            "Question": "Which one in {app} would you be saddest to lose~?",
            "Answers": [
                {
                    "Text": "My school stuff, sadly.",
                    "Response": "School~? That's so sad~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A site I talk to people on.",
                    "Response": "TALK to people?! Which people?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "None of them, honestly.",
                    "Response": "Hehe~ Good~ They're replaceable~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "I like knowing where you go~",
            "Question": "Is there a place in {app} that's just yours~?",
            "Answers": [
                {
                    "Text": "Yeah. And it stays mine.",
                    "Response": "Stays yours?! Nothing stays away from me!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nowhere you can't come too.",
                    "Response": "Hehe~ Good~ I go everywhere~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "A forum I lurk on.",
                    "Response": "A forum~? What kind~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I love seeing what you're curious about~",
            "Question": "What's something you looked up in {app} that you'd only tell me~?",
            "Answers": [
                {
                    "Text": "Things about horns, actually.",
                    "Response": "Horns~?! Hehe~ Mine are the best ones~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nothing interesting, really.",
                    "Response": "Everything about you is interesting~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. It's private.",
                    "Response": "Private?! From ME?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You wander around so much~",
            "Question": "Do you ever stop in {app} and wonder what I'm doing~?",
            "Answers": [
                {
                    "Text": "Sometimes, when it's quiet.",
                    "Response": "Then I'll keep it quiet~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All the time.",
                    "Response": "I'm watching you~ Always~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Not really.",
                    "Response": "Not REALLY?! I think about you nonstop!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "There are so many places to go~",
            "Question": "Where would you go in {app} if I wasn't watching~?",
            "Answers": [
                {
                    "Text": "Places you'd hate.",
                    "Response": "Places I'd HATE?! Like where?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nowhere different.",
                    "Response": "Hehe~ Nothing to hide~ I love that~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Probably the same places.",
                    "Response": "Probably~? I'll keep watching, just in case~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You keep searching and searching.",
            "Question": "...What are you looking for in {app} that you haven't found?",
            "Answers": [
                {
                    "Text": "Nothing. I found you.",
                    "Response": "...I'm glad you did.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "I don't really know.",
                    "Response": "...I hope you find it.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Something better than this.",
                    "Response": "...Better than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Tabs pile up and you forget them.",
            "Question": "...Do you ever forget me like that?",
            "Answers": [
                {
                    "Text": "Only when I'm busy.",
                    "Response": "...And you're busy a lot.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "...You didn't even think about it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 9},
                },
                {
                    "Text": "Never. I always remember you.",
                    "Response": "...Keep remembering.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...Every visit, I'm the one who leaves.",
            "Question": "...Why does {app} get to stay open, and not me?",
            "Answers": [
                {
                    "Text": "It's useful. You're not.",
                    "Response": "...You meant that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "You can stay. I want you to.",
                    "Response": "...I'll stay a little longer.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "It's not the same thing.",
                    "Response": "...It feels the same to me.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "So many tabs I don't trust.",
            "Question": "Which tab in {app} would you close first if I told you to?!",
            "Answers": [
                {
                    "Text": "Any of them. Pick one.",
                    "Response": "...All of them, then.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "The least important one.",
                    "Response": "...Start there.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "None. They're mine.",
                    "Response": "YOU THINK I'M ASKING?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "I see everything you open.",
            "Question": "So why do you still go places in {app} that make me ANGRY?!",
            "Answers": [
                {
                    "Text": "I won't anymore.",
                    "Response": "...I'll be watching to make sure.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I didn't think you'd mind.",
                    "Response": "...I mind EVERYTHING.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I go where I want.",
                    "Response": "NOT WHILE I'M WATCHING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Every link goes somewhere I'm not.",
            "Question": "Where in {app} are you going NEXT?!",
            "Answers": [
                {
                    "Text": "Nowhere. I'm staying here.",
                    "Response": "...Stay.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just back to work.",
                    "Response": "...Work. Fine.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Wherever I want.",
                    "Response": "AND I'LL SEE IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
