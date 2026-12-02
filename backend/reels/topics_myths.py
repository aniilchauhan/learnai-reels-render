"""Learn AI Daily — Tech Myth vs Fact: 21 hand-written reels, dark theme.

Each reel: the myth, what's actually true, why, and what to do. Documented facts only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · MYTH vs FACT", end_tag="MYTH, BUSTED",
              end_line="Follow Learn AI Daily for one tech myth busted every day.")
CTA_TAGS = "#learnai #mythvsfact #techmyths"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


def myth(icon, line, text):
    """Opening beat: the myth with a MYTH stamp."""
    return S(icon, line, B(0, 1, EMO(icon, 60, 200), H(text, 330, 120, at=.4), STAMP("myth?", 360, 560, at=1.2)))


T = []

# 1
T.append(topic(
    "myth-charging-overnight-kills-battery", "Does charging overnight ruin your battery?",
    ("🔋", "Charging overnight", "ruins your battery?", "a", "Myth vs fact: <u>overnight charging</u>", ["100% hold", "heat", "optimised charging"]),
    "Does charging your phone overnight ruin the battery? 🔋\n\nMostly a myth. Phones stop pulling full current when they reach 100%, and many now have optimised or adaptive charging that waits near 80% and finishes just before you wake up. The bigger enemy is heat — so don't charge under a pillow, and remove thick cases if it gets hot.",
    "#battery #smartphone #charging #phonetips #iphone",
    myth("🔋", "Charging your phone overnight ruins the battery. Everyone says it. Is it true?", "overnight charging|*ruins* the battery?"),
    S("🛑", "Mostly a myth. When your phone reaches a hundred percent, it stops pulling full current. It doesn't keep stuffing in power.",
      B(0, 1, VS(("myth", "~overcharges~", "all night", "r"), ("fact", "*stops*", "at 100%", "g"), 60, size=105))),
    S("⏰", "Many phones now have optimised or adaptive charging. They wait around eighty percent, and finish just before you usually wake up.",
      B(0, 1, LAB("battery overnight", 20), BARS([("11 pm", 40, "a"), ("2 am · pause", 80, "g"), ("6 am · full", 100, "g")], 100, show=False),
        H("*smart* charging", 520, 150, at=1.4))),
    S("🔥", "The real enemy is heat. A hot battery wears out faster than a full one.",
      B(0, 1, EMO("🔥", 40, 200), H("real enemy: *heat*", 330, 140, at=.4))),
    S("✅", "So charge overnight if you like. Just not under a pillow, and turn on optimised charging.",
      B(0, 1, CHK(["Turn on optimised charging", "Not under a pillow", "Remove thick case if hot"], 80, step=1.0))),
))

# 2
T.append(topic(
    "myth-closing-apps-saves-battery", "Does closing apps save battery?",
    ("📱", "Swiping away apps", "saves battery?", "a", "Myth vs fact: <u>closing apps</u>", ["frozen apps", "relaunch cost", "real drains"]),
    "Do you swipe away all your apps to save battery? 📱\n\nIt usually doesn't help. iPhone and Android pause most background apps automatically. Force-closing means the app has to fully restart next time, which can use more battery than resuming it. Only close an app if it's frozen or misbehaving. Check Battery settings to see what's really draining.",
    "#battery #android #iphone #phonetips #smartphone",
    myth("📱", "Swiping away all your open apps saves battery. Right? Not really.", "closing apps|*saves* battery?"),
    S("⏸️", "Your phone already pauses most background apps automatically. They sit frozen in memory, using almost nothing.",
      B(0, 1, VS(("myth", "~running~", "eating battery", "r"), ("fact", "*paused*", "frozen in memory", "g"), 60, size=150))),
    S("🔁", "Force closing means the app must fully restart next time. That can use more battery than simply resuming it.",
      B(0, 1, VS(("resume", "*fast*", "already loaded", "g"), ("cold restart", "^more work^", "reload everything", "a"), 60, size=140))),
    S("🔍", "Want to know what's really draining? Open battery settings. It shows which apps use the most.",
      B(0, 1, FLOW([("⚙️", "settings"), ("🔋", "battery"), ("📊", "usage by app")], 60, step=.6), H("find the *real* drain", 520, 130, at=2.0))),
    S("✅", "Only close an app if it's frozen or acting weird. Otherwise, leave them.",
      B(0, 1, CHK(["Leave apps open", "Close only if frozen", "Check battery usage"], 80, step=1.0))),
))

# 3
T.append(topic(
    "myth-incognito-makes-you-invisible", "Does incognito mode make you invisible?",
    ("🕶️", "Incognito mode", "hides you online?", "r", "Myth vs fact: <u>incognito</u>", ["local only", "ISP sees", "websites see"]),
    "Think incognito mode makes you invisible online? 🕶️\n\nIt doesn't. Incognito (private browsing) only stops your browser from saving history, cookies and form data on that device. Websites you visit, your internet provider, and your school or office network can still see your activity. It's for privacy from people using the same device — not from the internet.",
    "#incognito #privacy #browser #cybersecurity #techtips",
    myth("🕶️", "Incognito mode makes you invisible on the internet. A lot of people believe this.", "incognito =|*invisible*?"),
    S("💻", "Incognito only stops your browser from saving history, cookies and form data, on that one device.",
      B(0, 1, TILES([("📜", "no history"), ("🍪", "no cookies kept"), ("📝", "no form data")], 60, step=.4), H("only *on your device*", 440, 130, at=1.4))),
    S("👀", "But websites you visit, your internet provider, and your office or college network can still see your activity.",
      B(0, 1, TILES([("🌐", "websites"), ("📡", "internet provider"), ("🏢", "office network")], 60, step=.4), H("they can *still see*", 440, 140, at=1.4))),
    S("🎯", "So it's privacy from people who use the same device. Not privacy from the internet.",
      B(0, 1, VS(("hides from", "*family*", "same device", "g"), ("doesn't hide from", "~internet~", "everyone else", "r"), 60, size=140))),
    S("✅", "Use it for gift shopping, or logging in on a friend's phone. Not for staying anonymous.",
      B(0, 1, CHK(["Shared device: yes", "Gift shopping: yes", "Anonymous: no"], 80, step=1.0))),
))

# 4
T.append(topic(
    "myth-more-megapixels-better-photos", "Do more megapixels mean better photos?",
    ("📸", "200 MP camera =", "better photos?", "a", "Myth vs fact: <u>megapixels</u>", ["sensor size", "processing", "lens"]),
    "Is a 200 MP camera always better than a 50 MP one? 📸\n\nNot necessarily. Megapixels only tell you how many pixels there are, not how good each one is. Sensor size, lens quality and image processing matter a lot — especially in low light. Many high-MP phones combine pixels into one (pixel binning) and save a lower-resolution photo by default anyway.",
    "#camera #smartphone #photography #megapixels #techtips",
    myth("📸", "Two hundred megapixel camera. It must take better photos than fifty megapixels. Right?", "more MP =|*better photos*?"),
    S("🔢", "Megapixels only tell you how many pixels there are. Not how good each pixel is.",
      B(0, 1, VS(("tells you", "*count*", "how many", "g"), ("doesn't tell", "~quality~", "how good", "r"), 60, size=160))),
    S("🔬", "Sensor size, lens quality and image processing matter a lot. Especially in low light.",
      B(0, 1, TILES([("🔲", "sensor size"), ("🔍", "lens"), ("🧠", "processing")], 60, step=.4), H("what *really* matters", 440, 130, at=1.4))),
    S("🧩", "Many high megapixel phones combine four or more pixels into one, called pixel binning, and save a smaller photo by default.",
      B(0, 1, DOTS(8, 4, 60, at=.2), H("*pixel binning*", 340, 150, at=1.4))),
    S("✅", "So compare real sample photos, especially at night. Not just the number on the box.",
      B(0, 1, CHK(["Look at night samples", "Check sensor size", "Ignore MP hype"], 80, step=1.0))),
))

# 5
T.append(topic(
    "myth-macs-cant-get-viruses", "Can Macs and iPhones get malware?",
    ("🍎", "Macs can't get", "viruses?", "r", "Myth vs fact: <u>Mac malware</u>", ["less common", "not immune", "updates"]),
    "\"Macs don't get viruses.\" 🍎\n\nMyth. Macs and iPhones have strong built-in security, and malware on them is less common than on Windows — but they're not immune. Mac malware exists, and phishing, fake apps and scam websites work on any device because they trick the person, not the computer.\n\nKeep software updated and download apps only from trusted sources.",
    "#mac #apple #cybersecurity #malware #iphone",
    myth("🍎", "Macs can't get viruses. You hear it all the time. It's a myth.", "Macs can't get|*viruses*?"),
    S("🛡️", "Apple devices have strong built in security, and malware on them is less common than on Windows.",
      B(0, 1, LAB("how often targeted", 20), BARS([("Windows", 80, "a"), ("Mac", 30, "a")], 100, show=False), H("less common, *not zero*", 420, 130, at=1.4))),
    S("🦠", "But Mac malware does exist. Security companies find new strains every year.",
      B(0, 1, VS(("myth", "~immune~", "can't be hit", "r"), ("fact", "*less common*", "but it happens", "g"), 60, size=140))),
    S("🎣", "And phishing, fake apps and scam websites work on any device. They trick the person, not the computer.",
      B(0, 1, TILES([("🎣", "phishing"), ("📦", "fake apps"), ("🌐", "scam sites")], 60, step=.4), H("they trick *you*", 440, 150, at=1.4))),
    S("✅", "Keep software updated, and download apps only from trusted sources.",
      B(0, 1, CHK(["Install updates", "Trusted app sources", "Think before you click"], 80, step=1.0))),
))

# 6
T.append(topic(
    "myth-5g-harms-health", "Does 5G harm your health?",
    ("📡", "5G spreads disease?", "Here's the science", "g", "Myth vs fact: <u>5G and health</u>", ["radio waves", "non-ionising", "limits"]),
    "Does 5G cause illness? 📡\n\nNo. 5G uses radio waves, like 4G, Wi-Fi and FM radio before it. These are non-ionising — they don't have enough energy to damage DNA. Networks must stay within international exposure limits. The World Health Organization has said viruses cannot travel on radio waves or mobile networks.",
    "#5g #science #mythbusting #health #telecom",
    myth("📡", "Five G towers spread disease and harm your health. Let's look at the science.", "5G harms|*your health*?"),
    S("📻", "5G uses radio waves. The same family as 4G, Wi Fi, and the FM radio we've used for decades.",
      B(0, 1, TILES([("📻", "FM radio"), ("📶", "Wi-Fi"), ("📡", "4G / 5G")], 60, step=.4), H("all *radio waves*", 440, 150, at=1.4))),
    S("⚛️", "Radio waves are non ionising. They don't have enough energy to damage DNA, unlike X rays or strong UV.",
      B(0, 1, VS(("radio waves", "*low energy*", "non-ionising", "g"), ("X-rays / UV", "^high energy^", "ionising", "a"), 60, size=130))),
    S("📏", "Networks must stay within international exposure limits, set well below levels known to cause any effect.",
      B(0, 1, EMO("📏", 40, 200), H("strict *exposure limits*", 330, 130, at=.4))),
    S("🦠", "And the World Health Organization has said viruses cannot travel on radio waves or mobile networks.",
      B(0, 1, CHK(["Radio waves, not radiation", "Below safety limits", "Viruses can't ride 5G"], 80, step=1.0))),
))

# 7
T.append(topic(
    "myth-drain-battery-to-zero", "Should you drain your battery to 0% before charging?",
    ("🪫", "Drain to 0%", "before charging?", "r", "Myth vs fact: <u>battery memory</u>", ["old NiCd", "lithium-ion", "20–80%"]),
    "Should you let your phone die before charging it? 🪫\n\nNo — that advice is from old nickel-cadmium batteries, which had a \"memory effect\". Modern lithium-ion batteries don't. Deep discharges actually stress them more. Topping up whenever you like is fine; many experts say keeping it roughly between 20% and 80% is gentlest.",
    "#battery #smartphone #lithiumion #phonetips #charging",
    myth("🪫", "You should let your phone battery hit zero before charging it. That's old advice.", "drain to *0%*|first?"),
    S("📼", "That tip comes from old nickel cadmium batteries. They had a memory effect, and partial charges could reduce capacity.",
      B(0, 1, EMO("📼", 40, 200), H("from *old* batteries", 330, 140, at=.4))),
    S("🔋", "Modern phones use lithium ion batteries. They don't have that memory effect.",
      B(0, 1, VS(("old NiCd", "^memory^", "needed full drains", "a"), ("lithium-ion", "*no memory*", "charge anytime", "g"), 60, size=140))),
    S("⚠️", "In fact, deep drains to zero stress lithium ion batteries more.",
      B(0, 1, LAB("battery stress", 20), BARS([("Top-ups", 20, "g"), ("Drain to 0%", 85, "r")], 100, show=False), H("zero = *stress*", 420, 150, at=1.4))),
    S("✅", "Charge whenever you like. Keeping it roughly between twenty and eighty percent is gentlest.",
      B(0, 1, CHK(["Top up anytime", "Avoid hitting 0%", "20–80% is gentlest"], 80, step=1.0))),
))

# 8
T.append(topic(
    "myth-full-bars-fast-internet", "Full signal bars but slow internet? Here's why",
    ("📶", "Full bars,", "slow internet?", "a", "Myth vs fact: <u>signal bars</u>", ["signal strength", "congestion", "speed"]),
    "Full signal bars but the internet is crawling? 📶\n\nBars only show how strong the signal from the tower is — not how fast the connection is. If hundreds of people near you are on the same tower (a stadium, a train station), it gets congested and everyone slows down. A weaker signal on a quiet tower can be faster.",
    "#internet #mobiledata #4g #5g #techtips",
    myth("📶", "Full signal bars means fast internet. So why is it so slow right now?", "full bars =|*fast internet*?"),
    S("📡", "Bars only show how strong the signal from the tower is. Not how fast your connection is.",
      B(0, 1, VS(("bars show", "*signal*", "strength", "g"), ("bars don't show", "~speed~", "or congestion", "r"), 60, size=150))),
    S("🏟️", "If hundreds of people near you share the same tower, like at a stadium or a station, it gets congested.",
      B(0, 1, SCATTER("📱", [[120, 60], [260, 140], [420, 40], [560, 150], [700, 50], [840, 140], [350, 260], [650, 270]], 40, size=60),
        H("a *crowded* tower", 400, 140, at=1.2))),
    S("🐢", "The tower's capacity is shared, so everyone slows down, even with full bars.",
      B(0, 1, LAB("speed per person", 20), BARS([("Quiet tower", 85, "g"), ("Crowded tower", 20, "r")], 100, show=False), H("shared = *slower*", 420, 140, at=1.4))),
    S("✅", "A weaker signal on a quiet tower can actually be faster. Run a speed test instead of trusting bars.",
      B(0, 1, CHK(["Run a speed test", "Try Wi-Fi if crowded", "Bars ≠ speed"], 80, step=1.0))),
))

# 9
T.append(topic(
    "myth-defrag-your-ssd", "Should you defragment an SSD?",
    ("💽", "Defrag your SSD", "for speed?", "r", "Myth vs fact: <u>defragmenting</u>", ["HDD", "SSD", "TRIM"]),
    "Still defragmenting your laptop to make it faster? 💽\n\nDefragmenting helped old hard disks (HDDs), whose spinning platters had to physically move to read scattered pieces of files. SSDs have no moving parts, so scattered data reads just as fast — and unnecessary rewriting adds wear. Modern Windows and macOS handle SSD maintenance (TRIM) automatically.",
    "#ssd #laptop #windows #pctips #techtips",
    myth("💽", "Defragment your laptop to make it faster. Good advice once. Not anymore.", "defrag your|*SSD*?"),
    S("💿", "Defragmenting helped old hard disks. Their spinning platters had to physically move to read scattered pieces of a file.",
      B(0, 1, EMO("💿", 40, 200), H("old disks *spin*", 330, 150, at=.4))),
    S("⚡", "SSDs have no moving parts. Scattered data reads just as fast as neatly arranged data.",
      B(0, 1, VS(("hard disk", "^moves^", "defrag helps", "a"), ("SSD", "*instant*", "defrag useless", "g"), 60, size=150))),
    S("✍️", "And SSDs wear a tiny bit with every write. Shuffling files around for no reason just adds wear.",
      B(0, 1, EMO("✍️", 40, 200), H("extra writes = *extra wear*", 330, 120, at=.4))),
    S("✅", "Modern Windows and macOS look after SSDs automatically, using a feature called TRIM. Leave it to them.",
      B(0, 1, CHK(["Don't defrag SSDs", "Let the OS handle it", "Free space helps more"], 80, step=1.0))),
))

# 10
T.append(topic(
    "myth-expensive-hdmi-cables", "Do expensive HDMI cables give a better picture?",
    ("📺", "₹3,000 HDMI cable", "= better picture?", "a", "Myth vs fact: <u>HDMI cables</u>", ["digital signal", "works or not", "spec"]),
    "Do expensive HDMI cables give a sharper picture? 📺\n\nUsually not. HDMI carries a digital signal — the picture either arrives intact, or you see obvious problems like flickering, sparkles or no picture. A cheap cable that meets the right spec (for example, \"High Speed\" or \"Ultra High Speed\" for 4K/8K at high refresh rates) gives the same picture as a gold-plated one. Very long runs are the exception.",
    "#hdmi #tv #gaming #hometheater #techtips",
    myth("📺", "Expensive gold plated HDMI cables give a sharper picture. Shop staff love saying this.", "pricey HDMI =|*better picture*?"),
    S("🔢", "HDMI carries a digital signal. Ones and zeros. The picture either arrives intact, or it doesn't.",
      B(0, 1, TERM(["1 0 1 1 0 1 0 0 1 1 0 1"], 60, title="digital signal"), H("arrives *intact*", 360, 150, at=1.6))),
    S("⚡", "When a cable fails, you don't get a slightly softer picture. You get flicker, sparkles, or no picture at all.",
      B(0, 1, VS(("myth", "~softer~", "slightly worse", "r"), ("fact", "*all or obvious*", "glitches", "g"), 60, size=140))),
    S("🏷️", "What matters is the spec. High Speed, or Ultra High Speed for 4K and 8K at high refresh rates.",
      B(0, 1, TILES([("📺", "High Speed"), ("🎮", "Ultra High Speed")], 60, step=.5, size=280), H("buy the *right spec*", 440, 140, at=1.2))),
    S("✅", "A cheap certified cable gives the same picture as a gold plated one. Very long runs are the exception.",
      B(0, 1, CHK(["Check the spec label", "Skip gold-plated hype", "Long runs: buy better"], 80, step=1.0))),
))

# 11
T.append(topic(
    "myth-microwave-makes-food-radioactive", "Does a microwave make food radioactive?",
    ("☢️", "Microwaved food", "is radioactive?", "r", "Myth vs fact: <u>microwaves</u>", ["non-ionising", "just heat", "containers"]),
    "Does microwaving make food radioactive or \"kill nutrients\"? ☢️\n\nNo. Microwaves are non-ionising radio waves that make water molecules move, producing heat. They don't make food radioactive, and the radiation stops the moment the oven turns off. Because cooking is quick and uses little water, microwaving can preserve some nutrients well.\n\nOne real rule: use microwave-safe containers.",
    "#microwave #kitchen #science #mythbusting #cooking",
    myth("☢️", "Microwaves make food radioactive. Let's settle this one.", "microwaved food is|*radioactive*?"),
    S("📡", "Microwaves are non ionising radio waves. They make water molecules in food move, and that produces heat.",
      B(0, 1, FLOW([("📡", "microwaves"), ("💧", "water moves"), ("🔥", "heat")], 60, step=.6), H("just *heat*", 520, 160, at=2.0))),
    S("🛑", "They don't make food radioactive. And the waves stop the moment the oven switches off.",
      B(0, 1, VS(("myth", "~radioactive~", "", "r"), ("fact", "*just warm*", "", "g"), 60, size=105))),
    S("🥦", "Because cooking is quick and uses little water, microwaving can preserve some nutrients well.",
      B(0, 1, EMO("🥦", 40, 200), H("can *keep* nutrients", 330, 140, at=.4))),
    S("✅", "One real rule: use microwave safe containers, and avoid metal.",
      B(0, 1, CHK(["Microwave-safe containers", "No metal", "Stir for even heat"], 80, step=1.0))),
))

# 12
T.append(topic(
    "myth-deleted-files-are-gone", "Are deleted files really gone?",
    ("🗑️", "Deleted =", "gone forever?", "r", "Myth vs fact: <u>deleting files</u>", ["recoverable", "overwrite", "factory reset"]),
    "Think a deleted file is gone forever? 🗑️\n\nOften it isn't. Deleting usually just marks the space as free; the data can stay until it's overwritten, which is how recovery tools work. Before selling a phone or laptop, use the built-in factory reset with encryption on (default on modern phones), or a proper secure-erase tool.",
    "#datarecovery #privacy #cybersecurity #techtips #phones",
    myth("🗑️", "You deleted a file and emptied the bin. It's gone forever. Is it, though?", "deleted =|*gone forever*?"),
    S("📇", "Deleting usually just marks that space as free. The actual data can sit there, until something new overwrites it.",
      B(0, 1, VS(("you think", "~erased~", "", "r"), ("actually", "*marked free*", "data still there", "g"), 60, size=140))),
    S("🛠️", "That's exactly how file recovery tools bring deleted photos back.",
      B(0, 1, FLOW([("🗑️", "deleted"), ("🛠️", "recovery tool"), ("🖼️", "photo back")], 60, step=.6), H("*recoverable*", 520, 150, at=2.0))),
    S("💸", "So before selling or giving away a phone or laptop, a simple delete is not enough.",
      B(0, 1, EMO("💸", 40, 200), H("selling your phone?", 330, 140, at=.4))),
    S("✅", "Use the built in factory reset, with encryption on, which is default on modern phones. Or a proper secure erase tool.",
      B(0, 1, CHK(["Back up first", "Sign out of accounts", "Factory reset (encrypted)"], 80, step=1.0))),
))

# 13
T.append(topic(
    "myth-magnets-erase-phones", "Can a magnet wipe your phone or bank card?",
    ("🧲", "Magnets wipe", "your phone?", "a", "Myth vs fact: <u>magnets</u>", ["flash storage", "chip cards", "magstripe"]),
    "Can a magnet erase your phone? 🧲\n\nNo — phones store data on flash memory, which everyday magnets can't wipe. That's why magnetic phone mounts and MagSafe accessories exist. The magnetic stripe on the back of some cards can be damaged by strong magnets, but the chip on your card isn't affected.\n\nOne caution: strong magnets can disturb a phone's compass.",
    "#magnets #smartphone #science #mythbusting #techtips",
    myth("🧲", "Keep magnets away from your phone, or it'll be wiped! Let's check.", "magnets wipe|*your phone*?"),
    S("💾", "Phones store data on flash memory. Everyday magnets can't wipe it.",
      B(0, 1, VS(("myth", "~wiped~", "", "r"), ("fact", "*safe*", "flash memory", "g"), 60, size=170))),
    S("🚗", "That's why magnetic car mounts and magnetic phone accessories are everywhere.",
      B(0, 1, TILES([("🚗", "car mounts"), ("🔋", "magnetic chargers"), ("📱", "wallets")], 60, step=.4), H("magnets *everywhere*", 440, 140, at=1.4))),
    S("💳", "Cards are different. A strong magnet can damage the magnetic stripe on the back. But the chip isn't affected.",
      B(0, 1, VS(("magnetic stripe", "^at risk^", "", "a"), ("chip", "*fine*", "", "g"), 60, size=170))),
    S("🧭", "One real effect: strong magnets can confuse your phone's compass. Recalibrating usually fixes it.",
      B(0, 1, CHK(["Phone data: safe", "Card chip: safe", "Stripe: keep away", "Compass: recalibrate"], 80, step=.8))),
))

# 14
T.append(topic(
    "myth-more-ram-always-faster", "Does more RAM always make a phone faster?",
    ("🧠", "16 GB RAM is", "always faster?", "a", "Myth vs fact: <u>RAM</u>", ["enough is enough", "processor", "software"]),
    "Is a phone with more RAM always faster? 🧠\n\nOnly up to a point. RAM is short-term memory that keeps apps ready. Once you have enough for what you do, extra RAM mostly sits empty and doesn't speed things up. Processor, storage speed and software optimisation often matter more. For most people, enough RAM beats the most RAM.",
    "#ram #smartphone #laptop #techtips #gadgets",
    myth("🧠", "More RAM always means a faster phone. Is sixteen GB really better than eight?", "more RAM =|*always faster*?"),
    S("🗂️", "RAM is short term memory. It keeps your open apps ready, so switching between them is instant.",
      B(0, 1, EMO("🗂️", 40, 200), H("RAM = *short-term memory*", 330, 120, at=.4))),
    S("📦", "Once you have enough for what you do, extra RAM mostly sits empty. Empty RAM doesn't make anything faster.",
      B(0, 1, LAB("speed gain", 20), BARS([("Too little → enough", 80, "g"), ("Enough → double", 10, "a")], 100, show=False), H("enough is *enough*", 420, 140, at=1.4))),
    S("⚙️", "Processor, storage speed and software optimisation often matter more.",
      B(0, 1, TILES([("⚙️", "processor"), ("💽", "storage speed"), ("🧩", "software")], 60, step=.4), H("what *really* matters", 440, 130, at=1.4))),
    S("✅", "So buy enough RAM for how you use your phone, not the biggest number on the box.",
      B(0, 1, CHK(["Match RAM to your use", "Check the processor", "Read real reviews"], 80, step=1.0))),
))

# 15
T.append(topic(
    "myth-standby-uses-no-power", "Do plugged-in devices use power when off?",
    ("🔌", "Switched off =", "zero electricity?", "a", "Myth vs fact: <u>standby power</u>", ["standby", "chargers", "smart plugs"]),
    "Does a TV on standby use zero electricity? 🔌\n\nNot quite. Many devices draw a small amount of \"standby\" power when switched off with the remote, to listen for signals, show clocks or stay connected. Each is small, but together they add up over a year. Switching off at the wall, or using a power strip, removes it completely.",
    "#electricity #savemoney #energy #home #techtips",
    myth("🔌", "If the TV is off, it uses no electricity. Almost true. But not quite.", "switched off =|*zero power*?"),
    S("📺", "Many devices switched off with a remote are really on standby. They draw a little power to listen for the remote, show a clock, or stay online.",
      B(0, 1, TILES([("📺", "TV standby"), ("🕹️", "set-top box"), ("🔌", "chargers")], 60, step=.4), H("*standby* power", 440, 150, at=1.4))),
    S("➕", "Each one is small. But a home full of devices left on standby adds up over a whole year.",
      B(0, 1, LAB("yearly standby use", 20), BARS([("One device", 10, "a"), ("Whole home", 70, "a")], 100, show=False), H("it *adds up*", 420, 160, at=1.4))),
    S("🔘", "Switching off at the wall, or using a power strip, removes standby power completely.",
      B(0, 1, FLOW([("📺", "devices"), ("🔘", "power strip"), ("0️⃣", "zero draw")], 60, step=.6), H("off *at the wall*", 520, 150, at=2.0))),
    S("✅", "Easy wins: set top boxes, speakers, and chargers left plugged in.",
      B(0, 1, CHK(["Use a power strip", "Unplug idle chargers", "Off at the wall overnight"], 80, step=1.0))),
))

# 16
T.append(topic(
    "myth-airplane-mode-charges-faster", "Does airplane mode make your phone charge faster?",
    ("✈️", "Airplane mode", "charges faster?", "g", "Myth vs fact: <u>airplane mode</u>", ["radios off", "small gain", "when it helps"]),
    "Does airplane mode make your phone charge faster? ✈️\n\nA little, yes. With mobile data, Wi-Fi and Bluetooth off, the phone uses less power, so more of the charger's energy goes into the battery. The difference is usually small with a fast charger, but noticeable with a slow one or a weak signal (searching for signal uses a lot of power).",
    "#airplanemode #charging #battery #phonetips #smartphone",
    myth("✈️", "Turn on airplane mode, and your phone charges faster. Myth? This one's actually partly true.", "airplane mode =|*faster charge*?"),
    S("📴", "Airplane mode switches off the radios. Mobile data, and usually Wi Fi and Bluetooth.",
      B(0, 1, TILES([("📶", "mobile data"), ("🛜", "Wi-Fi"), ("🔵", "Bluetooth")], 60, step=.4), H("radios *off*", 440, 150, at=1.4))),
    S("🔋", "The phone uses less power, so more of the charger's energy goes into the battery.",
      B(0, 1, VS(("normal", "^phone uses some^", "", "a"), ("airplane", "*more to battery*", "", "g"), 60, size=120))),
    S("📉", "With a fast charger, the gain is small. With a slow charger, or a weak signal, it's more noticeable.",
      B(0, 1, LAB("time saved", 20), BARS([("Fast charger", 15, "a"), ("Slow + weak signal", 50, "g")], 100, show=False), H("*sometimes* helps", 420, 140, at=1.4))),
    S("✅", "Verdict: partly true. Use it when you need a quick top up and don't need calls.",
      B(0, 1, CHK(["Small gain, real", "Best with slow chargers", "You'll miss calls"], 80, step=1.0))),
))

# 17
T.append(topic(
    "myth-using-phone-while-charging", "Is it dangerous to use your phone while charging?",
    ("⚡", "Using phone while", "charging = danger?", "a", "Myth vs fact: <u>charging safety</u>", ["genuine charger", "heat", "fake chargers"]),
    "Is it dangerous to use your phone while it's charging? ⚡\n\nWith a genuine or certified charger and cable, normal use is fine — phones are designed for it. The real risks come from cheap fake chargers without proper safety circuits, damaged cables, and heat (charging under a pillow or gaming hard while charging). If the phone gets very hot, stop and let it cool.",
    "#charging #phonesafety #smartphone #safety #techtips",
    myth("⚡", "Never use your phone while it's charging, it's dangerous! How true is that?", "use while charging|= *danger*?"),
    S("✅", "With a genuine or certified charger and cable, normal use while charging is fine. Phones are designed for it.",
      B(0, 1, VS(("myth", "~dangerous~", "always", "r"), ("fact", "*fine*", "with good chargers", "g"), 60, size=115))),
    S("⚠️", "The real risks are cheap fake chargers without proper safety circuits, and damaged cables.",
      B(0, 1, TILES([("🔌", "fake chargers"), ("🪢", "damaged cables")], 60, step=.5, size=270), H("the *real* risk", 440, 150, at=1.2))),
    S("🔥", "And heat. Heavy gaming while charging, or charging under a pillow, makes the phone run hot.",
      B(0, 1, EMO("🔥", 40, 200), H("watch the *heat*", 330, 150, at=.4))),
    S("🧊", "If your phone gets very hot, stop, unplug it, and let it cool down.",
      B(0, 1, CHK(["Genuine / certified charger", "Replace damaged cables", "Too hot? Unplug & cool"], 80, step=1.0))),
))

# 18
T.append(topic(
    "myth-hackers-only-target-big-companies", "Hackers don't care about normal people? Wrong",
    ("🎯", "\"Hackers won't", "target me\"", "r", "Myth vs fact: <u>who gets hacked</u>", ["automated", "mass phishing", "your accounts"]),
    "\"I'm not important — hackers won't target me.\" 🎯\n\nMost attacks aren't personal. They're automated: bots try leaked passwords on millions of accounts, and phishing messages go out by the million. Your email, social media, UPI and OTPs are valuable — for money, for scams on your contacts, or for access to bigger accounts.\n\nUnique passwords and 2FA stop most of it.",
    "#cybersecurity #hacking #onlinesafety #2fa #privacy",
    myth("🎯", "I'm nobody important. Hackers won't target me. That's exactly what attackers count on.", "hackers won't|*target me*?"),
    S("🤖", "Most attacks aren't personal. They're automated. Bots try leaked passwords on millions of accounts.",
      B(0, 1, NUM(0, 1000000, 60, "", label="accounts tried by a bot", size=170, dur=1.2), H("*automated*", 420, 160, at=1.6))),
    S("📩", "Phishing messages go out by the million. They don't care who you are. Only whether you click.",
      B(0, 1, SCATTER("📩", [[120, 50], [300, 140], [480, 40], [660, 150], [840, 50], [220, 260], [600, 270]], 40, size=70), H("sent to *everyone*", 400, 140, at=1.2))),
    S("💰", "Your email, social media, UPI and OTPs are valuable. For money, or for scamming your contacts.",
      B(0, 1, TILES([("📧", "email"), ("📸", "social"), ("💳", "UPI")], 60, step=.4), H("you *are* valuable", 440, 140, at=1.4))),
    S("✅", "Good news: unique passwords and two factor authentication stop most of these attacks.",
      B(0, 1, CHK(["Unique passwords", "Turn on 2FA", "Don't click unknown links"], 80, step=1.0))),
))

# 19
T.append(topic(
    "myth-rice-fixes-wet-phone", "Should you put a wet phone in rice?",
    ("🍚", "Wet phone?", "Put it in rice?", "r", "Myth vs fact: <u>rice trick</u>", ["Apple says no", "dust", "air dry"]),
    "Dropped your phone in water? Don't reach for the rice. 🍚\n\nApple's own support guide says not to put a wet iPhone in a bag of rice — small rice particles and dust can get inside and cause damage. Instead: switch it off, wipe it, tap it gently with the port facing down to remove water, and leave it to dry in a place with good airflow. Don't use a hair dryer or poke things into the ports.",
    "#phonetips #iphone #android #mythbusting #lifehacks",
    myth("🍚", "Phone fell in water? Everyone says, put it in rice. Apple says don't.", "wet phone →|*bag of rice*?"),
    S("🍎", "Apple's own support guide says not to put a wet iPhone in a bag of rice.",
      B(0, 1, VS(("myth", "~rice fixes it~", "", "r"), ("Apple says", "*don't*", "", "g"), 60, size=150))),
    S("🌾", "Tiny rice particles and starch dust can get into the ports, and cause more damage.",
      B(0, 1, EMO("🌾", 40, 200), H("rice dust gets *inside*", 330, 130, at=.4))),
    S("🫳", "Instead: switch it off, wipe it, and gently tap it with the port facing down, to let water out.",
      B(0, 1, FLOW([("📴", "switch off"), ("🧻", "wipe"), ("👇", "port down, tap")], 60, step=.6), H("do *this* instead", 520, 140, at=2.0))),
    S("💨", "Then leave it to dry somewhere with good airflow. No hair dryer, and nothing poked into the ports.",
      B(0, 1, CHK(["Airflow, not rice", "No hair dryer", "Nothing in the ports", "Wait before charging"], 80, step=.8))),
))

# 20
T.append(topic(
    "myth-bigger-mah-lasts-longer", "Does a bigger battery always last longer?",
    ("🔋", "6000 mAh always", "beats 5000 mAh?", "a", "Myth vs fact: <u>battery size</u>", ["efficiency", "screen", "software"]),
    "Is a 6,000 mAh phone always better on battery than a 5,000 mAh one? 🔋\n\nNot always. mAh is just the tank size. How fast the phone uses it matters too: processor efficiency, screen size and brightness, refresh rate and software tuning. A more efficient phone with a smaller battery can last longer. Check real battery-life tests, not just the number.",
    "#battery #smartphone #mah #gadgets #techtips",
    myth("🔋", "Six thousand mAh beats five thousand mAh. Bigger battery, longer life. Always?", "bigger mAh =|*longer life*?"),
    S("⛽", "mAh is just the size of the tank. It doesn't tell you how fast the phone drinks from it.",
      B(0, 1, VS(("mAh tells", "*tank size*", "", "g"), ("doesn't tell", "~mileage~", "", "r"), 60, size=150))),
    S("⚙️", "Processor efficiency, screen size, brightness, refresh rate and software all change how fast it drains.",
      B(0, 1, TILES([("⚙️", "processor"), ("📱", "screen"), ("🧩", "software")], 60, step=.4), H("the *mileage*", 440, 150, at=1.4))),
    S("🏁", "So an efficient phone with a smaller battery can outlast a bigger, hungrier one.",
      B(0, 1, LAB("hours of use", 20), BARS([("5000 mAh · efficient", 85, "g"), ("6000 mAh · hungry", 70, "a")], 100, show=False), H("efficiency *wins*", 420, 140, at=1.4))),
    S("✅", "Check real battery life tests in reviews, not just the number on the box.",
      B(0, 1, CHK(["Read battery tests", "Check the chip", "mAh is only half"], 80, step=1.0))),
))

# 21
T.append(topic(
    "myth-location-off-means-untracked", "Turning off location stops all tracking? Not quite",
    ("📍", "Location off =", "can't be tracked?", "a", "Myth vs fact: <u>location tracking</u>", ["towers", "IP address", "app permissions"]),
    "Turned off location? You're harder to track — but not invisible. 📍\n\nTurning off GPS/location services stops apps from getting your precise location. But your mobile network still knows which towers your phone connects to, and websites can estimate your rough area from your IP address. Photos may also contain location data.\n\nAlso review which apps can access location at all.",
    "#privacy #location #smartphone #cybersecurity #techtips",
    myth("📍", "I turned off location, so nobody can tell where I am. That's only partly true.", "location off =|*untrackable*?"),
    S("🛰️", "Turning off location stops apps from getting your precise GPS location. That's a real privacy win.",
      B(0, 1, EMO("🛰️", 40, 200), H("apps lose *precise* location", 330, 120, at=.4))),
    S("🗼", "But your mobile network still knows which towers your phone connects to. That's how calls reach you.",
      B(0, 1, FLOW([("📱", "your phone"), ("🗼", "nearby tower"), ("📍", "rough area")], 60, step=.6), H("towers *still know*", 520, 140, at=2.0))),
    S("🌐", "Websites can also estimate your rough area from your IP address. And photos may contain location data.",
      B(0, 1, TILES([("🌐", "IP address"), ("🖼️", "photo data")], 60, step=.5, size=280), H("other *clues*", 440, 150, at=1.2))),
    S("✅", "So turn location off when you don't need it, and review which apps can access it at all.",
      B(0, 1, CHK(["Review app location access", "Use 'only while using'", "Strip location from photos"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
