"""Learn AI Daily — Invention Stories: 21 hand-written reels, cream-gold theme.

Surprising and accidental origins of everyday inventions. Well-documented stories only; where a detail is
popular legend, the reel says "the story goes".
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · INVENTION STORIES", end_tag="INVENTIONS, EXPLAINED",
              end_line="Follow Learn AI Daily for one invention story every day.")
CTA_TAGS = "#learnai #inventions #sciencefacts"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


def year(y, what, line=""):
    return B(0, 1, LAB(line, 40), H(f"*{y}*", 100, 260), H(what, 420, 140, at=1.0))


T = []

# 1
T.append(topic(
    "microwave-oven-melted-chocolate", "The microwave oven was invented by a melted chocolate bar",
    ("🍫", "A melted chocolate", "bar → microwave", "g", "The <u>microwave</u> accident", ["radar", "Percy Spencer", "1945"]),
    "The microwave oven started with a melted chocolate bar. 🍫\n\nIn the 1940s, engineer Percy Spencer was working on radar equipment at Raytheon when he noticed a chocolate bar in his pocket had melted. He tested popcorn kernels next — they popped. Raytheon patented the idea, and its first microwave oven, the Radarange, was huge — around 1.8 metres tall.",
    "#microwave #inventions #science #history #facts",
    S("🍫", "The microwave oven was invented because of a melted chocolate bar.",
      B(0, 1, EMO("🍫", 60, 220), H("a *melted* chocolate bar", 400, 130, at=.6))),
    S("📡", "In the nineteen forties, engineer Percy Spencer was working on radar equipment.",
      B(0, 1, EMO("📡", 40, 200), H("working on *radar*", 330, 150, at=.4))),
    S("🫠", "He noticed the chocolate bar in his pocket had melted. But nothing around him was hot.",
      B(0, 1, VS(("pocket", "*🍫 → 🫠*", "melted", "g"), ("the room", "^not hot^", "", "a"), 60, size=110))),
    S("🍿", "So he tried popcorn kernels next to the equipment. They popped.",
      B(0, 1, SCATTER("🍿", [[200, 120], [480, 80], [760, 140], [340, 300], [640, 280]], 60, size=110), H("they *popped*!", 480, 160, at=1.0))),
    S("📦", "The first microwave oven, the Radarange, was about one point eight metres tall.",
      B(0, 1, NUM(0, 1.8, 60, " m", dec=1, label="first microwave, height", size=220, dur=1.0))),
))

# 2
T.append(topic(
    "post-it-notes-from-weak-glue", "Post-it notes came from a 'failed' glue",
    ("📝", "Post-its came from", "a failed glue", "g", "The <u>weak glue</u> success", ["1968", "bookmark", "1980"]),
    "Post-it notes exist because a glue didn't work. 📝\n\nIn 1968, 3M scientist Spencer Silver was trying to make a super-strong adhesive — and accidentally made a weak one that could be stuck and removed. For years nobody knew what to do with it. Then colleague Art Fry used it to make bookmarks that wouldn't fall out of his choir hymn book. Post-it Notes launched nationwide in the US in 1980.",
    "#postit #inventions #creativity #business #facts",
    S("📝", "Post it notes exist because a scientist failed. He made a glue that was too weak.",
      B(0, 1, EMO("📝", 60, 220), H("a *failed* glue", 400, 160, at=.6))),
    S("🧪", "In nineteen sixty eight, Spencer Silver was trying to make a super strong adhesive at 3M.",
      year(1968, "a glue *too weak*", "the accident")),
    S("🤷", "Instead he made one that stuck lightly, and peeled off cleanly. For years, nobody knew what it was for.",
      B(0, 1, VS(("goal", "^super strong^", "", "a"), ("result", "*peels off*", "reusable", "g"), 60, size=110))),
    S("🎵", "Then his colleague Art Fry needed bookmarks that wouldn't fall out of his choir hymn book.",
      B(0, 1, EMO("📖", 40, 200), H("a bookmark that *stays*", 330, 130, at=.4))),
    S("🚀", "Post it notes launched across the US in nineteen eighty. A failure, turned into an icon.",
      year(1980, "*Post-it* launches", "us-wide")),
))

# 3
T.append(topic(
    "velcro-inspired-by-burrs", "Velcro was copied from a plant",
    ("🌿", "Velcro was copied", "from a plant", "g", "The <u>burr</u> that inspired Velcro", ["hooks", "loops", "1955 patent"]),
    "Velcro was inspired by sticky plant seeds. 🌿\n\nAfter a walk in the 1940s, Swiss engineer George de Mestral noticed burdock burrs stuck to his clothes and his dog's fur. Under a microscope, he saw tiny hooks catching on loops. He spent years copying it in fabric and patented hook-and-loop fastening in the 1950s. The name comes from French: velours (velvet) + crochet (hook).",
    "#velcro #biomimicry #inventions #nature #science",
    S("🌿", "Velcro was invented by copying a weed. After a walk with a dog.",
      B(0, 1, EMO("🐕", 60, 220), H("a walk with a *dog*", 400, 140, at=.6))),
    S("🌰", "Swiss engineer George de Mestral noticed sticky burrs all over his clothes and his dog's fur.",
      B(0, 1, SCATTER("🌰", [[200, 100], [520, 160], [820, 90], [360, 300], [700, 320]], 40, size=100), H("sticky *burrs*", 480, 150, at=1.0))),
    S("🔬", "Under a microscope, he saw tiny hooks, catching on loops of fabric and fur.",
      B(0, 1, VS(("burr", "*hooks*", "", "g"), ("fabric", "*loops*", "", "g"), 60, size=160))),
    S("🧵", "He spent years copying it in fabric, and patented hook and loop fastening in the nineteen fifties.",
      B(0, 1, FLOW([("🌰", "burr"), ("🔬", "microscope"), ("🧵", "Velcro")], 60, step=.6), H("copying *nature*", 520, 150, at=2.0))),
    S("🇫🇷", "The name? From French. Velours, meaning velvet, plus crochet, meaning hook.",
      B(0, 1, TOKS(["VELours", "+", "CROchet"], 60, step=.5), H("*Vel·cro*", 360, 180, at=1.6))),
))

# 4
T.append(topic(
    "super-glue-was-too-sticky", "Super Glue was rejected for being too sticky",
    ("💧", "Super Glue was rejected", "— twice", "g", "The <u>too-sticky</u> discovery", ["gun sights", "jet canopies", "1958"]),
    "Super Glue was rejected for being too sticky. 💧\n\nIn 1942, Harry Coover was trying to make clear plastic for gun sights; the chemicals he tested (cyanoacrylates) stuck to everything, so they were set aside. Around 1951, while working on heat-resistant jet canopies, his team rediscovered them — and realised a glue that bonds almost instantly was useful. It went on sale in 1958.",
    "#superglue #inventions #chemistry #science #facts",
    S("💧", "Super glue was discovered by accident. And rejected, because it was too sticky.",
      B(0, 1, EMO("💧", 60, 220), H("*too* sticky", 400, 170, at=.6))),
    S("🎯", "In nineteen forty two, Harry Coover was trying to make clear plastic for gun sights.",
      year(1942, "plastic for *gun sights*", "the first try")),
    S("🙅", "But the chemicals stuck to everything they touched. So they were set aside.",
      B(0, 1, EMO("🙅", 40, 200), H("set *aside*", 330, 160, at=.4))),
    S("✈️", "Around nineteen fifty one, while working on jet canopies, his team rediscovered them. And saw the potential.",
      B(0, 1, VS(("1942", "^problem^", "too sticky", "a"), ("1951", "*product*", "instant glue", "g"), 60, size=125))),
    S("🛒", "Super glue went on sale in nineteen fifty eight. A failure, given a second chance.",
      year(1958, "on *sale*", "finally")),
))

# 5
T.append(topic(
    "x-rays-discovered-by-accident", "X-rays were discovered by accident",
    ("🦴", "X-rays were found", "by accident", "g", "<u>Röntgen</u>'s glowing screen", ["1895", "X = unknown", "first Nobel"]),
    "X-rays were discovered by accident in 1895. 🦴\n\nWilhelm Röntgen was experimenting with cathode-ray tubes when he noticed a nearby screen glowing — even though the tube was covered. He called the mysterious rays \"X\" because they were unknown. One of his first X-ray images showed his wife's hand bones and wedding ring. He won the first-ever Nobel Prize in Physics in 1901.",
    "#xray #science #inventions #medicine #history",
    S("🦴", "X rays were discovered by accident. By a scientist who saw something glowing that shouldn't have been.",
      B(0, 1, EMO("🦴", 60, 220), H("an *accidental* glow", 400, 140, at=.6))),
    S("🔬", "In eighteen ninety five, Wilhelm Röntgen was experimenting with cathode ray tubes.",
      year(1895, "a *mysterious* glow", "germany")),
    S("✨", "The tube was covered, yet a screen nearby started glowing. Invisible rays were passing through.",
      B(0, 1, FLOW([("📦", "covered tube"), ("👻", "invisible rays"), ("✨", "screen glows")], 60, step=.6), H("rays went *through*", 520, 140, at=2.0))),
    S("❓", "He called them X rays, because X means unknown, in maths.",
      B(0, 1, H("*X* = unknown", 60, 200), LAB("he didn't know what they were", 340, at=.6))),
    S("🏆", "One of his first images showed his wife's hand bones. He won the first ever Nobel Prize in Physics.",
      year(1901, "first *Nobel* in physics", "the reward")),
))

# 6
T.append(topic(
    "safety-glass-dropped-flask", "Safety glass was invented by a dropped flask",
    ("🧪", "A dropped flask", "→ safety glass", "g", "The flask that <u>didn't shatter</u>", ["1903", "plastic coating", "windscreens"]),
    "Laminated safety glass started with a dropped flask. 🧪\n\nIn 1903, French chemist Édouard Bénédictus knocked a glass flask off a shelf. It cracked — but didn't shatter, because a plastic (cellulose nitrate) had dried inside it as a film. He later patented laminated glass. Today car windscreens use the same idea: a plastic layer holds the pieces together.",
    "#safetyglass #inventions #science #cars #facts",
    S("🧪", "A chemist dropped a glass flask. It cracked, but didn't break into pieces. That changed car safety.",
      B(0, 1, EMO("🧪", 60, 220), H("it *didn't* shatter", 400, 150, at=.6))),
    S("🇫🇷", "In nineteen oh three, French chemist Édouard Bénédictus knocked a flask off a shelf.",
      year(1903, "a *dropped* flask", "france")),
    S("🔍", "A plastic, cellulose nitrate, had dried inside it as a thin film. It held the broken glass together.",
      B(0, 1, VS(("normal glass", "~shatters~", "", "r"), ("with film", "*holds*", "together", "g"), 60, size=140))),
    S("📜", "He later patented laminated glass. Glass, plastic, glass, stuck together.",
      B(0, 1, TOKS(["glass", "plastic", "glass"], 60, step=.5), H("*laminated*", 360, 170, at=1.6))),
    S("🚗", "Today, car windscreens use the same idea. When they crack, they don't spray glass at you.",
      B(0, 1, EMO("🚗", 40, 200), H("safer *windscreens*", 330, 140, at=.4))),
))

# 7
T.append(topic(
    "pacemaker-wrong-resistor", "A wrong part led to the pacemaker",
    ("❤️", "The wrong part", "made the pacemaker", "g", "The <u>pacemaker</u> mistake", ["wrong resistor", "heartbeat", "1960"]),
    "One of the first implantable pacemakers came from a mistake. ❤️\n\nIn the 1950s, engineer Wilson Greatbatch was building a device to record heart sounds and fitted the wrong resistor. The circuit started giving off regular electrical pulses — like a heartbeat. He realised it could keep a heart beating. An implantable pacemaker he worked on was first used in a patient in 1960.",
    "#pacemaker #medicine #inventions #science #health",
    S("❤️", "One of the first implantable pacemakers exists because an engineer picked the wrong part.",
      B(0, 1, EMO("❤️", 60, 220), H("the *wrong* part", 400, 150, at=.6))),
    S("🔧", "In the nineteen fifties, Wilson Greatbatch was building a device to record heart sounds.",
      B(0, 1, EMO("🩺", 40, 200), H("recording a *heartbeat*", 330, 130, at=.4))),
    S("⚡", "He fitted the wrong resistor. And the circuit started giving off regular electrical pulses.",
      B(0, 1, WAVE(120, "pulse · pulse · pulse", amp=60), H("*regular* pulses", 440, 150, at=1.0))),
    S("💡", "Pulses, like a heartbeat. He realised a device like this could keep a heart beating.",
      B(0, 1, VS(("plan", "^record^", "heart sounds", "a"), ("idea", "*pace*", "the heart", "g"), 60, size=140))),
    S("🏥", "An implantable pacemaker he worked on was first used in a patient in nineteen sixty.",
      year(1960, "*implanted*", "saving lives")),
))

# 8
T.append(topic(
    "teflon-discovered-by-accident", "Non-stick pans came from a lab accident",
    ("🍳", "Non-stick pans", "were an accident", "g", "The <u>Teflon</u> surprise", ["1938", "empty cylinder", "slippery"]),
    "Non-stick coating was discovered by accident. 🍳\n\nIn 1938, DuPont chemist Roy Plunkett was working with a gas for refrigerators. One cylinder seemed empty, but still weighed as if it was full. Cutting it open, he found a slippery white powder: the gas had turned into a solid plastic, now known as PTFE or Teflon. It later became the coating on non-stick pans.",
    "#teflon #nonstick #chemistry #inventions #kitchen",
    S("🍳", "The non stick coating on your pan was discovered by accident, inside a gas cylinder that seemed empty.",
      B(0, 1, EMO("🍳", 60, 220), H("a lab *accident*", 400, 150, at=.6))),
    S("❄️", "In nineteen thirty eight, chemist Roy Plunkett was working with a gas, for refrigerators.",
      year(1938, "a *fridge* gas", "dupont lab")),
    S("⚖️", "One cylinder released no gas. But it still weighed as if it was full.",
      B(0, 1, VS(("gas out", "^nothing^", "", "a"), ("weight", "*full*", "", "g"), 60, size=150))),
    S("🔪", "He cut it open, and found a slippery white powder. The gas had turned into a solid plastic.",
      B(0, 1, FLOW([("🧴", "gas"), ("🔪", "cut open"), ("⚪", "white powder")], 60, step=.6), H("a new *plastic*", 520, 150, at=2.0))),
    S("✅", "It's called P T F E, or Teflon. Almost nothing sticks to it. Including your omelette.",
      B(0, 1, CHK(["PTFE = Teflon", "Super slippery", "Now on pans"], 80, step=1.0))),
))

# 9
T.append(topic(
    "vulcanized-rubber-hot-stove", "Charles Goodyear and the rubber that wouldn't melt",
    ("🔥", "Rubber + sulphur", "+ heat", "g", "<u>Vulcanised</u> rubber", ["Goodyear", "1839", "tyres"]),
    "Early rubber had a big problem: it got sticky in summer and cracked in winter. 🔥\n\nCharles Goodyear spent years experimenting. The story goes that in 1839 he accidentally dropped a rubber-and-sulphur mix on a hot stove — and it became tough and flexible instead of melting. The process, vulcanisation, made rubber useful for tyres. Fun fact: the Goodyear tyre company was named after him, but he didn't found it.",
    "#rubber #goodyear #inventions #chemistry #history",
    S("🔥", "Rubber used to be useless. Sticky in summer, cracked in winter. Then one man changed it.",
      B(0, 1, VS(("summer", "^sticky^", "", "a"), ("winter", "~cracks~", "", "r"), 60, size=140))),
    S("🧪", "Charles Goodyear spent years mixing rubber with everything, trying to fix it.",
      B(0, 1, EMO("🧪", 40, 200), H("years of *experiments*", 330, 130, at=.4))),
    S("🔥", "The story goes that in eighteen thirty nine, he dropped a rubber and sulphur mix on a hot stove.",
      year(1839, "sulphur + *heat*", "the breakthrough")),
    S("💪", "Instead of melting, it became tough and flexible. This is called vulcanisation.",
      B(0, 1, FLOW([("⚫", "rubber"), ("🟡", "+ sulphur"), ("🔥", "+ heat")], 60, step=.6), H("*vulcanised*", 520, 160, at=2.0))),
    S("🛞", "It made rubber useful for tyres. The Goodyear company was named after him. But he didn't found it.",
      B(0, 1, EMO("🛞", 40, 200), H("named, *not* founded", 330, 140, at=.4))),
))

# 10
T.append(topic(
    "qr-code-invented-for-car-parts", "QR codes were invented to track car parts",
    ("🔳", "QR codes were made", "for car factories", "g", "The <u>QR code</u> origin", ["1994", "Denso Wave", "board game"]),
    "QR codes were invented for car factories. 🔳\n\nIn 1994, Masahiro Hara's team at Denso Wave, a Toyota group company in Japan, created the QR code to track car parts faster than barcodes allowed. The design was reportedly inspired by the black and white stones of the board game Go. QR stands for Quick Response. Denso chose not to enforce its patent, so anyone can use it.",
    "#qrcode #inventions #tech #japan #upi",
    S("🔳", "You scan QR codes to pay, every day. But they were invented for car factories.",
      B(0, 1, EMO("🔳", 60, 220), H("made for *car parts*", 400, 140, at=.6))),
    S("🏭", "In nineteen ninety four, Masahiro Hara's team at Denso Wave, in Japan, created the QR code.",
      year(1994, "the *QR code*", "denso wave, japan")),
    S("📦", "Barcodes were too slow, and held too little. Factories needed to track lots of car parts, fast.",
      B(0, 1, VS(("barcode", "^lines^", "less data", "a"), ("QR code", "*2D*", "more data", "g"), 60, size=125))),
    S("⚫", "The design was reportedly inspired by the black and white stones of the board game Go.",
      B(0, 1, DOTS(8, 4, 60, at=.2), H("inspired by *Go*", 380, 150, at=1.0))),
    S("⚡", "QR stands for Quick Response. And Denso chose not to enforce its patent, so anyone can use it.",
      B(0, 1, CHK(["QR = Quick Response", "Free for anyone", "Now used for payments"], 80, step=1.0))),
))

# 11
T.append(topic(
    "barcode-drawn-in-sand", "The barcode was first drawn in sand",
    ("🏖️", "The barcode was", "drawn in sand", "g", "Morse code → <u>barcode</u>", ["Morse code", "1952 patent", "1974 gum"]),
    "The barcode was first sketched in beach sand. 🏖️\n\nJoseph Woodland, thinking about how shops could record products automatically, drew Morse code dots and dashes in the sand — then pulled them downward into thin and thick lines. He and Bernard Silver patented the idea in 1952. The first product scanned at a shop checkout using the UPC barcode was a pack of chewing gum, in Ohio, in 1974.",
    "#barcode #inventions #tech #history #retail",
    S("🏖️", "The barcode on everything you buy was first drawn with fingers, in beach sand.",
      B(0, 1, EMO("🏖️", 60, 220), H("drawn in *sand*", 400, 160, at=.6))),
    S("🛒", "Joseph Woodland was trying to help shops record products automatically.",
      B(0, 1, EMO("🛒", 40, 200), H("a *checkout* problem", 330, 140, at=.4))),
    S("📶", "On a beach, he drew Morse code dots and dashes in the sand. Then pulled them downwards into lines.",
      B(0, 1, TOKS(["·", "—", "·", "—", "—"], 60, step=.25), H("dots → *lines*", 360, 160, at=1.6))),
    S("📜", "He and Bernard Silver patented the idea, in nineteen fifty two.",
      year(1952, "barcode *patent*", "the idea")),
    S("🍬", "The first product scanned at a checkout with a UPC barcode was a pack of chewing gum, in nineteen seventy four.",
      year(1974, "first scan: *gum*", "ohio, usa")),
))

# 12
T.append(topic(
    "inkjet-printer-soldering-iron", "A hot soldering iron inspired the inkjet printer",
    ("🖨️", "A hot soldering iron", "→ inkjet printer", "g", "Canon's <u>Bubble Jet</u> story", ["heat", "bubble", "ink drop"]),
    "One kind of inkjet printer was inspired by a hot soldering iron. 🖨️\n\nAccording to Canon, in 1977 an engineer accidentally touched a hot soldering iron to a syringe filled with ink — and ink shot out. Heat had made a tiny bubble that pushed the ink. That became Canon's thermal \"Bubble Jet\" technology: tiny heaters make bubbles that fire microscopic ink drops onto paper.",
    "#printer #inkjet #inventions #tech #canon",
    S("🖨️", "One kind of inkjet printer was inspired by an accident with a hot soldering iron.",
      B(0, 1, EMO("🖨️", 60, 220), H("a *hot* accident", 400, 150, at=.6))),
    S("💉", "According to Canon, in nineteen seventy seven, an engineer touched a hot soldering iron to a syringe of ink.",
      year(1977, "iron meets *ink*", "canon lab")),
    S("💦", "Ink shot out. The heat had made a tiny bubble, that pushed the ink forward.",
      B(0, 1, FLOW([("🔥", "heat"), ("🫧", "bubble"), ("💦", "ink drop")], 60, step=.6), H("heat → *push*", 520, 160, at=2.0))),
    S("🫧", "That became Canon's Bubble Jet technology.",
      B(0, 1, H("*Bubble Jet*", 60, 200), LAB("thermal inkjet", 320, at=.6))),
    S("🎨", "Inside the print head, tiny heaters make bubbles that fire microscopic ink drops onto paper. Thousands per second.",
      B(0, 1, DOTS(12, 6, 60, at=.2), H("*tiny* drops", 420, 160, at=1.0))),
))

# 13
T.append(topic(
    "popsicle-invented-by-a-kid", "An 11-year-old invented the ice lolly",
    ("🍭", "A kid invented", "the ice lolly", "g", "The <u>Popsicle</u> story", ["age 11", "left outside", "1924 patent"]),
    "The ice lolly was invented by a kid. 🍭\n\nThe story goes that in 1905, 11-year-old Frank Epperson left a cup of soda water with a stirring stick outside on a cold night. By morning it had frozen solid around the stick. Years later, as an adult, he patented the idea in 1924 — it became the Popsicle.",
    "#popsicle #inventions #kids #facts #history",
    S("🍭", "The ice lolly was invented by an eleven year old. By accident.",
      B(0, 1, EMO("🍭", 60, 220), H("invented by a *kid*", 400, 140, at=.6))),
    S("🥤", "The story goes that in nineteen oh five, Frank Epperson left a cup of soda water, with a stirring stick, outside.",
      year(1905, "a forgotten *drink*", "the story goes")),
    S("🥶", "It was a cold night. By morning, it had frozen solid, around the stick.",
      B(0, 1, FLOW([("🥤", "drink + stick"), ("🌙", "cold night"), ("🍭", "frozen!")], 60, step=.6), H("*frozen* solid", 520, 150, at=2.0))),
    S("👨", "Years later, as an adult, he patented the idea, in nineteen twenty four.",
      year(1924, "the *patent*", "grown up")),
    S("✅", "It became the Popsicle. From a kid's forgotten drink.",
      B(0, 1, VS(("1905", "*accident*", "age 11", "g"), ("1924", "*patent*", "", "g"), 60, size=140))),
))

# 14
T.append(topic(
    "slinky-from-a-falling-spring", "The Slinky came from a falling spring",
    ("🌀", "A falling spring", "→ a famous toy", "g", "The <u>Slinky</u> accident", ["navy engineer", "walking spring", "1945"]),
    "The Slinky started with a spring that fell off a shelf. 🌀\n\nIn 1943, naval engineer Richard James was working with springs when one fell — and seemed to \"walk\" instead of just dropping. He and his wife Betty developed it into a toy; Betty chose the name Slinky. At a 1945 demonstration in a Philadelphia department store, they reportedly sold 400 in about 90 minutes.",
    "#slinky #toys #inventions #history #facts",
    S("🌀", "The Slinky was never meant to be a toy. It began with a spring falling off a shelf.",
      B(0, 1, EMO("🌀", 60, 220), H("a *falling* spring", 400, 150, at=.6))),
    S("⚓", "In nineteen forty three, naval engineer Richard James was working with springs.",
      year(1943, "a *navy* engineer", "the start")),
    S("🚶", "One spring fell, and seemed to walk, step by step, instead of just dropping.",
      B(0, 1, EMO("🚶", 40, 200), H("it *walked*", 330, 170, at=.4))),
    S("💡", "He and his wife Betty turned it into a toy. Betty chose the name, Slinky.",
      B(0, 1, VS(("Richard", "*the spring*", "", "g"), ("Betty", "*the name*", "", "g"), 60, size=125))),
    S("🛍️", "At a store demonstration in nineteen forty five, they reportedly sold four hundred in about ninety minutes.",
      B(0, 1, NUM(0, 400, 60, "", label="sold in ~90 minutes", size=240, dur=1.2))),
))

# 15
T.append(topic(
    "play-doh-was-wallpaper-cleaner", "Play-Doh started as wallpaper cleaner",
    ("🎨", "Play-Doh was", "wallpaper cleaner", "g", "From <u>cleaner</u> to toy", ["soot", "teachers", "1956"]),
    "Play-Doh was first sold as a wallpaper cleaner. 🧽\n\nIn the 1930s, Kutol Products made a putty for wiping soot off wallpaper, back when homes were heated with coal. As homes switched to cleaner heating, sales fell. After hearing that teachers were using it for modelling in class, the company re-made it as a children's toy, launched as Play-Doh in 1956.",
    "#playdoh #toys #business #pivot #history",
    S("🎨", "Play Doh wasn't made for kids. It was made for cleaning walls.",
      B(0, 1, EMO("🧽", 60, 220), H("made for *walls*", 400, 150, at=.6))),
    S("🏠", "In the nineteen thirties, homes heated with coal got soot on the wallpaper. A putty wiped it off.",
      B(0, 1, FLOW([("🔥", "coal heat"), ("⚫", "soot"), ("🧽", "putty wipes")], 60, step=.6), H("a *cleaning* putty", 520, 140, at=2.0))),
    S("📉", "But homes switched to cleaner heating. Sales of the putty fell.",
      B(0, 1, BARS([("1930s", 90, "g"), ("1950s", 25, "r")], 60, show=False), H("sales *dropped*", 380, 150, at=1.0))),
    S("👩‍🏫", "Then the company heard that teachers were using it for modelling, in class.",
      B(0, 1, EMO("👩‍🏫", 40, 200), H("*teachers* found a use", 330, 130, at=.4))),
    S("🧸", "So they made it into a kids' toy. Play Doh launched in nineteen fifty six.",
      year(1956, "*Play-Doh* launches", "the pivot")),
))

# 16
T.append(topic(
    "bubble-wrap-was-wallpaper", "Bubble wrap was supposed to be wallpaper",
    ("🫧", "Bubble wrap was", "meant to be wallpaper", "g", "The <u>bubble wrap</u> pivot", ["1957", "textured wallpaper", "packaging"]),
    "Bubble wrap was originally meant to be wallpaper. 🫧\n\nIn 1957, engineers Alfred Fielding and Marc Chavannes sealed two shower curtains together, trapping air bubbles, hoping to sell it as textured wallpaper. It flopped. They also tried it as greenhouse insulation. It finally found its purpose as protective packaging — and became the material people love to pop.",
    "#bubblewrap #inventions #business #pivot #facts",
    S("🫧", "Bubble wrap was supposed to go on your walls. As wallpaper.",
      B(0, 1, EMO("🫧", 60, 220), H("meant for *walls*", 400, 150, at=.6))),
    S("🚿", "In nineteen fifty seven, two engineers sealed two shower curtains together, trapping air bubbles.",
      year(1957, "trapped *air bubbles*", "the invention")),
    S("🙅", "They hoped to sell it as textured wallpaper. It flopped. They tried greenhouse insulation too.",
      B(0, 1, VS(("wallpaper", "~flop~", "", "r"), ("greenhouse", "^meh^", "", "a"), 60, size=150))),
    S("📦", "Finally, it found its real purpose. Protecting things inside packages.",
      B(0, 1, FLOW([("🧱", "wallpaper"), ("🌱", "greenhouse"), ("📦", "packaging")], 60, step=.6), H("third time *lucky*", 520, 140, at=2.0))),
    S("😄", "And it became the material everyone loves to pop.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("*pop* pop pop", 420, 160, at=1.0))),
))

# 17
T.append(topic(
    "corn-flakes-from-stale-dough", "Corn flakes started with forgotten dough",
    ("🥣", "Cornflakes came", "from stale dough", "g", "The <u>flake</u> accident", ["Kellogg brothers", "left out", "flakes"]),
    "Breakfast flakes were discovered by accident. 🥣\n\nIn the 1890s, John Harvey Kellogg and his brother Will Keith Kellogg were making a bland health food at a sanitarium in Michigan. They left some cooked wheat out; when they rolled it, it broke into flakes instead of a sheet. Toasted, the flakes were a hit. They later made it with corn, and Will Keith founded the company that became Kellogg's.",
    "#cornflakes #kelloggs #food #inventions #history",
    S("🥣", "Corn flakes were discovered because someone left cooked grain out for too long.",
      B(0, 1, EMO("🥣", 60, 220), H("a *forgotten* batch", 400, 140, at=.6))),
    S("🏥", "In the eighteen nineties, the Kellogg brothers were making simple health food in Michigan.",
      B(0, 1, EMO("🏥", 40, 200), H("*health food* for patients", 330, 120, at=.4))),
    S("⏳", "They left some cooked wheat out. When they rolled it, it broke into flakes, instead of a sheet.",
      B(0, 1, VS(("expected", "^a sheet^", "", "a"), ("got", "*flakes*", "", "g"), 60, size=150))),
    S("🔥", "They toasted the flakes. People loved them. Later, they made them with corn.",
      B(0, 1, FLOW([("🌾", "wheat"), ("🔥", "toasted"), ("🌽", "corn")], 60, step=.6), H("*corn* flakes", 520, 160, at=2.0))),
    S("🏭", "Will Keith Kellogg founded the company that became Kellogg's.",
      B(0, 1, EMO("🏭", 40, 200), H("*Kellogg's* is born", 330, 150, at=.4))),
))

# 18
T.append(topic(
    "saccharin-sweet-hands", "A scientist found a sweetener by not washing his hands",
    ("🍬", "Unwashed hands", "→ a sweetener", "a", "The <u>saccharin</u> accident", ["1879", "coal tar", "sweet bread"]),
    "The first artificial sweetener was found because a chemist didn't wash his hands. 🍬\n\nIn 1879, Constantin Fahlberg was working with coal-tar chemicals in a lab at Johns Hopkins University. At dinner, he noticed his bread tasted sweet — and traced it back to a compound on his hands: saccharin, hundreds of times sweeter than sugar. (Please do wash your hands in the lab.)",
    "#saccharin #chemistry #inventions #science #food",
    S("🍬", "The first artificial sweetener was discovered because a chemist forgot to wash his hands.",
      B(0, 1, EMO("🍬", 60, 220), H("he *didn't* wash", 400, 150, at=.6))),
    S("🧪", "In eighteen seventy nine, Constantin Fahlberg was working with coal tar chemicals in a lab.",
      year(1879, "a *chemistry* lab", "the setting")),
    S("🍞", "At dinner, his bread tasted strangely sweet.",
      B(0, 1, BUB("Fahlberg", "Why is my bread sweet? 🤔", 60), H("*sweet* bread", 420, 160, at=1.0))),
    S("🔍", "He traced it back to a chemical on his hands. Saccharin. Hundreds of times sweeter than sugar.",
      B(0, 1, VS(("sugar", "*1×*", "", "g"), ("saccharin", "*300×+*", "sweeter", "g"), 60, size=150))),
    S("🧼", "A huge discovery. But please, wash your hands in the lab.",
      B(0, 1, CHK(["Found by accident", "Saccharin", "Always wash your hands 😄"], 80, step=1.0))),
))

# 19
T.append(topic(
    "gps-started-by-tracking-sputnik", "GPS started by listening to Sputnik",
    ("📡", "GPS began by", "listening to Sputnik", "g", "The <u>Doppler</u> idea behind GPS", ["1957", "Transit", "GPS"]),
    "Satellite navigation started by listening to Sputnik. 📡\n\nIn 1957, scientists at Johns Hopkins University's Applied Physics Lab listened to Sputnik's radio beeps and noticed the pitch shifted as it moved (the Doppler effect). From that shift, they could work out the satellite's orbit. Then they flipped the idea: if you know where the satellite is, you can work out where YOU are. That led to the Transit navigation system — a forerunner of GPS.",
    "#gps #space #inventions #science #navigation",
    S("📡", "The idea behind satellite navigation started with two scientists listening to Sputnik's beeps.",
      B(0, 1, EMO("📡", 60, 220), H("listening to *Sputnik*", 400, 140, at=.6))),
    S("🎵", "In nineteen fifty seven, they noticed the beep's pitch changed, as the satellite moved. The Doppler effect.",
      B(0, 1, WAVE(120, "pitch shifts as it moves", amp=60), H("the *Doppler* effect", 440, 140, at=1.0))),
    S("🛰️", "From that shift, they could work out exactly where the satellite was.",
      B(0, 1, VS(("they knew", "*the signal*", "", "g"), ("found", "*the orbit*", "", "g"), 60, size=125))),
    S("🔄", "Then they flipped it. If you know where the satellite is, you can work out where you are.",
      B(0, 1, EMO("🔄", 40, 200), H("*flip* the idea", 330, 160, at=.4))),
    S("🧭", "That led to the Transit navigation system. A forerunner of GPS.",
      B(0, 1, FLOW([("📡", "Sputnik"), ("🛰️", "Transit"), ("🧭", "GPS")], 60, step=.6), H("the *GPS* family tree", 520, 130, at=2.0))),
))

# 20
T.append(topic(
    "first-computer-mouse-was-wood", "The first computer mouse was made of wood",
    ("🖱️", "The first mouse", "was made of wood", "g", "The <u>wooden mouse</u>", ["Engelbart", "2 wheels", "1968 demo"]),
    "The first computer mouse was a wooden box. 🖱️\n\nIn the 1960s, Douglas Engelbart's team at the Stanford Research Institute built a prototype pointing device: a wooden shell with two metal wheels and one button. It got the name \"mouse\" because the cord looked like a tail. Engelbart showed it to the world in a famous 1968 demonstration.",
    "#computermouse #techhistory #inventions #computers #facts",
    S("🖱️", "The first computer mouse wasn't plastic. It was a little wooden box.",
      B(0, 1, EMO("🪵", 60, 220), H("a *wooden* box", 400, 150, at=.6))),
    S("🔬", "In the nineteen sixties, Douglas Engelbart's team built a new pointing device.",
      B(0, 1, EMO("🔬", 40, 200), H("*Engelbart*'s team", 330, 150, at=.4))),
    S("⚙️", "Inside the wooden shell were two metal wheels, one for each direction. And one button.",
      B(0, 1, TILES([("🪵", "wooden shell"), ("⚙️", "2 wheels"), ("🔘", "1 button")], 60, step=.4))),
    S("🐭", "Why mouse? Because the cord coming out the back looked like a tail.",
      B(0, 1, EMO("🐭", 40, 200), H("the cord was a *tail*", 330, 140, at=.4))),
    S("🎬", "Engelbart showed it to the world in a famous demonstration, in nineteen sixty eight.",
      year(1968, "the big *demo*", "the debut")),
))

# 21
T.append(topic(
    "kevlar-cloudy-liquid", "Kevlar came from a liquid others would have thrown away",
    ("🦺", "Kevlar came from", "a 'bad' liquid", "g", "<u>Stephanie Kwolek</u>'s discovery", ["1965", "cloudy liquid", "5× steel"]),
    "Kevlar came from a liquid most chemists would have thrown away. 🦺\n\nIn 1965, DuPont chemist Stephanie Kwolek was trying to make a strong, light fibre for tyres. One solution came out cloudy and thin — usually a sign of failure. She insisted on testing it anyway. Spun into fibres, it was incredibly strong: by weight, about five times stronger than steel. Today it's used in protective vests, helmets and gloves.",
    "#kevlar #chemistry #womeninscience #inventions #science",
    S("🦺", "One of the strongest fibres ever made came from a liquid most chemists would have thrown away.",
      B(0, 1, EMO("🦺", 60, 220), H("almost *thrown away*", 400, 140, at=.6))),
    S("👩‍🔬", "In nineteen sixty five, chemist Stephanie Kwolek was trying to make a strong, light fibre for tyres.",
      year(1965, "a fibre for *tyres*", "dupont lab")),
    S("🥛", "One solution came out cloudy and thin. Usually, a sign of failure.",
      B(0, 1, VS(("normal", "*clear*", "thick", "g"), ("hers", "^cloudy^", "thin", "a"), 60, size=140))),
    S("🧵", "She insisted on testing it anyway. Spun into fibres, it was incredibly strong.",
      B(0, 1, NUM(0, 5, 60, "×", label="stronger than steel, by weight", size=240, dur=1.0))),
    S("🪖", "Today Kevlar is used in protective vests, helmets, and gloves. Because she didn't give up on it.",
      B(0, 1, TILES([("🦺", "vests"), ("🪖", "helmets"), ("🧤", "gloves")], 60, step=.4), H("*don't* give up", 440, 150, at=1.4))),
))

TOPICS = T
assert len(TOPICS) == 21
