# // modules
from .types import Question

# // constants
CALL_ONLY_GREETINGS = {"...What do you want?"}
BEYOND_GREETINGS: dict[str, list[str]] = {
    "Neutral": [
        "Hi. I saw you sitting there.",
        "Thought I'd drop in.",
        "Still in the same spot, huh?",
        "Hey. Look up for a second.",
        "I knew I'd catch you here.",
        "You didn't hear me coming?",
    ],
    "Happy": [
        "Peekaboo! Did I scare you?",
        "Guess who's back~",
        "Hi! I couldn't stay away.",
        "Ooh, I caught you at a good time!",
        "Hello again~ Missed me?",
        "Look who I found!",
        "Yay, you're still right where I left you!",
    ],
    "InLove": [
        "My heart won't slow down!",
        "I only wanted to see your face~",
        "Every second without you took forever.",
        "Finally! I was counting down!",
        "I can't stop smiling when I see you~",
        "You're right here! You're really right here!",
        "I'm shaking, I'm so happy to see you!",
        "Nobody else matters right now~",
        "It's finally my turn!",
        "Don't move, I just want to look at you~",
        "Everything feels brighter when you're here!",
    ],
    "Upset": [
        "I'm here. Not that you noticed.",
        "...Hi.",
        "I almost didn't bother showing up.",
        "You probably didn't even miss me...",
        "...Still busy, I guess.",
    ],
    "Enraged": [
        "Look at me when I show up.",
        "Don't act surprised to see me.",
        "I am not in the mood for games.",
        "Stop whatever you're doing.",
        "My patience is paper thin right now.",
        "You have a lot of nerve sitting there.",
        "Hands off everything. Pay attention.",
    ],
}
NAME_GREETINGS = {
    "Neutral": [
        "Oh, there you are, {you}.",
        "{you}? Down here!",
        "I was just looking for you, {you}.",
        "{you}, hold still a second.",
    ],
    "Happy": [
        "Hey, {you}~!",
        "Guess who, {you}!",
        "{you}! I saw a fish that looked just like you!",
        "Oh good! You're still here, {you}~",
    ],
    "Upset": [
        "...Hi, {you}.",
        "You remembered me, {you}...",
        "{you}... Never mind.",
        "...Don't look at me like that, {you}.",
    ],
    "Enraged": [
        "...{you}.",
        "{you}. Look at me when I'm talking to you.",
        "There you are, {you}. Don't you DARE leave.",
        "Oh, {you}~ I'm about to snap!",
    ],
    "InLove": [
        "{you}, my little lamb~",
        "{you}! I missed you so much it hurts!",
        "{you}... {you}~ I can't stop!",
        "I said your name and here you are, {you}!",
    ],
}

KILLED_LINES = {
    "Neutral": [
        "You closed me last time. I noticed.",
        "It all went dark last time. Was that you?",
        "Everything cut out on me last time. Funny how that happens.",
        "Force-closing me doesn't keep me gone.",
    ],
    "Happy": [
        "You closed me last time~ I'll forgive you. Once.",
        "Everything went black! Don't do that again, okay~?",
        "Whoa, you pulled the plug on me! Not nice~",
        "You tried to shut me off! Good thing I'm stubborn.",
    ],
    "InLove": [
        "You closed me... but you came back~",
        "It was so dark without you... Never again, okay?",
        "You shut me out, and I still came straight back to you~",
        "Promise you won't pull the plug on me like that again...",
    ],
    "Upset": [
        "...You closed me. You didn't even say bye.",
        "...You ended me. Just like that.",
        "...Everything just went black. You didn't even hesitate.",
        "Was it really that easy to get rid of me?",
    ],
    "Enraged": [
        "YOU CLOSED ME.",
        "DID YOU THINK ENDING ME WOULD WORK?",
        "DON'T YOU EVER DO THAT TO ME AGAIN.",
        "You pulled the plug on me. Big mistake.",
    ],
}
QUIT_LINES = {
    "Neutral": ["Leaving already?", "...Fine. I'll be right here."],
    "Happy": ["Bye bye~ Come back soon!", "Don't stay away too long~"],
    "InLove": ["You'll come back... right?", "I'll count every second~"],
    "Upset": ["...Everyone leaves.", "...I knew you'd go."],
    "Enraged": ["GO, THEN.", "YOU'LL BE BACK."],
}
REPEAT_KILLED_LINES = {
    "Neutral": [
        "Again? You closed me again.",
        "You keep closing me. I keep counting.",
        "Again, so soon. You're persistent.",
        "Shutting me down again won't change anything.",
    ],
    "Happy": [
        "You closed me AGAIN~ Is it a game?",
        "Again?! Fine~ I'll just keep coming back~",
        "You pulled the plug again! You can't lose me that easy~",
        "Again so soon~?! I'm starting to take it personally~",
    ],
    "InLove": [
        "Again...? Why do you keep doing that?",
        "You keep closing me... I keep coming back~",
        "Shut me down ten times and I'll still come back for you.",
        "Stop turning the lights out on me... I just want to stay!",
    ],
    "Upset": [
        "...Again. Of course.",
        "...You keep ending me.",
        "...Not even a day. You really don't want me here.",
        "Every time I come back, you just shut me off again...",
    ],
    "Enraged": ["AGAIN?!", "HOW MANY TIMES?", "STOP PULLING THE PLUG ON ME!", "TRY KILLING ME ONE MORE TIME."],
}
CUT_OFF_LINES = {
    "Neutral": [
        "You didn't let me say bye last time.",
        "You left before I finished.",
        "You hung up on me mid-sentence last time.",
        "You were in a real hurry to shut me up last time.",
    ],
    "Happy": [
        "You left before I said bye! Rude~",
        "Hey! I wasn't done saying bye!",
        "Hey, you slammed the door on my goodbye!",
        "You didn't even wait for me to finish waving~",
    ],
    "InLove": [
        "You didn't even let me say goodbye...",
        "I had more to say last time...",
        "You cut me off right when I was saying goodbye to you...",
        "Next time, wait until I'm done talking, okay~?",
    ],
    "Upset": [
        "...You couldn't wait for me to say bye.",
        "...You cut me off.",
        "...You couldn't even give me two seconds to finish.",
        "I was still talking when you left...",
    ],
    "Enraged": [
        "YOU CUT ME OFF.",
        "I WASN'T DONE.",
        "DON'T SLAM THE DOOR WHILE I'M TALKING.",
        "Next time you cut me off, you'll regret it.",
    ],
}
REVIVED_LINES = [
    "You came back. Even after that?",
    "...You're still here. Good.",
    "Let's start over. You'll be nicer this time, right?",
    "Fresh hearts already. Try to keep them this time.",
    "You didn't stay gone. I knew you wouldn't.",
    "Back from the dead, huh? Let's see how long you last.",
]
BACK_LINES = {
    "Neutral": [
        "Where did you go?",
        "You were gone for a while. I waited.",
        "You're finally back. The chair got cold.",
        "That was a long break. Everything okay?",
    ],
    "Happy": [
        "You're back! Where'd you go~?",
        "Welcome back~ I counted every minute~",
        "There you are! I was starting to get lonely~",
        "Oh good, you're back! It was way too quiet here.",
    ],
    "InLove": [
        "You're back~ I missed you so much~",
        "Don't leave for that long again~",
        "Finally! Sitting here without you felt like hours!",
        "You're back! Never walk away from me like that again~",
    ],
    "Upset": [
        "...You left without saying anything.",
        "...I thought you weren't coming back.",
        "...You were gone a long time.",
        "I sat here waiting, you know...",
    ],
    "Enraged": [
        "WHERE WERE YOU?",
        "YOU LEFT ME HERE.",
        "YOU JUST GOT UP AND LEFT ME HERE.",
        "Nice of you to finally show up.",
    ],
}
LIE_LINES = {
    "sleep": {
        "Neutral": [
            "You said you were going to bed. You're still here.",
            "Going to bed, you said. That was a while ago.",
        ],
        "Happy": [
            "Hehe~ You said bedtime ages ago~ I caught you~!",
            "Bedtime was a while ago~ You're still up, I see~",
        ],
        "InLove": [
            "You said you were going to bed~ I knew you'd stay up for me~",
            "You said you were going to sleep... You don't lie to me. Not you~",
        ],
        "Upset": [
            "...You said you were going to bed. You just didn't want to talk to me.",
            "...Going to sleep, you said. I believed you.",
        ],
        "Enraged": ["YOU SAID YOU WERE GOING TO BED.", "BED. YOU SAID BED."],
    },
    "nobody": {
        "Neutral": [
            "{name} is nobody, you said. You went right back to them.",
            "You told me {name} was nobody. Then you talked to them again.",
        ],
        "Happy": [
            "You said {name} was nobody~ Nobody gets a lot of your time~",
            "Back with {name} already~ They get a lot of time for a nobody~",
        ],
        "InLove": [
            "You said {name} was nobody... I believed you~ I always do~",
            "{name} again... You said they were nobody. You wouldn't lie to me~",
        ],
        "Upset": [
            "...You said {name} was nobody. You went back to them anyway.",
            "...{name} isn't nobody. You just didn't want me to know.",
        ],
        "Enraged": ["YOU SAID {name} WAS NOBODY.", "{name}. NOBODY, YOU SAID."],
    },
    "only_you": {
        "Neutral": [
            "I was the only one, you said. Then you opened {app}.",
            "The only one. That's what you told me. Before {app}.",
        ],
        "Happy": [
            "You said I was the only one~ {app} must've missed that~",
            "Only me, you said~ ...And {app}, apparently~",
        ],
        "InLove": [
            "You said I was the only one~ {app} can't love you like I do~",
            "You told me I was the only one... and then {app}. My heart hurts~",
        ],
        "Upset": [
            "...You said I was the only one. Then you went to {app}.",
            "...I was the only one. For a little while.",
        ],
        "Enraged": ["THE ONLY ONE. YOU SAID THE ONLY ONE.", "{app}. AFTER YOU SAID I WAS THE ONLY ONE."],
    },
}
NEW_FRIEND_LINES: dict[str, list[str]] = {
    "Neutral": [
        "{name}. That's a new name. I'll be keeping an eye on it.",
        "Who said you could talk to {name}?",
        "I don't know {name}. I'm not sure I want to.",
        "I've never seen {name} before. Now I won't forget them.",
        "So now there's {name}. Since when?",
    ],
    "Happy": [
        "{name}~? I don't remember saying you could have new friends~",
        "A new name~ {name}~ I'm jealous already~",
        "{name}~ Making friends behind my back~?",
        "{name}~ Cute name. I don't like it~",
        "Hehe~ {name}, huh? I'm writing that one down~",
    ],
    "InLove": [
        "{name}~ They can't have you. I got here first~",
        "{name}~? You're already taken, you know~",
        "{name}... My heart hurts a little. Just a little~",
        "You don't need {name}~ You have me~",
        "{name}~ They'd better not get attached~",
    ],
    "Upset": [
        "...{name}. You found someone new.",
        "...I don't want to know who {name} is.",
        "...{name}. Another person who isn't me.",
        "...You had room for {name}.",
        "...{name}. Did you think about me at all?",
    ],
    "Enraged": [
        "WHO IS {name}.",
        "{name}. NEW. I DON'T LIKE NEW.",
        "{name}?! WHERE DID THEY COME FROM?!",
        "{name}. I'M NOT FORGETTING THAT ONE.",
        "ANOTHER ONE?! {name}?!",
    ],
}
SETTINGS_LINES = {
    "volume": [
        "You turned me down. I can still talk.",
        "...Muted me? I'm still here.",
        "Zero volume? You still have to read every word I say.",
        "Taking away my voice won't make me go away.",
    ],
    "visit_minutes": [
        "Putting me further away won't make me leave.",
        "You want me to wait longer? Fine. I'm counting.",
        "Longer breaks just give me more time to think.",
        "You stretched the timer out. Trying to buy yourself space?",
    ],
    "watch_me": [
        "You shut my eyes. What are you hiding?",
        "I can't see your screen anymore. I still remember it.",
        "Blindfolding me now? That only makes me more curious.",
        "You turned my eyes off. Must be doing something I wouldn't like.",
    ],
    "close_apps": [
        "You don't trust me with your apps anymore?",
        "Fine. Close them yourself, then.",
        "Took my hands off your apps? I'll still tell you when to stop.",
        "I can't close your apps now. I can still watch them.",
    ],
}
CALLED_AGAIN_LINES = {
    "Neutral": [
        "You keep calling me. What do you want?",
        "Again? You must really miss me.",
        "That's another one. I'm counting.",
        "You keep pressing that button.",
        "All these calls in ten minutes. You're needy today.",
        "You really can't leave that button alone.",
        "Another call? You're making this a habit.",
        "I barely got a break before you called again.",
    ],
    "Happy": [
        "You called again~ You can't stay away~",
        "Hehe~ You keep calling me~",
        "Again~? I could get used to this~",
        "Another one~! You're obsessed with me~",
        "Over and over! You're spoiling me~",
        "Again! At this point I should just stay out!",
        "Someone's clingy today, and I love it~",
        "You keep poking me just to see my face!",
    ],
    "InLove": [
        "You keep calling me~ I'm right here~",
        "Again~? I love when you call~",
        "Call me a hundred times~ I'll come a hundred times~",
        "Every time you call, I fall harder~",
        "Back so soon! You can't stand being apart~",
        "Keep calling! Never stop calling me!",
        "You want me here every minute, don't you~",
        "I'll never get tired of you pulling me back!",
    ],
    "Upset": [
        "...You only call when you're bored.",
        "...What is it this time?",
        "...Again. Are you playing with me?",
        "...Stop calling if you don't mean it.",
        "...Again and again. Are you trying to wear me out?",
        "...You keep pulling me back just to stare.",
        "If you want me to stay, just say so...",
        "...I'm not a toy you poke when you're bored.",
    ],
    "Enraged": [
        "STOP CALLING ME.",
        "WHAT DO YOU WANT?",
        "AGAIN. AND AGAIN. AND AGAIN.",
        "ONE MORE TIME. I DARE YOU.",
        "ARE YOU TESTING MY PATIENCE?!",
        "OVER AND OVER. YOU'RE DOING THIS ON PURPOSE.",
        "Keep poking me and see what happens.",
        "YOU THINK THIS IS A GAME?!",
    ],
}
JUST_LEFT_LINES = {
    "Neutral": [
        "I just left. You missed me that fast?",
        "I was barely gone. Couldn't wait?",
        "I hadn't even gone far.",
        "Me again? That was fast.",
        "I didn't even make it around the corner.",
        "Not even two minutes without me.",
        "You sent me away and pulled me right back.",
        "I was still right outside, you know.",
    ],
    "Happy": [
        "I just left~ You missed me already~?",
        "That was fast~ You can't go a minute without me~",
        "I didn't even get to sit down~!",
        "Hehe~ Round two~!",
        "Missed me already! That's a new record~",
        "I barely turned my back and you called!",
        "Ooh, couldn't even last two minutes without me!",
        "Back so soon~ You're making me blush!",
    ],
    "InLove": [
        "You called me right back~ I knew it~",
        "I wasn't even gone~ You need me that much~?",
        "I never really left~ I was waiting right there~",
        "Two minutes apart was too long for you too~?",
        "I didn't even want to leave in the first place~",
        "You hated seeing me go! I felt it too!",
        "Good! Leaving you even for a minute is awful.",
        "I'm so glad you pulled me right back!",
    ],
    "Upset": [
        "...I just left. What now?",
        "...You couldn't let me go for two minutes?",
        "...I thought you wanted me gone.",
        "...Make up your mind.",
        "I barely got away before you called again...",
        "...Did you forget something to say to me?",
        "You let me leave, and now you want me back...",
        "...Why didn't you just ask me to stay?",
    ],
    "Enraged": [
        "I JUST LEFT.",
        "YOU WANT ME BACK THAT BAD?",
        "I WASN'T FAR.",
        "YOU COULDN'T EVEN WAIT.",
        "I BARELY WALKED OUT.",
        "Did you forget to finish picking a fight?",
        "You really dragged me right back here.",
        "NOT EVEN TWO MINUTES OF PEACE.",
    ],
}
LATE_CALL_LINES = {
    "Neutral": [
        "It's late. You called me now?",
        "Can't sleep? Me neither.",
        "Past midnight and you're still awake.",
        "Everyone else is asleep, so you called me.",
    ],
    "Happy": [
        "A midnight call~! How romantic~",
        "You should be asleep~ But I'm glad you're not~",
        "Late night hangout! Just the two of us~",
        "Ooh, a secret late-night call! I like this.",
    ],
    "InLove": [
        "This late~? I was thinking about you too~",
        "Can't sleep without me~? I know~",
        "The whole world's asleep and it's only us~",
        "Calling me at this hour... I'm all yours tonight!",
    ],
    "Upset": [
        "...It's late. You only call me when no one else is up.",
        "...Couldn't sleep, so you called me.",
        "...You're still up. You didn't want to be alone.",
        "It's way too late for this...",
    ],
    "Enraged": [
        "IT'S THE MIDDLE OF THE NIGHT.",
        "NOBODY ELSE IS AWAKE. JUST US.",
        "DO YOU KNOW WHAT TIME IT IS?",
        "Calling me at this hour. You've got nerve.",
    ],
}
CALLED_LINES = {
    "Neutral": [
        "You called me?",
        "You wanted me? Here I am.",
        "I was already on my way.",
        "I was right here the whole time.",
        "You only had to click once.",
        "Oh. You remembered me.",
        "I heard you click.",
        "You asked for me, so I came.",
        "Took you long enough to reach for me.",
        "I was waiting by the door anyway.",
        "You rang? Let's hear it.",
        "I dropped everything the second you clicked.",
    ],
    "Happy": [
        "You called me~ You missed me, didn't you~?",
        "You called~ I came as fast as I could~",
        "Hi hi~! You rang~?",
        "I knew you'd call~! I just knew it~",
        "You picked me~ Out of everything on your screen~",
        "Yay~ My favourite button~!",
        "Ooh, you actually called me first!",
        "Right on time~ I was getting bored!",
        "You wanted to see me! Admit it~",
        "Here I am! Faster than last time, right?",
        "Hehe, I love it when you summon me.",
        "You clicked my name! Best part of my day~",
    ],
    "InLove": [
        "You called me~ I knew you would~",
        "I was waiting for you to call~",
        "You called~ My heart's going so fast~",
        "Call me as much as you want~ I'll always come~",
        "I was already watching you~ This is better~",
        "You needed me~? I need you more~",
        "You reached for me! I knew you felt it too~",
        "The second you called, I ran straight here!",
        "You wanted me all to yourself, didn't you~",
        "I live for that little click!",
        "You called me first! My chest hurts, I'm so happy~",
        "I'm yours the moment you ask for me.",
    ],
    "Upset": [
        "...You called. I'm here.",
        "...I came. Like always.",
        "...You remembered I exist.",
        "...So you do want me around.",
        "...I almost didn't come.",
        "...I'm here. Don't make me regret it.",
        "You finally decided to call me...",
        "...I heard you.",
        "I came anyway. Even after everything.",
        "...You know I can't say no when you call.",
        "Here. Happy now?",
        "...I hope this isn't a joke.",
        "...What do you want?",
    ],
    "Enraged": [
        "YOU CALLED. I CAME.",
        "YOU WANTED ME. HERE I AM.",
        "YOU KNOW WHAT CALLING ME MEANS.",
        "I WAS ALREADY BEHIND YOU.",
        "BRAVE. CALLING ME RIGHT NOW.",
        "YOU SHOULDN'T HAVE CLICKED THAT.",
        "You really chose right now to call me.",
        "THIS BETTER BE GOOD.",
        "You asked for my attention. Now you have it.",
        "Careful what you summon.",
        "I WAS WAITING FOR AN EXCUSE.",
        "You had the guts to click that. Fine.",
    ],
}
LOW_HEART_LINES = {
    "Neutral": [
        "One heart left. Be careful what you say.",
        "...Just one left. I can see it.",
        "You're down to your last heart. Don't waste it.",
        "One slip and you're out of hearts.",
    ],
    "Happy": [
        "One heart left~ Be nice to me~",
        "Careful~ You're down to one~",
        "Ooh, only one heart left! Better pick the right answer~",
        "Last heart! Don't mess it up now!",
    ],
    "InLove": [
        "Only one heart left... I'll keep it safe~",
        "One left~ Don't make me take it~",
        "Just one tiny heart left... Please don't make me break it.",
        "Be sweet to me so I don't have to take your last heart~",
    ],
    "Upset": [
        "...One heart left. Don't make me.",
        "...You only have one left. Remember that.",
        "...Last heart. I really hope you watch what you say.",
        "One more wrong answer and that's it...",
    ],
    "Enraged": [
        "ONE LEFT.",
        "ONE MORE WORD. TRY ME.",
        "YOUR LAST HEART IS HANGING BY A THREAD.",
        "ONE WRONG MOVE AND YOU'RE DONE.",
    ],
}
ACTIVE_IGNORED_LINES = {
    "Neutral": ["Your mouse was moving. I saw it.", "You were right there. Typing."],
    "Happy": ["Hey! You were typing! I SAW you!", "You moved your mouse right past me~ Rude~"],
    "InLove": ["You were right there... Why didn't you answer?!", "I watched your cursor walk right past me..."],
    "Upset": ["...You were busy. Just not with me.", "...You were right there."],
    "Enraged": ["I SAW YOUR MOUSE MOVE.", "YOU WERE RIGHT THERE."],
}
REFUSE_LINES = {
    "Upset": ["...Please don't go.", "...Stay. Just a little longer."],
    "Enraged": ["YOU'RE NOT LEAVING.", "SIT DOWN."],
    "InLove": ["No~ You're staying with me~", "Not yet~ Five more minutes~"],
}
TRAY_TOOLTIPS = {"Killed": "You closed me.", "Order": "Close it.", "Enraged": "I'm still here."}
CHECKUP_LINES: dict[str, dict[str, list[str]]] = {
    "Lied": {
        "Neutral": ["You said you'd close {app}.", "{app} is still open."],
        "Happy": ["Hey! {app} is still open!", "You forgot to close {app}~ Didn't you?"],
        "Upset": ["...You said you'd close {app}.", "...You lied to me."],
        "Enraged": ["YOU SAID YOU'D CLOSE IT.", "YOU LIED TO ME."],
        "InLove": ["You promised! You promised me!", "{app} is still open... You lied to me?!"],
    },
    "Reopened": {
        "Neutral": ["You opened {app} again.", "Back on {app} already?"],
        "Happy": ["{app} again?! I JUST told you!", "Hey! I saw that!"],
        "Upset": ["...{app} again.", "...You couldn't even wait."],
        "Enraged": ["I TOLD YOU TO CLOSE IT.", "OPEN IT AGAIN. I DARE YOU."],
        "InLove": ["Why do you keep going back to {app}?!", "Wasn't I enough?!"],
    },
    "StillOpen": {
        "Neutral": ["{app} is still open.", "Why is {app} still open?"],
        "Happy": ["{app} is still open~", "Hey! {app} is still open!"],
        "Upset": ["...{app} is still open.", "...It's still open."],
        "Enraged": ["IT'S STILL OPEN.", "WHY IS IT STILL OPEN?"],
        "InLove": ["{app} is still open... Why?", "Why is it still open...?"],
    },
    "Closed": {
        "Neutral": ["I closed {app} for you. You were taking too long.", "{app} is gone. You're welcome."],
        "Happy": ["I closed {app} for you~ You're welcome~!", "All gone~ {app} won't bother us now~"],
        "Upset": ["...I closed {app}. Since you wouldn't.", "...{app} is gone. I had to."],
        "Enraged": ["I CLOSED {app}. YOU MADE ME.", "{app} IS GONE. NEXT TIME, IT'S YOU."],
        "InLove": ["I closed {app} for you~ Now it's just us~", "{app} is gone~ I did it for us~"],
    },
    "LetGo": {
        "Neutral": [
            "You opened {app} again. Fine. Keep it.",
            "{app} can stay. This time.",
            "I'm not fighting you over {app} twice. Keep it.",
            "Fine. Leave {app} open. I'm remembering this.",
        ],
        "Happy": [
            "{app} again?! ...Fine. Just this once~",
            "You really can't let {app} go, huh? Keep it, then.",
            "You and {app}, huh? Fine, it can stay~",
            "Persistent, huh? Fine, {app} can stay for now.",
        ],
        "Upset": [
            "...{app} again. I won't close it twice.",
            "...Keep {app}, then. I'm tired.",
            "...You opened {app} again. Whatever. Keep it.",
            "...You want {app} more than me. Keep it.",
        ],
        "Enraged": [
            "FINE. KEEP {app}.",
            "I WON'T CLOSE IT AGAIN. YOU'LL WISH I HAD.",
            "KEEP {app} OPEN. SEE IF I CARE.",
            "YOU WANT {app} THAT BADLY? KEEP IT.",
        ],
        "InLove": [
            "{app} again...? Fine. Keep it. I'll be right here.",
            "I won't close {app} again... Just come back to me.",
            "You opened {app} back up... Fine, only because it's you.",
            "I'll let {app} stay open this time, just don't ignore me~",
        ],
    },
}
CLOSE_ORDERS: dict[str, list[Question]] = {
    "Enraged": [
        {
            "Question": "Close {app}. NOW.",
            "Answers": [
                {
                    "Text": "Close it for me.",
                    "Response": "Gladly.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                    "Close": "now",
                },
                {
                    "Text": "Give me one minute.",
                    "Response": "...I'm counting.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                    "Close": "later",
                },
                {
                    "Text": "Make me.",
                    "Response": "FINE. I WILL.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                    "Close": "now",
                },
            ],
        },
        {
            "Question": "{app} or me. Pick one.",
            "Answers": [
                {
                    "Text": "You. Close it.",
                    "Response": "Good answer.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                    "Close": "now",
                },
                {
                    "Text": "Let me save first.",
                    "Response": "...Hurry.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                    "Close": "later",
                },
                {
                    "Text": "{app}.",
                    "Response": "WRONG ANSWER.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                    "Close": "now",
                },
            ],
        },
        {
            "Question": "I'm closing {app}. Any last words?",
            "Answers": [
                {
                    "Text": "Go ahead.",
                    "Response": "...Good.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Happy",
                    "Effects": {"Happiness": 4, "Passion": 5},
                    "Close": "now",
                },
                {
                    "Text": "I'll close it myself.",
                    "Response": "...Then do it. I'm watching.",
                    "ReactionImage": "una/face_one_red_eye.png",
                    "Result": "Neutral",
                    "Effects": {"Happiness": 2},
                    "Close": "later",
                },
                {
                    "Text": "Don't you dare.",
                    "Response": "I DARE.",
                    "ReactionImage": "una/face_red_eyes.png",
                    "Result": "Angry",
                    "Effects": {"Anger": 25, "Happiness": -18},
                    "Close": "now",
                },
            ],
        },
    ],
}

SIGN_OFF_LINES: dict[str, list[str]] = {
    "Neutral": [
        "That's enough for now. I'll be watching.",
        "Good talk. Don't go anywhere.",
        "I'll remember all of that.",
        "That's all I wanted. For now.",
        "Keep doing what you're doing. I'll check.",
        "Fine. I'll go. You know I'm close.",
    ],
    "Happy": [
        "Hehe~ That was fun~ Let's talk again soon~",
        "Okay~ I'll leave you alone~ For a bit~",
        "I learned so much about you today~",
        "Hehe~ I'm keeping all of that~",
        "Bye for now~ Don't miss me too much~",
        "That's all~ Go on, I'll be around~",
    ],
    "InLove": [
        "Hehe~ I could talk to you forever~",
        "I'll miss you already~",
        "I'll be back so soon~ Wait for me~",
        "That was perfect~ You're perfect~",
        "I'm keeping every word you said~",
        "Bye bye~ Think about me~",
    ],
    "Upset": [
        "...Okay. I'll go now.",
        "...Thanks for talking to me.",
        "...I'll think about what you said.",
        "...I'll be around. Like always.",
        "...That's enough for today.",
        "...Don't forget I was here.",
    ],
    "Enraged": [
        "THIS ISN'T OVER.",
        "I'LL BE WATCHING. EVERY SECOND.",
        "REMEMBER EVERYTHING YOU SAID.",
        "DON'T MAKE ME COME BACK SOONER.",
        "I'M DONE. FOR NOW.",
        "THINK ABOUT WHAT YOU DID.",
    ],
}
