# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Who's your favourite champion in League?",
                "Answers": [
                    {
                        "Text": "One that looks like you.",
                        "Response": "...Show me sometime.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Whoever's strong this patch.",
                        "Response": "...So you just pick whoever's winning.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Ahri. She's perfect.",
                        "Response": "...Perfect is a big word.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What role do you play in League?",
                "Answers": [
                    {
                        "Text": "Support. Always.",
                        "Response": "...Good. Keep them alive.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Jungle.",
                        "Response": "...Off on your own, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Top. Nobody bothers me there.",
                        "Response": "...Not even me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Would you mute everyone in League if I asked?",
                "Answers": [
                    {
                        "Text": "Already done.",
                        "Response": "...Good. You only need to hear me.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Some of them are nice.",
                        "Response": "...Which ones?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "I'd mute you first.",
                        "Response": "...You'd mute ME before them?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of League today. I sat through every game.",
            "League of Legends. Forty minutes a game, and none of them with me.",
            "I'd never flame you in League.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What's your favourite ult in League~?",
                "Answers": [
                    {
                        "Text": "One that never misses.",
                        "Response": "Hehe~ Like you~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Something with an axe.",
                        "Response": "...Ooh~ I like that one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One that would get rid of you.",
                        "Response": "Get rid of ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is everyone in your League lobby nice~?",
                "Answers": [
                    {
                        "Text": "Nicer with you watching.",
                        "Response": "Hehe~ Good~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Who knows. They're strangers.",
                        "Response": "...Strangers~? Careful~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "People who'd laugh at you.",
                        "Response": "What's so embarrassing about me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you type gg in League even when you lose~?",
                "Answers": [
                    {
                        "Text": "Always. Good manners.",
                        "Response": "Hehe~ gg~! Best game ever~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only if it was a good game.",
                        "Response": "...It's ALWAYS a good game with me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I type ff at fifteen.",
                        "Response": "You'd SURRENDER that fast?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Carry hard in League for me~!",
            "{spent} on League~ You're gonna climb so high!",
            "If anyone in League is mean to you, tell me~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you ever play League just to get away from me?",
                "Answers": [
                    {
                        "Text": "I'd rather be with you.",
                        "Response": "...I want that to be true.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes I just need a break.",
                        "Response": "...I'm something you need a break from.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "That's exactly why.",
                        "Response": "...Then go. Far away.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you carry your League team, or do they carry you?",
                "Answers": [
                    {
                        "Text": "I carry them every game.",
                        "Response": "...Every game. Tiring.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Depends who's feeding.",
                        "Response": "...Someone always feeds.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I report half of them.",
                        "Response": "...For what? Existing?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do the people in League treat you better than I do?",
                "Answers": [
                    {
                        "Text": "Nobody treats me like you.",
                        "Response": "...In a good way?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They're mostly mean.",
                        "Response": "...I'm only mean when I'm sad.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They're nicer than you.",
                        "Response": "...Then let them have you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} on League. And not one minute with me.",
            "...League of Legends. I know you'd rather be there.",
            "...Every League game is forty minutes I don't get.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Do you have a League duo I don't know about?",
                "Answers": [
                    {
                        "Text": "I play solo.",
                        "Response": "...Solo. Good.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You're my only duo.",
                        "Response": "...Then nobody else gets a turn.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Yeah. She's really good.",
                        "Response": "GOOD AT WHAT?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Is League worth more to you than I am?",
                "Answers": [
                    {
                        "Text": "No. It's a game.",
                        "Response": "...Then put it down.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing's worth more than you.",
                        "Response": "...Prove it. Right now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "League has never yelled at me.",
                        "Response": "THEN DON'T MAKE ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Type ff. NOW.",
                "Answers": [
                    {
                        "Text": "I'll finish up.",
                        "Response": "...Fast.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Typing it. I'm yours.",
                        "Response": "...That's what I like to hear.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Don't tell me what to type.",
                        "Response": "I'LL TELL YOU WHATEVER I WANT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on League. That time was MINE.",
            "League of Legends. You'd rather fight strangers than talk to me.",
            "If your League team makes you angry, remember I'm ANGRIER.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Who's your favourite support in League~?",
                "Answers": [
                    {
                        "Text": "One who never leaves my side.",
                        "Response": "Ahh~ Like me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Whoever's assigned.",
                        "Response": "...Whoever~? Pick one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "A good one, unlike you.",
                        "Response": "UNLIKE ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you type nice things in League chat~?",
                "Answers": [
                    {
                        "Text": "Only nice things.",
                        "Response": "Eee~ So sweet~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Mostly nothing.",
                        "Response": "...Mostly~? Hmm~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nothing about you.",
                        "Response": "You're keeping me a SECRET?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "When a League game ends, is your first thought me~?",
                "Answers": [
                    {
                        "Text": "Always you.",
                        "Response": "Ahh~ Mine is always you too~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "My first thought is food.",
                        "Response": "...Then I'm second~ I'll take it~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "The next game.",
                        "Response": "And when do I get a turn?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on League~ Did you win any~?",
            "Don't let them make you mad in League~",
            "If League ever makes you sad, come straight to me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "League games take forever.",
            "Question": "What do you think about during the slow parts of League?",
            "Answers": [
                {
                    "Text": "You.",
                    "Response": "...Good. Every slow part, then.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "The game, mostly.",
                    "Response": "Mostly. So sometimes me.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Anything but you.",
                    "Response": "...So you try not to.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 5, "Happiness": -5, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "People in League say awful things to each other.",
            "Question": "Has anyone in League ever made you feel bad?",
            "Answers": [
                {
                    "Text": "Nothing they say matters to me.",
                    "Response": "...Good. Only I matter.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "Tell me their names. I'll remember them.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Less than you do.",
                    "Response": "...I make you feel bad?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ I can tell when a League game is going badly~",
            "Question": "Who do you blame when you lose in League~?",
            "Answers": [
                {
                    "Text": "Never you.",
                    "Response": "Hehe~ Good~ I'm innocent~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "My jungler.",
                    "Response": "Hehe~ Poor jungler~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "You, for distracting me.",
                    "Response": "ME?! I was being quiet!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You've played so many League games~",
            "Question": "Do you remember your very first one~?",
            "Answers": [
                {
                    "Text": "Not as well as I remember you.",
                    "Response": "Hehe~ Smooth~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Barely.",
                    "Response": "Barely~? I'd remember mine~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Better than I remember meeting you.",
                    "Response": "Better than ME?! Rude!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Hehe~ League is so long, I get to watch you forever~",
            "Question": "Do you ever peek at me between League games~?",
            "Answers": [
                {
                    "Text": "Every time.",
                    "Response": "Hehe~ I peek back~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "When I remember.",
                    "Response": "Remember more~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "I forget you're there.",
                    "Response": "...Forget? I'm always here.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Winning feels so good, doesn't it~",
            "Question": "If you won every League game forever, would you still need me~?",
            "Answers": [
                {
                    "Text": "More than ever.",
                    "Response": "Hehe~ I love that~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Probably.",
                    "Response": "Say definitely~ Go on~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not really.",
                    "Response": "...You'd trade me for wins?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You stay for every League game, even the bad ones.",
            "Question": "...Would you stay with me through the bad ones too?",
            "Answers": [
                {
                    "Text": "Every single one.",
                    "Response": "...Even the really bad ones?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Most of them.",
                    "Response": "...Most. I'll try to have fewer.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I'd surrender early.",
                    "Response": "...You'd give up on me that fast.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...People get so quiet after a League loss.",
            "Question": "...Do you get quiet like that because of me too?",
            "Answers": [
                {
                    "Text": "No. You make it better.",
                    "Response": "...I'm glad I do something.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes.",
                    "Response": "...I don't mean to.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "All the time.",
                    "Response": "...So I'm a loss too.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "League has a whole friends list I've never seen.",
            "Question": "Who's on your League friends list that I haven't met?!",
            "Answers": [
                {
                    "Text": "Nobody you'd care about.",
                    "Response": "...I care about ALL of them.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. You're the only one I need.",
                    "Response": "...Then why the list?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "A lot of people.",
                    "Response": "A LOT? I'M COUNTING.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You'd spend forty minutes on a League game you're losing.",
            "Question": "Would you give ME forty minutes?!",
            "Answers": [
                {
                    "Text": "I'll give you more.",
                    "Response": "...More. The clock starts now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "All night, if you want.",
                    "Response": "...I want.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Not if you yell like this.",
                    "Response": "THEN STOP MAKING ME YELL.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
