"""Learn AI Daily — Future Tech: 21 hand-written reels, dark theme.

Emerging technologies explained simply. Claims are kept measured: what works today, what's still being tested.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · FUTURE TECH", end_tag="THE FUTURE, EXPLAINED",
              end_line="Follow Learn AI Daily for one future tech idea every day.")
CTA_TAGS = "#learnai #futuretech #innovation"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "quantum-computers-explained", "Quantum computers, explained simply",
    ("⚛️", "Quantum computers", "in 30 seconds", "g", "<u>Qubits</u> explained", ["0 and 1", "superposition", "not for everything"]),
    "Quantum computers don't just run faster — they work differently. ⚛️\n\nA normal bit is 0 or 1. A qubit can be in a superposition — a combination of 0 and 1 — and qubits can be entangled, linking their states. For certain problems, like simulating molecules or some kinds of maths, quantum algorithms could be dramatically faster. But today's machines are small and error-prone, and they won't replace your laptop.",
    "#quantumcomputing #qubits #tech #science #future",
    S("⚛️", "Quantum computers aren't just faster computers. They work in a completely different way.",
      B(0, 1, EMO("⚛️", 60, 220), H("a *different* kind of computer", 400, 120, at=.6))),
    S("🔢", "A normal bit is either zero or one. A qubit can be in a combination of both, called superposition.",
      B(0, 1, VS(("bit", "*0 or 1*", "", "g"), ("qubit", "*0 and 1*", "superposition", "g"), 60, size=140))),
    S("🔗", "Qubits can also be entangled, so their states are linked. Together, these let some calculations work in new ways.",
      B(0, 1, EMO("🔗", 40, 200), H("*entangled* qubits", 330, 150, at=.4))),
    S("🧪", "For certain problems, like simulating molecules, they could be dramatically faster.",
      B(0, 1, TILES([("🧪", "molecules"), ("💊", "new drugs"), ("🔐", "some maths")], 60, step=.4), H("*special* problems", 440, 150, at=1.4))),
    S("⚠️", "But today's machines are small and make lots of errors. And they won't replace your laptop.",
      B(0, 1, CHK(["Qubits: 0 and 1", "Great for some problems", "Still early and error-prone"], 80, step=1.0))),
))

# 2
T.append(topic(
    "nuclear-fusion-ignition", "Fusion: the power source of the Sun, on Earth",
    ("☀️", "Making a star", "on Earth", "g", "<u>Nuclear fusion</u>", ["joining atoms", "2022 milestone", "not ready yet"]),
    "Fusion is how the Sun makes energy — by joining light atoms together. ☀️\n\nUnlike today's nuclear plants (which split atoms, called fission), fusion produces no long-lived high-level waste and can't run away into a meltdown. In December 2022, the US National Ignition Facility got more energy out of a fusion reaction than the laser energy delivered to its fuel — a historic first. But making fusion power plants practical and affordable is still years, likely decades, away.",
    "#fusion #nuclearenergy #cleanenergy #science #future",
    S("☀️", "Scientists are trying to build a tiny star on Earth. To make clean electricity.",
      B(0, 1, EMO("☀️", 60, 220), H("a star on *Earth*", 400, 150, at=.6))),
    S("⚛️", "Fusion means joining light atoms together, releasing huge energy. It's how the Sun shines.",
      B(0, 1, VS(("fission", "^split^", "today's plants", "a"), ("fusion", "*join*", "like the Sun", "g"), 60, size=150))),
    S("♻️", "Fusion doesn't produce long lived high level waste, and it can't run away into a meltdown.",
      B(0, 1, TILES([("🌱", "no CO₂"), ("♻️", "less waste"), ("🛑", "no meltdown")], 60, step=.4), H("the *dream*", 440, 160, at=1.4))),
    S("🔬", "In December twenty twenty two, a US lab got more energy out of a fusion reaction than the laser energy put into the fuel. A first.",
      B(0, 1, LAB("national ignition facility", 40), H("*2022*", 100, 260), H("energy *gain*", 420, 150, at=1.0))),
    S("⏳", "But practical, affordable fusion power plants are still years, likely decades, away.",
      B(0, 1, CHK(["Joins atoms", "Big milestone in 2022", "Power plants: not yet"], 80, step=1.0))),
))

# 3
T.append(topic(
    "crispr-gene-editing", "CRISPR: scissors for DNA",
    ("✂️", "Editing DNA", "like text", "g", "<u>CRISPR</u> gene editing", ["find", "cut", "2023 therapy"]),
    "CRISPR lets scientists edit DNA with remarkable precision. ✂️\n\nIt uses a guide molecule to find a specific DNA sequence and an enzyme (like Cas9) to cut it — so genes can be disabled or changed. Jennifer Doudna and Emmanuelle Charpentier won the 2020 Nobel Prize in Chemistry for developing it. In 2023, the first CRISPR-based therapy (for sickle cell disease) was approved in the UK and US. Big ethical questions remain, especially around editing embryos.",
    "#crispr #genetics #biotech #science #future",
    S("✂️", "Imagine editing DNA like editing text. Find a word, cut it, fix it. That's CRISPR.",
      B(0, 1, EMO("🧬", 60, 220), H("*edit* DNA", 400, 170, at=.6))),
    S("🎯", "A guide molecule finds the exact DNA sequence. Then an enzyme, like Cas nine, cuts it.",
      B(0, 1, FLOW([("🎯", "find"), ("✂️", "cut"), ("🔧", "fix / change")], 60, step=.6), H("find, *cut*, edit", 520, 150, at=2.0))),
    S("🏆", "Jennifer Doudna and Emmanuelle Charpentier won the twenty twenty Nobel Prize in Chemistry for it.",
      B(0, 1, LAB("nobel prize, chemistry", 40), H("*2020*", 100, 260), H("Doudna & *Charpentier*", 420, 130, at=1.0))),
    S("💉", "In twenty twenty three, the first CRISPR based therapy, for sickle cell disease, was approved in the UK and US.",
      B(0, 1, EMO("💉", 40, 200), H("first *approved* therapy", 330, 130, at=.4))),
    S("⚖️", "Big ethical questions remain. Especially around editing human embryos.",
      B(0, 1, CHK(["Precise DNA editing", "First therapy approved", "Ethics still debated"], 80, step=1.0))),
))

# 4
T.append(topic(
    "brain-computer-interfaces", "Controlling a computer with your thoughts",
    ("🧠", "Typing with", "your thoughts", "g", "<u>Brain-computer interfaces</u>", ["read signals", "decode", "medical first"]),
    "Brain-computer interfaces (BCIs) let people control devices using brain signals. 🧠\n\nSensors — on the scalp or implanted — pick up electrical activity from neurons, and software learns to decode it into actions like moving a cursor. Research systems have helped some people with paralysis type, control devices or communicate. Companies such as Neuralink and Synchron have begun human trials. It's early, mostly medical, and raises big privacy questions.",
    "#bci #neuralink #neuroscience #tech #future",
    S("🧠", "Some people are already moving a computer cursor, using only their thoughts.",
      B(0, 1, EMO("🧠", 60, 220), H("control with *thoughts*", 400, 130, at=.6))),
    S("⚡", "Your brain cells communicate with tiny electrical signals. Sensors can pick them up.",
      B(0, 1, WAVE(120, "neuron signals", amp=60), H("*electrical* signals", 440, 140, at=1.0))),
    S("🤖", "Software learns which patterns mean move left, or click. Then turns them into actions.",
      B(0, 1, FLOW([("🧠", "signals"), ("🤖", "AI decodes"), ("🖱️", "cursor moves")], 60, step=.6), H("signals → *actions*", 520, 140, at=2.0))),
    S("♿", "Research systems have helped some people with paralysis type and communicate. Companies like Neuralink and Synchron are in human trials.",
      B(0, 1, TILES([("⌨️", "typing"), ("💬", "speaking"), ("🦾", "devices")], 60, step=.4), H("*medical* first", 440, 150, at=1.4))),
    S("🔐", "It's still early. And brain data raises big privacy questions.",
      B(0, 1, CHK(["Reads brain signals", "Helps paralysis patients", "Privacy matters"], 80, step=1.0))),
))

# 5
T.append(topic(
    "solid-state-batteries", "The battery that could change electric cars",
    ("🔋", "The next-gen", "battery", "g", "<u>Solid-state</u> batteries", ["solid electrolyte", "safer?", "still scaling"]),
    "Solid-state batteries replace the liquid electrolyte inside today's lithium-ion batteries with a solid one. 🔋\n\nThe promise: more energy in the same space (longer range for EVs), faster charging, and lower fire risk. The challenge: making them cheaply at scale and keeping them durable over many charge cycles. Several car and battery makers are testing them, with wider use expected later this decade.",
    "#solidstatebattery #ev #battery #tech #future",
    S("🔋", "The battery in your phone and in electric cars has a liquid inside. The next generation might be solid.",
      B(0, 1, EMO("🔋", 60, 220), H("from liquid to *solid*", 400, 140, at=.6))),
    S("💧", "Today's lithium ion batteries use a liquid electrolyte, to move charge between the two sides.",
      B(0, 1, VS(("today", "^liquid^", "electrolyte", "a"), ("next-gen", "*solid*", "electrolyte", "g"), 60, size=150))),
    S("🚗", "Solid state batteries could hold more energy in the same space. Meaning longer range for electric cars.",
      B(0, 1, TILES([("📏", "more range"), ("⚡", "faster charge"), ("🔥", "lower fire risk")], 60, step=.4), H("the *promise*", 440, 150, at=1.4))),
    S("🏭", "The challenge is making them cheaply at scale, and keeping them durable over many charges.",
      B(0, 1, EMO("🏭", 40, 200), H("hard to *scale*", 330, 150, at=.4))),
    S("⏳", "Several companies are testing them now. Wider use is expected later this decade.",
      B(0, 1, CHK(["Solid electrolyte", "More range, safer", "Still scaling up"], 80, step=1.0))),
))

# 6
T.append(topic(
    "humanoid-robots", "Why companies are building human-shaped robots",
    ("🤖", "Why build robots", "shaped like us?", "g", "<u>Humanoid</u> robots", ["our world", "AI brains", "early days"]),
    "Why make robots look like humans? 🤖\n\nBecause our world — stairs, door handles, tools, shelves — is built for human bodies. A humanoid could, in theory, work in existing spaces without redesigning them. Several companies are building them, using AI to help with walking, grasping and learning tasks. But they're still expensive, slow at many jobs, and mostly in pilot tests.",
    "#robots #humanoid #ai #robotics #future",
    S("🤖", "Robots could be any shape. So why are so many companies building them shaped like humans?",
      B(0, 1, EMO("🤖", 60, 220), H("why *human-shaped*?", 400, 140, at=.6))),
    S("🏠", "Because our world is built for human bodies. Stairs, door handles, tools, shelves.",
      B(0, 1, TILES([("🪜", "stairs"), ("🚪", "doors"), ("🔧", "tools")], 60, step=.4), H("made for *us*", 440, 160, at=1.4))),
    S("🏭", "A humanoid could work in existing spaces, without redesigning them.",
      B(0, 1, EMO("🏭", 40, 200), H("*no* redesign needed", 330, 140, at=.4))),
    S("🧠", "AI helps them walk, grasp objects, and learn new tasks by watching or practising.",
      B(0, 1, FLOW([("👀", "see"), ("🧠", "AI plans"), ("🦾", "act")], 60, step=.6), H("an *AI* brain", 520, 160, at=2.0))),
    S("⚠️", "But they're still expensive, slow at many jobs, and mostly in pilot tests.",
      B(0, 1, CHK(["World built for humans", "AI-powered", "Still early days"], 80, step=1.0))),
))

# 7
T.append(topic(
    "green-hydrogen", "Green hydrogen: fuel made from water",
    ("💧", "Fuel made", "from water?", "g", "<u>Green hydrogen</u>", ["electrolysis", "renewables", "steel & fertiliser"]),
    "Hydrogen can be made by splitting water using electricity — a process called electrolysis. 💧\n\nIf that electricity comes from solar or wind, it's called green hydrogen. Burning or using it in a fuel cell releases mostly water, not CO₂. It's especially useful for industries that are hard to electrify, like steel and fertiliser. The catch: it's still expensive. India launched a National Green Hydrogen Mission in 2023.",
    "#greenhydrogen #cleanenergy #india #climate #future",
    S("💧", "What if fuel came from water, and burning it made water again?",
      B(0, 1, EMO("💧", 60, 220), H("fuel from *water*", 400, 150, at=.6))),
    S("⚡", "Electricity can split water into hydrogen and oxygen. It's called electrolysis.",
      B(0, 1, FLOW([("💧", "water"), ("⚡", "electricity"), ("🫧", "hydrogen")], 60, step=.6), H("*electrolysis*", 520, 160, at=2.0))),
    S("☀️", "If that electricity comes from solar or wind, it's called green hydrogen.",
      B(0, 1, VS(("from fossil fuels", "^grey^", "", "a"), ("from renewables", "*green*", "", "g"), 60, size=150))),
    S("🏭", "It's especially useful where electricity alone struggles. Like making steel and fertiliser.",
      B(0, 1, TILES([("🏭", "steel"), ("🌾", "fertiliser"), ("🚛", "heavy transport")], 60, step=.4), H("hard-to-*electrify*", 440, 140, at=1.4))),
    S("🇮🇳", "The catch: it's still expensive. India launched a National Green Hydrogen Mission in twenty twenty three.",
      B(0, 1, CHK(["Made by splitting water", "Clean if renewables", "Still costly"], 80, step=1.0))),
))

# 8
T.append(topic(
    "lab-grown-meat", "Meat grown without raising animals",
    ("🥩", "Meat from cells,", "not farms", "g", "<u>Cultivated meat</u>", ["animal cells", "bioreactor", "approved in few places"]),
    "Cultivated (lab-grown) meat is real animal meat grown from cells, without raising and slaughtering the animal. 🥩\n\nScientists take a small sample of animal cells and grow them in a nutrient-rich liquid inside bioreactors. Singapore became the first country to approve its sale in 2020, and the US approved some cultivated chicken in 2023. The big challenges are cost, scale and taste — and whether people will want to eat it.",
    "#labgrownmeat #foodtech #sustainability #science #future",
    S("🥩", "There's meat that never came from a farm animal. It was grown from cells.",
      B(0, 1, EMO("🥩", 60, 220), H("grown, not *farmed*", 400, 140, at=.6))),
    S("🔬", "Scientists take a small sample of animal cells, and grow them in a nutrient rich liquid.",
      B(0, 1, FLOW([("🔬", "cell sample"), ("🧪", "nutrients"), ("🥩", "meat")], 60, step=.6), H("in a *bioreactor*", 520, 150, at=2.0))),
    S("🐄", "It's real animal meat. Just without raising and slaughtering the animal.",
      B(0, 1, VS(("traditional", "*farm*", "", "g"), ("cultivated", "*cells*", "", "g"), 60, size=150))),
    S("🇸🇬", "Singapore first approved its sale in twenty twenty. The US approved some cultivated chicken in twenty twenty three.",
      B(0, 1, LAB("first approval: singapore", 40), H("*2020*", 100, 260), H("now on *some* menus", 420, 140, at=1.0))),
    S("💰", "The big challenges: cost, scale, taste. And whether people want to eat it.",
      B(0, 1, CHK(["Real meat from cells", "Approved in a few places", "Still expensive"], 80, step=1.0))),
))

# 9
T.append(topic(
    "vertical-farming", "Farms that grow upwards, indoors",
    ("🌱", "Farms stacked", "like shelves", "g", "<u>Vertical farming</u>", ["LED lights", "less water", "energy cost"]),
    "Vertical farms grow crops indoors, in stacked layers, under LED lights. 🌱\n\nPlants often grow in water or mist instead of soil (hydroponics or aeroponics), with precise control of light, temperature and nutrients. They can use much less water and land, grow all year, and sit close to cities. The downside: electricity for lighting and cooling is expensive, so they work best for leafy greens and herbs for now.",
    "#verticalfarming #agritech #hydroponics #sustainability #future",
    S("🌱", "Imagine a farm with no fields. Just shelves of crops, stacked to the ceiling, indoors.",
      B(0, 1, EMO("🌱", 60, 220), H("farms that grow *up*", 400, 140, at=.6))),
    S("💡", "Crops grow in stacked layers, under LED lights instead of sunlight.",
      B(0, 1, DOTS(8, 6, 60, at=.2), H("*LED* sunlight", 420, 160, at=1.0))),
    S("💧", "Often in water or mist instead of soil, with precise control of light, temperature and nutrients.",
      B(0, 1, TILES([("💧", "no soil"), ("🌡️", "controlled"), ("📅", "all year")], 60, step=.4), H("total *control*", 440, 150, at=1.4))),
    S("🏙️", "They can use much less water and land, and sit right next to cities.",
      B(0, 1, VS(("water", "*much less*", "", "g"), ("distance", "*near cities*", "", "g"), 60, size=120))),
    S("⚡", "The downside is electricity. So for now, they work best for leafy greens and herbs.",
      B(0, 1, CHK(["Stacked indoors", "Less water & land", "Energy is costly"], 80, step=1.0))),
))

# 10
T.append(topic(
    "what-is-6g", "What will 6G actually be?",
    ("📶", "After 5G", "comes 6G", "g", "<u>6G</u> explained", ["~2030", "faster", "sensing too"]),
    "5G is still rolling out — but researchers are already working on 6G. 📶\n\n6G networks are expected around 2030. Plans include much higher speeds, even lower delay, and using higher radio frequencies. Some ideas go beyond communication: networks that can also sense the environment, and deeper AI built into the network. Nothing is final yet — standards are still being defined.",
    "#6g #5g #telecom #tech #future",
    S("📶", "Five G is still rolling out. But engineers are already working on six G.",
      B(0, 1, VS(("now", "*5G*", "rolling out", "g"), ("next", "*6G*", "~2030", "g"), 60, size=180))),
    S("📅", "Six G networks are expected around twenty thirty. Standards are still being defined.",
      B(0, 1, H("*~2030*", 60, 240), LAB("expected launch", 340, at=.6))),
    S("🚀", "Plans include much higher speeds, and even lower delay, using higher radio frequencies.",
      B(0, 1, TILES([("🚀", "faster"), ("⏱️", "lower delay"), ("📡", "higher frequency")], 60, step=.4), H("the *upgrades*", 440, 150, at=1.4))),
    S("👁️", "Some ideas go further. Networks that can also sense their surroundings, and AI built into the network.",
      B(0, 1, EMO("👁️", 40, 200), H("networks that *sense*", 330, 140, at=.4))),
    S("✅", "Nothing is final yet. But research has begun.",
      B(0, 1, CHK(["Expected ~2030", "Faster, lower delay", "Sensing + AI ideas"], 80, step=1.0))),
))

# 11
T.append(topic(
    "augmented-reality-glasses", "Glasses that put screens in the real world",
    ("👓", "Screens inside", "your glasses", "g", "<u>AR smart glasses</u>", ["overlay", "directions", "translation"]),
    "Augmented reality (AR) glasses put digital information on top of the real world. 👓\n\nInstead of looking down at a phone, you could see directions, messages or live translations floating in view. Tiny displays and cameras track where you look and what's around you. Today's AR glasses are still limited by battery life, size, cost and display brightness — but they're getting better quickly. Privacy (cameras on faces) is a big debate.",
    "#ar #smartglasses #augmentedreality #tech #future",
    S("👓", "What if your phone screen floated in front of you, on top of the real world?",
      B(0, 1, EMO("👓", 60, 220), H("screens in the *air*", 400, 140, at=.6))),
    S("🌍", "That's augmented reality. Digital information layered over what you actually see.",
      B(0, 1, VS(("VR", "^replaces^", "the world", "a"), ("AR", "*adds to*", "the world", "g"), 60, size=140))),
    S("🧭", "Directions on the road, messages, or live translations of a sign, right in view.",
      B(0, 1, TILES([("🧭", "directions"), ("💬", "messages"), ("🌐", "translation")], 60, step=.4), H("heads *up*", 440, 160, at=1.4))),
    S("🔋", "Today's glasses are limited by battery life, size, cost, and display brightness. But improving fast.",
      B(0, 1, EMO("🔋", 40, 200), H("still *limited*", 330, 150, at=.4))),
    S("📷", "And cameras on people's faces raise big privacy questions.",
      B(0, 1, CHK(["Digital over real", "Useful overlays", "Privacy debate"], 80, step=1.0))),
))

# 12
T.append(topic(
    "digital-twins", "Digital twins: a virtual copy of the real thing",
    ("🪞", "A virtual copy", "of anything", "g", "<u>Digital twins</u>", ["live data", "simulate", "predict"]),
    "A digital twin is a virtual model of a real object or system, kept up to date with live data. 🪞\n\nSensors on a jet engine, factory, wind turbine or even a city send data to its digital copy. Engineers can then simulate \"what if\" scenarios, spot problems early and plan maintenance — without risking the real thing. AI is making these twins more predictive.",
    "#digitaltwin #industry40 #iot #engineering #future",
    S("🪞", "Engineers can now build a living virtual copy of a jet engine, a factory, or even a city.",
      B(0, 1, EMO("🪞", 60, 220), H("a *living* copy", 400, 150, at=.6))),
    S("📡", "Sensors on the real thing send live data to its digital twin.",
      B(0, 1, FLOW([("⚙️", "real engine"), ("📡", "sensor data"), ("💻", "digital twin")], 60, step=.6), H("always *in sync*", 520, 150, at=2.0))),
    S("🧪", "Engineers can test what if scenarios on the copy. Without risking the real thing.",
      B(0, 1, VS(("real", "*safe*", "untouched", "g"), ("twin", "*test it*", "what if?", "g"), 60, size=140))),
    S("🔧", "They can spot problems early, and plan repairs before something breaks.",
      B(0, 1, TILES([("⚠️", "early warning"), ("🔧", "planned repair"), ("💰", "less downtime")], 60, step=.4))),
    S("🤖", "AI is making digital twins better at predicting the future.",
      B(0, 1, CHK(["Virtual copy", "Live data", "Simulate & predict"], 80, step=1.0))),
))

# 13
T.append(topic(
    "small-modular-reactors", "Small nuclear reactors built in factories",
    ("⚛️", "Nuclear plants,", "factory-built", "g", "<u>Small modular reactors</u>", ["smaller", "modular", "first projects"]),
    "Small modular reactors (SMRs) are a new approach to nuclear power. ⚛️\n\nInstead of one huge custom-built plant, SMRs are smaller reactors designed to be built in factories and shipped to sites — potentially cheaper and faster to deploy, and suitable for places a big plant can't fit. Several countries, including India, are exploring them. Very few are operating yet; costs and regulation will decide how fast they spread.",
    "#smr #nuclear #cleanenergy #energy #future",
    S("⚛️", "What if nuclear power plants could be built in a factory, like parts of an aeroplane?",
      B(0, 1, EMO("🏭", 60, 220), H("nuclear, *factory-built*", 400, 130, at=.6))),
    S("🏗️", "Traditional nuclear plants are huge, custom projects. They can take many years to build.",
      B(0, 1, VS(("traditional", "^huge^", "custom-built", "a"), ("SMR", "*small*", "modular", "g"), 60, size=150))),
    S("🚚", "Small modular reactors are designed to be made in factories, and shipped to the site.",
      B(0, 1, FLOW([("🏭", "build in factory"), ("🚚", "ship"), ("⚡", "power up")], 60, step=.6), H("*modular*", 520, 170, at=2.0))),
    S("🗺️", "They could be cheaper, faster to deploy, and fit places a big plant can't.",
      B(0, 1, TILES([("💰", "cheaper?"), ("⏱️", "faster"), ("📍", "flexible sites")], 60, step=.4), H("the *promise*", 440, 150, at=1.4))),
    S("⏳", "Several countries, including India, are exploring them. Very few are running yet.",
      B(0, 1, CHK(["Smaller reactors", "Factory-built", "Still early"], 80, step=1.0))),
))

# 14
T.append(topic(
    "perovskite-solar-cells", "The crystal that could make solar panels better",
    ("☀️", "Better solar", "from a crystal", "g", "<u>Perovskite</u> solar cells", ["cheap to make", "tandem", "durability"]),
    "Perovskites are a family of crystal materials that are very good at turning sunlight into electricity. ☀️\n\nThey can be made cheaply, even printed in thin layers. Stacked on top of normal silicon cells (\"tandem\" cells), they capture more of the light spectrum, and lab versions have beaten silicon's efficiency records. The challenge: they degrade faster outdoors, so durability is the big problem researchers are solving.",
    "#solarenergy #perovskite #cleanenergy #science #future",
    S("☀️", "Most solar panels use silicon. A new crystal could make them much more efficient.",
      B(0, 1, EMO("☀️", 60, 220), H("a *new* crystal", 400, 150, at=.6))),
    S("💎", "It's called perovskite. A family of materials that's great at turning sunlight into electricity.",
      B(0, 1, H("*Perovskite*", 60, 200), LAB("a crystal structure", 320, at=.6))),
    S("🖨️", "They can be made cheaply, even printed in thin layers.",
      B(0, 1, EMO("🖨️", 40, 200), H("*printable* solar", 330, 150, at=.4))),
    S("🥞", "Stacked on silicon, in tandem cells, they capture more of the light. Lab versions have beaten silicon's efficiency records.",
      B(0, 1, VS(("silicon alone", "*good*", "", "g"), ("perovskite + silicon", "*better*", "tandem", "g"), 60, size=140))),
    S("⚠️", "The big challenge: they wear out faster outdoors. Durability is what researchers are fixing.",
      B(0, 1, CHK(["Cheap to make", "Higher efficiency", "Durability issue"], 80, step=1.0))),
))

# 15
T.append(topic(
    "drone-delivery", "How drone delivery works",
    ("🚁", "Your parcel,", "by drone", "g", "<u>Drone delivery</u>", ["GPS route", "drop/lower", "rules"]),
    "Drone delivery is already happening in some places. 🚁\n\nDrones fly pre-planned GPS routes, use sensors to avoid obstacles, and lower packages on a tether or land at a delivery spot. They're fastest for small, urgent items — like medicines to remote areas, which has been done in countries such as Rwanda and in pilots in India. Weight limits, weather, noise, safety and air-traffic rules are why it isn't everywhere yet.",
    "#drones #delivery #logistics #tech #future",
    S("🚁", "Some parcels and medicines are already arriving by drone. Here's how it works.",
      B(0, 1, EMO("🚁", 60, 220), H("delivery by *air*", 400, 150, at=.6))),
    S("🗺️", "The drone flies a pre planned GPS route, using sensors to avoid obstacles.",
      B(0, 1, FLOW([("📦", "load"), ("🗺️", "GPS route"), ("📍", "arrive")], 60, step=.6), H("*autopilot*", 520, 170, at=2.0))),
    S("🪂", "At the destination, it lowers the package on a cable, or lands at a delivery spot.",
      B(0, 1, EMO("🪂", 40, 200), H("*lowered* down", 330, 160, at=.4))),
    S("💊", "It's best for small urgent items. Like medicines to remote areas, done in countries such as Rwanda, and in pilots in India.",
      B(0, 1, TILES([("💊", "medicines"), ("🩸", "blood"), ("📦", "small parcels")], 60, step=.4), H("*urgent* & light", 440, 150, at=1.4))),
    S("⚠️", "Weight limits, weather, noise and air rules are why it isn't everywhere yet.",
      B(0, 1, CHK(["GPS autopilot", "Best for urgent, light", "Rules & weather limit it"], 80, step=1.0))),
))

# 16
T.append(topic(
    "direct-air-capture", "Machines that pull CO₂ out of the air",
    ("🌫️", "Vacuuming CO₂", "from the sky", "g", "<u>Direct air capture</u>", ["fans + filters", "store underground", "expensive"]),
    "Direct air capture (DAC) machines pull carbon dioxide straight out of the air. 🌫️\n\nFans push air through materials that grab CO₂. The CO₂ is then released, collected and stored deep underground or used in products. It works — but CO₂ is very diluted in air, so it takes a lot of energy and is currently expensive. Experts see it as a supplement to cutting emissions, not a replacement.",
    "#carboncapture #climate #cleantech #science #future",
    S("🌫️", "Machines are being built to suck carbon dioxide out of the air. Like giant vacuum cleaners.",
      B(0, 1, EMO("🌫️", 60, 220), H("vacuuming *CO₂*", 400, 150, at=.6))),
    S("🌀", "Fans push air through special materials that grab carbon dioxide.",
      B(0, 1, FLOW([("🌀", "fans"), ("🧽", "CO₂ filter"), ("💨", "clean air out")], 60, step=.6), H("*capture* it", 520, 160, at=2.0))),
    S("⬇️", "The CO₂ is then released, collected, and stored deep underground. Or used in products.",
      B(0, 1, EMO("⬇️", 40, 200), H("stored *underground*", 330, 140, at=.4))),
    S("💰", "It works. But CO₂ is very diluted in air, so it takes lots of energy, and it's expensive.",
      B(0, 1, VS(("works?", "*yes*", "", "g"), ("cheap?", "^not yet^", "", "a"), 60, size=150))),
    S("🌍", "Experts see it as a supplement to cutting emissions. Not a replacement.",
      B(0, 1, CHK(["Pulls CO₂ from air", "Stores it underground", "Not a replacement for cuts"], 80, step=1.0))),
))

# 17
T.append(topic(
    "ai-weather-forecasting", "AI is learning to forecast the weather",
    ("🌦️", "AI weather", "forecasts", "g", "<u>AI forecasting</u>", ["learns from history", "fast", "physics still matters"]),
    "AI models are now forecasting the weather — and they're surprisingly good. 🌦️\n\nTraditional forecasts solve physics equations on supercomputers. AI models instead learn patterns from decades of past weather data, then predict the future in minutes on far less computing power. Systems from Google DeepMind and others have matched or beaten traditional models on many measures in research. Weather agencies are now combining both approaches.",
    "#weather #ai #climate #machinelearning #future",
    S("🌦️", "AI is now forecasting the weather. And in some tests, it beats traditional methods.",
      B(0, 1, EMO("🌦️", 60, 220), H("AI *forecasts*", 400, 160, at=.6))),
    S("🖥️", "Traditional forecasts solve physics equations, on giant supercomputers. It takes hours.",
      B(0, 1, VS(("traditional", "*physics*", "supercomputers", "g"), ("AI", "*patterns*", "learned", "g"), 60, size=140))),
    S("📚", "AI models learn from decades of past weather data, and spot the patterns.",
      B(0, 1, FLOW([("📚", "40+ years data"), ("🤖", "learn"), ("🌦️", "predict")], 60, step=.6), H("learns from *history*", 520, 140, at=2.0))),
    S("⚡", "Then they can predict days ahead in minutes, using far less computing power.",
      B(0, 1, EMO("⚡", 40, 200), H("minutes, *not hours*", 330, 140, at=.4))),
    S("🤝", "Research models from Google DeepMind and others have performed very well. Agencies are now combining both.",
      B(0, 1, CHK(["Learns from past data", "Fast & efficient", "Used alongside physics"], 80, step=1.0))),
))

# 18
T.append(topic(
    "space-based-solar-power", "Solar panels in space, beaming power to Earth",
    ("🛰️", "Solar power", "from space", "g", "<u>Space-based solar</u>", ["24/7 sun", "microwaves", "very costly"]),
    "What if solar panels were in space, where the sun never sets? 🛰️\n\nIn orbit, panels can collect sunlight almost constantly — no night, no clouds. The idea is to convert it into microwaves or lasers and beam it to receivers on the ground. In 2023, a Caltech experiment wirelessly beamed a small amount of power in space and detected it on Earth. Launch costs and scale make full power stations a long-term idea.",
    "#space #solarpower #energy #science #future",
    S("🛰️", "Solar panels stop working at night. Unless you put them in space.",
      B(0, 1, EMO("🛰️", 60, 220), H("solar, in *space*", 400, 150, at=.6))),
    S("☀️", "In orbit, panels can catch sunlight almost all the time. No night, no clouds.",
      B(0, 1, VS(("on Earth", "^day only^", "clouds too", "a"), ("in orbit", "*nearly 24/7*", "", "g"), 60, size=120))),
    S("📡", "The plan: turn the energy into microwaves, and beam it down to receivers on the ground.",
      B(0, 1, FLOW([("☀️", "collect"), ("📡", "beam"), ("🏙️", "receive")], 60, step=.6), H("*wireless* power", 520, 150, at=2.0))),
    S("🔬", "In twenty twenty three, a Caltech experiment beamed a small amount of power in space, and detected it on Earth.",
      B(0, 1, LAB("caltech experiment", 40), H("*2023*", 100, 260), H("first *beam* test", 420, 150, at=1.0))),
    S("💰", "Launch costs and scale make full power stations a long term idea.",
      B(0, 1, CHK(["Sunlight 24/7", "Beamed to Earth", "Still very costly"], 80, step=1.0))),
))

# 19
T.append(topic(
    "reusable-rockets", "Why landing rockets changed spaceflight",
    ("🚀", "Rockets that", "land themselves", "g", "<u>Reusable rockets</u>", ["2015 landing", "cheaper launches", "turnaround"]),
    "For decades, rockets were thrown away after one launch — like throwing away a plane after one flight. 🚀\n\nIn December 2015, SpaceX landed the first stage of a Falcon 9 orbital rocket back on Earth, and later reused boosters many times. Reuse has helped lower launch costs and increase how often rockets fly. Other companies and agencies, including ISRO with its reusable launch vehicle tests, are working on reuse too.",
    "#spacex #rockets #space #isro #future",
    S("🚀", "For decades, rockets were used once and thrown away. Like scrapping a plane after one flight.",
      B(0, 1, EMO("🚀", 60, 220), H("used *once*", 400, 170, at=.6))),
    S("🛬", "In December twenty fifteen, SpaceX landed a Falcon nine orbital rocket's first stage back on Earth.",
      B(0, 1, LAB("falcon 9 first stage", 40), H("*2015*", 100, 260), H("the rocket *landed*", 420, 140, at=1.0))),
    S("🔁", "Since then, boosters have been reused many times.",
      B(0, 1, VS(("before", "^1 flight^", "thrown away", "a"), ("now", "*reused*", "many times", "g"), 60, size=150))),
    S("💰", "Reuse has helped lower launch costs, and increase how often rockets fly.",
      B(0, 1, TILES([("💰", "lower cost"), ("📈", "more launches"), ("🛰️", "more satellites")], 60, step=.4))),
    S("🇮🇳", "Others are working on reuse too. Including ISRO, with its reusable launch vehicle tests.",
      B(0, 1, CHK(["Rockets land again", "Reused many times", "Cheaper space access"], 80, step=1.0))),
))

# 20
T.append(topic(
    "air-taxis-evtol", "Flying taxis: closer than you think?",
    ("🚁", "Flying taxis", "are coming?", "g", "<u>eVTOL</u> air taxis", ["electric", "vertical takeoff", "regulation"]),
    "Flying taxis are being built and tested. 🚁\n\nThey're called eVTOLs — electric vertical take-off and landing aircraft. Multiple electric rotors let them take off like a helicopter, then fly efficiently, more quietly than helicopters. Companies aim to use them for short city hops. Batteries, safety certification, air-traffic rules and landing spots (\"vertiports\") are the hurdles. Some services aim to start in a few cities soon.",
    "#flyingcar #evtol #airtaxi #mobility #future",
    S("🚁", "Flying taxis aren't science fiction anymore. They're being built and tested right now.",
      B(0, 1, EMO("🚁", 60, 220), H("flying *taxis*", 400, 160, at=.6))),
    S("⚡", "They're called e V T O Ls. Electric, vertical take off and landing aircraft.",
      B(0, 1, TOKS(["electric", "vertical", "take-off", "landing"], 60, step=.4), H("*eVTOL*", 380, 200, at=2.0))),
    S("🔇", "Several electric rotors lift them like a helicopter. They aim to be quieter and cleaner.",
      B(0, 1, VS(("helicopter", "^loud^", "fuel", "a"), ("eVTOL", "*quieter*", "electric", "g"), 60, size=140))),
    S("🏙️", "The idea is short hops across a city. Skipping traffic in minutes.",
      B(0, 1, EMO("🏙️", 40, 200), H("skip the *traffic*", 330, 150, at=.4))),
    S("⚠️", "Hurdles: batteries, safety approval, air traffic rules, and landing spots called vertiports.",
      B(0, 1, CHK(["Electric & vertical", "City hops", "Approvals pending"], 80, step=1.0))),
))

# 21
T.append(topic(
    "dna-data-storage", "Storing data in DNA",
    ("🧬", "Your files,", "stored in DNA", "g", "<u>DNA data storage</u>", ["A C G T", "ultra dense", "slow & costly"]),
    "Scientists can store digital files in DNA. 🧬\n\nComputers store data as 0s and 1s; DNA stores information using four letters: A, C, G and T. By converting binary into those letters and synthesising DNA, researchers have stored and retrieved text, images and even videos. DNA is incredibly dense and can last thousands of years if kept cool and dry. But writing and reading it is still slow and expensive.",
    "#dna #datastorage #biotech #science #future",
    S("🧬", "Scientists have stored videos, books and images inside DNA. The same molecule in your cells.",
      B(0, 1, EMO("🧬", 60, 220), H("files in *DNA*", 400, 160, at=.6))),
    S("🔢", "Computers store data as zeros and ones. DNA stores information using four letters. A, C, G, T.",
      B(0, 1, VS(("computer", "*0 1*", "binary", "g"), ("DNA", "*A C G T*", "4 letters", "g"), 60, size=140))),
    S("🔄", "Convert the binary into those letters, build the DNA, and later read it back.",
      B(0, 1, FLOW([("💾", "binary"), ("🔤", "ACGT"), ("🧬", "synthesise")], 60, step=.6), H("*encode* it", 520, 160, at=2.0))),
    S("📦", "DNA is incredibly dense. And kept cool and dry, it can last thousands of years.",
      B(0, 1, TILES([("📦", "ultra dense"), ("⏳", "very durable"), ("❄️", "keep cool")], 60, step=.4))),
    S("🐢", "But writing and reading DNA is still slow and expensive. So it's for archives, not your phone.",
      B(0, 1, CHK(["Data → A C G T", "Dense & long-lasting", "Slow & costly for now"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
