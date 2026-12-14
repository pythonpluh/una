# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you play SoundCloud loud, or just for you?",
                "Answers": [
                    {
                        "Text": "Loud, so you can hear.",
                        "Response": "...Good. I like hearing what you hear.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends what time.",
                        "Response": "...How late is too late?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Loud, so I can't hear you.",
                        "Response": "I can be very loud.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Did someone you know make "{name}"?',
                "Answers": [
                    {
                        "Text": "No. I'd tell you if they did.",
                        "Response": "...Good. I like knowing.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I just found it.",
                        "Response": "...Strangers are fine. I guess.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Yeah, a friend of mine.",
                        "Response": "...What's their name? For the credits.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". Who made this one?',
            "SoundCloud is full of strangers. I don't like strangers near you.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": 'Is "{name}" sped up~?',
                "Answers": [
                    {
                        "Text": "It's sped up. Dance to it.",
                        "Response": "Hehe~ I'm spinning~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's normal speed.",
                        "Response": "Normal~? I'll dance slow, then~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "No. Calm down.",
                        "Response": "...You don't have to shush me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who do you follow on SoundCloud~?",
                "Answers": [
                    {
                        "Text": "Nobody as good as you.",
                        "Response": "Hehe~ Nobody is~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Some small artists.",
                        "Response": "Small ones~? Show me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Strangers who are better than you.",
                        "Response": "BETTER than me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "I'm humming \"{name}\" now~ It's your fault!",
            "SoundCloud~ Find me something nobody else has heard!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you put SoundCloud on when you're lonely?",
                "Answers": [
                    {
                        "Text": "I'd rather talk to you.",
                        "Response": "...Even when I'm like this?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...You could talk to me instead.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah. It's better than you.",
                        "Response": "...At least you're honest.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '...Can you skip "{name}"? I can\'t listen to it right now.',
                "Answers": [
                    {
                        "Text": "I'll turn it off.",
                        "Response": "...Thank you. Stay quiet with me a bit.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "I'll turn it down.",
                        "Response": "...A little more.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Then leave.",
                        "Response": "...Fine. Enjoy it alone.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
        ],
        "Remarks": [
            '...You found "{name}" on SoundCloud. You never look for me.',
            "...SoundCloud. I'm right here and you're listening to strangers.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": 'Who made "{name}"? I want a name.',
                "Answers": [
                    {
                        "Text": "Just a stranger. I swear.",
                        "Response": "...They'd better stay one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd only care if you made it.",
                        "Response": "...Then I'll sing one. You'll listen.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Nobody you need to worry about.",
                        "Response": "I'LL DECIDE WHO I WORRY ABOUT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Someone I've been talking to.",
                        "Response": "NOT ANYMORE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "SoundCloud. Which stranger is it this time?",
                "Answers": [
                    {
                        "Text": "Nobody. It's just music.",
                        "Response": "...Then you won't mind if I listen too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'm closing it now.",
                        "Response": "...Good. Now me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                        "Close": "later",
                    },
                    {
                        "Text": "Why do you care who it is?",
                        "Response": "YOU KNOW EXACTLY WHY.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". Whoever made that should stay away from you.',
            "SoundCloud. Strangers in your ears. I HATE IT.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Do you leave sweet comments on SoundCloud songs~?",
                "Answers": [
                    {
                        "Text": "On songs that sound like you.",
                        "Response": "Eee~ Find more of those~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I'd just listen.",
                        "Response": "...Leave a little heart, at least~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "On songs about my crush.",
                        "Response": "...I'd know. I'd always know.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Can "{name}" be about me now?',
                "Answers": [
                    {
                        "Text": "It's always been about you.",
                        "Response": "I knew it! I KNEW it~",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's about a breakup.",
                        "Response": "...Then we'll never listen to it again~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "It's about someone else.",
                        "Response": "WHO is it about?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}" is my favourite now. Because you picked it~',
            "SoundCloud~ Find a song that sounds like me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Nobody ends up on SoundCloud by accident.",
            "Question": "Who showed you where to find this stuff?",
            "Answers": [
                {
                    "Text": "I found it alone.",
                    "Response": "Alone. Good. I like that.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A friend sent me a link.",
                    "Response": "A friend with links. Noted.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone who makes music.",
                    "Response": "And you listen to every song they make?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 4, "Sadness": 13},
                },
            ],
        },
        {
            "Intro": "Some of those artists only have a few listeners.",
            "Question": "Are you one of the few for someone on SoundCloud?",
            "Answers": [
                {
                    "Text": "No. I'm only loyal to you.",
                    "Response": "...Loyal. I like that word.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe a couple.",
                    "Response": "A couple. Who?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Yeah, I never miss a song.",
                    "Response": "You'd never miss them. What about me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Hehe~ SoundCloud songs sound like they were made in a bedroom~",
            "Question": "Have you ever made a song~?",
            "Answers": [
                {
                    "Text": "Maybe one about you.",
                    "Response": "Hehe~ Play it for me~ Please~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "No, I just listen.",
                    "Response": "Just listen~? You'd be good at it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -3, "Sadness": 9},
                },
                {
                    "Text": "One you'll never hear.",
                    "Response": "Never?! I hear everything!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You find the weirdest songs on SoundCloud~",
            "Question": "Do you dig through it late at night~?",
            "Answers": [
                {
                    "Text": "When I can't stop thinking of you.",
                    "Response": "Hehe~ Then I'm keeping you up~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "Go to sleep sometimes~ Okay~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "It's better than talking to you.",
                    "Response": "Talking to me is that bad?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I love the weird little songs you find~",
            "Question": "Which song on {app} reminds you of me~?",
            "Answers": [
                {
                    "Text": "The one I play on repeat.",
                    "Response": "Hehe~ On repeat~ Good~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "None of them, really.",
                    "Response": "None~? Then keep looking~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "None. Why would they?",
                    "Response": "...Don't say that. Ever.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Some of those songs only have a few plays~",
            "Question": "Would you tell me about a song before anyone else~?",
            "Answers": [
                {
                    "Text": "You'd always be first.",
                    "Response": "Hehe~ First and only~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "If I remember.",
                    "Response": "Remember~ I'll be waiting~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "My friends get them first.",
                    "Response": "...Your friends before ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Those artists pour everything into their songs.",
            "Question": "...Do you listen to them more carefully than you listen to me?",
            "Answers": [
                {
                    "Text": "No. I listen to you.",
                    "Response": "...Then keep listening. Please.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Maybe a little.",
                    "Response": "...A little more. I can tell.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "They make more sense.",
                    "Response": "...I make sense. You just don't try.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...SoundCloud just keeps playing the next song forever.",
            "Question": "...Do you ever let it play so you don't have to think?",
            "Answers": [
                {
                    "Text": "I think about you anyway.",
                    "Response": "...Even with the music on?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Yeah, sometimes.",
                    "Response": "...What are you trying not to think about?",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "So I don't have to hear you.",
                    "Response": "...I'm still here when it stops.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every song on there has comments under it.",
            "Question": "Who are you talking to in the SoundCloud comments?!",
            "Answers": [
                {
                    "Text": "Nobody. I just read.",
                    "Response": "...Read, then. Don't type.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nobody. I'd rather talk to you.",
                    "Response": "...Then close the comments.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just the artist.",
                    "Response": "THE ARTIST HAS A NAME. SAY IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 18, "Happiness": -12},
                },
            ],
        },
        {
            "Intro": "You'd follow a total stranger for one good song.",
            "Question": "What does a stranger's song give you that I can't?!",
            "Answers": [
                {
                    "Text": "It's just music.",
                    "Response": "...Then turn it off and look at me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Nothing. You're enough.",
                    "Response": "...Then why is it still playing?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Peace and quiet.",
                    "Response": "YOU DON'T GET PEACE FROM ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
