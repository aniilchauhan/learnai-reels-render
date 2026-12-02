"""Learn AI Daily — Brand Stories: 21 hand-written reels, finance-blue theme.

Origin stories, names and logos of famous tech and consumer brands. Only well-documented facts; where a story is
a popular myth, the reel says so.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="finance-blue", header="LEARN AI DAILY · BRAND STORIES", end_tag="BRANDS, DECODED",
              end_line="Follow Learn AI Daily for one brand story every day.")
CTA_TAGS = "#learnai #brandstory #business"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


def year(y, what, line=""):
    return B(0, 1, LAB(line, 40), H(f"*{y}*", 100, 260), H(what, 420, 140, at=1.0))


T = []

# 1
T.append(topic(
    "google-name-from-googol", "Google's name comes from a giant number",
    ("🔢", "Google is named", "after a number", "g", "The <u>googol</u> story", ["1 + 100 zeros", "BackRub", "1998"]),
    "Google's name comes from a number. 🔢\n\nA googol is 1 followed by 100 zeros — a nod to the huge amount of information the founders wanted to organise. The search engine was first called BackRub, because it analysed backlinks. Google's own story says the spelling \"Google\" came from a playful take on googol. The company was founded in 1998.",
    "#google #startup #techhistory #branding #facts",
    S("🔢", "Google's name isn't a made up word. It comes from a gigantic number.",
      B(0, 1, EMO("🔢", 60, 220), H("named after a *number*", 400, 130, at=.6))),
    S("💯", "A googol is one, followed by one hundred zeros.",
      B(0, 1, H("1 *followed by 100 zeros*", 60, 120), DOTS(20, 5, 280, at=.6))),
    S("📚", "It was a nod to the huge amount of information on the web, that the founders wanted to organise.",
      B(0, 1, EMO("🌐", 40, 200), H("*organise* the web", 330, 150, at=.4))),
    S("🔙", "Before that, the search engine was called BackRub, because it analysed backlinks between pages.",
      B(0, 1, VS(("first name", "^BackRub^", "", "a"), ("then", "*Google*", "", "g"), 60, size=125))),
    S("🚀", "The spelling became Google, and the company was founded in nineteen ninety eight.",
      year(1998, "*Google* is founded", "the company")),
))

# 2
T.append(topic(
    "amazon-was-almost-cadabra", "Amazon was almost called Cadabra",
    ("📦", "Amazon was almost", "called Cadabra", "a", "Why it became <u>Amazon</u>", ["Cadabra", "cadaver?", "A to Z"]),
    "Amazon was almost called Cadabra — as in abracadabra. 📦\n\nJeff Bezos founded the company in 1994. A lawyer reportedly misheard Cadabra as \"cadaver\", so Bezos changed it. He picked Amazon after the world's largest river by volume — big, like the store he imagined — and it started with A. It began by selling books online.",
    "#amazon #jeffbezos #startup #branding #business",
    S("📦", "One of the biggest companies on Earth was almost named Cadabra. As in abracadabra.",
      B(0, 1, EMO("📦", 60, 220), H("almost *Cadabra*", 400, 150, at=.6))),
    S("🧙", "Jeff Bezos founded the company in nineteen ninety four, and liked the magic sounding name.",
      year(1994, "the name: *Cadabra*", "the start")),
    S("⚰️", "But a lawyer reportedly misheard it on the phone, as cadaver. A dead body. Not great for a store.",
      B(0, 1, BUB("lawyer", "Cadaver? 😬", 60, color="r"), H("~misheard~", 420, 160, at=1.0))),
    S("🌊", "So he chose Amazon. The world's largest river by volume, big like the store he imagined. And it starts with A.",
      B(0, 1, TILES([("🌊", "huge river"), ("🅰️", "starts with A"), ("📈", "think big")], 60, step=.4), H("*Amazon*", 440, 180, at=1.4))),
    S("📚", "And it started by selling just one thing online. Books.",
      B(0, 1, EMO("📚", 40, 200), H("it began with *books*", 330, 140, at=.4))),
))

# 3
T.append(topic(
    "nokia-started-as-paper-mill", "Nokia started as a paper mill",
    ("🌲", "Nokia started", "making paper", "g", "Nokia's <u>surprising start</u>", ["1865", "paper mill", "rubber boots"]),
    "Before phones, Nokia made paper. 🌲\n\nIn 1865, Fredrik Idestam started a wood-pulp mill in Finland; the company later took its name from the town of Nokia. Over the decades, the wider Nokia group also made rubber products like boots and tyres, and cables — before becoming one of the world's biggest mobile phone makers. Today, Nokia focuses mainly on network equipment.",
    "#nokia #techhistory #finland #business #branding",
    S("🌲", "Nokia was once the king of mobile phones. But it started by making something very different. Paper.",
      B(0, 1, EMO("🌲", 60, 220), H("it started with *paper*", 400, 130, at=.6))),
    S("🏭", "In eighteen sixty five, Fredrik Idestam started a wood pulp mill in Finland.",
      year(1865, "a *paper* mill in Finland", "the start")),
    S("📍", "The company later took its name from the town of Nokia, beside a river.",
      B(0, 1, EMO("📍", 40, 200), H("named after a *town*", 330, 140, at=.4))),
    S("🥾", "Over the decades, the Nokia group also made rubber boots, tyres, and cables.",
      B(0, 1, TILES([("📄", "paper"), ("🥾", "rubber boots"), ("🔌", "cables")], 60, step=.4), H("then *phones*", 440, 160, at=1.4))),
    S("📡", "Then came mobile phones. Today, Nokia focuses mainly on network equipment.",
      B(0, 1, FLOW([("📄", "paper"), ("📱", "phones"), ("📡", "networks")], 60, step=.6), H("always *reinventing*", 520, 130, at=2.0))),
))

# 4
T.append(topic(
    "samsung-started-selling-groceries", "Samsung started by selling dried fish",
    ("🐟", "Samsung started", "selling dried fish", "g", "Samsung's <u>first business</u>", ["1938", "three stars", "trading"]),
    "Samsung's first business wasn't electronics — it was groceries. 🐟\n\nLee Byung-chul founded Samsung in 1938 in Daegu, Korea, as a small trading company dealing in dried fish, vegetables and noodles. The name means \"three stars\" in Korean. Electronics came decades later, in 1969.",
    "#samsung #korea #business #branding #techhistory",
    S("🐟", "Samsung makes phones, TVs and chips. But its first business was dried fish.",
      B(0, 1, EMO("🐟", 60, 220), H("it began with *dried fish*", 400, 120, at=.6))),
    S("🏪", "Lee Byung chul founded Samsung in nineteen thirty eight, in Daegu, Korea, as a small trading company.",
      year(1938, "a small *trading* shop", "the start")),
    S("🥬", "It dealt in dried fish, vegetables, and noodles.",
      B(0, 1, TILES([("🐟", "dried fish"), ("🥬", "vegetables"), ("🍜", "noodles")], 60, step=.4), H("*groceries*", 440, 170, at=1.4))),
    S("⭐", "And the name? Samsung means three stars, in Korean. Big, many, and powerful, forever.",
      B(0, 1, H("*⭐ ⭐ ⭐*", 60, 200), LAB("samsung = three stars", 320, at=.6))),
    S("📺", "Samsung Electronics only started in nineteen sixty nine. Three decades later.",
      year(1969, "*electronics* begin", "much later")),
))

# 5
T.append(topic(
    "nintendo-started-with-playing-cards", "Nintendo is over 130 years old",
    ("🎴", "Nintendo started", "in 1889", "g", "Nintendo's <u>card</u> origins", ["hanafuda", "Kyoto", "1889"]),
    "Nintendo was founded in 1889 — more than 130 years ago. 🎴\n\nFusajiro Yamauchi started it in Kyoto to make hanafuda, traditional Japanese playing cards, by hand. For decades it was a card company; it tried other businesses before finding success with toys, then electronic games like Game & Watch in 1980 and the NES/Famicom in 1983.",
    "#nintendo #gaming #japan #techhistory #branding",
    S("🎴", "Nintendo was founded before Mario, before video games, even before electricity reached most homes.",
      B(0, 1, EMO("🎴", 60, 220), H("older than *video games*", 400, 130, at=.6))),
    S("🏯", "In eighteen eighty nine, Fusajiro Yamauchi started it in Kyoto, Japan.",
      year(1889, "*Nintendo* is founded", "kyoto, japan")),
    S("🃏", "It made hanafuda. Traditional Japanese playing cards, painted by hand.",
      B(0, 1, EMO("🎴", 40, 200), H("hand-made *playing cards*", 330, 130, at=.4))),
    S("🧸", "For decades it was a card company. Then toys. Then electronic games.",
      B(0, 1, FLOW([("🎴", "cards"), ("🧸", "toys"), ("🎮", "video games")], 60, step=.6), H("a long *road*", 520, 150, at=2.0))),
    S("🍄", "Game and Watch came in nineteen eighty, and the Famicom, or NES, in nineteen eighty three.",
      year(1983, "*Famicom / NES*", "the game changer")),
))

# 6
T.append(topic(
    "apple-logo-bite-story", "Why the Apple logo has a bite",
    ("🍎", "Why does the Apple logo", "have a bite?", "g", "The <u>bite</u> explained", ["not Turing", "not a cherry", "Rob Janoff"]),
    "Why is there a bite in the Apple logo? 🍎\n\nA popular myth links it to Alan Turing — but the logo's designer, Rob Janoff, has said that wasn't the inspiration. He added the bite for scale, so the shape would read clearly as an apple and not a cherry or tomato. Apple's very first logo (1976) was a detailed drawing of Isaac Newton under a tree.",
    "#apple #logo #design #branding #myths",
    S("🍎", "The Apple logo has a bite taken out of it. There's a famous story about why. It's probably wrong.",
      B(0, 1, EMO("🍎", 60, 220), H("why the *bite*?", 400, 160, at=.6))),
    S("❓", "A popular myth says the bite honours computer pioneer Alan Turing.",
      B(0, 1, H("Alan Turing tribute?", 60, 120), STAMP("myth?", 700, 260, at=1.0))),
    S("🎨", "But the logo's designer, Rob Janoff, has said that wasn't the inspiration.",
      B(0, 1, EMO("🎨", 40, 200), H("the designer *said no*", 330, 140, at=.4))),
    S("🍒", "He added the bite for scale. So the shape reads as an apple, and not a cherry or tomato.",
      B(0, 1, VS(("no bite", "^🍒?^", "cherry? tomato?", "a"), ("with bite", "*🍎*", "clearly an apple", "g"), 60))),
    S("🌳", "Fun fact: Apple's very first logo was a detailed drawing of Isaac Newton, under a tree.",
      year(1976, "Newton under a *tree*", "first logo")),
))

# 7
T.append(topic(
    "amazon-logo-a-to-z-arrow", "The hidden message in Amazon's logo",
    ("😊", "Amazon's smile", "hides a message", "g", "The <u>A to Z</u> arrow", ["smile", "arrow", "everything"]),
    "Look closely at Amazon's logo. 😊\n\nThe orange swoosh looks like a smile — but it's also an arrow pointing from the \"a\" to the \"z\". The message: Amazon sells everything from A to Z. Two ideas, one curve: happy customers and a huge selection.",
    "#amazon #logo #design #branding #hiddendetails",
    S("😊", "Amazon's logo has a smile. But look again. It's hiding a second message.",
      B(0, 1, EMO("😊", 60, 220), H("look *again*", 400, 160, at=.6))),
    S("➡️", "The orange curve is also an arrow. It starts under the a.",
      B(0, 1, H("a *———→* z", 60, 170), LAB("follow the curve", 320, at=.6))),
    S("🅰️", "And it points to the z.",
      B(0, 1, VS(("starts at", "*A*", "", "g"), ("ends at", "*Z*", "", "g"), 60, size=200))),
    S("🛒", "The message: Amazon sells everything, from A to Z.",
      B(0, 1, EMO("🛒", 40, 200), H("everything *A to Z*", 330, 140, at=.4))),
    S("💡", "One curve, two ideas. Happy customers, and a huge selection.",
      B(0, 1, TILES([("😊", "a smile"), ("➡️", "an arrow"), ("🛒", "A to Z")], 60, step=.4), H("*clever* design", 440, 150, at=1.4))),
))

# 8
T.append(topic(
    "fedex-logo-hidden-arrow", "The hidden arrow in the FedEx logo",
    ("➡️", "There's a hidden arrow", "in FedEx's logo", "g", "FedEx's <u>negative space</u>", ["E and x", "speed", "1994"]),
    "Once you see it, you can't unsee it. ➡️\n\nIn the FedEx logo, the white space between the \"E\" and the \"x\" forms an arrow — suggesting speed and forward movement. It was designed by Lindon Leader in 1994 and is one of the most famous examples of negative space in design.",
    "#fedex #logo #design #branding #negativespace",
    S("➡️", "There's an arrow hidden in the FedEx logo. Once you see it, you can never unsee it.",
      B(0, 1, EMO("👀", 60, 220), H("a *hidden* arrow", 400, 150, at=.6))),
    S("🔍", "Look at the white space between the capital E, and the small x.",
      B(0, 1, H("Fed*E→x*", 60, 220), LAB("the gap between E and x", 360, at=.6))),
    S("⚡", "It forms an arrow, pointing forward. Speed and direction, for a delivery company.",
      B(0, 1, TILES([("➡️", "forward"), ("⚡", "speed"), ("📦", "delivery")], 60, step=.4), H("the *message*", 440, 150, at=1.4))),
    S("✏️", "It was designed by Lindon Leader, in nineteen ninety four.",
      year(1994, "the *arrow* logo", "designed")),
    S("🎨", "Designers call this negative space. Using the empty parts to say something.",
      B(0, 1, EMO("🎨", 40, 200), H("*negative* space", 330, 150, at=.4))),
))

# 9
T.append(topic(
    "toyota-started-making-looms", "Toyota started by making weaving machines",
    ("🧵", "Toyota began", "with looms", "g", "From <u>looms</u> to cars", ["Sakichi Toyoda", "1937", "Toyoda → Toyota"]),
    "Before cars, Toyota's founders made weaving machines. 🧵\n\nSakichi Toyoda invented automatic looms; his company Toyoda Automatic Loom Works was founded in 1926. His son Kiichiro started a car department there, which became Toyota Motor Co. in 1937. The name changed from Toyoda to Toyota — said to sound clearer and be written with eight strokes in Japanese katakana, a lucky number.",
    "#toyota #japan #cars #business #branding",
    S("🧵", "The world's biggest car maker, Toyota, started out making machines for weaving cloth.",
      B(0, 1, EMO("🧵", 60, 220), H("it began with *looms*", 400, 140, at=.6))),
    S("⚙️", "Sakichi Toyoda invented automatic looms. His company was Toyoda Automatic Loom Works.",
      B(0, 1, H("*Toyoda* Automatic Loom Works", 60, 110), LAB("founded 1926", 320, at=.6))),
    S("🚗", "His son Kiichiro started a car department inside the loom company.",
      B(0, 1, FLOW([("🧵", "looms"), ("🔧", "car dept"), ("🚗", "Toyota")], 60, step=.6), H("a *son's* idea", 520, 150, at=2.0))),
    S("🏭", "It became Toyota Motor Company, in nineteen thirty seven.",
      year(1937, "*Toyota* Motor Co.", "a car company")),
    S("8️⃣", "Toyoda became Toyota. Said to sound clearer, and in Japanese, it's written in eight strokes. A lucky number.",
      B(0, 1, VS(("family name", "^Toyoda^", "", "a"), ("brand", "*Toyota*", "8 strokes", "g"), 60, size=120))),
))

# 10
T.append(topic(
    "lego-means-play-well", "What 'LEGO' actually means",
    ("🧱", "LEGO is short", "for 2 Danish words", "g", "The meaning of <u>LEGO</u>", ["leg godt", "play well", "1932"]),
    "LEGO's name is short for two Danish words: \"leg godt\" — play well. 🧱\n\nOle Kirk Christiansen, a carpenter in Billund, Denmark, started making wooden toys in 1932, and named the company LEGO in 1934. Plastic bricks came in 1949, and the interlocking brick design used today was patented in 1958.",
    "#lego #toys #denmark #branding #facts",
    S("🧱", "LEGO isn't just a name. It's a message, hidden in two Danish words.",
      B(0, 1, EMO("🧱", 60, 220), H("a hidden *meaning*", 400, 150, at=.6))),
    S("🇩🇰", "Leg godt. In Danish, it means play well.",
      B(0, 1, VS(("danish", "*LEg GOdt*", "", "g"), ("english", "*play well*", "", "g"), 60, size=110))),
    S("🪵", "A carpenter, Ole Kirk Christiansen, started making wooden toys in Denmark in nineteen thirty two.",
      year(1932, "*wooden* toys", "the start")),
    S("🔷", "Plastic bricks came in nineteen forty nine. Then the modern interlocking brick, in nineteen fifty eight.",
      B(0, 1, FLOW([("🪵", "wood 1932"), ("🔷", "plastic 1949"), ("🧱", "brick 1958")], 60, step=.6), H("the *evolution*", 520, 150, at=2.0))),
    S("✅", "So every time you build with LEGO, the name is telling you: play well.",
      B(0, 1, EMO("🧱", 40, 200), H("*play well*", 330, 170, at=.4))),
))

# 11
T.append(topic(
    "starbucks-named-after-moby-dick", "Starbucks is named after a book character",
    ("📖", "Starbucks is named", "after a novel", "g", "The <u>Moby-Dick</u> link", ["Starbuck", "siren", "1971"]),
    "Starbucks takes its name from a novel. 📖\n\nThe first store opened in Seattle in 1971. The name comes from Starbuck, the first mate in Herman Melville's classic Moby-Dick — a seafaring name for a port city. The logo's twin-tailed siren is also a sea myth. At first, the store sold coffee beans and equipment, not drinks.",
    "#starbucks #coffee #branding #books #business",
    S("📖", "Starbucks is named after a character in a famous novel. And it has nothing to do with stars.",
      B(0, 1, EMO("📖", 60, 220), H("named after a *character*", 400, 130, at=.6))),
    S("🐋", "The book is Moby Dick, about a whale hunt. Starbuck is the ship's first mate.",
      B(0, 1, VS(("the book", "*Moby-Dick*", "", "g"), ("the character", "*Starbuck*", "first mate", "g"), 60, size=110))),
    S("⚓", "The first store opened in Seattle, a port city, in nineteen seventy one. A seafaring name fit.",
      year(1971, "first store, *Seattle*", "the start")),
    S("🧜", "Even the logo is from the sea. A twin tailed siren, from old sea myths.",
      B(0, 1, EMO("🧜", 40, 200), H("a *siren* logo", 330, 150, at=.4))),
    S("☕", "And at first, Starbucks didn't sell drinks. It sold coffee beans and equipment.",
      B(0, 1, VS(("then", "*beans*", "& equipment", "g"), ("now", "*drinks*", "", "g"), 60, size=140))),
))

# 12
T.append(topic(
    "bluetooth-named-after-viking-king", "Bluetooth is named after a Viking king",
    ("👑", "Bluetooth is named", "after a king", "g", "<u>Harald Bluetooth</u>", ["Viking king", "united", "runes logo"]),
    "Bluetooth is named after a 10th-century Viking king. 👑\n\nKing Harald \"Bluetooth\" Gormsson united parts of Denmark and Norway. In the late 1990s, engineers working on a short-range wireless standard used his name as a code name — the tech would unite devices, like he united tribes. The logo combines his initials, H and B, in old Scandinavian runes.",
    "#bluetooth #tech #history #branding #facts",
    S("👑", "Bluetooth is named after a real person. A Viking king, who lived over a thousand years ago.",
      B(0, 1, EMO("👑", 60, 220), H("a *Viking* king", 400, 150, at=.6))),
    S("⚔️", "King Harald Bluetooth Gormsson united parts of Denmark and Norway, in the tenth century.",
      B(0, 1, H("Harald *Bluetooth*", 60, 150), LAB("10th century king", 280, at=.6))),
    S("💡", "In the late nineteen nineties, engineers used his name as a code name, for a new wireless standard.",
      B(0, 1, EMO("💡", 40, 200), H("a *code name* stuck", 330, 140, at=.4))),
    S("🔗", "The idea: the tech would unite devices, just like he united tribes.",
      B(0, 1, FLOW([("📱", "phone"), ("🔗", "unite"), ("🎧", "headphones")], 60, step=.6), H("he *united*", 520, 160, at=2.0))),
    S("🔷", "And the logo? It's his initials, H and B, written in old Scandinavian runes, combined into one.",
      B(0, 1, VS(("harald", "*H*", "as a rune", "g"), ("bluetooth", "*B*", "as a rune", "g"), 60, size=200))),
))

# 13
T.append(topic(
    "wifi-doesnt-stand-for-anything", "Wi-Fi doesn't actually stand for anything",
    ("📶", "Wi-Fi doesn't", "stand for anything", "a", "The <u>Wi-Fi</u> name", ["802.11b", "brand name", "Hi-Fi pun"]),
    "Wi-Fi doesn't stand for \"wireless fidelity\". 📶\n\nThe technical name was IEEE 802.11b — hard to sell. In 1999, branding firm Interbrand created the name Wi-Fi for the industry group now called the Wi-Fi Alliance, as a catchy play on \"Hi-Fi\". The \"wireless fidelity\" tagline was used briefly afterwards, which is why the myth spread.",
    "#wifi #tech #branding #myths #facts",
    S("📶", "Most people think Wi Fi stands for wireless fidelity. It doesn't really stand for anything.",
      B(0, 1, H("Wireless Fidelity?", 60, 130), STAMP("myth", 700, 240, at=1.0))),
    S("🔢", "The technology's real name was I triple E eight oh two point eleven b. Not very catchy.",
      B(0, 1, H("*IEEE 802.11b*", 60, 150), LAB("the technical name", 300, at=.6))),
    S("🏷️", "In nineteen ninety nine, a branding firm created the name Wi Fi, for the industry group.",
      year(1999, "*Wi-Fi* is born", "a brand name")),
    S("🎵", "It was a play on Hi Fi, the term for good sound systems. Short, and catchy.",
      B(0, 1, VS(("audio", "*Hi-Fi*", "", "g"), ("wireless", "*Wi-Fi*", "", "g"), 60, size=150))),
    S("✅", "The wireless fidelity tagline was used briefly later, which is how the myth spread.",
      B(0, 1, CHK(["Not an abbreviation", "A brand name", "A play on Hi-Fi"], 80, step=1.0))),
))

# 14
T.append(topic(
    "instagram-started-as-burbn", "Instagram started as a different app",
    ("📸", "Instagram was", "a check-in app first", "g", "From <u>Burbn</u> to Instagram", ["check-ins", "photos only", "2010"]),
    "Instagram began as a different app called Burbn. 📸\n\nKevin Systrom built Burbn, a location check-in app with lots of features. Users mostly loved one thing: sharing photos. So Systrom and Mike Krieger cut everything else and relaunched as Instagram in October 2010. Facebook bought it in 2012 for about $1 billion.",
    "#instagram #startup #pivot #business #techhistory",
    S("📸", "Instagram almost didn't exist. It started as a completely different app.",
      B(0, 1, EMO("📸", 60, 220), H("a *different* app", 400, 150, at=.6))),
    S("📍", "Kevin Systrom built an app called Burbn. You checked in to places, made plans, and shared photos.",
      B(0, 1, H("*Burbn*", 60, 220), LAB("a check-in app", 340, at=.6))),
    S("❤️", "It had too many features. But people really loved just one of them. Photos.",
      B(0, 1, TILES([("📍", "check-ins"), ("📅", "plans"), ("📸", "photos ❤️")], 60, step=.4), H("only one *mattered*", 440, 140, at=1.4))),
    S("✂️", "So Systrom and Mike Krieger cut everything else, and relaunched as Instagram, in October twenty ten.",
      year(2010, "*Instagram* launches", "the pivot")),
    S("💰", "Less than two years later, Facebook bought it for about one billion dollars.",
      B(0, 1, H("*$1 billion*", 60, 200), LAB("facebook paid, 2012", 320, at=.6))),
))

# 15
T.append(topic(
    "flipkart-started-selling-books", "Flipkart started by selling only books",
    ("📚", "Flipkart started", "with books", "g", "Flipkart's <u>humble start</u>", ["2007", "Bengaluru", "Walmart"]),
    "Flipkart started by selling just one thing: books. 📚\n\nSachin Bansal and Binny Bansal (not related), both ex-Amazon employees, founded it in 2007 in Bengaluru. They reportedly delivered early orders themselves. It grew into one of India's biggest online stores, and in 2018 Walmart bought a majority stake for about $16 billion.",
    "#flipkart #indianstartup #ecommerce #business #india",
    S("📚", "Flipkart sells phones, fashion and fridges. But it started by selling just one thing. Books.",
      B(0, 1, EMO("📚", 60, 220), H("it began with *books*", 400, 140, at=.6))),
    S("👨‍💻", "Sachin Bansal and Binny Bansal, both ex Amazon employees, founded it in Bengaluru. They're not related.",
      year(2007, "*Flipkart* is founded", "bengaluru")),
    S("🛵", "In the early days, they reportedly packed and delivered orders themselves.",
      B(0, 1, EMO("🛵", 40, 200), H("*self*-delivered", 330, 150, at=.4))),
    S("📈", "From books, it grew into one of India's biggest online stores.",
      B(0, 1, FLOW([("📚", "books"), ("📱", "electronics"), ("🛒", "everything")], 60, step=.6), H("growing *up*", 520, 150, at=2.0))),
    S("🏦", "In twenty eighteen, Walmart bought a majority stake, for about sixteen billion dollars.",
      B(0, 1, NUM(0, 16, 60, " billion", prefix="$", label="walmart deal, 2018", size=200, dur=1.0))),
))

# 16
T.append(topic(
    "zomato-started-as-foodiebay", "Zomato started as a menu website",
    ("🍽️", "Zomato started", "as Foodiebay", "g", "From <u>menus</u> to delivery", ["2008", "menu cards", "renamed"]),
    "Zomato started as a simple website of restaurant menus called Foodiebay. 🍽️\n\nDeepinder Goyal and Pankaj Chaddah launched it in 2008, putting scanned menu cards online. It was renamed Zomato in 2010, later added reviews, then food delivery. In 2025 its parent company was renamed Eternal, while the app is still Zomato.",
    "#zomato #indianstartup #food #business #india",
    S("🍽️", "Zomato didn't start with delivery. It started with menu cards, uploaded online.",
      B(0, 1, EMO("🍽️", 60, 220), H("it began with *menus*", 400, 140, at=.6))),
    S("📄", "Deepinder Goyal and Pankaj Chaddah launched a site called Foodiebay, putting restaurant menus online.",
      year(2008, "*Foodiebay*", "the start")),
    S("🏷️", "It was renamed Zomato in twenty ten.",
      B(0, 1, VS(("2008", "^Foodiebay^", "", "a"), ("2010", "*Zomato*", "", "g"), 60, size=120))),
    S("🛵", "Then came restaurant reviews, and later, food delivery.",
      B(0, 1, FLOW([("📄", "menus"), ("⭐", "reviews"), ("🛵", "delivery")], 60, step=.6), H("step by *step*", 520, 150, at=2.0))),
    S("♾️", "In twenty twenty five, its parent company was renamed Eternal. The app is still called Zomato.",
      B(0, 1, H("parent company: *Eternal*", 60, 120), LAB("the app is still zomato", 320, at=.6))),
))

# 17
T.append(topic(
    "paytm-meaning-and-start", "What Paytm stands for, and how it started",
    ("📲", "Paytm stands", "for this", "g", "<u>Pay Through Mobile</u>", ["recharges", "wallet", "2016 boom"]),
    "Paytm stands for \"Pay Through Mobile\". 📲\n\nVijay Shekhar Sharma launched it in 2010, under his company One97 Communications, as a website for prepaid mobile recharges. It added a digital wallet, and usage jumped after India's demonetisation in November 2016, when cash was suddenly short.",
    "#paytm #indianstartup #fintech #upi #india",
    S("📲", "Paytm is a name you see at every shop. But do you know what it stands for?",
      B(0, 1, EMO("📲", 60, 220), H("what does it *mean*?", 400, 140, at=.6))),
    S("🔤", "Pay Through Mobile. P, T, M.",
      B(0, 1, TOKS(["Pay", "Through", "Mobile"], 60, step=.5), H("*P·T·M*", 360, 200, at=1.6))),
    S("📶", "Vijay Shekhar Sharma launched it in twenty ten, for prepaid mobile recharges.",
      year(2010, "mobile *recharges*", "the start")),
    S("👛", "It added a digital wallet. Then, in November twenty sixteen, demonetisation hit.",
      B(0, 1, EMO("💸", 40, 200), H("*demonetisation*", 330, 150, at=.4))),
    S("🚀", "With cash suddenly short, millions started paying by phone. And Paytm's usage jumped.",
      B(0, 1, FLOW([("📶", "recharge"), ("👛", "wallet"), ("🏪", "every shop")], 60, step=.6), H("a sudden *boom*", 520, 150, at=2.0))),
))

# 18
T.append(topic(
    "infosys-started-with-10000-rupees", "Infosys started with ₹10,000",
    ("💰", "Infosys started", "with ₹10,000", "g", "Infosys's <u>first capital</u>", ["1981", "7 founders", "Sudha Murty"]),
    "Infosys started with just ₹10,000. 💰\n\nIn 1981, N. R. Narayana Murthy and six co-founders started the company in Pune. The starting capital famously came from his wife, Sudha Murty, who lent him ₹10,000 from her savings. In 1999, Infosys became the first Indian-registered company to list on the US NASDAQ exchange.",
    "#infosys #indianstartup #business #inspiration #india",
    S("💰", "One of India's biggest IT companies started with just ten thousand rupees.",
      B(0, 1, NUM(0, 10000, 60, "", prefix="₹", label="starting capital", size=200, dur=1.0))),
    S("👥", "In nineteen eighty one, Narayana Murthy and six co founders started Infosys in Pune.",
      year(1981, "*Infosys* is founded", "seven founders")),
    S("❤️", "The money famously came from his wife, Sudha Murty, who lent it from her savings.",
      B(0, 1, EMO("❤️", 40, 200), H("a loan from *Sudha Murty*", 330, 130, at=.4))),
    S("🇺🇸", "In nineteen ninety nine, it became the first Indian registered company listed on NASDAQ, in America.",
      year(1999, "listed on *NASDAQ*", "a first")),
    S("✨", "Ten thousand rupees, seven founders, and a big idea.",
      B(0, 1, TILES([("💰", "₹10,000"), ("👥", "7 founders"), ("💡", "big idea")], 60, step=.4))),
))

# 19
T.append(topic(
    "haagen-dazs-made-up-name", "Häagen-Dazs is a made-up name",
    ("🍦", "Häagen-Dazs", "means nothing", "a", "A <u>made-up</u> brand name", ["Bronx, NY", "sounds Danish", "1960"]),
    "Häagen-Dazs sounds Scandinavian. It isn't. 🍦\n\nThe ice cream was created by Reuben and Rose Mattus in the Bronx, New York, and launched in 1960. The name doesn't mean anything — it was invented to sound Danish and premium. Early cartons even showed a map of Scandinavia. A classic example of a name chosen for feeling, not meaning.",
    "#branding #marketing #icecream #business #facts",
    S("🍦", "Häagen Dazs sounds like it comes from Denmark or Sweden. It's from New York.",
      B(0, 1, EMO("🍦", 60, 220), H("not from *Denmark*", 400, 150, at=.6))),
    S("🗽", "Reuben and Rose Mattus created it in the Bronx, in New York, and launched it in nineteen sixty.",
      year(1960, "made in the *Bronx*", "new york")),
    S("🔤", "And the name? It doesn't mean anything, in any language. It was invented.",
      B(0, 1, H("Häagen-Dazs", 60, 150), STAMP("made up", 580, 260, at=1.0))),
    S("🇩🇰", "It was designed to sound Danish, and premium. Early cartons even showed a map of Scandinavia.",
      B(0, 1, TILES([("🔤", "foreign-sounding"), ("✨", "premium"), ("🗺️", "map on box")], 60, step=.4), H("pure *branding*", 440, 150, at=1.4))),
    S("💡", "A name chosen for how it feels, not what it means.",
      B(0, 1, VS(("meaning", "^none^", "", "a"), ("feeling", "*premium*", "", "g"), 60, size=140))),
))

# 20
T.append(topic(
    "android-was-made-for-cameras", "Android was first built for cameras",
    ("📷", "Android was made", "for cameras first", "g", "Android's <u>first plan</u>", ["2003", "cameras", "Google 2005"]),
    "Android wasn't designed for phones at first. 📷\n\nAndroid Inc. was founded in 2003 by Andy Rubin and others. Rubin has said the original plan was an operating system for digital cameras. They switched to phones because that market was much bigger. Google bought Android in 2005, and the first Android phone launched in 2008.",
    "#android #google #techhistory #startup #pivot",
    S("📷", "Android runs on billions of phones. But it wasn't built for phones at first.",
      B(0, 1, EMO("📷", 60, 220), H("*not* for phones", 400, 150, at=.6))),
    S("🏢", "Android Incorporated was founded in two thousand three, by Andy Rubin and others.",
      year(2003, "*Android Inc.*", "the start")),
    S("📸", "Rubin has said the original plan was an operating system for digital cameras.",
      B(0, 1, VS(("plan A", "^cameras^", "", "a"), ("plan B", "*phones*", "", "g"), 60, size=140))),
    S("📈", "They switched to phones, because that market was far bigger. Then Google bought Android, in two thousand five.",
      year(2005, "*Google* buys Android", "the deal")),
    S("📱", "The first Android phone launched in two thousand eight. The rest is history.",
      B(0, 1, FLOW([("📷", "cameras"), ("🏢", "Google"), ("📱", "phones 2008")], 60, step=.6), H("a smart *pivot*", 520, 150, at=2.0))),
))

# 21
T.append(topic(
    "twitter-bird-was-named-larry", "Twitter's bird had a name",
    ("🐦", "Twitter's bird", "had a name", "g", "Meet <u>Larry</u> the bird", ["Larry Bird", "Boston", "now X"]),
    "Twitter's blue bird had a name: Larry. 🐦\n\nIt was named after basketball star Larry Bird of the Boston Celtics — co-founder Biz Stone grew up near Boston. In 2023, Twitter was rebranded as X, and Larry was replaced by the X logo.",
    "#twitter #x #branding #logo #facts",
    S("🐦", "Twitter's blue bird logo was famous everywhere. But did you know it had a name?",
      B(0, 1, EMO("🐦", 60, 220), H("the bird had a *name*", 400, 140, at=.6))),
    S("🏀", "Its name was Larry. Named after basketball star Larry Bird, of the Boston Celtics.",
      B(0, 1, H("*Larry*", 60, 220), LAB("after larry bird", 340, at=.6))),
    S("🏙️", "Co founder Biz Stone grew up near Boston. A Celtics fan, naming a bird after a Bird.",
      B(0, 1, EMO("🏙️", 40, 200), H("a *Boston* fan", 330, 150, at=.4))),
    S("✖️", "In twenty twenty three, Twitter was rebranded as X.",
      year(2023, "Twitter becomes *X*", "the rebrand")),
    S("👋", "And Larry was replaced by the X logo. Bye, Larry.",
      B(0, 1, VS(("before", "*🐦*", "Larry", "g"), ("after", "*X*", "", "g"), 60, size=200))),
))

TOPICS = T
assert len(TOPICS) == 21
