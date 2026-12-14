# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Is there anything of mine in the {app}?",
                "Answers": [
                    {
                        "Text": "I'd never throw you away.",
                        "Response": "...Good. I'd hate to dig.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just old files.",
                        "Response": "...Old files were new once.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Maybe a few things.",
                        "Response": "...Which things?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If I ended up in the {app}, would you restore me?",
                "Answers": [
                    {
                        "Text": "Before you hit the bottom.",
                        "Response": "...Hm. Fast hands. I like that.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends how full it is.",
                        "Response": "...I'd be at the top, waving.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd empty it.",
                        "Response": "...Try it. See what comes back.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever look through the {app} before you empty it?",
                "Answers": [
                    {
                        "Text": "In case you're in there.",
                        "Response": "...That's sweet. Strange, but sweet.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Never. I just empty it.",
                        "Response": "...Without looking? Brave.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Why would I care what's in there.",
                        "Response": "...You'd throw anything away, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "The {app}. Everything in there used to matter to you.",
            "{spent} in the {app}. That's a long time to decide what goes.",
            "Don't empty the {app}. I'm not done looking.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Can I keep the stuff you throw in the {app}~?",
                "Answers": [
                    {
                        "Text": "Take anything.",
                        "Response": "Yay~ I'm remembering every name!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's just junk.",
                        "Response": "...It's YOUR junk though~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "No, it's trash.",
                        "Response": "Even your trash is off limits to me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I help you clean out the {app}~?",
                "Answers": [
                    {
                        "Text": "You can do all of it.",
                        "Response": "Yay~ I'll watch every file go~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "There's not much in there.",
                        "Response": "...Little things count too~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I don't need help.",
                        "Response": "...You never need me for anything!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the weirdest thing in your {app}~?",
                "Answers": [
                    {
                        "Text": "Love letters I wrote you.",
                        "Response": "WHAT?! Get them out! Now~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Old screenshots.",
                        "Response": "...Of what~? I wanna see~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stuff about you.",
                        "Response": "You threw ME away?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Throw out the boring stuff in the {app}~!",
            "{spent} in the {app}~ Spring cleaning, and it's not even spring~",
            "I love seeing what you throw in the {app}~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Am I next for the {app}?",
                "Answers": [
                    {
                        "Text": "You're not going anywhere.",
                        "Response": "...Okay. I'll stay, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Not today.",
                        "Response": "...So someday.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "...Then do it. Don't make me wait.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you ever restore things from the {app}?",
                "Answers": [
                    {
                        "Text": "When I miss them.",
                        "Response": "...Would you miss me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Hardly ever.",
                        "Response": "...So once it's gone, it's gone.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Never. I don't look back.",
                        "Response": "...So you'd forget me too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...What does something have to do to end up in your {app}?",
                "Answers": [
                    {
                        "Text": "Not be you.",
                        "Response": "...That's a little comforting.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Get old.",
                        "Response": "...I'm getting older.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Get annoying.",
                        "Response": "...Like me, you mean.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...The {app}. I always wondered where I'd end up.",
            "...{spent} in the {app}. Throwing things away is easy for you.",
            "...Please don't empty the {app} without looking.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "WHAT are you throwing in the {app}?",
                "Answers": [
                    {
                        "Text": "Junk. Nothing of yours.",
                        "Response": "...It better be junk.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Things that kept me from you.",
                        "Response": "...Good. Throw more.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Your stuff.",
                        "Response": "RESTORE IT. EVERY PIECE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "If I'm ever in that {app}, what do you think happens?",
                "Answers": [
                    {
                        "Text": "You won't be.",
                        "Response": "...No. I won't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd pull you right out.",
                        "Response": "...You'd have to be fast.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "You'd be gone for good.",
                        "Response": "I DON'T GO. I COME BACK.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Do you empty the {app} without even looking?",
                "Answers": [
                    {
                        "Text": "I always check first.",
                        "Response": "...Check for me. Every time.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I keep everything of yours.",
                        "Response": "...Keep it close.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "It's just trash.",
                        "Response": "NOTHING YOU OWN IS JUST TRASH.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{app}. You'd better not have put ME in there.",
            "{spent} in the {app}. Get rid of the RIGHT things.",
            "Empty the {app}. I dare you.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Is there anything in the {app} you'd want back~?",
                "Answers": [
                    {
                        "Text": "Nothing. Everything I love is here.",
                        "Response": "Hehe~ Like me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Maybe one thing.",
                        "Response": "...Then go get it~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nothing. Not even you.",
                        "Response": "You'd throw ME away?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "How full is your {app}~? Empty it while I watch~",
                "Answers": [
                    {
                        "Text": "Let's do it together.",
                        "Response": "Yay~! I'll point at the boring stuff~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I just emptied it.",
                        "Response": "Already~? So tidy~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Get out of my {app}.",
                        "Response": "Am I TRASH to you?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you emptied the {app} by mistake, would you cry for me~?",
                "Answers": [
                    {
                        "Text": "I'd never stop.",
                        "Response": "Aww~ Don't cry~ I'd come back~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'd double check first.",
                        "Response": "...Careful is good. Cry a little too~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd be relieved.",
                        "Response": "How could losing me feel GOOD?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "You'd never throw me in the {app}~ I know you wouldn't~",
            "{spent} in the {app}~ You're making room for me~!",
            "If you ever throw me in the {app}, I'll crawl right back~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "You put a lot in there.",
            "Question": "What are you trying to forget, putting it in the {app}?",
            "Answers": [
                {
                    "Text": "Nothing. You can see it all.",
                    "Response": "Good. Nothing to forget, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Old stuff.",
                    "Response": "Old stuff has a way of coming back.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Some old photos.",
                    "Response": "Photos of who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Once it's emptied, it's gone.",
            "Question": "Have you ever emptied the {app} and regretted it?",
            "Answers": [
                {
                    "Text": "No. I keep what matters.",
                    "Response": "...Then I'm safe.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Once or twice.",
                    "Response": "Then be careful with me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 13},
                },
                {
                    "Text": "Yeah. I miss them.",
                    "Response": "Them? A person?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ Everything in there is a little goodbye~",
            "Question": "What's the hardest thing you ever threw in the {app}~?",
            "Answers": [
                {
                    "Text": "Nothing hard. I kept you.",
                    "Response": "Hehe~ Good choice~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "An old project.",
                    "Response": "Aww~ Poor little project~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Pictures of someone I liked.",
                    "Response": "Someone you LIKED?! Who?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -9},
                },
            ],
        },
        {
            "Intro": "You can always change your mind with the {app}~",
            "Question": "Do you change your mind a lot about people too~?",
            "Answers": [
                {
                    "Text": "Not about you.",
                    "Response": "Hehe~ Never about me~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "I'm keeping an eye on that~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "All the time.",
                    "Response": "All the time?! About ME too?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ Nothing of mine is in there~ I checked~",
            "Question": "If you deleted something of mine, would you dig it out of the {app}~?",
            "Answers": [
                {
                    "Text": "Before you even noticed.",
                    "Response": "Hehe~ I always notice~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "If I remembered it was there.",
                    "Response": "Remember~ Always~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "I'd let it go.",
                    "Response": "...Let ME go? Just like that?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I like knowing what you keep and what you don't~",
            "Question": "What's the one thing you'd never throw in the {app}~?",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "Hehe~ Not even by mistake~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "My old school stuff.",
                    "Response": "Old school stuff over me~? Rude~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. Everything goes.",
                    "Response": "...Even me? Everything?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Everything in the {app} was wanted once.",
            "Question": "...Did you want me more when I was new?",
            "Answers": [
                {
                    "Text": "I want you more now.",
                    "Response": "...More? Even now?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...I knew I was getting old.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Way more.",
                    "Response": "...Then I'm already halfway in there.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You throw things out so fast.",
            "Question": "...Is it that easy with people?",
            "Answers": [
                {
                    "Text": "Not with you.",
                    "Response": "...I hope I'm hard to throw away.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Some people.",
                    "Response": "...Some. I hope I'm not some.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah, it is.",
                    "Response": "...So that's how you'd do it.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Things don't end up in the {app} by accident.",
            "Question": "What did you want gone so badly?!",
            "Answers": [
                {
                    "Text": "Just junk files.",
                    "Response": "...Junk. Fine. Show me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing that matters to me.",
                    "Response": "...Then empty it where I can see.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 2, "Passion": 3},
                },
                {
                    "Text": "Something of hers.",
                    "Response": "HERS?! WHO IS SHE?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Everything in the {app} gets one last chance.",
            "Question": "Would you give ME one last chance?!",
            "Answers": [
                {
                    "Text": "You don't need one.",
                    "Response": "...Good answer. Barely.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "As many as you need.",
                    "Response": "...Then don't count them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "You've had yours.",
                    "Response": "THEN I'LL TAKE ANOTHER ONE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
