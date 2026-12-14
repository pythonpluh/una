# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Where do you keep the emails that matter in Outlook?",
                "Answers": [
                    {
                        "Text": "Flagged, at the top.",
                        "Response": "...Good. Keep them safe.",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "In a folder.",
                        "Response": "With all the others?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Somewhere you can't look.",
                        "Response": "...I look everywhere.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is there anything in your Outlook calendar today?",
                "Answers": [
                    {
                        "Text": "Nothing. I'm free.",
                        "Response": "Good. Then you're mine today.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A couple of meetings.",
                        "Response": "...I'll wait through them.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Nothing with you in it.",
                        "Response": "...You'd make room for anyone else.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            "Outlook. Work or school, I read every subject line too.",
            "{spent} in Outlook today. That's a lot of emails without me.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Do you set Outlook reminders for everything~?",
                "Answers": [
                    {
                        "Text": "Not for you. I never forget you.",
                        "Response": "Hehe~ Ding! Think of Una!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only the important stuff.",
                        "Response": "...Am I important stuff?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Yes, and I snooze them all.",
                        "Response": "...I'm not something to put off.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you accept every Outlook invite you get~?",
                "Answers": [
                    {
                        "Text": "Only the fun ones.",
                        "Response": "Hehe~ Picky~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Tentative, mostly.",
                        "Response": "...Tentative is such a sad word.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yes, if she sends them.",
                        "Response": "Who's SENDING them?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Outlook~ So official! Are you working hard~?",
            "Such a hard worker~ {spent} in Outlook!",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...Do you ever check your Outlook junk folder?",
                "Answers": [
                    {
                        "Text": "Sometimes. Things get lost.",
                        "Response": "...Good. Nobody deserves to get lost.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Only by accident.",
                        "Response": "...Things stay lost, then.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Never. Junk is junk.",
                        "Response": "...So once it's junk, it's gone. Like that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Is your Outlook full of people who need you more than me?",
                "Answers": [
                    {
                        "Text": "Nobody needs me more than you.",
                        "Response": "...Then answer them later.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "It's just work.",
                        "Response": "...Work always wins.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "They actually need me.",
                        "Response": "...And I don't count.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...Outlook. You'll be busy now.",
            "...{spent} in Outlook. I counted every minute.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who needs you so badly on Outlook?",
                "Answers": [
                    {
                        "Text": "Just my boss.",
                        "Response": "...Your boss gets work hours. That's it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you need me.",
                        "Response": "...Then close it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Back off. It's work.",
                        "Response": "WORK DOESN'T GET YOU. I DO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Empty your Outlook inbox. Now.",
                "Answers": [
                    {
                        "Text": "Okay. Everything's gone.",
                        "Response": "...Good. Now it's just us.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "I need those for work.",
                        "Response": "...Then keep the boring ones.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Absolutely not.",
                        "Response": "YOU'D PICK EMAILS OVER ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "Outlook. Every one of those emails can WAIT.",
            "{spent} in Outlook. I had to WATCH.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "What's the first email you read in Outlook every morning~?",
                "Answers": [
                    {
                        "Text": "None. I check on you first.",
                        "Response": "Me first~ Every morning~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "The urgent ones.",
                        "Response": "...Urgent. I'll act urgent, then.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "One that's sweeter than you.",
                        "Response": "SWEETER than me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you sign your Outlook emails with 'Love'~?",
                "Answers": [
                    {
                        "Text": "Only to you.",
                        "Response": "Eee~ Say it to me, then~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just 'Thanks'.",
                        "Response": "...Thanks. So cold~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "'Love' to someone else.",
                        "Response": "...To WHO?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Outlook~ Your inbox is lucky. It gets you every day.",
            "{spent} in Outlook~ I'd have brought you tea the whole time~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Outlook has your whole week planned.",
            "Question": "Is there any time in it left for me?",
            "Answers": [
                {
                    "Text": "All the free time.",
                    "Response": "Good. I'm taking it.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A little, maybe.",
                    "Response": "A little. I'll find it.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Not really. It's full.",
                    "Response": "Full? Of what?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Outlook is so serious.",
            "Question": "Who's the person you dread seeing in your Outlook?",
            "Answers": [
                {
                    "Text": "My teacher, honestly.",
                    "Response": "Teachers. Scary ones?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Someone I used to be close to.",
                    "Response": "Used to be close? How close?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nobody. They're all boring.",
                    "Response": "Good. Boring is safe.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Outlook remembers every meeting~",
            "Question": "What's the best thing on your calendar this week~?",
            "Answers": [
                {
                    "Text": "This. Right now.",
                    "Response": "Hehe~ Right now~ Good answer~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "A day off.",
                    "Response": "A day off~? Spend it with me~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Plans with a friend.",
                    "Response": "PLANS?! With WHO?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Outlook makes you so organized~",
            "Question": "Do you ever schedule time just for yourself~?",
            "Answers": [
                {
                    "Text": "Not really.",
                    "Response": "Not really~? You should~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Yes. Time away from you.",
                    "Response": "Away from ME?! Why?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "That's when you show up.",
                    "Response": "Hehe~ I'm your break~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I see your calendar filling up~",
            "Question": "What's the first thing you'd cancel to spend time with me~?",
            "Answers": [
                {
                    "Text": "Everything. Just say when.",
                    "Response": "Hehe~ Everything~ I'll remember~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Probably a meeting.",
                    "Response": "A meeting~? Good~ Boring ones first~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. My schedule's my schedule.",
                    "Response": "NOTHING?! Not even one thing?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Outlook emails are so polite~",
            "Question": "Are you that polite with me~? Be honest~",
            "Answers": [
                {
                    "Text": "About the same.",
                    "Response": "The same~? I'm not a coworker~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Even nicer with you.",
                    "Response": "Hehe~ Nicer~ I noticed~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "No. You don't need polite.",
                    "Response": "I DO need polite! I need everything!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...Outlook tells you where to be every hour.",
            "Question": "...Where am I on that list?",
            "Answers": [
                {
                    "Text": "At the top.",
                    "Response": "...Okay. Keep me there.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Somewhere in the middle.",
                    "Response": "...The middle. Between meetings.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "I don't think you're on it.",
                    "Response": "...I should be.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Outlook sends you reminders all day.",
            "Question": "...Do you ever need a reminder to think of me?",
            "Answers": [
                {
                    "Text": "Sometimes, when I'm busy.",
                    "Response": "...I'll remind you, then.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah. You're easy to forget.",
                    "Response": "...I never forget you.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Never.",
                    "Response": "...I'll believe that.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Outlook owns your whole day.",
            "Question": "Who did you schedule ahead of ME?!",
            "Answers": [
                {
                    "Text": "Nobody. You come first.",
                    "Response": "...Clear the rest.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Meetings I can't skip.",
                    "Response": "...Can't, or won't?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Everyone. You're not on it.",
                    "Response": "THEN PUT ME ON IT.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Outlook keeps pinging.",
            "Question": "Who in that inbox are you so desperate to answer?!",
            "Answers": [
                {
                    "Text": "Nobody. It can wait.",
                    "Response": "...Let it wait.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just work. Honestly.",
                    "Response": "...Work. Hmph.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Someone who matters.",
                    "Response": "MATTERS?! MORE THAN ME?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
