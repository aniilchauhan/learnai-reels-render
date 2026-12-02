"""Learn AI Daily — Animal Superpowers: 21 hand-written reels, paper-mint theme.

Real abilities of real animals, explained simply. Documented facts only; figures are rounded and hedged.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="paper-mint", header="LEARN AI DAILY · ANIMAL POWERS", end_tag="NATURE, EXPLAINED",
              end_line="Follow Learn AI Daily for one animal superpower every day.")
CTA_TAGS = "#learnai #animalfacts #nature"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "octopus-three-hearts-blue-blood", "Octopuses have three hearts and blue blood",
    ("🐙", "3 hearts,", "blue blood", "g", "The <u>octopus</u> is weird", ["3 hearts", "copper blood", "smart arms"]),
    "Octopuses have three hearts and blue blood. 🐙\n\nTwo hearts pump blood through the gills, and one pumps it around the body. Their blood uses a copper-based molecule, hemocyanin, which turns blue with oxygen. And about two-thirds of their neurons are in their arms, so each arm can partly act on its own.",
    "#octopus #animalfacts #ocean #marinelife #science",
    S("🐙", "An octopus has three hearts, blue blood, and arms that can almost think for themselves.",
      B(0, 1, EMO("🐙", 60, 220), H("the *weirdest* animal?", 400, 140, at=.6))),
    S("❤️", "Two hearts pump blood through the gills. The third pumps it around the rest of the body.",
      B(0, 1, TILES([("❤️", "gill heart"), ("❤️", "gill heart"), ("❤️", "body heart")], 60, step=.4), H("*three* hearts", 440, 150, at=1.4))),
    S("💙", "Their blood uses a copper based molecule called hemocyanin. With oxygen, it turns blue.",
      B(0, 1, VS(("your blood", "^iron^", "red", "a"), ("octopus blood", "*copper*", "blue", "g"), 60, size=170))),
    S("🧠", "About two thirds of an octopus's neurons are in its arms. So each arm can partly act on its own.",
      B(0, 1, LAB("where the neurons are", 20), BARS([("Arms", 66, "g"), ("Central brain", 34, "a")], 100, show=False), H("*thinking* arms", 420, 150, at=1.4))),
    S("🤯", "Three hearts, blue blood, and smart arms. Nature's alien.",
      B(0, 1, CHK(["3 hearts", "Blue copper blood", "Neurons in the arms"], 80, step=1.0))),
))

# 2
T.append(topic(
    "tardigrades-survive-space", "The tiny animal that survived space",
    ("🐻", "This tiny animal", "survived space", "g", "<u>Tardigrades</u>: water bears", ["0.5 mm", "tun state", "space test"]),
    "Meet the tardigrade, or \"water bear\" — about half a millimetre long and almost indestructible. 🐻\n\nWhen their environment dries out, they curl into a dried-up \"tun\" state and almost stop their metabolism, surviving for years. In a 2007 European experiment, some tardigrades even survived being exposed to the vacuum and radiation of space, and later reproduced.",
    "#tardigrade #waterbear #animalfacts #science #space",
    S("🐻", "An animal about half a millimetre long, that survived being exposed to outer space. Meet the tardigrade.",
      B(0, 1, EMO("🐻", 60, 220), H("the *water bear*", 400, 150, at=.6))),
    S("🔬", "Tardigrades are tiny, eight legged animals that live in moss, soil and water almost everywhere on Earth.",
      B(0, 1, NUM(0, 0.5, 60, " mm", dec=1, label="body length", size=240, dur=1.0), H("*tiny*", 420, 160, at=1.4))),
    S("🏜️", "When their home dries out, they curl into a dried up tun state, and almost stop their metabolism. They can survive like this for years.",
      B(0, 1, FLOW([("💧", "wet: active"), ("🏜️", "dries out"), ("🌀", "tun state")], 60, step=.6), H("*pause* mode", 520, 160, at=2.0))),
    S("🚀", "In a twenty zero seven European experiment, some tardigrades survived exposure to the vacuum and radiation of space.",
      B(0, 1, EMO("🚀", 40, 200), H("survived *space*", 330, 150, at=.4), H("_2007 experiment_", 520, 80, at=1.0))),
    S("👶", "And after coming back, some of them still had healthy babies. Tiny, but almost unstoppable.",
      B(0, 1, CHK(["Half a millimetre", "Tun survival mode", "Survived space"], 80, step=1.0))),
))

# 3
T.append(topic(
    "mantis-shrimp-punch-and-eyes", "The shrimp that punches like a bullet",
    ("🦐", "This shrimp", "breaks glass", "g", "The <u>mantis shrimp</u>", ["super punch", "12+ colour cells", "shell cracker"]),
    "The mantis shrimp has one of the fastest strikes in the animal kingdom. 🦐\n\nIts club-like arm snaps forward so fast it can crack snail shells — and has even cracked aquarium glass. The strike is so quick it creates tiny collapsing bubbles that add a second hit. Its eyes are wild too: around 12 or more types of colour receptors, compared with our three.",
    "#mantisshrimp #animalfacts #ocean #marinelife #science",
    S("🦐", "A sea creature small enough to hold in your hand, with a punch strong enough to crack glass.",
      B(0, 1, EMO("🦐", 60, 220), H("a *glass-cracking* punch", 400, 120, at=.6))),
    S("🥊", "The mantis shrimp has club like arms that snap forward incredibly fast. One of the fastest strikes in the animal kingdom.",
      B(0, 1, EMO("🥊", 40, 200), H("*ultra-fast* strike", 330, 150, at=.4))),
    S("🐚", "It can crack snail and crab shells. And has even cracked aquarium glass.",
      B(0, 1, TILES([("🐚", "snail shells"), ("🦀", "crab shells"), ("🪟", "aquarium glass")], 60, step=.4), H("what it *cracks*", 440, 140, at=1.4))),
    S("🫧", "The strike is so fast it creates tiny collapsing bubbles in the water. That adds a second hit.",
      B(0, 1, FLOW([("🥊", "strike"), ("🫧", "bubbles form"), ("💥", "bubbles collapse")], 60, step=.6), H("a *double* hit", 520, 150, at=2.0))),
    S("👁️", "And its eyes have around twelve or more types of colour receptors. Humans have three.",
      B(0, 1, VS(("humans", "^3^", "colour receptor types", "a"), ("mantis shrimp", "*12+*", "colour receptor types", "g"), 60, size=200))),
))

# 4
T.append(topic(
    "how-bats-see-with-sound", "How bats see with sound",
    ("🦇", "Bats see", "with sound", "g", "How <u>echolocation</u> works", ["calls", "echoes", "in the dark"]),
    "Bats can catch insects in total darkness — by listening. 🦇\n\nMany bats send out high-pitched calls, often too high for humans to hear, and listen for the echoes. The time an echo takes tells them distance; changes in the echo tell them size, shape and movement. As they close in on prey, they call faster and faster. It's called echolocation — the same idea behind sonar.",
    "#bats #echolocation #animalfacts #nature #science",
    S("🦇", "In total darkness, a bat catches a tiny moth mid air. It doesn't see it. It hears it.",
      B(0, 1, EMO("🦇", 60, 220), H("hunting by *sound*", 400, 140, at=.6))),
    S("📢", "Many bats send out high pitched calls. Often too high for humans to hear.",
      B(0, 1, WAVE(60, "bat call", amp=60), H("*too high* for us", 360, 150, at=1.0))),
    S("🔁", "They listen for the echoes. The time an echo takes tells them how far away something is.",
      B(0, 1, FLOW([("📢", "call out"), ("🦋", "hits moth"), ("👂", "echo back")], 60, step=.6), H("*echo* timing", 520, 150, at=2.0))),
    S("🎯", "Changes in the echo tell them size, shape and movement. As they close in, they call faster and faster.",
      B(0, 1, TOKS(["call", "call", "call", "callcallcall"], 60, step=.4), H("closing *in*", 360, 160, at=1.8))),
    S("🛳️", "It's called echolocation. The same idea behind sonar on ships and submarines.",
      B(0, 1, CHK(["High-pitched calls", "Listen to echoes", "Like sonar"], 80, step=1.0))),
))

# 5
T.append(topic(
    "dolphins-sleep-with-half-brain", "Dolphins sleep with half their brain",
    ("🐬", "Dolphins sleep with", "one eye open", "g", "<u>Half-brain sleep</u>", ["one side rests", "breathing", "watching"]),
    "Dolphins sleep with half their brain at a time. 🐬\n\nDolphins have to consciously surface to breathe, so they can't fully switch off. In \"unihemispheric sleep\", one half of the brain rests while the other stays awake — often with the opposite eye open. Then they switch sides. Some birds can do this too.",
    "#dolphins #sleep #animalfacts #ocean #science",
    S("🐬", "Dolphins never fully fall asleep. They sleep with half their brain at a time.",
      B(0, 1, EMO("🐬", 60, 220), H("*half* asleep", 400, 160, at=.6))),
    S("🫁", "Dolphins have to consciously swim up to breathe. So they can't switch off completely.",
      B(0, 1, EMO("🫁", 40, 200), H("breathing is *on purpose*", 330, 110, at=.4))),
    S("🧠", "In unihemispheric sleep, one half of the brain rests, while the other half stays awake.",
      B(0, 1, VS(("left half", "*😴*", "sleeping", "g"), ("right half", "^👀^", "awake", "a"), 60))),
    S("👁️", "Often, the eye linked to the awake half stays open, watching for danger. Then they switch sides.",
      B(0, 1, FLOW([("😴", "left sleeps"), ("🔁", "switch"), ("😴", "right sleeps")], 60, step=.6), H("taking *turns*", 520, 150, at=2.0))),
    S("🐦", "Some birds can do this too, sleeping with one eye open on long flights.",
      B(0, 1, CHK(["Half the brain sleeps", "One eye stays open", "Sides take turns"], 80, step=1.0))),
))

# 6
T.append(topic(
    "how-fast-is-a-cheetah", "How the cheetah became the fastest land animal",
    ("🐆", "Fastest on", "land", "g", "How <u>cheetahs</u> run so fast", ["~100 km/h", "flexible spine", "short bursts"]),
    "The cheetah is the fastest land animal, reaching speeds around 100 km/h or more in short bursts. 🐆\n\nIts flexible spine works like a spring, stretching its stride; semi-retractable claws grip like running spikes; and a long tail helps it steer at speed. But sprinting overheats and tires it quickly, so most chases last well under a minute.",
    "#cheetah #animalfacts #wildlife #speed #nature",
    S("🐆", "The fastest land animal on Earth can hit around a hundred kilometres per hour. Here's how its body does it.",
      B(0, 1, NUM(0, 100, 60, "+ km/h", label="top speed, short bursts", size=220, dur=1.0), H("the *cheetah*", 420, 150, at=1.4))),
    S("🌀", "Its flexible spine bends and stretches like a spring, making each stride longer.",
      B(0, 1, EMO("🌀", 40, 200), H("a *spring* spine", 330, 150, at=.4))),
    S("🦶", "Its claws don't fully retract. They grip the ground like a sprinter's running spikes.",
      B(0, 1, VS(("most cats", "^claws in^", "", "a"), ("cheetah", "*grip spikes*", "", "g"), 60, size=140))),
    S("🎯", "And its long tail works like a rudder, helping it turn sharply at high speed.",
      B(0, 1, TILES([("🌀", "spring spine"), ("🦶", "grip claws"), ("🎯", "rudder tail")], 60, step=.4), H("built for *speed*", 440, 140, at=1.4))),
    S("🥵", "But sprinting overheats and tires it fast. So most chases last well under a minute.",
      B(0, 1, CHK(["~100 km/h bursts", "Spring-like spine", "Short chases only"], 80, step=1.0))),
))

# 7
T.append(topic(
    "peregrine-falcon-fastest-animal", "The fastest animal on Earth is a bird",
    ("🦅", "Fastest animal", "on Earth", "g", "The <u>peregrine falcon</u>", ["300+ km/h", "dive", "built for speed"]),
    "The fastest animal on Earth isn't the cheetah — it's the peregrine falcon. 🦅\n\nWhen it dives on prey, a move called a stoop, it can exceed 300 km/h. It tucks in its wings to become streamlined, and has special bony structures in its nostrils thought to help it breathe at such high speeds. Engineers have studied falcons for ideas in aircraft design.",
    "#peregrinefalcon #birds #animalfacts #speed #nature",
    S("🦅", "The fastest animal on Earth isn't the cheetah. It's a bird.",
      B(0, 1, EMO("🦅", 60, 220), H("a *bird*?", 400, 160, at=.6))),
    S("⬇️", "The peregrine falcon dives on prey in a move called a stoop. It can go over three hundred kilometres per hour.",
      B(0, 1, NUM(0, 300, 60, "+ km/h", label="in a dive", size=230, dur=1.0), H("the *stoop*", 420, 160, at=1.4))),
    S("📊", "That's about three times faster than a cheetah's top speed.",
      B(0, 1, LAB("top speed", 20), BARS([("Cheetah", 33, "a"), ("Peregrine dive", 100, "g")], 100, show=False), H("*3×* the cheetah", 420, 150, at=1.4))),
    S("🛩️", "It tucks its wings close to become super streamlined, like a dart.",
      B(0, 1, EMO("🎯", 40, 200), H("shaped like a *dart*", 330, 140, at=.4))),
    S("👃", "Special bony structures in its nostrils are thought to help it breathe at those speeds. Engineers have studied them.",
      B(0, 1, CHK(["300+ km/h dives", "Streamlined body", "Special nostrils"], 80, step=1.0))),
))

# 8
T.append(topic(
    "axolotl-regrows-body-parts", "The animal that can regrow almost anything",
    ("🦎", "It can regrow", "its own limbs", "g", "The amazing <u>axolotl</u>", ["limbs", "spinal cord", "endangered"]),
    "The axolotl can regrow lost limbs — and much more. 🦎\n\nThis Mexican salamander can regenerate entire legs, its tail, parts of its spinal cord and heart, and even some brain tissue, usually without scarring. Scientists study it hoping to learn how regeneration works. Sadly, it's critically endangered in its only wild home, near Mexico City.",
    "#axolotl #animalfacts #regeneration #science #nature",
    S("🦎", "Lose a leg, and grow a brand new one. This animal can do that, and more.",
      B(0, 1, EMO("🦎", 60, 220), H("regrow a *leg*?", 400, 150, at=.6))),
    S("🇲🇽", "It's the axolotl, a salamander from lakes near Mexico City. It keeps its baby like features all its life.",
      B(0, 1, H("the *axolotl*", 60, 190), LAB("salamander · mexico", 320, at=.6))),
    S("🔁", "It can regenerate entire legs, its tail, parts of its spinal cord and heart, and even some brain tissue.",
      B(0, 1, TILES([("🦵", "legs"), ("🦴", "spinal cord"), ("❤️", "heart tissue")], 60, step=.4), H("what it *regrows*", 440, 140, at=1.4))),
    S("🔬", "Usually without scarring. Scientists study it, hoping to learn how regeneration works.",
      B(0, 1, VS(("humans", "^scar^", "", "a"), ("axolotl", "*regrow*", "", "g"), 60, size=180))),
    S("⚠️", "Sadly, it's critically endangered in the wild, in its only natural home.",
      B(0, 1, CHK(["Regrows limbs", "Even heart & spine parts", "Critically endangered"], 80, step=1.0))),
))

# 9
T.append(topic(
    "electric-eel-860-volts", "The fish that can make 860 volts",
    ("⚡", "A fish that", "makes electricity", "g", "The <u>electric eel</u>", ["~860 volts", "electrocytes", "not an eel"]),
    "An electric eel can produce a shock of up to around 860 volts. ⚡\n\nIts body is packed with thousands of special cells called electrocytes, stacked like batteries in a series. Fired together, they create a strong jolt used to stun prey and defend itself. A 2019 study described a species, Volta's electric eel, that reached about 860 volts. Fun fact: it's actually a knifefish, not a true eel.",
    "#electriceel #animalfacts #science #nature #amazon",
    S("⚡", "A fish that can generate up to around eight hundred and sixty volts. That's several times more than a wall socket.",
      B(0, 1, NUM(0, 860, 60, " V", label="up to", size=260, dur=1.2), H("from a *fish*", 420, 160, at=1.6))),
    S("🔋", "Its body is packed with thousands of special cells called electrocytes.",
      B(0, 1, DOTS(10, 4, 60, at=.2), H("*electrocytes*", 340, 160, at=1.4))),
    S("➕", "They're stacked like batteries in a series. Fired together, the voltage adds up.",
      B(0, 1, TOKS(["🔋", "+", "🔋", "+", "🔋", "= ⚡"], 60, step=.3), H("batteries in *series*", 380, 140, at=1.8))),
    S("🎯", "The jolt stuns prey and scares off predators. A twenty nineteen study measured about eight sixty volts in one species.",
      B(0, 1, TILES([("🎯", "stun prey"), ("🛡️", "defence")], 60, step=.5, size=270), H("what it's *for*", 440, 150, at=1.2))),
    S("🐟", "Fun fact: it's not actually an eel. It's a type of knifefish.",
      B(0, 1, CHK(["Up to ~860 volts", "Battery-like cells", "Not a true eel"], 80, step=1.0))),
))

# 10
T.append(topic(
    "how-geckos-walk-on-ceilings", "How geckos walk upside down without glue",
    ("🦎", "No glue,", "still sticks", "g", "How <u>gecko feet</u> work", ["setae", "van der Waals", "gecko tape"]),
    "How do geckos run across ceilings? 🦎\n\nTheir toes are covered with millions of microscopic hairs called setae, each splitting into even tinier tips. These get so close to a surface that weak attractions between molecules — van der Waals forces — add up to a powerful grip. No glue, no suction. Peeling the toe at an angle releases it instantly. Scientists have copied it to make \"gecko tape\".",
    "#gecko #animalfacts #biomimicry #science #nature",
    S("🦎", "A gecko can run across a glass ceiling, upside down. No glue, no suction cups. So how?",
      B(0, 1, EMO("🦎", 60, 220), H("*upside down*", 400, 150, at=.6))),
    S("🔬", "Its toes are covered with millions of microscopic hairs called setae. Each splits into even tinier tips.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("millions of *setae*", 360, 140, at=1.4))),
    S("🧲", "These tips get so close to a surface that tiny attractions between molecules kick in. Van der Waals forces.",
      B(0, 1, H("*van der Waals*", 60, 160), LAB("tiny molecular attraction", 290, at=.6))),
    S("➕", "Each one is weak. But millions together create a powerful grip. Peel the toe at an angle, and it lets go instantly.",
      B(0, 1, VS(("one hair", "^weak^", "", "a"), ("millions", "*strong*", "", "g"), 60, size=180))),
    S("🩹", "Scientists have copied this to create gecko tape, that sticks without glue.",
      B(0, 1, CHK(["Microscopic hairs", "Molecular attraction", "Inspired gecko tape"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-owls-turn-their-heads", "How owls turn their heads so far",
    ("🦉", "Owls can turn", "their heads ~270°", "g", "How <u>owl necks</u> work", ["fixed eyes", "14 vertebrae", "blood supply"]),
    "Owls can rotate their heads up to around 270 degrees. 🦉\n\nOwls' eyes are tube-shaped and fixed in their sockets, so they can't roll their eyes — they turn their whole head instead. They have about twice as many neck vertebrae as humans (14 vs 7), and special blood-vessel adaptations, described in a 2013 Johns Hopkins study, that keep blood flowing to the brain while twisting.",
    "#owls #birds #animalfacts #nature #science",
    S("🦉", "An owl can turn its head around about two hundred and seventy degrees. Here's how it doesn't hurt itself.",
      B(0, 1, NUM(0, 270, 60, "°", label="head rotation", size=260, dur=1.0), H("*twist*", 420, 170, at=1.4))),
    S("👁️", "Owls' eyes are tube shaped and fixed in their sockets. They can't roll their eyes, so they turn their whole head.",
      B(0, 1, VS(("you", "*eyes move*", "", "g"), ("owl", "^head moves^", "eyes fixed", "a"), 60, size=140))),
    S("🦴", "They have about twice as many neck bones as humans. Fourteen, compared with our seven.",
      B(0, 1, LAB("neck vertebrae", 20), BARS([("Human", 7, "a"), ("Owl", 14, "g")], 100, show=False), H("*double* the neck bones", 420, 120, at=1.4))),
    S("🩸", "And special blood vessel adaptations, described in a twenty thirteen study, keep blood flowing to the brain while twisting.",
      B(0, 1, EMO("🩸", 40, 200), H("blood keeps *flowing*", 330, 140, at=.4))),
    S("🌙", "Perfect for spotting prey in every direction, silently, at night.",
      B(0, 1, CHK(["Fixed eyes", "14 neck vertebrae", "Special blood vessels"], 80, step=1.0))),
))

# 12
T.append(topic(
    "elephants-hear-with-their-feet", "Elephants can 'hear' through their feet",
    ("🐘", "Elephants listen", "with their feet", "g", "<u>Elephant</u> ground talk", ["low rumbles", "vibrations", "kilometres"]),
    "Elephants can sense messages through the ground. 🐘\n\nThey make deep, low-frequency rumbles — some too low for humans to hear — that also travel as vibrations through the ground. Research suggests elephants can detect these vibrations with sensitive receptors in their feet and trunk, possibly from kilometres away. Sometimes they lean forward or lift a foot, as if listening.",
    "#elephants #animalfacts #wildlife #nature #science",
    S("🐘", "Elephants can sense messages from far away. Not just with their ears, but through their feet.",
      B(0, 1, EMO("🐘", 60, 220), H("listening with *feet*", 400, 140, at=.6))),
    S("🔊", "They make deep, low rumbles. Some are too low for humans to hear at all.",
      B(0, 1, WAVE(60, "low rumble", amp=40), H("*too low* for us", 360, 150, at=1.0))),
    S("🌍", "Those rumbles also travel as vibrations through the ground.",
      B(0, 1, FLOW([("🐘", "rumble"), ("🌍", "ground vibration"), ("🐘", "far elephant")], 60, step=.6), H("through the *ground*", 520, 140, at=2.0))),
    S("🦶", "Research suggests elephants detect these vibrations with sensitive receptors in their feet and trunk. Possibly from kilometres away.",
      B(0, 1, TILES([("🦶", "feet"), ("🐘", "trunk")], 60, step=.5, size=270), H("*sensitive* receptors", 440, 140, at=1.2))),
    S("👂", "Sometimes they lean forward, or lift a foot, as if they're listening to the ground.",
      B(0, 1, CHK(["Low rumbles", "Ground vibrations", "Felt through feet"], 80, step=1.0))),
))

# 13
T.append(topic(
    "honeybee-waggle-dance", "Bees give directions by dancing",
    ("🐝", "Bees share", "Google Maps by dancing", "g", "The <u>waggle dance</u>", ["direction", "distance", "Nobel Prize"]),
    "Honeybees tell each other where to find flowers — by dancing. 🐝\n\nIn the \"waggle dance\", a bee runs in a line while waggling its body, then loops back and repeats. The angle of the waggle run compared with straight up tells the direction relative to the sun; how long it waggles tells the distance. Karl von Frisch decoded it and shared the 1973 Nobel Prize.",
    "#bees #honeybee #animalfacts #nature #science",
    S("🐝", "A bee finds great flowers. Then it goes home and tells the others exactly where they are. By dancing.",
      B(0, 1, EMO("🐝", 60, 220), H("directions by *dance*", 400, 140, at=.6))),
    S("💃", "It's called the waggle dance. The bee runs in a straight line, waggling its body, then loops back and repeats.",
      B(0, 1, TOKS(["waggle →", "loop ↺", "waggle →", "loop ↻"], 60, step=.4), H("the *waggle* dance", 360, 140, at=1.8))),
    S("🧭", "The angle of the waggle run, compared with straight up, shows the direction, relative to the sun.",
      B(0, 1, VS(("angle", "*direction*", "vs the sun", "g"), ("waggle time", "*distance*", "longer = farther", "g"), 60, size=140))),
    S("⏱️", "And how long it waggles shows how far away the flowers are. Longer waggle, farther flowers.",
      B(0, 1, LAB("waggle time", 20), BARS([("Near flowers", 25, "a"), ("Far flowers", 85, "g")], 100, show=False), H("longer = *farther*", 420, 140, at=1.4))),
    S("🏅", "Scientist Karl von Frisch decoded this dance, and shared the nineteen seventy three Nobel Prize.",
      B(0, 1, CHK(["Angle = direction", "Duration = distance", "Nobel Prize, 1973"], 80, step=1.0))),
))

# 14
T.append(topic(
    "pistol-shrimp-snap", "The shrimp that hunts with a super-hot snap",
    ("🦐", "A snap hotter", "than you'd believe", "g", "The <u>pistol shrimp</u>", ["bubble", "loud snap", "stuns prey"]),
    "The pistol shrimp hunts with a snap. 🦐\n\nIt closes its special claw so fast that it shoots out a jet of water, creating a bubble that collapses violently. That collapse makes one of the loudest sounds in the ocean — enough to stun small prey — and, for a tiny instant, reaches temperatures of thousands of degrees, along with a brief flash of light.",
    "#pistolshrimp #animalfacts #ocean #science #marinelife",
    S("🦐", "A shrimp a few centimetres long, that hunts with a snap so violent it stuns its prey.",
      B(0, 1, EMO("🦐", 60, 220), H("hunting with a *snap*", 400, 140, at=.6))),
    S("🔫", "The pistol shrimp closes a special claw incredibly fast, shooting out a jet of water.",
      B(0, 1, EMO("🔫", 40, 200), H("a water *jet*", 330, 160, at=.4))),
    S("🫧", "That jet creates a bubble, which collapses violently.",
      B(0, 1, FLOW([("🦐", "claw snaps"), ("🫧", "bubble forms"), ("💥", "bubble collapses")], 60, step=.6), H("*collapse*", 520, 160, at=2.0))),
    S("🔊", "The collapse makes one of the loudest sounds in the ocean. Enough to stun small fish.",
      B(0, 1, EMO("🔊", 40, 200), H("*loud* enough to stun", 330, 140, at=.4))),
    S("🔥", "For a tiny instant, it even reaches thousands of degrees, with a brief flash of light.",
      B(0, 1, CHK(["Super-fast claw", "Collapsing bubble", "Brief flash & heat"], 80, step=1.0))),
))

# 15
T.append(topic(
    "immortal-jellyfish", "The jellyfish that can reverse its age",
    ("🪼", "A jellyfish that", "can turn young again", "g", "The <u>immortal jellyfish</u>", ["Turritopsis", "back to polyp", "repeat"]),
    "There's a jellyfish that can turn back into a younger form. 🪼\n\nWhen it's injured, stressed or old, Turritopsis dohrnii can transform back into a polyp — its early life stage — and grow up all over again. In theory, it can repeat this cycle, which is why it's nicknamed the \"immortal jellyfish\". In nature, most still die from predators or disease.",
    "#jellyfish #animalfacts #ocean #science #biology",
    S("🪼", "Imagine getting old, then turning back into a baby, and growing up again. One jellyfish can.",
      B(0, 1, EMO("🪼", 60, 220), H("turning *young* again", 400, 140, at=.6))),
    S("🔬", "It's called Turritopsis dohrnii. A tiny jellyfish, smaller than a fingernail.",
      B(0, 1, H("*Turritopsis*|dohrnii", 60, 150), LAB("smaller than a fingernail", 360, at=.6))),
    S("🔁", "When it's injured, stressed or old, it can transform back into a polyp. Its early life stage.",
      B(0, 1, FLOW([("🪼", "adult"), ("🔁", "transforms"), ("🌱", "polyp again")], 60, step=.6), H("*reverse* ageing", 520, 150, at=2.0))),
    S("♾️", "Then it grows up all over again. In theory, it can repeat this cycle. That's why it's called the immortal jellyfish.",
      B(0, 1, EMO("♾️", 40, 200), H("the *immortal* jellyfish", 330, 130, at=.4))),
    S("🐟", "In nature, most still die from predators or disease. But scientists study it to understand ageing.",
      B(0, 1, CHK(["Reverts to polyp", "Can repeat the cycle", "Studied for ageing"], 80, step=1.0))),
))

# 16
T.append(topic(
    "arctic-tern-longest-migration", "The bird that flies 70,000 km a year",
    ("🐦", "70,000 km", "every year", "g", "The <u>Arctic tern</u>", ["pole to pole", "longest migration", "two summers"]),
    "The Arctic tern makes the longest known migration of any animal. 🐦\n\nIt breeds in the Arctic, then flies to the Antarctic and back every year. A 2010 tracking study found an average round trip of around 70,000 km. Over a lifetime of 30 years or so, that can add up to roughly the distance to the Moon and back — about three times. It also enjoys two summers each year.",
    "#arctictern #birds #migration #animalfacts #nature",
    S("🐦", "A bird that weighs about as much as a mobile phone, and flies around seventy thousand kilometres every year.",
      B(0, 1, NUM(0, 70000, 60, " km", label="every year", size=210, dur=1.2), H("the *Arctic tern*", 420, 140, at=1.6))),
    S("🌍", "It breeds in the Arctic, then flies all the way to the Antarctic, and back again.",
      B(0, 1, FLOW([("🧊", "Arctic"), ("🌍", "whole planet"), ("🐧", "Antarctic")], 60, step=.6), H("*pole to pole*", 520, 150, at=2.0))),
    S("📡", "A twenty ten tracking study found an average round trip of around seventy thousand kilometres.",
      B(0, 1, EMO("📡", 40, 200), H("*tracked* in 2010", 330, 150, at=.4))),
    S("🌕", "Over a long lifetime, that adds up to about the distance to the Moon and back, around three times.",
      B(0, 1, EMO("🌕", 40, 200), H("Moon and back, *~3 times*", 330, 120, at=.4))),
    S("☀️", "And by chasing summer at both poles, it gets two summers every year.",
      B(0, 1, CHK(["~70,000 km a year", "Arctic ↔ Antarctic", "Two summers a year"], 80, step=1.0))),
))

# 17
T.append(topic(
    "crows-remember-faces", "Crows remember your face, and tell their friends",
    ("🐦‍⬛", "Crows never", "forget a face", "g", "How smart are <u>crows</u>?", ["masks", "years later", "teach others"]),
    "Crows can recognise individual human faces — and hold a grudge. 🐦‍⬛\n\nIn research at the University of Washington led by John Marzluff, researchers wearing a particular mask trapped and released some crows. For years afterwards, crows scolded anyone wearing that mask — including crows that had never been trapped, suggesting they learned it from others.",
    "#crows #birds #animalfacts #intelligence #nature",
    S("🐦‍⬛", "Upset a crow, and it might remember your face for years. And tell its friends.",
      B(0, 1, EMO("🐦‍⬛", 60, 220), H("they *remember*", 400, 150, at=.6))),
    S("🎭", "Researchers at the University of Washington wore a particular mask while trapping and releasing some crows.",
      B(0, 1, EMO("🎭", 40, 200), H("the *mask* experiment", 330, 140, at=.4))),
    S("📢", "For years afterwards, crows scolded and mobbed anyone wearing that mask.",
      B(0, 1, VS(("neutral mask", "*ignored*", "", "g"), ("trapper mask", "^scolded^", "for years", "a"), 60, size=150))),
    S("🗣️", "Even crows that had never been trapped joined in. They seemed to learn it from others.",
      B(0, 1, FLOW([("🐦‍⬛", "trapped crow"), ("🗣️", "alarm calls"), ("🐦‍⬛", "others learn")], 60, step=.6), H("they *teach* each other", 520, 120, at=2.0))),
    S("🧠", "Crows are among the smartest birds. Be nice to them.",
      B(0, 1, CHK(["Recognise faces", "Remember for years", "Share warnings"], 80, step=1.0))),
))

# 18
T.append(topic(
    "sharks-sense-electricity", "Sharks have a sixth sense for electricity",
    ("🦈", "Sharks can sense", "your heartbeat's electricity", "g", "Sharks' <u>electric sense</u>", ["ampullae", "tiny fields", "hidden prey"]),
    "Sharks have a sixth sense: they can detect electricity. 🦈\n\nTheir snouts are dotted with small pores leading to jelly-filled organs called the ampullae of Lorenzini. These sense the tiny electric fields made by the muscles and nerves of living animals — letting sharks find prey hidden under sand, even in the dark.",
    "#sharks #animalfacts #ocean #marinelife #science",
    S("🦈", "A fish hides under the sand, completely still. A shark finds it anyway. How?",
      B(0, 1, EMO("🦈", 60, 220), H("finding the *hidden*", 400, 140, at=.6))),
    S("⚡", "Every living animal produces tiny electric fields, from its muscles and nerves. Even a heartbeat.",
      B(0, 1, WAVE(60, "tiny electric field", amp=30), H("you're *electric*", 360, 150, at=1.0))),
    S("🔬", "Sharks' snouts are dotted with small pores, leading to jelly filled organs called the ampullae of Lorenzini.",
      B(0, 1, DOTS(9, 4, 60, at=.2), H("ampullae of *Lorenzini*", 340, 130, at=1.4))),
    S("🎯", "These sense those tiny electric fields, letting sharks find prey hidden under sand, even in the dark.",
      B(0, 1, FLOW([("🐟", "hidden fish"), ("⚡", "electric field"), ("🦈", "shark senses")], 60, step=.6), H("a *sixth sense*", 520, 150, at=2.0))),
    S("✅", "Rays, their close relatives, have the same superpower.",
      B(0, 1, CHK(["Living things make fields", "Pores on the snout", "Finds hidden prey"], 80, step=1.0))),
))

# 19
T.append(topic(
    "hummingbirds-fly-backwards", "The only birds that can fly backwards",
    ("🐦", "This bird", "flies backwards", "g", "How <u>hummingbirds</u> hover", ["50–80 beats/s", "hover", "backwards"]),
    "Hummingbirds can hover in place, fly sideways — and even backwards. 🐦\n\nTheir wings rotate at the shoulder and move in a figure-of-eight, creating lift on both the forward and back stroke. Some species beat their wings around 50 to 80 times a second. All that power needs fuel: their hearts can beat over 1,000 times a minute, and they visit hundreds of flowers a day for nectar.",
    "#hummingbird #birds #animalfacts #nature #science",
    S("🐦", "Most birds can only fly forwards. One tiny bird can hover in place, and even fly backwards.",
      B(0, 1, EMO("🐦", 60, 220), H("flying *backwards*", 400, 140, at=.6))),
    S("♾️", "Hummingbird wings rotate at the shoulder, moving in a figure of eight. They make lift on both the forward and back stroke.",
      B(0, 1, EMO("♾️", 40, 200), H("*figure-8* wings", 330, 150, at=.4))),
    S("⚡", "Some species beat their wings around fifty to eighty times every second.",
      B(0, 1, NUM(0, 80, 60, " /sec", label="wing beats, up to", size=240, dur=1.0), H("a *blur*", 420, 160, at=1.4))),
    S("❤️", "All that power needs fuel. Their hearts can beat over a thousand times a minute.",
      B(0, 1, LAB("heartbeats per minute", 20), BARS([("Human", 7, "a"), ("Hummingbird", 100, "g")], 100, show=False), H("*1,000+* bpm", 420, 150, at=1.4))),
    S("🌺", "So they visit hundreds of flowers a day, sipping nectar non stop.",
      B(0, 1, CHK(["Hover & fly backwards", "Figure-8 wings", "Super-fast heart"], 80, step=1.0))),
))

# 20
T.append(topic(
    "how-chameleons-change-colour", "How chameleons really change colour",
    ("🦎", "Chameleons don't", "change colour to hide", "a", "How <u>chameleons</u> change colour", ["nanocrystals", "light", "mood & heat"]),
    "Chameleons don't mainly change colour to hide — and they don't use pigment the way you'd think. 🦎\n\nA 2015 study from the University of Geneva found chameleon skin has layers of cells containing tiny nanocrystals. By changing the spacing between these crystals, the chameleon changes which colours of light are reflected. They mostly change colour to communicate — like showing off or calming down — and to manage body temperature.",
    "#chameleon #animalfacts #science #nature #biology",
    S("🦎", "Everyone thinks chameleons change colour to blend in. That's mostly not why. And the how is even cooler.",
      B(0, 1, EMO("🦎", 60, 220), H("not to *hide*?", 400, 150, at=.6))),
    S("💎", "A twenty fifteen study found chameleon skin has layers of cells containing tiny nanocrystals.",
      B(0, 1, DOTS(10, 4, 60, at=.2), H("tiny *nanocrystals*", 340, 140, at=1.4))),
    S("🌈", "By changing the spacing between those crystals, the chameleon changes which colours of light bounce back.",
      B(0, 1, VS(("relaxed", "*crystals close*", "greens", "g"), ("excited", "^crystals apart^", "yellows, reds", "a"), 60, size=110))),
    S("📢", "They mostly change colour to communicate. Showing off to rivals, or signalling they're calm.",
      B(0, 1, TILES([("📢", "showing off"), ("😌", "calming down"), ("🌡️", "temperature")], 60, step=.4), H("the *real* reasons", 440, 140, at=1.4))),
    S("🌡️", "And to manage body temperature. Darker colours absorb more heat on cold mornings.",
      B(0, 1, CHK(["Nanocrystal skin", "Light, not just pigment", "Mostly for signalling"], 80, step=1.0))),
))

# 21
T.append(topic(
    "wood-frog-freezes-solid", "The frog that freezes solid and comes back to life",
    ("🐸", "Frozen solid,", "then hops away", "g", "The <u>wood frog</u>", ["freezes", "heart stops", "sugar antifreeze"]),
    "The wood frog of North America can freeze in winter — and come back to life in spring. 🐸\n\nAs temperatures drop, a large part of the water in its body freezes, and its heart and breathing stop. Its liver floods its cells with glucose, which acts like antifreeze to protect them from damage. When it thaws, its heart starts beating again and it hops away.",
    "#woodfrog #animalfacts #nature #science #wildlife",
    S("🐸", "This frog freezes in winter. Its heart stops. And in spring, it simply thaws out, and hops away.",
      B(0, 1, EMO("🐸", 60, 220), H("frozen, then *alive*", 400, 140, at=.6))),
    S("❄️", "As winter sets in, a large part of the water in the wood frog's body freezes.",
      B(0, 1, EMO("❄️", 40, 200), H("*frozen* frog", 330, 160, at=.4))),
    S("🛑", "Its heart stops beating, and it stops breathing.",
      B(0, 1, VS(("heart", "~stopped~", "", "r"), ("breathing", "~stopped~", "", "r"), 60, size=120))),
    S("🍬", "Its liver floods its cells with glucose. The sugar works like antifreeze, protecting cells from damage.",
      B(0, 1, FLOW([("🫀", "liver"), ("🍬", "glucose"), ("🛡️", "cells protected")], 60, step=.6), H("sugar *antifreeze*", 520, 140, at=2.0))),
    S("🌱", "When spring comes, it thaws, its heart starts again, and off it hops.",
      B(0, 1, CHK(["Freezes in winter", "Heart stops", "Thaws in spring"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
