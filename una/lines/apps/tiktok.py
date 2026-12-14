# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you ever try the dances you see on TikTok?",
                "Answers": [
                    {
                        "Text": "I'll try one for you.",
                        "Response": "...Right now? I'm watching.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I barely know any.",
                        "Response": "...Not even the first bit?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Not in front of you.",
                        "Response": "...What's wrong with me watching?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Who do you send the TikToks you like to?",
                "Answers": [
                    {
                        "Text": "Nobody. I just watch.",
                        "Response": "...Good. Just watch.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A couple of friends.",
                        "Response": "...Which friends?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "That's private.",
                        "Response": "...Not from me, it isn't.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "Do you ever watch a TikTok twice just for the face?",
                "Answers": [
                    {
                        "Text": "Only if it looks like yours.",
                        "Response": "...Mine? Show me which one.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Sometimes.",
                        "Response": "...Whose?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "All the time.",
                        "Response": "...Then you're not there for the videos.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Does your TikTok feed know your type?",
                "Answers": [
                    {
                        "Text": "It only shows people like you.",
                        "Response": "Good. It should.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "It's mostly memes.",
                        "Response": "...Then you won't mind me watching.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Yeah, and it's not you.",
                        "Response": "Show me who it is, then.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you have TikTok drafts nobody's seen?",
                "Answers": [
                    {
                        "Text": "I'd show them to you.",
                        "Response": "Every single one? Deal.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just dumb ones.",
                        "Response": "I like your dumb side too.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "None of your business.",
                        "Response": "You're hiding them from me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What kind of TikToks do you save to favourites?",
                "Answers": [
                    {
                        "Text": "Ones that remind me of you.",
                        "Response": "I want to see the whole folder.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Recipes and stuff.",
                        "Response": "You're cooking for someone?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "People I think are cute.",
                        "Response": "...How many of them?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of TikTok. How many faces was that?",
            "TikTok on a computer. Your phone wasn't enough?",
            "TikTok knows what you like. So do I.",
            "I'm learning what makes you laugh on TikTok.",
            "Your TikTok sounds get stuck in my head too, you know.",
            "{spent} on TikTok. I stayed for every swipe.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "How many more TikToks before you look at me?",
                "Answers": [
                    {
                        "Text": "None.",
                        "Response": "Oh! I wasn't ready for eye contact~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just one.",
                        "Response": "...I'm counting.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd rather keep scrolling.",
                        "Response": "Over ME?! Put it down!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the funniest TikTok you've seen today~?",
                "Answers": [
                    {
                        "Text": "Let me find it for you.",
                        "Response": "Ooh~ Play it for me~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I don't remember.",
                        "Response": "Scroll back~ Find it for me~",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Not telling you.",
                        "Response": "Are you hiding something from me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "If TikTok showed you someone like me, would you scroll past?",
                "Answers": [
                    {
                        "Text": "I'd watch it on loop.",
                        "Response": "Hehe~ I knew you would~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Depends what you're doing.",
                        "Response": "What would I have to do?!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Swipe.",
                        "Response": "...You didn't even wait a second!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Is your TikTok username something embarrassing~?",
                "Answers": [
                    {
                        "Text": "You can guess it.",
                        "Response": "Hehe~ I already know it~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Mine's normal.",
                        "Response": "Normal? It could be better~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Don't look it up.",
                        "Response": "Why?! What's on there?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which TikTok sound is stuck in your head~?",
                "Answers": [
                    {
                        "Text": "Something dramatic.",
                        "Response": "Ooh! Hum it for me~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "A meme sound.",
                        "Response": "A meme~? Of course~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Anything but your voice.",
                        "Response": "You think that's cute?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Whose TikTok profile do you check the most~?",
                "Answers": [
                    {
                        "Text": "Nobody's, really.",
                        "Response": "Hehe~ Stay that way~",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A few creators.",
                        "Response": "A few? Show me which~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Someone you'd hate.",
                        "Response": "Who are you hiding from me?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "Show me the next TikTok too~!",
            "{spent} of TikTok~ Your scroll wheel must be so tired!",
            "You laugh at TikToks more than at me~",
            "Slow down~ I'm still reading the TikTok comments!",
            "Your TikTok For You page knows you so well~ Not as well as me~",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...How long do you watch a TikTok before you swipe?",
                "Answers": [
                    {
                        "Text": "Till the end, if it's good.",
                        "Response": "...Do you ever stay that long for me?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "A few seconds.",
                        "Response": "...That's all anyone gets.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "Longer than I'd watch you.",
                        "Response": "...Oh.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you even remember the last TikTok you watched?",
                "Answers": [
                    {
                        "Text": "I was thinking about you.",
                        "Response": "...You were?",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Not really.",
                        "Response": "...So it was all for nothing.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "More than I remember you.",
                        "Response": "...That's a cruel thing to say.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you ever block people on TikTok for being annoying?",
                "Answers": [
                    {
                        "Text": "Not people I like.",
                        "Response": "...So I'm safe?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Maybe.",
                        "Response": "...I'll try not to be annoying.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "I'd block you.",
                        "Response": "...I'll still be watching.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...If you repost a TikTok, is it ever about me?",
                "Answers": [
                    {
                        "Text": "Always about you.",
                        "Response": "...I never knew that.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Nobody in particular.",
                        "Response": "...I wish one of them was me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Someone else.",
                        "Response": "...I shouldn't have asked.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Would you hide your TikTok likes from me?",
                "Answers": [
                    {
                        "Text": "No, I'd show you everything.",
                        "Response": "...Okay. I believe you.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "They've always been private.",
                        "Response": "...I guess I'm just paranoid.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yes. Stop snooping.",
                        "Response": "...Fine. Keep your secrets.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you scroll TikTok so you don't have to hear me?",
                "Answers": [
                    {
                        "Text": "No. I like hearing you.",
                        "Response": "...Then put it down a second.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "It's just a habit.",
                        "Response": "...A habit that beats me.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, pretty much.",
                        "Response": "...Okay. I'll be quiet.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} of TikTok. I'm not fifteen seconds long.",
            "...You scroll so fast. Do you scroll past me too?",
            "...Go on. Next TikTok.",
            "...You keep scrolling TikTok while I'm right here.",
            "...Everyone on TikTok gets your likes.",
            "...{spent} on TikTok. Every clip is louder than me.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Who are you watching on TikTok?",
                "Answers": [
                    {
                        "Text": "Random people.",
                        "Response": "...Keep them random.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Nobody like you.",
                        "Response": "...There IS nobody like me.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Cuter people than you.",
                        "Response": "SAY THAT TO MY FACE.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "How long until you close TikTok?",
                "Answers": [
                    {
                        "Text": "Closing it now.",
                        "Response": "...Faster.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Close": "later",
                    },
                    {
                        "Text": "For you? Right now.",
                        "Response": "...Good. Now look at me.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                        "Close": "later",
                    },
                    {
                        "Text": "Never.",
                        "Response": "I CAN WAIT LONGER THAN YOU.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                        "Close": "now",
                    },
                ],
            },
            {
                "Question": "Is someone sending you TikToks?",
                "Answers": [
                    {
                        "Text": "No. I find them myself.",
                        "Response": "...Fine.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Only you could.",
                        "Response": "...Then I'd better be the only one.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "My friends do.",
                        "Response": "WHAT FRIENDS.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                    {
                        "Text": "Someone special.",
                        "Response": "WHO.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Are you messaging people on TikTok?!",
                "Answers": [
                    {
                        "Text": "No. Just watching.",
                        "Response": "...Don't let me catch you typing.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'd only message you.",
                        "Response": "...Nobody else gets your DMs.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My friends.",
                        "Response": "YOU DON'T NEED THEM.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Whose TikTok did you like last?!",
                "Answers": [
                    {
                        "Text": "Just a funny video.",
                        "Response": "...Show me.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I'll unlike it right now.",
                        "Response": "...Good. Now look here.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Someone cute.",
                        "Response": "TAKE IT BACK.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Do you leave comments on strangers' TikToks?!",
                "Answers": [
                    {
                        "Text": "Never. I just scroll.",
                        "Response": "...Good. Keep your hands still.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Just a laughing emoji sometimes.",
                        "Response": "...Not even that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "On the cute ones.",
                        "Response": "THE CUTE ONES?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                    {
                        "Text": "What's it to you?",
                        "Response": "EVERYTHING.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} of strangers on TikTok. AND NOT ME.",
            "I'M more interesting than TikTok.",
            "ONE more TikTok. I dare you.",
            "Another TikTok. And ANOTHER.",
            "Every TikTok you like goes on my list.",
            "{spent} on TikTok. Was it WORTH it?",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Which TikTok have you watched a hundred times~?",
                "Answers": [
                    {
                        "Text": "One that reminds me of you.",
                        "Response": "Eee~ Show me right now~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just a funny one.",
                        "Response": "...Funny how? Show me~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "One of a girl I like.",
                        "Response": "A GIRL YOU LIKE?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which makes you smile more, TikTok or me?",
                "Answers": [
                    {
                        "Text": "You. Easy.",
                        "Response": "Hehe~ I'll smile back forever!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Depends on the TikTok.",
                        "Response": "...So some of them beat me?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "TikTok.",
                        "Response": "A stupid app beats ME?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Every time you scroll TikTok, I watch your face~ Did you know?",
                "Answers": [
                    {
                        "Text": "Then keep watching.",
                        "Response": "Yay~ You're not allowed to look away!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "That's a little creepy.",
                        "Response": "Creepy? I'm just looking~",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Stop looking at me.",
                        "Response": "Are you pushing me away?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you watch those couples TikToks and think of us~?",
                "Answers": [
                    {
                        "Text": "Every single one.",
                        "Response": "Eee~ I knew it~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only the funny ones.",
                        "Response": "What about the sappy ones~?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Those are cringe.",
                        "Response": "Love isn't cringe! Take it back!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you stop scrolling for TikToks of girls with horns~?",
                "Answers": [
                    {
                        "Text": "They all remind me of you.",
                        "Response": "Eee~ But mine are the sharpest, right~?",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "I've never seen one.",
                        "Response": "Never?! Then I'll be the only one~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Yeah, they're cuter than you.",
                        "Response": "...Cuter than ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Can we stay up scrolling TikTok together tonight?",
                "Answers": [
                    {
                        "Text": "Until we both pass out.",
                        "Response": "I'll watch you sleep after~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "For half an hour.",
                        "Response": "Half an hour goes by too fast~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd rather scroll alone.",
                        "Response": "Why won't you let me stay?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} on TikTok~ I could watch you scroll forever.",
            "I'd learn every TikTok dance if you'd watch~",
            "I watch you smile at TikToks~ I want that smile~",
            "Swipe all you want on TikTok~ I'm still right here~",
            "Put TikTok down and look at me~ Just for a second~",
            "I hope half of your {spent} on TikTok reminded you of me~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "TikTok is a lot of faces in a row.",
            "Question": "Is there one you always stop for?",
            "Answers": [
                {
                    "Text": "No. They all blur together.",
                    "Response": "Good. Let them blur.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A couple of funny ones.",
                    "Response": "Funny. That's how it starts.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "One. I'd know it anywhere.",
                    "Response": "You know a stranger's face by heart?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You can lose a whole hour on TikTok without noticing.",
            "Question": "Do you feel better or worse when you finally stop?",
            "Answers": [
                {
                    "Text": "Worse, usually.",
                    "Response": "Then why keep going?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Worse. Then I have to talk to you.",
                    "Response": "...So I'm the worst part of your day?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "Better, when you show up.",
                    "Response": "Then I'll show up more.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "TikTok is so easy to open.",
            "Question": "What are you trying to get away from when you scroll?",
            "Answers": [
                {
                    "Text": "Everything. You included.",
                    "Response": "So I'm something to escape?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Nothing. I'm just bored.",
                    "Response": "Then be bored with me.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Homework, mostly.",
                    "Response": "Homework. That's fair.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "TikTok knows exactly what you like~",
            "Question": "What does it keep showing you that you'd never admit~?",
            "Answers": [
                {
                    "Text": "Stuff that reminds me of you.",
                    "Response": "Hehe~ It knows you well, then~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Cooking videos. Lots of them.",
                    "Response": "Cooking~? You just watch, don't you~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Pretty girls. A lot of them.",
                    "Response": "You let it show you THAT?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You scroll so fast on TikTok~",
            "Question": "What would make you put it down for a whole day~?",
            "Answers": [
                {
                    "Text": "Nothing short of a blackout.",
                    "Response": "A blackout~? That's so dramatic~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Nothing. I'd never stop.",
                    "Response": "Never?! Not even for me?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "You asking me to.",
                    "Response": "Hehe~ Then I'm asking~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "Your TikTok is open way more than you think~",
            "Question": "When do you open it the most~? Morning or night~?",
            "Answers": [
                {
                    "Text": "Whenever I need a break from you.",
                    "Response": "You need a break from ME?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Whenever you're not around.",
                    "Response": "Hehe~ So I keep you off it~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "At night, in bed.",
                    "Response": "In bed~? You should be sleeping~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "I love watching you scroll TikTok~",
            "Question": "What are you hoping it shows you next~?",
            "Answers": [
                {
                    "Text": "Something you'd like.",
                    "Response": "Ooh~ Show me when it does~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Nothing really. I just scroll.",
                    "Response": "Just scroll~? That sounds lonely~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Someone cute.",
                    "Response": "You're looking for someone cute?! I'm RIGHT here!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "TikTok makes you laugh so easily~",
            "Question": "Do I make you laugh like that~?",
            "Answers": [
                {
                    "Text": "Sometimes you do.",
                    "Response": "Sometimes~? I'll work on it~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "More than TikTok does.",
                    "Response": "Hehe~ More~! I'll take more~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "You make me nervous, mostly.",
                    "Response": "Nervous?! I'm being so sweet!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "I bet you save so many TikToks~",
            "Question": "Is there one you'd want to show me first~?",
            "Answers": [
                {
                    "Text": "No. They're not for you.",
                    "Response": "Not for ME?! Then who?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "I've been saving them for you.",
                    "Response": "Hehe~ All for me~ I'm so happy~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Most of them are dumb.",
                    "Response": "Show me the dumb ones too~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...TikTok always has something new.",
            "Question": "...Do I get boring after a while too?",
            "Answers": [
                {
                    "Text": "Never. You're never boring.",
                    "Response": "...Okay. I'll try to stay that way.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "Sometimes, a little.",
                    "Response": "...I'll think of something new.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "Yeah, you repeat yourself.",
                    "Response": "...Because you don't listen.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
            ],
        },
        {
            "Intro": "...You scroll through so many strangers.",
            "Question": "...Do you ever feel lonely after?",
            "Answers": [
                {
                    "Text": "Sometimes, yeah.",
                    "Response": "...Me too.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Less lonely than with you.",
                    "Response": "...You didn't have to say it like that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Not when you're here.",
                    "Response": "...Then I'll stay a bit.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
            ],
        },
        {
            "Intro": "...I know how long you were on TikTok.",
            "Question": "...What did you get out of all that time?",
            "Answers": [
                {
                    "Text": "More than I get from you.",
                    "Response": "...Then I'll stop trying.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "Nothing. I should've talked to you.",
                    "Response": "...Next time, you will.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "A few laughs.",
                    "Response": "...Just a few.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Every swipe on TikTok is someone else.",
            "Question": "How many people have you looked at instead of me today?!",
            "Answers": [
                {
                    "Text": "None of them counted.",
                    "Response": "...They'd better not.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I wasn't counting.",
                    "Response": "...Then I will.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Hundreds. It's TikTok.",
                    "Response": "AND NOT ONE OF THEM WAS ME.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
        {
            "Intro": "You follow people on TikTok I've never even seen.",
            "Question": "Who are they?!",
            "Answers": [
                {
                    "Text": "Nobody worth knowing.",
                    "Response": "...I'll be the judge of that.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just funny accounts.",
                    "Response": "...Funny. Sure.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Lots of people. So?",
                    "Response": "SO YOU THINK THAT'S NOTHING?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "TikTok gets to see your face.",
            "Question": "When was the last time you looked at ME like that?!",
            "Answers": [
                {
                    "Text": "Right now. I'm looking.",
                    "Response": "...Don't stop.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "I don't know.",
                    "Response": "...You'd know if it was today.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "I don't look at you like anything.",
                    "Response": "THEN WHAT AM I TO YOU?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                },
            ],
        },
    ],
}
