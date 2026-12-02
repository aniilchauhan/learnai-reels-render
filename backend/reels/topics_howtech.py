"""Learn AI Daily — How Tech Is Made: 21 hand-written reels in the dark "sand to chip" style.

Everyday hardware explained: how it's made and how it works. Well-documented facts only; illustrative bars use show=False.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · HOW TECH WORKS", end_tag="TECH, EXPLAINED",
              end_line="Follow Learn AI Daily for one tech secret every day.")
CTA_TAGS = "#learnai #howitworks #techexplained"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "how-euv-machines-print-chips", "The machine that prints every modern chip",
    ("🔬", "One company makes", "this machine", "g", "How <u>EUV lithography</u> prints chips", ["ASML", "13.5 nm light", "tin droplets"]),
    "Every cutting-edge chip in your phone was printed by a machine only one company in the world makes. 🔬\n\nASML's EUV machines use extreme ultraviolet light with a 13.5 nanometre wavelength. To make that light, a laser blasts tiny droplets of molten tin about 50,000 times a second, creating a plasma. Mirrors then project the chip pattern onto silicon wafers.\n\nEach machine costs hundreds of millions of dollars.",
    "#asml #euv #semiconductors #chips #lithography #tsmc",
    S("🔬", "Every cutting edge chip in your phone was printed by a machine that only one company in the world makes.",
      B(0, 1, EMO("🔬", 60, 220), H("only *one* company", 380, 140, at=.6), H("_ASML, Netherlands_", 560, 90, at=1.2))),
    S("💡", "To print tinier patterns, you need light with a tinier wavelength. EUV light is just thirteen point five nanometres.",
      B(0, 1, NUM(0, 13.5, 60, " nm", dec=1, label="EUV wavelength", size=220, dur=1.0), H("tiny light =|*tiny transistors*", 420, 130, at=1.4))),
    S("💥", "To make that light, a laser blasts tiny droplets of molten tin, about fifty thousand times every second.",
      B(0, 1, NUM(0, 50000, 60, "/sec", label="tin droplets hit", size=190, dur=1.2), H("laser *+* tin = plasma", 420, 130, at=1.6))),
    S("🪞", "The light is so easily absorbed that even air blocks it. So it travels in a vacuum, bouncing off ultra smooth mirrors.",
      B(0, 1, FLOW([("💥", "plasma"), ("🪞", "mirrors"), ("💿", "wafer")], 60, step=.6), H("in a *vacuum*", 520, 150, at=2.0))),
    S("🧩", "The mirrors project the chip's pattern onto a silicon wafer, layer after layer. Each machine costs hundreds of millions of dollars.",
      B(0, 1, EMO("💿", 40, 200), H("pattern, *layer by layer*", 330, 120, at=.4), H("_hundreds of millions $ per machine_", 520, 80, at=1.2))),
))

# 2
T.append(topic(
    "how-solar-panels-make-electricity", "How sunlight becomes electricity",
    ("☀️", "Sunlight in,", "electricity out", "g", "How <u>solar panels</u> work", ["silicon", "electrons", "inverter"]),
    "How does a flat panel turn sunlight into electricity? ☀️\n\nSolar cells are made of silicon with two layers treated differently. When light hits, it knocks electrons loose, and the boundary between the layers pushes them in one direction — that's a current. Panels make DC; an inverter turns it into the AC your home uses.\n\nMost home panels turn about a fifth of the sunlight into electricity.",
    "#solar #solarenergy #renewableenergy #physics #science #greenenergy",
    S("☀️", "A flat panel on a roof, no moving parts, and it makes electricity from sunlight. How?",
      B(0, 1, EMO("☀️", 60, 220), H("*no* moving parts", 400, 140, at=.6))),
    S("🧱", "Each solar cell is a thin slice of silicon, made of two layers treated differently. Where they meet is the magic.",
      B(0, 1, VS(("top layer", "*n-type*", "extra electrons", "g"), ("bottom layer", "^p-type^", "missing electrons", "a"), 60, size=140))),
    S("⚡", "When sunlight hits, it knocks electrons loose. The boundary between the layers pushes them one way. That flow is a current.",
      B(0, 1, FLOW([("☀️", "light"), ("⚛️", "electron freed"), ("⚡", "current")], 60, step=.6), H("electrons *flow*", 520, 150, at=2.0))),
    S("🔌", "Panels make direct current. An inverter converts it into the alternating current your home uses.",
      B(0, 1, FLOW([("🔆", "panel DC"), ("🔁", "inverter"), ("🏠", "home AC")], 60, step=.6), H("DC *→* AC", 520, 160, at=2.0))),
    S("📊", "Most home panels turn about a fifth of the sunlight into electricity. The rest becomes heat or reflects away.",
      B(0, 1, NUM(0, 20, 60, "%", label="typical panel efficiency", size=240, dur=1.0), H("about *one fifth*", 420, 140, at=1.4))),
))

# 3
T.append(topic(
    "how-lithium-ion-batteries-work", "What actually happens inside your phone battery",
    ("🔋", "Charging your phone", "moves tiny ions", "g", "Inside a <u>lithium-ion</u> battery", ["anode", "cathode", "ions"]),
    "What actually happens when you charge your phone? 🔋\n\nA lithium-ion battery has two sides: a graphite anode and a metal-oxide cathode, with an electrolyte between them. Charging pushes lithium ions to the graphite side. When you use the phone, they travel back, and electrons flow through your phone's circuits to power it.\n\nOver hundreds of cycles, the materials slowly wear, so capacity drops.",
    "#battery #lithiumion #smartphone #science #techexplained #ev",
    S("🔋", "You plug in your phone. Inside the battery, billions of tiny particles start moving. Here's what's happening.",
      B(0, 1, EMO("🔋", 60, 220), H("what *charging* really is", 400, 120, at=.6))),
    S("⚖️", "A lithium ion battery has two sides. Graphite on one side, a metal oxide on the other, with a liquid between them.",
      B(0, 1, VS(("anode", "*graphite*", "", "g"), ("cathode", "^metal oxide^", "", "a"), 60, size=130), H("_electrolyte in between_", 600, 80, at=1.6))),
    S("🔌", "Charging pushes lithium ions across, into the graphite side. The battery is now full of stored energy.",
      B(0, 1, FLOW([("⚡", "charger"), ("➡️", "ions move"), ("🔋", "graphite full")], 60, step=.6), H("ions *pack in*", 520, 150, at=2.0))),
    S("📱", "When you use your phone, the ions travel back. Electrons take the outside route, through your phone, and power it.",
      B(0, 1, FLOW([("🔋", "ions return"), ("⚛️", "electrons"), ("📱", "phone runs")], 60, step=.6), H("electrons do the *work*", 520, 120, at=2.0))),
    S("📉", "Every cycle wears the materials a little. That's why after hundreds of charges, your battery holds less.",
      B(0, 1, LAB("battery capacity", 20), BARS([("New", 100, "g"), ("After a few years", 80, "a")], 100, show=False), H("slow *wear*", 420, 150, at=1.4))),
))

# 4
T.append(topic(
    "how-optical-fiber-carries-light", "How glass carries the internet",
    ("💡", "Your internet is", "flashing light", "g", "How <u>optical fiber</u> works", ["glass", "reflection", "light pulses"]),
    "Most of the internet travels as flashes of light inside glass. 💡\n\nAn optical fiber is a strand of ultra-pure glass about as thin as a human hair. Light bounces along inside it thanks to total internal reflection, so it can travel kilometres before needing a boost. Data is sent as extremely fast pulses of light.\n\nThat's how a fiber connection can be so fast.",
    "#fiber #opticalfiber #internet #broadband #physics #networking",
    S("💡", "Your internet probably reached you as flashes of light, travelling through glass.",
      B(0, 1, EMO("💡", 60, 220), H("data as *light*", 400, 150, at=.6))),
    S("🧵", "An optical fiber is a strand of ultra pure glass, about as thin as a human hair.",
      B(0, 1, EMO("🧵", 40, 200), H("glass, *hair-thin*", 330, 150, at=.4))),
    S("↘️", "Light bounces along inside the core, because at a shallow angle it reflects off the edge instead of escaping. That's total internal reflection.",
      B(0, 1, TOKS(["↘️", "↗️", "↘️", "↗️", "➡️"], 60, step=.3), H("*total internal*|reflection", 360, 130, at=1.6))),
    S("⚡", "Data is sent as extremely fast pulses of light. Light on, light off, billions of times every second.",
      B(0, 1, TERM(["1 0 1 1 0 0 1 0 1 1", "💡 ⚫ 💡 💡 ⚫ ⚫ 💡 ⚫ 💡 💡"], 60, title="light pulses"), H("*on* / off = 1 / 0", 460, 130, at=2.0))),
    S("🌍", "Because glass loses so little light, signals can travel many kilometres before they need a boost. That's why fiber is so fast and reliable.",
      B(0, 1, VS(("copper", "~📉~", "loses signal fast", "r"), ("fiber", "*🚀*", "goes far & fast", "g"), 60))),
))

# 5
T.append(topic(
    "how-microwave-ovens-heat-food", "How a microwave heats your food",
    ("🍲", "Microwaves make", "water molecules spin", "g", "How a <u>microwave oven</u> works", ["2.45 GHz", "water", "metal mesh"]),
    "How does a microwave heat food without a flame? 🍲\n\nA part called a magnetron makes microwaves at about 2.45 GHz. They make water molecules in the food rapidly flip back and forth, and that motion becomes heat. The metal mesh in the door has holes far smaller than the waves, so they stay inside while light gets out.\n\nThat's why you can watch your food without being cooked yourself.",
    "#microwave #kitchenscience #physics #science #howitworks #cooking",
    S("🍲", "No flame. No hot plate. Yet your food gets hot in two minutes. Here's how a microwave does it.",
      B(0, 1, EMO("🍲", 60, 220), H("*no flame*?", 400, 160, at=.6))),
    S("📡", "A part called a magnetron makes microwaves, at about two point four five gigahertz.",
      B(0, 1, NUM(0, 2.45, 60, " GHz", dec=2, label="microwave frequency", size=220, dur=1.0), H("from a *magnetron*", 420, 140, at=1.4))),
    S("💧", "These waves make water molecules in the food flip back and forth, billions of times a second. That motion becomes heat.",
      B(0, 1, SCATTER("💧", [[140, 40], [380, 120], [620, 30], [840, 140], [260, 250], [720, 260]], 40, size=80), H("spinning water =|*heat*", 420, 140, at=1.2))),
    S("🚪", "The metal mesh in the door has holes far smaller than the waves. So microwaves stay in, but light gets out.",
      B(0, 1, VS(("microwaves", "~blocked~", "too big for holes", "r"), ("light", "*passes*", "tiny waves", "g"), 60, size=130))),
    S("🔄", "Waves heat some spots more than others. That's why the plate spins, and why you should stir halfway.",
      B(0, 1, CHK(["Plate spins for even heat", "Stir halfway", "Let it rest a minute"], 80, step=1.0))),
))

# 6
T.append(topic(
    "how-phone-screens-make-colours", "How your screen makes millions of colours",
    ("🌈", "Your screen only has", "3 colours", "g", "How <u>pixels</u> make every colour", ["red", "green", "blue"]),
    "Your screen shows millions of colours using just three. 🌈\n\nEvery pixel is made of tiny red, green and blue subpixels. By changing how bright each one glows, they mix into any colour your eye sees. On OLED screens each subpixel makes its own light, so a black pixel can switch off completely; LCDs shine a backlight through filters.\n\nZoom in with a magnifier and you'll see the dots.",
    "#oled #display #pixels #smartphone #colours #techexplained",
    S("🌈", "Your screen shows millions of colours. But it only really has three.",
      B(0, 1, EMO("🌈", 60, 220), H("only *three* colours", 400, 140, at=.6))),
    S("🔴", "Every pixel is made of tiny red, green and blue subpixels, too small to see from normal distance.",
      B(0, 1, TILES([("🔴", "red"), ("🟢", "green"), ("🔵", "blue")], 60, step=.4), H("= *one pixel*", 440, 150, at=1.4))),
    S("🎨", "By changing how bright each one glows, they mix. Red plus green looks yellow. All three at full looks white.",
      B(0, 1, TOKS(["🔴+🟢 = 🟡", "🔴+🔵 = 🟣", "all = ⚪"], 60, step=.5), H("light *mixes*", 380, 160, at=1.8))),
    S("⚫", "On OLED screens, each subpixel makes its own light. So a black pixel can switch off completely.",
      B(0, 1, VS(("LCD", "^backlight^", "light behind filters", "a"), ("OLED", "*self-lit*", "true black", "g"), 60, size=150))),
    S("🔍", "Put a drop of water on your screen, or zoom in with a magnifier, and you'll see the tiny coloured dots.",
      B(0, 1, EMO("🔍", 40, 200), H("see the *dots* yourself", 330, 130, at=.4))),
))

# 7
T.append(topic(
    "how-camera-sensors-capture-colour", "How your phone camera sees colour",
    ("📷", "Your camera sensor", "is colour-blind", "a", "How <u>camera sensors</u> work", ["photosites", "Bayer filter", "demosaic"]),
    "Here's a surprise: your camera sensor can't see colour. 📷\n\nA sensor has millions of tiny light-catchers that only measure brightness. A mosaic of red, green and blue filters sits on top — half of them green, because our eyes are most sensitive to green. Software then fills in the missing colours for every pixel, a step called demosaicing.\n\nEvery photo you take is partly a smart guess.",
    "#camera #photography #smartphone #imagesensor #techexplained #science",
    S("📷", "Here's a surprise. The sensor in your phone camera can't actually see colour.",
      B(0, 1, EMO("📷", 60, 220), H("*colour-blind*?", 400, 150, at=.6))),
    S("🔲", "A sensor is a grid of millions of tiny light catchers. Each one only measures how bright the light is.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("only *brightness*", 360, 140, at=1.4))),
    S("🟩", "So a mosaic of red, green and blue filters sits on top. Half of them are green, because our eyes are most sensitive to green.",
      B(0, 1, LAB("filter mosaic", 20), BARS([("Green", 50, "g"), ("Red", 25, "r"), ("Blue", 25, "a")], 100), H("*half* are green", 480, 140, at=1.4))),
    S("🧮", "Each pixel only knows one colour. Software estimates the other two from its neighbours. This is called demosaicing.",
      B(0, 1, FLOW([("🔲", "raw mosaic"), ("🧮", "fill in colours"), ("🖼️", "full photo")], 60, step=.6), H("*demosaicing*", 520, 140, at=2.0))),
    S("🤖", "Then your phone adds noise reduction, sharpening and more. Every photo you take is partly a very smart guess.",
      B(0, 1, EMO("🤖", 40, 200), H("every photo is|a *smart guess*", 330, 140, at=.4))),
))

# 8
T.append(topic(
    "how-regenerative-braking-works", "How electric cars charge while braking",
    ("🚗", "This car charges", "when it slows down", "g", "How <u>regenerative braking</u> works", ["motor", "generator", "range"]),
    "Electric cars recharge a little every time they slow down. 🚗\n\nIn an EV, the electric motor can work in reverse. When you lift off the accelerator or brake, the wheels spin the motor, which then acts as a generator, turning motion back into electricity for the battery. Normal brakes just turn that energy into heat.\n\nThat's why EVs often get better range in city traffic.",
    "#ev #electriccar #regenerativebraking #tesla #tataev #engineering",
    S("🚗", "An electric car can recharge its battery, just by slowing down. Here's how.",
      B(0, 1, EMO("🚗", 60, 220), H("charges while *braking*", 400, 130, at=.6))),
    S("🔥", "Normal brakes squeeze pads against the wheels. All that moving energy just becomes heat, and is wasted.",
      B(0, 1, FLOW([("🚗", "motion"), ("🛑", "brake pads"), ("🔥", "wasted heat")], 60, step=.6), H("energy *wasted*", 520, 150, at=2.0))),
    S("🔁", "In an EV, the motor can work in reverse. When you slow down, the wheels spin the motor, and it becomes a generator.",
      B(0, 1, VS(("accelerating", "*motor*", "battery → wheels", "g"), ("slowing", "^generator^", "wheels → battery", "a"), 60, size=140))),
    S("🔋", "That turns the car's motion back into electricity, which flows back into the battery.",
      B(0, 1, FLOW([("🚗", "motion"), ("⚙️", "generator"), ("🔋", "battery")], 60, step=.6), H("motion *→* charge", 520, 150, at=2.0))),
    S("🏙️", "That's why EVs often get better range in stop and go city traffic, and why their brake pads last longer.",
      B(0, 1, CHK(["More range in city traffic", "Brake pads last longer", "One-pedal driving"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-3d-printers-work", "How a 3D printer builds objects",
    ("🖨️", "Printing objects,", "one layer at a time", "g", "How <u>3D printers</u> work", ["slicer", "filament", "layers"]),
    "How does a 3D printer turn a file into a real object? 🖨️\n\nThe most common home printers melt a plastic thread called filament and squeeze it out of a hot nozzle. Software called a slicer cuts the 3D model into hundreds of thin layers. The printer draws each layer, one on top of the other, until the object is complete.\n\nThat's why big prints can take many hours.",
    "#3dprinting #3dprinter #maker #engineering #techexplained #diy",
    S("🖨️", "A file goes in, and a real object comes out. Here's how a 3D printer actually builds things.",
      B(0, 1, EMO("🖨️", 60, 220), H("file *→* object", 400, 150, at=.6))),
    S("🔪", "First, software called a slicer cuts the 3D model into hundreds of thin horizontal layers.",
      B(0, 1, TOKS(["layer 1", "layer 2", "layer 3", "…", "layer 400"], 60, step=.3), H("the *slicer*", 360, 160, at=1.8))),
    S("🧵", "The most common home printers use a plastic thread called filament. A hot nozzle melts it, and squeezes it out like a tiny glue gun.",
      B(0, 1, FLOW([("🧵", "filament"), ("🔥", "hot nozzle"), ("〰️", "melted line")], 60, step=.6), H("a tiny *glue gun*", 520, 140, at=2.0))),
    S("🧱", "The printer draws one layer, moves up a fraction of a millimetre, and draws the next on top.",
      B(0, 1, EMO("🧱", 40, 200), H("*layer* on *layer*", 330, 150, at=.4))),
    S("⏳", "Hundreds of layers stack into a solid object. That's why big prints can take many hours.",
      B(0, 1, LAB("print time", 20), BARS([("Keychain", 10, "g"), ("Phone stand", 35, "a"), ("Helmet", 95, "r")], 100, show=False), H("bigger = *hours*", 520, 140, at=1.4))),
))

# 10
T.append(topic(
    "how-gorilla-glass-gets-strong", "How phone glass is made so tough",
    ("📱", "Phone glass gets", "a salt bath", "g", "How <u>toughened glass</u> is made", ["ion exchange", "potassium", "compression"]),
    "How is phone glass so much tougher than window glass? 📱\n\nMakers like Corning (Gorilla Glass) use chemical strengthening. The glass is dipped in a hot bath of molten potassium salt. Bigger potassium ions swap places with smaller sodium ions at the surface, squeezing it into a tough compressed layer that resists cracks.\n\nIt's tougher, not unbreakable — a case still helps.",
    "#gorillaglass #smartphone #materialscience #engineering #science #glass",
    S("📱", "Your phone screen survives drops that would shatter a window. The secret is a salt bath.",
      B(0, 1, EMO("📱", 60, 220), H("a *salt bath*?", 400, 150, at=.6))),
    S("🛁", "Makers like Corning use chemical strengthening. The glass is dipped in a hot bath of molten potassium salt.",
      B(0, 1, FLOW([("🪟", "glass"), ("🛁", "hot potassium salt"), ("💪", "tough glass")], 60, step=.6), H("*ion exchange*", 520, 140, at=2.0))),
    S("🔄", "Big potassium ions swap places with smaller sodium ions in the glass surface.",
      B(0, 1, VS(("out", "^Na^", "smaller sodium", "a"), ("in", "*K*", "bigger potassium", "g"), 60, size=200))),
    S("🗜️", "Cramming bigger ions in squeezes the surface into a compressed layer. A crack has to fight that squeeze to grow.",
      B(0, 1, EMO("🗜️", 40, 200), H("surface under|*compression*", 330, 140, at=.4))),
    S("🛡️", "That's why it's far tougher than window glass. Tougher, not unbreakable. A case still helps.",
      B(0, 1, CHK(["Resists scratches & cracks", "Still breaks on hard corners", "A case still helps"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-starlink-satellite-internet-works", "How Starlink beams internet from space",
    ("🛰️", "Internet from", "thousands of satellites", "g", "How <u>Starlink</u> works", ["low orbit", "phased array", "lasers"]),
    "How does Starlink deliver internet from space? 🛰️\n\nOld satellite internet used a few satellites about 36,000 km up, so signals took a long time to travel. Starlink uses thousands of satellites in low orbit around 550 km, so the delay is much shorter. The flat dish steers its beam electronically to track satellites as they race across the sky, and satellites can relay data with lasers.",
    "#starlink #spacex #satellite #internet #space #techexplained",
    S("🛰️", "Internet, beamed down from thousands of satellites racing overhead. Here's how Starlink works.",
      B(0, 1, SCATTER("🛰️", [[120, 60], [340, 20], [560, 90], [780, 30], [920, 120], [230, 200], [660, 220]], 40, size=70), H("*thousands* overhead", 380, 140, at=1.2))),
    S("🐢", "Old satellite internet used a few satellites about thirty six thousand kilometres up. Signals took ages to travel.",
      B(0, 1, NUM(0, 36000, 60, " km", label="old satellites' height", size=200, dur=1.0, color="a"), H("far = *slow replies*", 420, 140, at=1.4))),
    S("🚀", "Starlink flies much lower, around five hundred and fifty kilometres. So the round trip is much shorter.",
      B(0, 1, LAB("altitude", 20), BARS([("Starlink ~550 km", 3, "g"), ("Geostationary ~36,000 km", 100, "a")], 100, show=False), H("*lower* = faster replies", 480, 120, at=1.4))),
    S("📡", "Low satellites race across the sky. So the flat dish steers its beam electronically, with no moving parts, to track them.",
      B(0, 1, EMO("📡", 40, 200), H("dish *steers* the beam", 330, 130, at=.4), H("_phased array antenna_", 520, 80, at=1.0))),
    S("🔦", "Satellites can pass data between each other with lasers, then down to a ground station connected to the internet.",
      B(0, 1, FLOW([("📡", "your dish"), ("🛰️", "laser links"), ("🏢", "ground station")], 60, step=.6), H("relayed by *lasers*", 520, 140, at=2.0))),
))

# 12
T.append(topic(
    "how-speakers-make-sound", "How a speaker turns electricity into sound",
    ("🔊", "A magnet that", "pushes air", "g", "How <u>speakers</u> work", ["coil", "magnet", "cone"]),
    "How does a speaker turn an electric signal into music? 🔊\n\nInside is a coil of wire attached to a cone, sitting near a permanent magnet. The audio signal makes the coil an electromagnet that flips direction thousands of times a second, pushing and pulling the cone. The cone pushes air, creating pressure waves your ears hear as sound.\n\nBig cones move more air, which is why woofers are big.",
    "#speakers #audio #sound #physics #music #techexplained",
    S("🔊", "Your music is just electricity in a wire. So how does a speaker turn that into sound?",
      B(0, 1, EMO("🔊", 60, 220), H("electricity *→* sound", 400, 130, at=.6))),
    S("🧲", "Inside is a coil of wire, glued to a cone, sitting right next to a strong permanent magnet.",
      B(0, 1, TILES([("🌀", "coil"), ("📯", "cone"), ("🧲", "magnet")], 60, step=.4), H("three *simple* parts", 440, 140, at=1.4))),
    S("🔁", "The audio signal flows through the coil and makes it an electromagnet, flipping direction thousands of times a second.",
      B(0, 1, WAVE(60, "audio signal", amp=55), H("push, pull, *push*, pull", 360, 130, at=1.0))),
    S("🌊", "The cone moves with it, pushing the air. That creates pressure waves, and your ears hear them as sound.",
      B(0, 1, FLOW([("⚡", "signal"), ("📯", "cone moves"), ("👂", "air waves")], 60, step=.6), H("moving *air*", 520, 160, at=2.0))),
    S("🎶", "Deep bass needs lots of air moved slowly, so woofers are big. Treble needs fast, tiny moves, so tweeters are small.",
      B(0, 1, VS(("bass", "*woofer*", "big & slow", "g"), ("treble", "^tweeter^", "small & fast", "a"), 60, size=150))),
))

# 13
T.append(topic(
    "how-phones-vibrate", "What makes your phone vibrate",
    ("📳", "There's a tiny motor", "inside your phone", "g", "How <u>phone vibration</u> works", ["off-centre weight", "linear motor", "haptics"]),
    "What actually makes your phone buzz? 📳\n\nOlder and cheaper phones use a tiny motor spinning an off-centre weight — the wobble shakes the phone. Many newer phones use a linear motor that slides a small mass back and forth, which can start and stop much faster. That precision lets phones fake the feel of clicks and taps, called haptics.",
    "#haptics #smartphone #iphone #android #engineering #techexplained",
    S("📳", "Bzzz. Your phone vibrates. But what's actually moving inside it?",
      B(0, 1, EMO("📳", 60, 220), H("what's *moving*?", 400, 150, at=.6))),
    S("🌀", "Many phones use a tiny motor spinning an off centre weight. The wobble shakes the whole phone.",
      B(0, 1, EMO("🌀", 40, 200), H("an *off-centre* weight", 330, 130, at=.4), H("_like an unbalanced washing machine_", 520, 80, at=1.0))),
    S("↔️", "Many newer phones use a linear motor instead. A small mass slides back and forth, pushed by magnets.",
      B(0, 1, VS(("spinning motor", "^🌀^", "slow to start/stop", "a"), ("linear motor", "*↔️*", "instant & precise", "g"), 60))),
    S("👆", "Because it starts and stops so fast, it can fake the feel of a button click, or a tick as you scroll. That's called haptics.",
      B(0, 1, TOKS(["tap", "click", "tick", "thud"], 60, step=.4), H("fake clicks =|*haptics*", 360, 140, at=1.6))),
    S("🔋", "Vibration uses battery. If you're running low, turning off keyboard vibration saves a little power.",
      B(0, 1, CHK(["Turn off keyboard vibration", "Keep it for calls", "Saves a little battery"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-e-ink-screens-work", "How e-reader screens look like paper",
    ("📖", "A screen that", "uses no power to stay on", "g", "How <u>E Ink</u> works", ["microcapsules", "charged ink", "sunlight"]),
    "Why do e-reader screens look like paper and last weeks on one charge? 📖\n\nE Ink screens are filled with tiny capsules holding black and white particles with opposite electric charges. An electric field pulls black or white to the top to form each dot. Once the image is set, it stays without power — energy is used mainly when the page changes.\n\nAnd because it reflects light like paper, it's easy to read in sunlight.",
    "#eink #kindle #ereader #display #reading #techexplained",
    S("📖", "Why does a Kindle screen look like paper, and last weeks on one charge?",
      B(0, 1, EMO("📖", 60, 220), H("looks like *paper*", 400, 140, at=.6))),
    S("⚫", "E Ink screens are filled with millions of tiny capsules. Each holds black and white particles with opposite electric charges.",
      B(0, 1, TILES([("⚫", "black · negative"), ("⚪", "white · positive")], 60, step=.5, size=300), H("charged *ink*", 440, 150, at=1.4))),
    S("🧲", "An electric field pulls black or white particles to the top, forming each dot of text.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("pull up black *or* white", 360, 120, at=1.4))),
    S("🔋", "Once the page is drawn, it stays without power. Energy is used mainly when the page changes.",
      B(0, 1, VS(("phone screen", "~always on~", "constant power", "r"), ("E Ink", "*only on change*", "weeks of battery", "g"), 60, size=110))),
    S("☀️", "It reflects light, like real paper, instead of shining it at you. So it's easy to read even in bright sunlight.",
      B(0, 1, EMO("☀️", 40, 200), H("readable in *sunlight*", 330, 130, at=.4))),
))

# 15
T.append(topic(
    "how-barcodes-work", "How a barcode tells the shop what you bought",
    ("🏷️", "Those black lines", "are just numbers", "g", "How <u>barcodes</u> work", ["EAN-13", "890 = India", "check digit"]),
    "How does a beep at the counter know exactly what you bought? 🏷️\n\nA barcode is a number written in bars. The scanner shines light across it, and the pattern of dark and light widths turns into digits. The common EAN-13 code has 13 digits; codes starting with 890 come from GS1 India. The last digit is a check digit to catch scanning mistakes. The shop's system looks up that number to find the product and price.",
    "#barcode #retail #supplychain #shopping #techexplained #india",
    S("🏷️", "Beep. The shop instantly knows what you bought and its price. Those black lines are just a number.",
      B(0, 1, EMO("🏷️", 60, 220), H("lines = a *number*", 400, 140, at=.6))),
    S("🔦", "The scanner shines light across the bars. Dark bars reflect little, white gaps reflect a lot. The widths become digits.",
      B(0, 1, FLOW([("🔦", "light"), ("▮▯▮", "bar widths"), ("🔢", "digits")], 60, step=.6), H("*widths* = digits", 520, 140, at=2.0))),
    S("🇮🇳", "The common EAN thirteen code has thirteen digits. Codes starting with eight nine zero were issued by GS1 India.",
      B(0, 1, TOKS(["890", "12345", "67890", "1"], 60, step=.4), H("*890* = GS1 India", 360, 140, at=1.6))),
    S("✅", "The last digit is a check digit, calculated from the others. If a scan goes wrong, the maths won't match, and it beeps again.",
      B(0, 1, EMO("✅", 40, 200), H("the *check digit*", 330, 140, at=.4), H("_catches scanning mistakes_", 520, 80, at=1.0))),
    S("🗄️", "The barcode doesn't store the price. The shop's system looks up the number, and finds the product and price.",
      B(0, 1, FLOW([("🔢", "number"), ("🗄️", "shop database"), ("🧾", "name + price")], 60, step=.6), H("just a *lookup*", 520, 150, at=2.0))),
))

# 16
T.append(topic(
    "how-smartwatches-measure-heart-rate", "How your smartwatch measures your heartbeat",
    ("⌚", "Those green lights", "watch your blood", "g", "How <u>heart-rate sensors</u> work", ["green LEDs", "blood flow", "PPG"]),
    "Ever noticed the green lights under your smartwatch? ⌚\n\nThey're part of a sensor using photoplethysmography (PPG). Blood absorbs green light. With every heartbeat, more blood flows through your wrist and absorbs more light; between beats, less. A light sensor measures these tiny changes and counts them as your heart rate.\n\nGreat for trends, but not a medical device unless certified.",
    "#smartwatch #fitness #heartrate #wearables #health #techexplained",
    S("⌚", "Flip your smartwatch over. Those flashing green lights are watching your blood.",
      B(0, 1, EMO("⌚", 60, 220), H("the *green* lights", 400, 140, at=.6))),
    S("🟢", "Blood is red because it reflects red light, and absorbs green light. That's the trick.",
      B(0, 1, VS(("red light", "^reflected^", "why blood looks red", "a"), ("green light", "*absorbed*", "what the watch uses", "g"), 60, size=120))),
    S("💓", "With each heartbeat, more blood rushes through your wrist and absorbs more green light. Between beats, less.",
      B(0, 1, WAVE(60, "light absorbed", amp=60), H("one wave = *one beat*", 360, 130, at=1.0))),
    S("🔢", "A light sensor measures these tiny changes and counts the waves. That's your heart rate. It's called PPG.",
      B(0, 1, NUM(0, 72, 60, " bpm", label="heart rate", size=240, dur=1.0), H("counting *waves*", 420, 150, at=1.4))),
    S("⚠️", "Movement and a loose strap can confuse it. Great for trends, but not a medical device unless certified.",
      B(0, 1, CHK(["Wear it snug", "Stay still for readings", "See a doctor for concerns"], 80, step=1.0))),
))

# 17
T.append(topic(
    "how-airplane-wifi-works", "How WiFi works 35,000 feet in the air",
    ("✈️", "WiFi at", "35,000 feet?", "g", "How <u>in-flight WiFi</u> works", ["towers", "satellites", "antenna"]),
    "How do planes get WiFi at 35,000 feet? ✈️\n\nThere are two main ways. Air-to-ground systems use antennas under the plane talking to special towers on the ground — this works over land. Satellite systems use an antenna on top of the plane talking to satellites, so they also work over oceans. Inside the cabin, it's a normal WiFi network, shared by everyone on board.\n\nThat's why it can feel slow when the flight is full.",
    "#travel #airplane #wifi #aviation #internet #techexplained",
    S("✈️", "You're thirty five thousand feet above the ground, and somehow you're online. How does airplane WiFi work?",
      B(0, 1, EMO("✈️", 60, 220), H("online at *35,000 ft*", 400, 130, at=.6))),
    S("🗼", "Option one: antennas under the plane talk to special towers on the ground. Fine over land, useless over oceans.",
      B(0, 1, FLOW([("✈️", "plane"), ("📶", "antenna below"), ("🗼", "ground tower")], 60, step=.6), H("air-to-*ground*", 520, 150, at=2.0))),
    S("🛰️", "Option two: an antenna on top of the plane talks to satellites. That works even over the ocean.",
      B(0, 1, FLOW([("✈️", "plane"), ("📡", "antenna on top"), ("🛰️", "satellite")], 60, step=.6), H("works over *oceans*", 520, 140, at=2.0))),
    S("📶", "Inside the cabin, it's a normal WiFi network. Your phone connects to a router on the plane.",
      B(0, 1, EMO("📶", 40, 200), H("a *router* on board", 330, 140, at=.4))),
    S("🐌", "But that one link is shared by everyone on board. That's why it can feel slow on a full flight.",
      B(0, 1, LAB("speed per passenger", 20), BARS([("Few people online", 85, "g"), ("Full flight", 20, "r")], 100, show=False), H("one link, *shared*", 420, 140, at=1.4))),
))

# 18
T.append(topic(
    "how-electricity-reaches-your-home", "How electricity travels to your home",
    ("⚡", "Your electricity", "travels hundreds of km", "g", "How the <u>power grid</u> works", ["high voltage", "transformers", "230 V"]),
    "How does electricity get from a power plant to your switchboard? ⚡\n\nPower plants send electricity over long distances at very high voltage, because that wastes far less energy as heat. Transformers step the voltage up for the long trip, then substations and local transformers step it down. In India, it reaches your home at about 230 volts, 50 Hz.\n\nNever go near fallen power lines.",
    "#electricity #powergrid #energy #india #engineering #techexplained",
    S("⚡", "You flip a switch, and electricity that was made hundreds of kilometres away arrives instantly. Here's its journey.",
      B(0, 1, EMO("⚡", 60, 220), H("hundreds of *km*", 400, 150, at=.6))),
    S("🏭", "A power plant makes electricity. Then a transformer steps the voltage way up, to hundreds of thousands of volts.",
      B(0, 1, FLOW([("🏭", "power plant"), ("🔺", "step up"), ("🗼", "high voltage")], 60, step=.6), H("voltage goes *up*", 520, 140, at=2.0))),
    S("🔥", "Why? High voltage means lower current, and lower current wastes far less energy as heat in the wires.",
      B(0, 1, LAB("energy lost as heat", 20), BARS([("Low voltage lines", 90, "r"), ("High voltage lines", 15, "g")], 100, show=False), H("less *waste*", 470, 150, at=1.4))),
    S("🔻", "Near cities, substations step the voltage down. Then the transformer on your street steps it down again.",
      B(0, 1, FLOW([("🗼", "transmission"), ("🏢", "substation"), ("🔻", "street transformer")], 60, step=.6), H("voltage comes *down*", 520, 130, at=2.0))),
    S("🏠", "In India, it reaches your home at about two hundred and thirty volts, fifty hertz. And please, never go near fallen power lines.",
      B(0, 1, H("*230 V · 50 Hz*", 60, 150), H("_India's home supply_", 260, 80, at=.6), H("~never touch fallen lines~", 460, 110, at=1.4))),
))

# 19
T.append(topic(
    "how-air-conditioners-cool", "Your AC doesn't make cold air",
    ("❄️", "Your AC doesn't", "make cold", "g", "How an <u>air conditioner</u> works", ["refrigerant", "compressor", "heat moved out"]),
    "Your AC doesn't create cold — it moves heat outside. ❄️\n\nA fluid called refrigerant evaporates in the indoor unit's coils and absorbs heat from your room's air. The compressor outside squeezes it, making it hot, and the outdoor unit's fan blows that heat away. Then it cycles back inside to collect more.\n\nThat's why the outdoor unit blows hot air.",
    "#airconditioner #ac #summer #physics #engineering #techexplained",
    S("❄️", "Here's a surprise. Your AC doesn't make cold air. It moves heat from inside to outside.",
      B(0, 1, EMO("❄️", 60, 220), H("it *moves heat*", 400, 150, at=.6))),
    S("💧", "A fluid called refrigerant flows through coils in the indoor unit. As it evaporates, it absorbs heat from your room's air.",
      B(0, 1, FLOW([("🌡️", "warm room air"), ("💧", "refrigerant evaporates"), ("❄️", "cool air out")], 60, step=.6), H("heat *absorbed*", 520, 150, at=2.0))),
    S("🗜️", "The refrigerant, now carrying that heat, goes outside to the compressor, which squeezes it and makes it even hotter.",
      B(0, 1, EMO("🗜️", 40, 200), H("the *compressor*", 330, 150, at=.4))),
    S("🔥", "The outdoor unit's fan blows that heat away. The refrigerant cools, flows back inside, and the cycle repeats.",
      B(0, 1, FLOW([("❄️", "inside: absorb"), ("🗜️", "compress"), ("🔥", "outside: release")], 60, step=.6), H("a *loop*", 520, 160, at=2.0))),
    S("💡", "That's why the outdoor unit blows hot air. Keep it shaded and clean, and your AC works less hard.",
      B(0, 1, CHK(["Clean the filters", "Keep outdoor unit shaded", "24–26°C saves power"], 80, step=1.0))),
))

# 20
T.append(topic(
    "how-induction-cooktops-work", "Why an induction stove stays cool",
    ("🍳", "The stove isn't hot.", "The pan is", "g", "How <u>induction</u> cooking works", ["magnetic field", "iron pans", "direct heat"]),
    "How does an induction stove cook without a flame or a hot plate? 🍳\n\nUnder the glass is a coil carrying rapidly alternating current, which makes a changing magnetic field. That field creates electric currents inside an iron or magnetic steel pan, and the pan itself heats up. The glass only gets warm from the hot pan.\n\nThat's why plain aluminium or glass pans don't work unless they have a magnetic base.",
    "#induction #cooking #kitchen #physics #science #techexplained",
    S("🍳", "No flame. The glass stays fairly cool. Yet the pan gets hot enough to fry an egg. How?",
      B(0, 1, EMO("🍳", 60, 220), H("the *pan* heats itself", 400, 130, at=.6))),
    S("🌀", "Under the glass is a copper coil. Rapidly alternating current flows through it, creating a changing magnetic field.",
      B(0, 1, WAVE(60, "alternating current", amp=55), H("a changing *magnetic field*", 360, 120, at=1.0))),
    S("⚡", "That field creates electric currents inside the bottom of an iron or steel pan. Those currents heat the pan directly.",
      B(0, 1, FLOW([("🌀", "coil"), ("🧲", "magnetic field"), ("🍳", "pan heats")], 60, step=.6), H("heat *inside* the pan", 520, 130, at=2.0))),
    S("🧲", "It needs a magnetic pan. Plain aluminium, copper or glass pans won't work, unless they have a magnetic base.",
      B(0, 1, VS(("works", "*🧲 iron/steel*", "magnet sticks", "g"), ("doesn't", "~aluminium~", "magnet falls off", "r"), 60, size=110))),
    S("🧪", "Quick test: if a fridge magnet sticks to the bottom of your pan, it'll work on induction.",
      B(0, 1, EMO("🧲", 40, 200), H("the *magnet test*", 330, 150, at=.4))),
))

# 21
T.append(topic(
    "how-wireless-charging-works", "How your phone charges without a wire",
    ("🔌", "No wire, still", "charging", "g", "How <u>wireless charging</u> works", ["coils", "induction", "alignment"]),
    "How does your phone charge just by lying on a pad? 🔌\n\nThe pad and your phone each have a flat coil of wire. Alternating current in the pad's coil creates a changing magnetic field, which induces a current in the phone's coil — that charges the battery. It's the same idea as a transformer, just with an air gap. Coils must line up, which is why some phones use magnets to snap into place.\n\nSome energy is lost as heat, so it's usually a bit slower than a cable.",
    "#wirelesscharging #qi #magsafe #smartphone #physics #techexplained",
    S("🔌", "You drop your phone on a pad, and it starts charging. No wire touches it. Here's how.",
      B(0, 1, EMO("🔌", 60, 220), H("*no wire*?", 400, 160, at=.6))),
    S("🌀", "The pad and your phone each have a flat coil of copper wire, one above the other.",
      B(0, 1, VS(("charging pad", "*coil*", "sends", "g"), ("your phone", "*coil*", "receives", "g"), 60, size=180))),
    S("🧲", "Alternating current in the pad's coil creates a changing magnetic field. That field induces a current in the phone's coil.",
      B(0, 1, FLOW([("⚡", "pad coil"), ("🧲", "magnetic field"), ("🔋", "phone coil")], 60, step=.6), H("*induction*", 520, 160, at=2.0))),
    S("🎯", "The coils need to line up. That's why some phones use magnets to snap exactly into place.",
      B(0, 1, EMO("🎯", 40, 200), H("*alignment* matters", 330, 140, at=.4))),
    S("🔥", "Some energy is lost as heat across the gap. So wireless is usually a bit slower and warmer than a cable.",
      B(0, 1, VS(("cable", "*faster*", "less heat", "g"), ("wireless", "^handy^", "a bit slower", "a"), 60, size=150))),
))

TOPICS = T
assert len(TOPICS) == 21
