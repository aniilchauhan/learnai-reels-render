"""Learn AI Daily — How Tech Works, Part 3: 21 hand-written reels, dark theme.

More everyday gadgets and internet basics explained simply.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · HOW TECH WORKS", end_tag="TECH, EXPLAINED",
              end_line="Follow Learn AI Daily for one tech explainer every day.")
CTA_TAGS = "#learnai #howitworks #techexplained"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "how-hard-drives-store-data", "How a hard drive stores data with magnets",
    ("💽", "Data stored", "with magnets", "g", "How <u>hard drives</u> work", ["spinning platters", "magnetic bits", "read head"]),
    "A traditional hard drive (HDD) stores data magnetically on spinning disks. 💽\n\nInside are platters coated with magnetic material, spinning thousands of times a minute (often 5,400 or 7,200 RPM). A read/write head floats just nanometres above the surface on a thin cushion of air, flipping tiny regions' magnetic direction to store 1s and 0s. HDDs are cheap per gigabyte, but slower and more fragile than SSDs because of moving parts.",
    "#harddrive #hdd #computers #tech #howitworks",
    S("💽", "Inside an old style hard drive, there's a spinning disk, and a head floating just above it.",
      B(0, 1, EMO("💽", 60, 220), H("a *spinning* disk", 400, 150, at=.6))),
    S("🌀", "The platters spin thousands of times a minute. Often five thousand four hundred, or seven thousand two hundred RPM.",
      B(0, 1, NUM(0, 7200, 60, " RPM", label="a common desktop speed", size=200, dur=1.0))),
    S("🧲", "They're coated with magnetic material. Tiny regions point one way for one, the other way for zero.",
      B(0, 1, TOKS(["↑ 1", "↓ 0", "↑ 1", "↑ 1", "↓ 0"], 60, step=.3), H("magnetic *bits*", 380, 160, at=1.6))),
    S("✈️", "A read write head floats just nanometres above the surface, on a thin cushion of air.",
      B(0, 1, EMO("✈️", 40, 200), H("*floating* head", 330, 160, at=.4))),
    S("⚖️", "Hard drives are cheap per gigabyte. But slower and more fragile than SSDs, because of moving parts.",
      B(0, 1, VS(("HDD", "*cheap*", "moving parts", "g"), ("SSD", "*fast*", "no moving parts", "g"), 60, size=150))),
))

# 2
T.append(topic(
    "why-usb-c-cables-differ", "Why not all USB-C cables are the same",
    ("🔌", "Same plug,", "different powers", "a", "<u>USB-C</u> explained", ["one shape", "many speeds", "power ratings"]),
    "USB-C is a connector shape — not a guarantee of speed or charging power. 🔌\n\nTwo USB-C cables can look identical but support very different things: some only do slow USB 2.0 data, others support fast data or video; some carry 60 W of power, others up to 240 W (with USB Power Delivery). For fast charging, check that the charger, cable and phone all support the same standard. Check cable labels or specs.",
    "#usbc #charging #tech #gadgets #howitworks",
    S("🔌", "Two USB C cables can look identical, and behave completely differently.",
      B(0, 1, VS(("cable A", "*USB-C*", "", "g"), ("cable B", "*USB-C*", "", "g"), 60, size=150))),
    S("🔺", "USB C is just the shape of the plug. It's reversible, so it fits either way.",
      B(0, 1, EMO("🔺", 40, 200), H("a *shape*, not a speed", 330, 130, at=.4))),
    S("🐢", "Inside, some cables only do slow data. Others support fast data, or even video.",
      B(0, 1, BARS([("Basic cable", 15, "a"), ("Fast data", 70, "g"), ("Top-end", 100, "g")], 60, show=False), H("data *speeds* vary", 380, 140, at=1.0))),
    S("⚡", "Power varies too. Some carry sixty watts. Others up to two hundred and forty watts.",
      B(0, 1, VS(("many cables", "*60 W*", "", "g"), ("high-power", "*up to 240 W*", "", "g"), 60, size=120))),
    S("✅", "For fast charging, the charger, cable and phone must all support the same standard. Check the labels.",
      B(0, 1, CHK(["Shape ≠ speed", "Check power rating", "Match charger + cable + phone"], 80, step=1.0))),
))

# 3
T.append(topic(
    "how-ram-works", "What RAM actually does",
    ("🧠", "What does", "RAM do?", "g", "<u>RAM</u> explained", ["working memory", "very fast", "clears when off"]),
    "RAM is your device's short-term working memory. 🧠\n\nWhen you open an app, it's loaded from storage into RAM, because RAM is much faster to read and write. Storage (SSD) is like a bookshelf; RAM is like your desk — the space where you actively work. More RAM lets more apps stay open without reloading. RAM is volatile: everything in it clears when the power goes off.",
    "#ram #computers #smartphone #tech #howitworks",
    S("🧠", "Your phone says eight GB RAM, and two fifty six GB storage. What's the difference?",
      B(0, 1, VS(("RAM", "*8 GB*", "working memory", "g"), ("storage", "*256 GB*", "long-term", "g"), 60, size=150))),
    S("📚", "Storage is like a bookshelf. It keeps everything, even when the power's off.",
      B(0, 1, EMO("📚", 40, 200), H("storage = *bookshelf*", 330, 140, at=.4))),
    S("🗂️", "RAM is like your desk. When you open an app, it's moved onto the desk, because RAM is much faster.",
      B(0, 1, FLOW([("📚", "storage"), ("➡️", "load"), ("🗂️", "RAM: desk")], 60, step=.6), H("*fast* workspace", 520, 150, at=2.0))),
    S("📱", "More RAM means more apps can stay open, without reloading.",
      B(0, 1, TILES([("💬", "chat"), ("🌐", "browser"), ("🎮", "game")], 60, step=.4), H("stay *open*", 440, 160, at=1.4))),
    S("🔌", "But RAM is volatile. Everything in it clears when the power goes off.",
      B(0, 1, CHK(["RAM = working memory", "Much faster than storage", "Clears when off"], 80, step=1.0))),
))

# 4
T.append(topic(
    "how-esim-works", "How eSIM works without a card",
    ("📲", "A SIM with", "no card", "g", "<u>eSIM</u> explained", ["built-in chip", "download profile", "QR or app"]),
    "An eSIM is a SIM built into your phone, instead of a removable plastic card. 📲\n\nThe phone has an embedded chip that can store one or more mobile network profiles. Your operator gives you a profile to download — usually via a QR code or their app — after verifying your identity. You can switch or add plans without swapping cards. Only request eSIM through official channels, as eSIM swap scams exist.",
    "#esim #smartphone #telecom #tech #india",
    S("📲", "Some phones don't need a SIM card at all. They use an eSIM.",
      B(0, 1, EMO("📲", 60, 220), H("no *card* needed", 400, 150, at=.6))),
    S("🔲", "The SIM is a chip built into the phone, that can store mobile network profiles.",
      B(0, 1, VS(("old SIM", "*plastic card*", "removable", "g"), ("eSIM", "*built-in chip*", "downloadable", "g"), 60, size=120))),
    S("📥", "Your operator gives you a profile to download. Usually through a QR code, or their app, after verifying your identity.",
      B(0, 1, FLOW([("🪪", "verify ID"), ("🔳", "QR / app"), ("📶", "connected")], 60, step=.6), H("*download* your SIM", 520, 140, at=2.0))),
    S("🔁", "You can switch or add plans, without swapping cards.",
      B(0, 1, EMO("🔁", 40, 200), H("easy *switching*", 330, 150, at=.4))),
    S("⚠️", "Only request eSIM through official channels. eSIM swap scams exist.",
      B(0, 1, CHK(["Built-in SIM chip", "Download a profile", "Official channels only"], 80, step=1.0))),
))

# 5
T.append(topic(
    "how-phones-find-you-indoors", "How your phone knows where you are indoors",
    ("📍", "Location", "without GPS", "g", "<u>Indoor location</u> explained", ["Wi-Fi", "towers", "sensors"]),
    "GPS signals are weak indoors, yet your phone can still estimate where you are. 📍\n\nIt uses nearby Wi-Fi networks (their known locations and signal strengths), mobile towers, Bluetooth beacons in some malls and airports, and motion sensors that track your steps and turns. Combining these gives a rough position — sometimes accurate to a few metres. That's also why turning on Wi-Fi scanning can improve location accuracy.",
    "#gps #location #smartphone #tech #howitworks",
    S("📍", "GPS barely works inside buildings. So how does your phone still know where you are?",
      B(0, 1, EMO("🏬", 60, 220), H("indoors, *no GPS*", 400, 150, at=.6))),
    S("📶", "It uses nearby Wi Fi networks. Their known locations, and how strong their signals are.",
      B(0, 1, SCATTER("📶", [[180, 100], [520, 60], [820, 130], [340, 290]], 40, size=90), H("*Wi-Fi* clues", 460, 160, at=1.0))),
    S("🗼", "Mobile towers help too. And in some malls and airports, Bluetooth beacons.",
      B(0, 1, TILES([("📶", "Wi-Fi"), ("🗼", "towers"), ("🔵", "beacons")], 60, step=.4), H("many *signals*", 440, 150, at=1.4))),
    S("👣", "Motion sensors track your steps and turns, filling in the gaps.",
      B(0, 1, FLOW([("📶", "signals"), ("👣", "steps & turns"), ("📍", "best guess")], 60, step=.6), H("*combined*", 520, 170, at=2.0))),
    S("✅", "That's why Wi Fi scanning can improve location accuracy.",
      B(0, 1, CHK(["Wi-Fi positioning", "Towers & beacons", "Motion sensors"], 80, step=1.0))),
))

# 6
T.append(topic(
    "how-power-banks-work", "Why a 10,000 mAh power bank doesn't give 10,000 mAh",
    ("🔋", "Why your power bank", "gives less", "a", "<u>Power bank</u> capacity", ["3.7 V vs 5 V", "conversion loss", "~60–70%"]),
    "A 10,000 mAh power bank won't charge a 5,000 mAh phone twice. 🔋\n\nThe rated capacity is measured at the internal battery's voltage (about 3.7 V), but output is boosted to 5 V or higher for charging — and voltage conversion, heat and cables all lose energy. In practice, many power banks deliver roughly 60–70% of their rated capacity to your phone. Check the \"rated capacity\" printed on the label for a better estimate.",
    "#powerbank #battery #smartphone #tech #howitworks",
    S("🔋", "A ten thousand milliamp hour power bank, and a five thousand milliamp hour phone. Two full charges? Usually not.",
      B(0, 1, VS(("power bank", "*10,000 mAh*", "", "g"), ("phone", "*5,000 mAh*", "", "g"), 60, size=125))),
    S("⚡", "The capacity is measured at the internal battery's voltage, about three point seven volts.",
      B(0, 1, H("*3.7 V*", 60, 240), LAB("inside the power bank", 340, at=.6))),
    S("⬆️", "But it has to boost that to five volts or more, to charge your phone. And conversion loses energy, as heat.",
      B(0, 1, FLOW([("🔋", "3.7 V"), ("⬆️", "boost + heat"), ("📱", "5 V+ out")], 60, step=.6), H("energy *lost*", 520, 160, at=2.0))),
    S("📉", "In practice, many power banks deliver about sixty to seventy percent of their rated capacity.",
      B(0, 1, BARS([("Printed capacity", 100, "g"), ("Delivered to phone", 65, "a")], 60, show=False), H("~*60–70%* usable", 380, 140, at=1.0))),
    S("🏷️", "Look for the rated capacity on the label, for a better estimate.",
      B(0, 1, CHK(["3.7 V vs 5 V", "Conversion losses", "Check rated capacity"], 80, step=1.0))),
))

# 7
T.append(topic(
    "how-dns-works", "How your browser finds any website",
    ("📒", "The internet's", "phone book", "g", "How <u>DNS</u> works", ["name → number", "cached", "milliseconds"]),
    "Computers find each other using numbers (IP addresses), not names. 📒\n\nWhen you type google.com, your device asks a DNS (Domain Name System) server: \"What's the IP address for this name?\" If needed, that server asks others in a chain until it finds the answer, then your browser connects to that address. Answers are cached for a while, so repeat visits are faster. It usually all happens in milliseconds.",
    "#dns #internet #networking #tech #howitworks",
    S("📒", "You type a website name. But computers don't understand names. They need numbers.",
      B(0, 1, VS(("you type", "*google.com*", "", "g"), ("computers need", "*142.250…*", "an IP address", "g"), 60, size=120))),
    S("❓", "So your device asks a DNS server. What's the number for this name?",
      B(0, 1, BUB("your phone", "What's the IP for example.com?", 60), H("the *lookup*", 420, 160, at=1.0))),
    S("🔗", "If it doesn't know, it asks other servers in a chain, until it finds the answer.",
      B(0, 1, FLOW([("❓", "ask"), ("🔗", "chain of servers"), ("🔢", "IP found")], 60, step=.6), H("a *chain* of asks", 520, 150, at=2.0))),
    S("🌐", "Your browser then connects to that address. And loads the site.",
      B(0, 1, EMO("🌐", 40, 200), H("*connected*", 330, 170, at=.4))),
    S("⚡", "Answers are cached for a while, so repeat visits are faster. Usually all in milliseconds.",
      B(0, 1, CHK(["Name → IP address", "Chain of DNS servers", "Cached for speed"], 80, step=1.0))),
))

# 8
T.append(topic(
    "what-is-an-ip-address", "What an IP address actually is",
    ("🏠", "Your device's", "internet address", "g", "<u>IP addresses</u> explained", ["IPv4 / IPv6", "public vs private", "router"]),
    "An IP address is like a postal address for devices on a network. 🏠\n\nIPv4 addresses look like 192.168.1.10; there are only about 4.3 billion, so the newer IPv6 format (much longer) offers vastly more. At home, your router gives each device a private IP, while the outside internet sees your router's single public IP. Your public IP can reveal your approximate area — but not your exact home address.",
    "#ipaddress #internet #networking #tech #howitworks",
    S("🏠", "Every device on the internet needs an address, so data knows where to go. That's an IP address.",
      B(0, 1, EMO("🏠", 60, 220), H("an internet *address*", 400, 140, at=.6))),
    S("🔢", "The older format, IPv4, looks like this. There are only about four point three billion of them.",
      B(0, 1, H("*192.168.1.10*", 60, 170), LAB("ipv4 · ~4.3 billion total", 300, at=.6))),
    S("♾️", "So the newer IPv6 format is much longer, with vastly more addresses.",
      B(0, 1, VS(("IPv4", "*~4.3 billion*", "", "a"), ("IPv6", "*way more*", "trillions+", "g"), 60, size=125))),
    S("📶", "At home, your router gives each device a private address. The internet sees only your router's public one.",
      B(0, 1, FLOW([("📱", "private IPs"), ("📶", "router"), ("🌐", "one public IP")], 60, step=.6), H("*one* face outside", 520, 140, at=2.0))),
    S("📍", "Your public IP can reveal your approximate area. But not your exact home address.",
      B(0, 1, CHK(["Address for devices", "IPv4 & IPv6", "Public vs private"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-mesh-wifi-works", "Why mesh Wi-Fi fixes dead zones",
    ("📶", "Wi-Fi dead", "zones? Mesh it", "g", "<u>Mesh Wi-Fi</u> explained", ["multiple nodes", "one network", "smart handoff"]),
    "Wi-Fi signals weaken through walls and floors, leaving dead zones. 📶\n\nA mesh system uses several units (nodes) placed around your home. They talk to each other and create one network with a single name, so your phone moves between them automatically. Unlike simple range extenders, mesh systems are designed to manage traffic and hand-offs more smoothly. Place nodes in open spots, roughly midway between the router and the dead zone.",
    "#wifi #meshwifi #router #internet #howitworks",
    S("📶", "Great Wi Fi in the living room, nothing in the bedroom? That's a dead zone.",
      B(0, 1, VS(("living room", "*full signal*", "", "g"), ("bedroom", "~no signal~", "", "r"), 60, size=125))),
    S("🧱", "Wi Fi signals weaken as they pass through walls and floors.",
      B(0, 1, EMO("🧱", 40, 200), H("walls *block* Wi-Fi", 330, 140, at=.4))),
    S("🕸️", "A mesh system uses several units, placed around your home. They talk to each other.",
      B(0, 1, FLOW([("📶", "main node"), ("📶", "node 2"), ("📶", "node 3")], 60, step=.6), H("a *mesh* network", 520, 150, at=2.0))),
    S("🚶", "It's one network, with one name. Your phone switches between nodes automatically.",
      B(0, 1, EMO("🚶", 40, 200), H("*seamless* roaming", 330, 150, at=.4))),
    S("📍", "Place nodes in open spots, roughly midway between the router and the dead zone.",
      B(0, 1, CHK(["Multiple nodes", "One network name", "Place them midway"], 80, step=1.0))),
))

# 10
T.append(topic(
    "how-ocr-reads-text", "How your phone copies text from a photo",
    ("🔤", "Copy text", "from any photo", "g", "How <u>OCR</u> works", ["find text", "recognise letters", "copy & translate"]),
    "Your phone can copy text straight from a photo — that's OCR (optical character recognition). 🔤\n\nFirst it detects which parts of the image contain text. Then a machine-learning model recognises the shapes as letters and words, using context to fix unclear characters. Built-in features like Live Text (iPhone) and Google Lens let you copy, search or translate text from photos, screenshots and even live camera view.",
    "#ocr #googlelens #livetext #ai #howitworks",
    S("🔤", "Point your camera at a sign or a page, and copy the text. How does your phone read it?",
      B(0, 1, EMO("🔤", 60, 220), H("reading a *photo*", 400, 150, at=.6))),
    S("🔲", "First, it finds which parts of the image contain text.",
      B(0, 1, EMO("🔲", 40, 200), H("*find* the text", 330, 160, at=.4))),
    S("🤖", "Then a machine learning model recognises the shapes as letters and words. Using context to fix unclear ones.",
      B(0, 1, FLOW([("🖼️", "image"), ("🤖", "recognise shapes"), ("📝", "editable text")], 60, step=.6), H("shapes → *letters*", 520, 140, at=2.0))),
    S("🌐", "Now you can copy it, search it, or translate it.",
      B(0, 1, TILES([("📋", "copy"), ("🔍", "search"), ("🌐", "translate")], 60, step=.4), H("text is *live*", 440, 160, at=1.4))),
    S("📱", "Try Live Text on iPhone, or Google Lens on Android.",
      B(0, 1, CHK(["Detect text areas", "Recognise characters", "Copy / translate"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-optical-mice-work", "How your mouse knows which way it moved",
    ("🖱️", "How does a mouse", "track movement?", "g", "<u>Optical mouse</u> explained", ["tiny camera", "thousands of snaps", "compare"]),
    "An optical mouse has a tiny camera on its underside. 🖱️\n\nA small light (LED or laser) shines on the surface, and the sensor takes thousands of tiny pictures every second. A chip compares each picture with the last one to work out which way the surface texture moved — and how far — then moves your cursor. That's why it can struggle on glass or very shiny surfaces with no texture.",
    "#mouse #computers #tech #gadgets #howitworks",
    S("🖱️", "Under your mouse, there's a tiny camera, taking thousands of photos every second.",
      B(0, 1, EMO("🖱️", 60, 220), H("a tiny *camera*", 400, 150, at=.6))),
    S("💡", "A small light shines on the surface below. The sensor captures its texture.",
      B(0, 1, EMO("💡", 40, 200), H("light on the *surface*", 330, 140, at=.4))),
    S("📸", "It takes thousands of tiny pictures every second.",
      B(0, 1, DOTS(12, 5, 60, at=.2), H("*thousands* per second", 420, 140, at=1.0))),
    S("🔍", "A chip compares each picture with the last one, to see which way the texture moved, and how far.",
      B(0, 1, FLOW([("📸", "frame 1"), ("📸", "frame 2"), ("➡️", "moved right")], 60, step=.6), H("*compare* frames", 520, 150, at=2.0))),
    S("🪞", "That's why mice struggle on glass, or very shiny surfaces with no texture.",
      B(0, 1, CHK(["Tiny camera + light", "Compares frames", "Needs some texture"], 80, step=1.0))),
))

# 12
T.append(topic(
    "how-projectors-work", "How a projector makes a giant picture",
    ("📽️", "How projectors", "make big screens", "g", "<u>Projectors</u> explained", ["bright light", "tiny image", "lens enlarges"]),
    "A projector creates a small, bright image and uses a lens to blow it up onto a wall. 📽️\n\nA powerful light source (lamp, LED or laser) shines through or bounces off a tiny image-forming chip — like an LCD panel or a DLP chip with millions of microscopic tilting mirrors. The lens then magnifies and focuses that image onto the screen. Brightness is measured in lumens; a darker room makes any projector look better.",
    "#projector #hometheater #tech #gadgets #howitworks",
    S("📽️", "A projector turns a tiny image, smaller than your thumbnail, into a giant picture on the wall.",
      B(0, 1, EMO("📽️", 60, 220), H("tiny to *giant*", 400, 160, at=.6))),
    S("💡", "It starts with a powerful light. A lamp, LEDs, or a laser.",
      B(0, 1, TILES([("💡", "lamp"), ("🔦", "LED"), ("🔴", "laser")], 60, step=.4), H("bright *light*", 440, 160, at=1.4))),
    S("🪞", "The light passes through, or bounces off, a tiny chip that forms the image. Some use millions of microscopic tilting mirrors.",
      B(0, 1, VS(("LCD", "*light passes*", "through", "g"), ("DLP", "*tiny mirrors*", "tilt", "g"), 60, size=125))),
    S("🔍", "Then a lens magnifies and focuses that image onto the wall.",
      B(0, 1, FLOW([("💡", "light"), ("🔲", "image chip"), ("🔍", "lens")], 60, step=.6), H("*magnified*", 520, 170, at=2.0))),
    S("🌑", "Brightness is measured in lumens. And a darker room makes any projector look better.",
      B(0, 1, CHK(["Bright light", "Tiny image chip", "Lens enlarges"], 80, step=1.0))),
))

# 13
T.append(topic(
    "what-120hz-refresh-rate-means", "What 120Hz on a phone screen actually means",
    ("📱", "60Hz vs 120Hz:", "what changes?", "g", "Screen <u>refresh rate</u>", ["redraws per second", "smoother scroll", "battery"]),
    "Refresh rate is how many times per second your screen updates its picture. 📱\n\nA 60Hz screen redraws 60 times a second; 120Hz redraws 120 times. That makes scrolling, animations and games look smoother. It can use more battery, so many phones use adaptive refresh rates — dropping lower when the screen shows something still, like reading. You can usually change this in display settings.",
    "#120hz #smartphone #display #gaming #tech",
    S("📱", "Phone ads say one twenty hertz display. What does that actually mean?",
      B(0, 1, H("*120Hz*", 60, 240), LAB("what does it mean?", 340, at=.6))),
    S("🔄", "It's how many times per second the screen updates its picture.",
      B(0, 1, VS(("60Hz", "*60*", "redraws / second", "g"), ("120Hz", "*120*", "redraws / second", "g"), 60, size=180))),
    S("🧈", "More updates make scrolling, animations, and games look smoother.",
      B(0, 1, TILES([("📜", "scrolling"), ("✨", "animations"), ("🎮", "games")], 60, step=.4), H("*smoother*", 440, 170, at=1.4))),
    S("🔋", "But it can use more battery. So many phones use adaptive refresh. Lower when the screen is still.",
      B(0, 1, BARS([("Gaming", 100, "g"), ("Scrolling", 100, "g"), ("Still text", 20, "a")], 60, show=False), H("*adaptive* Hz", 400, 160, at=1.0))),
    S("⚙️", "You can usually change it in display settings.",
      B(0, 1, CHK(["Updates per second", "Smoother motion", "Adaptive saves battery"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-hdr-photos-work", "How HDR photos show both sky and shadows",
    ("🌇", "Bright sky AND", "dark shadows", "g", "How <u>HDR</u> photos work", ["multiple exposures", "merge", "balanced"]),
    "Ever noticed photos where both the bright sky and the dark foreground look good? That's HDR. 🌇\n\nA single exposure struggles with scenes that have very bright and very dark areas. With HDR (High Dynamic Range), the phone quickly captures several frames at different exposures, then combines them — taking detail from the dark frame for highlights and from the bright frame for shadows. Modern phones often do this automatically.",
    "#hdr #photography #smartphone #camera #howitworks",
    S("🌇", "Take a photo against a bright sky, and either the sky is white, or your face is dark. HDR fixes that.",
      B(0, 1, VS(("normal photo", "^sky blown out^", "or face too dark", "a"), ("HDR", "*both look good*", "", "g"), 60, size=115))),
    S("📸", "The phone quickly takes several shots, at different brightness levels.",
      B(0, 1, TOKS(["dark shot", "normal shot", "bright shot"], 60, step=.5), H("*multiple* exposures", 380, 140, at=1.6))),
    S("🧩", "It takes sky detail from the darker shot, and shadow detail from the brighter shot.",
      B(0, 1, FLOW([("🌑", "dark: sky"), ("☀️", "bright: shadows"), ("🧩", "merge")], 60, step=.6), H("best of *each*", 520, 150, at=2.0))),
    S("🖼️", "Then it combines them into one balanced photo.",
      B(0, 1, EMO("🖼️", 40, 200), H("*balanced* result", 330, 150, at=.4))),
    S("🤖", "Modern phones often do this automatically, for every shot.",
      B(0, 1, CHK(["Several exposures", "Merge the best parts", "Often automatic"], 80, step=1.0))),
))

# 15
T.append(topic(
    "how-portrait-mode-blurs-background", "How portrait mode blurs the background",
    ("🧑", "How portrait mode", "blurs the background", "g", "<u>Portrait mode</u> explained", ["depth map", "find edges", "fake blur"]),
    "Real cameras blur backgrounds with big lenses. Phones fake it with software. 🧑\n\nPortrait mode builds a depth map — estimating how far each part of the scene is — using two cameras, depth sensors, or AI that recognises people. It then separates the subject from the background and applies blur to the background, increasing it with distance. That's why hair and glasses edges sometimes look odd.",
    "#portraitmode #photography #smartphone #ai #camera",
    S("🧑", "Big cameras blur the background using large lenses. Your phone fakes it, with software.",
      B(0, 1, EMO("🧑", 60, 220), H("a *software* trick", 400, 150, at=.6))),
    S("🗺️", "First, it builds a depth map. An estimate of how far away each part of the scene is.",
      B(0, 1, BARS([("You (near)", 20, "g"), ("Tree (mid)", 60, "a"), ("Far building", 100, "a")], 60, show=False), H("a *depth* map", 420, 160, at=1.0))),
    S("📷", "It uses two cameras, depth sensors, or AI that recognises people.",
      B(0, 1, TILES([("📷", "dual cameras"), ("📡", "depth sensor"), ("🤖", "AI")], 60, step=.4), H("measuring *depth*", 440, 150, at=1.4))),
    S("✂️", "It separates you from the background, then blurs the background more, the farther away it is.",
      B(0, 1, FLOW([("🗺️", "depth map"), ("✂️", "cut out subject"), ("🌫️", "blur background")], 60, step=.6), H("*fake* blur", 520, 170, at=2.0))),
    S("💇", "That's why hair and glasses edges sometimes look a little odd.",
      B(0, 1, CHK(["Depth map", "Separate subject", "Blur by distance"], 80, step=1.0))),
))

# 16
T.append(topic(
    "optical-vs-digital-zoom", "Optical zoom vs digital zoom",
    ("🔭", "Optical vs", "digital zoom", "g", "<u>Zoom</u> explained", ["lens", "cropping", "hybrid"]),
    "Optical zoom uses lenses to magnify the image before it hits the sensor — so detail is kept. 🔭\n\nDigital zoom just crops and enlarges part of the image, so it gets blurrier the more you zoom. Many phones have telephoto cameras for real optical zoom (like 3x or 5x), and use \"hybrid\" zoom that combines cropping, multiple frames and AI processing in between. For the clearest shots, use the phone's marked zoom levels.",
    "#camera #zoom #smartphone #photography #howitworks",
    S("🔭", "Zoom in on your phone, and sometimes it's sharp, sometimes it's blurry. Here's why.",
      B(0, 1, EMO("🔭", 60, 220), H("sharp or *blurry*?", 400, 150, at=.6))),
    S("🔍", "Optical zoom uses lenses to magnify the image, before it reaches the sensor. Detail is kept.",
      B(0, 1, VS(("optical", "*lens magnifies*", "sharp", "g"), ("digital", "^crops & stretches^", "blurry", "a"), 60, size=115))),
    S("✂️", "Digital zoom just crops part of the image, and stretches it. More zoom, more blur.",
      B(0, 1, EMO("✂️", 40, 200), H("just *cropping*", 330, 150, at=.4))),
    S("📷", "Many phones have telephoto cameras for real optical zoom. Like three x, or five x.",
      B(0, 1, TOKS(["1x", "3x optical", "5x optical", "30x digital"], 60, step=.4), H("marked *levels*", 380, 150, at=1.8))),
    S("🤖", "In between, hybrid zoom mixes cropping, multiple frames, and AI. Use the marked zoom levels for the sharpest shots.",
      B(0, 1, CHK(["Optical: lens", "Digital: crop", "Use marked levels"], 80, step=1.0))),
))

# 17
T.append(topic(
    "how-note-counting-machines-detect-fakes", "How cash counting machines catch fake notes",
    ("💵", "How machines", "catch fake notes", "g", "<u>Note counters</u> explained", ["UV", "magnetic ink", "size check"]),
    "Cash counting machines in banks and shops can do more than count. 💵\n\nMany check several security features at once: ultraviolet (UV) light to see how the paper and printed features react, magnetic sensors to detect magnetic ink in genuine notes, and infrared and size/thickness checks. If a note doesn't match, the machine stops and flags it. Genuine Indian notes also have features you can check yourself, like the security thread and watermark.",
    "#currency #india #rbi #tech #howitworks",
    S("💵", "A cash counting machine counts hundreds of notes in seconds. And can stop on a fake.",
      B(0, 1, EMO("💵", 60, 220), H("catches *fakes*", 400, 160, at=.6))),
    S("🟣", "Ultraviolet light shows how the paper and printed features react. Genuine paper behaves differently.",
      B(0, 1, TILES([("🟣", "UV check"), ("🧲", "magnetic ink"), ("📏", "size/thickness")], 60, step=.4), H("*multiple* checks", 440, 150, at=1.4))),
    S("🧲", "Magnetic sensors detect the magnetic ink used in genuine notes.",
      B(0, 1, EMO("🧲", 40, 200), H("magnetic *ink*", 330, 160, at=.4))),
    S("🛑", "Infrared, size and thickness checks add more layers. If something doesn't match, the machine stops, and flags it.",
      B(0, 1, FLOW([("💵", "note"), ("🔍", "sensors check"), ("🛑", "stop if suspicious")], 60, step=.6), H("*flagged*", 520, 170, at=2.0))),
    S("👀", "You can check some features yourself too. Like the security thread, and the watermark.",
      B(0, 1, CHK(["UV + magnetic + IR", "Size & thickness", "Check thread & watermark"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-metro-cards-work", "How a metro card works with a tap",
    ("🚇", "Tap and go:", "how metro cards work", "g", "<u>Contactless cards</u>", ["antenna coil", "powered by reader", "a few cm"]),
    "Metro cards and many smart cards work with RFID/NFC — and they don't contain a battery. 🚇\n\nThe card has a tiny chip and an antenna coil. When you tap it near the gate's reader, the reader's electromagnetic field powers the chip, and they exchange data — like your balance or pass details — in a fraction of a second. It only works within a few centimetres, which helps prevent accidental reads. Many metros now also accept contactless bank cards (like NCMC).",
    "#metro #nfc #rfid #india #howitworks",
    S("🚇", "Tap your metro card, the gate opens. But the card has no battery. How does it work?",
      B(0, 1, EMO("🚇", 60, 220), H("no *battery*?", 400, 160, at=.6))),
    S("🌀", "Inside the card is a tiny chip, and an antenna coil around the edge.",
      B(0, 1, VS(("inside", "*chip*", "", "g"), ("around edge", "*antenna coil*", "", "g"), 60, size=140))),
    S("⚡", "The gate's reader creates an electromagnetic field. That field powers the chip.",
      B(0, 1, FLOW([("📡", "reader field"), ("🌀", "coil"), ("⚡", "chip wakes")], 60, step=.6), H("powered by the *reader*", 520, 130, at=2.0))),
    S("💳", "They exchange data, like your balance, in a fraction of a second.",
      B(0, 1, EMO("💳", 40, 200), H("*instant* exchange", 330, 150, at=.4))),
    S("📏", "It only works within a few centimetres. And many metros now accept contactless bank cards too.",
      B(0, 1, CHK(["Chip + antenna", "Powered by reader", "Works at a few cm"], 80, step=1.0))),
))

# 19
T.append(topic(
    "how-infrared-thermometers-work", "How a forehead thermometer works without touching",
    ("🌡️", "Temperature", "without touching", "g", "<u>Infrared thermometers</u>", ["heat radiation", "sensor", "distance matters"]),
    "Everything warm gives off invisible infrared radiation — including your body. 🌡️\n\nAn infrared (IR) thermometer has a lens that focuses that radiation onto a sensor (a thermopile), which turns it into an electrical signal and then a temperature reading. Forehead and ear models adjust for body readings. Accuracy depends on distance, sweat, and room temperature — follow the instructions, and for medical concerns, consult a doctor.",
    "#thermometer #infrared #health #science #howitworks",
    S("🌡️", "A thermometer that reads your temperature without touching you. How?",
      B(0, 1, EMO("🌡️", 60, 220), H("no *touch* needed", 400, 150, at=.6))),
    S("🔴", "Everything warm gives off invisible infrared radiation. Including your body.",
      B(0, 1, WAVE(120, "infrared radiation", amp=50), H("invisible *heat*", 440, 150, at=1.0))),
    S("🔍", "A lens focuses that radiation onto a sensor, which turns it into an electrical signal.",
      B(0, 1, FLOW([("🔴", "infrared"), ("🔍", "lens"), ("📟", "sensor")], 60, step=.6), H("heat → *signal*", 520, 160, at=2.0))),
    S("🔢", "That signal becomes a temperature reading. Forehead models adjust it for body readings.",
      B(0, 1, H("*36.8 °C*", 60, 220), LAB("example reading", 340, at=.6))),
    S("⚠️", "Distance, sweat and room temperature affect accuracy. Follow the instructions, and consult a doctor for medical concerns.",
      B(0, 1, CHK(["Reads infrared", "Lens + sensor", "Follow instructions"], 80, step=1.0))),
))

# 20
T.append(topic(
    "how-mobile-hotspot-works", "How your phone becomes a Wi-Fi router",
    ("📡", "Your phone,", "a Wi-Fi router", "g", "<u>Mobile hotspot</u> explained", ["4G/5G in", "Wi-Fi out", "battery & data"]),
    "Turning on a hotspot makes your phone act like a mini Wi-Fi router. 📡\n\nIt receives internet over mobile data (4G/5G) and shares it by broadcasting its own Wi-Fi network. Other devices connect with the password, and the phone routes their traffic through its mobile connection. It drains battery faster and uses your data quickly — laptops can download big updates in the background. Use a strong password.",
    "#hotspot #mobiledata #wifi #smartphone #howitworks",
    S("📡", "Turn on your phone's hotspot, and it becomes a tiny Wi Fi router.",
      B(0, 1, EMO("📡", 60, 220), H("a pocket *router*", 400, 150, at=.6))),
    S("📶", "It receives internet through mobile data, four G or five G.",
      B(0, 1, FLOW([("🗼", "4G / 5G in"), ("📱", "your phone"), ("📶", "Wi-Fi out")], 60, step=.6), H("in, then *out*", 520, 160, at=2.0))),
    S("💻", "Then it broadcasts its own Wi Fi. Other devices connect with the password, and share that connection.",
      B(0, 1, TILES([("💻", "laptop"), ("📱", "tablet"), ("📺", "TV")], 60, step=.4), H("devices *share*", 440, 150, at=1.4))),
    S("🔋", "It drains battery faster. And laptops may download big updates in the background, using lots of data.",
      B(0, 1, VS(("battery", "^drains faster^", "", "a"), ("data", "^used quickly^", "", "a"), 60, size=125))),
    S("🔒", "Use a strong password, and turn it off when you're done.",
      B(0, 1, CHK(["Mobile data in", "Wi-Fi out", "Strong password"], 80, step=1.0))),
))

# 21
T.append(topic(
    "why-hot-phones-slow-down", "Why your phone slows down when it gets hot",
    ("🔥", "Hot phone =", "slow phone", "a", "<u>Thermal throttling</u>", ["heat", "lower speed", "protect chip"]),
    "Phones slow down on purpose when they get too hot. 🔥\n\nProcessors produce heat when working hard — gaming, video recording, fast charging, or sitting in the sun. To protect the chip and battery, the phone reduces processor speed (thermal throttling), dims the screen, or pauses charging. To avoid it: remove thick cases while gaming, keep it out of direct sunlight, and avoid heavy use while fast charging.",
    "#smartphone #gaming #battery #tech #howitworks",
    S("🔥", "Playing a game, and your phone gets hot, then laggy? That slowdown is on purpose.",
      B(0, 1, EMO("🔥", 60, 220), H("slow *on purpose*", 400, 150, at=.6))),
    S("⚙️", "Processors produce heat when they work hard. Gaming, recording video, fast charging, or sitting in the sun.",
      B(0, 1, TILES([("🎮", "gaming"), ("🎥", "4K video"), ("☀️", "sun")], 60, step=.4), H("heat *sources*", 440, 150, at=1.4))),
    S("🐢", "To protect the chip and battery, the phone lowers its processor speed. It's called thermal throttling.",
      B(0, 1, FLOW([("🔥", "too hot"), ("🐢", "slow chip"), ("🛡️", "protected")], 60, step=.6), H("*thermal* throttling", 520, 140, at=2.0))),
    S("🔅", "It may also dim the screen, or pause charging.",
      B(0, 1, VS(("cool phone", "*full speed*", "", "g"), ("hot phone", "^throttled^", "dim, slow", "a"), 60, size=130))),
    S("✅", "Remove thick cases while gaming, avoid direct sun, and avoid heavy use while fast charging.",
      B(0, 1, CHK(["Heat → slowdown", "Protects the phone", "Keep it cool"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
