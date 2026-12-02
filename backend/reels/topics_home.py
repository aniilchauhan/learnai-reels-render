"""Learn AI Daily — How Your Home Works: 21 hand-written reels, paper-mint theme.

Everyday home technology and electrical safety, with Indian context. General information only — electrical
work should be done by a qualified electrician.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="paper-mint", header="LEARN AI DAILY · HOW YOUR HOME WORKS", end_tag="HOME TECH, EXPLAINED",
              end_line="Follow Learn AI Daily for one home tech fact every day.")
CTA_TAGS = "#learnai #hometech #homehacks"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "how-refrigerators-keep-cold", "Your fridge doesn't make cold. It moves heat.",
    ("🧊", "Your fridge", "moves heat", "g", "How a <u>fridge</u> works", ["refrigerant", "evaporate", "hot coils"]),
    "A fridge doesn't create cold — it moves heat out. 🧊\n\nA liquid called refrigerant flows through pipes inside the fridge. As it evaporates, it absorbs heat from the food compartment. A compressor then squeezes the gas, making it hot, and it releases that heat through coils at the back or sides. That's why the outside of a fridge feels warm. Leave a little space around it for air to flow.",
    "#refrigerator #hometech #science #kitchen #physics",
    S("🧊", "Your fridge doesn't make cold. It takes heat from inside, and dumps it outside.",
      B(0, 1, EMO("🧊", 60, 220), H("it *moves* heat", 400, 160, at=.6))),
    S("💧", "A special liquid, called refrigerant, flows through pipes inside the fridge.",
      B(0, 1, EMO("💧", 40, 200), H("*refrigerant*", 330, 170, at=.4))),
    S("🌬️", "As it evaporates, it absorbs heat from your food. Like sweat cooling your skin.",
      B(0, 1, FLOW([("🥗", "warm food"), ("💧", "refrigerant evaporates"), ("❄️", "cold inside")], 60, step=.6), H("*absorbs* heat", 520, 160, at=2.0))),
    S("🔥", "A compressor squeezes the gas, making it hot. That heat escapes through coils on the outside.",
      B(0, 1, VS(("inside", "*cold*", "heat taken", "g"), ("outside", "^warm^", "heat released", "a"), 60, size=150))),
    S("✅", "That's why the fridge feels warm outside. Leave space around it, so air can flow.",
      B(0, 1, CHK(["Evaporation absorbs heat", "Compressor + coils", "Leave space around it"], 80, step=1.0))),
))

# 2
T.append(topic(
    "how-mcb-trips", "Why the MCB trips, and what it's protecting",
    ("⚡", "Why your MCB", "trips", "g", "<u>MCB</u> explained", ["overload", "short circuit", "fire safety"]),
    "That small switch in your distribution board that \"trips\" is an MCB — Miniature Circuit Breaker. ⚡\n\nIt protects wiring from too much current. For overloads (too many appliances on one circuit), a strip inside heats up and bends to trip the switch. For a short circuit, a magnetic coil trips it almost instantly. If an MCB keeps tripping, don't force it on repeatedly — reduce the load or call an electrician.",
    "#mcb #electricalsafety #hometech #india #electrician",
    S("⚡", "The lights go off, and you find one switch flipped down in the board. That's your MCB, doing its job.",
      B(0, 1, EMO("⚡", 60, 220), H("the MCB *tripped*", 400, 150, at=.6))),
    S("🔌", "MCB means miniature circuit breaker. It stops too much current flowing through your wires.",
      B(0, 1, H("*MCB*", 60, 240), LAB("miniature circuit breaker", 340, at=.6))),
    S("🔥", "Too many appliances on one circuit? A strip inside heats up, bends, and trips the switch.",
      B(0, 1, VS(("overload", "*heat trip*", "a bit slower", "g"), ("short circuit", "*magnetic trip*", "instant", "g"), 60, size=115))),
    S("🧯", "Without it, overloaded wires could overheat, and start a fire.",
      B(0, 1, EMO("🧯", 40, 200), H("prevents *fires*", 330, 150, at=.4))),
    S("✅", "If it keeps tripping, don't keep forcing it on. Reduce the load, or call an electrician.",
      B(0, 1, CHK(["Protects your wiring", "Trips on overload/short", "Keeps tripping? Call electrician"], 80, step=1.0))),
))

# 3
T.append(topic(
    "why-earthing-matters", "What the third pin in your plug is for",
    ("🔌", "The 3rd pin", "saves lives", "g", "Why <u>earthing</u> matters", ["earth wire", "fault current", "safety"]),
    "The third, bigger pin on a plug is the earth pin. 🔌\n\nIt connects the metal body of an appliance to the ground through an earth wire. If a live wire inside touches the metal body because of a fault, current flows safely to earth instead of through you — and that usually trips the protection. That's why appliances with metal bodies, like irons, geysers and fridges, need properly earthed sockets. Get your earthing checked by an electrician.",
    "#earthing #electricalsafety #hometech #india #safety",
    S("🔌", "Why do some plugs have a third, bigger pin? It's there to protect your life.",
      B(0, 1, EMO("🔌", 60, 220), H("the *earth* pin", 400, 160, at=.6))),
    S("🌍", "It connects the metal body of an appliance to the ground, through an earth wire.",
      B(0, 1, FLOW([("🧲", "metal body"), ("〰️", "earth wire"), ("🌍", "ground")], 60, step=.6), H("a safe *path*", 520, 160, at=2.0))),
    S("⚠️", "If a fault makes the metal body live, current flows to earth, instead of through you.",
      B(0, 1, VS(("no earthing", "~through you~", "", "r"), ("with earthing", "*to ground*", "", "g"), 60, size=125))),
    S("🧺", "That's why irons, geysers and fridges need properly earthed sockets.",
      B(0, 1, TILES([("👕", "iron"), ("🚿", "geyser"), ("🧊", "fridge")], 60, step=.4), H("*metal* appliances", 440, 140, at=1.4))),
    S("✅", "Get your home's earthing checked by an electrician.",
      B(0, 1, CHK(["Third pin = earth", "Safe path for faults", "Check earthing"], 80, step=1.0))),
))

# 4
T.append(topic(
    "what-rccb-does", "The switch that can stop an electric shock",
    ("🛡️", "The switch that", "stops shocks", "g", "<u>RCCB</u> explained", ["leakage", "30 mA", "milliseconds"]),
    "An RCCB (or RCD) can switch off power in a fraction of a second if current leaks — for example, through a person. 🛡️\n\nIt constantly compares the current going out on the live wire with the current returning on the neutral. If they don't match, some current is leaking somewhere. A 30 mA RCCB is commonly recommended for protecting people. Press its \"Test\" button regularly to check it works.",
    "#rccb #electricalsafety #hometech #india #safety",
    S("🛡️", "An MCB protects your wires. But there's another switch designed to protect people. The RCCB.",
      B(0, 1, VS(("MCB", "*protects wires*", "", "g"), ("RCCB", "*protects people*", "", "g"), 60, size=110))),
    S("⚖️", "It constantly compares the current going out, with the current coming back.",
      B(0, 1, FLOW([("➡️", "current out"), ("⚖️", "compare"), ("⬅️", "current back")], 60, step=.6), H("they should *match*", 520, 140, at=2.0))),
    S("⚡", "If they don't match, current is leaking somewhere. Maybe through a person.",
      B(0, 1, EMO("⚡", 40, 200), H("*leakage* detected", 330, 150, at=.4))),
    S("⏱️", "It switches off in a fraction of a second. A thirty milliamp RCCB is commonly used for protecting people.",
      B(0, 1, H("*30 mA*", 60, 240), LAB("common for personal safety", 340, at=.6))),
    S("✅", "Press its test button regularly, to make sure it works.",
      B(0, 1, CHK(["Detects leakage", "Trips very fast", "Press 'Test' monthly"], 80, step=1.0))),
))

# 5
T.append(topic(
    "what-is-one-unit-of-electricity", "What '1 unit' on your electricity bill means",
    ("💡", "What is", "1 unit?", "g", "Electricity <u>units</u> explained", ["1 kWh", "watts × hours", "save more"]),
    "On your electricity bill, 1 unit = 1 kilowatt-hour (kWh). 💡\n\nIt's the energy used by a 1,000-watt appliance running for 1 hour. A 100 W device for 10 hours also uses 1 unit. To estimate any appliance: watts × hours ÷ 1,000 = units. For example, a 1,500 W AC running 8 hours uses about 12 units (less if the compressor cycles off). Big users are usually ACs, geysers, irons and heaters.",
    "#electricitybill #savemoney #hometech #india #energy",
    S("💡", "Your electricity bill says three hundred units. But what is one unit?",
      B(0, 1, EMO("💡", 60, 220), H("what is *1 unit*?", 400, 150, at=.6))),
    S("⚡", "One unit is one kilowatt hour. A thousand watt appliance, running for one hour.",
      B(0, 1, H("*1 unit = 1 kWh*", 60, 160), LAB("1,000 watts × 1 hour", 300, at=.6))),
    S("🧮", "To estimate: watts, times hours, divided by a thousand.",
      B(0, 1, TOKS(["watts", "×", "hours", "÷", "1000"], 60, step=.4), H("= *units*", 380, 170, at=2.0))),
    S("❄️", "A fifteen hundred watt AC, running eight hours, uses about twelve units. Less if the compressor cycles off.",
      B(0, 1, VS(("10 W LED, 10 h", "*0.1*", "unit", "g"), ("1.5 kW AC, 8 h", "*~12*", "units", "a"), 60, size=150))),
    S("✅", "The big users are usually ACs, geysers, irons and heaters.",
      B(0, 1, CHK(["1 unit = 1 kWh", "W × h ÷ 1000", "Watch big appliances"], 80, step=1.0))),
))

# 6
T.append(topic(
    "bldc-fans-save-power", "Why BLDC fans use half the electricity",
    ("🌀", "Fans that use", "half the power", "g", "<u>BLDC</u> fans explained", ["~30 W vs ~75 W", "magnets", "remote"]),
    "A BLDC (brushless DC) ceiling fan can use roughly half the electricity of a regular fan. 🌀\n\nTypical regular ceiling fans use around 70–75 W at full speed, while many BLDC fans use around 28–35 W. They use permanent magnets and electronic control instead of the less efficient induction motor. They also run longer on an inverter. They cost more upfront, so savings are biggest where fans run many hours a day.",
    "#bldcfan #savemoney #energy #hometech #india",
    S("🌀", "Fans run almost all day in many Indian homes. A different motor can cut their electricity use by about half.",
      B(0, 1, EMO("🌀", 60, 220), H("*half* the power", 400, 150, at=.6))),
    S("⚡", "A typical regular ceiling fan uses around seventy to seventy five watts. Many BLDC fans use around thirty.",
      B(0, 1, BARS([("Regular fan", 75, "a"), ("BLDC fan", 32, "g")], 60, show=False), H("watts at *full speed*", 380, 140, at=1.0))),
    S("🧲", "BLDC means brushless DC. It uses permanent magnets and electronic control. Much more efficient.",
      B(0, 1, VS(("regular", "^induction^", "motor", "a"), ("BLDC", "*magnets*", "+ electronics", "g"), 60, size=140))),
    S("🔋", "They also run longer on an inverter, and often come with a remote.",
      B(0, 1, TILES([("💰", "lower bills"), ("🔋", "inverter-friendly"), ("📱", "remote")], 60, step=.4))),
    S("✅", "They cost more upfront. Savings are biggest where fans run many hours a day.",
      B(0, 1, CHK(["~Half the power", "Magnet motor", "Best for long use"], 80, step=1.0))),
))

# 7
T.append(topic(
    "geyser-safety-features", "The safety parts inside your geyser",
    ("🚿", "Inside your", "geyser", "g", "<u>Geyser</u> safety", ["thermostat", "safety valve", "don't leave on"]),
    "A geyser (electric water heater) has built-in safety parts. 🚿\n\nA thermostat switches the heating element off when water reaches the set temperature. A cut-out stops heating if the thermostat fails and it overheats. A pressure-release (safety) valve lets out pressure if it builds up too much. Tips: use a properly earthed socket, get it serviced, don't block the valve, and switch it off when not needed — to save power, too.",
    "#geyser #homesafety #hometech #winter #india",
    S("🚿", "Your geyser heats water under pressure. These hidden parts keep it safe.",
      B(0, 1, EMO("🚿", 60, 220), H("hidden *safety* parts", 400, 140, at=.6))),
    S("🌡️", "A thermostat switches the heater off when water reaches the set temperature.",
      B(0, 1, H("1. *Thermostat*", 60, 170), LAB("stops at set temperature", 300, at=.6))),
    S("🛑", "A safety cut out stops heating, if the thermostat fails and it overheats.",
      B(0, 1, H("2. *Safety cut-out*", 60, 160), LAB("backup protection", 300, at=.6))),
    S("💨", "And a pressure release valve lets out pressure, if it builds up too much.",
      B(0, 1, H("3. *Safety valve*", 60, 170), LAB("releases extra pressure", 300, at=.6))),
    S("✅", "Use an earthed socket, get it serviced, never block the valve, and switch it off when not needed.",
      B(0, 1, CHK(["Earthed socket", "Regular service", "Switch off after use"], 80, step=1.0))),
))

# 8
T.append(topic(
    "bee-star-ratings", "What the star label on appliances means",
    ("⭐", "What do the stars", "on ACs mean?", "g", "<u>BEE star</u> labels", ["efficiency", "more stars", "compare yearly units"]),
    "The star label on ACs, fridges and other appliances in India comes from the Bureau of Energy Efficiency (BEE). ⭐\n\nMore stars means more energy-efficient compared with others in the same category — so lower electricity bills over time. The label also shows estimated yearly energy use in units (kWh), which is often the most useful number to compare. Star rating standards are updated over time, so check the label's validity year.",
    "#bee #starrating #savemoney #appliances #india",
    S("⭐", "That star label on ACs and fridges isn't decoration. It can save you money for years.",
      B(0, 1, H("*★★★★★*", 60, 170), LAB("bee star label", 300, at=.6))),
    S("🏛️", "It comes from India's Bureau of Energy Efficiency, called BEE.",
      B(0, 1, EMO("🏛️", 40, 200), H("*BEE* certified", 330, 160, at=.4))),
    S("⚡", "More stars means more energy efficient, compared with others in the same category.",
      B(0, 1, BARS([("1 star", 100, "a"), ("3 star", 80, "g"), ("5 star", 60, "g")], 60, show=False), H("yearly *electricity* (illustrative)", 380, 110, at=1.0))),
    S("🔢", "The label also shows estimated yearly energy use, in units. Compare that number.",
      B(0, 1, VS(("look at", "*stars*", "", "g"), ("also compare", "*kWh/year*", "", "g"), 60, size=110))),
    S("📅", "Standards get updated over time. So check the label's validity year too.",
      B(0, 1, CHK(["More stars = efficient", "Compare yearly units", "Check validity year"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-pin-tumbler-locks-work", "How a key actually opens a lock",
    ("🔑", "How does a key", "open a lock?", "g", "<u>Pin tumbler</u> locks", ["pins", "shear line", "right key"]),
    "Most door locks use a pin tumbler design. 🔑\n\nInside the lock are spring-loaded pairs of pins that block the cylinder from turning. When you insert the right key, its cuts push each pin pair to exactly the right height, so the gap between them lines up with the edge of the cylinder — the \"shear line\". Now the cylinder can turn. A wrong key leaves at least one pin blocking it.",
    "#locks #howitworks #hometech #security #engineering",
    S("🔑", "Ever wondered what happens inside a lock when you turn the key?",
      B(0, 1, EMO("🔐", 60, 220), H("inside a *lock*", 400, 160, at=.6))),
    S("📌", "Inside are spring loaded pairs of pins. They block the cylinder from turning.",
      B(0, 1, TOKS(["📌", "📌", "📌", "📌", "📌"], 60, step=.3), H("pins *block* it", 360, 160, at=1.6))),
    S("🗝️", "The right key's cuts push each pin pair to exactly the right height.",
      B(0, 1, EMO("🗝️", 40, 200), H("each pin, *just right*", 330, 140, at=.4))),
    S("📏", "Now every gap between the pins lines up with the cylinder's edge, called the shear line. And it turns.",
      B(0, 1, VS(("wrong key", "~blocked~", "pins misaligned", "r"), ("right key", "*turns*", "shear line clear", "g"), 60, size=140))),
    S("✅", "One pin out of place, and the lock won't turn.",
      B(0, 1, CHK(["Spring-loaded pins", "Key sets each height", "Aligned = unlocked"], 80, step=1.0))),
))

# 10
T.append(topic(
    "how-toilet-cistern-float-valve-works", "How a flush tank knows when to stop filling",
    ("🚽", "How the tank", "knows it's full", "g", "The <u>float valve</u>", ["float rises", "valve closes", "no electronics"]),
    "Your flush tank knows when to stop filling — without any electronics. 🚽\n\nA float sits on the water. When you flush, the water level drops, the float drops, and its arm opens a valve to let water in. As the tank refills, the float rises and gradually pushes the valve closed. If a tank keeps running, the float or valve may need adjusting or replacing. The same idea is used in overhead tank float valves.",
    "#plumbing #howitworks #hometech #physics #homehacks",
    S("🚽", "Your flush tank refills and stops at just the right level. No sensors, no electricity.",
      B(0, 1, EMO("🚽", 60, 220), H("no *electronics*", 400, 150, at=.6))),
    S("🎈", "The secret is a float, sitting on the water.",
      B(0, 1, EMO("🎈", 40, 200), H("a simple *float*", 330, 160, at=.4))),
    S("⬇️", "When you flush, the water drops. The float drops. And its arm opens a valve to let water in.",
      B(0, 1, FLOW([("🚽", "flush"), ("⬇️", "float drops"), ("🚰", "valve opens")], 60, step=.6), H("*refilling*", 520, 170, at=2.0))),
    S("⬆️", "As the tank fills, the float rises, and gradually pushes the valve closed.",
      B(0, 1, VS(("float low", "*valve open*", "", "g"), ("float high", "*valve shut*", "", "g"), 60, size=130))),
    S("✅", "Tank keeps running? The float or valve may need adjusting. Overhead tank float valves work the same way.",
      B(0, 1, CHK(["Float tracks water level", "Arm controls valve", "Pure mechanics"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-vacuum-flasks-work", "How a flask keeps tea hot and water cold",
    ("☕", "Hot stays hot,", "cold stays cold", "g", "How a <u>vacuum flask</u> works", ["vacuum gap", "shiny walls", "tight lid"]),
    "A vacuum flask keeps drinks hot or cold by blocking the three ways heat travels. ☕\n\nIt has two walls with a vacuum between them — with almost no air, heat can't easily pass by conduction or convection. The walls are often shiny, which reduces heat lost as radiation. A tight lid stops heat escaping from the top. The same design keeps cold drinks cold — it just slows heat moving in either direction.",
    "#thermos #physics #science #howitworks #hometech",
    S("☕", "A flask keeps tea hot for hours. And keeps cold water cold. How does it know which?",
      B(0, 1, VS(("tea", "*stays hot*", "", "g"), ("water", "*stays cold*", "", "g"), 60, size=140))),
    S("🌡️", "It doesn't know. It just blocks heat from moving, in either direction.",
      B(0, 1, EMO("🌡️", 40, 200), H("blocks heat *both ways*", 330, 130, at=.4))),
    S("⬜", "It has two walls, with a vacuum between them. Without air, heat can't easily travel across.",
      B(0, 1, FLOW([("☕", "inner wall"), ("⬜", "vacuum"), ("🧴", "outer wall")], 60, step=.6), H("a *vacuum* gap", 520, 160, at=2.0))),
    S("✨", "The walls are often shiny, to reduce heat lost as radiation. And a tight lid seals the top.",
      B(0, 1, TILES([("⬜", "vacuum"), ("✨", "shiny walls"), ("🔒", "tight lid")], 60, step=.4), H("*three* defences", 440, 150, at=1.4))),
    S("✅", "Conduction, convection, radiation. A flask fights all three.",
      B(0, 1, CHK(["Vacuum gap", "Reflective walls", "Sealed lid"], 80, step=1.0))),
))

# 12
T.append(topic(
    "why-lpg-smells", "LPG has no smell. So why can you smell a leak?",
    ("🔥", "LPG has", "no smell", "r", "Why <u>gas leaks</u> smell", ["added odour", "early warning", "what to do"]),
    "LPG (cooking gas) naturally has almost no smell. 🔥\n\nA strong-smelling chemical (usually ethyl mercaptan) is added on purpose, so you can notice a leak quickly. If you smell gas: don't switch any electrical switches on or off, don't light a flame, turn off the regulator, open doors and windows, leave the area and call your gas agency's emergency number (1906 in India).",
    "#lpg #gassafety #homesafety #india #kitchen",
    S("🔥", "Cooking gas has almost no smell of its own. That rotten egg smell is added, on purpose.",
      B(0, 1, EMO("👃", 60, 220), H("the smell is *added*", 400, 140, at=.6))),
    S("🧪", "A strong smelling chemical, usually ethyl mercaptan, is mixed in. So you notice a leak fast.",
      B(0, 1, H("*ethyl mercaptan*", 60, 150), LAB("an added warning smell", 300, at=.6))),
    S("🚫", "If you smell gas: don't switch any lights or switches on or off. Don't light anything.",
      B(0, 1, TILES([("💡", "no switches"), ("🔥", "no flame"), ("📱", "call outside")], 60, step=.4), H("*no sparks*", 440, 160, at=1.4))),
    S("🪟", "Turn off the regulator. Open doors and windows. And leave the area.",
      B(0, 1, FLOW([("🔧", "regulator off"), ("🪟", "open windows"), ("🚶", "leave")], 60, step=.6), H("act *calmly*", 520, 160, at=2.0))),
    S("📞", "Call your gas agency's emergency number. In India, it's one nine zero six.",
      B(0, 1, H("*1906*", 60, 240), LAB("lpg emergency, india", 340, at=.6))),
))

# 13
T.append(topic(
    "how-smart-plugs-work", "How a smart plug makes any device 'smart'",
    ("🔌", "Make any device", "smart", "g", "<u>Smart plugs</u> explained", ["Wi-Fi relay", "schedules", "energy tracking"]),
    "A smart plug turns a normal device into one you can control from your phone. 🔌\n\nInside is a small Wi-Fi (or other wireless) chip and a relay — an electrically controlled switch. Your app or voice assistant sends a command, and the relay turns power on or off. You can set schedules, and some plugs track energy use. Check the plug's rating matches the appliance — heavy loads like geysers or ACs may need higher-rated models.",
    "#smartplug #smarthome #iot #hometech #tech",
    S("🔌", "A small plug can make an ordinary fan, lamp or kettle controllable from your phone.",
      B(0, 1, EMO("🔌", 60, 220), H("any device, *smart*", 400, 140, at=.6))),
    S("📶", "Inside is a tiny Wi Fi chip, and a relay. An electrically controlled switch.",
      B(0, 1, VS(("brain", "*Wi-Fi chip*", "", "g"), ("muscle", "*relay*", "on / off", "g"), 60, size=140))),
    S("📱", "Your app or voice assistant sends a command. The relay clicks the power on or off.",
      B(0, 1, FLOW([("📱", "app / voice"), ("📶", "Wi-Fi"), ("🔌", "relay switches")], 60, step=.6), H("*click*", 520, 180, at=2.0))),
    S("⏰", "You can set schedules. And some plugs track how much energy a device uses.",
      B(0, 1, TILES([("⏰", "schedules"), ("📊", "energy use"), ("🗣️", "voice control")], 60, step=.4))),
    S("⚠️", "Check the plug's rating. Heavy loads like geysers or ACs may need higher rated models.",
      B(0, 1, CHK(["Wi-Fi + relay", "Schedules & tracking", "Match the rating"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-hepa-air-purifiers-work", "How an air purifier cleans your air",
    ("🌫️", "How air purifiers", "trap pollution", "g", "<u>HEPA</u> filters explained", ["fibre maze", "PM2.5", "room size"]),
    "Most home air purifiers use a HEPA filter. 🌫️\n\nA fan pulls air through a dense mat of very fine fibres. Particles get trapped as they bump into and stick to the fibres. True HEPA filters are designed to capture at least 99.97% of particles at 0.3 microns — a size that's hard to catch — and do even better on larger and smaller ones. Choose a purifier rated for your room size (check its CADR), keep windows closed while it runs, and replace filters on time.",
    "#airpurifier #pollution #pm25 #delhi #health",
    S("🌫️", "On a high pollution day, an air purifier can clean your room's air. Here's how.",
      B(0, 1, EMO("🌫️", 60, 220), H("cleaning *indoor* air", 400, 140, at=.6))),
    S("🌀", "A fan pulls air through a dense mat of very fine fibres. That's the HEPA filter.",
      B(0, 1, FLOW([("🌫️", "dirty air"), ("🧱", "HEPA filter"), ("🌬️", "cleaner air")], 60, step=.6), H("a *fibre* maze", 520, 160, at=2.0))),
    S("🕸️", "Particles bump into the fibres and stick. Like insects caught in a web.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("particles *stick*", 420, 150, at=1.0))),
    S("🔬", "True HEPA filters are designed to capture at least ninety nine point nine seven percent of particles at point three microns.",
      B(0, 1, NUM(0, 99.97, 60, "%", dec=2, label="at 0.3 microns, true hepa", size=200, dur=1.2))),
    S("✅", "Pick one rated for your room size, keep windows closed while it runs, and replace filters on time.",
      B(0, 1, CHK(["Match room size (CADR)", "Windows closed", "Change filters on time"], 80, step=1.0))),
))

# 15
T.append(topic(
    "how-voltage-stabilisers-work", "What a voltage stabiliser actually does",
    ("⚡", "Why your AC", "needs a stabiliser", "g", "<u>Voltage stabilisers</u>", ["fluctuations", "steady output", "auto cut-off"]),
    "In many areas, mains voltage goes up and down. ⚡\n\nA voltage stabiliser measures incoming voltage and uses a transformer with multiple taps (switched by relays or electronics) to boost low voltage or reduce high voltage, keeping output close to the normal level. Many also cut off power if voltage goes dangerously high or low. Many newer inverter ACs and fridges have a wide built-in voltage range — check the manual before buying a stabiliser.",
    "#stabilizer #ac #electricity #hometech #india",
    S("⚡", "When the lights dim and brighten, your voltage is fluctuating. That can stress appliances.",
      B(0, 1, WAVE(120, "fluctuating voltage", amp=70), H("*unsteady* power", 440, 150, at=1.0))),
    S("📏", "A stabiliser measures the incoming voltage, all the time.",
      B(0, 1, EMO("📏", 40, 200), H("always *measuring*", 330, 150, at=.4))),
    S("🔁", "If it's low, it boosts it. If it's high, it reduces it. Using a transformer with multiple taps.",
      B(0, 1, VS(("low voltage", "*boost ↑*", "", "g"), ("high voltage", "*reduce ↓*", "", "g"), 60, size=140))),
    S("🛑", "Many also cut off power if the voltage gets dangerously high or low.",
      B(0, 1, FLOW([("⚡", "measure"), ("🔁", "correct"), ("🛑", "cut off if extreme")], 60, step=.6), H("*protection*", 520, 170, at=2.0))),
    S("📘", "Many newer inverter ACs and fridges handle a wide voltage range. Check the manual before buying one.",
      B(0, 1, CHK(["Measures voltage", "Boosts or reduces", "Check if you need it"], 80, step=1.0))),
))

# 16
T.append(topic(
    "mixer-grinder-overload-button", "The hidden reset button on your mixer",
    ("🔘", "Mixer stopped?", "Press this", "g", "The <u>overload protector</u>", ["overheat", "cool down", "reset button"]),
    "Mixer grinder suddenly stopped mid-use? It may not be broken. 🔘\n\nMany mixers have an overload protector — usually a small button underneath. If the motor gets overloaded (too much food, too little liquid, or running too long), it cuts power to protect the motor from burning. Unplug it, let it cool for a few minutes, reduce the load, then press the reset button. If it keeps tripping, get it checked.",
    "#mixergrinder #kitchenhacks #homehacks #india #appliances",
    S("🔘", "Your mixer suddenly stops in the middle of grinding. Don't panic. It may just be protecting itself.",
      B(0, 1, EMO("🔘", 60, 220), H("not *broken*", 400, 160, at=.6))),
    S("🔥", "Many mixers have an overload protector. It cuts power when the motor overheats.",
      B(0, 1, FLOW([("🥘", "heavy load"), ("🔥", "motor heats"), ("🛑", "power cut")], 60, step=.6), H("*self-protection*", 520, 150, at=2.0))),
    S("🥜", "Causes: too much food, too little liquid, or running it too long at once.",
      B(0, 1, TILES([("🥜", "overfilled"), ("💧", "too dry"), ("⏱️", "run too long")], 60, step=.4), H("common *causes*", 440, 150, at=1.4))),
    S("❄️", "Unplug it. Let it cool for a few minutes. Then press the small reset button, usually underneath.",
      B(0, 1, VS(("step 1", "*unplug & cool*", "", "g"), ("step 2", "*press reset*", "underneath", "g"), 60, size=110))),
    S("✅", "Reduce the load and grind in short bursts. If it keeps tripping, get it checked.",
      B(0, 1, CHK(["Unplug, cool down", "Press reset", "Grind in short bursts"], 80, step=1.0))),
))

# 17
T.append(topic(
    "how-kitchen-chimneys-work", "How a kitchen chimney removes smoke and oil",
    ("🍳", "How a kitchen", "chimney works", "g", "<u>Kitchen chimneys</u>", ["suction", "baffle filter", "ducting"]),
    "A kitchen chimney pulls smoke, oil and smells away from your cooking. 🍳\n\nA motor-driven fan creates suction. Filters trap grease: baffle filters use curved metal plates that make oily air change direction, so heavier oil particles separate out; mesh filters trap grease in layers of mesh. Ducted chimneys send the air outside; ductless ones filter and recirculate it. Clean filters regularly — a greasy filter reduces suction.",
    "#kitchenchimney #indiankitchen #hometech #cooking #homehacks",
    S("🍳", "Tadka smoke filling the kitchen? A chimney's job is to pull it away, along with the oil.",
      B(0, 1, EMO("🍳", 60, 220), H("bye bye *smoke*", 400, 160, at=.6))),
    S("🌀", "A motor driven fan creates suction above the stove.",
      B(0, 1, EMO("🌀", 40, 200), H("strong *suction*", 330, 160, at=.4))),
    S("〰️", "Baffle filters use curved metal plates. Oily air has to turn sharply, so the heavier oil separates out.",
      B(0, 1, VS(("baffle", "*curved plates*", "oil separates", "g"), ("mesh", "*layers of mesh*", "traps grease", "g"), 60, size=110))),
    S("🏠", "Ducted chimneys send the air outside. Ductless ones filter it, and push it back into the room.",
      B(0, 1, FLOW([("🍳", "stove"), ("🧱", "filter"), ("🏠", "outside / back in")], 60, step=.6), H("ducted vs *ductless*", 520, 140, at=2.0))),
    S("🧽", "Clean the filters regularly. A greasy filter reduces suction.",
      B(0, 1, CHK(["Fan creates suction", "Filters trap oil", "Clean filters often"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-solar-water-heaters-work", "Hot water from the sun, without electricity",
    ("☀️", "Hot water", "with zero power", "g", "<u>Solar water heaters</u>", ["absorb heat", "hot rises", "insulated tank"]),
    "A solar water heater can heat water using only sunlight. ☀️\n\nWater (or a fluid) flows through tubes or panels that absorb sunlight — often evacuated glass tubes that trap heat. As water warms up, it becomes lighter and naturally rises into an insulated storage tank above, while cooler water sinks down to be heated. This natural circulation is called a thermosiphon — no pump needed. Many systems have an electric backup for cloudy days.",
    "#solarwaterheater #solar #renewableenergy #hometech #india",
    S("☀️", "Some rooftops make hot water all day, without using any electricity.",
      B(0, 1, EMO("☀️", 60, 220), H("free *hot water*", 400, 150, at=.6))),
    S("🧪", "Water flows through tubes or panels that absorb sunlight. Often glass tubes that trap heat.",
      B(0, 1, DOTS(10, 4, 60, at=.2), H("*absorb* sunlight", 400, 150, at=1.0))),
    S("⬆️", "Warm water is lighter, so it rises into an insulated tank above. Cooler water sinks down to get heated.",
      B(0, 1, VS(("warm water", "*rises ↑*", "to the tank", "g"), ("cool water", "*sinks ↓*", "to the tubes", "g"), 60, size=125))),
    S("🔁", "This natural loop is called a thermosiphon. No pump needed.",
      B(0, 1, FLOW([("☀️", "heat"), ("⬆️", "rise"), ("🫙", "store")], 60, step=.6), H("*thermosiphon*", 520, 160, at=2.0))),
    S("☁️", "Many systems also have an electric backup, for cloudy days.",
      B(0, 1, CHK(["Absorbs sunlight", "Hot water rises", "Electric backup"], 80, step=1.0))),
))

# 19
T.append(topic(
    "what-silica-gel-packets-do", "What those 'Do not eat' packets are for",
    ("📦", "'Do not eat'", "packets explained", "g", "<u>Silica gel</u> explained", ["absorbs moisture", "protects goods", "keep from kids"]),
    "Those little \"Do not eat\" packets in shoe boxes and gadgets contain silica gel. 📦\n\nSilica gel is full of tiny pores that soak up moisture from the air, keeping products dry and helping prevent mould, rust and damage. It's not considered very toxic, but it's a choking hazard and shouldn't be eaten — keep packets away from children and pets. You can reuse them in camera bags, toolboxes or with documents.",
    "#silicagel #lifehacks #homehacks #science #funfacts",
    S("📦", "Every new shoe box and gadget has a little packet that says do not eat. What's inside?",
      B(0, 1, EMO("📦", 60, 220), H("\"do not *eat*\"", 400, 160, at=.6))),
    S("🫧", "It's silica gel. Little beads full of tiny pores.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("*silica gel*", 420, 160, at=1.0))),
    S("💧", "Those pores soak up moisture from the air. Keeping products dry.",
      B(0, 1, TILES([("🍄", "no mould"), ("🔩", "no rust"), ("👟", "no damp smell")], 60, step=.4), H("stays *dry*", 440, 160, at=1.4))),
    S("⚠️", "It's not very toxic, but it's a choking hazard. Keep it away from children and pets.",
      B(0, 1, EMO("⚠️", 40, 200), H("keep from *kids*", 330, 150, at=.4))),
    S("♻️", "Reuse them in camera bags, toolboxes, or with important documents.",
      B(0, 1, CHK(["Absorbs moisture", "Don't eat it", "Reuse it"], 80, step=1.0))),
))

# 20
T.append(topic(
    "electronic-fan-regulators-save-power", "Does slowing your fan save electricity?",
    ("🎚️", "Does slow fan", "save power?", "g", "<u>Fan regulators</u> explained", ["old resistive", "electronic", "it depends"]),
    "Does turning your fan to a lower speed save electricity? It depends on the regulator. 🎚️\n\nOld resistive regulators reduce speed by turning extra electricity into heat in the regulator — so savings at low speed are small. Electronic (step-type) regulators control the power supplied to the motor more efficiently, so lower speeds genuinely use less electricity. BLDC fans with their own controllers are more efficient still.",
    "#fan #savemoney #electricity #hometech #india",
    S("🎚️", "Turning your fan to speed two saves electricity, right? Not always.",
      B(0, 1, EMO("🎚️", 60, 220), H("not *always*", 400, 160, at=.6))),
    S("🔥", "Old resistive regulators slow the fan by turning extra electricity into heat. That's why they feel warm.",
      B(0, 1, VS(("old regulator", "^wastes heat^", "small savings", "a"), ("electronic", "*real savings*", "", "g"), 60, size=115))),
    S("⚡", "Electronic regulators control the power to the motor more efficiently. So lower speed really uses less.",
      B(0, 1, BARS([("Speed 5", 100, "g"), ("Speed 3", 65, "g"), ("Speed 1", 35, "g")], 60, show=False), H("*less* at low speed", 380, 140, at=1.0))),
    S("🧲", "BLDC fans with their own controllers are more efficient still.",
      B(0, 1, EMO("🧲", 40, 200), H("*BLDC* even better", 330, 150, at=.4))),
    S("✅", "So if your regulator is old and gets warm, an upgrade can help.",
      B(0, 1, CHK(["Resistive: small savings", "Electronic: real savings", "BLDC: best"], 80, step=1.0))),
))

# 21
T.append(topic(
    "ac-at-24-degrees", "Why 24°C is the smart AC setting",
    ("🌡️", "Why set your AC", "at 24°C?", "g", "The <u>24°C</u> AC rule", ["each degree counts", "BEE advice", "use a fan"]),
    "Setting your AC very low doesn't cool the room much faster — it mostly makes it work harder for longer. 🌡️\n\nIndia's Bureau of Energy Efficiency (BEE) has recommended 24°C as the default setting for ACs. Every degree you raise the temperature can noticeably reduce electricity use — BEE has cited about 6% per degree. Use a ceiling fan with the AC to feel cooler at a higher setting, keep doors and windows closed, and clean filters regularly.",
    "#ac #savemoney #energy #summer #india",
    S("🌡️", "Setting your AC to sixteen degrees doesn't cool the room much faster. It just works harder.",
      B(0, 1, VS(("16°C", "^works harder^", "", "a"), ("24°C", "*efficient*", "", "g"), 60, size=120))),
    S("🏛️", "India's Bureau of Energy Efficiency has recommended twenty four degrees as the default AC setting.",
      B(0, 1, H("*24°C*", 60, 240), LAB("bee recommended default", 340, at=.6))),
    S("💡", "Every degree higher can noticeably cut electricity use. BEE has cited about six percent per degree.",
      B(0, 1, NUM(0, 6, 60, "%", label="saving per degree, bee estimate", size=240, dur=1.0))),
    S("🌀", "Run a ceiling fan with the AC. You'll feel cooler at a higher setting.",
      B(0, 1, FLOW([("❄️", "AC at 24°C"), ("🌀", "+ fan"), ("😌", "feels cool")], 60, step=.6), H("the *combo*", 520, 160, at=2.0))),
    S("✅", "Keep doors and windows closed, and clean the AC filters regularly.",
      B(0, 1, CHK(["Set ~24°C", "Use a fan too", "Clean filters"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
