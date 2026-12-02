"""Learn AI Daily — How apps hack your brain: 21 hand-written reels, light "finance-blue" theme.

Psychology and design facts that are well documented; anecdotes are attributed. Each reel ends with a way to take control.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="finance-blue", header="LEARN AI DAILY · BRAIN & APPS", end_tag="APPS, EXPLAINED",
              end_line="Follow Learn AI Daily to see how your apps really work.")
CTA_TAGS = "#learnai #psychology #digitalwellbeing"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "why-infinite-scroll-never-ends", "Why infinite scroll never ends",
    ("📜", "The feed that", "never ends", "g", "Why <u>infinite scroll</u> works", ["no bottom", "no stop cue", "habit"]),
    "Why can you scroll for an hour without noticing? 📜\n\nInfinite scroll removed the natural stopping point — no \"page 2\", no bottom. Without a cue to stop, your brain keeps going. Aza Raskin, who's credited with inventing infinite scroll, has since spoken about regretting how addictive it became.\n\nAdd your own stopping cue: a timer or an app limit.",
    "#infinitescroll #socialmedia #screentime #attention #uxdesign",
    S("📜", "You open an app for one minute, and an hour disappears. There's a design reason for that.",
      B(0, 1, NUM(1, 60, 60, " min", label="\"just one minute\"", size=240, dur=1.6, color="r"), H("an hour *gone*", 420, 150, at=1.6))),
    S("📄", "Websites used to have pages. You'd reach the bottom and decide whether to click next.",
      B(0, 1, CARD('<div style="text-align:center">… end of page …<br><b style="color:var(--green)">Page 2 →</b></div>', 60),
        H("a natural *stopping point*", 420, 120, at=1.0))),
    S("♾️", "Infinite scroll removed that. New content loads before you reach the end, so there's never a bottom.",
      B(0, 1, EMO("♾️", 40, 220), H("there's *no bottom*", 360, 140, at=.4))),
    S("🧠", "Without a cue to stop, your brain just keeps going. The decision to stop never comes up.",
      B(0, 1, FLOW([("👆", "scroll"), ("🆕", "new post"), ("🔁", "repeat")], 60, step=.6), H("no cue = *no stop*", 520, 140, at=2.0))),
    S("🗣️", "Aza Raskin, credited with inventing infinite scroll, has since spoken about regretting how addictive it became.",
      B(0, 1, BUB("inventor", "has said he regrets how addictive it became", 60, typed=False), H("even the *inventor*", 440, 140, at=1.2))),
    S("⏲️", "So add your own stopping cue. A timer, or an app limit, that asks you to decide.",
      B(0, 1, CHK(["Set an app limit", "Use a timer", "Scroll on purpose"], 80, step=1.0))),
))

# 2
T.append(topic(
    "pull-to-refresh-slot-machine", "Why pull-to-refresh feels like a slot machine",
    ("🎰", "Your feed works like", "a slot machine", "r", "<u>Variable rewards</u> explained", ["pull", "maybe", "repeat"]),
    "Pull down to refresh… and maybe something new appears. 🎰\n\nThat \"maybe\" is the hook. Psychologists call it variable rewards: when a reward comes unpredictably, we check far more often than when it's guaranteed — the same principle slot machines use. Design critics often compare pull-to-refresh to pulling a lever.\n\nTurning off non-essential notifications breaks the loop.",
    "#variablerewards #dopamine #socialmedia #behaviordesign #psychologyfacts",
    S("🎰", "Pull down to refresh, and maybe something new appears. That maybe is the whole trick.",
      B(0, 1, EMO("👇", 60, 200), H("*maybe* something new", 380, 130, at=.6))),
    S("🐀", "Psychologists call it variable rewards. When a reward comes unpredictably, we check far more often.",
      B(0, 1, VS(("predictable", "^😐^", "check less", "a"), ("unpredictable", "*🤩*", "check more", "g"), 60))),
    S("🎰", "It's the same principle slot machines use. You never know which pull will pay off.",
      B(0, 1, TOKS(["🍒", "🍋", "🍒"], 60, step=.4), STAMP("again?", 360, 260, at=1.4), H("the *slot machine* loop", 520, 120, at=1.8))),
    S("📱", "Design critics often compare pull to refresh to pulling a lever. New likes, new posts, new messages. Sometimes.",
      B(0, 1, FLOW([("👇", "pull"), ("🎲", "maybe reward"), ("🔁", "pull again")], 60, step=.6), H("*sometimes* = hooked", 520, 130, at=2.0))),
    S("🔕", "Turn off non essential notifications, and check on your schedule, not the app's.",
      B(0, 1, CHK(["Turn off non-essential alerts", "Check at set times", "Move apps off home screen"], 80, step=1.0))),
))

# 3
T.append(topic(
    "why-notification-badges-are-red", "Why notification badges are red",
    ("🔴", "That little red dot", "is not an accident", "r", "Why <u>badges</u> grab you", ["red", "unfinished", "urgency"]),
    "That little red number on your apps isn't a random design choice. 🔴\n\nRed stands out against almost everything and signals urgency. A number also feels like an unfinished task, and our brains want to close open loops — so you tap just to make it go away.\n\nYou can turn badges off per app in your notification settings.",
    "#notifications #uxdesign #attention #screentime #productivity",
    S("🔴", "That little red number on your apps isn't a random design choice.",
      B(0, 1, TILES([("💬", "chat 3"), ("📸", "insta 12"), ("📧", "mail 48")], 60, step=.4), H("not *random*", 440, 150, at=1.4))),
    S("🚨", "Red stands out against almost any background, and our brains read it as urgent.",
      B(0, 1, EMO("🚨", 40, 200), H("red = *urgent*", 330, 160, at=.4))),
    S("🔢", "A number also feels like an unfinished task. And our brains really want to close open loops.",
      B(0, 1, NUM(0, 48, 60, "", label="unread", size=240, dur=1.0, color="r"), H("an *open loop*", 420, 150, at=1.2))),
    S("👆", "So you tap, not because it's important, but just to make the number go away.",
      B(0, 1, FLOW([("🔴", "see badge"), ("👆", "tap"), ("📱", "stay 20 min")], 60, step=.6), H("tap to make it *vanish*", 520, 120, at=2.0))),
    S("⚙️", "You can switch badges off app by app in your notification settings. Try it for a week.",
      B(0, 1, CHK(["Settings → Notifications", "Turn off badges", "Keep only people apps"], 80, step=1.0))),
))

# 4
T.append(topic(
    "why-autoplay-keeps-you-watching", "Why autoplay keeps you watching",
    ("▶️", "\"Next episode in 5…\"", "is a trap", "r", "How <u>autoplay</u> works on you", ["countdown", "default", "no decision"]),
    "\"Next episode in 5… 4… 3…\" ▶️\n\nAutoplay flips the default: instead of deciding to keep watching, you now have to decide to stop. Most people go with the default, so one episode becomes four. The short countdown gives you just enough time to not act.\n\nYou can turn autoplay off in most streaming and video apps' settings.",
    "#autoplay #netflix #bingewatching #defaultbias #screentime",
    S("▶️", "Next episode in five, four, three. And somehow it's 2 a.m.",
      B(0, 1, NUM(5, 0, 60, "", label="next episode in", size=280, dur=2.0, color="r"), H("*2 a.m.*", 420, 170, at=2.0))),
    S("🔄", "Autoplay flips the default. Instead of deciding to keep watching, you now have to decide to stop.",
      B(0, 1, VS(("without autoplay", "^choose^", "to continue", "a"), ("with autoplay", "*choose*", "to stop", "g"), 60, size=150))),
    S("🛋️", "Most people go with the default. Doing nothing is easier than doing something.",
      B(0, 1, EMO("🛋️", 40, 200), H("doing nothing *wins*", 330, 140, at=.4))),
    S("⏳", "The short countdown gives you just enough time to not act. One episode becomes four.",
      B(0, 1, TOKS(["Ep 1", "Ep 2", "Ep 3"], 60, last="Ep 4"), H("one becomes *four*", 380, 140, at=1.4))),
    S("⚙️", "You can turn autoplay off in the settings of most streaming and video apps.",
      B(0, 1, CHK(["Turn off autoplay", "Decide before you press play", "Set a bedtime alarm"], 80, step=1.0))),
))

# 5
T.append(topic(
    "why-streaks-are-so-hard-to-break", "Why streaks are so hard to break",
    ("🔥", "Why you can't", "break the streak", "a", "<u>Loss aversion</u> at work", ["streak", "fear of loss", "daily habit"]),
    "Ever opened an app just to save your streak? 🔥\n\nStreaks use loss aversion: research by Kahneman and Tversky found losses feel roughly twice as strong as equal gains. A 100-day streak isn't just progress — it's something you're scared to lose. Great for building habits, tricky when it's an app you didn't want to use.\n\nAsk: would I open this app today without the streak?",
    "#streaks #lossaversion #duolingo #habits #behavioraleconomics",
    S("🔥", "Ever opened an app at eleven fifty nine p.m., just to save your streak?",
      B(0, 1, NUM(0, 100, 60, " days", label="streak", size=240, dur=1.2, color="a"), H("don't *break* it!", 420, 150, at=1.4))),
    S("⚖️", "That's loss aversion. Research by Kahneman and Tversky found losses feel about twice as strong as equal gains.",
      B(0, 1, VS(("gain", "*+1*", "feels okay", "g"), ("loss", "~-2~", "feels awful", "r"), 60))),
    S("😰", "So a hundred day streak isn't just progress. It's something you're now scared to lose.",
      B(0, 1, EMO("😰", 40, 200), H("progress becomes|^fear of losing^", 330, 130, at=.4))),
    S("📱", "Apps use this to bring you back every single day, whether you need the app or not.",
      B(0, 1, FLOW([("🔥", "streak"), ("😰", "fear"), ("📱", "open app")], 60, step=.6), H("*every* day", 520, 160, at=2.0))),
    S("🤔", "Streaks are great for habits you want. For others, ask: would I open this today without the streak?",
      B(0, 1, CHK(["Keep streaks you chose", "Drop streaks that use you"], 120, step=1.2))),
))

# 6
T.append(topic(
    "why-likes-feel-so-good", "Why likes feel so good",
    ("❤️", "Why one like", "feels so good", "g", "Likes and your <u>reward system</u>", ["social reward", "unpredictable", "checking"]),
    "Why does one like feel so good — and checking for more so hard to stop? ❤️\n\nLikes are social approval, and your brain's reward system responds to social rewards. Because you don't know how many will come or when, you keep checking. Instagram even tested hiding like counts publicly in 2019 to reduce that pressure.\n\nTry posting and not checking for an hour.",
    "#likes #socialmedia #instagram #psychology #selfworth",
    S("❤️", "Why does one like feel so good, and checking for more so hard to stop?",
      B(0, 1, NUM(0, 47, 60, "", label="likes", size=260, dur=1.2), H("check… *again*", 420, 150, at=1.4))),
    S("🧠", "Likes are a form of social approval, and your brain's reward system responds strongly to social rewards.",
      B(0, 1, EMO("🧠", 40, 200), H("approval = *reward*", 330, 150, at=.4))),
    S("🎲", "And because you don't know how many will come, or when, you keep checking. It's a variable reward.",
      B(0, 1, LAB("likes over the first hour", 20), BARS([("5 min", 20, "a"), ("20 min", 55, "g"), ("60 min", 90, "g")], 100, show=False),
        H("*unpredictable* = keep checking", 470, 100, at=1.4))),
    S("🙈", "Instagram even tested hiding like counts publicly in twenty nineteen, to reduce that pressure.",
      B(0, 1, CARD('<div class="lab">post</div><div style="margin-top:10px">❤️ Liked by friend and <b>others</b></div>', 60),
        H("counts *hidden*", 420, 150, at=1.0), H("_Instagram test, 2019_", 620, 90, at=1.6))),
    S("⏲️", "Try this: post, then don't check for an hour. Notice the urge, and let it pass.",
      B(0, 1, CHK(["Post and walk away", "Hide like counts (setting)", "Notice the urge"], 80, step=1.0))),
))

# 7
T.append(topic(
    "why-cancelling-subscriptions-is-hard", "Why cancelling a subscription is so hard",
    ("🧩", "Sign up: 1 click.", "Cancel: 6 screens.", "r", "The <u>roach motel</u> dark pattern", ["easy in", "hard out", "regulators"]),
    "Signing up took one click. Cancelling takes six screens. 🧩\n\nDesigners call this a \"roach motel\" dark pattern: easy to get in, hard to get out. Hidden cancel buttons, \"are you sure?\" loops and last-minute offers all add friction. Regulators have noticed — the US FTC sued Amazon in 2023 over how hard it was to cancel Prime.\n\nTip: set a reminder before every free trial ends.",
    "#darkpatterns #subscriptions #uxdesign #consumerrights #ftc",
    S("🧩", "Signing up took one click. Cancelling takes six screens. That's not an accident.",
      B(0, 1, VS(("sign up", "*1*", "click", "g"), ("cancel", "~6~", "screens", "r"), 60))),
    S("🪤", "Designers call it a roach motel. Easy to get in, hard to get out.",
      B(0, 1, EMO("🪤", 40, 200), H("easy in,|~hard out~", 330, 150, at=.4))),
    S("🔁", "Hidden cancel buttons, are you sure loops, and last minute discount offers all add friction.",
      B(0, 1, FLOW([("🔍", "find button"), ("❓", "are you sure?"), ("🎁", "50% off?")], 60, step=.6), H("friction on *purpose*", 520, 120, at=2.0))),
    S("⚖️", "Regulators noticed. In twenty twenty three, the US FTC sued Amazon over how hard it was to cancel Prime.",
      B(0, 1, CARD('<div class="lab">2023</div><div style="margin-top:10px">US FTC sues Amazon over Prime sign-up and cancellation design</div>', 60),
        H("regulators *noticed*", 440, 140, at=1.2))),
    S("📅", "Your move: set a reminder the day before every free trial ends, and cancel early if unsure.",
      B(0, 1, CHK(["Reminder before trial ends", "Cancel early if unsure", "Check bank statements monthly"], 80, step=1.0))),
))

# 8
T.append(topic(
    "fake-urgency-countdown-timers", "Countdown timers and 'only 2 left'",
    ("⏰", "\"Only 2 left!\"", "Are there, though?", "r", "<u>Fake urgency</u> in shopping", ["timers", "low stock", "pressure"]),
    "\"Only 2 left!\" \"Deal ends in 09:59!\" ⏰\n\nUrgency makes us decide fast and think less. A 2019 Princeton study of about 11,000 shopping websites found dark patterns on roughly 1 in 10 — including countdown timers that reset and stock messages that weren't real.\n\nIf a timer is rushing you, close the tab and come back tomorrow.",
    "#darkpatterns #onlineshopping #ecommerce #psychologyfacts #consumerawareness",
    S("⏰", "Only two left in stock. Deal ends in nine minutes. Your heart rate goes up a little.",
      B(0, 1, BUB("shop", "⚡ Only 2 left! Deal ends in 09:59", 60, color="r", typed=False), H("*hurry*!", 420, 180, at=1.0))),
    S("🏃", "Urgency makes us decide fast and think less. That's exactly the point.",
      B(0, 1, VS(("calm", "*think*", "compare, wait", "g"), ("rushed", "~buy~", "now, now, now", "r"), 60))),
    S("🔬", "A twenty nineteen Princeton study of about eleven thousand shopping sites found dark patterns on roughly one in ten.",
      B(0, 1, NUM(0, 11000, 60, "", label="shopping sites studied (Princeton, 2019)", size=200, dur=1.2), H("about *1 in 10*", 420, 150, at=1.4))),
    S("🔁", "Some countdown timers simply reset when they hit zero, and some stock messages weren't real.",
      B(0, 1, NUM(0, 10, 60, ":00", label="timer hits zero… then", size=200, dur=1.0, color="r"), STAMP("resets", 360, 320, at=1.6))),
    S("🚪", "If a timer is rushing you, close the tab and come back tomorrow. Real deals survive a night.",
      B(0, 1, CHK(["Close the tab", "Sleep on it", "Compare prices"], 80, step=1.0))),
))

# 9
T.append(topic(
    "the-power-of-default-settings", "Why default settings are so powerful",
    ("⚙️", "Defaults are worth", "billions", "g", "The <u>power of defaults</u>", ["status quo", "settings", "default search"]),
    "Most people never change default settings. Companies know it. ⚙️\n\nThat's status-quo bias: the pre-selected option wins because changing it takes effort. It's so powerful that, as revealed in a 2023 US antitrust trial, Google paid Apple about $20 billion in 2022 to be the default search engine in Safari.\n\nSpend 10 minutes reviewing your privacy and notification defaults.",
    "#defaults #behavioraleconomics #privacy #google #apple",
    S("⚙️", "Most people never change their default settings. And companies know it.",
      B(0, 1, EMO("⚙️", 60, 220), H("*never* changed", 400, 150, at=.6))),
    S("🛋️", "It's called status quo bias. The pre selected option wins, because changing it takes effort.",
      B(0, 1, LAB("people who keep the default", 20), BARS([("Keep default", 85, "g"), ("Change it", 15, "a")], 100, show=False),
        H("the default *wins*", 420, 140, at=1.4))),
    S("💰", "Defaults are worth a lot. A US antitrust trial revealed Google paid Apple about twenty billion dollars in twenty twenty two to be Safari's default search.",
      B(0, .5, NUM(0, 20, 60, " billion $", label="Google → Apple, 2022 (trial evidence)", size=200, dur=1.2)),
      B(.5, 1, H("just to be the|*default*", 200, 160))),
    S("🔒", "The same is true for privacy settings, notifications and data sharing. The default is usually what the company wants.",
      B(0, 1, TILES([("🔒", "privacy"), ("🔔", "notifications"), ("📊", "data sharing")], 60, step=.4), H("default = *their choice*", 440, 120, at=1.4))),
    S("🛠️", "Spend ten minutes reviewing your defaults. It's one of the highest value things you can do.",
      B(0, 1, CHK(["Privacy settings", "Notification settings", "Ad personalisation"], 80, step=1.0))),
))

# 10
T.append(topic(
    "why-doomscrolling-happens", "Why we doomscroll",
    ("📰", "Why bad news", "is hard to stop reading", "r", "The <u>negativity bias</u>", ["threats", "attention", "feeds"]),
    "Why is bad news so hard to stop reading? 📰\n\nOur brains have a negativity bias: threats grab more attention than good news, which helped our ancestors survive. Feeds that rank by engagement can end up showing more of what grabs us — often the alarming stuff.\n\nSet a time limit for news, and end with something that isn't a screen.",
    "#doomscrolling #negativitybias #mentalhealth #news #socialmedia",
    S("📰", "You open your phone to relax, and twenty minutes later you're deep in bad news. Why?",
      B(0, 1, EMO("📰", 60, 220), H("deep in *bad news*", 400, 140, at=.6))),
    S("🧠", "Our brains have a negativity bias. Threats grab more attention than good news.",
      B(0, 1, VS(("good news", "^🙂^", "noticed less", "a"), ("bad news", "~😨~", "noticed more", "r"), 60))),
    S("🦁", "That helped our ancestors survive. Missing a threat was far more costly than missing a nice moment.",
      B(0, 1, EMO("🦁", 40, 200), H("built for *survival*", 330, 140, at=.4))),
    S("📈", "Feeds that rank posts by engagement can end up showing more of what grabs us. Often, the alarming stuff.",
      B(0, 1, FLOW([("😨", "alarming post"), ("👀", "more attention"), ("📈", "shown more")], 60, step=.6), H("attention *feeds* the feed", 520, 110, at=2.0))),
    S("🌿", "Set a time limit for news, and end your scroll with something that isn't a screen.",
      B(0, 1, CHK(["Time limit for news", "No news in bed", "End with a walk"], 80, step=1.0))),
))

# 11
T.append(topic(
    "why-progress-bars-pull-you-in", "Why 'profile 80% complete' works on you",
    ("📊", "\"Profile 80% complete\"", "pulls you in", "g", "The <u>goal-gradient</u> effect", ["progress", "almost done", "finish"]),
    "\"Your profile is 80% complete!\" 📊\n\nThat bar works on you because of the goal-gradient effect: the closer we feel to a goal, the harder we push to finish it. Apps start you partly filled so the finish line feels close — loyalty cards with free first stamps use the same trick.\n\nAsk: do I actually want to finish this, or does the bar?",
    "#uxdesign #goalgradient #psychology #onboarding #productdesign",
    S("📊", "Your profile is eighty percent complete. Suddenly you really want to finish it. Why?",
      B(0, 1, LAB("profile strength", 20), BARS([("Complete", 80, "g")], 100), H("so *close*!", 300, 170, at=1.2))),
    S("🏁", "It's the goal gradient effect. The closer we feel to a goal, the harder we push to finish.",
      B(0, 1, FLOW([("🚶", "start"), ("🏃", "almost there"), ("🏁", "finish")], 60, step=.6), H("closer = *faster*", 520, 150, at=2.0))),
    S("☕", "Coffee loyalty cards use it too. A card that starts with two free stamps gets finished faster.",
      B(0, 1, DOTS(10, 1, 120, color="g", cell=90), H("free stamps = *head start*", 360, 120, at=1.2))),
    S("📱", "Apps start you partly filled, so the finish line already feels close, and you give more information.",
      B(0, 1, TILES([("📸", "add photo"), ("👥", "add contacts"), ("📍", "add location")], 60, step=.4), H("and you share *more*", 440, 130, at=1.4))),
    S("🤔", "Next time, ask yourself: do I actually want to finish this, or does the bar?",
      B(0, 1, H("do *you* want it,|or the bar?", 200, 150))),
))

# 12
T.append(topic(
    "how-free-trials-make-money", "How free trials make money",
    ("🆓", "The free trial", "is betting you forget", "a", "How <u>free trials</u> work", ["card upfront", "auto-renew", "forgetting"]),
    "Why do \"free\" trials ask for your card? 🆓\n\nBecause many trials convert automatically into a paid plan. The business works partly because some people forget to cancel or don't use it enough to notice. It's not always sneaky — but it's designed around inertia.\n\nSet a reminder 2 days before the trial ends, the moment you sign up.",
    "#freetrial #subscriptions #savemoney #consumertips #darkpatterns",
    S("🆓", "If a trial is free, why do they need your card number?",
      B(0, 1, CARD('<div class="lab">start your free trial</div><div style="margin-top:10px">💳 Card number ____ ____ ____</div>', 60),
        H("free… *but*?", 420, 160, at=1.0))),
    S("🔁", "Because many trials turn into a paid plan automatically, unless you cancel.",
      B(0, 1, FLOW([("🆓", "free trial"), ("📅", "day 30"), ("💳", "charged")], 60, step=.6), H("*auto*-renew", 520, 160, at=2.0))),
    S("😴", "It works partly because some people forget, or don't use it enough to notice the charge.",
      B(0, 1, EMO("😴", 40, 200), H("built on *forgetting*", 330, 140, at=.4))),
    S("📊", "That's inertia. Doing nothing is the default, and the default here costs money.",
      B(0, 1, LAB("after the trial", 20), BARS([("Cancel on time", 40, "g"), ("Forget / keep paying", 60, "r")], 100, show=False),
        H("doing nothing *costs*", 420, 130, at=1.4))),
    S("⏰", "The moment you sign up, set a reminder two days before the trial ends.",
      B(0, 1, CHK(["Reminder at sign-up", "Cancel if unsure", "Use virtual cards if your bank offers them"], 80, step=1.0))),
))

# 13
T.append(topic(
    "anchoring-was-now-prices", "Why 'was 999, now 499' works",
    ("🏷️", "\"Was 999, now 499\"", "feels like a win", "a", "The <u>anchoring</u> effect", ["first number", "comparison", "deals"]),
    "\"Was 999, now 499!\" feels like a steal. 🏷️\n\nThat's anchoring: the first number you see becomes the reference point, and everything after is judged against it. Shops show a high \"original\" price so the real price feels cheap — even if almost nobody paid the original.\n\nAsk: would I pay 499 if I'd never seen 999?",
    "#anchoring #pricing #psychologyfacts #shoppingtips #behavioraleconomics",
    S("🏷️", "Was nine ninety nine, now four ninety nine. It feels like a steal. That feeling is engineered.",
      B(0, 1, VS(("was", "~999~", "", "r"), ("now", "*499*", "", "g"), 60), H("feels like a *steal*", 640, 120, at=1.4))),
    S("⚓", "It's called anchoring. The first number you see becomes your reference point.",
      B(0, 1, EMO("⚓", 40, 200), H("the first number|*anchors* you", 330, 140, at=.4))),
    S("⚖️", "Everything after is judged against it. Next to nine ninety nine, four ninety nine feels cheap.",
      B(0, 1, LAB("how cheap it feels", 20), BARS([("499 alone", 35, "a"), ("499 after 999", 85, "g")], 100, show=False),
        H("*compared*, not judged", 420, 130, at=1.4))),
    S("🏬", "So shops show a high original price, even if almost nobody ever paid it.",
      B(0, 1, BUB("price tag", "MRP ₹2,999 · Today ₹999 (66% off!)", 60, typed=False), STAMP("anchor", 380, 300, at=1.2))),
    S("🤔", "Ask yourself: would I pay this price if I had never seen the first one?",
      B(0, 1, CHK(["Ignore the \"was\" price", "Compare on other sites", "Would I buy it at full price?"], 80, step=1.0))),
))

# 14
T.append(topic(
    "social-proof-bestseller-badges", "Why '10,000 people bought this' works",
    ("👥", "\"10,000 bought this\"", "and so will you", "g", "The power of <u>social proof</u>", ["crowds", "reviews", "badges"]),
    "\"10,000+ bought this.\" \"Bestseller.\" \"Trending.\" 👥\n\nWhen we're unsure, we copy what others do — psychologists call it social proof. Apps and shops use review counts, badges and \"people also bought\" to make choices feel safe. Useful when it's real; misleading when reviews are fake or bought.\n\nRead the 2- and 3-star reviews; they're usually the most honest.",
    "#socialproof #reviews #onlineshopping #marketing #psychologyfacts",
    S("👥", "Ten thousand people bought this. Somehow, now you want it too.",
      B(0, 1, NUM(0, 10000, 60, "+", label="bought this", size=220, dur=1.2), H("now *you* want it", 420, 140, at=1.4))),
    S("🐑", "When we're unsure, we copy what other people do. Psychologists call it social proof.",
      B(0, 1, SCATTER("🧍", [[160, 60], [300, 40], [440, 70], [580, 30], [720, 80], [860, 50]], 60, size=90), H("*social* proof", 420, 160, at=1.2))),
    S("🏅", "Shops and apps use it everywhere. Review counts, bestseller badges, and people also bought.",
      B(0, 1, TILES([("⭐", "4.6 (12k)"), ("🏅", "bestseller"), ("🛒", "also bought")], 60, step=.4), H("it feels *safe*", 440, 150, at=1.4))),
    S("🤖", "It's useful when it's real. It's misleading when reviews are fake or paid for.",
      B(0, 1, VS(("real reviews", "*helpful*", "", "g"), ("fake reviews", "~misleading~", "", "r"), 60, size=110))),
    S("🔍", "Tip: read the two and three star reviews. They're usually the most honest.",
      B(0, 1, CHK(["Read 2–3★ reviews", "Check review dates", "Look for specific details"], 80, step=1.0))),
))

# 15
T.append(topic(
    "phantom-vibration-syndrome", "Felt your phone buzz… but it didn't?",
    ("📳", "Your phone buzzed.", "Or did it?", "a", "<u>Phantom vibrations</u> explained", ["false alarm", "expectation", "brain"]),
    "Felt your phone buzz… and nothing was there? 📳\n\nIt's called phantom vibration syndrome, and it's common: in surveys, a large share of regular phone users report feeling it. Your brain is so primed to expect a notification that it reads a twitch or brush of fabric as a buzz.\n\nIt's a sign of how tuned-in to your phone you are.",
    "#phantomvibration #smartphone #psychology #brainfacts #digitalwellbeing",
    S("📳", "You felt your phone buzz. You check. Nothing. Has that happened to you?",
      B(0, 1, EMO("📳", 60, 220), STAMP("nothing", 330, 330, at=1.0), H("did it *buzz*?", 600, 140, at=1.4))),
    S("🏷️", "It's called phantom vibration syndrome. And it's really common.",
      B(0, 1, H("*phantom*|vibrations", 150, 180))),
    S("📋", "In surveys, a large share of regular phone users say they've felt it.",
      B(0, 1, LAB("phone users who report it", 20), BARS([("Have felt it", 80, "g"), ("Never", 20, "a")], 100, show=False),
        H("you're *not alone*", 420, 140, at=1.4))),
    S("🧠", "Your brain is so primed to expect a notification, it reads a muscle twitch or a brush of fabric as a buzz.",
      B(0, 1, FLOW([("👖", "fabric brush"), ("🧠", "expects buzz"), ("📳", "\"buzz!\"")], 60, step=.6), H("expectation *fills the gap*", 520, 110, at=2.0))),
    S("📴", "It's harmless, but it shows how tuned in to your phone you are. Try a few hours with it on silent, out of your pocket.",
      B(0, 1, CHK(["Phone out of your pocket", "Silent for a few hours", "Notice the urge"], 80, step=1.0))),
))

# 16
T.append(topic(
    "typing-dots-and-read-receipts", "Why typing dots make you anxious",
    ("💬", "\"Typing…\"", "then nothing", "r", "<u>Read receipts</u> & typing dots", ["seen", "waiting", "anxiety"]),
    "\"Seen.\" Then nothing. Or the typing dots appear… and disappear. 💬\n\nThese features add information, but also uncertainty: you know they read it, but not why they didn't reply. Our brains hate open questions, so we fill the gap — often with the worst story.\n\nMost chat apps let you turn read receipts off.",
    "#readreceipts #texting #anxiety #psychologyfacts #whatsapp",
    S("💬", "Seen. Then nothing. Or the typing dots appear, and disappear.",
      B(0, 1, BUB("chat", "Seen 10:42 · typing…", 60, typed=False), H("…and *nothing*", 420, 150, at=1.0))),
    S("❓", "These features give you information, but also uncertainty. You know they read it, but not why they didn't reply.",
      B(0, 1, VS(("you know", "*seen*", "they read it", "g"), ("you don't know", "^why^", "no reply", "a"), 60, size=150))),
    S("🧠", "Our brains hate open questions. So we fill the gap, often with the worst possible story.",
      B(0, 1, EMO("🧠", 40, 200), H("we fill the gap with|~the worst story~", 330, 120, at=.4))),
    S("📱", "Usually the real reason is boring. They got busy, distracted, or are thinking about what to say.",
      B(0, 1, TILES([("🏃", "busy"), ("📺", "distracted"), ("🤔", "thinking")], 60, step=.4), H("usually *boring*", 440, 150, at=1.4))),
    S("⚙️", "If it stresses you out, most chat apps let you turn read receipts off.",
      B(0, 1, CHK(["Turn off read receipts", "Don't read into silence", "Ask, don't assume"], 80, step=1.0))),
))

# 17
T.append(topic(
    "how-gamification-hooks-you", "How points, badges and levels hook you",
    ("🏅", "Points, badges, levels:", "it's a game", "g", "How <u>gamification</u> works", ["XP", "badges", "leaderboards"]),
    "Why do points, badges and leaderboards make boring tasks fun? 🏅\n\nThat's gamification: borrowing game mechanics — progress, rewards, competition — for apps. It gives quick feedback and a sense of progress. Used well, it helps you learn or exercise. Used badly, you end up chasing points instead of the actual goal.\n\nCheck: is the game helping my goal, or replacing it?",
    "#gamification #duolingo #habits #uxdesign #productivity",
    S("🏅", "Why do points, badges and leaderboards make boring tasks feel fun?",
      B(0, 1, TILES([("⭐", "+50 XP"), ("🏅", "new badge"), ("🏆", "rank #3")], 60, step=.4), H("boring → *fun*?", 440, 150, at=1.4))),
    S("🎮", "It's called gamification. Borrowing game mechanics like progress, rewards and competition for apps.",
      B(0, 1, EMO("🎮", 40, 200), H("*gamification*", 330, 160, at=.4))),
    S("📈", "It gives you quick feedback and a constant sense of progress. Your brain loves both.",
      B(0, 1, LAB("level progress", 20), BARS([("Level 7", 70, "g")], 100), H("quick *feedback*", 320, 150, at=1.0))),
    S("⚖️", "Used well, it helps you learn a language or exercise. Used badly, you chase points instead of the goal.",
      B(0, 1, VS(("used well", "*goal*", "learning, health", "g"), ("used badly", "~points~", "empty chasing", "r"), 60, size=150))),
    S("🤔", "Ask yourself: is the game helping my goal, or replacing it?",
      B(0, 1, H("helping your goal|or *replacing* it?", 200, 140))),
))

# 18
T.append(topic(
    "why-thumbnails-show-shocked-faces", "Why thumbnails show shocked faces",
    ("😱", "Why every thumbnail", "has a shocked face", "a", "Faces + the <u>curiosity gap</u>", ["faces", "emotion", "curiosity"]),
    "Why do so many video thumbnails show a shocked face? 😱\n\nWe're wired to notice faces and read emotions in a split second, so faces stand out in a busy feed. Pair that with a curiosity gap — showing a reaction but not the cause — and you want to click to close the gap. Creators test thumbnails and keep what gets clicked.\n\nThe face is a hook, not a promise.",
    "#youtube #thumbnails #contentcreator #psychology #clickbait",
    S("😱", "Why do so many video thumbnails show a shocked face? It's not random. It's tested.",
      B(0, 1, EMO("😱", 60, 240), H("not random. *tested.*", 420, 130, at=.6))),
    S("👀", "We're wired to notice faces and read emotions in a split second. In a busy feed, faces stand out.",
      B(0, 1, SCATTER("🟦", [[160, 40], [330, 60], [500, 30], [670, 70], [840, 40]], 60, size=80), EMO("😮", 220, 160, at=1.0),
        H("faces *pop*", 520, 160, at=1.4))),
    S("🕳️", "Then add a curiosity gap. You see the reaction, but not the cause. So you click to find out.",
      B(0, 1, FLOW([("😱", "reaction"), ("❓", "what happened?"), ("👆", "click")], 60, step=.6), H("the *curiosity gap*", 520, 140, at=2.0))),
    S("🧪", "Creators often test different thumbnails and keep whichever gets clicked more.",
      B(0, 1, LAB("click rate", 20), BARS([("No face", 30, "a"), ("Calm face", 50, "g"), ("Shocked face", 80, "g")], 100, show=False),
        H("whatever *gets clicked*", 470, 120, at=1.4), H("_illustrative_", 640, 70, at=1.8))),
    S("🎣", "Remember, the face is a hook, not a promise about what's inside.",
      B(0, 1, H("a *hook*,|not a promise", 200, 160))),
))

# 19
T.append(topic(
    "grayscale-mode-trick", "The grayscale trick for your phone",
    ("⚫", "Make your phone", "boring on purpose", "g", "Try <u>grayscale</u> mode", ["colour", "less pull", "accessibility"]),
    "Want your phone to feel less addictive? Make it boring. ⚫\n\nApps use bright colours, red badges and colourful thumbnails to grab attention. Turning on grayscale (in accessibility settings) removes that pull — many people say they pick up their phone less. Evidence is still limited, but it's free to try for a week.\n\nYou can set a shortcut to switch it on and off.",
    "#grayscale #screentime #digitalwellbeing #productivity #phonehacks",
    S("⚫", "Want your phone to feel less addictive? Make it boring on purpose.",
      B(0, 1, EMO("📱", 60, 220), H("boring *on purpose*", 400, 140, at=.6))),
    S("🌈", "Apps use bright colours, red badges and colourful thumbnails to grab your attention.",
      B(0, 1, TILES([("🔴", "red badges"), ("🌈", "bright icons"), ("🖼️", "thumbnails")], 60, step=.4), H("colour = *attention*", 440, 140, at=1.4))),
    S("⚙️", "Turning on grayscale, in accessibility settings, removes a lot of that pull.",
      B(0, 1, FLOW([("⚙️", "settings"), ("♿", "accessibility"), ("⚫", "grayscale")], 60, step=.6), H("colour *off*", 520, 160, at=2.0))),
    S("🧪", "Many people say they pick up their phone less. The research is still limited, but it's free to try.",
      B(0, 1, VS(("colour", "*🌈*", "more pull", "g"), ("grayscale", "^⚫^", "less pull", "a"), 60), H("_evidence still limited_", 640, 80, at=1.4))),
    S("📅", "Try it for one week. Set a shortcut so you can switch colour back on when you need it.",
      B(0, 1, CHK(["Grayscale for a week", "Set a quick shortcut", "Notice how you feel"], 80, step=1.0))),
))

# 20
T.append(topic(
    "batch-your-notifications", "How to stop notifications running your day",
    ("🔔", "Your phone", "interrupts you all day", "r", "<u>Batch</u> your notifications", ["interruptions", "focus", "summaries"]),
    "Every buzz pulls you out of what you're doing. 🔔\n\nResearch on interruptions suggests it can take many minutes to fully get back into deep work after a switch. Most notifications aren't urgent — they're invitations back into an app. Phones now let you batch them into scheduled summaries and allow only people you choose.\n\nUrgent from humans: on. Everything else: later.",
    "#notifications #focus #productivity #deepwork #digitalwellbeing",
    S("🔔", "Every buzz pulls you out of what you're doing, even if you don't pick up the phone.",
      B(0, 1, SCATTER("🔔", [[150, 40], [320, 120], [500, 30], [680, 140], [860, 60], [250, 260], [620, 280]], 40, size=80),
        H("buzz, buzz, *buzz*", 440, 140, at=1.4))),
    S("⏱️", "Research on interruptions suggests it can take many minutes to fully get back into deep work after a switch.",
      B(0, 1, FLOW([("🧠", "focused"), ("🔔", "buzz"), ("🐢", "slow return")], 60, step=.6), H("focus is *expensive*", 520, 130, at=2.0))),
    S("📣", "Most notifications aren't urgent. They're invitations back into an app.",
      B(0, 1, LAB("your notifications", 20), BARS([("People", 25, "g"), ("Apps & promos", 75, "r")], 100, show=False),
        H("mostly *invitations*", 420, 130, at=1.4))),
    S("🗂️", "Phones now let you batch them into scheduled summaries, and allow only the people you choose.",
      B(0, 1, TILES([("🗂️", "summary"), ("👤", "allowed people"), ("🌙", "focus mode")], 60, step=.4), H("*batch* them", 440, 160, at=1.4))),
    S("✅", "Simple rule: urgent things from humans, on. Everything else, later.",
      B(0, 1, CHK(["People: allowed", "Apps: summary", "Focus mode at work"], 80, step=1.0))),
))

# 21
T.append(topic(
    "take-back-control-of-your-phone", "5 ways to take back control of your phone",
    ("🎛️", "Use your phone.", "Don't let it use you.", "g", "<u>5 settings</u> that help", ["limits", "notifications", "home screen"]),
    "Your phone is designed to keep you on it. Here's how to flip that. 🎛️\n\n1) Turn off non-essential notifications. 2) Set app limits for your top 3 time-sinks. 3) Move tempting apps off your home screen. 4) Charge your phone outside the bedroom. 5) Turn off autoplay.\n\nSmall friction beats big willpower.",
    "#digitalwellbeing #screentime #productivity #phonehabits #selfimprovement",
    S("🎛️", "Your phone is designed to keep you on it. Here are five settings that flip the balance back to you.",
      B(0, 1, NUM(0, 5, 60, " settings", size=240, dur=.8), H("flip the *balance*", 400, 140, at=1.0))),
    S("🔕", "One, turn off non essential notifications. Two, set app limits for your top three time sinks.",
      B(0, 1, CHK(["1 · Non-essential alerts off", "2 · Limits on top 3 apps"], 80, step=1.4))),
    S("📲", "Three, move tempting apps off your home screen, so opening them takes a decision.",
      B(0, 1, FLOW([("🏠", "home screen"), ("📁", "folder / page 3"), ("🤔", "a decision")], 60, step=.6), H("add a little *friction*", 520, 120, at=2.0))),
    S("🛏️", "Four, charge your phone outside the bedroom. Five, turn off autoplay.",
      B(0, 1, CHK(["3 · Apps off home screen", "4 · Charge outside bedroom", "5 · Autoplay off"], 80, step=1.2))),
    S("💪", "You don't need more willpower. Small friction does the work for you.",
      B(0, 1, H("small *friction*|beats big willpower", 200, 140))),
))

TOPICS = T
assert len(TOPICS) == 21
