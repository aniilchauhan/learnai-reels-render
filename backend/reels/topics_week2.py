"""Learn AI Daily — week 2: 21 more hand-written reels (scripts, beat visuals, covers, captions).

Same rules as topics_21.py: well-documented facts only, illustrative bars use show=False.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

CTA_TAGS = "#learnai #techexplained #howitworks"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes))


T = []

# 1 ---------------------------------------------------------------------------------------------
T.append(topic(
    "why-chatgpt-forgets", "Why ChatGPT forgets what you said",
    ("🧠", "ChatGPT forgets", "what you told it", "r", "Meet the <u>context window</u>", ["tokens", "limit", "memory"]),
    "Ever noticed ChatGPT \"forgetting\" something you said earlier? 🧠\n\nIt doesn't remember like you do. Every reply, it re-reads the conversation, but only up to a limit called the context window. On a very long chat, the oldest parts can fall out.\n\nTip: for long projects, start a fresh chat with a short summary.",
    "#chatgpt #ai #contextwindow #llm #aitips #promptengineering",
    S("🧠", "ChatGPT doesn't actually remember your conversation. Every time it replies, it reads the whole thing again from the top.",
      B(0, .45, EMO("🧠", 60, 230), H("it doesn't ~remember~", 420, 130, at=.4)),
      B(.45, 1, LAB("every single reply", 40), FLOW([("📜", "re-read chat"), ("🤖", "predict"), ("💬", "answer")], 120, step=.6),
        H("reads it *all again*", 560, 120, at=1.8))),
    S("📏", "But it can only read so much at once. That limit is called the context window, and it's measured in tokens.",
      B(0, .5, H("*context window*", 200, 170)),
      B(.5, 1, LAB("how much it can read at once", 40), BARS([("Your chat", 70, "g"), ("The limit", 100, "a")], 150, show=False),
        H("measured in *tokens*", 520, 120, at=1.2))),
    S("📉", "On a very long chat, the oldest messages can get trimmed or squeezed to fit. That's when it forgets your earlier details.",
      B(0, 1, LAB("very long chat", 20), TOKS(["~msg 1~", "~msg 2~", "msg 3", "msg 4", "msg 5", "*new*"], 90, step=.25),
        STAMP("trimmed", 330, 330, at=1.8), H("old details ~fall out~", 520, 120, at=2.4))),
    S("📌", "Memory features are different. They save a few short notes about you and quietly add them to new chats.",
      B(0, 1, CARD('<div class="lab" style="color:var(--green)">saved memory</div><div style="margin-top:12px">• prefers short answers<br>• works in React</div>', 60),
        H("a few *saved notes*", 440, 130, at=1.2))),
    S("💡", "So for long projects, start a fresh chat and paste a short summary of what matters. It'll follow you much better.",
      B(0, 1, EMO("💡", 40, 200), CHK(["Start a fresh chat", "Paste a short summary", "Keep key facts on top"], 320, step=1.1))),
))

# 2 ---------------------------------------------------------------------------------------------
T.append(topic(
    "how-reasoning-models-think", "How AI 'thinking' models actually think",
    ("🤔", "Why new AI models", "think before answering", "g", "What <u>reasoning</u> really means", ["hidden steps", "more compute", "slower"]),
    "Some AI models now pause and \"think\" before answering. What's actually happening? 🤔\n\nThey write out hidden step-by-step reasoning first, check it, and only then answer. More thinking = better at math, code and logic, but slower and more expensive.\n\nUse them for hard problems, not quick questions.",
    "#ai #reasoningmodels #chatgpt #llm #artificialintelligence #aitips",
    S("🤔", "Some AI models now stop and think before they answer. But what does thinking even mean for a machine?",
      B(0, .5, BUB("you", "What's 17% of 2,340?", 60, color="m", typed=False), H("thinking… *12s*", 420, 140, at=.6)),
      B(.5, 1, H("what is *thinking*|for a machine?", 220, 140))),
    S("📝", "Before answering, these models write out hidden step by step reasoning, like scribbling on scratch paper.",
      B(0, 1, TERM(["step 1: 10% of 2340 = 234", "step 2: 7% of 2340 = 163.8", "step 3: 234 + 163.8 = 397.8"], 40, title="hidden scratch paper"),
        H("step by *step*", 520, 140, at=3.0))),
    S("🔍", "Then they can check their own work, spot a mistake, and try a different path before you see anything.",
      B(0, 1, FLOW([("📝", "draft"), ("🔍", "check"), ("🔁", "fix")], 60, step=.7), H("checks its *own work*", 520, 120, at=2.2))),
    S("⚖️", "More thinking means better answers on math, code and logic puzzles. But it's slower and costs more to run.",
      B(0, 1, VS(("thinking model", "*smarter*", "math · code · logic", "g"), ("fast model", "^quicker^", "cheaper · simpler", "a"), 60, size=120))),
    S("🎯", "So use thinking models for hard problems, and a fast model for quick everyday questions.",
      B(0, 1, CHK(["Hard problem? Thinking model", "Quick question? Fast model"], 120, step=1.3))),
))

# 3 ---------------------------------------------------------------------------------------------
T.append(topic(
    "how-ai-voice-cloning-works", "How AI clones a voice from seconds of audio",
    ("🎙️", "A few seconds of audio", "can clone your voice", "r", "How <u>voice cloning</u> works", ["voice print", "text to speech", "scams"]),
    "A few seconds of your voice can be enough for AI to copy it. 🎙️\n\nThe model turns your audio into a \"voice print\" — pitch, tone, rhythm — then speaks any new text in that voice. Scammers use it to fake calls from family.\n\nProtect yourself: agree on a family code word and call back on a known number.",
    "#voicecloning #deepfake #ai #cybersecurity #scamalert #aisafety",
    S("🎙️", "A few seconds of your voice can be enough for AI to copy it. Here's how voice cloning works.",
      B(0, 1, EMO("🎙️", 60, 230), H("a few *seconds*", 400, 150, at=.4), H("_is enough_", 600, 100, at=1.0))),
    S("〰️", "The model listens to your sample and turns it into a voice print: your pitch, tone, accent and rhythm, as numbers.",
      B(0, .5, WAVE(40, "your voice sample", amp=60, color="g")),
      B(.5, 1, TILES([("🎵", "pitch"), ("🎨", "tone"), ("🥁", "rhythm")], 60, step=.4), H("a *voice print*", 440, 140, at=1.4))),
    S("🗣️", "Then a text to speech model reads any new sentence, using that voice print to sound like you.",
      B(0, 1, FLOW([("⌨️", "any text"), ("🧬", "voice print"), ("🗣️", "\"you\"")], 60, step=.7), H("any words, *your voice*", 520, 120, at=2.2))),
    S("📞", "Scammers use this to fake urgent calls from family members asking for money.",
      B(0, 1, BUB("incoming call · \"Mom\"", "I'm in trouble, please send money now!", 60, color="r", typed=False),
        STAMP("fake", 380, 360, at=.8), H("~urgent money calls~", 620, 120, at=1.4))),
    S("🛡️", "Protect yourself. Agree on a family code word, and always hang up and call back on a number you know.",
      B(0, 1, EMO("🛡️", 20, 180), CHK(["Family code word", "Hang up & call back", "Never rush payments"], 280, step=1.0))),
))

# 4 ---------------------------------------------------------------------------------------------
T.append(topic(
    "how-spam-filters-work", "How your inbox catches spam",
    ("📧", "Your inbox blocks", "spam before you see it", "g", "How <u>spam filters</u> decide", ["signals", "scores", "learning"]),
    "Your inbox quietly blocks a flood of spam every day. 📧\n\nA spam filter scores every email using hundreds of signals: who sent it, the links inside, the wording, and what millions of users marked as spam. High score → spam folder.\n\nTip: hitting \"Report spam\" actually trains it.",
    "#email #gmail #spam #cybersecurity #machinelearning #techtips",
    S("📧", "Gmail says it blocks more than ninety nine point nine percent of spam. So how does it know?",
      B(0, 1, NUM(90, 99.9, 60, "%", dec=1, label="spam blocked (Google's figure)", size=230, dur=1.4), H("how does it *know*?", 420, 130, at=1.4))),
    S("📊", "Every email gets a score from hundreds of signals. Who sent it, where it came from, the links, and the words inside.",
      B(0, 1, TILES([("👤", "sender"), ("🌐", "server"), ("🔗", "links"), ("✍️", "wording")], 60, step=.4, size=210),
        H("hundreds of *signals*", 420, 130, at=1.8))),
    S("🧠", "A machine learning model learns from billions of examples, including every time someone clicked report spam.",
      B(0, 1, FLOW([("🚩", "report spam"), ("🧠", "model learns"), ("🛑", "blocks more")], 60, step=.7), H("you *train* it", 520, 140, at=2.2))),
    S("📥", "If the score is high, it goes to spam. Borderline emails might land in promotions instead.",
      B(0, 1, LAB("spam score", 20), BARS([("Friend's email", 5, "g"), ("Newsletter", 45, "a"), ("\"You won $$$\"", 98, "r")], 100, show=False),
        H("high score = *spam folder*", 520, 110, at=1.4))),
    S("✅", "Your move: report spam instead of just deleting it, and mark real emails as not spam.",
      B(0, 1, CHK(["Report, don't just delete", "Mark real mail \"Not spam\""], 120, step=1.3))),
))

# 5 ---------------------------------------------------------------------------------------------
T.append(topic(
    "how-night-mode-photos-work", "How night mode photos work",
    ("🌙", "Your phone takes", "many photos at once", "g", "The trick behind <u>night mode</u>", ["multi-frame", "align", "merge"]),
    "Night mode isn't one photo. It's many. 🌙\n\nWhile you hold still, your phone captures a burst of frames, lines them up to cancel your hand shake, and merges them. Random noise averages out, real detail stays.\n\nTip: brace your arms or lean on something for sharper night shots.",
    "#nightmode #smartphonephotography #iphone #pixel #computationalphotography #photographytips",
    S("🌙", "When you take a night mode photo, your phone isn't taking one photo. It's taking many.",
      B(0, .5, EMO("🌙", 60, 240), H("not *one* photo", 420, 140, at=.4)),
      B(.5, 1, NUM(1, 10, 120, "+", label="frames in one shot", size=240, dur=1.2), H("_while you hold still_", 480, 90, at=1.2))),
    S("📸", "In low light, each single frame is dark and full of grainy noise, because very little light reaches the sensor.",
      B(0, 1, LAB("one frame in the dark", 20), DOTS(16, 8, 90, color="m", cell=44, odd=(3, 9)), H("dark + ~grainy~", 520, 140, at=1.2))),
    S("🧩", "So it shoots a burst, lines the frames up to cancel your hand shake, and stacks them together.",
      B(0, 1, FLOW([("📸", "burst"), ("🎯", "align"), ("🥞", "stack")], 60, step=.7), H("cancel the *shake*", 520, 130, at=2.2))),
    S("✨", "Random noise is different in every frame, so it averages away. Real detail is the same in every frame, so it stays.",
      B(0, 1, VS(("noise", "~fades~", "random each frame", "r"), ("detail", "*stays*", "same each frame", "g"), 60, size=150))),
    S("🤳", "Tip: brace your arms or lean on something, and keep still until the timer ends.",
      B(0, 1, CHK(["Brace your arms", "Lean on something", "Wait for the timer"], 80, step=1.0))),
))

# 6 ---------------------------------------------------------------------------------------------
T.append(topic(
    "how-tap-to-pay-works", "How tap to pay keeps your card safe",
    ("💳", "Tap to pay never sends", "your card number", "g", "How <u>contactless</u> stays safe", ["NFC", "token", "one-time code"]),
    "When you tap to pay, the shop never gets your real card number. 💳\n\nYour phone or card talks over NFC (only a few centimetres) and sends a stand-in number called a token plus a one-time code for that payment. Steal it and it's useless for the next one.\n\nTip: phone wallets add your fingerprint or face on top.",
    "#contactless #tapandpay #applepay #googlepay #fintech #cybersecurity",
    S("💳", "When you tap to pay, the shop never actually gets your real card number.",
      B(0, 1, EMO("📱", 60, 230), STAMP("no card number", 210, 340, at=.8, color="g"), H("never shared", 620, 130, at=1.4))),
    S("📶", "Your phone talks to the terminal using NFC, a radio that only works within a few centimetres.",
      B(0, 1, FLOW([("📱", "phone"), ("📶", "NFC"), ("🧾", "terminal")], 60, step=.6), NUM(0, 4, 400, " cm", label="works within about", size=200, at=1.6))),
    S("🎭", "Instead of your card number, it sends a stand in number called a token, tied to that card and device.",
      B(0, 1, VS(("your card", "~4921…~", "stays hidden", "r"), ("what's sent", "*token*", "stand-in number", "g"), 60, size=150))),
    S("🔐", "Each payment also gets a one time code. If someone copies it, it's useless for the next payment.",
      B(0, 1, TERM(["payment 1: code 8F2A…", "payment 2: code 1C7E…", "copy code 1 → ✗ rejected"], 60, title="one-time codes"),
        H("copy it? *useless*", 520, 130, at=3.0))),
    S("✅", "Phone wallets add one more lock, your face or fingerprint, so a stolen phone can't just pay.",
      B(0, 1, EMO("👆", 40, 200), H("+ your *face / finger*", 330, 130, at=.4), CHK(["Turn on phone wallet lock"], 600, at=1.6))),
))

# 7 ---------------------------------------------------------------------------------------------
T.append(topic(
    "what-the-https-padlock-means", "What the padlock in your browser really means",
    ("🔒", "The padlock doesn't mean", "the site is safe", "r", "What <u>HTTPS</u> really protects", ["encryption", "certificate", "phishing"]),
    "That little padlock in your browser? It doesn't mean the website is safe. 🔒\n\nIt means your connection is encrypted and the site proved it owns that web address. That's it. A scam site can have a padlock too.\n\nAlways check the actual domain name.",
    "#https #cybersecurity #phishing #privacy #websecurity #infosec",
    S("🔒", "That padlock next to a web address doesn't mean the website is safe. Here's what it actually means.",
      B(0, 1, BUB("", "🔒 https://shop-example.com", 60, typed=False), STAMP("not \"safe\"", 300, 300, at=.8), H("so what *does* it mean?", 600, 110, at=1.4))),
    S("🔐", "It means your connection is encrypted. Anyone in between, like public Wi-Fi, sees only scrambled data.",
      B(0, 1, FLOW([("💻", "you"), ("☕", "café Wi-Fi"), ("🌐", "website")], 40, step=.6),
        TERM(["what Wi-Fi sees: 8d#Lq@2!x9…"], 400, at=1.6, title="in transit"), H("*encrypted*", 660, 150, at=2.4))),
    S("📜", "It also means the site has a certificate proving it controls that exact web address.",
      B(0, 1, CARD('<div class="lab" style="color:var(--green)">certificate</div><div style="margin-top:10px">Issued to: shop-example.com ✓</div>', 60),
        H("proves the *address*", 420, 130, at=1.2), H("_not the people behind it_", 620, 90, at=2.0))),
    S("🎣", "Scam sites can get a padlock too. A fake bank page can be fully encrypted and still steal your password.",
      B(0, 1, BUB("", "🔒 https://secure-bank-login.xyz", 60, color="r", typed=False), STAMP("scam", 400, 300, at=.8), H("~padlock + scam~", 600, 130, at=1.4))),
    S("👀", "So always read the actual domain name before you type a password.",
      B(0, 1, CHK(["Read the domain name", "Type the address yourself", "Use a password manager"], 80, step=1.0))),
))

# 8 ---------------------------------------------------------------------------------------------
T.append(topic(
    "why-netflix-thumbnails-differ", "Why your Netflix thumbnails look different",
    ("🎬", "Your Netflix thumbnails", "aren't mine", "g", "How <u>artwork</u> gets personalised", ["algorithm", "tests", "your taste"]),
    "The thumbnail you see for a show on Netflix might not be the one your friend sees. 🎬\n\nNetflix has written about personalising artwork: a show can have many images, and it picks the one you're most likely to click based on what you watch — a romance fan might see the couple, an action fan the explosion.\n\nYour taste shapes the cover.",
    "#netflix #algorithm #recommendation #machinelearning #streaming #datascience",
    S("🎬", "The picture you see for a show on Netflix might be different from the one your friend sees.",
      B(0, 1, VS(("you see", "💕", "the couple", "g"), ("friend sees", "💥", "the explosion", "a"), 60))),
    S("🖼️", "Netflix has explained that one title can have many different artwork images to choose from.",
      B(0, 1, TILES([("💕", "romance"), ("💥", "action"), ("😂", "comedy"), ("🎭", "star cast")], 60, step=.4, size=210),
        H("many *covers*", 420, 150, at=1.8))),
    S("🧠", "An algorithm looks at what you watch and picks the image you're most likely to click.",
      B(0, 1, FLOW([("📺", "your history"), ("🧠", "predict"), ("🖼️", "best image")], 60, step=.7), H("*you* pick it|without knowing", 470, 120, at=2.2))),
    S("🧪", "It keeps testing. If people with similar taste click one image more often, that image wins and gets shown more.",
      B(0, 1, LAB("click rate", 20), BARS([("Image A", 34, "a"), ("Image B", 71, "g"), ("Image C", 18, "r")], 100, show=False),
        STAMP("winner", 620, 120, at=1.6, color="g", size=80), H("constant *testing*", 520, 130, at=2.0))),
    S("👀", "So the cover isn't just art. It's a guess about you, based on everything you've watched before.",
      B(0, 1, EMO("👀", 60, 220), H("a guess|about *you*", 380, 150, at=.4))),
))

# 9 ---------------------------------------------------------------------------------------------
T.append(topic(
    "how-google-maps-knows-traffic", "How Google Maps knows there's traffic",
    ("🗺️", "How Google Maps", "sees traffic jams", "a", "It's <u>phones</u>, not cameras", ["location data", "speed", "history"]),
    "How does Google Maps know there's a traffic jam ahead? 🗺️\n\nGoogle has explained it uses anonymised location data from phones with location turned on: if lots of phones on a road slow down, that's traffic. Add historical patterns and it predicts your arrival time.\n\nIn 2020 an artist pulled 99 phones in a wagon and made a fake jam. 😅",
    "#googlemaps #traffic #maps #data #technology #funfacts",
    S("🗺️", "How does Google Maps know there's a traffic jam ahead? There are no cameras on most roads.",
      B(0, 1, EMO("🚗", 60, 220), H("no *cameras*?", 400, 150, at=.4))),
    S("📱", "Google has explained it uses anonymous location data from phones that have location turned on.",
      B(0, 1, SCATTER("📱", [[180, 60], [330, 160], [470, 40], [610, 190], [760, 80], [880, 220], [260, 300], [540, 330]], 60, size=70),
        H("phones = *sensors*", 520, 140, at=1.6))),
    S("🐢", "If lots of phones on the same road suddenly slow down, that's a traffic jam.",
      B(0, 1, LAB("speed on this road", 20), BARS([("Usual", 90, "g"), ("Right now", 20, "r")], 100, show=False), H("slow phones = *jam*", 420, 140, at=1.2))),
    S("📅", "It mixes that live data with historical patterns, like how this road usually behaves on a Monday at nine.",
      B(0, 1, VS(("live", "*now*", "phones on the road", "g"), ("history", "^Mon 9am^", "usual pattern", "a"), 60, size=120))),
    S("🛒", "In 2020, an artist in Berlin pulled ninety nine phones in a little wagon and created a fake traffic jam.",
      B(0, 1, NUM(0, 99, 40, "", label="phones in a wagon", size=240), STAMP("fake jam", 330, 380, at=1.4), H("_Berlin, 2020_", 620, 90, at=1.8))),
))

# 10 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-fingerprint-sensors-work", "How your phone reads your fingerprint",
    ("👆", "Your fingerprint is read", "3 different ways", "g", "Light, <u>sound</u> or electricity", ["optical", "ultrasonic", "capacitive"]),
    "Your phone can read your fingerprint in three different ways. 👆\n\nOptical sensors take a tiny photo through the screen. Ultrasonic sensors bounce sound waves to map ridges in 3D. Capacitive sensors feel the tiny electrical difference between ridges and valleys.\n\nEither way, your print is stored as math on the phone.",
    "#fingerprint #smartphone #biometrics #security #technology #samsung",
    S("👆", "Your phone can read your fingerprint in three completely different ways. Light, sound or electricity.",
      B(0, 1, TILES([("💡", "light"), ("🔊", "sound"), ("⚡", "electricity")], 60, step=.5), H("*3* ways", 420, 200, at=1.6))),
    S("💡", "Optical sensors under the screen light up your finger and take a tiny photo of the ridges.",
      B(0, 1, EMO("📸", 40, 200), H("a tiny *photo*", 330, 150, at=.4), H("_through the screen_", 560, 90, at=1.0))),
    S("🔊", "Ultrasonic sensors send sound waves into your finger and map the ridges and valleys in 3D.",
      B(0, 1, WAVE(40, "ultrasonic pulse", amp=45, color="v"), H("a *3D* map", 380, 160, at=1.0))),
    S("⚡", "Capacitive sensors feel tiny differences in electric charge, because ridges touch the sensor and valleys don't.",
      B(0, 1, DOTS(14, 6, 40, color="b", cell=46, odd=(2, 6)), H("ridges vs *valleys*", 420, 130, at=1.2))),
    S("🔐", "In every case, your print is turned into math and stored in a secure chip on the phone, not as a picture.",
      B(0, 1, FLOW([("👆", "print"), ("🧮", "math"), ("🔐", "secure chip")], 60, step=.6), H("not stored as a *picture*", 520, 110, at=2.0))),
))

# 11 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-sim-swap-attacks-work", "How a SIM swap steals your accounts",
    ("📵", "They stole his number", "then his accounts", "r", "How a <u>SIM swap</u> works", ["phone number", "SMS codes", "PIN"]),
    "Your phone suddenly says \"No service\"… and minutes later your accounts get hacked. 📵\n\nIn a SIM swap, a scammer convinces your mobile carrier to move your number to their SIM. Now they receive your SMS login codes and can reset your passwords.\n\nProtect yourself: carrier PIN + authenticator app instead of SMS codes.",
    "#simswap #cybersecurity #2fa #scamalert #infosec #securitytips",
    S("📵", "Your phone suddenly shows no service. Minutes later, your accounts start getting hacked.",
      B(0, .5, EMO("📵", 60, 230), H("~no service~", 420, 150, at=.4)),
      B(.5, 1, TILES([("📧", "email"), ("🏦", "bank"), ("📱", "socials")], 60, step=.4), STAMP("hacked", 300, 360, at=1.4))),
    S("🎭", "A scammer calls your mobile carrier pretending to be you, and asks to move your number to a new SIM card.",
      B(0, 1, BUB("scammer", "Hi, I lost my phone. Please move my number to this new SIM.", 60, color="r", typed=False),
        H("they ~pretend~ to be you", 520, 120, at=1.2))),
    S("📲", "Now every text meant for you goes to their phone, including your login codes.",
      B(0, 1, FLOW([("🏦", "bank"), ("💬", "SMS code"), ("😈", "their phone")], 60, step=.7), H("your codes, *their phone*", 520, 110, at=2.2))),
    S("🔑", "With those codes they can reset your passwords and lock you out.",
      B(0, 1, TERM(["reset password → code sent by SMS", "code received by attacker ✓", "you are locked out ✗"], 60, title="account recovery"),
        H("~locked out~", 600, 150, at=3.0))),
    S("🛡️", "Protect yourself. Set a SIM PIN or port lock with your carrier, and use an authenticator app instead of SMS codes.",
      B(0, 1, EMO("🛡️", 20, 180), CHK(["Carrier PIN / port lock", "Authenticator app, not SMS", "Act fast on \"No service\""], 280, step=1.0))),
))

# 12 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-chatgpt-was-trained", "How ChatGPT was trained",
    ("📚", "How ChatGPT learned", "to talk", "g", "The <u>3 stages</u> of training", ["pretraining", "fine-tuning", "feedback"]),
    "How did ChatGPT learn to talk? In three stages. 📚\n\n1) Pretraining: predict the next word on a huge amount of text. 2) Fine-tuning: learn from example conversations. 3) Human feedback: people rank answers, and the model learns what helpful looks like.\n\nThat's why it sounds human but can still be wrong.",
    "#chatgpt #llm #ai #machinelearning #rlhf #artificialintelligence",
    S("📚", "ChatGPT wasn't programmed with answers. It learned to talk in three stages.",
      B(0, 1, EMO("📚", 60, 220), H("*3* stages", 380, 200, at=.4))),
    S("1️⃣", "Stage one, pretraining. It reads a huge amount of text and practices one game: guess the next word.",
      B(0, 1, LAB("stage 1 · pretraining", 20), TOKS(["The", "sky", "is"], 90, last="blue"), H("guess the *next word*", 380, 130, at=1.4),
        H("_billions of times_", 600, 90, at=2.0))),
    S("2️⃣", "Stage two, fine tuning. It studies example conversations, so it learns to answer like an assistant.",
      B(0, 1, LAB("stage 2 · fine-tuning", 20), BUB("example", "Q: How do I boil an egg?  A: Place it in boiling water for…", 90, typed=False),
        H("learns to *assist*", 460, 140, at=1.2))),
    S("3️⃣", "Stage three, human feedback. People rank its answers, and it learns which ones are actually helpful.",
      B(0, 1, LAB("stage 3 · human feedback", 20), BARS([("Answer A", 85, "g"), ("Answer B", 40, "a"), ("Answer C", 10, "r")], 100, show=False),
        H("humans *rank* answers", 520, 120, at=1.4))),
    S("⚠️", "That's why it sounds so human, but can still be confidently wrong. It learned patterns of language, not a list of true facts. So double check anything important.",
      B(0, 1, H("patterns,|~not truth~", 200, 170), CHK(["Double-check facts"], 620, at=1.6))),
))

# 13 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-speech-to-text-works", "How your phone turns speech into text",
    ("🗣️", "\"I scream\" or", "\"ice cream\"?", "a", "How <u>speech to text</u> decides", ["spectrogram", "AI model", "context"]),
    "\"I scream\" or \"ice cream\"? 🍦 They sound the same — so how does your phone choose?\n\nSpeech-to-text turns your voice into a picture of sound (a spectrogram), an AI model guesses the sounds and words, and then context picks the sentence that makes the most sense.\n\nThat's why it fixes words after you finish talking.",
    "#speechtotext #voiceassistant #ai #machinelearning #techexplained #siri",
    S("🍦", "I scream or ice cream? They sound exactly the same. So how does your phone choose?",
      B(0, 1, VS(('"I scream"', "😱", "", "r"), ('"ice cream"', "🍦", "", "g"), 60), H("same *sound*", 640, 120, at=1.4))),
    S("🌈", "First, your voice is turned into a picture of sound, showing which frequencies are loud at each moment.",
      B(0, 1, WAVE(30, "your voice", amp=55, color="g"), DOTS(16, 5, 320, color="v", cell=44, at=.8), H("sound → *picture*", 600, 120, at=1.6))),
    S("🧠", "An AI model reads that picture and guesses the most likely sounds and words.",
      B(0, 1, FLOW([("🌈", "spectrogram"), ("🧠", "AI model"), ("🔤", "words")], 60, step=.7), H("guesses the *words*", 520, 120, at=2.2))),
    S("🧩", "Then context decides. After the words, I'd like some, ice cream makes much more sense.",
      B(0, 1, TOKS(["I'd", "like", "some"], 60, last="ice cream"), BARS([('"ice cream"', 96, "g"), ('"I scream"', 4, "r")], 280, at=1.4),
        H("*context* wins", 600, 140, at=2.0))),
    S("✍️", "That's why your phone sometimes rewrites words after you finish a sentence. The end of the sentence gave it more context to work with.",
      B(0, 1, EMO("✍️", 60, 220), H("it *rewrites* with|more context", 380, 130, at=.4))),
))

# 14 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-captcha-knows-youre-human", "How 'I'm not a robot' knows you're human",
    ("🤖", "Clicking \"I'm not a robot\"", "isn't the test", "a", "What <u>CAPTCHA</u> really checks", ["mouse moves", "browser", "score"]),
    "Ticking \"I'm not a robot\" isn't really the test. 🤖\n\nModern CAPTCHAs watch how you behave: how your mouse moves, how you scroll, your browser and history with the site. Humans are a bit messy; bots are too perfect. Only suspicious visitors get the picture puzzles.\n\nAnd yes, AI can now solve many of those puzzles.",
    "#captcha #cybersecurity #bots #webdevelopment #ai #techexplained",
    S("☑️", "When you click I'm not a robot, the click isn't really the test. Everything before it is.",
      B(0, 1, CARD('<div style="font:700 52px Jakarta">☑️ I\'m not a robot</div>', 60), H("the click is *not*|the test", 380, 140, at=.8))),
    S("🖱️", "It watches how you behave. How your mouse moves, how you scroll, and how fast you type.",
      B(0, 1, TILES([("🖱️", "mouse path"), ("📜", "scrolling"), ("⌨️", "typing")], 60, step=.5), H("*how* you move", 420, 140, at=1.6))),
    S("〰️", "Humans are a little messy and wobbly. Bots tend to be too fast and too perfect.",
      B(0, 1, VS(("human", "*〰️*", "wobbly · natural", "g"), ("bot", "~➖~", "straight · instant", "r"), 60))),
    S("📊", "It combines this with your browser and your history, into a score of how human you seem.",
      B(0, 1, LAB("human score", 20), BARS([("You", 90, "g"), ("Suspicious", 45, "a"), ("Bot", 8, "r")], 100, show=False),
        H("only low scores get|^picture puzzles^", 470, 110, at=1.4))),
    S("🤖", "Plot twist: AI can now solve many picture puzzles, so behaviour matters more than ever.",
      B(0, 1, EMO("🧩", 60, 200), STAMP("AI solved it", 230, 300, at=.6), H("behaviour > *puzzles*", 600, 120, at=1.2))),
))

# 15 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-ssds-store-data", "How an SSD stores your files",
    ("💾", "Your files are", "trapped electrons", "g", "How an <u>SSD</u> stores data", ["flash cells", "no moving parts", "wear"]),
    "Your photos on an SSD are literally stored as trapped electrons. 💾\n\nFlash memory cells hold or release charge to represent bits. No spinning disk, no moving parts — that's why SSDs are so fast and quiet. Each cell wears a little with every rewrite, so the drive spreads writes around.\n\nStill: back up what matters.",
    "#ssd #storage #computer #hardware #pcbuild #techexplained",
    S("💾", "Every photo on your SSD is stored as tiny groups of electrons, trapped inside microscopic cells.",
      B(0, 1, EMO("💾", 60, 220), H("trapped *electrons*", 400, 140, at=.4))),
    S("🔲", "Each flash cell either holds a charge or doesn't, and that pattern stores your ones and zeros.",
      B(0, 1, DOTS(12, 5, 60, color="g", cell=60, odd=(2, 5)), TOKS(["charge = *1*", "empty = *0*"], 420, at=1.2), H("cells = *bits*", 640, 130, at=1.8))),
    S("⚡", "There's no spinning disk and no moving arm, so it can jump to any file almost instantly.",
      B(0, 1, VS(("hard drive", "~💿~", "spinning · moving arm", "r"), ("SSD", "*⚡*", "no moving parts", "g"), 60))),
    S("🔁", "But each cell wears out a little every time it's rewritten. So the drive spreads writes evenly across cells.",
      B(0, 1, LAB("writes per cell", 20), BARS([("Without spreading", 95, "r"), ("With spreading", 35, "g")], 100, show=False),
        H("*wear levelling*", 470, 140, at=1.4))),
    S("☁️", "Modern SSDs last for years of normal use. But no drive lasts forever, so back up what matters.",
      B(0, 1, CHK(["Back up important files", "Keep some free space"], 120, step=1.3))),
))

# 16 --------------------------------------------------------------------------------------------
T.append(topic(
    "why-5g-is-faster", "Why 5G is faster — and why it drops indoors",
    ("📶", "5G is faster", "but hates walls", "a", "The <u>trade-off</u> behind 5G", ["more spectrum", "short range", "small cells"]),
    "5G can be much faster than 4G… then drop the moment you walk inside. 📶\n\n5G can use higher radio frequencies with lots of room for data — like a wider highway. But high-frequency waves don't travel far and struggle with walls, so networks need many more small towers.\n\nThat's why 5G speed depends so much on where you stand.",
    "#5g #telecom #mobile #network #technology #techexplained",
    S("📶", "5G can be way faster than 4G, then disappear the moment you walk indoors. Both have the same cause.",
      B(0, .5, H("*fast* outside", 200, 160)),
      B(.5, 1, H("~gone~ indoors", 200, 160), H("_same cause_", 450, 100, at=.6))),
    S("🛣️", "5G can use higher radio frequencies, which have lots of room for data. Think of a much wider highway.",
      B(0, 1, LAB("room for data", 20), BARS([("4G", 30, "a"), ("5G", 95, "g")], 100, show=False), H("a wider *highway*", 400, 140, at=1.2))),
    S("🧱", "But high frequency waves don't travel far, and walls, glass and even hands can block them.",
      B(0, 1, WAVE(30, "high-frequency signal", amp=55, color="g"), TILES([("🧱", "walls"), ("🪟", "glass"), ("✋", "hands")], 330, step=.4, size=210))),
    S("🗼", "So 5G networks need many more small cell towers, placed closer together.",
      B(0, 1, SCATTER("🗼", [[150, 60], [400, 30], [650, 80], [880, 40], [270, 230], [530, 260], [790, 220]], 60, size=80),
        H("many *small cells*", 480, 140, at=1.4))),
    S("📍", "That's why your 5G speed depends so much on where you're standing. Near a window or outdoors, it flies. Deep inside a building, it often falls back to 4G.",
      B(0, 1, EMO("📍", 60, 220), H("location is|*everything*", 380, 150, at=.4))),
))

# 17 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-phishing-links-trick-you", "How fake links trick you",
    ("🎣", "This link looks real.", "It isn't.", "r", "How to read a <u>web address</u>", ["lookalikes", "subdomains", "urgency"]),
    "paypal.com.secure-check.xyz — real or fake? 🎣\n\nFake. The real domain is the part right before the first single slash: here it's secure-check.xyz. Scammers use lookalike letters (paypa1), extra words, and urgency to rush you.\n\nRule: read the domain right-to-left, and when in doubt, type the address yourself.",
    "#phishing #cybersecurity #scamalert #onlinesafety #infosec #securitytips",
    S("🎣", "Paypal dot com dot secure check dot x y z. Looks real, right? It's fake. Here's how to tell.",
      B(0, 1, BUB("link", "paypal.com.secure-check.xyz/login", 60, typed=False), STAMP("fake", 380, 340, at=1.4), H("how to *tell*?", 600, 130, at=1.8))),
    S("🔍", "The real website is the part just before the first single slash. Here, that's secure check dot x y z.",
      B(0, 1, TOKS(["paypal", ".com", ".", "*secure-check.xyz*", "/login"], 60, step=.3), H("the real domain is|the *last part*", 400, 120, at=1.8))),
    S("🔤", "Scammers also swap letters that look alike, like the number one for an L, or a zero for an O.",
      B(0, 1, VS(("real", "*paypal*", ".com", "g"), ("fake", "~paypa1~", ".com", "r"), 60, size=120))),
    S("⏰", "And they add urgency, like your account is locked, so you click before you think.",
      B(0, 1, BUB("urgent", "Your account will be locked in 24 hours! Verify now.", 60, color="r", typed=False), H("urgency = ~red flag~", 520, 120, at=1.2))),
    S("✅", "Rule: read the domain carefully, and when in doubt, type the address yourself.",
      B(0, 1, CHK(["Find the real domain", "Watch lookalike letters", "Type the address yourself"], 80, step=1.0))),
))

# 18 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-ai-translation-works", "How AI translates whole sentences",
    ("🌍", "AI doesn't translate", "word by word", "g", "How <u>translation AI</u> works", ["meaning", "numbers", "context"]),
    "Old translators went word by word — and got hilarious results. 🌍\n\nModern AI translation reads the whole sentence first, turns its meaning into numbers, and then writes it fresh in the other language. That's why it handles idioms and word order much better.\n\nStill: for contracts and medicine, use a human.",
    "#translation #googletranslate #ai #languages #machinelearning #techexplained",
    S("🌍", "Old translation tools went word by word, and the results were often hilarious.",
      B(0, 1, BUB("word by word", "It's raining cats and dogs → 🐱🐶 falling from the sky", 60, color="r", typed=False), H("~word by word~", 460, 140, at=1.0))),
    S("📖", "Modern AI reads the whole sentence first, so it understands what you mean, not just each word.",
      B(0, 1, TOKS(["It's", "raining", "cats", "and", "dogs"], 60, step=.2), H("reads the *whole thing*", 380, 120, at=1.4))),
    S("🔢", "It turns that meaning into numbers, a kind of language free idea, and then writes it fresh in the new language.",
      B(0, 1, FLOW([("🇬🇧", "sentence"), ("🔢", "meaning"), ("🇪🇸", "new sentence")], 60, step=.7), H("meaning, *rewritten*", 520, 120, at=2.2))),
    S("✅", "That's why it handles idioms and word order much better. Raining cats and dogs becomes just, it's pouring.",
      B(0, 1, BUB("AI translation", "\"It's pouring.\" ✓", 60, typed=False), H("idioms *understood*", 420, 130, at=1.0))),
    S("⚠️", "Still, for contracts, medicine or anything important, get a human to check it.",
      B(0, 1, EMO("📄", 40, 200), CHK(["Important text? Ask a human"], 330, at=1.0))),
))

# 19 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-data-centers-stay-cool", "How AI data centers stay cool",
    ("❄️", "AI runs hot.", "Really hot.", "r", "How <u>data centres</u> stay cool", ["air", "water", "liquid cooling"]),
    "Every AI answer you get comes from chips running hot in a huge data centre. ❄️\n\nThousands of servers turn electricity into heat. Data centres move it out with cold air, chilled water, and for powerful AI chips, liquid cooling right on the chip. Some cooling systems evaporate water, which is why AI's water use is debated.\n\nThe cloud has a temperature.",
    "#datacenter #ai #cloudcomputing #gpu #sustainability #technology",
    S("🔥", "Every AI answer you get comes from chips running hot, inside a building full of thousands of servers.",
      B(0, 1, EMO("🏭", 60, 220), H("thousands of *servers*", 400, 130, at=.4), H("_all making heat_", 600, 100, at=1.0))),
    S("🌡️", "Almost all the electricity those chips use ends up as heat. If it isn't removed, they slow down or fail.",
      B(0, 1, FLOW([("⚡", "electricity"), ("🧠", "computing"), ("🔥", "heat")], 60, step=.7), H("too hot = ~slow or fail~", 520, 110, at=2.2))),
    S("🌬️", "The classic fix is air. Cold air is pushed in front of the servers, and hot air is pulled out the back.",
      B(0, 1, VS(("cold aisle", "*❄️*", "air in", "g"), ("hot aisle", "~🔥~", "air out", "r"), 60))),
    S("💧", "Powerful AI chips run so hot that many now use liquid cooling, with cold liquid flowing right over the chip.",
      B(0, 1, EMO("💧", 40, 200), H("liquid *on the chip*", 330, 130, at=.4), H("_for the hottest AI chips_", 560, 90, at=1.2))),
    S("🌍", "Some cooling systems evaporate water to carry heat away. That's why AI's water use is a hot debate.",
      B(0, 1, TILES([("💨", "evaporation"), ("🚰", "water use"), ("⚖️", "debate")], 60, step=.5), H("the cloud has a *temperature*", 470, 100, at=1.8))),
))

# 20 --------------------------------------------------------------------------------------------
T.append(topic(
    "how-bluetooth-avoids-interference", "How Bluetooth avoids interference",
    ("🎧", "Bluetooth changes channel", "1,600 times a second", "g", "How <u>frequency hopping</u> works", ["2.4 GHz", "79 channels", "hopping"]),
    "Classic Bluetooth jumps between radio channels about 1,600 times every second. 🎧\n\nIt shares the busy 2.4 GHz band with Wi-Fi and microwaves, so instead of fighting for one channel it keeps hopping across 79 of them in a pattern both devices know. Noise on one channel only hits a tiny slice.\n\nThat's why your earbuds rarely cut out.",
    "#bluetooth #wireless #earbuds #technology #techexplained #radio",
    S("🎧", "Your Bluetooth earbuds switch radio channels about sixteen hundred times every second. On purpose.",
      B(0, 1, NUM(0, 1600, 60, "", label="channel hops per second", size=240, dur=1.4), H("on *purpose*", 420, 150, at=1.4))),
    S("📡", "Bluetooth shares the busy two point four gigahertz band with Wi-Fi, microwaves and other gadgets.",
      B(0, 1, LAB("2.4 GHz neighbours", 20), TILES([("📶", "Wi-Fi"), ("🍲", "microwave"), ("🎮", "controllers")], 90, step=.4),
        H("a *crowded* band", 440, 140, at=1.4))),
    S("🦘", "So instead of fighting for one channel, it keeps hopping across seventy nine channels in a pattern both devices know.",
      B(0, 1, NUM(0, 79, 40, "", label="channels", size=220, dur=1.0), SCATTER("🔹", [[120, 40], [300, 120], [480, 20], [660, 150], [840, 60], [210, 240], [570, 260]], 360, size=90, at=.8))),
    S("🛡️", "If one channel is noisy, only a tiny slice of the audio is affected, and it's resent on the next hop.",
      B(0, 1, LAB("noise on one channel", 20), BARS([("Channel 12 (noisy)", 15, "r"), ("Everything else", 100, "g")], 100, show=False),
        H("tiny slice, *resent*", 420, 130, at=1.4))),
    S("✅", "That's why your earbuds rarely cut out, even in a room full of Wi-Fi.",
      B(0, 1, EMO("🎧", 60, 220), H("rarely *cuts out*", 380, 150, at=.4))),
))

# 21 --------------------------------------------------------------------------------------------
T.append(topic(
    "why-batteries-die-in-the-cold", "Why your phone dies faster in the cold",
    ("🥶", "Your phone dies", "faster in the cold", "a", "It's <u>chemistry</u>, not a bug", ["lithium ions", "slow down", "temporary"]),
    "Your phone shows 30%… and dies in the cold. 🥶\n\nCold slows down the chemistry inside lithium-ion batteries. Ions move sluggishly, the battery can't deliver power fast enough, and the phone shuts down to protect itself. Warm it up and much of that charge comes back.\n\nTip: keep it in an inner pocket in winter.",
    "#battery #smartphone #winter #iphone #android #techtips",
    S("🥶", "Your phone says thirty percent, then dies the moment you step into the cold. It's not a bug. It's chemistry.",
      B(0, .5, NUM(30, 0, 60, "%", label="battery", size=260, dur=1.6, color="r")),
      B(.5, 1, H("not a bug.|*chemistry*", 200, 160))),
    S("🐌", "Inside the battery, lithium ions move from one side to the other to make power. Cold makes them sluggish.",
      B(0, 1, FLOW([("➖", "one side"), ("🐌", "slow ions"), ("➕", "other side")], 60, step=.7), H("cold = *sluggish*", 520, 140, at=2.2))),
    S("⚡", "So the battery can't deliver power fast enough, and the voltage drops.",
      B(0, 1, LAB("power it can deliver", 20), BARS([("20°C", 95, "g"), ("0°C", 60, "a"), ("-10°C", 35, "r")], 100, show=False),
        H("voltage ~drops~", 470, 140, at=1.4))),
    S("📴", "When it drops too low, the phone shuts down to protect itself, even if charge is still inside.",
      B(0, 1, EMO("📴", 60, 220), H("shuts down to|*protect itself*", 380, 130, at=.4))),
    S("🧤", "The good news: it's mostly temporary. Warm it up and much of that charge comes back. Keep it in an inner pocket.",
      B(0, 1, CHK(["Inner pocket in winter", "Warm it before charging", "Don't leave it in a cold car"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
