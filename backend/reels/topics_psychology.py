"""Learn AI Daily — Psychology Facts: 21 hand-written reels, notebook theme.

Well-known findings from psychology and behavioural science, with the original studies named and
caveats noted where research is mixed. Not mental-health advice.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="notebook", header="LEARN AI DAILY · PSYCHOLOGY", end_tag="MIND, EXPLAINED",
              end_line="Follow Learn AI Daily for one psychology fact every day.")
CTA_TAGS = "#learnai #psychology #psychologyfacts"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "spotlight-effect", "Nobody is noticing you as much as you think",
    ("🔦", "Nobody's watching", "as much as you think", "g", "The <u>spotlight effect</u>", ["embarrassment", "the T-shirt study", "relax"]),
    "Feel like everyone noticed your mistake? They probably didn't. 🔦\n\nIn a 2000 study by psychologist Thomas Gilovich and colleagues, students wore an embarrassing T-shirt into a room. They guessed about half the people noticed — in reality, only about a quarter did. We overestimate how much others notice us, because we're the centre of our own attention.",
    "#spotlighteffect #confidence #mindset #selfimprovement #socialanxiety",
    S("🔦", "You spill coffee, or say something awkward, and feel like everyone noticed. They probably didn't.",
      B(0, 1, EMO("🔦", 60, 220), H("everyone *noticed*?", 400, 140, at=.6))),
    S("👕", "In a study from the year two thousand, students were asked to wear an embarrassing T shirt into a room full of people.",
      B(0, 1, EMO("👕", 40, 200), H("the *T-shirt* study", 330, 140, at=.4), H("_Gilovich and colleagues, 2000_", 520, 80, at=1.0))),
    S("📊", "They guessed about half the people noticed. In reality, only about a quarter did.",
      B(0, 1, LAB("who noticed the T-shirt", 20), BARS([("Guessed", 50, "a"), ("Actually", 25, "g")], 100), H("*half* the attention", 420, 140, at=1.4))),
    S("🧠", "We overestimate how much others notice us, because we're the centre of our own attention. It's called the spotlight effect.",
      B(0, 1, H("the *spotlight effect*", 60, 140), LAB("you notice you · they notice themselves", 260, at=.6))),
    S("😌", "So next time you feel embarrassed, remember: most people are busy worrying about their own spotlight.",
      B(0, 1, CHK(["Others notice less", "They're in their own spotlight", "Let it go faster"], 80, step=1.0))),
))

# 2
T.append(topic(
    "zeigarnik-effect", "Why unfinished tasks stay stuck in your head",
    ("🔁", "Why unfinished tasks", "won't leave your head", "g", "The <u>Zeigarnik effect</u>", ["open loops", "1920s", "start small"]),
    "Ever noticed unfinished tasks keep nagging you? 🔁\n\nIn the 1920s, psychologist Bluma Zeigarnik observed that people tended to remember interrupted tasks better than completed ones — the \"Zeigarnik effect\". Later research has been mixed, but the idea is widely used: open loops grab attention. That's why cliffhangers work — and why just starting a task can make it easier to finish.",
    "#zeigarnikeffect #productivity #procrastination #psychology #focus",
    S("🔁", "An unfinished task keeps popping into your head. A finished one, you forget instantly. There's a name for this.",
      B(0, 1, EMO("🔁", 60, 220), H("it keeps *nagging*", 400, 140, at=.6))),
    S("☕", "In the nineteen twenties, psychologist Bluma Zeigarnik noticed waiters remembered unpaid orders, but forgot them once paid.",
      B(0, 1, VS(("unpaid order", "*remembered*", "", "g"), ("paid order", "^forgotten^", "", "a"), 60, size=100))),
    S("🧪", "In her experiments, people tended to remember interrupted tasks better than finished ones. Later research has been mixed, but the idea stuck.",
      B(0, 1, H("the *Zeigarnik effect*", 60, 140), LAB("open loops grab attention", 260, at=.6))),
    S("📺", "It's why cliffhangers work. The story isn't finished, so your brain keeps wanting the ending.",
      B(0, 1, EMO("📺", 40, 200), H("why *cliffhangers* work", 330, 130, at=.4))),
    S("✅", "Use it: just start a task for five minutes. Once it's open, your brain is more likely to want to finish it.",
      B(0, 1, CHK(["Start for 5 minutes", "Leave a clear next step", "Close loops by writing them down"], 80, step=1.0))),
))

# 3
T.append(topic(
    "dunning-kruger-effect", "Why beginners are often overconfident",
    ("📈", "Why beginners", "feel like experts", "a", "The <u>Dunning-Kruger effect</u>", ["1999 study", "self-assessment", "humility"]),
    "Why do beginners sometimes feel like experts? 📈\n\nIn a famous 1999 study, David Dunning and Justin Kruger found that people who scored lowest on tests of logic, grammar and humour tended to overestimate their performance the most. One explanation: the skills needed to do something well are the same skills needed to judge it. Researchers still debate how big the effect is, but the lesson holds — feedback beats self-assessment.",
    "#dunningkruger #psychology #learning #mindset #selfawareness",
    S("📈", "Ever met someone who just started something, and acts like an expert? Psychology has a name for it.",
      B(0, 1, EMO("📈", 60, 220), H("instant *expert*?", 400, 150, at=.6))),
    S("🧪", "In a famous nineteen ninety nine study, David Dunning and Justin Kruger tested people on logic, grammar and humour.",
      B(0, 1, TILES([("🧩", "logic"), ("✍️", "grammar"), ("😄", "humour")], 60, step=.4), H("the *1999* study", 440, 150, at=1.4))),
    S("📊", "The lowest scorers tended to overestimate their performance the most.",
      B(0, 1, LAB("lowest scorers", 20), BARS([("How they rated themselves", 60, "a"), ("Actual result", 12, "r")], 100, show=False), H("*big* gap", 500, 160, at=1.4))),
    S("🔍", "One explanation: the skills needed to do something well are the same skills needed to judge it.",
      B(0, 1, EMO("🔍", 40, 200), H("can't *see* the gap", 330, 140, at=.4))),
    S("✅", "Researchers still debate how big the effect is. But the lesson holds: real feedback beats self assessment.",
      B(0, 1, CHK(["Ask for feedback", "Test yourself", "Stay curious"], 80, step=1.0))),
))

# 4
T.append(topic(
    "mere-exposure-effect", "Why songs grow on you",
    ("🎵", "Why songs", "grow on you", "g", "The <u>mere exposure effect</u>", ["familiarity", "liking", "ads"]),
    "Hated a song the first time, then found yourself loving it? 🎵\n\nThat's the mere exposure effect. Psychologist Robert Zajonc showed in 1968 that people tend to like things more the more often they see or hear them — even nonsense words and shapes. Familiar feels safe. It's one reason brands repeat ads and why new things often grow on us.",
    "#psychology #mereexposure #music #marketing #brain",
    S("🎵", "The first time you heard that song, you didn't like it. Ten plays later, it's stuck in your head, and you love it.",
      B(0, 1, EMO("🎵", 60, 220), H("it *grew* on you", 400, 140, at=.6))),
    S("🧪", "In nineteen sixty eight, psychologist Robert Zajonc showed people unfamiliar words and shapes, some many times, some only once.",
      B(0, 1, TOKS(["kadirga", "iktitaf", "saricik"], 60, step=.5), H("*nonsense* words", 360, 150, at=1.6))),
    S("📈", "People tended to like the ones they'd seen more often. Even though they meant nothing.",
      B(0, 1, LAB("liking", 20), BARS([("Seen once", 30, "a"), ("Seen many times", 75, "g")], 100, show=False), H("more seen = *more liked*", 420, 120, at=1.4))),
    S("🛡️", "It's called the mere exposure effect. Familiar feels safe, so our brain warms up to it.",
      B(0, 1, H("*mere exposure*", 60, 160), LAB("familiar feels safe", 280, at=.6))),
    S("📺", "It's one reason brands repeat the same ads, and why new things often grow on us.",
      B(0, 1, CHK(["Songs grow on you", "Ads repeat on purpose", "Give new things time"], 80, step=1.0))),
))

# 5
T.append(topic(
    "confirmation-bias", "Why we only notice what we already believe",
    ("🔍", "You see what", "you already believe", "a", "<u>Confirmation bias</u> explained", ["search", "memory", "feeds"]),
    "Why do we notice evidence that proves us right, and ignore the rest? 🔍\n\nThat's confirmation bias: we tend to search for, interpret and remember information in ways that support what we already believe. Social feeds can make it stronger by showing more of what we engage with. A simple fix: actively look for the best argument against your view.",
    "#confirmationbias #criticalthinking #psychology #socialmedia #mindset",
    S("🔍", "Once you believe something, you start seeing proof everywhere. That's not luck. It's your brain.",
      B(0, 1, EMO("🔍", 60, 220), H("proof *everywhere*", 400, 140, at=.6))),
    S("🧠", "Confirmation bias: we tend to search for, interpret and remember information that supports what we already believe.",
      B(0, 1, TILES([("🔎", "search"), ("🧩", "interpret"), ("💭", "remember")], 60, step=.4), H("*confirmation* bias", 440, 140, at=1.4))),
    S("⚖️", "Evidence for our side feels strong. Evidence against it, we question harder, or quickly forget.",
      B(0, 1, VS(("agrees with us", "*convincing*", "", "g"), ("disagrees", "^suspicious^", "", "a"), 60, size=105))),
    S("📱", "Social feeds can make it stronger, by showing more of what we already engage with.",
      B(0, 1, FLOW([("👍", "you engage"), ("📱", "feed learns"), ("🔁", "more of same")], 60, step=.6), H("an *echo*", 520, 160, at=2.0))),
    S("✅", "A simple fix: before deciding, look for the best argument against your view.",
      B(0, 1, CHK(["Seek the other side", "Ask what would change your mind", "Follow varied sources"], 80, step=1.0))),
))

# 6
T.append(topic(
    "pratfall-effect", "Why small mistakes can make you more likeable",
    ("☕", "A small mistake", "made them likeable", "g", "The <u>pratfall effect</u>", ["competence", "human", "1966"]),
    "Can a small mistake make you more likeable? ☕\n\nIn a 1966 study by Elliot Aronson, people listened to a recording of a highly competent quiz contestant. When the contestant clumsily spilled coffee, listeners rated him as more likeable. For someone already seen as competent, a small blunder makes them feel more human and relatable. It doesn't work if you're not seen as competent — and it's about small slips, not big failures.",
    "#psychology #pratfalleffect #confidence #likeability #communication",
    S("☕", "Can spilling coffee actually make people like you more? One classic study says, sometimes, yes.",
      B(0, 1, EMO("☕", 60, 220), H("a *helpful* mistake?", 400, 140, at=.6))),
    S("🎙️", "In nineteen sixty six, Elliot Aronson had people listen to a recording of a very competent quiz contestant.",
      B(0, 1, EMO("🎙️", 40, 200), H("a *brilliant* contestant", 330, 130, at=.4), H("_Aronson, 1966_", 520, 80, at=1.0))),
    S("💥", "In one version, he clumsily spilled coffee at the end. Listeners rated that version as more likeable.",
      B(0, 1, VS(("perfect", "^impressive^", "but distant", "a"), ("spills coffee", "*likeable*", "more human", "g"), 60, size=105))),
    S("🤝", "For someone already seen as competent, a small slip makes them feel human and relatable. It's called the pratfall effect.",
      B(0, 1, H("the *pratfall effect*", 60, 140), LAB("competence + small slip", 260, at=.6))),
    S("⚠️", "But it's about small slips, not big failures. And it works best when people already trust your skills.",
      B(0, 1, CHK(["Small slips: ok", "Big failures: no", "Competence comes first"], 80, step=1.0))),
))

# 7
T.append(topic(
    "ben-franklin-effect", "Ask someone for a favour to make them like you",
    ("🤝", "Want someone to like you?", "Ask a favour", "g", "The <u>Ben Franklin effect</u>", ["a book", "favours", "1969"]),
    "Want someone to like you more? Ask them for a small favour. 🤝\n\nBenjamin Franklin wrote that he won over a rival by asking to borrow a rare book. A 1969 study by Jecker and Landy found people who did a favour for an experimenter tended to like him more. One explanation: our minds justify our actions — \"I helped them, so I must like them.\" Keep it small and genuine.",
    "#benfranklineffect #psychology #relationships #networking #communication",
    S("🤝", "Want someone to like you more? Psychology suggests a surprising trick. Ask them for a small favour.",
      B(0, 1, EMO("🤝", 60, 220), H("ask a *favour*?", 400, 150, at=.6))),
    S("📚", "Benjamin Franklin wrote that he won over a political rival, by asking to borrow a rare book from his library.",
      B(0, 1, EMO("📚", 40, 200), H("borrow a *book*", 330, 150, at=.4))),
    S("🧪", "A nineteen sixty nine study found people who did a favour for the experimenter tended to like him more.",
      B(0, 1, LAB("liking for the experimenter", 20), BARS([("Didn't do a favour", 40, "a"), ("Did a favour", 70, "g")], 100, show=False),
        H("favour = *more liking*", 420, 130, at=1.4))),
    S("🧠", "One explanation: our minds justify our actions. I helped them, so I must like them.",
      B(0, 1, BUB("your brain", "I helped them… so I must like them 🤔", 60, typed=False), H("the *Ben Franklin* effect", 420, 120, at=1.2))),
    S("✅", "Keep it small and genuine. Borrowing a pen, or asking for advice, works better than a big ask.",
      B(0, 1, CHK(["Ask for advice", "Keep it small", "Say thank you"], 80, step=1.0))),
))

# 8
T.append(topic(
    "peak-end-rule", "Why the ending matters most",
    ("🏁", "You remember", "the peak and the end", "g", "The <u>peak-end rule</u>", ["Kahneman", "memories", "endings"]),
    "Why can one great ending save a bad trip? 🏁\n\nNobel-winning psychologist Daniel Kahneman and colleagues found that people judge past experiences mostly by how they felt at the most intense moment (the peak) and at the end — not by the average of every moment. It's called the peak-end rule. Want people to remember something well? Plan a great high point and a strong finish.",
    "#peakendrule #kahneman #psychology #memories #customerexperience",
    S("🏁", "A whole trip goes wrong, but the last day is amazing, and you remember it as a great trip. Why?",
      B(0, 1, EMO("🏁", 60, 220), H("a *great* ending", 400, 150, at=.6))),
    S("🧠", "Psychologist Daniel Kahneman and colleagues found we don't remember experiences by their average moment.",
      B(0, 1, EMO("🧠", 40, 200), H("not the *average*", 330, 150, at=.4))),
    S("📈", "We judge them mostly by the most intense moment, the peak, and by how they ended.",
      B(0, 1, WAVE(60, "how it felt", amp=60), H("the *peak* + the *end*", 360, 130, at=1.0))),
    S("🧪", "In one study, people preferred a longer unpleasant experience, if its last part was a little less unpleasant.",
      B(0, 1, VS(("short", "^ends badly^", "remembered worse", "a"), ("longer", "*ends gently*", "remembered better", "g"), 60, size=120))),
    S("✅", "Use it: plan a great high point, and a strong finish. For trips, presentations, even a meeting.",
      B(0, 1, CHK(["Plan a high point", "End strong", "Endings shape memories"], 80, step=1.0))),
))

# 9
T.append(topic(
    "bystander-effect", "Why crowds sometimes don't help",
    ("👥", "More people around,", "less help?", "r", "The <u>bystander effect</u>", ["responsibility", "1968", "point at one person"]),
    "Why might a crowd watch and no one help? 👥\n\nIn 1968 experiments, John Darley and Bibb Latané found people were less likely to help in an emergency when others were present. With more bystanders, each person feels less responsible (\"someone else will do it\") and looks to others for cues. If you ever need help in public, point at one specific person and give a clear request.",
    "#bystandereffect #psychology #safety #socialpsychology #lifeskills",
    S("👥", "Someone needs help in a crowded place. Everyone sees it. Nobody moves. Why does this happen?",
      B(0, 1, SCATTER("🧍", [[120, 60], [280, 140], [440, 50], [600, 150], [760, 60], [900, 140]], 40, size=80), H("*nobody* moves", 400, 140, at=1.2))),
    S("🧪", "In nineteen sixty eight, John Darley and Bibb Latané found people were less likely to help when others were present.",
      B(0, 1, LAB("chance someone helps quickly", 20), BARS([("Alone", 85, "g"), ("With others", 30, "r")], 100, show=False), H("*less* help in groups", 420, 130, at=1.4))),
    S("🤷", "With more people, each person feels less responsible. Someone else will do it.",
      B(0, 1, BUB("everyone thinks", "Someone else will help…", 60, typed=False), H("*diffused* responsibility", 420, 130, at=1.2))),
    S("👀", "People also look at others for cues. If nobody reacts, everyone assumes it's not serious.",
      B(0, 1, EMO("👀", 40, 200), H("everyone *waits*", 330, 150, at=.4))),
    S("☝️", "If you ever need help in public, point at one specific person, and give a clear request. You, in the blue shirt, call an ambulance.",
      B(0, 1, CHK(["Point at one person", "Give a clear task", "Be the first to act"], 80, step=1.0))),
))

# 10
T.append(topic(
    "cocktail-party-effect", "Why you hear your name in a noisy room",
    ("🗣️", "Noisy room, but", "you hear your name", "g", "The <u>cocktail party effect</u>", ["attention", "filter", "1953"]),
    "How do you hear your name across a noisy room? 🗣️\n\nYour brain filters sound so you can focus on one conversation — the \"cocktail party effect\", studied by Colin Cherry in 1953. But it keeps quietly monitoring the background for important signals. Your own name is one of the strongest, so it can pop through even when you weren't listening.",
    "#psychology #brain #attention #cocktailpartyeffect #science",
    S("🗣️", "A noisy room. You're deep in conversation. Then someone across the room says your name, and you hear it instantly.",
      B(0, 1, EMO("🗣️", 60, 220), H("you hear *your name*", 400, 140, at=.6))),
    S("🎧", "Your brain filters sound, so you can focus on one voice among many. In nineteen fifty three, Colin Cherry studied this.",
      B(0, 1, H("the *cocktail party*|effect", 60, 140), LAB("colin cherry · 1953", 340, at=.6))),
    S("📡", "But it doesn't fully switch the background off. It keeps quietly scanning it, for important signals.",
      B(0, 1, VS(("focus", "*one voice*", "loud & clear", "g"), ("background", "^scanned^", "quietly", "a"), 60, size=150))),
    S("🔔", "Your own name is one of the strongest signals. So it can pop through, even when you weren't listening.",
      B(0, 1, EMO("🔔", 40, 200), H("your name *cuts through*", 330, 105, at=.4))),
    S("✅", "Tip: to grab someone's attention in a busy place, start with their name.",
      B(0, 1, CHK(["Brain filters noise", "Background still scanned", "Lead with their name"], 80, step=1.0))),
))

# 11
T.append(topic(
    "baader-meinhof-phenomenon", "Why you suddenly see it everywhere",
    ("👀", "Learn a new word,", "see it everywhere", "g", "The <u>frequency illusion</u>", ["attention", "Baader-Meinhof", "selective"]),
    "You learn a new word or notice a car model — and suddenly it's everywhere. 👀\n\nIt hasn't become more common. Your brain has just started paying attention to it, and then confirmation bias makes each sighting feel meaningful. Linguist Arnold Zwicky called it the \"frequency illusion\" in 2005; it's also nicknamed the Baader-Meinhof phenomenon.",
    "#psychology #brain #frequencyillusion #funfacts #mindblown",
    S("👀", "You buy a new phone, and suddenly you see the same model everywhere. Is everyone copying you?",
      B(0, 1, SCATTER("📱", [[120, 60], [300, 150], [480, 50], [660, 150], [840, 60], [400, 270], [720, 270]], 40, size=70), H("*everywhere*", 400, 160, at=1.2))),
    S("🧠", "It hasn't become more common. Your brain has simply started paying attention to it.",
      B(0, 1, VS(("you think", "~more common~", "", "r"), ("actually", "*more noticed*", "", "g"), 60, size=130))),
    S("🔍", "Then each sighting feels meaningful, so you remember it. And forget all the times you didn't see it.",
      B(0, 1, FLOW([("🎯", "new focus"), ("👀", "you notice"), ("💭", "you remember")], 60, step=.6), H("a *loop*", 520, 160, at=2.0))),
    S("📛", "Linguist Arnold Zwicky called it the frequency illusion, in two thousand five. It's also nicknamed the Baader Meinhof phenomenon.",
      B(0, 1, H("*frequency illusion*", 60, 140), LAB("a.k.a. baader-meinhof phenomenon", 260, at=.6))),
    S("✅", "Now that you know about it, you'll probably notice it everywhere.",
      B(0, 1, CHK(["Not more common", "Just more noticed", "Brain loves patterns"], 80, step=1.0))),
))

# 12
T.append(topic(
    "serial-position-effect", "Why you remember the first and last things best",
    ("📋", "First and last,", "middle forgotten", "g", "The <u>serial position effect</u>", ["primacy", "recency", "lists"]),
    "Why do you remember the first and last items on a list, but forget the middle? 📋\n\nIt's the serial position effect. Early items get more rehearsal and move into longer-term memory (primacy); the last items are still fresh in short-term memory (recency). The middle gets squeezed. Put your most important point first or last — in presentations, interviews and study notes.",
    "#memory #studytips #psychology #learning #presentation",
    S("📋", "Someone reads you a list of ten items. You remember the first few and the last few. The middle, gone.",
      B(0, 1, TOKS(["milk ✓", "eggs ✓", "…", "…", "rice ✓", "tea ✓"], 60, step=.3), H("the *middle* vanishes", 380, 130, at=1.8))),
    S("📈", "This U shaped memory pattern is called the serial position effect.",
      B(0, 1, LAB("how likely you remember", 20), BARS([("First items", 80, "g"), ("Middle items", 30, "a"), ("Last items", 75, "g")], 100, show=False),
        H("a *U-shape*", 520, 160, at=1.4))),
    S("🥇", "The first items get more mental rehearsal, so they move into longer term memory. That's the primacy effect.",
      B(0, 1, H("*primacy*", 60, 200), LAB("first = rehearsed most", 330, at=.6))),
    S("🏁", "The last items are still fresh in short term memory. That's the recency effect.",
      B(0, 1, H("*recency*", 60, 200), LAB("last = still fresh", 330, at=.6))),
    S("✅", "Use it: put your most important point first, or last. In presentations, interviews and study sessions.",
      B(0, 1, CHK(["Key point first", "Strong close last", "Review the middle more"], 80, step=1.0))),
))

# 13
T.append(topic(
    "halo-effect", "Why good-looking people seem smarter",
    ("😇", "One good trait", "colours everything", "g", "The <u>halo effect</u>", ["first impressions", "1920", "judgement"]),
    "Why do we assume attractive or confident people are also smart and kind? 😇\n\nThat's the halo effect: one positive trait colours how we judge everything else about a person or product. Psychologist Edward Thorndike described it in 1920, after noticing army officers rated soldiers who scored well on one trait highly on all the others. Brands use it too — one great product makes the whole brand feel premium.",
    "#haloeffect #psychology #firstimpressions #branding #bias",
    S("😇", "Someone is good looking and confident, and you instantly assume they're also smart and kind. Why?",
      B(0, 1, EMO("😇", 60, 220), H("one trait, *full judgement*", 400, 120, at=.6))),
    S("🪖", "In nineteen twenty, psychologist Edward Thorndike noticed army officers rated soldiers who scored well on one trait, highly on everything.",
      B(0, 1, EMO("🪖", 40, 200), H("Thorndike, *1920*", 330, 150, at=.4))),
    S("🌟", "He called it the halo effect. One positive trait colours how we judge everything else.",
      B(0, 1, FLOW([("😊", "one good trait"), ("😇", "halo"), ("⭐", "everything rated up")], 60, step=.6), H("the *halo*", 520, 160, at=2.0))),
    S("🍎", "Brands use it too. One great product, and the whole brand suddenly feels premium.",
      B(0, 1, EMO("🛍️", 40, 200), H("brands love the *halo*", 330, 130, at=.4))),
    S("✅", "Before judging someone, or something, ask: am I rating the whole, or just one shiny part?",
      B(0, 1, CHK(["Separate the traits", "Look for evidence", "Second impressions count"], 80, step=1.0))),
))

# 14
T.append(topic(
    "fundamental-attribution-error", "Why we judge others harshly but excuse ourselves",
    ("🚗", "They're rude.", "I'm just late.", "a", "The <u>attribution error</u>", ["situation", "personality", "empathy"]),
    "Someone cuts you off in traffic: \"What a rude person!\" You cut someone off: \"I'm late, it was an emergency.\" 🚗\n\nThat's the fundamental attribution error, a term coined by psychologist Lee Ross in 1977. We tend to blame other people's behaviour on their personality, but explain our own by the situation. Asking \"what situation might they be in?\" makes us fairer — and calmer.",
    "#psychology #empathy #bias #mindset #relationships",
    S("🚗", "Someone cuts you off in traffic. What a rude person! You cut someone off. I'm late, it was urgent.",
      B(0, 1, VS(("they do it", "~rude person~", "", "r"), ("I do it", "*bad situation*", "", "g"), 60, size=130))),
    S("🧠", "Psychologists call this the fundamental attribution error. Lee Ross coined the term in nineteen seventy seven.",
      B(0, 1, H("fundamental|*attribution error*", 60, 130), LAB("lee ross · 1977", 340, at=.6))),
    S("👤", "We tend to blame other people's behaviour on their personality.",
      B(0, 1, EMO("👤", 40, 200), H("others: *their character*", 330, 130, at=.4))),
    S("🌧️", "But we explain our own behaviour by the situation. The traffic, the stress, the bad day.",
      B(0, 1, TILES([("🚦", "traffic"), ("😫", "stress"), ("🌧️", "bad day")], 60, step=.4), H("me: *the situation*", 440, 140, at=1.4))),
    S("✅", "Next time, ask: what situation might they be in? It makes you fairer, and calmer.",
      B(0, 1, CHK(["Pause before judging", "Imagine their situation", "Give the benefit of doubt"], 80, step=1.0))),
))

# 15
T.append(topic(
    "ikea-effect", "Why you love the things you build yourself",
    ("🪑", "Built it yourself?", "You value it more", "g", "The <u>IKEA effect</u>", ["effort", "2012 study", "pride"]),
    "Why does the wobbly shelf you built feel better than a perfect one from the store? 🪑\n\nIn 2012, researchers Michael Norton, Daniel Mochon and Dan Ariely found people valued items they assembled themselves — like IKEA boxes or origami — more highly than identical ones built by others. They called it the IKEA effect. Effort creates attachment. Companies use it when they let you customise or build part of a product.",
    "#ikeaeffect #psychology #behaviouraleconomics #marketing #diy",
    S("🪑", "The shelf you built yourself is a little wobbly. But you love it more than a perfect one from the store. Why?",
      B(0, 1, EMO("🪑", 60, 220), H("wobbly, but *mine*", 400, 140, at=.6))),
    S("🧪", "In twenty twelve, researchers Norton, Mochon and Ariely had people assemble IKEA boxes, or fold origami.",
      B(0, 1, TILES([("📦", "IKEA boxes"), ("🦢", "origami")], 60, step=.5, size=270), H("the *2012* study", 440, 150, at=1.2))),
    S("💰", "People were willing to pay more for things they built themselves, than for identical ones built by others.",
      B(0, 1, LAB("what they'd pay", 20), BARS([("Built by others", 40, "a"), ("Built by me", 70, "g")], 100, show=False), H("effort = *value*", 420, 150, at=1.4))),
    S("🛠️", "They called it the IKEA effect. Effort creates attachment.",
      B(0, 1, H("the *IKEA effect*", 60, 170), LAB("effort creates attachment", 300, at=.6))),
    S("✅", "Companies use it when they let you customise, or build part of a product. And it's why your own projects feel so precious.",
      B(0, 1, CHK(["Effort → attachment", "Brands let you customise", "Watch for overvaluing your work"], 80, step=1.0))),
))

# 16
T.append(topic(
    "endowment-effect", "Why selling your old phone feels like a loss",
    ("📱", "Why your stuff", "feels worth more", "g", "The <u>endowment effect</u>", ["ownership", "mug study", "selling"]),
    "Why do we want more money to sell something than we'd pay to buy it? 📱\n\nIn a classic 1990 study by Kahneman, Knetsch and Thaler, people given a coffee mug asked roughly twice as much to sell it as others were willing to pay for the same mug. Simply owning something makes us value it more — the endowment effect. It's why free trials work so well: once it's \"yours\", giving it up hurts.",
    "#endowmenteffect #behaviouraleconomics #psychology #money #kahneman",
    S("📱", "You want twenty thousand for your old phone. Buyers offer twelve. To you, it feels worth more. Why?",
      B(0, 1, VS(("you ask", "*₹20k*", "", "g"), ("they offer", "^₹12k^", "", "a"), 60, size=180))),
    S("☕", "In a classic nineteen ninety study, Kahneman, Knetsch and Thaler gave some people a coffee mug.",
      B(0, 1, EMO("☕", 40, 200), H("the *mug* study", 330, 150, at=.4))),
    S("📊", "Mug owners asked roughly twice as much to sell it, as others were willing to pay for the same mug.",
      B(0, 1, LAB("price for the same mug", 20), BARS([("Buyers would pay", 35, "a"), ("Owners asked", 70, "g")], 100, show=False), H("about *2×*", 420, 160, at=1.4))),
    S("🏠", "Simply owning something makes us value it more. It's called the endowment effect.",
      B(0, 1, H("the *endowment effect*", 60, 140), LAB("mine = worth more", 260, at=.6))),
    S("🎁", "It's why free trials work so well. Once it feels yours, giving it up hurts.",
      B(0, 1, CHK(["Price like a buyer", "Check real market prices", "Notice free-trial pull"], 80, step=1.0))),
))

# 17
T.append(topic(
    "sunk-cost-fallacy", "Why we finish bad movies we've paid for",
    ("🎬", "Already paid,", "so you keep going?", "a", "The <u>sunk cost</u> fallacy", ["past spend", "future value", "walk away"]),
    "Ever kept watching a terrible movie because you'd already paid for the ticket? 🎬\n\nThat's the sunk cost fallacy: continuing something because of what you've already spent — money, time or effort — even when quitting would be better. The money is gone either way. Better question: \"If I were starting fresh today, would I choose this?\"",
    "#sunkcost #decisionmaking #psychology #money #mindset",
    S("🎬", "The movie is terrible. But you paid for the ticket, so you sit through all three hours.",
      B(0, 1, EMO("🎬", 60, 220), H("I *paid*, so I stay", 400, 140, at=.6))),
    S("🕳️", "That's the sunk cost fallacy. Continuing because of what you've already spent, even when quitting would be better.",
      B(0, 1, H("*sunk cost*|fallacy", 60, 150), LAB("past spending drives the decision", 400, at=.6))),
    S("💸", "But the money is gone either way. Staying only costs you three more hours.",
      B(0, 1, VS(("leave", "*₹ gone*", "+ 3 hrs back", "g"), ("stay", "^₹ gone^", "+ 3 hrs lost", "a"), 60, size=150))),
    S("🔁", "It shows up everywhere. Bad investments, failing projects, courses you hate, relationships that don't work.",
      B(0, 1, TILES([("📉", "investments"), ("🛠️", "projects"), ("📚", "courses")], 60, step=.4), H("it's *everywhere*", 440, 150, at=1.4))),
    S("✅", "Better question: if I were starting fresh today, would I choose this? If not, it may be time to walk away.",
      B(0, 1, CHK(["Ignore what's gone", "Judge future value", "Starting fresh, would I?"], 80, step=1.0))),
))

# 18
T.append(topic(
    "doorway-effect", "Why you forget things when you walk into a room",
    ("🚪", "Walked into a room,", "forgot why?", "g", "The <u>doorway effect</u>", ["event boundary", "2011 study", "go back"]),
    "Walked into a room and completely forgot why? 🚪\n\nResearch by Gabriel Radvansky and colleagues (2011) found that walking through a doorway can make people forget more than staying in the same room. One idea: a doorway acts as an \"event boundary\", so your brain files away the previous scene. Going back to where you had the thought often brings it back.",
    "#memory #psychology #brain #funfacts #science",
    S("🚪", "You walk into the kitchen, and completely forget why you came. Your doorway might be to blame.",
      B(0, 1, EMO("🚪", 60, 220), H("why am I *here*?", 400, 150, at=.6))),
    S("🧪", "In twenty eleven, Gabriel Radvansky and colleagues tested memory while people moved through rooms.",
      B(0, 1, EMO("🧪", 40, 200), H("Radvansky, *2011*", 330, 150, at=.4))),
    S("📊", "Walking through a doorway made people forget more, than walking the same distance in one room.",
      B(0, 1, LAB("forgetting", 20), BARS([("Same room", 35, "g"), ("Through a doorway", 60, "a")], 100, show=False), H("doors = *forgetting*", 420, 140, at=1.4))),
    S("🗂️", "One idea: a doorway works like an event boundary. Your brain files away the previous scene, and starts a new one.",
      B(0, 1, FLOW([("🛋️", "scene 1"), ("🚪", "boundary"), ("🍳", "scene 2")], 60, step=.6), H("a *new chapter*", 520, 150, at=2.0))),
    S("🔙", "Tip: go back to where you had the thought. It often comes right back.",
      B(0, 1, CHK(["Go back to the room", "Say it out loud", "Write it down"], 80, step=1.0))),
))

# 19
T.append(topic(
    "google-effect-digital-amnesia", "Why we forget things we can Google",
    ("🔎", "Why we forget", "what we can Google", "g", "The <u>Google effect</u>", ["2011 study", "where vs what", "memory"]),
    "Why can't you remember facts you know you could just look up? 🔎\n\nIn a 2011 study, Betsy Sparrow and colleagues found people were less likely to remember information when they expected it to be saved on a computer — but better at remembering where to find it. Our brains treat the internet like an external memory. Want to remember something? Explain it in your own words.",
    "#googleeffect #memory #psychology #learning #studytips",
    S("🔎", "You looked it up yesterday, and today it's gone. You'll just Google it again. Why don't we remember?",
      B(0, 1, EMO("🔎", 60, 220), H("gone by *tomorrow*", 400, 140, at=.6))),
    S("🧪", "In a twenty eleven study, Betsy Sparrow and colleagues had people type in trivia facts.",
      B(0, 1, EMO("⌨️", 40, 200), H("Sparrow, *2011*", 330, 150, at=.4))),
    S("💾", "People who believed the facts would be saved on the computer were less likely to remember them.",
      B(0, 1, VS(("will be saved", "^forgot more^", "", "a"), ("will be deleted", "*remembered*", "", "g"), 60, size=100))),
    S("📂", "But they were better at remembering where to find them. Our brains treat the internet like an external hard drive.",
      B(0, 1, VS(("remember", "~the fact~", "", "r"), ("remember", "*where it is*", "", "g"), 60, size=140))),
    S("✅", "Want something to stick? Explain it in your own words, or quiz yourself, instead of just saving it.",
      B(0, 1, CHK(["Explain it yourself", "Quiz yourself", "Saving ≠ learning"], 80, step=1.0))),
))

# 20
T.append(topic(
    "loss-aversion", "Why losing ₹100 hurts more than finding ₹100",
    ("💸", "Losing hurts", "more than winning", "a", "<u>Loss aversion</u> explained", ["Kahneman", "Tversky", "≈ 2×"]),
    "Why does losing ₹100 hurt more than finding ₹100 feels good? 💸\n\nPsychologists Daniel Kahneman and Amos Tversky showed that losses tend to feel roughly twice as powerful as equal gains — called loss aversion. It's why \"don't miss out\" messages work, why people hold losing investments too long, and why we avoid risks even when the odds are good.",
    "#lossaversion #kahneman #behaviouraleconomics #money #psychology",
    S("💸", "Losing a hundred rupees ruins your mood. Finding a hundred rupees, nice, but you forget it soon. Why?",
      B(0, 1, VS(("lose ₹100", "^😣^", "really hurts", "a"), ("find ₹100", "*🙂*", "feels nice", "g"), 60))),
    S("🧠", "Psychologists Daniel Kahneman and Amos Tversky studied how people weigh gains and losses.",
      B(0, 1, EMO("🧠", 40, 200), H("Kahneman & *Tversky*", 330, 140, at=.4))),
    S("⚖️", "Losses tend to feel roughly twice as powerful as equal gains. It's called loss aversion.",
      B(0, 1, LAB("how strong it feels", 20), BARS([("Gain ₹100", 40, "g"), ("Lose ₹100", 80, "r")], 100, show=False), H("about *2×*", 420, 160, at=1.4))),
    S("🛒", "It's why don't miss out messages work, and why people hold losing investments too long, hoping to avoid the loss.",
      B(0, 1, TILES([("⏰", "don't miss out"), ("📉", "holding losers"), ("🎲", "avoiding risk")], 60, step=.4), H("it's *everywhere*", 440, 150, at=1.4))),
    S("✅", "Tip: when deciding, ask what you'd do if you were starting from zero. It takes the sting out.",
      B(0, 1, CHK(["Notice FOMO language", "Judge from zero", "Losses feel bigger"], 80, step=1.0))),
))

# 21
T.append(topic(
    "hindsight-bias", "Why everything seems obvious after it happens",
    ("🔮", "\"I knew it", "all along!\"", "a", "<u>Hindsight bias</u> explained", ["after the fact", "overconfidence", "write predictions"]),
    "\"I knew that would happen!\" Did you, though? 🔮\n\nHindsight bias is our tendency to see events as more predictable after they happen. Once we know the outcome, our memory quietly rewrites what we thought before. It makes us overconfident about predicting the future. A simple fix: write your predictions down before results come in, then compare.",
    "#hindsightbias #psychology #decisionmaking #bias #mindset",
    S("🔮", "The match ends, the result is out, and someone says, I knew it all along. Did they really?",
      B(0, 1, BUB("friend", "I knew it all along! 😎", 60, typed=False), H("*knew* it?", 420, 160, at=1.0))),
    S("🧠", "Hindsight bias is our tendency to see events as more predictable, after they've happened.",
      B(0, 1, H("*hindsight* bias", 60, 170), LAB("obvious only afterwards", 300, at=.6))),
    S("✏️", "Once we know the outcome, our memory quietly rewrites what we thought before.",
      B(0, 1, VS(("before", "^50-50?^", "unsure", "a"), ("after", "*obvious!*", "memory rewritten", "g"), 60, size=150))),
    S("📉", "It makes us overconfident about predicting the future, in exams, investments, and sports.",
      B(0, 1, EMO("📉", 40, 200), H("breeds *overconfidence*", 330, 130, at=.4))),
    S("📝", "Simple fix: write your predictions down before results come in. Then compare honestly.",
      B(0, 1, CHK(["Write predictions down", "Compare afterwards", "Learn your real accuracy"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
