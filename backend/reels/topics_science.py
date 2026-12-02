"""Learn AI Daily — Everyday Science: 21 hand-written reels, dark theme.

Simple explanations of everyday science questions. Standard textbook physics, chemistry and biology.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · EVERYDAY SCIENCE", end_tag="SCIENCE, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one science answer every day.")
CTA_TAGS = "#learnai #science #sciencefacts"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "why-the-sky-is-blue", "Why the sky is blue",
    ("🌤️", "Why is the", "sky blue?", "g", "<u>Rayleigh scattering</u>", ["sunlight = colours", "blue scatters", "everywhere"]),
    "Sunlight looks white, but it contains all the colours of the rainbow. 🌤️\n\nWhen sunlight enters the atmosphere, it hits tiny gas molecules. Shorter wavelengths — blue and violet — get scattered in all directions much more than red. So blue light comes at you from every part of the sky. (Violet scatters even more, but sunlight has less of it, some is absorbed high up, and our eyes are more sensitive to blue.) This is called Rayleigh scattering.",
    "#science #sky #physics #light #sciencefacts",
    S("🌤️", "Sunlight is white. Air is clear. So why is the sky blue?",
      B(0, 1, EMO("🌤️", 60, 220), H("why *blue*?", 400, 170, at=.6))),
    S("🌈", "Sunlight actually contains all the colours of the rainbow, mixed together.",
      B(0, 1, TOKS(["red", "orange", "yellow", "green", "blue", "violet"], 60, step=.3), H("all *colours*", 380, 160, at=2.0))),
    S("💨", "When it hits tiny gas molecules in the air, blue light gets scattered in all directions, much more than red.",
      B(0, 1, VS(("red light", "*passes through*", "less scattered", "g"), ("blue light", "*scatters*", "everywhere", "g"), 60, size=115))),
    S("👀", "So blue light reaches your eyes from every part of the sky.",
      B(0, 1, SCATTER("🔵", [[180, 100], [480, 60], [800, 120], [320, 280], [660, 300]], 40, size=80), H("blue from *everywhere*", 460, 130, at=1.0))),
    S("🔬", "Violet scatters even more, but sunlight has less of it, and our eyes are more sensitive to blue. It's called Rayleigh scattering.",
      B(0, 1, CHK(["Sunlight has all colours", "Blue scatters most", "Rayleigh scattering"], 80, step=1.0))),
))

# 2
T.append(topic(
    "why-sunsets-are-red", "Why sunsets are orange and red",
    ("🌅", "Why are sunsets", "orange?", "g", "Sunset <u>colours</u> explained", ["longer path", "blue scattered away", "red remains"]),
    "If the sky is blue, why are sunsets orange and red? 🌅\n\nAt sunset, sunlight travels through much more atmosphere to reach you, because it comes in at a low angle. Along that long path, most of the blue light gets scattered away before it reaches your eyes. What's left is mostly orange and red light. Dust, smoke and pollution can make sunsets even more vivid.",
    "#sunset #science #physics #sky #sciencefacts",
    S("🌅", "If blue light fills the sky all day, why does the sky turn orange and red at sunset?",
      B(0, 1, EMO("🌅", 60, 220), H("why *orange*?", 400, 160, at=.6))),
    S("📐", "At sunset, sunlight comes in at a low angle. So it travels through much more air to reach you.",
      B(0, 1, VS(("noon", "*short path*", "through air", "g"), ("sunset", "*long path*", "through air", "a"), 60, size=125))),
    S("🔵", "Along that long path, most of the blue light gets scattered away, before it reaches your eyes.",
      B(0, 1, FLOW([("☀️", "sunlight"), ("💨", "blue scattered away"), ("🟠", "red-orange left")], 60, step=.6), H("blue *removed*", 520, 150, at=2.0))),
    S("🔴", "What's left is mostly orange and red.",
      B(0, 1, EMO("🔴", 40, 200), H("*red* remains", 330, 160, at=.4))),
    S("🌫️", "Dust, smoke and pollution can make sunsets even more vivid.",
      B(0, 1, CHK(["Longer path at sunset", "Blue scattered away", "Red & orange remain"], 80, step=1.0))),
))

# 3
T.append(topic(
    "why-ice-floats", "Why ice floats, when most solids sink",
    ("🧊", "Why does", "ice float?", "g", "Water's <u>weird</u> trick", ["expands when frozen", "less dense", "saves fish"]),
    "Most substances get denser when they freeze — but water expands. 🧊\n\nWhen water freezes, its molecules lock into a hexagonal structure held by hydrogen bonds, with more space between them. That makes ice about 9% less dense than liquid water, so it floats. This matters for life: lakes freeze from the top down, and the ice layer insulates the water below, helping fish survive winter.",
    "#ice #water #science #chemistry #sciencefacts",
    S("🧊", "Solid metal sinks in molten metal. But solid ice floats on water. Why is water so weird?",
      B(0, 1, EMO("🧊", 60, 220), H("water is *weird*", 400, 150, at=.6))),
    S("🔗", "When water freezes, its molecules lock into an open, hexagonal pattern, held by hydrogen bonds.",
      B(0, 1, DOTS(8, 5, 60, at=.2), H("an *open* structure", 420, 140, at=1.0))),
    S("📦", "More space between molecules means ice is about nine percent less dense than liquid water.",
      B(0, 1, VS(("liquid water", "*denser*", "", "g"), ("ice", "*~9% lighter*", "floats", "g"), 60, size=125))),
    S("🐟", "So lakes freeze from the top down. The ice layer insulates the water below.",
      B(0, 1, FLOW([("🧊", "ice on top"), ("🌡️", "insulates"), ("🐟", "fish survive")], 60, step=.6), H("ice *protects*", 520, 160, at=2.0))),
    S("✅", "A strange property of water, that helps life survive winter.",
      B(0, 1, CHK(["Water expands when frozen", "Ice is less dense", "Lakes freeze top-down"], 80, step=1.0))),
))

# 4
T.append(topic(
    "count-seconds-to-lightning", "How far away was that lightning?",
    ("⚡", "Count the seconds", "after lightning", "g", "Light vs <u>sound</u>", ["light: instant", "sound: ~1 km/3 s", "count & divide"]),
    "You see lightning before you hear thunder because light is much faster than sound. ⚡\n\nLight reaches you almost instantly. Sound travels about 343 metres per second in air — roughly 1 km every 3 seconds. So count the seconds between the flash and the thunder, then divide by 3 to estimate the distance in kilometres. If you hear thunder at all, you're close enough to be struck — go indoors.",
    "#lightning #thunder #science #physics #monsoon",
    S("⚡", "Flash. Then a few seconds later, boom. You can use that gap to measure how far away the lightning was.",
      B(0, 1, EMO("⚡", 60, 220), H("flash, then *boom*", 400, 150, at=.6))),
    S("💡", "Light reaches you almost instantly. Sound is much slower.",
      B(0, 1, VS(("light", "*instant*", "~300,000 km/s", "g"), ("sound", "^slow^", "~343 m/s", "a"), 60, size=150))),
    S("🔢", "Sound travels roughly one kilometre every three seconds.",
      B(0, 1, H("*3 seconds ≈ 1 km*", 60, 150), LAB("speed of sound in air", 300, at=.6))),
    S("⏱️", "So count the seconds between the flash and the thunder. Divide by three. That's the distance in kilometres.",
      B(0, 1, TOKS(["⚡ flash", "1", "2", "3", "4", "5", "6", "🔊 boom"], 60, step=.25), H("6 s ÷ 3 = *2 km*", 380, 150, at=2.4))),
    S("🏠", "And if you can hear thunder at all, you're close enough to be struck. Go indoors.",
      B(0, 1, CHK(["Light is instant", "Sound ~1 km per 3 s", "Hear thunder? Go inside"], 80, step=1.0))),
))

# 5
T.append(topic(
    "how-rainbows-form", "How a rainbow is made",
    ("🌈", "How is a", "rainbow made?", "g", "<u>Rainbows</u> explained", ["refraction", "reflection", "sun behind you"]),
    "A rainbow is sunlight split into colours by raindrops. 🌈\n\nWhen sunlight enters a raindrop, it bends (refracts), reflects off the back of the drop, and bends again on the way out. Each colour bends by a slightly different amount, so the colours spread apart. You see a rainbow when the sun is behind you and rain is in front of you. Every person sees their own rainbow, made by different raindrops.",
    "#rainbow #science #light #physics #monsoon",
    S("🌈", "A rainbow is sunlight, split apart by millions of raindrops.",
      B(0, 1, EMO("🌈", 60, 220), H("split *sunlight*", 400, 150, at=.6))),
    S("💧", "Sunlight enters a raindrop, and bends. That's called refraction.",
      B(0, 1, FLOW([("☀️", "enters & bends"), ("↩️", "reflects inside"), ("🌈", "bends out")], 60, step=.6), H("inside a *raindrop*", 520, 140, at=2.0))),
    S("🎨", "Each colour bends by a slightly different amount. So the colours spread apart.",
      B(0, 1, TOKS(["red", "orange", "yellow", "green", "blue", "violet"], 60, step=.3), H("colours *separate*", 380, 150, at=2.0))),
    S("🧍", "You see one when the sun is behind you, and rain is in front of you.",
      B(0, 1, VS(("behind you", "*☀️ sun*", "", "g"), ("in front", "*🌧️ rain*", "", "g"), 60, size=140))),
    S("👀", "Fun fact: everyone sees their own rainbow, made by different raindrops.",
      B(0, 1, CHK(["Refraction", "Reflection", "Sun behind, rain ahead"], 80, step=1.0))),
))

# 6
T.append(topic(
    "why-the-sea-is-salty", "Why the sea is salty but rivers aren't",
    ("🌊", "Why is the sea", "salty?", "g", "Where <u>sea salt</u> comes from", ["rocks", "rivers", "evaporation"]),
    "Rivers carry tiny amounts of dissolved minerals from rocks to the sea. 🌊\n\nRain is slightly acidic, so it slowly breaks down rocks, releasing minerals like sodium and chloride. Rivers carry these into the ocean. Then the sun evaporates seawater — the water leaves, but the salt stays behind. Over millions of years, salt built up. Undersea volcanic vents add minerals too. On average, seawater is about 3.5% salt.",
    "#ocean #science #geography #chemistry #sciencefacts",
    S("🌊", "Rivers flow into the sea, and rivers aren't salty. So why is the sea salty?",
      B(0, 1, EMO("🌊", 60, 220), H("why so *salty*?", 400, 150, at=.6))),
    S("🪨", "Rain is slightly acidic. It slowly breaks down rocks, releasing minerals like sodium and chloride.",
      B(0, 1, EMO("🪨", 40, 200), H("rain *dissolves* rocks", 330, 140, at=.4))),
    S("🏞️", "Rivers carry tiny amounts of these minerals into the ocean.",
      B(0, 1, FLOW([("🌧️", "rain"), ("🪨", "rocks"), ("🌊", "rivers → sea")], 60, step=.6), H("a slow *delivery*", 520, 150, at=2.0))),
    S("☀️", "The sun evaporates seawater. The water leaves, but the salt stays behind.",
      B(0, 1, VS(("evaporates", "*water*", "", "g"), ("stays", "*salt*", "", "g"), 60, size=170))),
    S("⏳", "Over millions of years, salt built up. Seawater is about three point five percent salt.",
      B(0, 1, CHK(["Minerals from rocks", "Rivers deliver", "Evaporation concentrates"], 80, step=1.0))),
))

# 7
T.append(topic(
    "why-leaves-change-colour", "Why leaves turn yellow and red",
    ("🍂", "Why do leaves", "change colour?", "g", "Leaf <u>colours</u> explained", ["chlorophyll fades", "hidden yellows", "new reds"]),
    "Leaves look green because of chlorophyll, which plants use to make food from sunlight. 🍂\n\nIn autumn (or dry seasons), as days shorten, many trees stop making chlorophyll and it breaks down. That reveals yellow and orange pigments (carotenoids) that were there all along. Some trees also make new red and purple pigments (anthocyanins). Then the tree seals off the leaf, and it falls.",
    "#leaves #autumn #nature #science #biology",
    S("🍂", "Leaves don't turn yellow. The yellow was hiding there all along.",
      B(0, 1, EMO("🍂", 60, 220), H("hidden *colours*", 400, 150, at=.6))),
    S("🌿", "Leaves are green because of chlorophyll, which plants use to make food from sunlight.",
      B(0, 1, H("*chlorophyll*", 60, 200), LAB("the green pigment", 320, at=.6))),
    S("📉", "As days shorten, many trees stop making chlorophyll. The green fades away.",
      B(0, 1, BARS([("Summer", 100, "g"), ("Autumn", 30, "a")], 60, show=False), H("green *fades*", 380, 160, at=1.0))),
    S("🟡", "That reveals yellow and orange pigments, that were there all along. Some trees also make new reds.",
      B(0, 1, VS(("revealed", "*yellows*", "carotenoids", "g"), ("newly made", "*reds*", "anthocyanins", "g"), 60, size=140))),
    S("🍁", "Then the tree seals off the leaf, and it falls.",
      B(0, 1, CHK(["Chlorophyll breaks down", "Yellows revealed", "Some reds made new"], 80, step=1.0))),
))

# 8
T.append(topic(
    "why-static-shocks-happen", "Why you get a shock touching a door handle",
    ("⚡", "Zapped by", "a door handle?", "g", "<u>Static electricity</u>", ["rubbing", "charge builds", "dry air"]),
    "That little zap from a door handle or car door is static electricity. ⚡\n\nWhen two materials rub together — like shoes on a carpet, or clothes against a seat — electrons can transfer from one to the other, building up charge on your body. When you touch a metal object, the charge suddenly jumps across, and you feel a spark. It happens more in dry weather, because moist air helps charge leak away.",
    "#static #physics #science #winter #sciencefacts",
    S("⚡", "You touch a door handle, and zap. Where did that electricity come from?",
      B(0, 1, EMO("⚡", 60, 220), H("*zap*!", 400, 200, at=.6))),
    S("👟", "When materials rub together, like shoes on carpet, electrons can move from one to the other.",
      B(0, 1, FLOW([("👟", "rubbing"), ("➖", "electrons move"), ("🧍", "you're charged")], 60, step=.6), H("charge *builds up*", 520, 140, at=2.0))),
    S("🚪", "When you touch metal, the charge suddenly jumps across. That's the spark you feel.",
      B(0, 1, EMO("🚪", 40, 200), H("charge *jumps*", 330, 160, at=.4))),
    S("🏜️", "It happens more in dry weather. Moist air helps charge leak away gradually.",
      B(0, 1, VS(("humid air", "*fewer shocks*", "", "g"), ("dry air", "^more shocks^", "", "a"), 60, size=125))),
    S("✅", "Tip: touch metal with a key or coin first. The spark jumps to that instead.",
      B(0, 1, CHK(["Rubbing moves electrons", "Charge builds on you", "Dry air = more zaps"], 80, step=1.0))),
))

# 9
T.append(topic(
    "water-boils-lower-in-mountains", "Why water boils at a lower temperature in the mountains",
    ("⛰️", "Water boils", "below 100°C here", "g", "Boiling point & <u>altitude</u>", ["less pressure", "lower boiling", "slower cooking"]),
    "Water boils at 100°C at sea level — but at lower temperatures up in the mountains. ⛰️\n\nBoiling happens when water's vapour pressure matches the air pressure pushing down on it. High up, air pressure is lower, so water boils at a lower temperature — around 90°C at about 3,000 m. Food cooks more slowly in that cooler boiling water, which is one reason pressure cookers are so useful in hill areas.",
    "#science #physics #mountains #cooking #himalayas",
    S("⛰️", "In the mountains, water boils before it reaches one hundred degrees. And food takes longer to cook.",
      B(0, 1, EMO("⛰️", 60, 220), H("boils *below* 100°C", 400, 140, at=.6))),
    S("🌡️", "Water boils when its vapour pressure matches the air pressure pushing down on it.",
      B(0, 1, EMO("🌡️", 40, 200), H("a pressure *balance*", 330, 140, at=.4))),
    S("🏔️", "High up, there's less air pressure. So water boils at a lower temperature.",
      B(0, 1, VS(("sea level", "*100°C*", "", "g"), ("~3,000 m", "*~90°C*", "", "a"), 60, size=160))),
    S("🍲", "Cooler boiling water cooks food more slowly.",
      B(0, 1, EMO("🍲", 40, 200), H("*slower* cooking", 330, 150, at=.4))),
    S("✅", "That's one reason pressure cookers are so useful in hill areas.",
      B(0, 1, CHK(["Less air pressure", "Lower boiling point", "Pressure cookers help"], 80, step=1.0))),
))

# 10
T.append(topic(
    "how-magnets-work", "What actually makes a magnet magnetic",
    ("🧲", "What makes", "a magnet work?", "g", "<u>Magnetism</u> explained", ["electron spin", "domains line up", "N & S"]),
    "Magnetism starts with electrons. 🧲\n\nEach electron acts like a tiny magnet because of a property called spin. In most materials, these tiny magnets point in random directions and cancel out. In materials like iron, groups of atoms form regions called domains where they line up. When most domains point the same way, the whole object becomes a magnet, with a north and south pole.",
    "#magnet #physics #science #sciencefacts #electrons",
    S("🧲", "Why do some things stick to magnets and others don't? It comes down to electrons.",
      B(0, 1, EMO("🧲", 60, 220), H("it's the *electrons*", 400, 140, at=.6))),
    S("🌀", "Each electron acts like a tiny magnet, because of a property called spin.",
      B(0, 1, EMO("🌀", 40, 200), H("tiny *magnets*", 330, 160, at=.4))),
    S("🔀", "In most materials, these tiny magnets point in random directions, and cancel out.",
      B(0, 1, VS(("most materials", "^random^", "cancel out", "a"), ("iron magnet", "*aligned*", "add up", "g"), 60, size=140))),
    S("🧱", "In iron, atoms form regions called domains, where they line up. When most domains point the same way, it becomes a magnet.",
      B(0, 1, TOKS(["→", "→", "→", "→", "→", "→"], 60, step=.25), H("domains *line up*", 380, 150, at=1.6))),
    S("✅", "And every magnet has a north and a south pole.",
      B(0, 1, CHK(["Electron spin", "Aligned domains", "North & south poles"], 80, step=1.0))),
))

# 11
T.append(topic(
    "why-glass-is-transparent", "Why glass is see-through",
    ("🪟", "Why is glass", "see-through?", "g", "Why <u>glass</u> is transparent", ["electrons", "visible light passes", "UV blocked"]),
    "Glass is transparent because visible light passes through it without being absorbed. 🪟\n\nLight is absorbed when its energy matches what an atom's electrons need to jump to a higher energy level. In glass, the electrons need more energy than visible light carries — so visible light passes straight through. Ultraviolet light has more energy, so ordinary window glass absorbs much of the UV-B. Glass also has no grain boundaries to scatter light, unlike most solids.",
    "#glass #physics #light #science #sciencefacts",
    S("🪟", "Glass is a solid, just like wood or stone. So why can we see straight through it?",
      B(0, 1, EMO("🪟", 60, 220), H("a *see-through* solid", 400, 140, at=.6))),
    S("⚡", "Light gets absorbed when its energy matches the jump an atom's electrons can make.",
      B(0, 1, EMO("⚡", 40, 200), H("energy must *match*", 330, 140, at=.4))),
    S("🌈", "In glass, the electrons need more energy than visible light carries. So visible light passes through.",
      B(0, 1, VS(("visible light", "*passes*", "not enough energy", "g"), ("UV light", "^absorbed^", "much of it", "a"), 60, size=130))),
    S("🧱", "Glass also has no tiny crystal grains to scatter light, unlike most solids.",
      B(0, 1, EMO("🧱", 40, 200), H("*no* grains to scatter", 330, 130, at=.4))),
    S("✅", "That's why windows let light in, but block much of the UV B.",
      B(0, 1, CHK(["Energy mismatch", "Light passes through", "No scattering grains"], 80, step=1.0))),
))

# 12
T.append(topic(
    "what-is-absolute-zero", "The coldest temperature possible",
    ("🥶", "The coldest", "temperature possible", "g", "<u>Absolute zero</u>", ["-273.15 °C", "0 Kelvin", "can't reach it"]),
    "There's a limit to how cold anything can get: absolute zero, −273.15 °C, or 0 Kelvin. 🥶\n\nTemperature is really a measure of how much particles move and vibrate. At absolute zero, they'd have the minimum possible energy. It can't actually be reached, but scientists have cooled atoms to within a tiny fraction of a degree above it. Space between galaxies is about 2.7 K — just above absolute zero.",
    "#physics #science #temperature #space #sciencefacts",
    S("🥶", "There's no limit to how hot things can get. But there is a limit to how cold.",
      B(0, 1, EMO("🥶", 60, 220), H("the *coldest* possible", 400, 140, at=.6))),
    S("🌡️", "It's called absolute zero. Minus two hundred seventy three point one five degrees Celsius.",
      B(0, 1, H("*−273.15 °C*", 60, 180), LAB("= 0 kelvin", 300, at=.6))),
    S("💃", "Temperature is really how much particles move and vibrate. At absolute zero, they'd have the minimum possible energy.",
      B(0, 1, VS(("hot", "*fast motion*", "", "g"), ("absolute zero", "*minimum*", "energy", "g"), 60, size=130))),
    S("🔬", "It can't actually be reached. But scientists have cooled atoms to a tiny fraction of a degree above it.",
      B(0, 1, EMO("🔬", 40, 200), H("*almost* there", 330, 160, at=.4))),
    S("🌌", "Deep space between galaxies is about two point seven kelvin. Just above absolute zero.",
      B(0, 1, CHK(["−273.15 °C = 0 K", "Particles at minimum", "Can't be reached"], 80, step=1.0))),
))

# 13
T.append(topic(
    "how-fast-is-light", "How fast is light, really?",
    ("💡", "Around Earth", "7 times a second", "g", "The <u>speed of light</u>", ["~300,000 km/s", "Moon: ~1.3 s", "Sun: ~8 min"]),
    "Light travels at about 300,000 km per second in a vacuum. 💡\n\nThat's fast enough to go around Earth about 7.5 times in one second. Light from the Moon takes about 1.3 seconds to reach us, and from the Sun about 8 minutes. Nothing with mass can reach this speed. It's also why there's a tiny delay in calls via satellites far above Earth.",
    "#light #physics #space #science #sciencefacts",
    S("💡", "Light could circle the Earth about seven and a half times, in one second.",
      B(0, 1, EMO("💡", 60, 220), H("*7.5×* around Earth", 400, 140, at=.6))),
    S("⚡", "In a vacuum, light travels at about three hundred thousand kilometres per second.",
      B(0, 1, NUM(0, 300000, 60, " km/s", label="speed of light, approx.", size=180, dur=1.2))),
    S("🌕", "Light from the Moon takes about one point three seconds to reach us.",
      B(0, 1, VS(("from the Moon", "*~1.3 s*", "", "g"), ("from the Sun", "*~8 min*", "", "g"), 60, size=150))),
    S("🚀", "Nothing with mass can reach this speed. It's the universe's speed limit.",
      B(0, 1, EMO("🚀", 40, 200), H("the cosmic *speed limit*", 330, 130, at=.4))),
    S("📡", "It's also why calls via satellites far above Earth have a tiny delay.",
      B(0, 1, CHK(["~300,000 km/s", "Moon 1.3 s, Sun 8 min", "Universal speed limit"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-the-moon-causes-tides", "How the Moon moves the oceans",
    ("🌊", "The Moon", "moves the ocean", "g", "How <u>tides</u> work", ["gravity", "two bulges", "~2 tides/day"]),
    "Ocean tides are mainly caused by the Moon's gravity. 🌊\n\nThe Moon pulls slightly harder on the side of Earth facing it than on the far side. This stretches the oceans into two bulges — one facing the Moon and one on the opposite side. As Earth rotates through these bulges, most coastlines get two high tides and two low tides roughly every day. The Sun adds a smaller effect: when Sun and Moon line up, tides are bigger.",
    "#tides #moon #ocean #science #physics",
    S("🌊", "Twice a day, the sea rises and falls along the coast. The Moon is doing that.",
      B(0, 1, EMO("🌕", 60, 220), H("the Moon *moves* oceans", 400, 130, at=.6))),
    S("🧲", "The Moon's gravity pulls a little harder on the side of Earth that faces it.",
      B(0, 1, EMO("🧲", 40, 200), H("*uneven* pull", 330, 160, at=.4))),
    S("🫧", "This stretches the oceans into two bulges. One facing the Moon, and one on the opposite side.",
      B(0, 1, VS(("facing Moon", "*bulge*", "high tide", "g"), ("opposite side", "*bulge*", "high tide", "g"), 60, size=150))),
    S("🔄", "As Earth spins through these bulges, most coasts get two high tides and two low tides, roughly each day.",
      B(0, 1, TOKS(["high", "low", "high", "low"], 60, step=.4), H("about *every day*", 380, 150, at=1.8))),
    S("☀️", "The Sun adds a smaller pull. When the Sun and Moon line up, tides are bigger.",
      B(0, 1, CHK(["Moon's gravity", "Two bulges", "Sun adds a bit"], 80, step=1.0))),
))

# 15
T.append(topic(
    "why-we-have-seasons", "Seasons aren't caused by distance from the Sun",
    ("🌍", "Seasons aren't about", "distance", "a", "The real cause of <u>seasons</u>", ["23.4° tilt", "direct sunlight", "longer days"]),
    "Many people think summer happens when Earth is closer to the Sun. It doesn't. 🌍\n\nEarth's axis is tilted by about 23.4°. For part of the year, your hemisphere leans toward the Sun: sunlight hits more directly and days are longer — summer. When it leans away, sunlight is more slanted and days are shorter — winter. In fact, Earth is closest to the Sun in early January, during northern winter.",
    "#seasons #earth #space #science #myths",
    S("🌍", "Summer isn't caused by Earth getting closer to the Sun. In fact, we're closest in January.",
      B(0, 1, H("closer = summer?", 60, 140), STAMP("myth", 700, 240, at=1.0))),
    S("📐", "The real reason is Earth's tilt. Its axis leans by about twenty three point four degrees.",
      B(0, 1, H("*23.4°*", 60, 240), LAB("earth's axial tilt", 340, at=.6))),
    S("☀️", "When your half leans toward the Sun, sunlight hits more directly, and days are longer. That's summer.",
      B(0, 1, VS(("leaning toward", "*summer*", "direct sun, long days", "g"), ("leaning away", "*winter*", "slanted sun, short days", "a"), 60, size=130))),
    S("🌍", "Earth is actually closest to the Sun in early January. During northern winter.",
      B(0, 1, EMO("🌍", 40, 200), H("closest in *January*", 330, 140, at=.4))),
    S("✅", "Tilt, not distance.",
      B(0, 1, CHK(["Axis tilted 23.4°", "Direct sunlight = summer", "Closest in January"], 80, step=1.0))),
))

# 16
T.append(topic(
    "how-vaccines-train-immunity", "How vaccines train your immune system",
    ("💉", "How vaccines", "train your body", "g", "<u>Vaccines</u> explained", ["safe preview", "antibodies", "memory cells"]),
    "Vaccines work like a training session for your immune system. 💉\n\nA vaccine shows your body a harmless version or piece of a germ (or instructions to make one), without causing the disease. Your immune system responds by making antibodies and, importantly, memory cells. If the real germ shows up later, those memory cells recognise it and respond much faster and stronger. Follow your doctor's and official health guidance for vaccine schedules.",
    "#vaccines #immunity #science #biology #health",
    S("💉", "A vaccine is like a training session for your immune system. Before the real fight.",
      B(0, 1, EMO("💉", 60, 220), H("immune *training*", 400, 150, at=.6))),
    S("🦠", "It shows your body a harmless version or piece of a germ. Without causing the disease.",
      B(0, 1, VS(("real germ", "^can harm^", "", "a"), ("vaccine", "*safe preview*", "", "g"), 60, size=140))),
    S("🛡️", "Your immune system responds by making antibodies, and memory cells.",
      B(0, 1, TILES([("🛡️", "antibodies"), ("🧠", "memory cells"), ("🎯", "recognition")], 60, step=.4), H("*learning*", 440, 170, at=1.4))),
    S("⚡", "If the real germ shows up later, memory cells recognise it, and respond faster and stronger.",
      B(0, 1, FLOW([("💉", "vaccine"), ("🧠", "memory"), ("⚡", "fast defence")], 60, step=.6), H("ready in *advance*", 520, 150, at=2.0))),
    S("✅", "Follow your doctor's and official health guidance for vaccine schedules.",
      B(0, 1, CHK(["Safe preview", "Antibodies + memory", "Faster response later"], 80, step=1.0))),
))

# 17
T.append(topic(
    "why-metal-feels-colder", "Why metal feels colder than wood at the same temperature",
    ("🥄", "Same temperature,", "different feel", "g", "<u>Thermal conductivity</u>", ["heat flow", "metal: fast", "wood: slow"]),
    "A metal spoon and a wooden spoon in the same room are the same temperature — but the metal feels colder. 🥄\n\nYour skin doesn't sense temperature directly; it senses how fast heat leaves your skin. Metal is a good conductor, so it pulls heat away from your hand quickly — it feels cold. Wood is a poor conductor, so heat leaves slowly — it feels warmer. That's also why a metal pot handle can burn you while a wooden one stays comfortable.",
    "#physics #science #heat #sciencefacts #kitchen",
    S("🥄", "A metal spoon and a wooden spoon, in the same room, are the same temperature. But metal feels colder.",
      B(0, 1, VS(("metal", "*feels cold*", "", "g"), ("wood", "*feels warm*", "", "g"), 60, size=140))),
    S("✋", "Your skin doesn't sense temperature directly. It senses how fast heat leaves your skin.",
      B(0, 1, EMO("✋", 40, 200), H("it feels *heat flow*", 330, 140, at=.4))),
    S("🔩", "Metal is a good conductor. It pulls heat away from your hand quickly. So it feels cold.",
      B(0, 1, FLOW([("✋", "warm hand"), ("🔩", "metal"), ("💨", "heat leaves fast")], 60, step=.6), H("*fast* heat loss", 520, 150, at=2.0))),
    S("🪵", "Wood is a poor conductor. Heat leaves slowly. So it feels warmer.",
      B(0, 1, BARS([("Metal", 95, "a"), ("Wood", 15, "g")], 60, show=False), H("heat *flow* speed", 380, 150, at=1.0))),
    S("🍳", "That's why metal pot handles get hot, and wooden ones stay comfortable.",
      B(0, 1, CHK(["Same temperature", "Metal conducts fast", "Wood conducts slowly"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-soap-removes-germs", "How soap actually removes germs",
    ("🧼", "How soap", "beats germs", "g", "The <u>science of soap</u>", ["two-ended molecules", "grabs oil", "breaks membranes"]),
    "Soap molecules have two ends: one loves water, the other loves oil and fat. 🧼\n\nThe oil-loving ends grab onto grease, dirt and the fatty outer layer of many germs. The water-loving ends face outward, so the whole bundle (called a micelle) washes away with water. Soap can also break apart the fatty membrane of some viruses and bacteria. Scrub for at least 20 seconds, covering all parts of your hands.",
    "#soap #handwashing #science #chemistry #health",
    S("🧼", "Water alone can't wash off grease. Add soap, and it slides right off. Here's why.",
      B(0, 1, EMO("🧼", 60, 220), H("the *soap* trick", 400, 160, at=.6))),
    S("🔀", "Each soap molecule has two ends. One loves water. The other loves oil and fat.",
      B(0, 1, VS(("head", "*loves water*", "", "g"), ("tail", "*loves oil*", "", "g"), 60, size=140))),
    S("🫧", "The oil loving ends grab grease, dirt, and germs. The water loving ends face outward.",
      B(0, 1, FLOW([("🫧", "grab grease"), ("⚪", "form a bubble"), ("🚿", "rinse away")], 60, step=.6), H("a *micelle*", 520, 170, at=2.0))),
    S("🦠", "Soap can also break apart the fatty outer layer of some viruses and bacteria.",
      B(0, 1, EMO("🦠", 40, 200), H("breaks *membranes*", 330, 150, at=.4))),
    S("⏱️", "So scrub for at least twenty seconds, covering every part of your hands.",
      B(0, 1, CHK(["Two-ended molecules", "Lifts grease & germs", "Scrub 20 seconds"], 80, step=1.0))),
))

# 19
T.append(topic(
    "how-much-dna-in-you", "There's about 2 metres of DNA in each of your cells",
    ("🧬", "2 metres of DNA", "in one cell", "g", "Your <u>DNA</u>, unpacked", ["~3 billion letters", "tightly coiled", "instructions"]),
    "Each of your cells (with a nucleus) contains about 2 metres of DNA. 🧬\n\nYour DNA holds roughly 3 billion base pairs — chemical \"letters\" (A, T, C, G) that encode instructions for building and running your body. To fit inside a tiny nucleus, it's wound tightly around proteins and coiled again and again. Humans share about 99.9% of their DNA sequence with each other.",
    "#dna #biology #science #genetics #sciencefacts",
    S("🧬", "Inside almost every cell of your body, there's about two metres of DNA. Coiled into a tiny space.",
      B(0, 1, NUM(0, 2, 60, " m", label="dna per cell, stretched out", size=260, dur=1.0))),
    S("🔤", "DNA is written in four chemical letters. A, T, C and G.",
      B(0, 1, TOKS(["A", "T", "C", "G"], 60, step=.4), H("*four* letters", 380, 160, at=1.8))),
    S("📚", "You have about three billion pairs of these letters. Instructions for building and running your body.",
      B(0, 1, H("*~3 billion*", 60, 200), LAB("base pairs", 320, at=.6))),
    S("🧶", "To fit inside a tiny nucleus, it's wound around proteins, and coiled again and again.",
      B(0, 1, FLOW([("🧬", "DNA strand"), ("🧶", "wound up"), ("📦", "tightly packed")], 60, step=.6), H("super *coiled*", 520, 160, at=2.0))),
    S("🤝", "And humans share about ninety nine point nine percent of their DNA sequence with each other.",
      B(0, 1, CHK(["~2 m per cell", "~3 billion pairs", "99.9% shared"], 80, step=1.0))),
))

# 20
T.append(topic(
    "why-bubbles-are-round", "Why bubbles are always round",
    ("🫧", "Why are bubbles", "always round?", "g", "<u>Surface tension</u>", ["least area", "even pressure", "spheres"]),
    "Blow a bubble through a square frame and it still comes out round. 🫧\n\nA bubble's soapy film is pulled tight by surface tension, which tries to make the surface area as small as possible. For a given amount of trapped air, a sphere has the smallest surface area of any shape. The air pressure inside pushes evenly in all directions, so the film settles into a sphere.",
    "#bubbles #physics #science #kids #sciencefacts",
    S("🫧", "Blow a bubble through a square wand, and it still comes out round. Why?",
      B(0, 1, EMO("🫧", 60, 220), H("always *round*", 400, 160, at=.6))),
    S("🫨", "The soapy film is pulled tight by surface tension. It tries to shrink its surface as much as possible.",
      B(0, 1, EMO("🫨", 40, 200), H("*surface tension*", 330, 150, at=.4))),
    S("⚪", "For a given amount of air, a sphere has the smallest surface area of any shape.",
      B(0, 1, VS(("cube", "^more surface^", "", "a"), ("sphere", "*least surface*", "", "g"), 60, size=125))),
    S("💨", "And the air inside pushes evenly in all directions.",
      B(0, 1, TOKS(["↑", "↗", "→", "↘", "↓", "↙", "←", "↖"], 60, step=.2), H("*even* pressure", 380, 150, at=1.8))),
    S("✅", "So the bubble settles into a perfect sphere.",
      B(0, 1, CHK(["Surface tension", "Smallest area = sphere", "Even pressure"], 80, step=1.0))),
))

# 21
T.append(topic(
    "why-you-see-your-breath-in-winter", "Why you can see your breath when it's cold",
    ("🌬️", "Why can you see", "your breath?", "g", "<u>Condensation</u> explained", ["warm moist air", "cools fast", "tiny droplets"]),
    "On a cold morning, your breath turns into a little cloud. 🌬️\n\nThe air you breathe out is warm and full of invisible water vapour. When it meets cold outside air, it cools quickly. Cold air can't hold as much water vapour, so some of it condenses into millions of tiny water droplets — a mini cloud you can see. It's the same reason clouds and fog form.",
    "#winter #science #physics #weather #sciencefacts",
    S("🌬️", "On a cold morning, your breath turns into a little cloud. Where does it come from?",
      B(0, 1, EMO("🌬️", 60, 220), H("a *breath* cloud", 400, 150, at=.6))),
    S("💧", "The air you breathe out is warm, and full of invisible water vapour.",
      B(0, 1, EMO("💧", 40, 200), H("invisible *vapour*", 330, 150, at=.4))),
    S("🥶", "When it meets cold air, it cools down quickly. And cold air can't hold as much water vapour.",
      B(0, 1, VS(("warm air", "*holds more*", "water vapour", "g"), ("cold air", "^holds less^", "water vapour", "a"), 60, size=125))),
    S("☁️", "So some of it condenses into millions of tiny water droplets. A mini cloud you can see.",
      B(0, 1, FLOW([("💨", "warm breath"), ("🥶", "cools fast"), ("☁️", "tiny droplets")], 60, step=.6), H("*condensation*", 520, 160, at=2.0))),
    S("🌫️", "It's the same reason clouds and fog form.",
      B(0, 1, CHK(["Warm, moist breath", "Cools quickly", "Condenses into droplets"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
