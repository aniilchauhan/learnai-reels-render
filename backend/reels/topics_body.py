"""Learn AI Daily — Human Body Facts: 21 hand-written reels, paper-mint theme.

Everyday "why does my body do that?" science. General education, not medical advice. Documented facts only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="paper-mint", header="LEARN AI DAILY · BODY FACTS", end_tag="BODY, EXPLAINED",
              end_line="Follow Learn AI Daily for one amazing body fact every day.")
CTA_TAGS = "#learnai #humanbody #sciencefacts"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "bacteria-vs-human-cells", "Are you more bacteria than human?",
    ("🦠", "Are you more", "bacteria than human?", "a", "The <u>10-to-1 myth</u>, fixed", ["38 trillion", "30 trillion", "about 1:1"]),
    "You may have heard you're \"10 times more bacteria than human\". That's outdated. 🦠\n\nA 2016 estimate by researchers Ron Sender, Shai Fuchs and Ron Milo put it at roughly 38 trillion bacteria and about 30 trillion human cells in a typical adult — closer to 1:1. Most of those bacteria live in your gut and help digest food.",
    "#microbiome #science #humanbody #gut #funfacts",
    S("🦠", "You've probably heard you're ten times more bacteria than human. That number is outdated.",
      B(0, 1, EMO("🦠", 60, 220), H("10 to 1?", 400, 160, at=.6), STAMP("outdated", 360, 580, at=1.2))),
    S("🔬", "In twenty sixteen, researchers re estimated it carefully, for a typical adult.",
      B(0, 1, EMO("🔬", 40, 200), H("a *2016* recount", 330, 150, at=.4), H("_Sender, Fuchs & Milo_", 520, 80, at=1.0))),
    S("⚖️", "About thirty eight trillion bacteria, and about thirty trillion human cells. Roughly one to one.",
      B(0, 1, LAB("in a typical adult", 20), BARS([("Bacteria", 56, "g"), ("Human cells", 44, "a")], 100, show=False), H("roughly *1 : 1*", 420, 150, at=1.4))),
    S("🍽️", "Most of those bacteria live in your gut. They help digest food and make some vitamins.",
      B(0, 1, TILES([("🍽️", "digestion"), ("💊", "some vitamins"), ("🛡️", "crowd out germs")], 60, step=.4), H("gut *helpers*", 440, 150, at=1.4))),
    S("🌱", "So you're not ten times bacteria. But you are a walking ecosystem.",
      B(0, 1, CHK(["~38 trillion bacteria", "~30 trillion human cells", "Mostly in the gut"], 80, step=1.0))),
))

# 2
T.append(topic(
    "why-stomach-doesnt-digest-itself", "Why doesn't your stomach digest itself?",
    ("🧪", "Acid strong enough", "to dissolve metal…", "g", "Why your <u>stomach</u> survives", ["pH 1.5–3.5", "mucus", "new cells"]),
    "Your stomach acid is strong — so why doesn't it digest the stomach itself? 🧪\n\nStomach acid has a pH of about 1.5 to 3.5. The stomach protects itself with a thick layer of mucus and bicarbonate that neutralises acid at the surface, and its lining cells are replaced every few days. When that protection is damaged, ulcers can form.",
    "#humanbody #stomach #digestion #science #biology",
    S("🧪", "Your stomach is full of acid strong enough to break down food. So why doesn't it digest the stomach itself?",
      B(0, 1, EMO("🧪", 60, 220), H("why doesn't it *eat itself*?", 400, 120, at=.6))),
    S("📉", "Stomach acid has a pH of about one point five to three point five. Very acidic.",
      B(0, 1, NUM(7, 2, 60, "", dec=0, label="pH (lower = more acidic)", size=240, dur=1.0, color="r"), H("*very* acidic", 420, 150, at=1.4))),
    S("🛡️", "The stomach coats itself with a thick layer of mucus, plus bicarbonate that neutralises acid right at the surface.",
      B(0, 1, VS(("inside", "^acid^", "pH ~2", "a"), ("at the wall", "*mucus shield*", "neutralised", "g"), 60, size=140))),
    S("🔄", "And its lining cells are replaced every few days, so any damage is constantly repaired.",
      B(0, 1, EMO("🔄", 40, 200), H("*new lining* every few days", 330, 120, at=.4))),
    S("⚠️", "When that protection gets damaged, sores called ulcers can form. That's when you see a doctor.",
      B(0, 1, CHK(["Strong acid", "Mucus shield", "Constant repair"], 80, step=1.0))),
))

# 3
T.append(topic(
    "babies-have-more-bones", "Babies have more bones than adults",
    ("🦴", "Babies have", "more bones than you", "g", "Why <u>bones</u> fuse", ["~270–300", "206", "skull & spine"]),
    "A newborn has more bones than you do. 🦴\n\nBabies are born with roughly 270 to 300 bones and bone pieces. As they grow, many fuse together — in the skull, spine and pelvis — until adults end up with 206. Soft gaps in a baby's skull help it pass through birth and leave room for the brain to grow.",
    "#humanbody #bones #biology #science #funfacts",
    S("🦴", "A newborn baby has more bones than you do. Here's what happens to them.",
      B(0, 1, EMO("👶", 60, 220), H("*more* bones?", 400, 150, at=.6))),
    S("🔢", "Babies are born with roughly two hundred seventy to three hundred bones and bone pieces.",
      B(0, 1, VS(("newborn", "*~300*", "bones & pieces", "g"), ("adult", "^206^", "bones", "a"), 60, size=200))),
    S("🔗", "As they grow, many of them fuse together. In the skull, the spine, and the pelvis.",
      B(0, 1, TILES([("💀", "skull"), ("🦴", "spine"), ("🦵", "pelvis")], 60, step=.4), H("bones *fuse*", 440, 150, at=1.4))),
    S("👶", "Soft gaps in a baby's skull help it pass through birth, and leave room for the brain to grow fast.",
      B(0, 1, EMO("🧠", 40, 200), H("room to *grow*", 330, 150, at=.4))),
    S("✅", "By adulthood, you end up with two hundred and six bones. More than half of them in your hands and feet.",
      B(0, 1, CHK(["~300 at birth", "Bones fuse", "206 as an adult"], 80, step=1.0))),
))

# 4
T.append(topic(
    "how-long-are-your-blood-vessels", "Your blood vessels could circle the Earth",
    ("🩸", "Your blood vessels", "could circle Earth", "g", "How long are your <u>blood vessels</u>?", ["arteries", "veins", "capillaries"]),
    "If you laid out all the blood vessels in an adult body end to end, they're often estimated at around 100,000 km — enough to go around the Earth about two and a half times. 🩸\n\nMost of that length is capillaries, tiny vessels so narrow that red blood cells pass through almost single file, delivering oxygen to every cell.",
    "#humanbody #bloodvessels #biology #science #funfacts",
    S("🩸", "If you laid every blood vessel in your body end to end, how long would it be? Guess.",
      B(0, 1, EMO("🩸", 60, 220), H("guess the *length*", 400, 140, at=.6))),
    S("📏", "It's often estimated at around a hundred thousand kilometres, in an adult.",
      B(0, 1, NUM(0, 100000, 60, " km", label="all vessels end to end", size=180, dur=1.2), H("*about*", 420, 150, at=1.6))),
    S("🌍", "That's enough to go around the Earth about two and a half times.",
      B(0, 1, EMO("🌍", 40, 200), H("*2.5×* around Earth", 330, 150, at=.4))),
    S("🔬", "Most of that length is capillaries. Tiny vessels so narrow, red blood cells pass through almost single file.",
      B(0, 1, TILES([("❤️", "arteries"), ("💙", "veins"), ("🔬", "capillaries")], 60, step=.4), H("mostly *capillaries*", 440, 140, at=1.4))),
    S("🫁", "That's how oxygen reaches almost every single cell in your body.",
      B(0, 1, CHK(["~100,000 km", "Mostly capillaries", "Oxygen to every cell"], 80, step=1.0))),
))

# 5
T.append(topic(
    "how-many-times-your-heart-beats", "How many times does your heart beat in a day?",
    ("❤️", "Your heart beats", "~1 lakh times a day", "g", "Your <u>heart</u> by the numbers", ["~70 bpm", "1 lakh/day", "never rests"]),
    "Your heart beats about 1 lakh times a day — without you ever thinking about it. ❤️\n\nAt around 70 beats a minute, that's roughly 100,000 beats a day and about 3.5 crore a year. Each beat is triggered by the heart's own natural pacemaker, a cluster of cells called the sinoatrial node.",
    "#heart #humanbody #science #health #funfacts",
    S("❤️", "Your heart has been beating this whole time, and you never had to think about it once. How many times a day?",
      B(0, 1, EMO("❤️", 60, 220), H("how many *beats*?", 400, 150, at=.6))),
    S("⏱️", "At around seventy beats a minute, a resting adult heart beats about a hundred thousand times a day.",
      B(0, 1, NUM(0, 100000, 60, "", label="beats per day", size=210, dur=1.2), H("*~1 lakh* a day", 420, 150, at=1.6))),
    S("📅", "That's roughly three and a half crore beats a year.",
      B(0, 1, NUM(0, 3.5, 60, " crore", dec=1, label="beats per year", size=220, dur=1.0), H("every *year*", 420, 150, at=1.4))),
    S("⚡", "Each beat is triggered by the heart's own natural pacemaker. A cluster of cells called the sinoatrial node.",
      B(0, 1, WAVE(60, "heartbeat signal", amp=60), H("its own *pacemaker*", 360, 140, at=1.0))),
    S("😴", "It never takes a day off. Not even while you sleep.",
      B(0, 1, CHK(["~70 beats / minute", "~1 lakh / day", "Self-powered rhythm"], 80, step=1.0))),
))

# 6
T.append(topic(
    "brain-energy-use", "Your brain is 2% of your weight but uses 20% of your energy",
    ("🧠", "2% of your weight,", "20% of your energy", "g", "Your <u>brain's</u> energy bill", ["neurons", "always on", "glucose"]),
    "Your brain is only about 2% of your body weight — but uses around 20% of your energy at rest. 🧠\n\nBillions of neurons constantly send electrical signals and keep their chemical balance ready to fire, even when you're resting or asleep. Most of that energy comes from glucose, delivered by a steady blood supply.",
    "#brain #neuroscience #humanbody #science #funfacts",
    S("🧠", "Your brain is tiny compared to the rest of you. But it's the hungriest organ you have.",
      B(0, 1, EMO("🧠", 60, 220), H("the *hungriest* organ", 400, 140, at=.6))),
    S("⚖️", "It's only about two percent of your body weight.",
      B(0, 1, NUM(0, 2, 60, "%", label="of your body weight", size=260, dur=1.0), H("*tiny*", 420, 160, at=1.4))),
    S("🔋", "But it uses around twenty percent of your body's energy at rest.",
      B(0, 1, LAB("share of body", 20), BARS([("Weight", 2, "a"), ("Energy used", 20, "g")], 100, show=False), H("*10×* its share", 420, 150, at=1.4))),
    S("⚡", "Billions of neurons constantly send signals, and keep themselves ready to fire. Even while you sleep.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("*always* on", 360, 160, at=1.4))),
    S("🍚", "Most of that energy comes from glucose, delivered by a steady flow of blood.",
      B(0, 1, CHK(["2% of weight", "~20% of energy", "Runs on glucose"], 80, step=1.0))),
))

# 7
T.append(topic(
    "your-eyes-blind-spot", "You have a blind spot in each eye right now",
    ("👁️", "You have a hole", "in your vision", "g", "Your eye's <u>blind spot</u>", ["optic nerve", "no sensors", "brain fills it"]),
    "Right now, each of your eyes has a blind spot — and you never notice it. 👁️\n\nWhere the optic nerve leaves the back of the eye, there are no light-sensing cells. Your brain fills in the gap using what's around it and what the other eye sees. Try it: close one eye, focus on a dot, and move a second dot sideways — at a certain point, it vanishes.",
    "#eyes #vision #brain #science #funfacts",
    S("👁️", "Right now, there's a hole in your vision. In each eye. You've just never noticed it.",
      B(0, 1, EMO("👁️", 60, 220), H("a *hole* in your vision", 400, 130, at=.6))),
    S("🔌", "Where the optic nerve leaves the back of your eye, there are no light sensing cells at all.",
      B(0, 1, VS(("most of the retina", "*sensors*", "sees light", "g"), ("optic nerve exit", "~none~", "blind spot", "r"), 60, size=140))),
    S("🧠", "Your brain fills in the gap, using the surrounding image, and what your other eye sees.",
      B(0, 1, FLOW([("👁️", "gap in image"), ("🧠", "brain guesses"), ("🖼️", "seamless view")], 60, step=.6), H("the brain *fills it in*", 520, 130, at=2.0))),
    S("🔴", "Try it. Close your left eye, stare at a dot with your right, and slowly move another dot to the side.",
      B(0, 1, TOKS(["●", "        ", "●"], 60, step=.5), H("try the *test*", 360, 160, at=1.6))),
    S("✨", "At a certain point, the second dot simply vanishes. That's your blind spot.",
      B(0, 1, CHK(["No sensors at nerve exit", "Brain fills the gap", "Find it with the dot test"], 80, step=1.0))),
))

# 8
T.append(topic(
    "tongue-map-myth", "The tongue taste map is a myth",
    ("👅", "The tongue map", "you learned is wrong", "r", "The <u>tongue map</u> myth", ["all areas", "5 tastes", "mistranslation"]),
    "Remember the tongue map — sweet at the tip, bitter at the back? It's a myth. 👅\n\nIt came from a misreading of a 1901 German study that found only small differences in sensitivity. In reality, taste buds all over your tongue can detect all five basic tastes: sweet, sour, salty, bitter and umami. Try it: put sugar on the back of your tongue.",
    "#tongue #taste #mythbusting #science #funfacts",
    S("👅", "Sweet at the tip, bitter at the back. You probably learned this tongue map in school. It's a myth.",
      B(0, 1, EMO("👅", 60, 220), H("the *tongue map*", 400, 150, at=.6), STAMP("myth", 380, 580, at=1.2))),
    S("📜", "It came from a misreading of a nineteen oh one German study, which only found small differences in sensitivity.",
      B(0, 1, EMO("📜", 40, 200), H("a *misread* study", 330, 150, at=.4))),
    S("🗺️", "The tiny differences got turned into a neat map, with separate zones. That map stuck in textbooks for decades.",
      B(0, 1, VS(("study said", "*small differences*", "", "g"), ("textbooks said", "~separate zones~", "", "r"), 60, size=110))),
    S("🍬", "In reality, taste buds all over your tongue can detect all five basic tastes. Sweet, sour, salty, bitter and umami.",
      B(0, 1, TOKS(["sweet", "sour", "salty", "bitter", "umami"], 60, step=.3), H("*everywhere*", 380, 160, at=1.8))),
    S("🧪", "Try it. Put a little sugar on the back of your tongue. You'll taste the sweetness just fine.",
      B(0, 1, CHK(["No taste zones", "5 basic tastes", "Try the sugar test"], 80, step=1.0))),
))

# 9
T.append(topic(
    "why-we-get-goosebumps", "Why do we get goosebumps?",
    ("🥶", "Goosebumps are", "a leftover from fur", "g", "Why we get <u>goosebumps</u>", ["tiny muscles", "fur", "emotion"]),
    "Why do we get goosebumps? 🥶\n\nEach hair has a tiny muscle, the arrector pili. When you're cold or have a strong emotion, these muscles contract and pull hairs upright, making little bumps. In furry animals, raised fur traps warm air or makes them look bigger to threats. For us, with little body hair, it's mostly a leftover reflex.",
    "#goosebumps #humanbody #evolution #science #funfacts",
    S("🥶", "Cold breeze, or a goosebump moment in a song, and your skin goes bumpy. Why?",
      B(0, 1, EMO("🥶", 60, 220), H("why the *bumps*?", 400, 150, at=.6))),
    S("💪", "Each hair on your body has a tiny muscle attached, called the arrector pili.",
      B(0, 1, EMO("💪", 40, 200), H("a tiny *muscle* per hair", 330, 130, at=.4))),
    S("⬆️", "When you're cold, or feel a strong emotion, these muscles contract, and pull the hairs upright. That makes the bumps.",
      B(0, 1, FLOW([("🥶", "cold / emotion"), ("💪", "muscle contracts"), ("⬆️", "hair stands")], 60, step=.6), H("*bumps* appear", 520, 150, at=2.0))),
    S("🐈", "In furry animals, raised fur traps warm air, or makes them look bigger to scare off threats.",
      B(0, 1, VS(("cold", "*🐈 fluffs up*", "traps warm air", "g"), ("threat", "^🐈 looks big^", "scares rivals", "a"), 60, size=110))),
    S("🧬", "With so little body hair, it doesn't do much for us. It's mostly a leftover reflex from our furry ancestors.",
      B(0, 1, CHK(["Tiny hair muscles", "Cold or emotion", "Leftover from fur"], 80, step=1.0))),
))

# 10
T.append(topic(
    "why-yawning-is-contagious", "Why is yawning contagious?",
    ("🥱", "Try not to yawn", "while watching this", "g", "Why <u>yawns</u> spread", ["contagious", "social", "still debated"]),
    "Did you yawn just reading this? 🥱\n\nYawning is famously contagious — seeing, hearing or even reading about a yawn can trigger one. Studies suggest we catch yawns more from people we're close to, and contagious yawning seems to develop in early childhood. Exactly why we yawn is still debated, with ideas ranging from brain cooling to signalling a change in alertness.",
    "#yawning #brain #psychology #science #funfacts",
    S("🥱", "Here's a challenge. Try not to yawn while watching this.",
      B(0, 1, EMO("🥱", 60, 220), H("don't *yawn*", 400, 160, at=.6))),
    S("👀", "Seeing someone yawn, hearing a yawn, or even reading about yawning can trigger one.",
      B(0, 1, TILES([("👀", "seeing"), ("👂", "hearing"), ("📖", "reading")], 60, step=.4), H("highly *contagious*", 440, 140, at=1.4))),
    S("👨‍👩‍👧", "Studies suggest we catch yawns more easily from people we're close to, like family and friends.",
      B(0, 1, LAB("chance of catching a yawn", 20), BARS([("Strangers", 30, "a"), ("Close family", 70, "g")], 100, show=False), H("closer = *more catching*", 420, 120, at=1.4))),
    S("🤔", "Exactly why we yawn is still debated. Ideas include cooling the brain, or signalling a change in alertness.",
      B(0, 1, EMO("🤔", 40, 200), H("still *debated*", 330, 150, at=.4))),
    S("😄", "So, did you yawn? If you did, you're in good company.",
      B(0, 1, CHK(["Contagious", "Stronger with loved ones", "Purpose still debated"], 80, step=1.0))),
))

# 11
T.append(topic(
    "what-causes-hiccups", "What actually causes hiccups?",
    ("😮", "Hic!", "What's happening?", "g", "What causes <u>hiccups</u>", ["diaphragm", "vocal cords", "usually harmless"]),
    "What actually makes the \"hic\" sound? 😮\n\nA hiccup is a sudden, involuntary contraction of your diaphragm — the muscle under your lungs. You suddenly breathe in, and a split second later your vocal cords snap shut, making the \"hic\". Triggers include eating fast, fizzy drinks and excitement. Most hiccups go away on their own; health services advise seeing a doctor if they last more than 48 hours.",
    "#hiccups #humanbody #science #health #funfacts",
    S("😮", "Hic! Your body suddenly does this, and you can't stop it. What's actually happening?",
      B(0, 1, EMO("😮", 60, 220), H("*hic!*", 400, 170, at=.6))),
    S("🫁", "A hiccup is a sudden, involuntary contraction of your diaphragm. The big muscle under your lungs.",
      B(0, 1, EMO("🫁", 40, 200), H("a *diaphragm* spasm", 330, 140, at=.4))),
    S("🔒", "You suddenly breathe in. A split second later, your vocal cords snap shut. That's the hic sound.",
      B(0, 1, FLOW([("🫁", "sudden breath"), ("🔒", "cords snap shut"), ("😮", "hic!")], 60, step=.6), H("the *sound*", 520, 160, at=2.0))),
    S("🥤", "Common triggers: eating too fast, fizzy drinks, spicy food, and excitement.",
      B(0, 1, TILES([("🍽️", "eating fast"), ("🥤", "fizzy drinks"), ("🌶️", "spicy food")], 60, step=.4), H("common *triggers*", 440, 140, at=1.4))),
    S("✅", "Most hiccups go away on their own. If they last more than forty eight hours, see a doctor.",
      B(0, 1, CHK(["Diaphragm spasm", "Vocal cords close", "48 hours+ → doctor"], 80, step=1.0))),
))

# 12
T.append(topic(
    "fingerprints-are-unique", "Even identical twins have different fingerprints",
    ("👆", "Identical twins,", "different fingerprints", "g", "Why <u>fingerprints</u> are unique", ["formed before birth", "random", "for life"]),
    "Identical twins share the same DNA — but not the same fingerprints. 👆\n\nFingerprints form before birth, as ridges develop on the skin of the fingertips. Their exact pattern is shaped by tiny random factors in the womb, like position, pressure and growth rate. So even identical twins end up with different prints, which stay the same for life.",
    "#fingerprints #twins #biology #science #funfacts",
    S("👆", "Identical twins have the same DNA. But their fingerprints are different. How?",
      B(0, 1, EMO("👆", 60, 220), H("same DNA, *different prints*", 400, 110, at=.6))),
    S("🤰", "Fingerprints form before birth, as ridges develop on the skin of the fingertips.",
      B(0, 1, EMO("🤰", 40, 200), H("formed *before birth*", 330, 140, at=.4))),
    S("🎲", "The exact pattern is shaped by tiny random factors in the womb. Position, pressure, and how fast the skin grows.",
      B(0, 1, TILES([("📍", "position"), ("🤏", "pressure"), ("📈", "growth rate")], 60, step=.4), H("tiny *random* factors", 440, 130, at=1.4))),
    S("👯", "Genes set the general type, like loops or whorls. But the fine details differ, even for twins.",
      B(0, 1, VS(("genes decide", "*type*", "loops, whorls", "g"), ("chance decides", "^details^", "unique to you", "a"), 60, size=150))),
    S("🔒", "And they stay the same your whole life. That's why phones and police can use them.",
      B(0, 1, CHK(["Formed in the womb", "Shaped by chance", "Same for life"], 80, step=1.0))),
))

# 13
T.append(topic(
    "why-fingers-wrinkle-in-water", "Why do fingers wrinkle in water?",
    ("🖐️", "Wrinkly fingers", "are on purpose?", "g", "Why <u>fingers wrinkle</u> in water", ["nerves", "blood vessels", "grip"]),
    "Wrinkly fingers after a long bath aren't just soggy skin. 🖐️\n\nThe wrinkling is controlled by your nervous system: blood vessels under the skin narrow, and the skin folds. Fingers with damaged nerves don't wrinkle the same way. One theory is that wrinkles help grip wet objects — a 2013 study found people moved wet marbles faster with wrinkled fingers — though later studies have been mixed.",
    "#humanbody #science #nervoussystem #evolution #funfacts",
    S("🖐️", "Stay in water too long, and your fingers go wrinkly. Most people think it's just soggy skin. It's not.",
      B(0, 1, EMO("🖐️", 60, 220), H("not just *soggy*", 400, 150, at=.6))),
    S("🧠", "The wrinkling is controlled by your nervous system. Blood vessels under the skin narrow, and the skin folds.",
      B(0, 1, FLOW([("💧", "wet skin"), ("🧠", "nerve signal"), ("〰️", "vessels narrow")], 60, step=.6), H("*nerve*-controlled", 520, 140, at=2.0))),
    S("🩺", "Doctors noticed that fingers with damaged nerves don't wrinkle the same way in water.",
      B(0, 1, VS(("healthy nerves", "*wrinkle*", "", "g"), ("damaged nerves", "^don't^", "", "a"), 60, size=170))),
    S("🫧", "One theory: wrinkles help grip wet things, like tyre treads. A twenty thirteen study found people moved wet marbles faster with wrinkled fingers.",
      B(0, 1, EMO("🛞", 40, 200), H("like *tyre treads*?", 330, 140, at=.4))),
    S("🤔", "Later studies have been mixed, so the grip idea is still debated. But the nerve control part is solid.",
      B(0, 1, CHK(["Nerve-controlled", "Vessels narrow", "Grip theory: debated"], 80, step=1.0))),
))

# 14
T.append(topic(
    "why-spinning-makes-you-dizzy", "Why you feel dizzy after spinning",
    ("😵‍💫", "Why does the room", "keep spinning?", "g", "Why <u>spinning</u> makes you dizzy", ["inner ear", "fluid", "mismatch"]),
    "You stop spinning, but the room keeps going. Why? 😵‍💫\n\nYour inner ear has three tiny loops called semicircular canals, filled with fluid that moves when your head turns. Sensors read that movement. When you stop suddenly, the fluid keeps swirling for a moment — so your ears say \"still spinning\" while your eyes say \"stopped\". That mismatch is dizziness. Dancers \"spot\" a fixed point to reduce it.",
    "#innerear #balance #humanbody #science #funfacts",
    S("😵‍💫", "You stop spinning, but the room keeps going around. What's happening inside you?",
      B(0, 1, EMO("😵‍💫", 60, 220), H("the room *keeps spinning*", 400, 120, at=.6))),
    S("👂", "Your inner ear has three tiny loops called semicircular canals, filled with fluid.",
      B(0, 1, TOKS(["loop 1", "loop 2", "loop 3"], 60, step=.4), H("fluid-filled *canals*", 360, 140, at=1.6))),
    S("🌊", "When your head turns, the fluid moves, and tiny sensors read that movement. That's how you sense rotation.",
      B(0, 1, FLOW([("🔄", "head turns"), ("🌊", "fluid moves"), ("📡", "sensors fire")], 60, step=.6), H("sensing *rotation*", 520, 140, at=2.0))),
    S("⚖️", "When you stop suddenly, the fluid keeps swirling. Your ears say, still spinning. Your eyes say, stopped.",
      B(0, 1, VS(("your ears", "^spinning!^", "fluid still moving", "a"), ("your eyes", "*stopped*", "room is still", "g"), 60, size=105))),
    S("💃", "That mismatch is dizziness. Dancers spot a fixed point while turning, to reduce it.",
      B(0, 1, CHK(["Inner ear fluid", "Keeps moving after you stop", "Spot a fixed point"], 80, step=1.0))),
))

# 15
T.append(topic(
    "why-your-body-freezes-in-dreams", "Why your body is paralysed while you dream",
    ("😴", "Your body is", "paralysed every night", "g", "<u>REM sleep</u> explained", ["vivid dreams", "muscle atonia", "safety"]),
    "Every night, while you dream, most of your muscles are temporarily switched off. 😴\n\nVivid dreams mostly happen during REM (rapid eye movement) sleep. During REM, your brain sends signals that relax most of your body's muscles — called atonia — so you don't act out your dreams. Your eyes and breathing muscles keep working. Sometimes this lingers for a moment after waking, called sleep paralysis.",
    "#sleep #dreams #remsleep #brain #science",
    S("😴", "Every night, while you dream, most of your muscles are switched off. And that's a good thing.",
      B(0, 1, EMO("😴", 60, 220), H("switched *off*?", 400, 150, at=.6))),
    S("👁️", "Your most vivid dreams mostly happen during REM sleep. Rapid eye movement.",
      B(0, 1, H("*REM* sleep", 60, 200), LAB("rapid eye movement", 330, at=.6))),
    S("🔇", "During REM, your brain sends signals that relax most of your muscles. It's called atonia.",
      B(0, 1, VS(("brain", "*very active*", "dreaming", "g"), ("most muscles", "^relaxed^", "atonia", "a"), 60, size=112))),
    S("🛡️", "That stops you acting out your dreams. Running, fighting, falling, while you're actually in bed.",
      B(0, 1, EMO("🛡️", 40, 200), H("a built-in *safety switch*", 330, 120, at=.4))),
    S("🫁", "Your eyes and breathing muscles keep working. Sometimes the paralysis lingers a moment after waking. That's sleep paralysis.",
      B(0, 1, CHK(["Dreams in REM", "Muscles relaxed", "Breathing continues"], 80, step=1.0))),
))

# 16
T.append(topic(
    "brain-cant-feel-pain", "Your brain can't feel pain",
    ("🧠", "The brain itself", "feels no pain", "g", "Why <u>brain surgery</u> can be awake", ["no pain receptors", "awake surgery", "headaches"]),
    "Here's a strange fact: the brain itself has no pain receptors. 🧠\n\nIt processes all the pain you feel, but brain tissue can't sense pain directly. That's why some brain surgeries are done while the patient is awake (with the scalp numbed), so surgeons can check speech and movement in real time. Headaches come from surrounding tissues, nerves and blood vessels — not the brain itself.",
    "#brain #neuroscience #surgery #science #funfacts",
    S("🧠", "Your brain feels every pain in your body. But the brain itself can't feel pain at all.",
      B(0, 1, EMO("🧠", 60, 220), H("it feels *no pain*", 400, 150, at=.6))),
    S("📡", "Brain tissue has no pain receptors. It processes pain signals, but can't sense damage to itself directly.",
      B(0, 1, VS(("skin, muscles", "*pain sensors*", "", "g"), ("brain tissue", "~none~", "", "r"), 60, size=150))),
    S("🩺", "That's why some brain surgeries are done while the patient is awake, with the scalp numbed.",
      B(0, 1, EMO("🩺", 40, 200), H("*awake* surgery", 330, 150, at=.4))),
    S("🗣️", "Surgeons can ask the patient to talk or move, to protect areas that control speech and movement.",
      B(0, 1, FLOW([("🗣️", "patient talks"), ("🧠", "surgeon maps"), ("🛡️", "areas protected")], 60, step=.6), H("real-time *mapping*", 520, 140, at=2.0))),
    S("🤕", "So where do headaches come from? Surrounding tissues, nerves and blood vessels. Not the brain itself.",
      B(0, 1, CHK(["No pain receptors", "Awake surgery possible", "Headaches: nearby tissues"], 80, step=1.0))),
))

# 17
T.append(topic(
    "tooth-enamel-cant-regrow", "The hardest part of your body can't grow back",
    ("🦷", "Hardest thing in your body", "can't regrow", "g", "Why <u>tooth enamel</u> matters", ["hardest", "no repair", "fluoride"]),
    "The hardest substance in your body is tooth enamel — and it can't grow back. 🦷\n\nEnamel is made mostly of mineral. The cells that build it disappear once a tooth has formed, so lost enamel isn't replaced. Acidic foods and drinks, and the acid made by mouth bacteria from sugar, slowly wear it away. Fluoride toothpaste helps strengthen what's there.",
    "#teeth #dentalcare #humanbody #science #health",
    S("🦷", "The hardest substance in your whole body is in your mouth. And once it's gone, it can't grow back.",
      B(0, 1, EMO("🦷", 60, 220), H("*hardest* in your body", 400, 130, at=.6))),
    S("💎", "It's tooth enamel. Made mostly of mineral. Harder than bone.",
      B(0, 1, VS(("bone", "^hard^", "", "a"), ("enamel", "*hardest*", "", "g"), 60, size=125))),
    S("🚫", "The cells that build enamel disappear once a tooth has formed. So lost enamel isn't replaced.",
      B(0, 1, EMO("🚫", 40, 200), H("*no* regrowth", 330, 160, at=.4))),
    S("🥤", "Acidic drinks, and the acid that mouth bacteria make from sugar, slowly wear it away.",
      B(0, 1, FLOW([("🍬", "sugar"), ("🦠", "mouth bacteria"), ("🧪", "acid on enamel")], 60, step=.6), H("slow *wear*", 520, 160, at=2.0))),
    S("✅", "Fluoride toothpaste helps strengthen what you have. Brush twice a day, and go easy on sugary drinks.",
      B(0, 1, CHK(["Fluoride toothpaste", "Brush twice daily", "Fewer sugary drinks"], 80, step=1.0))),
))

# 18
T.append(topic(
    "why-ears-pop-on-planes", "Why your ears pop on a plane",
    ("✈️", "Why do your ears", "pop on planes?", "g", "Why <u>ears pop</u>", ["air pressure", "Eustachian tube", "swallow"]),
    "Why do your ears pop when a plane takes off or lands? ✈️\n\nAir pressure in the cabin changes, but the air trapped behind your eardrum lags behind, so the eardrum bulges and feels blocked. A small tube — the Eustachian tube — connects your middle ear to the back of your throat. Swallowing, yawning or chewing opens it, letting pressure equalise with a \"pop\".",
    "#travel #flying #ears #humanbody #science",
    S("✈️", "The plane starts landing, and your ears feel blocked. Then, pop. What's going on?",
      B(0, 1, EMO("✈️", 60, 220), H("blocked, then *pop*", 400, 140, at=.6))),
    S("🌡️", "The air pressure in the cabin changes. But the air trapped behind your eardrum lags behind.",
      B(0, 1, VS(("cabin", "*changes*", "fast", "g"), ("behind eardrum", "^lags^", "trapped air", "a"), 60, size=170))),
    S("🥁", "So your eardrum gets pushed in or out, and feels tight and blocked.",
      B(0, 1, EMO("🥁", 40, 200), H("eardrum *pushed*", 330, 150, at=.4))),
    S("🔓", "A small tube, the Eustachian tube, connects your middle ear to the back of your throat. Swallowing opens it.",
      B(0, 1, FLOW([("👂", "middle ear"), ("🔓", "tube opens"), ("😮", "throat")], 60, step=.6), H("the *Eustachian tube*", 520, 120, at=2.0))),
    S("✅", "Pressure equalises, and you hear the pop. Swallow, yawn or chew gum during take off and landing.",
      B(0, 1, CHK(["Swallow", "Yawn", "Chew gum"], 80, step=1.0))),
))

# 19
T.append(topic(
    "why-you-cant-tickle-yourself", "Why you can't tickle yourself",
    ("🪶", "Why can't you", "tickle yourself?", "g", "Why <u>self-tickling</u> fails", ["prediction", "cerebellum", "surprise"]),
    "Try tickling yourself. Nothing, right? 🪶\n\nWhen you move, your brain predicts the sensation your movement will cause — and dampens it. Research by Sarah-Jayne Blakemore and colleagues around 1998–2000 linked this to the cerebellum. Tickling relies on surprise, so when your own brain already knows what's coming, it barely registers.",
    "#brain #neuroscience #tickle #science #funfacts",
    S("🪶", "Go on, try tickling yourself. Nothing happens, right? There's a neat reason.",
      B(0, 1, EMO("🪶", 60, 220), H("*nothing* happens", 400, 150, at=.6))),
    S("🔮", "Whenever you move, your brain predicts the sensation that movement will cause.",
      B(0, 1, EMO("🔮", 40, 200), H("your brain *predicts*", 330, 140, at=.4))),
    S("🔇", "Predicted sensations get dampened. Your brain turns down the volume on what it already expects.",
      B(0, 1, VS(("someone else", "*surprise!*", "full feeling", "g"), ("you", "^predicted^", "dampened", "a"), 60, size=105))),
    S("🧠", "Research by Sarah Jayne Blakemore and colleagues linked this prediction to the cerebellum.",
      B(0, 1, H("the *cerebellum*", 60, 170), LAB("blakemore & colleagues · ~1998–2000", 300, at=.6))),
    S("😂", "Tickling needs surprise. When your own brain already knows what's coming, it barely registers.",
      B(0, 1, CHK(["Brain predicts", "Predicted = dampened", "Tickles need surprise"], 80, step=1.0))),
))

# 20
T.append(topic(
    "what-causes-brain-freeze", "What causes brain freeze?",
    ("🍦", "Brain freeze:", "what's happening?", "g", "What causes <u>brain freeze</u>", ["roof of mouth", "blood vessels", "warm it up"]),
    "Ate ice cream too fast and got a sharp headache? 🍦\n\nBrain freeze happens when something very cold touches the roof of your mouth. Blood vessels there rapidly narrow and then widen, and nerves send the signal — but your brain reads it as pain in your forehead. It usually passes in under a minute. Pressing your tongue to the roof of your mouth helps warm it up.",
    "#brainfreeze #icecream #humanbody #science #funfacts",
    S("🍦", "One big bite of ice cream, and a sharp pain hits your forehead. What's going on?",
      B(0, 1, EMO("🍦", 60, 220), H("*brain freeze*", 400, 160, at=.6))),
    S("🥶", "It starts when something very cold touches the roof of your mouth.",
      B(0, 1, EMO("🥶", 40, 200), H("cold on the *roof* of your mouth", 330, 110, at=.4))),
    S("🩸", "Blood vessels there rapidly narrow, then widen again. Nerves send a signal about the sudden change.",
      B(0, 1, FLOW([("🧊", "sudden cold"), ("🩸", "vessels change"), ("📡", "nerves signal")], 60, step=.6), H("a *sudden* change", 520, 140, at=2.0))),
    S("🤕", "But your brain reads that signal as pain in your forehead. That's called referred pain.",
      B(0, 1, VS(("happens in", "*mouth*", "", "g"), ("feels like", "^forehead^", "", "a"), 60, size=115))),
    S("👅", "It usually passes in under a minute. Press your tongue to the roof of your mouth to warm it up faster.",
      B(0, 1, CHK(["Eat cold things slowly", "Tongue to roof of mouth", "Passes in seconds"], 80, step=1.0))),
))

# 21
T.append(topic(
    "why-we-have-eyebrows", "Why do humans have eyebrows?",
    ("🤨", "Why do we even", "have eyebrows?", "g", "What <u>eyebrows</u> are for", ["sweat", "rain", "expressions"]),
    "Why do we have eyebrows when we lost most of our body hair? 🤨\n\nTheir arched shape and the direction the hairs grow help channel sweat and rain to the sides of your face, away from your eyes. And they're powerful for communication — raising, lowering or furrowing your eyebrows signals surprise, anger, worry and more, which helps people read your emotions.",
    "#eyebrows #humanbody #evolution #science #funfacts",
    S("🤨", "Humans lost most of their body hair. So why did we keep eyebrows?",
      B(0, 1, EMO("🤨", 60, 220), H("why *keep* them?", 400, 150, at=.6))),
    S("💧", "Job one: protection. Their arched shape, and the direction the hairs grow, channel sweat and rain to the sides.",
      B(0, 1, FLOW([("💧", "sweat / rain"), ("🤨", "eyebrow arch"), ("↔️", "to the sides")], 60, step=.6), H("a tiny *gutter*", 520, 150, at=2.0))),
    S("👀", "That keeps salty sweat and water out of your eyes, so you can keep seeing clearly.",
      B(0, 1, EMO("👀", 40, 200), H("*clear* vision", 330, 160, at=.4))),
    S("🎭", "Job two: communication. Raising, lowering, or furrowing them signals surprise, anger, worry and more.",
      B(0, 1, TILES([("😮", "surprise"), ("😠", "anger"), ("😟", "worry")], 60, step=.4), H("emotion *signals*", 440, 140, at=1.4))),
    S("🤝", "That helps people read your feelings at a glance. Small hair, big job.",
      B(0, 1, CHK(["Channel sweat & rain", "Protect your eyes", "Show emotions"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
