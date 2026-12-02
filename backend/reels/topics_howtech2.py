"""Learn AI Daily — How Tech Works 2: 30 hand-written reels, dark "sand to chip" style (evening slot).

Everyday machines explained. Well-documented facts only; illustrative bars use show=False.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · HOW TECH WORKS", end_tag="TECH, EXPLAINED",
              end_line="Follow Learn AI Daily for one tech secret every evening.")
CTA_TAGS = "#learnai #howitworks #techexplained"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "why-lifts-dont-fall", "Why a lift almost never falls",
    ("🛗", "What if the", "lift cable snaps?", "g", "How <u>lift safety</u> works", ["many ropes", "safety brake", "governor"]),
    "Scared the lift cable will snap? 🛗\n\nPassenger lifts hang from several steel ropes, and each one is designed to hold the load on its own. And if the car ever moves too fast, a speed governor triggers safety brakes that clamp onto the guide rails. Elisha Otis famously demonstrated this kind of safety brake in 1854.",
    "#elevator #lift #engineering #safety #science",
    S("🛗", "You step into a lift and think, what if the cable snaps? Here's why that's not how lifts fail.",
      B(0, 1, EMO("🛗", 60, 220), H("what if it *snaps*?", 400, 140, at=.6))),
    S("🪢", "Passenger lifts don't hang from one cable. They use several steel ropes, and each one can hold the load on its own.",
      B(0, 1, TOKS(["rope 1", "rope 2", "rope 3", "rope 4"], 60, step=.3), H("*several* ropes", 360, 150, at=1.6))),
    S("⚙️", "There's also a speed governor. If the car ever moves too fast, it trips.",
      B(0, 1, FLOW([("🛗", "too fast"), ("⚙️", "governor trips"), ("🛑", "brakes")], 60, step=.6), H("*speed governor*", 520, 140, at=2.0))),
    S("🛑", "That triggers safety brakes that clamp onto the guide rails, and stop the car.",
      B(0, 1, EMO("🛑", 40, 200), H("brakes *clamp the rails*", 330, 130, at=.4))),
    S("🎩", "Elisha Otis famously demonstrated this kind of safety brake back in eighteen fifty four, by cutting the rope while standing on the platform.",
      B(0, 1, NUM(1800, 1854, 60, "", label="Otis safety demo", size=240, dur=1.0), H("*cut the rope* on stage", 420, 130, at=1.4))),
))

# 2
T.append(topic(
    "how-traffic-signals-detect-cars", "How a traffic signal knows you're waiting",
    ("🚦", "The road knows", "you're waiting", "g", "How <u>smart signals</u> detect cars", ["wire loop", "metal", "cameras"]),
    "Ever noticed lines cut into the road before a signal? 🚦\n\nAt many smart junctions, a loop of wire is buried in the road. When a car's metal body stops above it, it changes the loop's magnetic properties, and the signal controller knows a vehicle is waiting. Other junctions use cameras or radar instead.",
    "#traffic #trafficsignal #engineering #smartcity #roads",
    S("🚦", "Ever noticed rectangle shaped lines cut into the road, just before a traffic signal? They're listening for you.",
      B(0, 1, EMO("🚦", 60, 220), H("the road *knows*", 400, 150, at=.6))),
    S("🔲", "At many smart junctions, a loop of wire is buried there. Electricity flows through it, creating a magnetic field.",
      B(0, 1, EMO("🔲", 40, 200), H("a *wire loop* underground", 330, 120, at=.4))),
    S("🚗", "When a car's metal body stops above it, it changes the loop's magnetic properties.",
      B(0, 1, FLOW([("🚗", "car stops"), ("🧲", "field changes"), ("📟", "detected")], 60, step=.6), H("*metal* changes it", 520, 140, at=2.0))),
    S("🟢", "The signal controller now knows a vehicle is waiting, and can change the lights sooner.",
      B(0, 1, VS(("no car", "*🔴*", "stays red", "r"), ("car waiting", "*🟢*", "turns sooner", "g"), 60))),
    S("📷", "Other junctions use cameras or radar instead. Either way, the signal is watching traffic, not just a timer.",
      B(0, 1, TILES([("🔲", "wire loops"), ("📷", "cameras"), ("📡", "radar")], 60, step=.4), H("*not* just a timer", 440, 140, at=1.4))),
))

# 3
T.append(topic(
    "how-cctv-sees-in-the-dark", "How CCTV cameras see in total darkness",
    ("🌙", "Pitch dark,", "camera still sees", "g", "How <u>night vision</u> CCTV works", ["infrared LEDs", "IR filter", "black & white"]),
    "How does a CCTV camera see in a pitch-dark room? 🌙\n\nIt lights the scene with infrared LEDs — light our eyes can't see, though you may spot a faint red glow. Camera sensors can see infrared. During the day a filter blocks IR for true colours; at night it moves away, which is why night footage turns black and white.",
    "#cctv #nightvision #security #camera #techexplained",
    S("🌙", "The room is pitch dark. You can't see anything. But the CCTV camera sees everything. How?",
      B(0, 1, EMO("🌙", 60, 220), H("*pitch dark*", 400, 160, at=.6))),
    S("🔴", "It lights the room with infrared LEDs. Light our eyes can't see. Sometimes you'll spot a faint red glow.",
      B(0, 1, SCATTER("🔴", [[300, 60], [420, 30], [540, 20], [660, 30], [780, 60]], 40, size=70), H("*infrared* light", 360, 150, at=1.2))),
    S("📷", "Camera sensors can see infrared. So the scene is bright to the camera, but dark to you.",
      B(0, 1, VS(("your eyes", "~⚫~", "darkness", "r"), ("the camera", "*⚪*", "lit up", "g"), 60))),
    S("🔁", "During the day, a small filter blocks infrared, for natural colours. At night, it moves out of the way.",
      B(0, 1, FLOW([("☀️", "day: filter on"), ("🌙", "night: filter off"), ("👁️", "sees IR")], 60, step=.6), H("you can hear it *click*", 520, 120, at=2.0))),
    S("⚫", "That's why night footage turns black and white. Infrared carries no colour information for the camera.",
      B(0, 1, EMO("🎞️", 40, 200), H("night = *black & white*", 330, 130, at=.4))),
))

# 4
T.append(topic(
    "how-fastag-works", "How FASTag pays your toll without stopping",
    ("🛣️", "The toll gate", "reads your windscreen", "g", "How <u>FASTag</u> works", ["RFID", "reader", "auto-debit"]),
    "How does the toll gate open without you paying anything? 🛣️\n\nFASTag is an RFID sticker on your windscreen. A reader at the toll plaza sends a radio signal, the tag replies with its unique ID, and the toll is auto-debited from the linked wallet or bank account. You get an SMS. FASTag became mandatory for vehicles at national highway toll plazas in February 2021.",
    "#fastag #toll #india #highway #rfid",
    S("🛣️", "You drive up to a toll plaza, the gate opens, and you never touched your wallet. Here's how FASTag works.",
      B(0, 1, EMO("🛣️", 60, 220), H("*no* stopping to pay", 400, 140, at=.6))),
    S("🏷️", "FASTag is an RFID sticker on your windscreen. Inside is a tiny chip and an antenna. No battery.",
      B(0, 1, TILES([("🔲", "tiny chip"), ("📶", "antenna"), ("🔋", "no battery")], 60, step=.4), H("an *RFID* sticker", 440, 140, at=1.4))),
    S("📡", "A reader at the toll lane sends a radio signal. It powers the tag, and the tag replies with its unique ID.",
      B(0, 1, FLOW([("📡", "reader"), ("🏷️", "tag wakes"), ("🔢", "sends ID")], 60, step=.6), H("radio *handshake*", 520, 140, at=2.0))),
    S("💸", "The toll is auto debited from the linked wallet or bank account, and you get an SMS.",
      B(0, 1, BUB("SMS", "₹ toll debited from your FASTag at XYZ plaza", 60, typed=False), H("*auto-debit*", 420, 160, at=1.2))),
    S("🇮🇳", "FASTag became mandatory at national highway toll plazas in February twenty twenty one. Keep it recharged and stuck firmly.",
      B(0, 1, CHK(["Keep balance topped up", "Stick it firmly", "Check SMS after tolls"], 80, step=1.0))),
))

# 5
T.append(topic(
    "how-airbags-inflate-so-fast", "How an airbag inflates faster than a blink",
    ("💥", "Faster than", "a blink", "g", "How <u>airbags</u> work", ["crash sensor", "gas", "milliseconds"]),
    "An airbag inflates in a few tens of milliseconds — faster than you can blink. 💥\n\nCrash sensors detect a sudden, violent slowdown. The control unit fires an inflator that rapidly produces gas and fills the bag. It then deflates through small vents to cushion you.\n\nAirbags are designed to work with seatbelts, not instead of them.",
    "#airbag #carsafety #cars #engineering #roadsafety",
    S("💥", "In a crash, an airbag fully inflates faster than you can blink. How is that even possible?",
      B(0, 1, EMO("💥", 60, 220), H("faster than a *blink*", 400, 140, at=.6))),
    S("📟", "Crash sensors in the car detect a sudden, violent slowdown. Much harder than any normal braking.",
      B(0, 1, VS(("hard braking", "*no*", "airbag stays", "g"), ("crash", "^fire!^", "airbag deploys", "a"), 60, size=170))),
    S("🧪", "The control unit fires an inflator. A chemical reaction or stored gas rapidly fills the bag.",
      B(0, 1, FLOW([("📟", "sensor"), ("🧪", "inflator fires"), ("🎈", "bag fills")], 60, step=.6), H("*gas*, instantly", 520, 150, at=2.0))),
    S("⏱️", "The whole thing takes a few tens of milliseconds. A blink takes around a hundred or more.",
      B(0, 1, LAB("time", 20), BARS([("Airbag", 30, "g"), ("Blink", 100, "a")], 100, show=False), H("*milliseconds*", 420, 150, at=1.4))),
    S("🪢", "Then it deflates through small vents, to cushion you. Airbags work with seatbelts, not instead of them.",
      B(0, 1, CHK(["Always wear a seatbelt", "Don't sit too close", "Kids in the back seat"], 80, step=1.0))),
))

# 6
T.append(topic(
    "how-planes-fly", "How a 400-tonne plane stays in the air",
    ("✈️", "How does", "400 tonnes fly?", "g", "How <u>planes fly</u>", ["wings", "lift", "thrust"]),
    "How does a 400-tonne plane stay up? ✈️\n\nEngines push the plane forward fast. The wings are shaped and tilted so they deflect huge amounts of air downward — and push the plane up in return. Air also moves faster over the top, lowering the pressure there. Together that's lift. More speed means more lift, which is why planes need long runways.",
    "#aviation #airplane #physics #science #engineering",
    S("✈️", "A big jet can weigh around four hundred tonnes at take off. So how does it stay in the air?",
      B(0, 1, NUM(0, 400, 60, " tonnes", label="big jet at take-off", size=220, dur=1.0), H("and it *flies*", 420, 150, at=1.4))),
    S("🔥", "First, the engines push the plane forward, fast. That's called thrust.",
      B(0, 1, EMO("🔥", 40, 200), H("*thrust*", 330, 170, at=.4))),
    S("🪽", "The wings are shaped and tilted so they deflect huge amounts of air downward. Push air down, and the plane gets pushed up.",
      B(0, 1, VS(("wing pushes", "*air ⬇️*", "down", "g"), ("air pushes", "*plane ⬆️*", "up", "g"), 60, size=150))),
    S("💨", "Air also moves faster over the curved top, lowering the pressure there. Together, that's lift.",
      B(0, 1, FLOW([("💨", "fast air on top"), ("⬇️", "lower pressure"), ("⬆️", "lift")], 60, step=.6), H("= *lift*", 520, 170, at=2.0))),
    S("🛫", "More speed means more lift. That's why planes race down long runways before they take off.",
      B(0, 1, LAB("lift", 20), BARS([("Slow taxi", 10, "a"), ("Take-off speed", 100, "g")], 100, show=False), H("speed = *lift*", 420, 150, at=1.4))),
))

# 7
T.append(topic(
    "how-washing-machines-spin-dry", "How a washing machine squeezes out water",
    ("🌀", "No squeezing,", "just spinning", "g", "How <u>spin dry</u> works", ["drum holes", "1000+ RPM", "outward force"]),
    "How does a washing machine get clothes almost dry without squeezing them? 🌀\n\nThe drum spins very fast — often over 1,000 rotations a minute in front loaders. Clothes are pressed against the drum wall, but water can escape through the small holes and gets flung out and drained away.\n\nHigher spin = drier clothes, but more wrinkles.",
    "#washingmachine #home #physics #lifehacks #science",
    S("🌀", "Clothes go in dripping, and come out almost dry. Nobody squeezed them. The secret is spin.",
      B(0, 1, EMO("🌀", 60, 220), H("just *spin*", 400, 160, at=.6))),
    S("⚡", "In the spin cycle, the drum spins very fast. Often over a thousand rotations a minute in front loaders.",
      B(0, 1, NUM(0, 1000, 60, "+ RPM", label="spin speed", size=220, dur=1.0), H("*very* fast", 420, 150, at=1.4))),
    S("👕", "Spinning pushes everything outward. Clothes get pressed against the drum wall.",
      B(0, 1, EMO("👕", 40, 200), H("pushed *outward*", 330, 150, at=.4))),
    S("💧", "But the drum has small holes. Water escapes through them, gets flung out, and is drained away.",
      B(0, 1, FLOW([("👕", "wet clothes"), ("🕳️", "drum holes"), ("🚿", "water out")], 60, step=.6), H("water *escapes*", 520, 150, at=2.0))),
    S("✅", "Higher spin means drier clothes, but more wrinkles. Use a lower spin for delicate fabrics.",
      B(0, 1, VS(("high spin", "*drier*", "more wrinkles", "g"), ("low spin", "^gentler^", "for delicates", "a"), 60, size=150))),
))

# 8
T.append(topic(
    "how-bone-conduction-headphones-work", "Headphones that play sound through your bones",
    ("🦴", "Hear music", "through your bones", "g", "How <u>bone conduction</u> works", ["cheekbones", "vibration", "ears open"]),
    "Some headphones don't go in or over your ears at all. 🦴\n\nBone conduction headphones rest on your cheekbones and vibrate. The vibrations travel through your skull bones straight to your inner ear, which turns them into sound. Your ears stay open, so runners and cyclists can still hear traffic.",
    "#headphones #boneconduction #audio #running #science",
    S("🦴", "Some headphones don't go in your ears, or over them. They play music through your bones.",
      B(0, 1, EMO("🦴", 60, 220), H("sound through *bones*", 400, 130, at=.6))),
    S("🎧", "Bone conduction headphones rest on your cheekbones, just in front of your ears.",
      B(0, 1, EMO("🎧", 40, 200), H("on your *cheekbones*", 330, 140, at=.4))),
    S("📳", "Instead of moving air like a speaker, they vibrate. The vibrations travel through your skull bones.",
      B(0, 1, VS(("normal", "^air^", "through ear canal", "a"), ("bone conduction", "*bone*", "through skull", "g"), 60, size=170))),
    S("🐚", "They reach your inner ear directly, which turns them into sound, just like it does with normal hearing.",
      B(0, 1, FLOW([("📳", "vibration"), ("🦴", "skull bones"), ("🐚", "inner ear")], 60, step=.6), H("straight to the *inner ear*", 520, 120, at=2.0))),
    S("🏃", "Your ears stay open, so runners and cyclists can still hear traffic around them.",
      B(0, 1, CHK(["Ears stay open", "Hear traffic", "Less bass than earbuds"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-weather-forecasts-are-made", "How weather forecasts are made",
    ("🌦️", "How do they know", "it'll rain tomorrow?", "g", "How <u>weather forecasts</u> work", ["satellites", "supercomputers", "probability"]),
    "How do forecasters know it will rain tomorrow? 🌦️\n\nThey collect millions of observations from satellites, weather balloons, ground stations, ships and planes. Supercomputers feed these into physics-based models that split the atmosphere into a 3D grid and simulate how it will change. Running many slightly different simulations shows how likely each outcome is — that's where \"70% chance of rain\" comes from.",
    "#weather #forecast #science #imd #climate",
    S("🌦️", "Tomorrow, seventy percent chance of rain. How do they know that?",
      B(0, 1, NUM(0, 70, 60, "%", label="chance of rain", size=240, dur=1.0), H("how do they *know*?", 420, 140, at=1.4))),
    S("🛰️", "First, millions of observations. From satellites, weather balloons, ground stations, ships and planes.",
      B(0, 1, TILES([("🛰️", "satellites"), ("🎈", "balloons"), ("📍", "stations"), ("✈️", "planes")], 60, step=.4, size=210))),
    S("🖥️", "Supercomputers feed this into physics based models. They split the atmosphere into a 3D grid, and simulate how it changes.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("the sky as a *3D grid*", 360, 130, at=1.4))),
    S("🔁", "They run many simulations, each starting slightly differently. If most show rain, the chance of rain is high.",
      B(0, 1, TOKS(["🌧️", "🌧️", "☀️", "🌧️", "🌧️", "🌧️", "☀️", "🌧️", "☁️", "🌧️"], 60, step=.15), H("many runs = a *probability*", 360, 120, at=1.8))),
    S("📅", "That's why forecasts for tomorrow are much more reliable than for ten days away.",
      B(0, 1, LAB("forecast reliability", 20), BARS([("Tomorrow", 90, "g"), ("In 5 days", 60, "a"), ("In 10 days", 30, "r")], 100, show=False), H("*closer* = better", 520, 140, at=1.4))),
))

# 10
T.append(topic(
    "how-phones-give-earthquake-alerts", "How your phone warns you before an earthquake hits",
    ("🌍", "Your phone can", "feel earthquakes", "g", "How <u>earthquake alerts</u> work", ["accelerometers", "network", "seconds early"]),
    "Your phone can warn you of strong shaking seconds before it arrives. 🌍\n\nAndroid's Earthquake Alerts System uses the accelerometers in millions of phones as tiny seismometers. When many phones in an area detect the first, faster earthquake waves at once, servers send alerts to phones further away. Radio signals travel much faster than seismic waves, giving a few seconds' warning. It launched in India in 2023.",
    "#earthquake #android #safety #science #india",
    S("🌍", "Your phone can warn you about strong earthquake shaking, a few seconds before it reaches you.",
      B(0, 1, EMO("🌍", 60, 220), H("seconds *before* it hits", 400, 130, at=.6))),
    S("📱", "Every phone has an accelerometer, a tiny sensor that feels movement. Millions of phones become a huge network of mini seismometers.",
      B(0, 1, SCATTER("📱", [[120, 60], [300, 140], [480, 40], [660, 150], [840, 60], [220, 260], [600, 280]], 40, size=70), H("millions of *sensors*", 400, 140, at=1.2))),
    S("〰️", "Earthquakes send out a fast, weaker wave first, then the slower, stronger shaking.",
      B(0, 1, VS(("first wave", "*fast*", "weaker", "g"), ("shaking", "^slower^", "stronger", "a"), 60, size=170))),
    S("📡", "When many phones in one area detect that first wave together, servers send alerts to phones further away. Radio is much faster than seismic waves.",
      B(0, 1, FLOW([("📱", "phones detect"), ("🖥️", "server confirms"), ("📢", "alerts sent")], 60, step=.6), H("radio *beats* the quake", 520, 120, at=2.0))),
    S("🇮🇳", "Android's Earthquake Alerts launched in India in twenty twenty three. When an alert comes: drop, cover, hold on.",
      B(0, 1, CHK(["Drop", "Cover", "Hold on"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-robot-vacuums-map-your-home", "How a robot vacuum maps your home",
    ("🤖", "It knows every", "room in your house", "g", "How <u>robot vacuums</u> navigate", ["lidar", "SLAM", "cliff sensors"]),
    "How does a robot vacuum know where it is? 🤖\n\nMany use a spinning laser sensor (lidar) or cameras to measure distances to walls and furniture. Software called SLAM builds a map while tracking the robot's own position on it. Infrared cliff sensors underneath stop it falling down stairs, and bump sensors handle what it missed.",
    "#robotvacuum #smarthome #robotics #lidar #technology",
    S("🤖", "Your robot vacuum cleans every room, then goes back to its dock. How does it know where it is?",
      B(0, 1, EMO("🤖", 60, 220), H("how does it *know*?", 400, 140, at=.6))),
    S("🔦", "Many have a spinning laser on top, called lidar. It measures the distance to walls and furniture all around.",
      B(0, 1, EMO("🔦", 40, 200), H("spinning *lidar*", 330, 150, at=.4))),
    S("🗺️", "Software called SLAM builds a map of your home, while tracking the robot's own position on that map.",
      B(0, 1, FLOW([("📏", "distances"), ("🗺️", "build map"), ("📍", "know position")], 60, step=.6), H("*SLAM*", 520, 170, at=2.0))),
    S("🪜", "Infrared cliff sensors underneath spot a drop, so it doesn't fall down the stairs.",
      B(0, 1, EMO("🪜", 40, 200), H("*cliff sensors*", 330, 150, at=.4))),
    S("💥", "And bump sensors handle anything it missed. Next time, it plans a smarter route.",
      B(0, 1, TILES([("🔦", "lidar"), ("🪜", "cliff sensors"), ("💥", "bump sensors")], 60, step=.4), H("*three* senses", 440, 150, at=1.4))),
))

# 12
T.append(topic(
    "how-tv-remotes-work", "See your TV remote's invisible light with your phone",
    ("📺", "Your remote shoots", "invisible light", "g", "How <u>TV remotes</u> work", ["infrared LED", "code", "camera trick"]),
    "Your TV remote talks to the TV with flashes of invisible light. 📺\n\nPress a button and an infrared LED at the front blinks a unique on-off code. A sensor on the TV reads the pattern and knows which button you pressed. Try this: point the remote at your phone camera and press a button — many cameras show the flashing light.\n\nIf you see nothing, the front camera often works better.",
    "#tvremote #infrared #science #lifehacks #techexplained",
    S("📺", "Your TV remote talks to your TV using flashes of light. You just can't see them.",
      B(0, 1, EMO("📺", 60, 220), H("*invisible* light", 400, 150, at=.6))),
    S("🔴", "At the front is an infrared LED. Press a button, and it blinks a unique on off code.",
      B(0, 1, TERM(["volume up : 1 0 1 1 0 0 1 0", "power     : 1 1 0 0 1 0 1 1"], 60, title="IR codes"), H("each button = a *code*", 440, 130, at=2.0))),
    S("📡", "A sensor on the TV reads that pattern, and knows exactly which button you pressed.",
      B(0, 1, FLOW([("🎮", "remote blinks"), ("📡", "TV sensor"), ("🔊", "volume up")], 60, step=.6), H("light *→* command", 520, 140, at=2.0))),
    S("📱", "Try this. Point the remote at your phone camera and press a button. Many cameras show the flashing light.",
      B(0, 1, EMO("📱", 40, 200), H("try the *camera trick*", 330, 130, at=.4))),
    S("✅", "If you see nothing, try the front camera. And if it flashes but the TV ignores it, the problem is the TV side.",
      B(0, 1, CHK(["Point at phone camera", "Try the front camera", "Flash = remote works"], 80, step=1.0))),
))

# 13
T.append(topic(
    "how-electric-kettles-switch-off", "How a kettle knows the water is boiling",
    ("🫖", "How does the kettle", "know it's boiling?", "g", "How <u>kettle auto-off</u> works", ["steam", "bimetal", "snap"]),
    "How does an electric kettle switch itself off right when the water boils? 🫖\n\nWhen water boils, steam travels down a small tube to a thermostat near the switch. Inside is a bimetallic disc — two metals that expand differently. When it gets hot enough, it snaps into a new shape and pushes the switch off. Click!",
    "#kettle #kitchenscience #physics #science #home",
    S("🫖", "Your kettle clicks off right when the water boils. No screen, no chip. So how does it know?",
      B(0, 1, EMO("🫖", 60, 220), H("how does it *know*?", 400, 140, at=.6))),
    S("💨", "When the water boils, steam is directed down a small channel, to a sensor near the switch.",
      B(0, 1, FLOW([("💧", "water boils"), ("💨", "steam channel"), ("🔘", "sensor")], 60, step=.6), H("follow the *steam*", 520, 140, at=2.0))),
    S("🔩", "The sensor is a bimetallic disc. Two metals bonded together, which expand by different amounts when heated.",
      B(0, 1, VS(("metal A", "*expands more*", "", "g"), ("metal B", "^expands less^", "", "a"), 60, size=110))),
    S("💥", "When it gets hot enough, the disc suddenly snaps into a new shape, and pushes the switch off.",
      B(0, 1, EMO("💥", 40, 200), H("*snap* = click", 330, 160, at=.4))),
    S("🔌", "No electronics needed. And it's why a kettle won't switch off properly if the lid is open.",
      B(0, 1, CHK(["Steam reaches the disc", "Disc snaps", "Lid closed = works best"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-calls-switch-between-towers", "How your call doesn't drop while you travel",
    ("📶", "Moving at 80 km/h,", "call doesn't drop", "g", "How <u>tower handover</u> works", ["cells", "signal strength", "handover"]),
    "How does your call keep going as you travel between towers? 📶\n\nMobile networks are divided into areas called cells, each served by a tower. Your phone constantly measures the signal from nearby towers and reports back. When another tower becomes stronger, the network hands your call over to it in a fraction of a second. That's called a handover.",
    "#mobilenetwork #telecom #4g #5g #techexplained",
    S("📶", "You're on a call in a car, moving fast, passing tower after tower. And the call doesn't drop. How?",
      B(0, 1, EMO("🚗", 60, 220), H("tower after *tower*", 400, 140, at=.6))),
    S("🗺️", "Mobile networks are split into areas called cells. Each cell is served by a tower.",
      B(0, 1, DOTS(9, 4, 60, at=.2), H("a map of *cells*", 340, 150, at=1.4))),
    S("📏", "Your phone constantly measures the signal from nearby towers, and reports it to the network.",
      B(0, 1, LAB("signal strength", 20), BARS([("Tower A", 70, "g"), ("Tower B", 45, "a")], 100, show=False), H("always *measuring*", 420, 140, at=1.4))),
    S("🔁", "When another tower becomes stronger, the network moves your call to it, in a fraction of a second. That's a handover.",
      B(0, 1, FLOW([("🗼", "tower A"), ("🔁", "handover"), ("🗼", "tower B")], 60, step=.6), H("*handover*", 520, 160, at=2.0))),
    S("🕳️", "Calls drop when there's no stronger tower to hand over to. Like tunnels, or gaps between cells.",
      B(0, 1, EMO("🕳️", 40, 200), H("drops = *no next tower*", 330, 130, at=.4))),
))

# 15
T.append(topic(
    "does-dark-mode-save-battery", "Does dark mode really save battery?",
    ("🌑", "Dark mode saves", "battery... sometimes", "a", "<u>Dark mode</u> and battery", ["OLED", "LCD", "brightness"]),
    "Does dark mode actually save battery? It depends on your screen. 🌑\n\nOn OLED screens, each pixel makes its own light, so black pixels are switched off and use almost no power — dark mode can save a noticeable amount, especially at high brightness. On LCD screens, the backlight stays on behind every pixel, so savings are minimal.",
    "#darkmode #battery #smartphone #oled #techtips",
    S("🌑", "Everyone says dark mode saves battery. The real answer is: it depends on your screen.",
      B(0, 1, EMO("🌓", 60, 220), H("it *depends*", 400, 160, at=.6))),
    S("📱", "On OLED screens, each pixel makes its own light. A black pixel is basically switched off.",
      B(0, 1, DOTS(10, 4, 60, at=.2), H("black = *off*", 340, 160, at=1.4))),
    S("🔋", "So on OLED, dark mode can save a noticeable amount of battery, especially at high brightness.",
      B(0, 1, LAB("power used · OLED", 20), BARS([("Light mode", 80, "a"), ("Dark mode", 45, "g")], 100, show=False), H("*real* savings", 420, 150, at=1.4))),
    S("💡", "But LCD screens have a backlight that stays on behind every pixel. Black still needs the light. Savings are tiny.",
      B(0, 1, VS(("OLED", "*saves*", "pixels switch off", "g"), ("LCD", "^barely^", "backlight stays on", "a"), 60, size=160))),
    S("🔍", "Check your phone's display type in its specs. And lowering brightness saves more than either.",
      B(0, 1, CHK(["Check: OLED or LCD?", "Dark mode on OLED", "Lower brightness"], 80, step=1.0))),
))

# 16
T.append(topic(
    "how-home-inverters-work", "How your home inverter keeps the fan running",
    ("🔋", "Power cut,", "fan keeps running", "g", "How a <u>home inverter</u> works", ["battery", "DC to AC", "switchover"]),
    "Power cut, but your fan keeps running? Thank the inverter. 🔋\n\nWhen mains power is on, the inverter charges a battery. When power goes, it instantly switches over and converts the battery's DC into 230V AC for your home. The switch happens in milliseconds, so most devices don't notice. Backup time depends on battery size and how much you run.",
    "#inverter #powercut #home #india #electricity",
    S("🔋", "Power cut. But the fan and lights keep running. Here's what your home inverter is doing.",
      B(0, 1, EMO("🔋", 60, 220), H("power cut, *no problem*", 400, 130, at=.6))),
    S("🔌", "When mains power is on, the inverter charges a big battery, and lets power pass straight to your home.",
      B(0, 1, FLOW([("🔌", "mains power"), ("🔋", "charges battery"), ("🏠", "home")], 60, step=.6), H("*charging* mode", 520, 150, at=2.0))),
    S("⚡", "The battery stores DC power. But your home runs on two hundred and thirty volt AC.",
      B(0, 1, VS(("battery", "^DC^", "12 V", "a"), ("home", "*AC*", "230 V", "g"), 60, size=200))),
    S("🔁", "When power goes, it switches over in milliseconds, and converts battery DC into AC for your home.",
      B(0, 1, FLOW([("🔋", "battery DC"), ("🔁", "inverter"), ("💡", "230 V AC")], 60, step=.6), H("*milliseconds*", 520, 150, at=2.0))),
    S("⏳", "Backup time depends on battery size, and what's running. Fans and LED lights last much longer than an iron or AC.",
      B(0, 1, LAB("backup time", 20), BARS([("Fan + LED lights", 90, "g"), ("TV + fridge", 45, "a"), ("Iron", 10, "r")], 100, show=False),
        H("load = *backup*", 520, 150, at=1.4))),
))

# 17
T.append(topic(
    "how-smoke-detectors-work", "How a smoke detector smells smoke",
    ("🚨", "How does it", "smell smoke?", "g", "How <u>smoke detectors</u> work", ["light beam", "scattering", "alarm"]),
    "How does a smoke detector \"smell\" smoke? 🚨\n\nMany use a photoelectric sensor: inside a dark chamber, an LED shines a beam that normally misses a light sensor. When smoke gets in, the particles scatter the light onto the sensor — and the alarm sounds.\n\nPress the test button monthly and replace batteries as the maker recommends.",
    "#smokedetector #firesafety #safety #science #home",
    S("🚨", "A smoke detector can't smell. So how does it notice smoke?",
      B(0, 1, EMO("🚨", 60, 220), H("it can't *smell*", 400, 150, at=.6))),
    S("🔦", "Many use light. Inside a dark chamber, an LED shines a beam that normally misses a light sensor.",
      B(0, 1, VS(("LED beam", "*➡️*", "goes straight", "g"), ("sensor", "^⚫^", "sees nothing", "a"), 60))),
    S("💨", "When smoke drifts in, the tiny particles scatter the light in all directions, and some hits the sensor.",
      B(0, 1, SCATTER("💨", [[200, 60], [400, 140], [600, 50], [800, 150], [500, 260]], 40, size=80), H("smoke *scatters* light", 400, 130, at=1.2))),
    S("📢", "The sensor sees light, and the alarm sounds. These are called photoelectric detectors.",
      B(0, 1, FLOW([("💨", "smoke"), ("🔦", "light scatters"), ("🚨", "alarm")], 60, step=.6), H("*photoelectric*", 520, 140, at=2.0))),
    S("✅", "Press the test button every month, and replace batteries as the maker recommends.",
      B(0, 1, CHK(["Test monthly", "Replace batteries", "Don't remove it for cooking"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-car-engines-work", "How a car engine works in 4 strokes",
    ("🚗", "Suck, squeeze,", "bang, blow", "g", "The <u>4-stroke engine</u>", ["intake", "compression", "power"]),
    "Most petrol car and bike engines repeat 4 steps thousands of times a minute. 🚗\n\n1) Intake: the piston moves down, sucking in air and fuel. 2) Compression: it moves up, squeezing the mix. 3) Power: a spark plug ignites it, the explosion pushes the piston down. 4) Exhaust: it moves up, pushing out burnt gases. Diesel engines skip the spark — compression alone ignites the fuel.",
    "#cars #engine #automobile #mechanical #engineering",
    S("🚗", "Inside your car or bike engine, four steps repeat thousands of times a minute. Suck, squeeze, bang, blow.",
      B(0, 1, TOKS(["suck", "squeeze", "bang", "blow"], 60, step=.4), H("*4 strokes*", 360, 170, at=1.6))),
    S("⬇️", "One, intake. The piston moves down, and sucks in air and fuel.",
      B(0, 1, H("1 · *INTAKE*", 60, 160), LAB("piston down · air + fuel in", 280, at=.4))),
    S("⬆️", "Two, compression. The piston moves up, squeezing the mix into a tiny space.",
      B(0, 1, H("2 · *COMPRESS*", 60, 160), LAB("piston up · mix squeezed", 280, at=.4))),
    S("💥", "Three, power. A spark plug ignites it. The explosion slams the piston down, and turns the crankshaft.",
      B(0, 1, H("3 · *POWER*", 60, 160), LAB("spark · bang · piston down", 280, at=.4))),
    S("💨", "Four, exhaust. The piston moves up, pushing out burnt gases. Diesel engines skip the spark. Squeezing alone ignites the fuel.",
      B(0, 1, H("4 · *EXHAUST*", 60, 160), LAB("piston up · gases out", 280, at=.4), H("_diesel: no spark needed_", 460, 80, at=1.2))),
))

# 19
T.append(topic(
    "how-phone-cameras-autofocus", "How your camera focuses in a split second",
    ("🎯", "Tap to focus.", "What happens?", "g", "How <u>autofocus</u> works", ["contrast", "phase detection", "lens moves"]),
    "Tap on your screen and the camera focuses instantly. How? 🎯\n\nA tiny motor moves the lens. Contrast-detection autofocus moves it back and forth until the image looks sharpest. Phase-detection compares light arriving from two sides of the lens, so it knows which way and how far to move — much faster. Many phones combine both, and some add laser or depth sensors.",
    "#camera #photography #smartphone #autofocus #techexplained",
    S("🎯", "Tap on the screen and your camera focuses instantly. Here's what happens in that split second.",
      B(0, 1, EMO("🎯", 60, 220), H("*tap* to focus", 400, 150, at=.6))),
    S("🔍", "Focusing means moving the lens slightly, closer to or further from the sensor. A tiny motor does that.",
      B(0, 1, VS(("near", "*lens ⬅️*", "", "g"), ("far", "*lens ➡️*", "", "g"), 60, size=160))),
    S("🔁", "Contrast detection moves the lens back and forth, until the image looks sharpest. Accurate, but it hunts.",
      B(0, 1, LAB("sharpness", 20), BARS([("Step 1", 30, "a"), ("Step 2", 70, "a"), ("Step 3", 95, "g"), ("Step 4", 60, "a")], 100, show=False))),
    S("⚡", "Phase detection compares light from two sides of the lens. It instantly knows which way to move, and how far.",
      B(0, 1, VS(("contrast", "^hunts^", "trial & error", "a"), ("phase", "*knows*", "direct jump", "g"), 60, size=170))),
    S("📏", "Many phones combine both. Some also use laser or depth sensors to measure distance.",
      B(0, 1, TILES([("🔁", "contrast"), ("⚡", "phase"), ("📏", "laser / depth")], 60, step=.4), H("*teamwork*", 440, 160, at=1.4))),
))

# 20
T.append(topic(
    "how-phones-know-which-way-is-up", "How your phone knows when you rotate it",
    ("🔄", "How does your phone", "know it's sideways?", "g", "Phone <u>motion sensors</u>", ["accelerometer", "gyroscope", "MEMS"]),
    "How does your screen know to rotate? 🔄\n\nPhones have tiny motion sensors etched into chips (MEMS). The accelerometer senses gravity's direction and movement, so it knows which way is down. The gyroscope senses rotation, for smooth gaming, AR and video stabilisation. Together they also power step counting and shake gestures.",
    "#smartphone #sensors #mems #gyroscope #techexplained",
    S("🔄", "Turn your phone sideways and the video goes full screen. How does it know which way is down?",
      B(0, 1, EMO("📱", 60, 220), H("which way is *down*?", 400, 140, at=.6))),
    S("🔬", "Your phone has tiny motion sensors, etched into chips. Their moving parts are microscopic. They're called MEMS.",
      B(0, 1, EMO("🔬", 40, 200), H("microscopic *MEMS*", 330, 150, at=.4))),
    S("⬇️", "The accelerometer senses gravity's pull, and any movement. So it always knows which way is down.",
      B(0, 1, VS(("upright", "*⬇️*", "portrait", "g"), ("sideways", "*⬅️*", "landscape", "g"), 60, size=170))),
    S("🌀", "The gyroscope senses rotation. That makes games, AR and video stabilisation smooth.",
      B(0, 1, TILES([("🎮", "games"), ("🕶️", "AR"), ("🎥", "stabilising")], 60, step=.4), H("the *gyroscope*", 440, 150, at=1.4))),
    S("👟", "Together, they also count your steps, and detect shake gestures.",
      B(0, 1, CHK(["Screen rotation", "Step counting", "Shake gestures", "Smooth video"], 80, step=.8))),
))

# 21
T.append(topic(
    "how-satellites-stay-in-orbit", "Why satellites don't fall down",
    ("🛰️", "Satellites are", "always falling", "g", "How <u>orbits</u> work", ["speed", "gravity", "free fall"]),
    "Why don't satellites fall down? Actually, they are falling — all the time. 🛰️\n\nA satellite moves sideways incredibly fast — about 7.8 km per second in low orbit. Gravity pulls it down, but by the time it falls, Earth's surface has curved away beneath it. So it keeps falling around the Earth instead of into it. That's an orbit.",
    "#space #satellite #physics #isro #science",
    S("🛰️", "Why don't satellites fall down? Here's the surprise. They are falling. All the time.",
      B(0, 1, EMO("🛰️", 60, 220), H("always *falling*", 400, 150, at=.6))),
    S("🏀", "Throw a ball, and it curves down to the ground. Throw it faster, and it lands further away.",
      B(0, 1, LAB("distance travelled", 20), BARS([("Slow throw", 15, "a"), ("Fast throw", 45, "a"), ("Rocket fast", 100, "g")], 100, show=False))),
    S("⚡", "Satellites in low orbit move sideways at about seven point eight kilometres every second.",
      B(0, 1, NUM(0, 7.8, 60, " km/s", dec=1, label="low-orbit speed", size=220, dur=1.0), H("*sideways* speed", 420, 140, at=1.4))),
    S("🌍", "Gravity pulls it down. But by the time it falls, Earth's surface has curved away beneath it.",
      B(0, 1, EMO("🌍", 40, 200), H("Earth *curves away*", 330, 140, at=.4))),
    S("🔁", "So it keeps falling around the Earth, instead of into it. That's an orbit. Too slow, and it would fall back.",
      B(0, 1, VS(("too slow", "~falls~", "back to Earth", "r"), ("just right", "*orbits*", "falls around", "g"), 60, size=160))),
))

# 22
T.append(topic(
    "how-thermal-cameras-see-heat", "What a thermal camera actually sees",
    ("🌡️", "Seeing heat,", "not light", "g", "How <u>thermal cameras</u> work", ["infrared", "warm objects", "no walls"]),
    "Thermal cameras don't need light at all — they see heat. 🌡️\n\nEverything warm gives off infrared radiation; warmer things give off more. A thermal sensor measures it and turns temperatures into colours. Firefighters use them to find people in smoke, and electricians to spot overheating wires.\n\nMyth: they can't see through walls — and they can't even see through ordinary glass.",
    "#thermalcamera #infrared #science #physics #technology",
    S("🌡️", "A thermal camera can find a person in total darkness, or thick smoke. Because it doesn't see light. It sees heat.",
      B(0, 1, EMO("🌡️", 60, 220), H("it sees *heat*", 400, 150, at=.6))),
    S("🔥", "Everything warm gives off infrared radiation. Warmer things give off more.",
      B(0, 1, LAB("infrared given off", 20), BARS([("Ice", 10, "a"), ("Room", 40, "a"), ("Human body", 70, "g"), ("Hot tea", 95, "r")], 100, show=False))),
    S("🎨", "A thermal sensor measures that infrared, and turns each temperature into a colour.",
      B(0, 1, FLOW([("🔥", "heat"), ("📷", "thermal sensor"), ("🎨", "colour map")], 60, step=.6), H("temperature *→* colour", 520, 120, at=2.0))),
    S("🚒", "Firefighters use them to find people in smoke. Electricians use them to spot overheating wires.",
      B(0, 1, TILES([("🚒", "firefighters"), ("⚡", "electricians"), ("🏠", "home leaks")], 60, step=.4), H("real *uses*", 440, 150, at=1.4))),
    S("🧱", "Myth: they can't see through walls. They can't even see through ordinary glass.",
      B(0, 1, VS(("walls", "~no~", "can't see through", "r"), ("glass", "~no~", "blocks it too", "r"), 60, size=200))),
))

# 23
T.append(topic(
    "how-escalators-work", "How an escalator's steps appear and disappear",
    ("🪜", "Where do", "the steps go?", "g", "How <u>escalators</u> work", ["chain loop", "two tracks", "handrail"]),
    "Where do escalator steps disappear to? 🪜\n\nThe steps are linked in one big loop, pulled by a chain driven by a motor. Each step has two pairs of wheels running on two separate tracks. Near the top and bottom, the tracks line up so the steps flatten into a walkway, then they flip and travel back underneath. The handrail is driven to move at about the same speed.",
    "#escalator #engineering #mechanical #science #howitworks",
    S("🪜", "Escalator steps appear from the floor, rise up, and vanish at the top. Where do they go?",
      B(0, 1, EMO("🪜", 60, 220), H("where do they *go*?", 400, 140, at=.6))),
    S("🔁", "The steps are linked in one giant loop, pulled by a chain, driven by a motor usually hidden at the top.",
      B(0, 1, FLOW([("⚙️", "motor"), ("⛓️", "chain"), ("🔁", "step loop")], 60, step=.6), H("one big *loop*", 520, 150, at=2.0))),
    S("🛤️", "Each step has two pairs of wheels, running on two separate tracks.",
      B(0, 1, VS(("front wheels", "*track 1*", "", "g"), ("back wheels", "*track 2*", "", "g"), 60, size=150))),
    S("➖", "Near the top and bottom, the tracks line up, so the steps flatten into a walkway. Then they flip, and travel back underneath.",
      B(0, 1, EMO("🔄", 40, 200), H("flatten, *flip*, return", 330, 130, at=.4))),
    S("✋", "The handrail is a separate loop, driven to move at about the same speed as the steps.",
      B(0, 1, CHK(["Hold the handrail", "Stand within the yellow lines", "Watch loose clothes"], 80, step=1.0))),
))

# 24
T.append(topic(
    "how-maglev-trains-float", "How maglev trains float on magnets",
    ("🚄", "A train that", "floats", "g", "How <u>maglev</u> trains work", ["magnets", "no wheels", "603 km/h"]),
    "Some trains don't touch the track at all. 🚄\n\nMaglev (magnetic levitation) trains use powerful magnets to lift the train a few centimetres above the guideway. Other magnets in the track switch on and off in sequence, pulling the train forward. With no wheel friction, they can go extremely fast — Japan's SCMaglev hit a record 603 km/h in 2015.",
    "#maglev #train #japan #engineering #physics",
    S("🚄", "Some trains don't touch the track at all. They float on magnets.",
      B(0, 1, EMO("🚄", 60, 220), H("they *float*", 400, 160, at=.6))),
    S("🧲", "Maglev means magnetic levitation. Powerful magnets lift the train a few centimetres above the guideway.",
      B(0, 1, EMO("🧲", 40, 200), H("*magnetic levitation*", 330, 130, at=.4))),
    S("➡️", "Magnets along the track switch on and off in sequence, pulling the train forward.",
      B(0, 1, TOKS(["🧲 on", "🧲 off", "🧲 on", "🧲 off", "➡️"], 60, step=.3), H("pulled *forward*", 360, 150, at=1.6))),
    S("🛞", "No wheels touching the rails means no rolling friction, and a very smooth ride.",
      B(0, 1, VS(("normal train", "^wheels^", "friction", "a"), ("maglev", "*floats*", "no wheel friction", "g"), 60, size=160))),
    S("🏁", "That's how Japan's SCMaglev reached a record six hundred and three kilometres per hour, in twenty fifteen.",
      B(0, 1, NUM(0, 603, 60, " km/h", label="SCMaglev record, 2015", size=240, dur=1.2), H("*world record*", 420, 150, at=1.6))),
))

# 25
T.append(topic(
    "how-ro-water-purifiers-work", "What an RO water purifier really does",
    ("💧", "RO purifier:", "what it removes", "g", "How <u>RO purifiers</u> work", ["membrane", "pressure", "waste water"]),
    "What does an RO water purifier actually do? 💧\n\nA pump pushes water at high pressure through a membrane with extremely tiny pores. Water passes; most dissolved salts and many contaminants are held back and flushed away as reject water. Most RO systems also have pre-filters and a UV or UF stage.\n\nRO wastes some water and removes minerals — it's most useful where tap water has high TDS. Get your water tested.",
    "#waterpurifier #ro #drinkingwater #health #india",
    S("💧", "Most Indian homes have an RO purifier. But what does RO actually do to your water?",
      B(0, 1, EMO("💧", 60, 220), H("what does *RO* do?", 400, 140, at=.6))),
    S("🧽", "First, pre filters catch sand, rust and some chemicals.",
      B(0, 1, FLOW([("🚰", "tap water"), ("🧽", "pre-filters"), ("💪", "pump")], 60, step=.6), H("*pre-filters* first", 520, 140, at=2.0))),
    S("🕸️", "Then a pump pushes water at high pressure through a membrane with extremely tiny pores. Water passes, most dissolved salts don't.",
      B(0, 1, VS(("passes", "*💧 water*", "clean side", "g"), ("held back", "~salts~", "flushed away", "r"), 60, size=150))),
    S("🚱", "The salts are flushed away with some water, called reject water. So RO wastes some water.",
      B(0, 1, EMO("🚱", 40, 200), H("*reject water*", 330, 150, at=.4), H("_reuse it for mopping or plants_", 520, 80, at=1.0))),
    S("🧪", "RO also removes minerals. It's most useful where tap water has high TDS. Get your water tested before choosing.",
      B(0, 1, CHK(["Test your water's TDS", "High TDS → RO helps", "Reuse reject water"], 80, step=1.0))),
))

# 26
T.append(topic(
    "why-led-bulbs-save-power", "Why LED bulbs use so little electricity",
    ("💡", "Same light,", "a fraction of the power", "g", "Why <u>LEDs</u> save power", ["heat", "efficiency", "lifespan"]),
    "Why does a ~9W LED give about the same light as an old 60W bulb? 💡\n\nOld incandescent bulbs make light by heating a thin wire until it glows — and most of the energy (around 90%) is wasted as heat. LEDs make light directly from electrons moving through a semiconductor, so much less is wasted. They also last many times longer.",
    "#led #electricity #savemoney #energy #science",
    S("💡", "An LED bulb of about nine watts gives roughly the same light as an old sixty watt bulb. How?",
      B(0, 1, VS(("old bulb", "^60 W^", "", "a"), ("LED", "*~9 W*", "", "g"), 60, size=200), H("same *light*", 560, 150, at=1.6))),
    S("🔥", "Old bulbs heat a thin wire until it glows. Most of the energy, around ninety percent, becomes heat, not light.",
      B(0, 1, NUM(0, 90, 60, "%", label="old bulb energy wasted as heat", size=240, dur=1.0, color="r"), H("a tiny *heater*", 420, 150, at=1.4))),
    S("⚛️", "LEDs make light directly, from electrons moving through a semiconductor. Very little is wasted as heat.",
      B(0, 1, FLOW([("⚡", "electricity"), ("⚛️", "LED chip"), ("💡", "light")], 60, step=.6), H("light *directly*", 520, 150, at=2.0))),
    S("⏳", "They also last many times longer than old bulbs.",
      B(0, 1, LAB("lifespan", 20), BARS([("Old bulb", 10, "a"), ("LED", 90, "g")], 100, show=False), H("lasts *much* longer", 420, 140, at=1.4))),
    S("💰", "Swapping your most used bulbs to LED is one of the easiest ways to cut your electricity bill.",
      B(0, 1, CHK(["Swap most-used bulbs first", "Check lumens, not watts", "Pick warm or cool white"], 80, step=1.0))),
))

# 27
T.append(topic(
    "how-pressure-cookers-cook-faster", "Why a pressure cooker cooks so fast",
    ("🍲", "Why dal cooks", "in 3 whistles", "g", "How <u>pressure cookers</u> work", ["pressure", "120°C", "whistle"]),
    "Why does dal cook so much faster in a pressure cooker? 🍲\n\nNormally water boils at 100°C, and can't get hotter. A pressure cooker seals in the steam, raising the pressure inside — and higher pressure raises water's boiling point to around 120°C. Hotter water cooks food faster. The whistle releases extra steam to keep pressure safe.\n\nAlways keep the vent and gasket clean.",
    "#pressurecooker #indiankitchen #cooking #physics #science",
    S("🍲", "Dal that takes an hour in a pot is ready in three whistles. What's the pressure cooker's secret?",
      B(0, 1, EMO("🍲", 60, 220), H("*3 whistles*", 400, 160, at=.6))),
    S("💧", "In an open pot, water boils at a hundred degrees, and can't get any hotter. Extra heat just makes more steam.",
      B(0, 1, NUM(0, 100, 60, "°C", label="open pot max", size=240, dur=1.0, color="a"), H("stuck at *100*", 420, 150, at=1.4))),
    S("🔒", "A pressure cooker seals the steam in. The pressure inside rises.",
      B(0, 1, EMO("🔒", 40, 200), H("steam *trapped*", 330, 150, at=.4))),
    S("🌡️", "Higher pressure raises water's boiling point, to around a hundred and twenty degrees. Hotter water cooks food faster.",
      B(0, 1, VS(("open pot", "^100°C^", "", "a"), ("cooker", "*~120°C*", "", "g"), 60, size=190))),
    S("🔔", "The whistle releases extra steam, to keep pressure safe. Always keep the vent and gasket clean.",
      B(0, 1, CHK(["Clean the vent", "Check the gasket", "Never force it open"], 80, step=1.0))),
))

# 28
T.append(topic(
    "how-airport-metal-detectors-work", "How airport metal detectors find your keys",
    ("🛂", "Why the gate", "beeps at your belt", "g", "How <u>metal detectors</u> work", ["magnetic pulses", "eddy currents", "body scanners"]),
    "Why does the airport gate beep at your belt buckle? 🛂\n\nWalk-through metal detectors send out pulses of magnetic field. When they hit metal, they create tiny electric currents in it — eddy currents — which produce their own magnetic field. The detector senses that echo and beeps. Many airports also use body scanners that use harmless millimetre waves.",
    "#airport #travel #security #physics #techexplained",
    S("🛂", "You walk through the airport gate and it beeps. Your belt buckle. How did it know?",
      B(0, 1, EMO("🛂", 60, 220), H("*beep*", 400, 170, at=.6))),
    S("🧲", "Walk through metal detectors send out rapid pulses of magnetic field.",
      B(0, 1, WAVE(60, "magnetic pulses", amp=55), H("invisible *pulses*", 360, 140, at=1.0))),
    S("⚡", "When those pulses hit metal, they create tiny electric currents inside it, called eddy currents.",
      B(0, 1, FLOW([("🧲", "pulse"), ("🔑", "hits metal"), ("⚡", "eddy currents")], 60, step=.6), H("*eddy currents*", 520, 140, at=2.0))),
    S("🔊", "Those currents make their own magnetic field. The detector senses that echo, and beeps.",
      B(0, 1, VS(("no metal", "*silent*", "no echo", "g"), ("metal", "^beep!^", "echo detected", "a"), 60, size=170))),
    S("🧍", "Many airports also use body scanners, which use harmless millimetre waves to spot hidden items.",
      B(0, 1, CHK(["Keys & coins in the tray", "Belt off if asked", "Phones out of pockets"], 80, step=1.0))),
))

# 29
T.append(topic(
    "how-parking-sensors-beep", "How car parking sensors know the distance",
    ("🅿️", "Beep... beep...", "beepbeepbeep", "g", "How <u>parking sensors</u> work", ["ultrasound", "echo", "time"]),
    "How do parking sensors know how close the wall is? 🅿️\n\nThe small circles on your bumper are ultrasonic sensors. They send out sound pulses too high-pitched for humans to hear, and time how long the echo takes to return — like a bat. Shorter time = closer object, so the beeps get faster.\n\nThin poles and low kerbs can still be missed, so keep checking mirrors.",
    "#cars #parking #sensors #driving #techexplained",
    S("🅿️", "Beep. Beep. Beep beep beep. How do parking sensors know exactly how close you are?",
      B(0, 1, EMO("🅿️", 60, 220), H("beep beep *beeeep*", 400, 140, at=.6))),
    S("⚪", "Those small circles on your bumper are ultrasonic sensors.",
      B(0, 1, TOKS(["⚪", "⚪", "⚪", "⚪"], 60, step=.3), H("*ultrasonic* sensors", 360, 140, at=1.4))),
    S("🦇", "They send out sound pulses, too high pitched for humans to hear, and listen for the echo. Just like a bat.",
      B(0, 1, FLOW([("🔊", "sound pulse"), ("🧱", "bounces off"), ("👂", "echo back")], 60, step=.6), H("like a *bat*", 520, 160, at=2.0))),
    S("⏱️", "They time how long the echo takes. Shorter time means a closer object, so the beeps get faster.",
      B(0, 1, LAB("beep speed", 20), BARS([("2 m away", 20, "g"), ("1 m away", 50, "a"), ("30 cm away", 95, "r")], 100, show=False), H("closer = *faster*", 520, 140, at=1.4))),
    S("👀", "Thin poles and low kerbs can still be missed. Keep checking your mirrors.",
      B(0, 1, CHK(["Keep sensors clean", "Watch thin poles", "Check mirrors too"], 80, step=1.0))),
))

# 30
T.append(topic(
    "how-lightning-conductors-work", "How a metal rod protects a building from lightning",
    ("⚡", "A metal rod", "vs lightning", "g", "How <u>lightning conductors</u> work", ["rod", "thick cable", "earth"]),
    "How does a simple metal rod protect a tall building from lightning? ⚡\n\nA lightning conductor is a metal rod at the highest point, connected by a thick conductor down to metal plates or rods buried in the ground. If lightning strikes the building, the current takes this easy path safely into the earth, instead of through walls and wiring. The idea dates back to Benjamin Franklin in the 1750s.\n\nDuring a storm, stay indoors and away from open ground.",
    "#lightning #physics #safety #monsoon #science",
    S("⚡", "Lightning carries enormous energy. Yet a simple metal rod can protect a tall building from it. How?",
      B(0, 1, EMO("⚡", 60, 220), H("a simple *metal rod*", 400, 140, at=.6))),
    S("🗼", "A lightning conductor is a metal rod fixed at the highest point of the building.",
      B(0, 1, EMO("🗼", 40, 200), H("at the *highest point*", 330, 130, at=.4))),
    S("🔌", "It's connected by a thick conductor, running down the outside, to metal plates or rods buried in the ground.",
      B(0, 1, FLOW([("🗼", "rod on top"), ("〰️", "thick cable"), ("🌍", "earth")], 60, step=.6), H("a path to the *ground*", 520, 130, at=2.0))),
    S("🛡️", "If lightning strikes, the current takes this easy path safely into the earth, instead of through walls and wiring.",
      B(0, 1, VS(("without", "~walls & wires~", "damage, fire", "r"), ("with", "*safe path*", "into the earth", "g"), 60, size=120))),
    S("🏠", "The idea dates back to Benjamin Franklin in the seventeen fifties. During a storm, stay indoors and away from open ground.",
      B(0, 1, CHK(["Stay indoors", "Avoid open ground", "Stay away from tall lone trees"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 30
