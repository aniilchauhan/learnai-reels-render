"""Learn AI Daily — How Cars Work: 21 hand-written reels, dark theme.

Car technology explained simply, with Indian context where useful. General information only — follow your
vehicle's manual and a qualified mechanic for maintenance.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · HOW CARS WORK", end_tag="CARS, EXPLAINED",
              end_line="Follow Learn AI Daily for one car fact every day.")
CTA_TAGS = "#learnai #cars #automobile"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "how-abs-brakes-work", "How ABS stops your wheels from locking",
    ("🛞", "Why ABS", "saves lives", "g", "<u>ABS</u> brakes explained", ["wheel sensors", "pulse brakes", "keep steering"]),
    "ABS (anti-lock braking system) stops your wheels from locking up when you brake hard. 🛞\n\nSensors watch each wheel's speed. If one is about to lock and skid, the system rapidly releases and reapplies the brake many times a second. A rolling tyre grips better than a skidding one, so you can still steer while braking hard. In an emergency with ABS, press the brake firmly and keep steering — the pulsing feeling in the pedal is normal.",
    "#abs #carsafety #brakes #driving #carsofindia",
    S("🛞", "Slam the brakes on a wet road, and your wheels can lock and skid. ABS is what stops that.",
      B(0, 1, EMO("🛞", 60, 220), H("no more *skidding*", 400, 150, at=.6))),
    S("📡", "Sensors watch how fast each wheel is turning.",
      B(0, 1, TILES([("📡", "wheel sensors"), ("🧠", "control unit"), ("🛑", "brakes")], 60, step=.4), H("always *watching*", 440, 150, at=1.4))),
    S("⚡", "If a wheel is about to lock, the system releases and reapplies that brake, many times a second.",
      B(0, 1, TOKS(["brake", "release", "brake", "release", "brake"], 60, step=.25), H("rapid *pulses*", 360, 160, at=1.6))),
    S("🎯", "A rolling tyre grips better than a skidding one. So you can still steer while braking hard.",
      B(0, 1, VS(("locked wheel", "~skids~", "can't steer", "r"), ("with ABS", "*grips*", "can steer", "g"), 60, size=140))),
    S("✅", "In an emergency, press firmly and keep steering. The pulsing pedal is normal.",
      B(0, 1, CHK(["Press the brake firmly", "Keep steering", "Pulsing pedal is normal"], 80, step=1.0))),
))

# 2
T.append(topic(
    "why-tyres-have-treads", "Why tyres have grooves",
    ("🌧️", "Why tyres", "have grooves", "g", "Tyre <u>treads</u> explained", ["push water out", "aquaplaning", "check wear"]),
    "Those grooves on your tyres aren't decoration. 🌧️\n\nOn a wet road, treads channel water out from under the tyre so the rubber can touch the road. Without enough tread, a layer of water can lift the tyre — called aquaplaning — and you lose grip and steering. Most tyres have small wear indicator bars in the grooves: when the tread wears down to them, it's time to replace the tyre. Check pressure regularly too.",
    "#tyres #carsafety #monsoon #driving #carcare",
    S("🌧️", "Those grooves on your tyres have one big job. Getting water out of the way.",
      B(0, 1, EMO("🛞", 60, 220), H("grooves with a *job*", 400, 140, at=.6))),
    S("💧", "On a wet road, the treads channel water out from under the tyre. So rubber can touch the road.",
      B(0, 1, FLOW([("🌧️", "water"), ("〰️", "grooves"), ("↗️", "pushed out")], 60, step=.6), H("*channel* the water", 520, 140, at=2.0))),
    S("🌊", "Without enough tread, a layer of water can lift the tyre. That's called aquaplaning.",
      B(0, 1, VS(("good tread", "*grip*", "", "g"), ("worn tread", "~aquaplaning~", "", "r"), 60, size=95))),
    S("📏", "Most tyres have small wear indicator bars inside the grooves. When the tread reaches them, replace the tyre.",
      B(0, 1, EMO("📏", 40, 200), H("check the *wear bars*", 330, 140, at=.4))),
    S("✅", "Check tread and tyre pressure regularly. Especially before the monsoon.",
      B(0, 1, CHK(["Treads push water out", "Worn = aquaplaning risk", "Check wear bars"], 80, step=1.0))),
))

# 3
T.append(topic(
    "how-turbochargers-work", "How a turbo gives a small engine more power",
    ("🌀", "How a turbo", "adds power", "g", "<u>Turbochargers</u> explained", ["exhaust spins it", "more air", "more power"]),
    "A turbo lets a small engine make more power. 🌀\n\nEngine exhaust gases spin a turbine. That turbine is connected to a compressor, which squeezes more air into the engine. More air means more fuel can be burned in each cycle — so more power from a smaller engine. That's why many modern cars use small turbo-petrol engines. \"Turbo lag\" is the short delay while the turbine spins up.",
    "#turbo #cars #engine #automobile #carsofindia",
    S("🌀", "Why does a small one litre turbo engine feel so powerful? It's recycling its own exhaust.",
      B(0, 1, EMO("🌀", 60, 220), H("*recycled* exhaust", 400, 150, at=.6))),
    S("💨", "Hot exhaust gases from the engine spin a turbine.",
      B(0, 1, EMO("💨", 40, 200), H("exhaust spins a *turbine*", 330, 130, at=.4))),
    S("🔗", "That turbine is connected to a compressor, which squeezes more air into the engine.",
      B(0, 1, FLOW([("💨", "exhaust"), ("🌀", "turbine"), ("🫁", "more air in")], 60, step=.6), H("*squeeze* more air", 520, 140, at=2.0))),
    S("🔥", "More air means more fuel can burn each cycle. So more power, from a smaller engine.",
      B(0, 1, VS(("no turbo", "*normal air*", "", "g"), ("turbo", "*more air*", "more power", "g"), 60, size=130))),
    S("⏳", "The short delay while the turbo spins up is called turbo lag.",
      B(0, 1, CHK(["Exhaust spins turbine", "Compressor adds air", "Small engine, more power"], 80, step=1.0))),
))

# 4
T.append(topic(
    "how-car-gears-work", "Why cars need gears",
    ("⚙️", "Why do cars", "need gears?", "g", "Car <u>gears</u> explained", ["low = force", "high = speed", "engine's sweet spot"]),
    "Why can't a car just have one gear, like a bicycle without gears? ⚙️\n\nAn engine works best within a certain range of speeds (RPM). Low gears multiply turning force (torque), which you need to start moving or climb a hill. High gears let the wheels turn faster while the engine stays relaxed — good for highway cruising and fuel economy. Gears keep the engine in its sweet spot. Automatic gearboxes simply change them for you.",
    "#gears #cars #transmission #driving #automobile",
    S("⚙️", "Why do cars need gears? Why not just one, and press the accelerator?",
      B(0, 1, EMO("⚙️", 60, 220), H("why *gears*?", 400, 170, at=.6))),
    S("🎚️", "An engine works best within a certain range of speeds. Too slow, it struggles. Too fast, it wastes fuel.",
      B(0, 1, BARS([("Too slow", 25, "r"), ("Sweet spot", 70, "g"), ("Too fast", 100, "a")], 60, show=False), H("the *sweet spot*", 380, 150, at=1.0))),
    S("⛰️", "Low gears multiply turning force. You need that to start moving, or climb a hill.",
      B(0, 1, VS(("1st gear", "*force*", "start, climb", "g"), ("5th gear", "*speed*", "highway", "g"), 60, size=150))),
    S("🛣️", "High gears let the wheels spin fast, while the engine stays relaxed. Better for highways and mileage.",
      B(0, 1, EMO("🛣️", 40, 200), H("relaxed *cruising*", 330, 150, at=.4))),
    S("🤖", "Gears keep the engine in its sweet spot. Automatics just change them for you.",
      B(0, 1, CHK(["Low gear: force", "High gear: speed", "Engine stays efficient"], 80, step=1.0))),
))

# 5
T.append(topic(
    "how-hybrid-cars-work", "How hybrid cars switch between petrol and electric",
    ("🔋", "Petrol + electric", "in one car", "g", "<u>Hybrid</u> cars explained", ["engine + motor", "regen", "city mileage"]),
    "A hybrid car has both a petrol engine and an electric motor with a battery. 🔋\n\nAt low speeds and in traffic, it can drive on electric power alone. When you need more power, the engine joins in. When you brake, the motor acts as a generator to recharge the battery. Strong hybrids can't usually be plugged in — they charge themselves. That's why hybrids are especially efficient in stop-and-go city driving.",
    "#hybrid #cars #ev #mileage #carsofindia",
    S("🔋", "A hybrid car has two hearts. A petrol engine, and an electric motor.",
      B(0, 1, VS(("heart 1", "*⛽ engine*", "", "g"), ("heart 2", "*🔋 motor*", "", "g"), 60, size=120))),
    S("🚦", "In traffic and at low speeds, it can drive on electric power alone. Silently.",
      B(0, 1, EMO("🚦", 40, 200), H("*electric* in traffic", 330, 140, at=.4))),
    S("🛣️", "When you need more power, the petrol engine joins in.",
      B(0, 1, FLOW([("🔋", "electric"), ("⛽", "+ engine"), ("💪", "full power")], 60, step=.6), H("*teamwork*", 520, 170, at=2.0))),
    S("🛑", "When you brake, the motor turns into a generator, and recharges the battery.",
      B(0, 1, EMO("♻️", 40, 200), H("braking *recharges*", 330, 140, at=.4))),
    S("✅", "Most strong hybrids charge themselves, no plug needed. Best for stop and go city driving.",
      B(0, 1, CHK(["Engine + motor", "Self-charging", "Great in the city"], 80, step=1.0))),
))

# 6
T.append(topic(
    "why-evs-accelerate-instantly", "Why electric cars feel so quick",
    ("⚡", "Why EVs feel", "so fast", "g", "<u>Instant torque</u>", ["full force at 0", "no gears", "smooth"]),
    "Press the accelerator in an electric car, and it pulls instantly. ⚡\n\nA petrol engine has to rev up to reach its strongest pulling force (torque). An electric motor can deliver strong torque from a standstill — from zero RPM. Most EVs also use a single-speed gearbox, so there's no gear change interrupting the push. The result: quick, smooth acceleration, especially in city driving.",
    "#ev #electriccar #tech #cars #automobile",
    S("⚡", "Even a simple electric car feels surprisingly quick off the line. Here's why.",
      B(0, 1, EMO("⚡", 60, 220), H("*instant* pull", 400, 160, at=.6))),
    S("⛽", "A petrol engine has to rev up before it reaches its strongest pulling force.",
      B(0, 1, BARS([("Low RPM", 30, "a"), ("Mid RPM", 75, "a"), ("High RPM", 100, "g")], 60, show=False), H("petrol: *builds up*", 380, 140, at=1.0))),
    S("🔌", "An electric motor gives strong force right from a standstill. From zero.",
      B(0, 1, VS(("petrol", "^wait^", "rev up", "a"), ("electric", "*now*", "from 0", "g"), 60, size=170))),
    S("⚙️", "Most EVs also have just one gear. No gear changes interrupting the push.",
      B(0, 1, EMO("⚙️", 40, 200), H("*one* gear", 330, 170, at=.4))),
    S("✅", "The result: quick, smooth acceleration. Especially in the city.",
      B(0, 1, CHK(["Torque from zero", "No gear shifts", "Smooth & quick"], 80, step=1.0))),
))

# 7
T.append(topic(
    "how-ev-fast-charging-works", "Why EV fast charging slows down at 80%",
    ("🔌", "Why fast charging", "slows at 80%", "g", "<u>EV charging</u> explained", ["AC vs DC", "fast to 80%", "battery care"]),
    "EV charging has two main types. 🔌\n\nAC charging (home or slow chargers) sends AC power to the car's onboard charger, which converts it — this is slower. DC fast chargers convert power outside the car and feed DC directly to the battery — much faster. Charging is fastest when the battery is low, then slows down, often around 80%, to protect the battery from heat and stress. That's why road trips usually charge to about 80% and go.",
    "#ev #evcharging #electriccar #tech #carsofindia",
    S("🔌", "Fast charging an electric car is quick at first, then it slows right down around eighty percent. On purpose.",
      B(0, 1, EMO("🔌", 60, 220), H("slows at *80%*", 400, 160, at=.6))),
    S("🏠", "A C charging, like at home, goes through a converter inside the car. Slower.",
      B(0, 1, VS(("AC charging", "*slower*", "home / office", "g"), ("DC fast", "*faster*", "highway", "g"), 60, size=140))),
    S("⚡", "D C fast chargers convert power outside the car, and feed the battery directly. Much faster.",
      B(0, 1, FLOW([("🏭", "charger converts"), ("⚡", "DC power"), ("🔋", "battery")], 60, step=.6), H("*direct* to battery", 520, 140, at=2.0))),
    S("📉", "Charging is fastest when the battery is low. It slows down near full, to protect the battery from heat and stress.",
      B(0, 1, BARS([("10–50%", 100, "g"), ("50–80%", 70, "g"), ("80–100%", 25, "a")], 60, show=False), H("charging *speed*", 380, 150, at=1.0))),
    S("✅", "So on road trips, charge to about eighty percent, and go.",
      B(0, 1, CHK(["AC = slower", "DC = fast", "Slows near full"], 80, step=1.0))),
))

# 8
T.append(topic(
    "how-catalytic-converters-work", "How a catalytic converter cleans exhaust",
    ("💨", "Cleaning exhaust", "with metals", "g", "<u>Catalytic converters</u>", ["platinum", "honeycomb", "less toxic gas"]),
    "Inside your car's exhaust is a device that turns harmful gases into less harmful ones. 💨\n\nA catalytic converter contains a ceramic honeycomb coated with precious metals like platinum, palladium and rhodium. As hot exhaust passes through, these metals speed up chemical reactions: carbon monoxide becomes carbon dioxide, unburnt fuel becomes CO₂ and water, and nitrogen oxides become nitrogen. Those precious metals are also why catalytic converters are targeted by thieves in some countries.",
    "#catalyticconverter #cars #pollution #chemistry #automobile",
    S("💨", "There's a small chemistry lab hidden in your car's exhaust pipe.",
      B(0, 1, EMO("🧪", 60, 220), H("a *lab* in your exhaust", 400, 130, at=.6))),
    S("🍯", "It's a catalytic converter. Inside is a ceramic honeycomb, coated with precious metals.",
      B(0, 1, TILES([("⚪", "platinum"), ("⚪", "palladium"), ("⚪", "rhodium")], 60, step=.4), H("*precious* metals", 440, 150, at=1.4))),
    S("🔥", "As hot exhaust flows through, the metals speed up chemical reactions.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("*honeycomb* channels", 420, 140, at=1.0))),
    S("♻️", "Carbon monoxide becomes carbon dioxide. Nitrogen oxides become nitrogen. Unburnt fuel becomes CO two and water.",
      B(0, 1, VS(("in", "^toxic gases^", "CO, NOx", "a"), ("out", "*less harmful*", "CO₂, N₂, H₂O", "g"), 60, size=115))),
    S("✅", "Those precious metals are also why thieves target them in some countries.",
      B(0, 1, CHK(["Honeycomb + metals", "Speeds up reactions", "Cleaner exhaust"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-crumple-zones-protect", "Why modern cars crumple in a crash",
    ("💥", "Why cars", "crumple", "g", "<u>Crumple zones</u> explained", ["absorb energy", "slow the stop", "strong cabin"]),
    "Modern cars are designed to crumple in a crash — on purpose. 💥\n\nThe front and back have crumple zones that fold in a controlled way, absorbing crash energy and stretching out the time it takes the car to stop. That reduces the force on the people inside. Meanwhile, the passenger cabin is built to be very strong, so it keeps its shape. Crumpled metal after a crash often means the car did its job.",
    "#carsafety #crashtest #engineering #physics #ncap",
    S("💥", "After a crash, a modern car can look badly crushed at the front. That's often by design.",
      B(0, 1, EMO("💥", 60, 220), H("crushed *on purpose*", 400, 140, at=.6))),
    S("🪗", "The front and back have crumple zones, that fold in a controlled way.",
      B(0, 1, EMO("🪗", 40, 200), H("*controlled* folding", 330, 140, at=.4))),
    S("⏱️", "They absorb crash energy, and stretch out the time it takes to stop. Less force on the people inside.",
      B(0, 1, VS(("stiff car", "~sudden stop~", "high force", "r"), ("crumple zone", "*slower stop*", "less force", "g"), 60, size=115))),
    S("🛡️", "Meanwhile, the passenger cabin is made very strong, so it keeps its shape.",
      B(0, 1, FLOW([("🪗", "crumple front"), ("🛡️", "strong cabin"), ("🪗", "crumple back")], 60, step=.6), H("*soft* outside, strong inside", 520, 110, at=2.0))),
    S("✅", "So crumpled metal after a crash often means the car did its job.",
      B(0, 1, CHK(["Absorbs energy", "Slows the stop", "Protects the cabin"], 80, step=1.0))),
))

# 10
T.append(topic(
    "how-seatbelts-lock", "How a seatbelt knows when to lock",
    ("🔒", "How a seatbelt", "knows to lock", "g", "<u>Seatbelts</u> explained", ["inertia reel", "pretensioner", "rear too"]),
    "Your seatbelt moves freely — until it suddenly doesn't. 🔒\n\nInside the reel is a locking mechanism that reacts to a sudden jerk of the belt or sharp deceleration of the car (often using a small weighted pendulum or ball). Many modern cars also have pretensioners that pull the belt tight in the first moments of a crash. Seatbelts are among the most effective safety features — and in India, rear-seat passengers are legally required to wear them too.",
    "#seatbelt #carsafety #roadsafety #india #driving",
    S("🔒", "Pull your seatbelt slowly, it slides out. Pull it hard, it locks. How does it know?",
      B(0, 1, VS(("slow pull", "*slides*", "", "g"), ("sudden jerk", "^locks^", "", "a"), 60, size=150))),
    S("⚙️", "Inside the reel is a locking mechanism that reacts to a sudden jerk of the belt.",
      B(0, 1, EMO("⚙️", 40, 200), H("a *locking* reel", 330, 150, at=.4))),
    S("🛑", "It also reacts if the car slows sharply, often using a small weighted pendulum or ball.",
      B(0, 1, FLOW([("🛑", "sudden stop"), ("⚖️", "weight swings"), ("🔒", "belt locks")], 60, step=.6), H("*instant* lock", 520, 150, at=2.0))),
    S("⚡", "Many cars also have pretensioners. They pull the belt tight in the first moments of a crash.",
      B(0, 1, EMO("⚡", 40, 200), H("*pretensioners*", 330, 160, at=.4))),
    S("✅", "Seatbelts save lives. And in India, rear seat passengers must wear them too.",
      B(0, 1, CHK(["Locks on a jerk", "Locks on sudden stop", "Rear seats too"], 80, step=1.0))),
))

# 11
T.append(topic(
    "why-cars-have-a-differential", "Why your car's wheels turn at different speeds",
    ("↪️", "Turning a corner?", "Wheels disagree", "g", "The <u>differential</u>", ["outer wheel faster", "gears", "no scrubbing"]),
    "When a car turns, its outer wheels travel farther than its inner wheels. ↪️\n\nIf both driven wheels were locked to spin at the same speed, one would have to skid, wearing tyres and making turning hard. The differential is a set of gears between the driven wheels that lets them spin at different speeds while still both receiving power from the engine.",
    "#differential #cars #engineering #automobile #physics",
    S("↪️", "When you turn a corner, your car's wheels can't agree on how fast to spin.",
      B(0, 1, EMO("↪️", 60, 220), H("wheels *disagree*", 400, 150, at=.6))),
    S("📏", "The outer wheel travels a bigger circle than the inner wheel. So it must spin faster.",
      B(0, 1, VS(("inner wheel", "*shorter*", "path", "g"), ("outer wheel", "*longer*", "path", "g"), 60, size=140))),
    S("😬", "If both were locked together, one would have to skid. Wearing tyres, and making turns hard.",
      B(0, 1, EMO("😬", 40, 200), H("*skidding* tyres", 330, 150, at=.4))),
    S("⚙️", "The differential is a set of gears between the wheels. It lets them spin at different speeds.",
      B(0, 1, FLOW([("⚙️", "engine power"), ("🔀", "differential"), ("🛞", "different speeds")], 60, step=.6), H("smart *gears*", 520, 160, at=2.0))),
    S("✅", "And both wheels still get power from the engine.",
      B(0, 1, CHK(["Outer wheel goes farther", "Differential splits speed", "Smooth turns"], 80, step=1.0))),
))

# 12
T.append(topic(
    "what-bs6-means", "What BS6 on Indian cars actually means",
    ("🌫️", "What does", "BS6 mean?", "g", "<u>Bharat Stage</u> emission norms", ["2020", "skipped BS5", "cleaner fuel"]),
    "BS6 stands for Bharat Stage VI — India's vehicle emission standard. 🌫️\n\nBharat Stage norms set limits on pollutants from vehicles, like nitrogen oxides and particulate matter. India jumped directly from BS4 to BS6 in April 2020, skipping BS5, to cut pollution faster. BS6 needed cleaner, lower-sulphur fuel and better exhaust treatment — especially for diesel vehicles. It's broadly similar to Europe's Euro 6 standard.",
    "#bs6 #india #pollution #cars #carsofindia",
    S("🌫️", "You've seen BS six written on new vehicles. Here's what it actually means.",
      B(0, 1, H("*BS6*", 60, 240), LAB("bharat stage vi", 340, at=.6))),
    S("📏", "Bharat Stage norms set limits on pollution from vehicles. Like nitrogen oxides, and tiny soot particles.",
      B(0, 1, TILES([("💨", "NOx"), ("⚫", "particles"), ("🌫️", "CO")], 60, step=.4), H("pollution *limits*", 440, 150, at=1.4))),
    S("⏭️", "In April twenty twenty, India jumped straight from BS four to BS six. It skipped BS five.",
      B(0, 1, TOKS(["BS4", "BS5 ✗", "BS6 ✓"], 60, step=.5), H("*skipped* a stage", 380, 150, at=1.6))),
    S("⛽", "It needed cleaner, lower sulphur fuel, and better exhaust cleaning. Especially for diesel.",
      B(0, 1, VS(("BS4 era", "^more sulphur^", "", "a"), ("BS6 era", "*cleaner fuel*", "", "g"), 60, size=125))),
    S("🇪🇺", "BS six is broadly similar to Europe's Euro six standard.",
      B(0, 1, CHK(["Emission limits", "April 2020", "≈ Euro 6"], 80, step=1.0))),
))

# 13
T.append(topic(
    "bharat-ncap-star-ratings", "What car safety stars really mean",
    ("⭐", "What do crash", "stars mean?", "g", "<u>Bharat NCAP</u> ratings", ["crash tests", "adult & child", "2023"]),
    "Those safety stars on a car come from crash tests. ⭐\n\nBharat NCAP, India's car safety rating programme launched in 2023, crash-tests cars (for example frontal and side impacts) with dummies and checks safety features. Cars get separate star ratings for adult occupant protection and child occupant protection — up to 5 stars each. More stars generally means better protection in a crash. Check both ratings before buying.",
    "#bharatncap #carsafety #ncap #india #carsofindia",
    S("⭐", "A car says five stars safety. But what do those stars actually measure?",
      B(0, 1, H("*⭐⭐⭐⭐⭐*", 60, 160), LAB("what do they mean?", 300, at=.6))),
    S("🇮🇳", "Bharat NCAP is India's car safety rating programme. It launched in twenty twenty three.",
      B(0, 1, LAB("india's own ratings", 40), H("*2023*", 100, 260), H("*Bharat NCAP*", 420, 150, at=1.0))),
    S("💥", "Cars are crash tested with dummies, for example in front and side impacts. Safety features are checked too.",
      B(0, 1, TILES([("💥", "front crash"), ("🚪", "side crash"), ("🛡️", "safety features")], 60, step=.4), H("*real* crash tests", 440, 140, at=1.4))),
    S("👨‍👩‍👧", "There are two separate ratings. One for adults, one for children. Up to five stars each.",
      B(0, 1, VS(("adult", "*up to 5★*", "occupant", "g"), ("child", "*up to 5★*", "occupant", "g"), 60, size=110))),
    S("✅", "More stars generally means better protection. Check both ratings before you buy.",
      B(0, 1, CHK(["Crash-tested", "Adult + child ratings", "Check before buying"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-adaptive-cruise-control-works", "How a car can follow traffic by itself",
    ("🚗", "A car that", "keeps its distance", "g", "<u>Adaptive cruise control</u>", ["radar", "set gap", "you still drive"]),
    "Adaptive cruise control (ACC) keeps a set speed — and a safe gap to the car ahead. 🚗\n\nA radar sensor (often behind the front badge), sometimes with a camera, measures the distance and speed of the vehicle in front. If it slows, your car eases off or brakes; when the road clears, it speeds back up to your set speed. It's a driver-assist feature (part of ADAS), not self-driving — you must keep watching and steering.",
    "#adas #cruisecontrol #cars #tech #driving",
    S("🚗", "Some cars can follow the car ahead on the highway, slowing and speeding up by themselves.",
      B(0, 1, EMO("🚗", 60, 220), H("keeps its *distance*", 400, 140, at=.6))),
    S("📡", "A radar sensor, often behind the front badge, measures the distance to the car ahead.",
      B(0, 1, WAVE(120, "radar waves", amp=50), H("*radar* measures", 440, 150, at=1.0))),
    S("🛑", "If that car slows down, yours eases off, or brakes.",
      B(0, 1, FLOW([("🚗", "car ahead slows"), ("📡", "radar sees"), ("🛑", "you slow")], 60, step=.6), H("*automatic* gap", 520, 150, at=2.0))),
    S("⏩", "When the road clears, it speeds back up, to the speed you set.",
      B(0, 1, VS(("traffic", "*follows*", "keeps gap", "g"), ("clear road", "*cruises*", "set speed", "g"), 60, size=140))),
    S("⚠️", "It's a driver assist feature, not self driving. Keep watching and steering.",
      B(0, 1, CHK(["Radar measures gap", "Auto slow & speed up", "You stay in control"], 80, step=1.0))),
))

# 15
T.append(topic(
    "how-tyre-pressure-sensors-work", "How your car knows a tyre is low",
    ("🛞", "How your car", "knows a tyre is low", "g", "<u>TPMS</u> explained", ["direct sensors", "indirect", "check monthly"]),
    "That tyre pressure warning light comes from TPMS — the Tyre Pressure Monitoring System. 🛞\n\nDirect TPMS uses small battery-powered sensors inside each wheel that radio the pressure to the car. Indirect TPMS uses the ABS wheel-speed sensors: a low tyre has a slightly smaller diameter, so it spins a little faster. Low pressure hurts grip, braking and mileage, and wears tyres faster. Still check pressure yourself, ideally when tyres are cold.",
    "#tpms #tyres #carsafety #carcare #driving",
    S("🛞", "Your car warns you when a tyre is low. But how does it know?",
      B(0, 1, EMO("🛞", 60, 220), H("how does it *know*?", 400, 140, at=.6))),
    S("📡", "Direct systems put small sensors inside each wheel. They radio the pressure to the car.",
      B(0, 1, FLOW([("🛞", "sensor in wheel"), ("📡", "radio signal"), ("🚨", "dashboard")], 60, step=.6), H("*direct* TPMS", 520, 160, at=2.0))),
    S("🔄", "Indirect systems use wheel speed sensors. A low tyre is slightly smaller, so it spins a little faster.",
      B(0, 1, VS(("normal tyre", "*normal spin*", "", "g"), ("low tyre", "^spins faster^", "", "a"), 60, size=120))),
    S("⚠️", "Low pressure hurts grip, braking and mileage. And wears tyres out faster.",
      B(0, 1, TILES([("🛑", "worse braking"), ("⛽", "worse mileage"), ("🛞", "faster wear")], 60, step=.4))),
    S("✅", "Still check pressure yourself, ideally when tyres are cold.",
      B(0, 1, CHK(["Direct: wheel sensors", "Indirect: wheel speed", "Check monthly, when cold"], 80, step=1.0))),
))

# 16
T.append(topic(
    "petrol-vs-diesel-engines", "Petrol vs diesel: the key difference",
    ("⛽", "Petrol vs diesel", "engines", "g", "<u>Spark</u> vs <u>squeeze</u>", ["spark plug", "compression", "torque"]),
    "Petrol and diesel engines both burn fuel, but they ignite it differently. ⛽\n\nPetrol engines mix fuel and air, then ignite it with a spark plug. Diesel engines squeeze air so hard that it gets very hot, then inject diesel, which ignites from the heat alone — no spark plug. Diesel engines typically use higher compression, give strong low-speed pulling power (torque) and good efficiency, which is why trucks use them.",
    "#petrol #diesel #engine #cars #automobile",
    S("⛽", "Petrol and diesel engines look similar. But they start their fire in completely different ways.",
      B(0, 1, EMO("🔥", 60, 220), H("two kinds of *fire*", 400, 140, at=.6))),
    S("⚡", "A petrol engine mixes fuel and air, then lights it with a spark plug.",
      B(0, 1, FLOW([("⛽", "fuel + air"), ("🗜️", "squeeze"), ("⚡", "spark!")], 60, step=.6), H("*spark* ignition", 520, 150, at=2.0))),
    S("🗜️", "A diesel engine squeezes air so hard it gets very hot. Then sprays in diesel, which ignites from the heat alone.",
      B(0, 1, FLOW([("💨", "air"), ("🗜️", "huge squeeze"), ("🔥", "heat ignites")], 60, step=.6), H("*compression* ignition", 520, 130, at=2.0))),
    S("💪", "Diesel engines give strong pulling power at low speeds, and good efficiency. That's why trucks use them.",
      B(0, 1, VS(("petrol", "*spark plug*", "smoother revs", "g"), ("diesel", "*no spark*", "more torque", "g"), 60, size=120))),
    S("✅", "Spark versus squeeze. That's the key difference.",
      B(0, 1, CHK(["Petrol: spark plug", "Diesel: compression heat", "Diesel: more torque"], 80, step=1.0))),
))

# 17
T.append(topic(
    "what-octane-rating-means", "Is premium petrol worth it?",
    ("⛽", "Premium petrol:", "worth it?", "a", "What <u>octane</u> means", ["knock resistance", "not 'more power'", "check manual"]),
    "Premium petrol isn't \"stronger\" — it has a higher octane rating. ⛽\n\nOctane measures how well fuel resists \"knocking\" (igniting too early under compression). Engines with high compression or turbos may be designed for higher-octane fuel. But if your car's manual recommends regular fuel, using premium usually gives little or no benefit. Use the octane your manufacturer recommends.",
    "#petrol #octane #cars #fuel #carsofindia",
    S("⛽", "Should you fill premium petrol for more power? It's not as simple as it sounds.",
      B(0, 1, EMO("⛽", 60, 220), H("is premium *worth it*?", 400, 130, at=.6))),
    S("🔢", "Premium fuel has a higher octane rating. Octane isn't energy. It's resistance to knocking.",
      B(0, 1, VS(("octane means", "*knock resistance*", "", "g"), ("not", "^more energy^", "", "a"), 60, size=110))),
    S("💥", "Knocking is when fuel ignites too early under compression. It can damage engines over time.",
      B(0, 1, EMO("💥", 40, 200), H("igniting too *early*", 330, 140, at=.4))),
    S("🏎️", "Some high compression or turbo engines are designed for higher octane fuel.",
      B(0, 1, TILES([("🏎️", "high compression"), ("🌀", "turbo"), ("📘", "manual says so")], 60, step=.4), H("*who* needs it", 440, 150, at=1.4))),
    S("📘", "If your manual recommends regular fuel, premium usually gives little or no benefit. Follow the manual.",
      B(0, 1, CHK(["Octane = knock resistance", "Some engines need it", "Follow your manual"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-keyless-entry-works", "How keyless entry works, and its weak spot",
    ("🔑", "Keyless entry", "and relay theft", "g", "<u>Keyless entry</u> explained", ["radio signals", "relay attack", "protect the key"]),
    "Keyless entry lets you unlock and start a car with the key still in your pocket. 🔑\n\nThe car sends out a low-power radio signal; when the key fob is close, it replies with a coded response, and the car unlocks. The weak spot: in a \"relay attack\", thieves use devices to extend the signal between your key (inside your home) and the car. Tips: store keys away from doors, use a signal-blocking pouch, and turn off keyless features if your car allows it.",
    "#keyless #carsecurity #cars #cybersecurity #tech",
    S("🔑", "Walk up to some cars, and they unlock with the key still in your pocket. Here's how. And the risk.",
      B(0, 1, EMO("🔑", 60, 220), H("unlock without *touching*", 400, 130, at=.6))),
    S("📡", "The car sends out a short range radio signal. When your key is close, it replies with a secret code.",
      B(0, 1, FLOW([("🚗", "car pings"), ("🔑", "key replies"), ("🔓", "unlocks")], 60, step=.6), H("a radio *handshake*", 520, 140, at=2.0))),
    S("🦹", "The weak spot is a relay attack. Thieves use devices to extend the signal from your key inside your home, to the car.",
      B(0, 1, VS(("normal", "*key near car*", "", "g"), ("relay attack", "~signal extended~", "", "r"), 60, size=115))),
    S("🛡️", "Store keys away from doors and windows. Or in a signal blocking pouch.",
      B(0, 1, TILES([("🚪", "away from doors"), ("👜", "blocking pouch"), ("⚙️", "disable if possible")], 60, step=.4))),
    S("✅", "Some cars let you turn off keyless features, or the key sleeps when still. Check your manual.",
      B(0, 1, CHK(["Radio handshake", "Relay attack risk", "Protect your key"], 80, step=1.0))),
))

# 19
T.append(topic(
    "why-engines-need-oil", "What engine oil actually does",
    ("🛢️", "What does engine", "oil actually do?", "g", "<u>Engine oil</u> explained", ["lubricates", "cools", "cleans"]),
    "Engine oil does much more than make things slippery. 🛢️\n\nInside an engine, metal parts move thousands of times a minute. Oil forms a thin film between them to reduce friction and wear. It also carries heat away, traps dirt and tiny metal particles, and helps protect against corrosion. Over time oil breaks down and gets dirty, which is why it needs changing at the interval in your car's manual.",
    "#engineoil #carcare #cars #maintenance #automobile",
    S("🛢️", "Engine oil isn't just for making things slippery. It has four big jobs.",
      B(0, 1, EMO("🛢️", 60, 220), H("*four* jobs", 400, 170, at=.6))),
    S("⚙️", "Metal parts inside the engine move thousands of times a minute. Oil forms a thin film between them.",
      B(0, 1, VS(("no oil", "~metal on metal~", "", "r"), ("with oil", "*thin film*", "", "g"), 60, size=125))),
    S("🌡️", "It also carries heat away, traps dirt and tiny metal particles, and helps prevent corrosion.",
      B(0, 1, TILES([("🧈", "lubricate"), ("🌡️", "cool"), ("🧹", "clean")], 60, step=.4), H("+ *protect*", 440, 160, at=1.4))),
    S("⏳", "Over time, oil breaks down and gets dirty. It stops doing these jobs well.",
      B(0, 1, BARS([("Fresh oil", 100, "g"), ("Old oil", 40, "a")], 60, show=False), H("oil *wears out*", 380, 150, at=1.0))),
    S("📘", "So change it at the interval in your car's manual.",
      B(0, 1, CHK(["Reduces friction", "Cools & cleans", "Change on schedule"], 80, step=1.0))),
))

# 20
T.append(topic(
    "how-electric-power-steering-works", "Why steering feels light at low speed",
    ("🎡", "Why steering feels", "light when parking", "g", "<u>Power steering</u> explained", ["electric motor", "speed-sensitive", "assist"]),
    "Steering a car without power assistance would be heavy, especially when parking. 🎡\n\nMost modern cars use electric power steering (EPS): sensors measure how hard and which way you're turning the wheel, and an electric motor adds extra force. It's often speed-sensitive — giving more help at parking speeds and less on the highway, so steering feels stable. Because it only works when needed, it uses less energy than older hydraulic systems.",
    "#steering #cars #tech #automobile #driving",
    S("🎡", "Steering a car with no assistance would feel heavy, especially while parking.",
      B(0, 1, EMO("🎡", 60, 220), H("*heavy* steering", 400, 150, at=.6))),
    S("📏", "Sensors measure how hard, and which way, you're turning the wheel.",
      B(0, 1, EMO("📏", 40, 200), H("sensors *feel* your turn", 330, 130, at=.4))),
    S("⚙️", "An electric motor then adds extra turning force to help you.",
      B(0, 1, FLOW([("🎡", "you turn"), ("📏", "sensor"), ("⚙️", "motor helps")], 60, step=.6), H("*electric* assist", 520, 150, at=2.0))),
    S("🛣️", "It's often speed sensitive. More help when parking, less on the highway, so it feels stable.",
      B(0, 1, VS(("parking", "*light*", "more help", "g"), ("highway", "*firm*", "less help", "g"), 60, size=150))),
    S("✅", "And it only works when needed, so it uses less energy than older hydraulic systems.",
      B(0, 1, CHK(["Sensors + motor", "Speed-sensitive", "Saves energy"], 80, step=1.0))),
))

# 21
T.append(topic(
    "why-ac-reduces-mileage", "Does AC really reduce your car's mileage?",
    ("❄️", "Does AC hurt", "mileage?", "g", "<u>AC vs windows</u>", ["compressor load", "drag at speed", "it depends"]),
    "Yes, running the AC uses extra fuel — but so can open windows. ❄️\n\nThe AC compressor is driven by the engine (or, in EVs, by the battery), so it adds load and lowers mileage, especially in city traffic. At higher speeds, open windows increase aerodynamic drag, which also costs fuel. A common rule of thumb: windows down at low city speeds, AC on at highway speeds. Park in shade and ventilate a hot car first to help the AC cool faster.",
    "#mileage #cars #ac #fuelsaving #carsofindia",
    S("❄️", "Turning on the AC lowers your mileage. But rolling down the windows isn't always better.",
      B(0, 1, EMO("❄️", 60, 220), H("AC or *windows*?", 400, 150, at=.6))),
    S("⚙️", "The AC compressor runs off the engine. So it adds load, and uses extra fuel.",
      B(0, 1, EMO("⚙️", 40, 200), H("extra *engine load*", 330, 140, at=.4))),
    S("💨", "But at high speeds, open windows create drag. Air resistance that also wastes fuel.",
      B(0, 1, VS(("AC on", "*engine load*", "", "g"), ("windows open", "*air drag*", "at speed", "g"), 60, size=130))),
    S("🛣️", "A common rule of thumb: windows down in slow city driving. AC on at highway speeds.",
      B(0, 1, VS(("city, slow", "*windows*", "", "g"), ("highway", "*AC*", "", "g"), 60, size=160))),
    S("🌳", "Park in shade, and let hot air out first, so the AC cools faster.",
      B(0, 1, CHK(["AC adds load", "Windows add drag", "Park in shade"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
