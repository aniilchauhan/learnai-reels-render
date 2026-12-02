"""Learn AI Daily — Food Science: 21 hand-written reels, paper-mint theme.

The science behind everyday food and cooking. Safety-related lines follow mainstream food-safety guidance.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="paper-mint", header="LEARN AI DAILY · FOOD SCIENCE", end_tag="FOOD, EXPLAINED",
              end_line="Follow Learn AI Daily for one food science fact every day.")
CTA_TAGS = "#learnai #foodscience #foodfacts"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "why-onions-make-you-cry", "Why cutting onions makes you cry",
    ("🧅", "Why do onions", "make you cry?", "g", "The onion's <u>chemical defence</u>", ["broken cells", "gas", "chill it"]),
    "Cutting an onion is a chemistry experiment. 🧅\n\nWhen you cut it, you break its cells, and enzymes turn sulphur compounds into a gas (syn-propanethial-S-oxide). The gas reaches your eyes and irritates them, so they make tears to wash it away. Tips: chill the onion first, use a sharp knife (it crushes fewer cells), and cut near a fan or vent.",
    "#onion #cookinghacks #kitchentips #chemistry #science",
    S("🧅", "You're not sad. The onion is attacking you. With chemistry.",
      B(0, 1, EMO("🧅", 60, 220), H("a *chemical* attack", 400, 140, at=.6))),
    S("🔪", "When you cut an onion, you break its cells. Chemicals that were kept apart get mixed.",
      B(0, 1, EMO("🔪", 40, 200), H("broken *cells*", 330, 160, at=.4))),
    S("💨", "Enzymes turn sulphur compounds into an irritating gas. It floats up to your eyes.",
      B(0, 1, FLOW([("🔪", "cut"), ("⚗️", "enzymes"), ("💨", "eye-irritating gas")], 60, step=.6), H("gas *rises*", 520, 160, at=2.0))),
    S("😢", "Your eyes make tears, to wash the irritant away.",
      B(0, 1, EMO("😢", 40, 200), H("tears *wash* it out", 330, 140, at=.4))),
    S("❄️", "Tips: chill the onion first, use a sharp knife, and cut near a fan or vent.",
      B(0, 1, CHK(["Chill it first", "Sharp knife", "Fan or vent nearby"], 80, step=1.0))),
))

# 2
T.append(topic(
    "honey-almost-never-spoils", "Why honey almost never goes bad",
    ("🍯", "Honey that", "doesn't spoil", "g", "Why <u>honey lasts</u>", ["low water", "acidic", "sealed"]),
    "Properly stored honey can last an extremely long time. 🍯\n\nHoney has very little water and lots of sugar, so microbes can't grow — the sugar pulls water out of them. It's also acidic, and an enzyme from bees produces small amounts of hydrogen peroxide. Archaeologists have reported finding preserved honey in ancient Egyptian tombs. Keep it sealed, so it doesn't absorb moisture. Important: honey shouldn't be given to babies under 1 year old.",
    "#honey #foodscience #nature #kitchenfacts #science",
    S("🍯", "Archaeologists have reported finding preserved honey in ancient Egyptian tombs. How does it last so long?",
      B(0, 1, EMO("🍯", 60, 220), H("lasts *thousands* of years", 400, 120, at=.6))),
    S("💧", "Honey has very little water, and lots of sugar. Microbes trying to grow in it get dried out.",
      B(0, 1, VS(("water", "^very low^", "", "a"), ("sugar", "*very high*", "", "g"), 60, size=130))),
    S("🍋", "It's also acidic. And an enzyme from bees produces small amounts of hydrogen peroxide.",
      B(0, 1, TILES([("💧", "low water"), ("🍋", "acidic"), ("🧪", "H₂O₂")], 60, step=.4), H("*triple* defence", 440, 150, at=1.4))),
    S("🫙", "Keep it sealed. Honey can absorb moisture from the air, and then it can ferment.",
      B(0, 1, EMO("🫙", 40, 200), H("keep it *sealed*", 330, 150, at=.4))),
    S("👶", "One important rule: honey shouldn't be given to babies under one year old.",
      B(0, 1, CHK(["Low water + acidic", "Keep the lid closed", "Not for babies under 1"], 80, step=1.0))),
))

# 3
T.append(topic(
    "why-chillies-burn", "Why chillies feel hot, and why water doesn't help",
    ("🌶️", "Chilli burn?", "Don't drink water", "r", "<u>Capsaicin</u> explained", ["heat sensor", "oil-soluble", "milk helps"]),
    "Chillies don't actually burn you — they trick your nerves. 🌶️\n\nCapsaicin, the compound in chillies, activates the same receptor (TRPV1) that detects real heat, so your brain feels \"hot\". Capsaicin dissolves in fat, not water, so water just spreads it around. Milk or yoghurt helps more — fat and the milk protein casein help wash it away.",
    "#chilli #spicyfood #foodscience #indianfood #science",
    S("🌶️", "Spicy food feels hot. But there's no actual heat. Your nerves are being tricked.",
      B(0, 1, EMO("🌶️", 60, 220), H("a *trick*, not heat", 400, 140, at=.6))),
    S("🔥", "Chillies contain capsaicin. It switches on the same sensor that detects real heat.",
      B(0, 1, FLOW([("🌶️", "capsaicin"), ("📡", "heat sensor"), ("🧠", "brain: HOT!")], 60, step=.6), H("a *false* alarm", 520, 150, at=2.0))),
    S("💧", "Capsaicin dissolves in fat, not water. So water just spreads it around your mouth.",
      B(0, 1, VS(("water", "~spreads it~", "", "r"), ("milk/curd", "*helps*", "", "g"), 60, size=125))),
    S("🥛", "Milk or curd works better. The fat, and a milk protein called casein, help wash it away.",
      B(0, 1, TILES([("🥛", "milk"), ("🥣", "curd / yoghurt"), ("🍚", "rice / bread")], 60, step=.4), H("*cool* it down", 440, 150, at=1.4))),
    S("✅", "Next time it's too spicy, skip the water. Reach for dairy.",
      B(0, 1, CHK(["Capsaicin tricks nerves", "Water spreads it", "Dairy helps"], 80, step=1.0))),
))

# 4
T.append(topic(
    "bananas-are-berries", "A banana is a berry. A strawberry isn't.",
    ("🍌", "Banana = berry", "Strawberry = not", "a", "The botanical <u>berry</u> rule", ["one flower", "seeds inside", "surprises"]),
    "In botany, a banana is a berry — and a strawberry isn't. 🍌\n\nBotanists define a berry as a fleshy fruit that develops from a single flower's ovary, usually with seeds inside. Bananas, tomatoes, grapes and even aubergines (brinjal) fit. Strawberries don't: their tiny \"seeds\" on the outside are actually separate fruits.",
    "#banana #botany #foodfacts #science #funfacts",
    S("🍌", "Scientifically, a banana is a berry. And a strawberry isn't.",
      B(0, 1, VS(("banana", "*berry ✓*", "", "g"), ("strawberry", "~not ✗~", "", "r"), 60, size=140))),
    S("🌸", "In botany, a berry is a fleshy fruit that grows from one flower's ovary, usually with seeds inside.",
      B(0, 1, FLOW([("🌸", "one flower"), ("🫐", "fleshy fruit"), ("🌱", "seeds inside")], 60, step=.6), H("the *botany* rule", 520, 150, at=2.0))),
    S("🍅", "Bananas fit. So do tomatoes, grapes, and even brinjal.",
      B(0, 1, TILES([("🍅", "tomato"), ("🍇", "grapes"), ("🍆", "brinjal")], 60, step=.4), H("all *berries*", 440, 160, at=1.4))),
    S("🍓", "Strawberries don't. Those tiny seeds on the outside are actually separate little fruits.",
      B(0, 1, EMO("🍓", 40, 200), H("seeds on the *outside*", 330, 140, at=.4))),
    S("🧠", "So in the kitchen, it's a strawberry. In a botany lab, it's something else.",
      B(0, 1, CHK(["Banana: berry", "Tomato: berry", "Strawberry: not a berry"], 80, step=1.0))),
))

# 5
T.append(topic(
    "why-bread-goes-stale", "Bread goes stale faster in the fridge",
    ("🍞", "Fridge makes bread", "stale faster", "a", "Why bread goes <u>stale</u>", ["starch", "fridge ✗", "freezer ✓"]),
    "Stale bread isn't just dry bread. 🍞\n\nAs bread cools and sits, its starch molecules slowly re-crystallise (called retrogradation), which makes it firm and dry-tasting. This happens fastest at fridge temperatures — so refrigerating bread usually makes it go stale faster. Freezing slows it down a lot, and toasting can temporarily reverse it. (In humid weather, a fridge can still help prevent mould.)",
    "#bread #kitchentips #foodscience #baking #science",
    S("🍞", "You put bread in the fridge to keep it fresh. It might actually go stale faster.",
      B(0, 1, EMO("🍞", 60, 220), H("the fridge *mistake*", 400, 140, at=.6))),
    S("🔬", "Stale bread isn't just dry. Its starch slowly re crystallises, making it firm.",
      B(0, 1, H("starch *re-crystallises*", 60, 130), LAB("called retrogradation", 280, at=.6))),
    S("❄️", "This happens fastest at fridge temperatures.",
      B(0, 1, BARS([("Fridge", 90, "r"), ("Room temp", 50, "a"), ("Freezer", 10, "g")], 60, show=False), H("staling *speed*", 380, 150, at=1.0))),
    S("🧊", "Freezing slows it down a lot. And toasting can temporarily reverse it.",
      B(0, 1, VS(("freezer", "*slows*", "staling", "g"), ("toaster", "*revives*", "for a while", "g"), 60, size=140))),
    S("💡", "In very humid weather, the fridge can still help stop mould. Otherwise, freeze it.",
      B(0, 1, CHK(["Fridge: stale faster", "Freezer: keeps fresh", "Toast to revive"], 80, step=1.0))),
))

# 6
T.append(topic(
    "maillard-reaction-browning", "Why browned food tastes so good",
    ("🍳", "Why does brown food", "taste so good?", "g", "The <u>Maillard</u> reaction", ["sugars + protein", "high heat", "flavour"]),
    "Toast, roasted coffee, grilled paneer, crispy dosa — that golden-brown flavour has a name. 🍳\n\nThe Maillard reaction happens when amino acids (from protein) and sugars react under high, fairly dry heat, creating hundreds of flavour and aroma compounds. It's why boiled food tastes different from roasted food: water keeps the surface too cool for much browning.",
    "#maillardreaction #cooking #foodscience #chef #science",
    S("🍳", "Toast, roasted coffee, grilled paneer, crispy dosa. That golden brown flavour has a scientific name.",
      B(0, 1, TILES([("🍞", "toast"), ("☕", "coffee"), ("🥞", "dosa")], 60, step=.4), H("*golden* brown", 440, 160, at=1.4))),
    S("🧪", "It's called the Maillard reaction. Proteins and sugars react together under high heat.",
      B(0, 1, FLOW([("🥩", "protein"), ("🍬", "sugars"), ("🔥", "high heat")], 60, step=.6), H("the *Maillard* reaction", 520, 130, at=2.0))),
    S("✨", "It creates hundreds of new flavour and aroma compounds.",
      B(0, 1, SCATTER("✨", [[180, 100], [480, 60], [800, 120], [320, 280], [660, 300]], 40, size=100), H("*hundreds* of flavours", 460, 130, at=1.0))),
    S("💧", "That's why boiled food tastes different. Water keeps the surface too cool to brown.",
      B(0, 1, VS(("boiled", "^pale^", "no browning", "a"), ("roasted", "*golden*", "browned", "g"), 60, size=140))),
    S("✅", "For more flavour: dry the surface, use a hot pan, and don't overcrowd it.",
      B(0, 1, CHK(["Dry the surface", "Hot pan", "Don't overcrowd"], 80, step=1.0))),
))

# 7
T.append(topic(
    "why-popcorn-pops", "What actually happens when popcorn pops",
    ("🍿", "Inside every", "popcorn kernel", "g", "Why <u>popcorn</u> pops", ["water", "steam", "pressure"]),
    "Every popcorn kernel is a tiny pressure cooker. 🍿\n\nInside the hard hull is starch and a little water. When heated, the water turns to steam, and pressure builds because the hull holds it in. At around 180°C, the hull bursts, and the soft starch puffs out and sets into the fluffy shape. Kernels that don't pop often have a damaged hull or too little moisture.",
    "#popcorn #movienight #foodscience #physics #science",
    S("🍿", "Every popcorn kernel is a tiny pressure cooker, waiting to explode.",
      B(0, 1, EMO("🍿", 60, 220), H("a tiny *pressure cooker*", 400, 130, at=.6))),
    S("💧", "Inside the hard shell is starch, and a little bit of water.",
      B(0, 1, VS(("outside", "*hard hull*", "", "g"), ("inside", "*starch + water*", "", "g"), 60, size=105))),
    S("♨️", "When heated, the water turns to steam. The hard hull traps it, so pressure builds up.",
      B(0, 1, FLOW([("🔥", "heat"), ("♨️", "steam"), ("💥", "pressure")], 60, step=.6), H("pressure *builds*", 520, 150, at=2.0))),
    S("💥", "At around one hundred and eighty degrees, the hull bursts, and the starch puffs out.",
      B(0, 1, NUM(20, 180, 60, "°C", label="the hull bursts around here", size=240, dur=1.0))),
    S("🫘", "Kernels that don't pop often have a cracked hull, or too little moisture.",
      B(0, 1, CHK(["Water → steam", "Hull holds pressure", "Pop at ~180°C"], 80, step=1.0))),
))

# 8
T.append(topic(
    "why-cut-apples-turn-brown", "Why cut apples turn brown, and how to stop it",
    ("🍎", "Why do cut apples", "turn brown?", "g", "<u>Enzymatic browning</u>", ["oxygen", "enzyme", "lemon juice"]),
    "Cut an apple, and within minutes it starts turning brown. 🍎\n\nCutting breaks cells, letting an enzyme (polyphenol oxidase) react with oxygen and natural compounds in the fruit, forming brown pigments. It's harmless. To slow it: a squeeze of lemon juice (the acid slows the enzyme), cover it to limit air, or keep it cold. Bananas, potatoes and avocados brown for similar reasons.",
    "#apple #kitchenhacks #foodscience #lunchbox #science",
    S("🍎", "Cut an apple, and in minutes it starts turning brown. It's not rotting. It's a chemical reaction.",
      B(0, 1, VS(("just cut", "*white*", "", "g"), ("minutes later", "^brown^", "", "a"), 60, size=150))),
    S("🔪", "Cutting breaks cells, and releases an enzyme, called polyphenol oxidase.",
      B(0, 1, EMO("🔪", 40, 200), H("an *enzyme* escapes", 330, 140, at=.4))),
    S("💨", "It reacts with oxygen in the air, and compounds in the fruit, forming brown pigments.",
      B(0, 1, FLOW([("⚗️", "enzyme"), ("💨", "+ oxygen"), ("🟤", "brown")], 60, step=.6), H("*harmless* browning", 520, 140, at=2.0))),
    S("🍋", "To slow it, squeeze on some lemon juice. The acid slows the enzyme down.",
      B(0, 1, TILES([("🍋", "lemon juice"), ("🫙", "cover it"), ("❄️", "keep it cold")], 60, step=.4), H("*slow* it down", 440, 150, at=1.4))),
    S("🥑", "Bananas, potatoes and avocados turn brown for similar reasons.",
      B(0, 1, CHK(["Enzyme + oxygen", "Harmless", "Lemon, cover, chill"], 80, step=1.0))),
))

# 9
T.append(topic(
    "why-mint-feels-cold", "Why mint feels cold even though it isn't",
    ("🌿", "Mint isn't cold.", "So why does it feel cold?", "g", "<u>Menthol</u> and your cold sensor", ["TRPM8", "brain trick", "opposite of chilli"]),
    "Mint makes your mouth feel cold — but its temperature doesn't change. 🌿\n\nMenthol, found in mint, activates a nerve receptor called TRPM8 — the one that normally detects cool temperatures. Your brain reads the signal as \"cold\". It's the opposite trick to chillies, which activate a heat sensor.",
    "#mint #menthol #foodscience #brain #science",
    S("🌿", "Mint makes your mouth feel cold. But nothing actually gets colder.",
      B(0, 1, EMO("🌿", 60, 220), H("cold, without the *cold*", 400, 130, at=.6))),
    S("🧊", "Your nerves have a cold sensor. It normally fires when something cool touches you.",
      B(0, 1, H("a *cold* sensor", 60, 180), LAB("called trpm8", 300, at=.6))),
    S("🌱", "Menthol, the compound in mint, switches that sensor on. Without any real cold.",
      B(0, 1, FLOW([("🌿", "menthol"), ("📡", "cold sensor"), ("🧠", "brain: COLD!")], 60, step=.6), H("a *false* alarm", 520, 150, at=2.0))),
    S("🌶️", "It's the opposite trick to chillies, which switch on a heat sensor.",
      B(0, 1, VS(("mint", "*feels cold*", "menthol", "g"), ("chilli", "^feels hot^", "capsaicin", "a"), 60, size=120))),
    S("🧠", "So that icy feeling? It's your brain, being fooled.",
      B(0, 1, CHK(["Menthol → cold sensor", "No real temperature change", "Chilli does the opposite"], 80, step=1.0))),
))

# 10
T.append(topic(
    "cashews-grow-on-cashew-apples", "Cashews grow outside a fruit",
    ("🌰", "Cashews grow", "outside a fruit", "g", "The strange <u>cashew</u>", ["cashew apple", "toxic shell", "processed"]),
    "Cashews grow in a very strange way. 🌰\n\nEach cashew nut hangs below a fruit called the cashew apple, inside a hard shell. The shell contains an irritating oil (related to the irritant in poison ivy), so cashews must be carefully processed — usually roasted or steamed — before they're safe to sell. That's one reason they cost more than many other nuts. India is one of the world's biggest cashew producers and processors.",
    "#cashew #kaju #foodfacts #nature #india",
    S("🌰", "Cashews don't grow inside a fruit, like most nuts. They hang outside one.",
      B(0, 1, EMO("🌰", 60, 220), H("hanging *outside*", 400, 150, at=.6))),
    S("🍎", "Each nut hangs below a fruit, called the cashew apple.",
      B(0, 1, VS(("on top", "*cashew apple*", "fruit", "g"), ("below", "*the nut*", "in a shell", "g"), 60, size=110))),
    S("⚠️", "The shell contains an irritating oil, related to the irritant in poison ivy.",
      B(0, 1, EMO("⚠️", 40, 200), H("an *irritating* shell", 330, 140, at=.4))),
    S("🔥", "So cashews must be carefully processed, usually roasted or steamed, before they're safe to sell.",
      B(0, 1, FLOW([("🌳", "harvest"), ("🔥", "steam / roast"), ("🌰", "shell removed")], 60, step=.6), H("careful *processing*", 520, 140, at=2.0))),
    S("🇮🇳", "That's one reason cashews cost more. And India is one of the world's biggest cashew producers.",
      B(0, 1, CHK(["Grows below a fruit", "Shell is irritating", "Always processed"], 80, step=1.0))),
))

# 11
T.append(topic(
    "peanuts-are-not-nuts", "Peanuts aren't actually nuts",
    ("🥜", "Peanuts aren't", "nuts", "a", "Peanuts are <u>legumes</u>", ["grow underground", "bean family", "allergies"]),
    "Peanuts aren't true nuts. 🥜\n\nThey're legumes — the same plant family as beans, peas and lentils. Peanuts grow in pods underground: after the flower is pollinated, a stalk pushes down into the soil, and the pods develop there. Note: peanut allergy and tree-nut allergy are different, but some people have both — always follow medical advice.",
    "#peanut #moongphali #foodfacts #botany #science",
    S("🥜", "Peanuts aren't nuts. Botanically, they're closer to dal.",
      B(0, 1, EMO("🥜", 60, 220), H("closer to *dal*", 400, 160, at=.6))),
    S("🫘", "Peanuts are legumes. The same plant family as beans, peas and lentils.",
      B(0, 1, TILES([("🫘", "beans"), ("🫛", "peas"), ("🥜", "peanuts")], 60, step=.4), H("the *legume* family", 440, 140, at=1.4))),
    S("⬇️", "And they grow underground. After the flower is pollinated, a stalk pushes down into the soil.",
      B(0, 1, FLOW([("🌼", "flower"), ("⬇️", "stalk goes down"), ("🥜", "pods in soil")], 60, step=.6), H("they grow *underground*", 520, 130, at=2.0))),
    S("🌰", "True nuts, like hazelnuts, grow on trees, with a hard shell around one seed.",
      B(0, 1, VS(("peanut", "^legume^", "underground", "a"), ("hazelnut", "*true nut*", "on trees", "g"), 60, size=125))),
    S("⚕️", "Peanut allergy and tree nut allergy are different. But some people have both. Follow medical advice.",
      B(0, 1, CHK(["Peanuts = legumes", "Grow underground", "Allergies differ"], 80, step=1.0))),
))

# 12
T.append(topic(
    "why-cold-drinks-stay-fizzy", "Why cold soda stays fizzy longer",
    ("🥤", "Why warm soda", "goes flat", "g", "<u>Carbonation</u> explained", ["CO₂", "pressure", "cold holds gas"]),
    "Ever noticed warm soda goes flat faster? 🥤\n\nFizzy drinks have carbon dioxide dissolved under pressure. Opening the bottle releases the pressure, so the gas starts escaping as bubbles. Cold liquids can hold more dissolved gas than warm ones — so a cold drink stays fizzy longer. Tip: close the cap tightly and store it cold.",
    "#soda #fizzy #foodscience #chemistry #science",
    S("🥤", "Open a warm soda, and it fizzes over, then goes flat fast. Here's why.",
      B(0, 1, EMO("🥤", 60, 220), H("warm = *flat*", 400, 160, at=.6))),
    S("🫧", "Fizzy drinks have carbon dioxide gas dissolved in them, under pressure.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("dissolved *CO₂*", 420, 150, at=1.0))),
    S("🔓", "Open the bottle, the pressure drops, and the gas escapes as bubbles.",
      B(0, 1, FLOW([("🔒", "pressure"), ("🔓", "open"), ("🫧", "bubbles escape")], 60, step=.6), H("*psssst*", 520, 170, at=2.0))),
    S("❄️", "Cold liquids can hold more dissolved gas than warm ones. So cold soda stays fizzy longer.",
      B(0, 1, VS(("cold", "*holds gas*", "", "g"), ("warm", "^lets it go^", "", "a"), 60, size=125))),
    S("✅", "Tip: close the cap tightly, and keep it cold.",
      B(0, 1, CHK(["Gas under pressure", "Cold holds more gas", "Cap tight, keep cold"], 80, step=1.0))),
))

# 13
T.append(topic(
    "salt-in-pasta-water-myth", "Salt doesn't make water boil faster",
    ("🧂", "Salt makes water", "boil faster?", "a", "The <u>salted water</u> myth", ["tiny effect", "flavour", "season it"]),
    "Adding salt to water doesn't make it boil faster. 🧂\n\nSalt actually raises the boiling point — but by such a tiny amount at cooking quantities that you'd never notice. The bubbles you see when you add salt come from it giving gas a place to form. The real reason to salt pasta or rice water? Flavour — it seasons the food from inside.",
    "#cookingmyths #pasta #kitchentips #foodscience #science",
    S("🧂", "Many people add salt to make water boil faster. It doesn't.",
      B(0, 1, H("boils *faster*?", 60, 180), STAMP("myth", 700, 240, at=1.0))),
    S("🌡️", "Salt actually raises the boiling point. But at cooking amounts, by a tiny fraction of a degree.",
      B(0, 1, VS(("plain water", "*100°C*", "at sea level", "g"), ("a pinch of salt", "*≈100°C*", "barely changes", "g"), 60, size=120))),
    S("🫧", "The burst of bubbles when you add salt? The grains just give dissolved gas a place to form.",
      B(0, 1, EMO("🫧", 40, 200), H("not *boiling* faster", 330, 140, at=.4))),
    S("🍝", "The real reason to salt pasta or rice water is flavour. It seasons the food from inside.",
      B(0, 1, EMO("🍝", 40, 200), H("it's for *flavour*", 330, 150, at=.4))),
    S("✅", "So salt for taste. Not for speed.",
      B(0, 1, CHK(["Barely changes boiling point", "Bubbles ≠ boiling", "Salt is for flavour"], 80, step=1.0))),
))

# 14
T.append(topic(
    "green-potatoes-warning", "Why you shouldn't ignore green potatoes",
    ("🥔", "Green potato?", "Read this", "r", "<u>Green potatoes</u> and solanine", ["light exposure", "cut it away", "store dark"]),
    "Green patches on potatoes are a warning sign. 🥔\n\nThe green itself is chlorophyll, which forms when potatoes are exposed to light — harmless on its own. But light exposure also raises solanine, a natural toxin that can cause stomach upset in larger amounts. Food-safety advice: cut away green parts and sprouts generously; if a potato is very green or tastes bitter, throw it away. Store potatoes in a cool, dark place.",
    "#potato #foodsafety #kitchentips #aloo #health",
    S("🥔", "Your potato has green patches. Most people ignore them. Here's why you shouldn't.",
      B(0, 1, EMO("🥔", 60, 220), H("green *patches*", 400, 150, at=.6))),
    S("☀️", "The green is chlorophyll. It forms when potatoes are exposed to light. That part is harmless.",
      B(0, 1, EMO("☀️", 40, 200), H("caused by *light*", 330, 150, at=.4))),
    S("⚠️", "But light also raises solanine, a natural toxin. In larger amounts, it can upset your stomach.",
      B(0, 1, VS(("green colour", "*harmless*", "chlorophyll", "g"), ("comes with", "~solanine~", "natural toxin", "r"), 60, size=120))),
    S("🔪", "Cut away green parts and sprouts generously. If it's very green, or tastes bitter, throw it away.",
      B(0, 1, TILES([("🔪", "cut green parts"), ("🌱", "remove sprouts"), ("🗑️", "very green? bin")], 60, step=.4))),
    S("🌑", "Prevent it by storing potatoes in a cool, dark place.",
      B(0, 1, CHK(["Cut away green bits", "Bitter? Throw it out", "Store cool & dark"], 80, step=1.0))),
))

# 15
T.append(topic(
    "why-fresh-pineapple-stings", "Why pineapple makes your tongue tingle",
    ("🍍", "Pineapple is", "digesting you back", "g", "<u>Bromelain</u> explained", ["enzyme", "breaks protein", "cooking stops it"]),
    "That tingly, sore feeling after eating lots of pineapple? 🍍\n\nFresh pineapple contains bromelain, a group of enzymes that break down proteins — including those on the surface of your tongue and mouth. Your body quickly repairs it. Cooking or canning destroys bromelain, which is why canned pineapple doesn't sting as much, and why fresh pineapple can stop gelatin jelly from setting.",
    "#pineapple #foodscience #enzymes #kitchenfacts #science",
    S("🍍", "Eat a lot of fresh pineapple, and your mouth starts to tingle. In a way, the pineapple is eating you back.",
      B(0, 1, EMO("🍍", 60, 220), H("it's *eating* you back", 400, 130, at=.6))),
    S("🧪", "Fresh pineapple contains bromelain. Enzymes that break down proteins.",
      B(0, 1, H("*Bromelain*", 60, 200), LAB("protein-breaking enzymes", 320, at=.6))),
    S("👅", "Including the proteins on the surface of your tongue. Don't worry, your body repairs it quickly.",
      B(0, 1, EMO("👅", 40, 200), H("*quickly* repaired", 330, 150, at=.4))),
    S("🥫", "Cooking or canning destroys bromelain. So canned pineapple doesn't sting as much.",
      B(0, 1, VS(("fresh", "^tingles^", "enzymes active", "a"), ("canned", "*mild*", "enzymes gone", "g"), 60, size=140))),
    S("🍮", "It's also why fresh pineapple can stop gelatin jelly from setting.",
      B(0, 1, CHK(["Bromelain breaks protein", "Cooking stops it", "Ruins gelatin jelly"], 80, step=1.0))),
))

# 16
T.append(topic(
    "leftover-rice-safety", "The leftover rice rule most people don't know",
    ("🍚", "Leftover rice?", "Cool it fast", "r", "<u>Rice</u> food safety", ["spores", "1 hour", "eat within a day"]),
    "Leftover rice needs a little care. 🍚\n\nUncooked rice can contain spores of a bacterium (Bacillus cereus) that can survive cooking. If cooked rice sits warm at room temperature, they can grow and produce toxins that reheating may not destroy. UK food-safety advice: cool rice quickly (ideally within about an hour), refrigerate it, eat it within 24 hours, reheat it only once, until steaming hot.",
    "#foodsafety #rice #leftovers #kitchentips #health",
    S("🍚", "Leaving cooked rice out for hours, then reheating it? There's a food safety rule most people don't know.",
      B(0, 1, EMO("🍚", 60, 220), H("the *rice* rule", 400, 160, at=.6))),
    S("🦠", "Uncooked rice can contain bacterial spores that survive cooking.",
      B(0, 1, EMO("🦠", 40, 200), H("spores *survive*", 330, 150, at=.4))),
    S("⏳", "If cooked rice sits warm for hours, they can grow and make toxins that reheating may not destroy.",
      B(0, 1, FLOW([("🍚", "cooked rice"), ("⏳", "left warm"), ("⚠️", "toxins")], 60, step=.6), H("time *matters*", 520, 150, at=2.0))),
    S("❄️", "So cool it quickly, ideally within about an hour, and put it in the fridge.",
      B(0, 1, H("*≤ 1 hour*", 60, 220), LAB("cool & refrigerate within", 340, at=.6))),
    S("✅", "Eat it within twenty four hours. Reheat it only once, until steaming hot.",
      B(0, 1, CHK(["Cool fast, refrigerate", "Eat within 24 hours", "Reheat once, piping hot"], 80, step=1.0))),
))

# 17
T.append(topic(
    "egg-float-test", "The egg float test explained",
    ("🥚", "Sink or float?", "The egg test", "g", "The <u>egg float</u> test", ["air cell", "older = floats", "check smell"]),
    "Why do older eggs float? 🥚\n\nEggshells are porous. Over time, moisture escapes and air gets in, so the air pocket inside the egg grows. Fresh eggs sink and lie flat; older eggs tilt or stand up; very old eggs may float. Floating means older, not automatically bad — but if an egg smells off when cracked, throw it away. Follow the date on the pack.",
    "#eggs #kitchenhacks #foodscience #cookingtips #science",
    S("🥚", "Put an egg in a glass of water. Whether it sinks or floats tells you something.",
      B(0, 1, EMO("🥚", 60, 220), H("*sink* or *float*?", 400, 150, at=.6))),
    S("🫧", "Eggshells have tiny pores. Over time, moisture escapes, and air gets in.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("tiny *pores*", 420, 160, at=1.0))),
    S("🎈", "So the air pocket inside the egg grows bigger with age. More air, more floating.",
      B(0, 1, BARS([("Fresh egg", 15, "g"), ("Older egg", 55, "a"), ("Very old", 90, "r")], 60, show=False), H("air pocket *size*", 380, 140, at=1.0))),
    S("⬇️", "Fresh eggs sink and lie flat. Older ones tilt, or stand up. Very old ones may float.",
      B(0, 1, TILES([("⬇️", "sinks: fresh"), ("↗️", "tilts: older"), ("⬆️", "floats: old")], 60, step=.4))),
    S("👃", "Floating means older, not automatically bad. But if it smells off when cracked, throw it away.",
      B(0, 1, CHK(["Sinks = fresh", "Floats = older", "Bad smell = bin"], 80, step=1.0))),
))

# 18
T.append(topic(
    "vanilla-comes-from-orchids", "Vanilla comes from an orchid",
    ("🌸", "Vanilla comes", "from an orchid", "g", "The story of <u>vanilla</u>", ["orchid pods", "hand-pollinated", "Edmond Albius"]),
    "Vanilla comes from the seed pods of an orchid. 🌸\n\nOutside its native Mexico and Central America, the vanilla flower's natural pollinators are missing, so on most farms each flower is pollinated by hand. The simple hand-pollination technique widely used today was developed in 1841 by Edmond Albius, a 12-year-old enslaved boy on the island of Réunion. After that, the pods still need months of curing. That's why real vanilla is so expensive.",
    "#vanilla #foodhistory #orchid #foodfacts #history",
    S("🌸", "Vanilla comes from an orchid. And almost every vanilla flower on farms is pollinated by hand.",
      B(0, 1, EMO("🌸", 60, 220), H("from an *orchid*", 400, 150, at=.6))),
    S("🌱", "Vanilla is the seed pod of the vanilla orchid, native to Mexico and Central America.",
      B(0, 1, VS(("the plant", "*orchid*", "", "g"), ("the spice", "*seed pod*", "", "g"), 60, size=140))),
    S("🐝", "Elsewhere, its natural pollinators are missing. So on most farms, each flower is pollinated by hand.",
      B(0, 1, EMO("✋", 40, 200), H("pollinated by *hand*", 330, 140, at=.4))),
    S("👦", "The hand technique widely used today was developed in eighteen forty one, by Edmond Albius. A twelve year old enslaved boy, on the island of Réunion.",
      B(0, 1, LAB("edmond albius, age 12", 40), H("*1841*", 100, 260), H("the *hand* method", 420, 140, at=1.0))),
    S("💰", "Then the pods need months of curing. That's why real vanilla is so expensive.",
      B(0, 1, FLOW([("✋", "hand-pollinate"), ("🌱", "pods grow"), ("⏳", "months curing")], 60, step=.6), H("*slow* & costly", 520, 150, at=2.0))),
))

# 19
T.append(topic(
    "saffron-most-expensive-spice", "Why saffron is the world's most expensive spice",
    ("🌺", "Why is saffron", "so expensive?", "g", "The cost of <u>saffron</u>", ["3 threads/flower", "hand-picked", "Kashmir"]),
    "Saffron is often called the world's most expensive spice by weight. 🌺\n\nEach crocus flower has just three red threads (stigmas), and they're picked by hand. It takes roughly 150,000 flowers to make one kilogram of dried saffron. The flowers bloom only for a short window each autumn. In India, Kashmir's saffron is famous and has a GI tag.",
    "#saffron #kesar #kashmir #spices #foodfacts",
    S("🌺", "Saffron is often called the most expensive spice in the world, by weight. Here's why.",
      B(0, 1, EMO("🌺", 60, 220), H("the *priciest* spice", 400, 140, at=.6))),
    S("🧵", "Each crocus flower has just three red threads. Those threads are the saffron.",
      B(0, 1, H("*3* threads", 60, 220), LAB("per flower", 340, at=.6))),
    S("✋", "And they're picked by hand, one flower at a time.",
      B(0, 1, EMO("✋", 40, 200), H("picked by *hand*", 330, 150, at=.4))),
    S("🌸", "It takes roughly one hundred and fifty thousand flowers, to make one kilogram of dried saffron.",
      B(0, 1, NUM(0, 150000, 60, "", label="flowers for ~1 kg", size=200, dur=1.2))),
    S("🏔️", "The flowers bloom only for a short window each autumn. In India, Kashmir's saffron is famous.",
      B(0, 1, CHK(["3 threads per flower", "Hand-picked", "Short harvest season"], 80, step=1.0))),
))

# 20
T.append(topic(
    "tomatoes-lose-flavour-in-fridge", "Why fridge tomatoes taste bland",
    ("🍅", "Fridge tomatoes", "taste bland?", "a", "<u>Cold</u> vs tomato flavour", ["below ~12°C", "aroma lost", "counter first"]),
    "Ripe tomatoes tend to taste best when not kept in the fridge. 🍅\n\nResearch has found that storing tomatoes in cold temperatures can reduce the activity of genes that produce flavour and aroma compounds, and chilling can make the texture mealy. Best practice: keep ripe tomatoes at room temperature and eat them within a few days. If you must refrigerate, let them come back to room temperature before eating.",
    "#tomato #kitchentips #foodscience #cooking #science",
    S("🍅", "Your tomatoes taste bland? The fridge might be the reason.",
      B(0, 1, EMO("🍅", 60, 220), H("the fridge *problem*", 400, 140, at=.6))),
    S("❄️", "Research has found that cold storage can reduce the genes that make a tomato's flavour and aroma.",
      B(0, 1, VS(("room temp", "*flavour*", "aroma intact", "g"), ("fridge", "^bland^", "aroma lost", "a"), 60, size=140))),
    S("🥄", "Chilling can also make the texture mealy and soft.",
      B(0, 1, EMO("🥄", 40, 200), H("*mealy* texture", 330, 150, at=.4))),
    S("🏠", "Keep ripe tomatoes at room temperature, out of direct sun, and eat them within a few days.",
      B(0, 1, TILES([("🏠", "room temp"), ("🌤️", "no direct sun"), ("📅", "eat soon")], 60, step=.4))),
    S("✅", "If you must refrigerate, let them warm back up before eating.",
      B(0, 1, CHK(["Counter, not fridge", "Eat within days", "Warm before eating"], 80, step=1.0))),
))

# 21
T.append(topic(
    "why-bread-dough-rises", "What makes dough rise",
    ("🍞", "What makes", "dough rise?", "g", "<u>Yeast</u> at work", ["sugar", "CO₂ bubbles", "gluten net"]),
    "Dough rises because tiny living things are breathing in it. 🍞\n\nYeast is a single-celled fungus. It eats sugars in the flour and releases carbon dioxide gas (and a little alcohol). Kneading builds gluten, a stretchy protein network that traps those gas bubbles, so the dough puffs up. In the oven, the gas expands, the yeast dies, the alcohol cooks off, and the structure sets.",
    "#bread #baking #yeast #foodscience #science",
    S("🍞", "Bread dough rises because millions of tiny living things are eating, and releasing gas.",
      B(0, 1, EMO("🍞", 60, 220), H("tiny *living* bakers", 400, 140, at=.6))),
    S("🦠", "Yeast is a single celled fungus. It eats sugars in the flour.",
      B(0, 1, SCATTER("🟡", [[180, 100], [480, 60], [800, 120], [320, 280], [660, 300]], 40, size=80), H("*yeast* eats sugar", 460, 140, at=1.0))),
    S("🫧", "As it eats, it releases carbon dioxide gas, and a little alcohol.",
      B(0, 1, FLOW([("🍬", "sugar"), ("🦠", "yeast"), ("🫧", "CO₂ gas")], 60, step=.6), H("gas *bubbles*", 520, 160, at=2.0))),
    S("🕸️", "Kneading builds gluten, a stretchy net of protein, that traps those bubbles. So the dough puffs up.",
      B(0, 1, VS(("kneading", "*gluten*", "stretchy net", "g"), ("result", "*rises*", "trapped gas", "g"), 60, size=140))),
    S("🔥", "In the oven, the gas expands, the yeast dies, the alcohol cooks off, and the bread sets.",
      B(0, 1, CHK(["Yeast eats sugar", "Releases CO₂", "Gluten traps it"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
