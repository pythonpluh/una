# // modules
from ..types import DeepQuestion, MoodLines

# // constants
LINES: dict[str, MoodLines] = {
    "Neutral": {
        "Questions": [
            {
                "Question": "Do you ever get lost in your Minecraft world?",
                "Answers": [
                    {
                        "Text": "I follow the flowers home.",
                        "Response": "Flowers? Smart. I'd follow them too.",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I write down my coordinates.",
                        "Response": "...I memorize them.",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I'd just start a new world.",
                        "Response": "...Just like that? After everything you built?",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Who else is in your Minecraft world?",
                "Answers": [
                    {
                        "Text": "Just me. You can watch.",
                        "Response": "...Good. Keep the gate closed.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "A few friends.",
                        "Response": "...Which house is theirs?",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Someone I built a house with.",
                        "Response": "...Show me where they sleep.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 50, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you do when a creeper sneaks up on you?",
                "Answers": [
                    {
                        "Text": "Scream a little.",
                        "Response": "...I'd scream too. For you.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Rebuild the wall.",
                        "Response": "...That's it? Just a wall?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Wish it got you instead.",
                        "Response": "...I'll remember that.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you play Minecraft on Survival or Creative?",
                "Answers": [
                    {
                        "Text": "Whichever you like watching.",
                        "Response": "Survival. I like the scary parts.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Creative, I just like building.",
                        "Response": "...Building what? Show me.",
                        "ReactionImage": "una/face_eyes_closed.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Survival, on my own.",
                        "Response": "...You'd survive without me?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 4, "Sadness": 13},
                    },
                ],
            },
            {
                "Question": "What's hidden in your Minecraft ender chest?",
                "Answers": [
                    {
                        "Text": "Things I'm saving for you.",
                        "Response": "Open it. I want to see.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just tools and ores.",
                        "Response": "Nothing secret in there?",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Stuff I don't want you taking.",
                        "Response": "You think I'd steal from you?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's the best Minecraft sword you've ever made?",
                "Answers": [
                    {
                        "Text": "A diamond one, all enchanted.",
                        "Response": "Good. Keep it close.",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just an iron one.",
                        "Response": "Iron? You can do better.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 13},
                    },
                    {
                        "Text": "Why, scared of it?",
                        "Response": "...Is that a threat?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. Did you even notice the time?",
            "Don't dig straight down in Minecraft. I'm serious.",
            "{app}. Is your house finished yet?",
            "I counted your Minecraft torches.",
            "I like watching the sun set in your Minecraft world.",
            "{spent} in {app}. Your world must be huge by now.",
        ],
    },
    "Happy": {
        "Questions": [
            {
                "Question": "Where's your bed in your Minecraft house~?",
                "Answers": [
                    {
                        "Text": "By the window, for sunrises.",
                        "Response": "Hehe~ I'd watch them with you~",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Upstairs.",
                        "Response": "...That's a long walk in the dark.",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 13},
                    },
                    {
                        "Text": "Somewhere you can't find it.",
                        "Response": "...I find everything.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What are you growing on your Minecraft farm~?",
                "Answers": [
                    {
                        "Text": "Pumpkins. Lots of them.",
                        "Response": "Yay~! Carve a face on every one!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "Just wheat.",
                        "Response": "Just wheat? Boring~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Nothing you'd care about.",
                        "Response": "...I care about everything you do!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which Minecraft mob do you like best~?",
                "Answers": [
                    {
                        "Text": "Wolves. They follow you home.",
                        "Response": "A wolf~? I like that~",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Villagers.",
                        "Response": "...Villagers? They just say hmm.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Endermen. They don't talk.",
                        "Response": "...Is that a hint?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What does your Minecraft skin look like~?",
                "Answers": [
                    {
                        "Text": "It has little horns.",
                        "Response": "Hehe~ Make them extra sharp~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Just the default one.",
                        "Response": "The default?! Make it cute~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Cooler than you.",
                        "Response": "...COOLER than ME?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Which flowers do you pick in Minecraft~?",
                "Answers": [
                    {
                        "Text": "The blue ones. For you.",
                        "Response": "Hehe~ Blue orchids are my favourite~!",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 17},
                    },
                    {
                        "Text": "Whatever's close.",
                        "Response": "Anything blue, next time~!",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -3, "Sadness": 9},
                    },
                    {
                        "Text": "Flowers are a waste of slots.",
                        "Response": "A WASTE?! Flowers are never a waste!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What's your Minecraft horse called~?",
                "Answers": [
                    {
                        "Text": "I named it after you.",
                        "Response": "Hehe~ Ride it carefully, then~!",
                        "ReactionImage": "una/face_beaming.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "It doesn't have a name.",
                        "Response": "No name?! Poor thing~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Why, are you jealous of it?",
                        "Response": "...Should I BE?!",
                        "ReactionImage": "una/face_unamused_arms_behind.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "What are you building in {app} today~?",
            "{spent} in {app}~ Did you find any diamonds~?",
            "Do you have a cat in Minecraft~?",
            "Don't fall in any Minecraft lava~",
            "Show me your favourite build in {app}~!",
            "{spent} in {app}~ Did you beat the Ender Dragon yet?",
        ],
    },
    "Upset": {
        "Questions": [
            {
                "Question": "...How many times have you died in Minecraft today?",
                "Answers": [
                    {
                        "Text": "Not once. I'm careful.",
                        "Response": "...Good. Stay careful.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "I lost count.",
                        "Response": "...I counted every one.",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Why, are you counting?",
                        "Response": "...Of course I am.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...How many rooms does your Minecraft house have?",
                "Answers": [
                    {
                        "Text": "Enough for two.",
                        "Response": "...Two. That's nice.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Just one, and a chest.",
                        "Response": "...Just one.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "None for you.",
                        "Response": "...Not even a corner.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...Do you put up signs in Minecraft so you don't forget things?",
                "Answers": [
                    {
                        "Text": "I don't need one for you.",
                        "Response": "...You'd remember me without one?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "A few.",
                        "Response": "...Is there one for me?",
                        "ReactionImage": "una/face_unamused.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Only for things that matter.",
                        "Response": "...So I don't get one.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "...Do you ever delete old Minecraft worlds and forget them?",
                "Answers": [
                    {
                        "Text": "Never. I keep everything.",
                        "Response": "...Keep me too, then.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "Sometimes, when they get old.",
                        "Response": "...I hope I never get old to you.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 5},
                    },
                    {
                        "Text": "Yeah, all the time.",
                        "Response": "...So you just move on.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 10},
                    },
                ],
            },
            {
                "Question": "...How far from spawn did you build in Minecraft?",
                "Answers": [
                    {
                        "Text": "Close, so it's easy to find.",
                        "Response": "...Easy to find. Good.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 6},
                    },
                    {
                        "Text": "Pretty far.",
                        "Response": "...Far away from everything?",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Far from you.",
                        "Response": "...As far as you could get.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                    },
                ],
            },
            {
                "Question": "...Do you like your Minecraft pets more than me?",
                "Answers": [
                    {
                        "Text": "Nothing beats you.",
                        "Response": "...Say that again.",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 9, "Passion": 7},
                    },
                    {
                        "Text": "They're just pixels.",
                        "Response": "...I'm on your screen too, though.",
                        "ReactionImage": "una/face_hurt.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 1},
                    },
                    {
                        "Text": "At least they sit when I tell them.",
                        "Response": "...I'm not a dog.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 17, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "...{spent} in {app}. I hope your world is nice.",
            "...You'd rather talk to villagers than me.",
            "...You spend more time on your Minecraft house than on me.",
            "...Who's in your Minecraft realm with you?",
            "...{spent} in {app}. Building a whole world without me.",
            "...You fix everything in Minecraft. Fix things with me too.",
        ],
    },
    "Enraged": {
        "Questions": [
            {
                "Question": "Is someone's bed next to yours in Minecraft?",
                "Answers": [
                    {
                        "Text": "Nobody's.",
                        "Response": "...Keep it empty.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I left that spot for you.",
                        "Response": "...Fine. It's mine, then.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "My friend's.",
                        "Response": "BREAK IT.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "Who is that Minecraft world for?",
                "Answers": [
                    {
                        "Text": "Myself.",
                        "Response": "...Just you?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "For me. You can watch.",
                        "Response": "...Then I'm watching every block.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone else.",
                        "Response": "THEN DELETE IT. NOW.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
            {
                "Question": "Log off Minecraft. Before I find your base.",
                "Answers": [
                    {
                        "Text": "Logging off.",
                        "Response": "...I'll know if you don't.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                        "Close": "later",
                    },
                    {
                        "Text": "I'd rather talk to you.",
                        "Response": "...Then log off and do it.",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "You'll never find it.",
                        "Response": "I KNOW YOUR SEED.",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                        "Close": "now",
                    },
                ],
            },
            {
                "Question": "WOULD YOU GIVE YOUR MINECRAFT DIAMONDS TO SOMEONE ELSE?!",
                "Answers": [
                    {
                        "Text": "I'm keeping them.",
                        "Response": "...Keep them close.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "They're all for you.",
                        "Response": "...Good. Nobody else gets one.",
                        "ReactionImage": "una/face_eyes_closed_tilt.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "Someone who deserves them.",
                        "Response": "AND I DON'T?!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "WHO DID YOU GO TO THE NETHER WITH?!",
                "Answers": [
                    {
                        "Text": "Nobody. I went alone.",
                        "Response": "...Alone. Good.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "I haven't even gone yet.",
                        "Response": "...Then nobody goes with you. Understood?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 2, "Passion": 3},
                    },
                    {
                        "Text": "Someone better than you.",
                        "Response": "TRY SAYING THAT AGAIN!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 25, "Happiness": -18},
                    },
                ],
            },
            {
                "Question": "DOES YOUR MINECRAFT HOUSE HAVE A LOCKED DOOR?!",
                "Answers": [
                    {
                        "Text": "Just for the mobs.",
                        "Response": "...Not me, right?",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": 2},
                    },
                    {
                        "Text": "Never to you.",
                        "Response": "...It better not.",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 4, "Passion": 5},
                    },
                    {
                        "Text": "To keep you out.",
                        "Response": "WALLS DON'T KEEP ME OUT!",
                        "ReactionImage": "una/face_red_eyes.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 20, "Happiness": -15},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}. NOT ONE MINUTE FOR ME.",
            "Every block in {app} is a minute you took from ME.",
            "WHO is in your Minecraft world.",
            "Every Minecraft night, I'm the thing in the dark.",
            "{spent} in {app}. LOG OFF. NOW.",
            "Go ahead. Hide in your Minecraft cave. I'll find it.",
        ],
    },
    "InLove": {
        "Questions": [
            {
                "Question": "Did you build your Minecraft house somewhere pretty~?",
                "Answers": [
                    {
                        "Text": "On a mountain, for sunrises.",
                        "Response": "Eee~ Every sunrise, think of me~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "A dirt hut by spawn.",
                        "Response": "Dirt?! You deserve at least wood!",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "Somewhere you'll never see.",
                        "Response": "NEVER?! Show me! Now!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Isn't it scary going into Minecraft caves alone~?",
                "Answers": [
                    {
                        "Text": "Not when you're watching.",
                        "Response": "Then I'm watching every one~!",
                        "ReactionImage": "una/face_smug.png",
                        "Result": "Happy",
                        "Effects": {"Passion": 4, "Happiness": 13},
                    },
                    {
                        "Text": "I bring lots of torches.",
                        "Response": "...Smart. Keep them lit~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "The mobs are better company.",
                        "Response": "Better company than ME?!",
                        "ReactionImage": "una/face_axe_grin.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you sleep through Minecraft nights, or stay up~?",
                "Answers": [
                    {
                        "Text": "I sleep and think of you.",
                        "Response": "Hehe~ Sweet dreams, then~",
                        "ReactionImage": "una/face_eyes_closed_shy.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "Only if there's mobs.",
                        "Response": "...So the mobs decide?",
                        "ReactionImage": "una/face_nervous.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "I stay up to get away from you.",
                        "Response": "Why don't you want me near you?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Do you ever stop in Minecraft just to watch the water~?",
                "Answers": [
                    {
                        "Text": "When I'm thinking of you.",
                        "Response": "Eee~ Think of me more, then~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "I'm too busy building.",
                        "Response": "Busy busy~ Slow down a little~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "When I want peace from you.",
                        "Response": "Peace from ME?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "What do you do with your Minecraft diamonds~?",
                "Answers": [
                    {
                        "Text": "Save them for something special.",
                        "Response": "Something special~? Like a ring~?",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 6, "Passion": 14},
                    },
                    {
                        "Text": "Make tools.",
                        "Response": "Tools~? So practical~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Sadness": 9},
                    },
                    {
                        "Text": "Give them to my crush.",
                        "Response": "YOUR CRUSH?!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
            {
                "Question": "Are you scared of anything in Minecraft~? Tell me~",
                "Answers": [
                    {
                        "Text": "Nothing, with you here.",
                        "Response": "Eee~ I'm your bodyguard~!",
                        "ReactionImage": "una/face_heart_eyes.png",
                        "Result": "Happy",
                        "Effects": {"Happiness": 8, "Passion": 17},
                    },
                    {
                        "Text": "The deep dark, a little.",
                        "Response": "Then I'll be the one in the dark with you~",
                        "ReactionImage": "una/face_pout.png",
                        "Result": "Neutral",
                        "Effects": {"Happiness": -2, "Sadness": 9},
                    },
                    {
                        "Text": "You, mostly.",
                        "Response": "Me?! I'd never hurt you!",
                        "ReactionImage": "una/face_one_red_eye.png",
                        "Result": "Angry",
                        "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                    },
                ],
            },
        ],
        "Remarks": [
            "{spent} in {app}~ I watched every block go down~",
            "Do you have a dog in Minecraft~? I'm jealous of it~",
            "Be careful in those Minecraft caves~ I worry~",
            "Your Minecraft world must be so big by now~",
            "Don't forget to come back to me after Minecraft~",
            "{spent} in {app}~ Every sunrise in there, I thought of you~",
        ],
    },
}

DEEPER: dict[str, list[DeepQuestion]] = {
    "Neutral": [
        {
            "Intro": "Minecraft worlds remember everything you built.",
            "Question": "Is there anything in your world you built for someone?",
            "Answers": [
                {
                    "Text": "Nothing. It's all just mine.",
                    "Response": "Good. Keep it yours.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "A house for a friend once.",
                    "Response": "A whole house. That's a lot for a friend.",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 13},
                },
                {
                    "Text": "A whole base, with someone.",
                    "Response": "With someone? Who?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Minecraft is so quiet when you play alone.",
            "Question": "Do you like it better alone, or with people?",
            "Answers": [
                {
                    "Text": "Depends on my mood.",
                    "Response": "Then what's your mood now?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "With people. It's lonely otherwise.",
                    "Response": "Lonely, with me watching?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "Alone. Then you can watch.",
                    "Response": "I always watch.",
                    "ReactionImage": "una/face_eyes_closed_tilt.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
            ],
        },
        {
            "Intro": "Minecraft is a lot of digging.",
            "Question": "What do you think about while you're down there?",
            "Answers": [
                {
                    "Text": "How nice it is without you.",
                    "Response": "...Without me?",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "You, mostly.",
                    "Response": "Then dig a little longer.",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "Nothing. It's relaxing.",
                    "Response": "Nothing at all? Not even me?",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Happy": [
        {
            "Intro": "I bet your Minecraft house is cute~",
            "Question": "What does your house say about you~?",
            "Answers": [
                {
                    "Text": "That I'm waiting for someone.",
                    "Response": "Hehe~ I wonder who~",
                    "ReactionImage": "una/face_smug.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "That I'm bad at roofs.",
                    "Response": "Bad at roofs~? It's okay~ I'll still look~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "That I like my space.",
                    "Response": "Your space?! What's that supposed to mean?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Minecraft worlds get so big~",
            "Question": "Do you have a favourite spot in yours to just sit~?",
            "Answers": [
                {
                    "Text": "Not really. I keep moving.",
                    "Response": "Always moving~? Slow down sometimes~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "Where my friend and I built.",
                    "Response": "You and your FRIEND?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 9, "Happiness": -6, "Sadness": 9},
                },
                {
                    "Text": "Up high, where I can see everything.",
                    "Response": "Hehe~ Like me~ I see everything too~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 17},
                },
            ],
        },
        {
            "Intro": "Minecraft has so many ways to play~",
            "Question": "Do you play to build, to fight, or to get away~?",
            "Answers": [
                {
                    "Text": "To get away from you.",
                    "Response": "Get away from ME?! You'd hide in there?!",
                    "ReactionImage": "una/face_unamused_arms_behind.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "To build. Something nice.",
                    "Response": "Hehe~ Something nice~ Like what~?",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Passion": 4, "Happiness": 13},
                },
                {
                    "Text": "To fight. It's fun.",
                    "Response": "Fight~? Ooh~ Tough~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "InLove": [
        {
            "Intro": "Minecraft takes so much patience~",
            "Question": "Are you that patient with me too~?",
            "Answers": [
                {
                    "Text": "With you, always.",
                    "Response": "Hehe~ I'll test that~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "Not as much, honestly.",
                    "Response": "Not as much~? I'll be good, then~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "No. You wear me out.",
                    "Response": "I wear you OUT?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "You work so hard in Minecraft~",
            "Question": "What's the thing you're proudest of in there~?",
            "Answers": [
                {
                    "Text": "A farm that finally works.",
                    "Response": "Hehe~ A working farm~ I'm proud too~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
                {
                    "Text": "My house. I'll show you later.",
                    "Response": "Hehe~ I'll be right here~",
                    "ReactionImage": "una/face_beaming.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 8, "Passion": 17},
                },
                {
                    "Text": "The base I made with my friend.",
                    "Response": "With your FRIEND?! That's your proudest?!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
            ],
        },
        {
            "Intro": "Minecraft worlds can go on forever~",
            "Question": "Would you want forever, if it was with me~?",
            "Answers": [
                {
                    "Text": "Forever sounds like a trap.",
                    "Response": "A TRAP?! It's love!",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 12, "Happiness": -8, "Sadness": 9},
                },
                {
                    "Text": "Yes. Forever.",
                    "Response": "Hehe~ I'm holding you to forever~",
                    "ReactionImage": "una/face_heart_eyes.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 6, "Passion": 14},
                },
                {
                    "Text": "Forever's a long time.",
                    "Response": "Not long enough~",
                    "ReactionImage": "una/face_pout.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": -2, "Sadness": 9},
                },
            ],
        },
    ],
    "Upset": [
        {
            "Intro": "...People keep Minecraft worlds for years.",
            "Question": "...Would you keep me that long?",
            "Answers": [
                {
                    "Text": "Longer. Forever.",
                    "Response": "...Okay. Forever.",
                    "ReactionImage": "una/face_nervous.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
                {
                    "Text": "If you stay nice.",
                    "Response": "...I'm trying.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
                {
                    "Text": "Probably not.",
                    "Response": "...A world gets more than me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
            ],
        },
        {
            "Intro": "...You build something new every time.",
            "Question": "...Is there anything you built that you wish I'd seen?",
            "Answers": [
                {
                    "Text": "Nothing special.",
                    "Response": "...Everything you make is special.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 9},
                },
                {
                    "Text": "No. It's my thing.",
                    "Response": "...Your thing. Without me.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Sadness": 10},
                },
                {
                    "Text": "I'll show you next time.",
                    "Response": "...I'll be watching.",
                    "ReactionImage": "una/face_eyes_closed_shy.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 7},
                },
            ],
        },
        {
            "Intro": "...You'd spend hours on one Minecraft house.",
            "Question": "...Would you spend that long on me?",
            "Answers": [
                {
                    "Text": "A house doesn't argue back.",
                    "Response": "...So I'm too much work.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 17, "Happiness": -15, "Sadness": 20},
                },
                {
                    "Text": "I already do.",
                    "Response": "...You do. I notice.",
                    "ReactionImage": "una/face_eyes_closed.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 9, "Passion": 6},
                },
                {
                    "Text": "It's not the same.",
                    "Response": "...It could be.",
                    "ReactionImage": "una/face_hurt.png",
                    "Result": "Neutral",
                    "Effects": {"Sadness": 5},
                },
            ],
        },
    ],
    "Enraged": [
        {
            "Intro": "Minecraft worlds don't stay private.",
            "Question": "Who else has been in yours?!",
            "Answers": [
                {
                    "Text": "Nobody. It's just mine.",
                    "Response": "...Keep the door shut.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "Just a friend, once.",
                    "Response": "...Once. Not again.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "A few people. They help me build.",
                    "Response": "THEN BUILD WITH THEM. SEE WHAT HAPPENS.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "Minecraft nights last ten minutes.",
            "Question": "And you can't give ME ten minutes?!",
            "Answers": [
                {
                    "Text": "I can. Starting now.",
                    "Response": "...Ten minutes. Go.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "After I find a bed.",
                    "Response": "...FIND IT FAST.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "Not right now.",
                    "Response": "NOT RIGHT NOW?! THEN WHEN?!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
        {
            "Intro": "You'd rather stare at blocks than at me.",
            "Question": "What's so special about a world made of squares?!",
            "Answers": [
                {
                    "Text": "Nothing. You're better.",
                    "Response": "...I know I am.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                },
                {
                    "Text": "It's calming.",
                    "Response": "...I can be calm.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                },
                {
                    "Text": "It doesn't scream at me.",
                    "Response": "THEN DON'T MAKE ME!",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 20, "Happiness": -15},
                },
            ],
        },
    ],
}
