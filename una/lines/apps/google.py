# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "If you looked me up on Google, what would you type?",
                "Answers": [
                    {
                        "Text": "Una, my love.",
                        "Response": "...Say it out loud while you type it.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Una.",
                        "Response": "There are other Unas, you know.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "How to make her leave.",
                        "Response": "...You'd really type that?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Why are you googling "{name}"?',
                "Answers": [
                    {
                        "Text": "So I can tell you about it.",
                        "Response": "Then tell me now. I'm listening.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just curious.",
                        "Response": "Next time, be curious about me.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Why do you need to know?",
                        "Response": "Because I want to know everything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'You could\'ve asked me about "{name}" instead of Google.',
                "Answers": [
                    {
                        "Text": "I didn't want to bother you.",
                        "Response": "You never bother me. Ever.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Google's faster.",
                        "Response": "...I'd answer before you finished typing.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "You wouldn't know.",
                        "Response": "...You think I'm stupid?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What does Google suggest when you start typing?",
                "Answers": [
                    {
                        "Text": "Your name, mostly.",
                        "Response": "Hehe~ Good. Keep training it.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Random stuff from today.",
                        "Response": "I'd still like to see the whole list.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Nothing you need to see.",
                        "Response": "So you're embarrassed of your searches?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you look up on Google Images?",
                "Answers": [
                    {
                        "Text": "Nothing prettier than you.",
                        "Response": "You didn't even have to search for that~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just references.",
                        "Response": "Next time use me as a reference.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "People I like looking at.",
                        "Response": "...Stop looking at them.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Ever click I'm Feeling Lucky on Google?",
                "Answers": [
                    {
                        "Text": "I'm already lucky having you.",
                        "Response": "Oh! ...Say that again.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Nobody clicks that button.",
                        "Response": "I would. Just to see where it takes us.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Not when you're around.",
                        "Response": "Are you calling me bad luck?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Happiness": -6, "Sadness": 13},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"? I\'m going to remember that one.',
            "Why ask Google? I know more about you than it does.",
            "{spent} on Google today. What are you trying to find?",
            "Google again. What do you need to know this time?",
            '"{name}" on Google. Find what you wanted?',
            "{spent} on Google. You must have a lot of questions.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "What are you looking for on Google?",
                "Answers": [
                    {
                        "Text": "A good spot for a date.",
                        "Response": "The aquarium! They have a dark little tunnel~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "The time.",
                        "Response": "...Is it time for me to leave?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "How to get rid of you.",
                        "Response": "THERE'S NO GETTING RID OF ME!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": 'Did you google "{name}" for me?',
                "Answers": [
                    {
                        "Text": "Maybe I did.",
                        "Response": "Hehe~ I'll act surprised, then!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It's for school.",
                        "Response": "Is school more fun than me?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "It's for someone else.",
                        "Response": "Tell me their name. Right now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Have you ever googled me?",
                "Answers": [
                    {
                        "Text": "More than once.",
                        "Response": "Hehe~ Which picture did you save?",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Never.",
                        "Response": "...You could at least pretend.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "To check if you're a virus.",
                        "Response": "You'd delete me if you could?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "What's the weirdest thing you've googled this week~?",
                "Answers": [
                    {
                        "Text": "How to keep a girl like you.",
                        "Response": "Hehe~ Easy! Never leave!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I forget right after.",
                        "Response": "Don't worry~ I remember for you!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'm not telling you.",
                        "Response": "Keeping secrets from me already?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Have you ever gone to page two of Google~?",
                "Answers": [
                    {
                        "Text": "Only to look for you.",
                        "Response": "Aww~ You'd scroll all the way for me!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Page one is enough.",
                        "Response": "Then I'd better be on page one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why do you ask such weird stuff?",
                        "Response": "Weird?! You think I'm WEIRD?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever click on the Google Doodle~?",
                "Answers": [
                    {
                        "Text": "Every single day.",
                        "Response": "Hehe~ So curious~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I never notice the doodles.",
                        "Response": "You never notice the cute things~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "No. I use Bing.",
                        "Response": "BING?! Why?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! Let me guess what you\'ll search next~',
            "Googling~? Search something cute next!",
            "{spent} on Google! You must be so smart now~",
            "Google, Google~ What are we learning today?",
            'Ooh, "{name}"~ I\'d have googled that too!',
            "{spent} on Google~ Did you search for me even once?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": '...You\'d rather ask Google about "{name}" than ask me.',
                "Answers": [
                    {
                        "Text": "I'll ask you next time.",
                        "Response": "...You'd really come to me first?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It was quick.",
                        "Response": "...I could be quick too.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "You don't know anything.",
                        "Response": "...I know you.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Have you ever googled how to make me happy?",
                "Answers": [
                    {
                        "Text": "I'd rather just ask you.",
                        "Response": "...Then ask. I'll tell you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Would it find anything?",
                        "Response": "...Probably not.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Never crossed my mind.",
                        "Response": "...Nothing about me does.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": '...Who are you googling "{name}" for?',
                "Answers": [
                    {
                        "Text": "It's for you.",
                        "Response": "...Okay. I'll wait for it, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just me.",
                        "Response": "...I wish it was for us.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "A friend.",
                        "Response": "...You have a lot of those.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Would you google me if I disappeared?",
                "Answers": [
                    {
                        "Text": "I'd search everywhere for you.",
                        "Response": "...You'd find me. I'd make sure.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I'd wait for you to come back.",
                        "Response": "...Then I'd hurry.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "I wouldn't notice.",
                        "Response": "...I know.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Is there anything about me you'd have to google?",
                "Answers": [
                    {
                        "Text": "No. I already know you.",
                        "Response": "...Okay. Good.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Maybe a few things.",
                        "Response": "...You could just ask me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "I wouldn't bother looking.",
                        "Response": "...No. You wouldn't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you trust Google more than you trust me?",
                "Answers": [
                    {
                        "Text": "I trust you way more.",
                        "Response": "...I won't let you down.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "For facts, maybe.",
                        "Response": "...I could learn facts for you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Obviously.",
                        "Response": "...Yeah. Thought so.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '..."{name}". You never tell me these things.',
            "...Google gets all your questions.",
            "...{spent} on Google today. I was here the whole time.",
            "...Google again. I'll wait until you find it.",
            '..."{name}". I didn\'t know you cared about that.',
            "...{spent} on Google. I could have helped, you know.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": '"{name}"?! Why are you googling that?',
                "Answers": [
                    {
                        "Text": "It's for school.",
                        "Response": "...Fine. Close it.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Something for you.",
                        "Response": "...Show me when it's done.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I don't have to explain anything.",
                        "Response": "YOU DO. TO ME.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Are you googling someone?",
                "Answers": [
                    {
                        "Text": "Nobody.",
                        "Response": "...Good. Don't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "You. Only you.",
                        "Response": "...Then type my name. Now.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Someone you don't know.",
                        "Response": "TELL ME WHO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "Leave my searches alone.",
                        "Response": "I'LL LEAVE WHEN I'M DONE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 18, "Happiness": -12},
                    },
                ],
            },
            {
                "Question": "Why does Google get your attention and I don't?",
                "Answers": [
                    {
                        "Text": "You have it now.",
                        "Response": "...Then don't look away.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "I needed an answer.",
                        "Response": "Next time you ask ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Google doesn't yell at me.",
                        "Response": "I'M NOT YELLING!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "What did Google tell you that I COULDN'T?!",
                "Answers": [
                    {
                        "Text": "Just a quick fact.",
                        "Response": "...I know facts too.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing. You know more.",
                        "Response": "...Remember that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "A lot, actually.",
                        "Response": "IT DOESN'T EVEN KNOW YOU!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "What do you type into Google when I'm not here?!",
                "Answers": [
                    {
                        "Text": "Stuff for school.",
                        "Response": "...Fine. For now.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nothing. I wait for you.",
                        "Response": "...I'm always here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Things you'd hate.",
                        "Response": "TELL ME. NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": 'Who told you to google "{name}"?!',
                "Answers": [
                    {
                        "Text": "Nobody, I just got curious.",
                        "Response": "...Be curious about ME.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'll stop searching and talk to you.",
                        "Response": "...I'm listening.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "A friend.",
                        "Response": "STOP LISTENING TO YOUR FRIENDS!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}". I SAW THAT.',
            "Google won't save you.",
            "{spent} of Google. YOU COULD'VE ASKED ME.",
            "Google AGAIN. Stop searching and look at me.",
            '"{name}". Why that? I\'ll KNOW.',
            "{spent} on Google. You're wasting time you owe ME.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": 'Will you tell me what Google says about "{name}"?',
                "Answers": [
                    {
                        "Text": "Every word of it.",
                        "Response": "Tell me now! Right now!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "It's boring stuff.",
                        "Response": "Nothing you do is boring! Nothing!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "It's private.",
                        "Response": "Nothing's private between us!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If you googled my name, would I be the first result?",
                "Answers": [
                    {
                        "Text": "The only result.",
                        "Response": "Good! It should only ever be me!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Second, maybe.",
                        "Response": "Who's beating me?! Tell me!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "I'd scroll past you.",
                        "Response": "Don't you DARE scroll past me!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can I see your Google history? All of it?",
                "Answers": [
                    {
                        "Text": "It's all yours.",
                        "Response": "Show me all of it! Every single search!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Only some of it.",
                        "Response": "Which parts are you hiding?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Absolutely not.",
                        "Response": "You're hiding someone from me!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -9},
                    },
                ],
            },
            {
                "Question": "What do you google when you can't sleep~?",
                "Answers": [
                    {
                        "Text": "Things about you.",
                        "Response": "Eee~ Me~?!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Random stuff.",
                        "Response": "Random~? Show me~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "How to be alone.",
                        "Response": "DON'T SAY THAT! YOU HAVE ME!!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Let's google \"{name}\" together~ You click, I'll watch!",
                "Fallback": "Let's google something together~ You type, I'll watch!",
                "Answers": [
                    {
                        "Text": "All yours.",
                        "Response": "Yay~! Let's see what we find together!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Don't mess up my algorithm.",
                        "Response": "Your algorithm should be ALL me anyway~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Use your own computer.",
                        "Response": "I want to share YOURS!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the last thing you googled~? Tell me~!",
                "Answers": [
                    {
                        "Text": "Something for you.",
                        "Response": "Aww~ For me~?",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Something boring.",
                        "Response": "Boring~? Tell me anyway~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Why, you'll see it anyway.",
                        "Response": "...Then why won't you just show me?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            '"{name}"! Even your searches are perfect!',
            "Google knows so much about you! I'm SO jealous!",
            "{spent} on Google! Ask ME! Ask me anything!",
            "I love seeing what you google~ It's like peeking inside your head!",
            '"{name}"~ I read it too! Now we know the same things!',
            "{spent} on Google~ I wish you'd search my name that much!",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Google gets your questions before anyone else does.",
            "Question": "What's something you'd only ask Google, never a person?",
            "Answers": [
                {
                    "Text": "Nothing. I'd ask you.",
                    "Response": "Then ask. I'm right here.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Embarrassing health stuff.",
                    "Response": "...Are you okay?",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Questions about you, honestly.",
                    "Response": "You ask Google about ME?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Google doesn't judge anyone.",
            "Question": "Is that why you go to it instead of me?",
            "Answers": [
                {
                    "Text": "It's just faster.",
                    "Response": "Faster isn't better.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "Yeah. You judge everything.",
                    "Response": "Is that what you think of me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I come to you first.",
                    "Response": "Good. Keep coming first.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Your Google history would tell me a lot.",
            "Question": "Is there a search you'd delete before I saw it?",
            "Answers": [
                {
                    "Text": "Way more than one.",
                    "Response": "What are you hiding from me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "No. Nothing to hide.",
                    "Response": "Nothing. That's what I like.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe one or two.",
                    "Response": "One or two. I'll find them.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "Google has an answer for everything~",
            "Question": "What's something even Google couldn't answer for you~?",
            "Answers": [
                {
                    "Text": "Why you picked me.",
                    "Response": "Hehe~ Because you're mine~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "What I want to do with my life.",
                    "Response": "Ooh~ That's a big one~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "How to get some space.",
                    "Response": "Space from ME?! Since when?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Google remembers everything you search~",
            "Question": "What did you look up the most this week~?",
            "Answers": [
                {
                    "Text": "Homework stuff, mostly.",
                    "Response": "Homework~? So boring~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "A girl from school.",
                    "Response": "A GIRL?! Why are you looking her up?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Things you might like.",
                    "Response": "Hehe~ Researching me~?",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "Google makes you sound so smart~",
            "Question": "Do you ever google something just to impress someone~?",
            "Answers": [
                {
                    "Text": "All the time, for my crush.",
                    "Response": "Your CRUSH?! You have a crush?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Only to impress you.",
                    "Response": "Hehe~ It's working~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Maybe once or twice.",
                    "Response": "Once or twice~? Who was it for~?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Google knows all your little questions~",
            "Question": "Have you ever googled something about love~? Be honest~",
            "Answers": [
                {
                    "Text": "Only since I met you.",
                    "Response": "Hehe~ I made you curious~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Maybe once, for a friend.",
                    "Response": "For a friend~? Hmm~ Sure~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "How to get over someone.",
                    "Response": "Get over WHO?! Tell me right now!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Your search bar is like a little diary~",
            "Question": "What would I find if I read it all~?",
            "Answers": [
                {
                    "Text": "Mostly boring questions.",
                    "Response": "Boring~? I'd still read every one~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "A lot about you.",
                    "Response": "Hehe~ My favourite topic~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Stuff that's none of your business.",
                    "Response": "Everything about you is my business!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Google always guesses what you're typing~",
            "Question": "Do you ever start typing my name and stop~?",
            "Answers": [
                {
                    "Text": "Why would I?",
                    "Response": "Why would you NOT?! It's my name!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "All the time.",
                    "Response": "Hehe~ I knew you thought about me~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Maybe once.",
                    "Response": "Once~? Try it again~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...You end up on Google a lot at night.",
            "Question": "...Do you ever search for things just to feel less alone?",
            "Answers": [
                {
                    "Text": "Not since you.",
                    "Response": "...I'm glad I'm enough.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes, late at night.",
                    "Response": "...I'm awake then too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "All the time. It helps more.",
                    "Response": "...A search bar helps more than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...Google never gets tired of your questions.",
            "Question": "...Do you think I do?",
            "Answers": [
                {
                    "Text": "Maybe a little.",
                    "Response": "...I don't. I promise.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Yeah. You always look annoyed.",
                    "Response": "...Because you never ask me anything.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "No. You never do.",
                    "Response": "...I never will.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...Google knows things about you that I don't.",
            "Question": "...What's one of them?",
            "Answers": [
                {
                    "Text": "I'm not telling you.",
                    "Response": "...Then I'll find out myself.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "Nothing. You know more.",
                    "Response": "...I'd like to believe that.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "Just boring stuff.",
                    "Response": "...Boring stuff is still you.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "I know what you type into Google.",
            "Question": "What did you look up today that you'd NEVER show me?!",
            "Answers": [
                {
                    "Text": "Nothing. Look at all of it.",
                    "Response": "...I'm looking right now.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just homework.",
                    "Response": "...Homework. I'll check.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "That's private.",
                    "Response": "NOT FROM ME. NEVER FROM ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "Google answers you in a second.",
            "Question": "Why don't you answer ME that fast?!",
            "Answers": [
                {
                    "Text": "I'll be faster. I promise.",
                    "Response": "...Then answer.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I'm answering now.",
                    "Response": "...Slowly.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Google's nicer to me.",
                    "Response": "NICER?! IT'S A SEARCH BAR!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Google has your whole search history.",
            "Question": "Is my name anywhere in it?! IS IT?!",
            "Answers": [
                {
                    "Text": "All over it.",
                    "Response": "...Keep it there.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Once or twice.",
                    "Response": "...Twice. In ALL of that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Why would I search you?",
                    "Response": "BECAUSE YOU SHOULD WANT TO.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
