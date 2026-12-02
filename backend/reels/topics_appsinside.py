"""Learn AI Daily — How Apps Work Inside: 21 hand-written reels, midnight-purple theme.

What's really happening inside the apps you use every day. Documented behaviour only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="midnight-purple", header="LEARN AI DAILY · APPS INSIDE", end_tag="APPS, EXPLAINED",
              end_line="Follow Learn AI Daily to see inside the apps you use every day.")
CTA_TAGS = "#learnai #appsexplained #techexplained"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "whatsapp-ticks-explained", "What WhatsApp's ticks really mean",
    ("✔️", "One tick, two ticks,", "blue ticks", "g", "WhatsApp <u>ticks</u> explained", ["sent", "delivered", "read"]),
    "What do WhatsApp's ticks actually mean? ✔️\n\nOne grey tick: your message reached WhatsApp's server. Two grey ticks: it was delivered to the other person's phone. Two blue ticks: they opened it. In groups, ticks turn blue only after everyone has read it. If someone turns off read receipts, you won't see blue ticks in personal chats.",
    "#whatsapp #whatsapptips #messaging #techtips #apps",
    S("✔️", "One tick, two ticks, blue ticks. Here's exactly what each one means on WhatsApp.",
      B(0, 1, TOKS(["✔", "✔✔", "✔✔ blue"], 60, step=.5), H("what do they *mean*?", 360, 140, at=1.6))),
    S("☁️", "One grey tick. Your message has reached WhatsApp's server, but not their phone yet. Maybe their phone is off.",
      B(0, 1, FLOW([("📱", "you"), ("☁️", "server ✔"), ("📴", "their phone")], 60, step=.6), H("*one* grey tick", 520, 150, at=2.0))),
    S("📲", "Two grey ticks. It's been delivered to their phone.",
      B(0, 1, FLOW([("📱", "you"), ("☁️", "server"), ("📲", "their phone ✔✔")], 60, step=.6), H("*two* grey ticks", 520, 150, at=2.0))),
    S("👀", "Two blue ticks. They opened the chat and saw it. In groups, they turn blue only after everyone has read it.",
      B(0, 1, VS(("personal chat", "*blue*", "they read it", "g"), ("group", "^blue^", "everyone read it", "a"), 60, size=170))),
    S("🙈", "And if someone turns off read receipts, you won't see blue ticks from them in personal chats. But they won't see yours either.",
      B(0, 1, CHK(["✔ = reached server", "✔✔ = delivered", "Blue = read"], 80, step=1.0))),
))

# 2
T.append(topic(
    "how-online-and-last-seen-work", "How apps know you're 'online'",
    ("🟢", "How does the app", "know you're online?", "g", "How <u>online / last seen</u> works", ["connection", "app open", "privacy"]),
    "How does WhatsApp know you're \"online\"? 🟢\n\nWhile the app is open on your screen and connected to the internet, it keeps an active connection with WhatsApp's servers — so contacts see \"online\". When you leave the app, the server records the time as your \"last seen\". You can hide both in Settings → Privacy → Last seen and online.",
    "#whatsapp #privacy #lastseen #apps #techtips",
    S("🟢", "You open WhatsApp, and instantly your friend sees you're online. How does the app know?",
      B(0, 1, BUB("contact", "online", 60, typed=False), H("how does it *know*?", 400, 140, at=1.0))),
    S("🔌", "While the app is open on your screen and connected, it keeps an active connection with WhatsApp's servers.",
      B(0, 1, FLOW([("📱", "app open"), ("🔌", "live connection"), ("☁️", "server")], 60, step=.6), H("a *live* connection", 520, 140, at=2.0))),
    S("👀", "Your contacts' apps ask the server, is this person connected right now? If yes, they show online.",
      B(0, 1, EMO("👀", 40, 200), H("server says *online*", 330, 140, at=.4))),
    S("🕒", "When you leave the app, the connection closes, and the server saves that moment as your last seen.",
      B(0, 1, VS(("app open", "*online*", "", "g"), ("app closed", "^last seen 9:41^", "", "a"), 60, size=120))),
    S("🔒", "You can hide both. Settings, privacy, last seen and online.",
      B(0, 1, CHK(["Settings → Privacy", "Last seen: who sees it", "Online: same as last seen"], 80, step=1.0))),
))

# 3
T.append(topic(
    "how-push-notifications-work", "How notifications reach your phone instantly",
    ("🔔", "How do notifications", "arrive instantly?", "g", "How <u>push notifications</u> work", ["one connection", "Apple / Google", "battery"]),
    "How does a notification arrive the second someone messages you? 🔔\n\nYour phone keeps one always-on connection to a push service — Apple Push Notification service on iPhone, Firebase Cloud Messaging on Android. Apps' servers send notifications to that service, which delivers them through the single connection. One shared pipe is far better for battery than every app checking its own server constantly.",
    "#notifications #android #iphone #apps #techexplained",
    S("🔔", "Someone messages you, and your phone buzzes the same second. Even if the app is closed. How?",
      B(0, 1, EMO("🔔", 60, 220), H("the *same second*", 400, 150, at=.6))),
    S("🔋", "If every app kept checking its own server for news, your battery would die fast.",
      B(0, 1, SCATTER("📡", [[120, 60], [280, 150], [450, 50], [620, 160], [780, 60], [900, 150]], 40, size=70), H("*too many* checks", 400, 140, at=1.2))),
    S("🔌", "So your phone keeps one always on connection to a push service. Apple's on iPhone. Google's Firebase on Android.",
      B(0, 1, VS(("iPhone", "*APNs*", "Apple push service", "g"), ("Android", "*FCM*", "Firebase messaging", "g"), 60, size=170))),
    S("📬", "An app's server sends the notification to that service, which delivers it down the single connection to your phone.",
      B(0, 1, FLOW([("🖥️", "app server"), ("📮", "push service"), ("📱", "your phone")], 60, step=.6), H("*one* shared pipe", 520, 140, at=2.0))),
    S("✅", "That's why notifications are instant, and still easy on battery. You can control them per app in settings.",
      B(0, 1, CHK(["One connection", "Instant delivery", "Mute per app"], 80, step=1.0))),
))

# 4
T.append(topic(
    "how-google-search-ranks-pages", "How Google decides which result comes first",
    ("🔎", "Why is this", "result #1?", "g", "How <u>Google Search</u> ranks pages", ["crawl", "index", "rank"]),
    "How does Google decide which page is #1? 🔎\n\nThree steps. Crawl: bots called Googlebot follow links and fetch billions of pages. Index: Google stores and understands what each page is about. Rank: when you search, it scores matching pages on many signals — relevance to your words, quality, freshness, and links from other trusted sites (the original PageRank idea).",
    "#google #seo #search #internet #techexplained",
    S("🔎", "You search something, and in less than a second, Google picks the best page out of billions. How?",
      B(0, 1, EMO("🔎", 60, 220), H("*billions* of pages", 400, 140, at=.6))),
    S("🕷️", "Step one, crawl. Bots called Googlebot follow links from page to page, fetching what they find.",
      B(0, 1, H("1 · *CRAWL*", 60, 160), LAB("googlebot follows links", 280, at=.4))),
    S("🗂️", "Step two, index. Google stores those pages and works out what each one is about. Like a giant library catalogue.",
      B(0, 1, H("2 · *INDEX*", 60, 160), LAB("a giant catalogue", 280, at=.4))),
    S("🏆", "Step three, rank. It scores matching pages on many signals. How relevant, how useful, how fresh.",
      B(0, 1, H("3 · *RANK*", 60, 160), TILES([("🎯", "relevance"), ("⭐", "quality"), ("🕒", "freshness")], 280, step=.4, at=.4))),
    S("🔗", "And links from other trusted sites act like votes. That was Google's original big idea, called PageRank.",
      B(0, 1, CHK(["Crawl", "Index", "Rank", "Links = votes"], 80, step=.8))),
))

# 5
T.append(topic(
    "how-spotify-discover-weekly-works", "How Spotify knows your taste so well",
    ("🎧", "How does Spotify", "know my taste?", "g", "How <u>Discover Weekly</u> works", ["similar listeners", "playlists", "audio"]),
    "How does Spotify's Discover Weekly feel so personal? 🎧\n\nIt mixes a few ideas. Collaborative filtering: it finds people whose listening overlaps with yours and suggests songs they love that you haven't heard. It also learns from how songs are grouped in millions of playlists, and analyses the audio itself — tempo, energy, mood. Skips and saves teach it what you really like.",
    "#spotify #music #recommendations #algorithm #apps",
    S("🎧", "Every Monday, Spotify gives you a playlist of songs you've never heard. And somehow, you love most of them.",
      B(0, 1, EMO("🎧", 60, 220), H("how does it *know*?", 400, 140, at=.6))),
    S("👥", "First, it finds people whose listening overlaps with yours. Then suggests songs they love, that you haven't heard yet.",
      B(0, 1, VS(("you like", "*A B C*", "", "g"), ("they like", "*A B C* ^D^", "so → D for you", "a"), 60, size=120))),
    S("📋", "It also learns from millions of playlists. Songs that often appear together are probably similar.",
      B(0, 1, TOKS(["🎵 A", "🎵 B", "🎵 D", "🎵 F"], 60, step=.4), H("songs that *travel together*", 360, 120, at=1.6))),
    S("🎚️", "And it analyses the audio itself. Tempo, energy, mood. Useful for brand new songs nobody has played yet.",
      B(0, 1, WAVE(60, "audio analysis", amp=55), H("tempo · energy · *mood*", 360, 120, at=1.0))),
    S("⏭️", "Every skip and save teaches it more. Want better picks? Save what you love, skip what you don't.",
      B(0, 1, CHK(["Similar listeners", "Playlist patterns", "Audio analysis", "Your skips & saves"], 80, step=.8))),
))

# 6
T.append(topic(
    "how-truecaller-knows-names", "How Truecaller knows an unknown caller's name",
    ("📞", "How does it know", "who's calling?", "g", "How <u>Truecaller</u> gets names", ["shared contacts", "crowd-sourced", "unlist"]),
    "How does Truecaller show the name of someone you've never saved? 📞\n\nMuch of its directory is crowd-sourced. When users give it permission to access their contacts, the names they've saved for numbers help build a giant database, along with names people enter themselves. When a call comes in, the app looks up the number. That's also why the name shown can be a nickname. You can request to unlist your number on Truecaller's website.",
    "#truecaller #privacy #calls #apps #techexplained",
    S("📞", "An unknown number calls, and Truecaller shows a name. You never saved it. So where did the name come from?",
      B(0, 1, BUB("incoming call", "📞 +91 98xxx xxxxx · \"Rahul Plumber\"", 60, typed=False), H("where's the name *from*?", 400, 120, at=1.2))),
    S("👥", "Much of it is crowd sourced. When users let the app access their contacts, the names they've saved help build its database.",
      B(0, 1, SCATTER("📇", [[140, 60], [320, 140], [500, 50], [680, 150], [860, 60], [400, 260], [700, 260]], 40, size=70), H("*crowd-sourced* names", 400, 130, at=1.2))),
    S("✍️", "Plus names people enter themselves when they sign up.",
      B(0, 1, EMO("✍️", 40, 200), H("+ *self-entered* names", 330, 130, at=.4))),
    S("🔍", "When a call comes in, the app looks up that number, and shows the most common name. That's why you sometimes see a nickname.",
      B(0, 1, FLOW([("📞", "number"), ("🔍", "lookup"), ("🏷️", "common name")], 60, step=.6), H("why you see *nicknames*", 520, 120, at=2.0))),
    S("🔒", "Don't want your number listed? You can request to unlist it on Truecaller's website.",
      B(0, 1, CHK(["Names come from users", "Most common name wins", "You can unlist"], 80, step=1.0))),
))

# 7
T.append(topic(
    "how-keyboard-predicts-next-word", "How your keyboard guesses your next word",
    ("⌨️", "How does it know", "what I'll type?", "g", "How <u>keyboard prediction</u> works", ["language model", "your habits", "on-device"]),
    "How does your keyboard know your next word? ⌨️\n\nKeyboards use a small language model trained on huge amounts of text to predict likely next words. They also learn your own habits — names, slang, Hinglish — mostly on your device. Google has described using \"federated learning\" for Gboard: phones improve a shared model without sending what you actually typed.",
    "#keyboard #gboard #ai #android #iphone",
    S("⌨️", "You type, see you, and your keyboard already suggests tomorrow. How does it guess?",
      B(0, 1, TOKS(["see", "you", "→ tomorrow?"], 60, step=.5), H("it *guesses*", 360, 160, at=1.6))),
    S("🧠", "Keyboards use a small language model, trained on huge amounts of text, to predict likely next words.",
      B(0, 1, LAB("next word after 'see you'", 20), BARS([("tomorrow", 60, "g"), ("soon", 25, "a"), ("later", 15, "a")], 100, show=False), H("*probabilities*", 520, 150, at=1.4))),
    S("👤", "It also learns your own habits. Friends' names, your slang, even Hinglish. Mostly on your phone.",
      B(0, 1, TILES([("👤", "names"), ("😎", "slang"), ("🇮🇳", "Hinglish")], 60, step=.4), H("learns *you*", 440, 160, at=1.4))),
    S("🔒", "Google has described using federated learning for Gboard. Phones improve a shared model, without sending what you actually typed.",
      B(0, 1, FLOW([("📱", "learns on phone"), ("🔢", "sends updates only"), ("🧠", "better model")], 60, step=.6), H("*federated* learning", 520, 130, at=2.0))),
    S("🧹", "Wrong suggestion keeps coming up? Long press it, and remove it from your keyboard's dictionary.",
      B(0, 1, CHK(["Language model", "Learns your words", "Long-press to remove"], 80, step=1.0))),
))

# 8
T.append(topic(
    "how-video-calls-work", "How video calls work on a slow connection",
    ("📹", "Why does the video", "go blurry?", "g", "How <u>video calls</u> work", ["compression", "packets", "adaptive quality"]),
    "Why does your video call go blurry instead of freezing? 📹\n\nRaw video is huge, so apps compress it with codecs that send mostly what changed between frames. The data travels in small packets. When your connection gets weaker, the app automatically lowers the video quality — and usually protects the audio first, because a blurry face is better than broken words.",
    "#videocall #zoom #googlemeet #internet #techexplained",
    S("📹", "Your internet gets weak during a video call. Instead of freezing, your face just goes blurry. That's on purpose.",
      B(0, 1, EMO("📹", 60, 220), H("blurry, *on purpose*", 400, 140, at=.6))),
    S("🗜️", "Raw video is huge. So apps compress it with codecs that mostly send what changed between frames.",
      B(0, 1, VS(("raw video", "^huge^", "every pixel", "a"), ("compressed", "*small*", "only changes", "g"), 60, size=170))),
    S("📦", "The data travels in small packets, many times a second, from your phone to the other person.",
      B(0, 1, TOKS(["📦", "📦", "📦", "📦", "📦"], 60, step=.25), H("tiny *packets*", 360, 150, at=1.6))),
    S("📉", "When your connection weakens, the app automatically lowers the video quality to keep up.",
      B(0, 1, LAB("video quality", 20), BARS([("Strong Wi-Fi", 95, "g"), ("Weak 4G", 45, "a"), ("Very weak", 15, "r")], 100, show=False), H("*adaptive* quality", 520, 140, at=1.4))),
    S("🗣️", "And it usually protects audio first. A blurry face is better than broken words. Tip: turn off video to save a bad call.",
      B(0, 1, CHK(["Compressed video", "Quality adapts", "Audio protected first", "Bad call? video off"], 80, step=.8))),
))

# 9
T.append(topic(
    "how-cloud-sync-works", "How Google Drive and Dropbox sync your files",
    ("☁️", "Edit on laptop,", "see it on phone", "g", "How <u>cloud sync</u> works", ["upload changes", "versions", "conflicts"]),
    "Edit a file on your laptop and it appears on your phone a moment later. ☁️\n\nSync apps watch your folders for changes, upload them to the cloud, and the cloud tells your other devices to download the new version. Some services, like Dropbox, split files into blocks and upload only the parts that changed. If two devices edit the same file offline, you may get a \"conflicted copy\" so nothing is lost.",
    "#cloudstorage #googledrive #dropbox #productivity #techexplained",
    S("☁️", "You edit a file on your laptop. A moment later, it's updated on your phone. Here's what happened.",
      B(0, 1, FLOW([("💻", "laptop edit"), ("☁️", "cloud"), ("📱", "phone updated")], 60, step=.6), H("*sync*", 520, 170, at=2.0))),
    S("👀", "The sync app watches your folders. The moment a file changes, it notices.",
      B(0, 1, EMO("👀", 40, 200), H("always *watching*", 330, 150, at=.4))),
    S("🧩", "Some services, like Dropbox, split files into blocks, and upload only the blocks that changed. Much faster for big files.",
      B(0, 1, VS(("whole file", "^re-upload^", "slow", "a"), ("changed blocks", "*only*", "fast", "g"), 60, size=150))),
    S("📲", "The cloud then tells your other devices, there's a new version. They download it.",
      B(0, 1, EMO("📲", 40, 200), H("other devices *pull* it", 330, 130, at=.4))),
    S("⚠️", "If two devices edit the same file offline, you may get a conflicted copy, so neither version is lost.",
      B(0, 1, CHK(["Watches for changes", "Uploads what changed", "Keeps conflicted copies"], 80, step=1.0))),
))

# 10
T.append(topic(
    "how-wikipedia-stays-accurate", "If anyone can edit Wikipedia, why is it mostly right?",
    ("📖", "Anyone can edit.", "So why is it right?", "g", "How <u>Wikipedia</u> stays accurate", ["citations", "volunteers", "bots"]),
    "If anyone can edit Wikipedia, why isn't it full of nonsense? 📖\n\nEvery edit is recorded in the page history and can be undone in seconds. Volunteers watch recent changes, and automated bots catch common vandalism within moments. Claims are expected to cite reliable sources, and controversial pages can be protected. Use it as a starting point — then check the sources at the bottom.",
    "#wikipedia #internet #facts #learning #techexplained",
    S("📖", "Anyone in the world can edit Wikipedia. So why isn't it full of nonsense?",
      B(0, 1, EMO("📖", 60, 220), H("*anyone* can edit", 400, 140, at=.6))),
    S("📜", "Every edit is saved in the page's history. Any bad change can be undone in seconds.",
      B(0, 1, TERM(["10:41  + added false claim", "10:42  ↩ reverted"], 60, title="page history"), H("undo in *seconds*", 380, 150, at=1.8))),
    S("🤖", "Volunteers watch a live feed of recent changes, and automated bots catch common vandalism within moments.",
      B(0, 1, TILES([("👥", "volunteers"), ("🤖", "anti-vandal bots")], 60, step=.5, size=280), H("*watchers* everywhere", 440, 130, at=1.2))),
    S("🔗", "Claims are expected to cite reliable sources. And controversial pages can be locked, so only trusted editors can change them.",
      B(0, 1, VS(("no source", "~removed~", "", "r"), ("cited", "*stays*", "", "g"), 60, size=170))),
    S("✅", "So use it as a starting point. Then check the sources at the bottom of the page.",
      B(0, 1, CHK(["Edits are tracked", "Bots + volunteers", "Check the citations"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-amazon-recommends-products", "How 'customers also bought' works",
    ("🛒", "\"Customers also", "bought…\"", "g", "How <u>shopping recommendations</u> work", ["item-to-item", "patterns", "your history"]),
    "How does a shopping app know you'll also want a phone cover? 🛒\n\nAmazon famously described \"item-to-item collaborative filtering\" in a 2003 paper: instead of comparing you with other people, it finds products that are often bought or viewed together. Then it recommends items related to what you've looked at or bought. It's simple, fast and works for millions of products.",
    "#amazon #ecommerce #recommendations #algorithm #shopping",
    S("🛒", "You buy a phone, and instantly the app suggests a cover and a screen guard. How does it know?",
      B(0, 1, BUB("app", "Customers who bought this also bought: 📱 cover · 🛡️ screen guard", 60, typed=False), H("how does it *know*?", 400, 140, at=1.2))),
    S("🔗", "Amazon famously described the trick in a twenty zero three paper. Item to item collaborative filtering.",
      B(0, 1, H("*item-to-item*", 60, 170), LAB("collaborative filtering · 2003", 300, at=.6))),
    S("🛍️", "Instead of comparing you with other people, it finds products that are often bought or viewed together.",
      B(0, 1, TOKS(["📱 phone", "+", "📱 cover", "+", "🛡️ guard"], 60, step=.4), H("bought *together*", 360, 150, at=1.8))),
    S("🎯", "Then it shows you items related to what you just viewed or bought.",
      B(0, 1, FLOW([("👀", "you view"), ("🔗", "related items"), ("🛒", "suggestions")], 60, step=.6), H("*related* items", 520, 150, at=2.0))),
    S("⚡", "It's simple, fast, and works across millions of products. That's why it's still everywhere.",
      B(0, 1, CHK(["Bought together", "Viewed together", "Shown to you"], 80, step=1.0))),
))

# 12
T.append(topic(
    "how-sign-in-with-google-works", "Is 'Sign in with Google' safe?",
    ("🔑", "\"Sign in with Google\"", "— is it safe?", "g", "How <u>Sign in with Google</u> works", ["no password shared", "token", "permissions"]),
    "Is \"Sign in with Google\" safe? 🔑\n\nYou log in on Google's own page, not the app's. Google then gives the app a token that proves who you are, with only the permissions you approved — the app never sees your Google password. You can see and remove apps' access anytime in your Google Account security settings.",
    "#google #privacy #security #login #oauth",
    S("🔑", "Sign in with Google. One tap, and you're logged into a new app. But is it safe?",
      B(0, 1, EMO("🔑", 60, 220), H("is it *safe*?", 400, 160, at=.6))),
    S("🔐", "You enter your details on Google's own page, not the app's. The app never sees your Google password.",
      B(0, 1, VS(("the app sees", "~password~", "never", "r"), ("the app gets", "*a token*", "proof of identity", "g"), 60, size=120))),
    S("🎟️", "Google gives the app a token. Like a ticket that proves who you are, with only the permissions you approved.",
      B(0, 1, FLOW([("👤", "you approve"), ("🔐", "Google"), ("🎟️", "token to app")], 60, step=.6), H("a *ticket*, not a key", 520, 130, at=2.0))),
    S("📋", "Check the permission screen. Name and email is normal. Access to your Drive or Gmail needs a good reason.",
      B(0, 1, TILES([("👤", "name, email: ok"), ("📂", "Drive: why?"), ("📧", "Gmail: why?")], 60, step=.4))),
    S("🧹", "You can see and remove any app's access, anytime, in your Google Account security settings.",
      B(0, 1, CHK(["No password shared", "Read permissions", "Remove old apps"], 80, step=1.0))),
))

# 13
T.append(topic(
    "how-apps-work-offline", "How apps keep working without internet",
    ("📴", "No internet,", "app still works?", "g", "How <u>offline mode</u> works", ["local copy", "queue", "sync later"]),
    "How do some apps keep working with no internet? 📴\n\nThey keep a local copy of your data on the phone. When you make changes offline — a note, a message, an edit — they're saved locally and queued. When the connection returns, the app syncs: it sends your changes and fetches anything new. That's why a message shows a clock icon until it's sent.",
    "#apps #offline #productivity #android #iphone",
    S("📴", "No signal on the train, but you can still write notes, and even queue messages. How does that work?",
      B(0, 1, EMO("📴", 60, 220), H("no internet, *still works*", 400, 120, at=.6))),
    S("💾", "Offline friendly apps keep a local copy of your data on the phone itself.",
      B(0, 1, EMO("💾", 40, 200), H("a *local copy*", 330, 150, at=.4))),
    S("📝", "When you make changes offline, they're saved locally, and put in a queue.",
      B(0, 1, TERM(["queued: new note", "queued: message to Riya", "queued: edit doc"], 60, title="waiting to sync"), H("*queued*", 400, 160, at=2.0))),
    S("🔄", "When the internet returns, the app syncs. It sends your changes, and fetches anything new.",
      B(0, 1, FLOW([("📱", "your changes"), ("🔄", "sync"), ("☁️", "server")], 60, step=.6), H("*sync* later", 520, 150, at=2.0))),
    S("🕒", "That's why a WhatsApp message shows a little clock icon, until it's actually sent.",
      B(0, 1, CHK(["Local copy", "Queue changes", "Sync when online"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-live-location-sharing-works", "How live location sharing works",
    ("📍", "Share live location", "— how does it work?", "g", "How <u>live location</u> works", ["GPS updates", "server", "time limit"]),
    "How does live location sharing work? 📍\n\nYour phone checks its position using GPS (and Wi-Fi and mobile towers) and sends updates to the app's server every so often. The server passes them only to the people you chose. Apps like WhatsApp let you share for a set time — 15 minutes, 1 hour or 8 hours — and you can stop sharing anytime.",
    "#livelocation #whatsapp #googlemaps #safety #techtips",
    S("📍", "You share your live location, and your family watches your dot move across the map. Here's how.",
      B(0, 1, EMO("📍", 60, 220), H("a *moving* dot", 400, 150, at=.6))),
    S("🛰️", "Your phone works out its position using GPS, plus Wi Fi and mobile towers.",
      B(0, 1, TILES([("🛰️", "GPS"), ("🛜", "Wi-Fi"), ("🗼", "towers")], 60, step=.4), H("where *am I*?", 440, 150, at=1.4))),
    S("📤", "It sends position updates to the app's server every so often. The server passes them only to people you chose.",
      B(0, 1, FLOW([("📱", "your phone"), ("☁️", "server"), ("👨‍👩‍👧", "chosen people")], 60, step=.6), H("*only* who you pick", 520, 130, at=2.0))),
    S("⏳", "Apps like WhatsApp let you share for a set time. Fifteen minutes, one hour, or eight hours.",
      B(0, 1, TOKS(["15 min", "1 hour", "8 hours"], 60, step=.5), H("a *time limit*", 360, 150, at=1.6))),
    S("✅", "Great for safety on late rides. And you can stop sharing anytime.",
      B(0, 1, CHK(["Share for late rides", "Pick a time limit", "Stop anytime"], 80, step=1.0))),
))

# 15
T.append(topic(
    "how-face-filters-work", "How face filters stick to your face",
    ("🎭", "How do filters", "stick to your face?", "g", "How <u>AR face filters</u> work", ["face detection", "landmarks", "tracking"]),
    "How do Instagram and Snapchat filters stick to your face? 🎭\n\nFirst, the app detects that there's a face in the camera frame. Then it finds dozens of landmark points — eyes, nose, lips, jawline. It tracks those points in every frame as you move, and attaches the effect (glasses, makeup, dog ears) to them, bending it to match your face's angle. All in real time, many times a second.",
    "#instagram #snapchat #ar #filters #techexplained",
    S("🎭", "You turn your head, and the dog ears turn with you. How do filters stick to your face so perfectly?",
      B(0, 1, EMO("🐶", 60, 220), H("they *follow* you", 400, 150, at=.6))),
    S("🙂", "Step one. The app detects that there's a face in the camera frame.",
      B(0, 1, EMO("🙂", 40, 200), H("find the *face*", 330, 150, at=.4))),
    S("📍", "Step two. It finds dozens of landmark points. Eyes, nose, lips, eyebrows and jawline.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("*landmark* points", 360, 150, at=1.4))),
    S("🎯", "Step three. It tracks those points in every frame as you move, and attaches the effect to them.",
      B(0, 1, FLOW([("📍", "track points"), ("🕶️", "attach effect"), ("🔄", "every frame")], 60, step=.6), H("track & *attach*", 520, 150, at=2.0))),
    S("⚡", "It even bends the effect to match your head's angle. All in real time, many times a second.",
      B(0, 1, CHK(["Detect face", "Find landmarks", "Track every frame"], 80, step=1.0))),
))

# 16
T.append(topic(
    "how-synced-lyrics-work", "How music apps sync lyrics to the song",
    ("🎤", "How do lyrics", "move with the song?", "g", "How <u>synced lyrics</u> work", ["timestamps", "line by line", "playback time"]),
    "How do music apps highlight lyrics at exactly the right moment? 🎤\n\nSynced lyrics files include a timestamp for each line (sometimes each word) — for example, [00:12.40] for a line that starts 12.4 seconds into the song. The app reads the current playback time and highlights whichever line matches. The timings are often created by lyrics services and their contributors.",
    "#lyrics #spotify #music #apps #techexplained",
    S("🎤", "The lyrics light up exactly as the singer sings them. How does the app know the timing?",
      B(0, 1, EMO("🎤", 60, 220), H("*perfect* timing", 400, 150, at=.6))),
    S("🕒", "Synced lyrics come with a timestamp for each line. Sometimes even each word.",
      B(0, 1, TERM(["[00:12.40] first line of the song", "[00:16.10] second line", "[00:19.85] third line"], 60, title="lyrics file"), H("*timestamps*", 420, 160, at=2.0))),
    S("▶️", "The app checks the current playback time, many times a second.",
      B(0, 1, NUM(0, 16.1, 60, " s", dec=1, label="playback time", size=220, dur=1.2), H("where are we *now*?", 420, 130, at=1.6))),
    S("💡", "Whichever line's timestamp matches, gets highlighted. That's all it is.",
      B(0, 1, FLOW([("▶️", "playback time"), ("🔍", "match timestamp"), ("💡", "highlight")], 60, step=.6), H("match & *highlight*", 520, 140, at=2.0))),
    S("👥", "Those timings are often created by lyrics services and their contributors, then licensed to music apps.",
      B(0, 1, CHK(["Timestamp per line", "Match playback time", "Made by contributors"], 80, step=1.0))),
))

# 17
T.append(topic(
    "why-emoji-look-different-on-phones", "Why the same emoji looks different on every phone",
    ("😂", "Same emoji,", "different look?", "g", "Why <u>emoji</u> look different", ["Unicode", "code points", "own artwork"]),
    "Why does the same emoji look different on iPhone, Samsung and WhatsApp? 😂\n\nWhen you send an emoji, you're really sending a code — like U+1F602 for 😂 — set by the Unicode Consortium. Each company (Apple, Google, Samsung, Microsoft, WhatsApp and others) draws its own artwork for that code. So the meaning is shared, but the picture depends on the device or app showing it.",
    "#emoji #unicode #iphone #android #funfacts",
    S("😂", "You send an emoji from your iPhone. Your friend on Android sees a slightly different picture. Why?",
      B(0, 1, EMO("😂", 60, 220), H("same emoji, *different look*", 400, 120, at=.6))),
    S("🔢", "When you send an emoji, you're really sending a code. This one is U plus one F six zero two.",
      B(0, 1, H("*U+1F602*", 60, 200), LAB("the code behind 😂", 330, at=.6))),
    S("🏛️", "These codes are set by the Unicode Consortium. So every device agrees on what the code means.",
      B(0, 1, EMO("🏛️", 40, 200), H("set by *Unicode*", 330, 150, at=.4))),
    S("🎨", "But each company draws its own artwork for that code. Apple, Google, Samsung, Microsoft, WhatsApp.",
      B(0, 1, TILES([("🍎", "Apple"), ("🤖", "Google"), ("📱", "Samsung")], 60, step=.4), H("their *own* drawings", 440, 140, at=1.4))),
    S("✅", "So the meaning is shared, but the picture depends on the device. New emoji get added every year.",
      B(0, 1, CHK(["Emoji = a code", "Unicode sets codes", "Companies draw art"], 80, step=1.0))),
))

# 18
T.append(topic(
    "where-do-stories-go-after-24-hours", "Where do Instagram Stories go after 24 hours?",
    ("⏳", "Stories vanish", "after 24 hours… right?", "a", "Where <u>Stories</u> really go", ["hidden", "archive", "highlights"]),
    "Your Instagram Story disappears after 24 hours — but does it really disappear? ⏳\n\nIt disappears from other people's view. But Instagram saves it to your private Story Archive by default, so only you can see it later and add it to Highlights. You can turn archiving off in settings. And remember: anyone could have screenshotted or recorded it while it was live.",
    "#instagram #stories #privacy #socialmedia #instagramtips",
    S("⏳", "Your Instagram Story vanishes after twenty four hours. But does it really disappear?",
      B(0, 1, NUM(0, 24, 60, " hours", label="story lifetime", size=230, dur=1.0), H("then *gone*?", 420, 150, at=1.4))),
    S("🙈", "After twenty four hours, it disappears from other people's view.",
      B(0, 1, EMO("🙈", 40, 200), H("hidden from *others*", 330, 140, at=.4))),
    S("🗄️", "But Instagram saves it to your private story archive by default. Only you can see it.",
      B(0, 1, VS(("others see", "~nothing~", "after 24h", "r"), ("you see", "*archive*", "saved privately", "g"), 60, size=150))),
    S("⭐", "From there, you can add old stories to Highlights on your profile. You can also turn archiving off in settings.",
      B(0, 1, FLOW([("📸", "story"), ("🗄️", "archive"), ("⭐", "highlights")], 60, step=.6), H("archive *→* highlights", 520, 130, at=2.0))),
    S("📸", "And remember, anyone could have screenshotted or recorded it while it was live.",
      B(0, 1, CHK(["Hidden after 24h", "Saved in your archive", "Screenshots are possible"], 80, step=1.0))),
))

# 19
T.append(topic(
    "how-photo-apps-search-your-gallery", "How your gallery finds 'dog' without tags",
    ("🖼️", "Search \"dog\"", "in your gallery", "g", "How <u>photo search</u> works", ["image recognition", "labels", "faces"]),
    "Type \"dog\" or \"beach\" in your photo app and it finds them — even though you never tagged anything. 🖼️\n\nPhoto apps run image-recognition models that label what's in each picture: objects, scenes, text, sometimes faces. Those labels become a searchable index. Depending on the app, this happens on your phone or in the cloud. You can usually turn face grouping on or off in settings.",
    "#googlephotos #iphone #ai #photography #techtips",
    S("🖼️", "Search dog in your photo app, and it finds every dog photo. You never tagged a single one.",
      B(0, 1, BUB("search", "🔍 dog", 60, typed=False), H("*no tags* needed", 400, 140, at=1.0))),
    S("🧠", "Photo apps run image recognition models over your pictures.",
      B(0, 1, EMO("🧠", 40, 200), H("image *recognition*", 330, 140, at=.4))),
    S("🏷️", "They label what's in each photo. Objects, places, scenes, text, and sometimes faces.",
      B(0, 1, TOKS(["dog", "beach", "sunset", "food", "receipt"], 60, step=.3), H("automatic *labels*", 360, 150, at=1.8))),
    S("🔍", "Those labels become a searchable index. So search is just looking up labels, very fast.",
      B(0, 1, FLOW([("🖼️", "photos"), ("🏷️", "labels"), ("🔍", "instant search")], 60, step=.6), H("a *searchable* index", 520, 130, at=2.0))),
    S("⚙️", "Depending on the app, this happens on your phone or in the cloud. Face grouping can usually be turned off in settings.",
      B(0, 1, CHK(["Try: 'receipt' or 'food'", "On-device or cloud", "Face grouping is optional"], 80, step=1.0))),
))

# 20
T.append(topic(
    "why-uploads-lose-quality", "Why your videos look worse after uploading",
    ("📉", "Why does my video", "look worse online?", "a", "Why <u>uploads lose quality</u>", ["re-encoding", "bitrate", "settings"]),
    "Your video looked sharp on your phone, then blurry after uploading. 📉\n\nSocial apps re-encode (compress) every upload to save storage and data, often at a lower bitrate. Busy, fast-moving or dark scenes suffer most. To help: turn on \"Upload at highest quality\" in Instagram settings, upload over Wi-Fi, export in the platform's recommended resolution, and avoid re-uploading downloaded videos.",
    "#instagram #reels #contentcreator #videoediting #creatortips",
    S("📉", "Your video looks sharp on your phone. Then you upload it, and it's blurry. What happened?",
      B(0, 1, VS(("on your phone", "*sharp*", "", "g"), ("after upload", "^blurry^", "", "a"), 60, size=170))),
    S("🗜️", "Social apps re encode, or compress, every upload, to save storage and data for billions of videos.",
      B(0, 1, FLOW([("🎬", "your video"), ("🗜️", "re-encoded"), ("📉", "smaller file")], 60, step=.6), H("*re-encoding*", 520, 150, at=2.0))),
    S("🌃", "Busy, fast moving, or dark scenes suffer most. There's too much detail for the lower bitrate.",
      B(0, 1, LAB("quality loss", 20), BARS([("Still, bright", 20, "g"), ("Fast, busy", 70, "a"), ("Dark, grainy", 85, "r")], 100, show=False), H("detail *costs* bits", 520, 130, at=1.4))),
    S("⚙️", "Fix one: turn on Upload at highest quality, in Instagram's settings. And upload on Wi Fi.",
      B(0, 1, EMO("⚙️", 40, 200), H("*highest quality* setting", 330, 120, at=.4))),
    S("✅", "Fix two: export at the platform's recommended resolution, and never re upload a downloaded video.",
      B(0, 1, CHK(["Highest-quality setting", "Upload on Wi-Fi", "Recommended resolution", "Use the original file"], 80, step=.8))),
))

# 21
T.append(topic(
    "how-whatsapp-backups-work", "Are your WhatsApp backups encrypted?",
    ("💾", "Your chats are encrypted.", "Your backup?", "a", "How <u>WhatsApp backups</u> work", ["Drive / iCloud", "E2E backup", "password"]),
    "WhatsApp chats are end-to-end encrypted — but what about your backup? 💾\n\nBackups are saved to Google Drive (Android) or iCloud (iPhone). WhatsApp offers an optional end-to-end encrypted backup, protected by a password or a 64-digit key that only you know. Turn it on in Settings → Chats → Chat backup. Don't lose that password — without it, the backup can't be restored.",
    "#whatsapp #privacy #backup #encryption #techtips",
    S("💾", "Your WhatsApp chats are end to end encrypted. But where do your backups go, and are they protected?",
      B(0, 1, EMO("💾", 60, 220), H("and your *backup*?", 400, 150, at=.6))),
    S("☁️", "Backups are saved to Google Drive on Android, or iCloud on iPhone.",
      B(0, 1, VS(("Android", "*Google Drive*", "", "g"), ("iPhone", "*iCloud*", "", "g"), 60, size=140))),
    S("🔐", "WhatsApp offers an optional end to end encrypted backup, locked with a password, or a sixty four digit key that only you know.",
      B(0, 1, TILES([("🔑", "password"), ("🔢", "64-digit key")], 60, step=.5, size=280), H("*only you* can unlock", 440, 130, at=1.2))),
    S("⚙️", "Turn it on in settings, chats, chat backup, end to end encrypted backup.",
      B(0, 1, FLOW([("⚙️", "settings"), ("💬", "chats → backup"), ("🔐", "E2E backup on")], 60, step=.6), H("switch it *on*", 520, 150, at=2.0))),
    S("⚠️", "But don't lose that password. Without it, the backup can't be restored. Not even by WhatsApp.",
      B(0, 1, CHK(["Turn on E2E backup", "Save the password safely", "No password = no restore"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
