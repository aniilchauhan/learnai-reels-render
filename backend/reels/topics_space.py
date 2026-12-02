"""Learn AI Daily — Space & Universe: 21 hand-written reels, dark theme.

Mind-blowing but well-established facts about space. Figures are rounded and hedged.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · SPACE", end_tag="SPACE, EXPLAINED",
              end_line="Follow Learn AI Daily for one space fact every day.")
CTA_TAGS = "#learnai #space #astronomy"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "how-big-is-the-sun", "About 1.3 million Earths could fit inside the Sun",
    ("☀️", "1.3 million Earths", "fit inside the Sun", "g", "How big is the <u>Sun</u>?", ["volume", "99.8% of mass", "a normal star"]),
    "About 1.3 million Earths could fit inside the Sun. ☀️\n\nThe Sun holds about 99.8% of all the mass in our solar system — every planet, moon and asteroid together is just the leftover 0.2%. And yet, compared with other stars, the Sun is pretty average.",
    "#sun #solarsystem #space #science #astronomy",
    S("☀️", "If the Sun were a hollow ball, how many Earths could you fit inside? The answer is wild.",
      B(0, 1, EMO("☀️", 60, 220), H("how many *Earths*?", 400, 150, at=.6))),
    S("🌍", "About one point three million Earths, by volume.",
      B(0, 1, NUM(0, 1.3, 60, " million", dec=1, label="Earths inside the Sun", size=220, dur=1.0), H("by *volume*", 420, 150, at=1.4))),
    S("⚖️", "The Sun holds about ninety nine point eight percent of all the mass in our solar system.",
      B(0, 1, LAB("mass of the solar system", 20), BARS([("The Sun", 99.8, "g"), ("Everything else", 0.2, "a")], 100, show=False), H("*99.8%*", 420, 160, at=1.4))),
    S("🪐", "Every planet, moon and asteroid together makes up just the leftover point two percent.",
      B(0, 1, TILES([("🪐", "planets"), ("🌕", "moons"), ("☄️", "asteroids")], 60, step=.4), H("just *0.2%*", 440, 150, at=1.4))),
    S("⭐", "And yet, compared with many other stars, our Sun is pretty average sized.",
      B(0, 1, CHK(["1.3 million Earths", "99.8% of the mass", "An average star"], 80, step=1.0))),
))

# 2
T.append(topic(
    "sunlight-is-8-minutes-old", "The sunlight you see is 8 minutes old",
    ("⏱️", "You're seeing", "the Sun's past", "g", "<u>Sunlight</u> takes 8 minutes", ["150 million km", "speed of light", "8 min 20 s"]),
    "The sunlight hitting you right now left the Sun about 8 minutes and 20 seconds ago. ⏱️\n\nThe Sun is roughly 150 million km away, and light travels at about 300,000 km per second. So you always see the Sun as it was a little over 8 minutes ago. If it suddenly vanished, we wouldn't know for about 8 minutes.",
    "#sun #light #space #physics #astronomy",
    S("⏱️", "The sunlight touching your skin right now is about eight minutes old.",
      B(0, 1, EMO("⏱️", 60, 220), H("*8 minutes* old", 400, 150, at=.6))),
    S("📏", "The Sun is about a hundred and fifty million kilometres away.",
      B(0, 1, NUM(0, 150, 60, " million km", label="Earth to Sun", size=190, dur=1.0), H("*far* away", 420, 160, at=1.4))),
    S("⚡", "Light travels at about three hundred thousand kilometres every second. The fastest thing there is.",
      B(0, 1, NUM(0, 300000, 60, " km/s", label="speed of light", size=190, dur=1.0), H("the *fastest*", 420, 160, at=1.4))),
    S("🧮", "Divide the distance by the speed, and you get about eight minutes and twenty seconds.",
      B(0, 1, H("*8 min 20 s*", 60, 200), LAB("sunlight travel time", 320, at=.6))),
    S("🤯", "So you always see the Sun as it was in the past. If it vanished, we wouldn't know for eight minutes.",
      B(0, 1, CHK(["150 million km", "300,000 km/s", "≈ 8 min 20 s"], 80, step=1.0))),
))

# 3
T.append(topic(
    "looking-at-stars-is-looking-back-in-time", "Every star you see is a message from the past",
    ("✨", "Stars are", "messages from the past", "g", "<u>Light-years</u> explained", ["distance", "old light", "time machine"]),
    "When you look at the stars, you're looking back in time. ✨\n\nA light-year is the distance light travels in a year — about 9.5 trillion km. Many stars you can see are dozens to thousands of light-years away, so their light left them long ago. You're seeing them as they were when that light set out. Telescopes use this to see the early universe.",
    "#stars #lightyear #space #astronomy #science",
    S("✨", "Every star you see at night is a message from the past. Some of them are very old messages.",
      B(0, 1, SCATTER("✨", [[120, 60], [300, 140], [480, 40], [660, 150], [840, 60], [220, 260], [620, 270]], 40, size=70), H("messages from the *past*", 400, 120, at=1.2))),
    S("📏", "A light year is the distance light travels in one year. About nine and a half trillion kilometres.",
      B(0, 1, NUM(0, 9.5, 60, " trillion km", dec=1, label="one light-year", size=180, dur=1.0), H("a *distance*, not time", 420, 120, at=1.4))),
    S("⭐", "Many stars you can see are dozens to thousands of light years away.",
      B(0, 1, LAB("light-years away", 20), BARS([("Nearby star", 5, "g"), ("Typical bright star", 30, "a"), ("Distant star", 90, "a")], 100, show=False), H("*very* far", 520, 150, at=1.4))),
    S("⏳", "So their light left them long ago. You're seeing each star as it was when that light set out.",
      B(0, 1, VS(("you see", "*then*", "old light", "g"), ("the star is", "^now^", "may have changed", "a"), 60, size=170))),
    S("🔭", "Big telescopes use this to look at the early universe. Distance is a time machine.",
      B(0, 1, CHK(["Light-year = distance", "Old light", "Telescopes see the past"], 80, step=1.0))),
))

# 4
T.append(topic(
    "venus-day-longer-than-year", "On Venus, a day is longer than a year",
    ("🪐", "A day longer", "than a year", "g", "Weird <u>Venus</u>", ["243-day day", "225-day year", "spins backwards"]),
    "On Venus, one day is longer than one year. 🪐\n\nVenus takes about 243 Earth days to spin once on its axis, but only about 225 Earth days to orbit the Sun. And it spins backwards compared with most planets, so on Venus the Sun would rise in the west and set in the east.",
    "#venus #planets #space #astronomy #solarsystem",
    S("🪐", "There's a planet where one day lasts longer than one year. It's our neighbour, Venus.",
      B(0, 1, EMO("🪐", 60, 220), H("a day *> a year*", 400, 150, at=.6))),
    S("🔄", "Venus spins incredibly slowly. One full spin takes about two hundred and forty three Earth days.",
      B(0, 1, NUM(0, 243, 60, " days", label="one Venus spin", size=240, dur=1.0), H("one *day*", 420, 160, at=1.4))),
    S("☀️", "But one trip around the Sun takes only about two hundred and twenty five Earth days.",
      B(0, 1, LAB("in Earth days", 20), BARS([("Venus day ~243", 100, "g"), ("Venus year ~225", 93, "a")], 100, show=False), H("day *longer* than year", 420, 120, at=1.4))),
    S("↩️", "And it spins backwards compared with most planets.",
      B(0, 1, VS(("Earth", "*↻*", "most planets", "g"), ("Venus", "^↺^", "backwards", "a"), 60, size=200))),
    S("🌅", "So on Venus, the Sun would rise in the west, and set in the east.",
      B(0, 1, CHK(["Day: ~243 Earth days", "Year: ~225 Earth days", "Sun rises in the west"], 80, step=1.0))),
))

# 5
T.append(topic(
    "neutron-star-teaspoon", "A teaspoon of neutron star weighs a billion tonnes",
    ("🥄", "1 teaspoon", "= a billion tonnes", "g", "What is a <u>neutron star</u>?", ["collapsed star", "city-sized", "super dense"]),
    "A teaspoon of neutron star material would weigh around a billion tonnes on Earth. 🥄\n\nWhen a massive star runs out of fuel and explodes as a supernova, its core can collapse into a neutron star — more mass than the Sun squeezed into a ball roughly the size of a city. Atoms are crushed so tightly that matter is mostly packed neutrons.",
    "#neutronstar #space #astronomy #physics #science",
    S("🥄", "One teaspoon of this stuff would weigh around a billion tonnes. It comes from a dead star.",
      B(0, 1, NUM(0, 1, 60, " billion tonnes", label="one teaspoon", size=170, dur=1.0), H("in a *teaspoon*", 420, 150, at=1.4))),
    S("💥", "When a massive star runs out of fuel, it explodes as a supernova.",
      B(0, 1, EMO("💥", 40, 200), H("*supernova*", 330, 170, at=.4))),
    S("🌀", "Its core can collapse into a neutron star. More mass than our Sun, squeezed into a ball about the size of a city.",
      B(0, 1, VS(("mass", "*> the Sun*", "", "g"), ("size", "^~a city^", "", "a"), 60, size=150))),
    S("⚛️", "Atoms are crushed so tightly that matter becomes mostly packed neutrons. That's where the name comes from.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("packed *neutrons*", 360, 150, at=1.4))),
    S("🤯", "Some neutron stars spin hundreds of times a second, sending out beams like cosmic lighthouses.",
      B(0, 1, CHK(["Collapsed star core", "City-sized", "Insanely dense"], 80, step=1.0))),
))

# 6
T.append(topic(
    "first-photo-of-a-black-hole", "How we photographed a black hole",
    ("🕳️", "We took a photo", "of a black hole", "g", "The first <u>black hole image</u>", ["2019", "M87*", "Earth-sized telescope"]),
    "In April 2019, scientists revealed the first image of a black hole. 🕳️\n\nA black hole's gravity is so strong that not even light can escape. The Event Horizon Telescope linked radio telescopes around the world to act like one Earth-sized telescope, and captured the glowing ring of hot gas around the black hole in galaxy M87, about 55 million light-years away. The dark centre is its shadow.",
    "#blackhole #eht #space #astronomy #science",
    S("🕳️", "A black hole traps everything, even light. So how did we take a photo of one?",
      B(0, 1, EMO("🕳️", 60, 220), H("photo of the *invisible*", 400, 130, at=.6))),
    S("🌀", "A black hole's gravity is so strong that nothing, not even light, can escape once it crosses the edge.",
      B(0, 1, EMO("🌀", 40, 200), H("not even *light* escapes", 330, 130, at=.4))),
    S("📡", "The Event Horizon Telescope linked radio telescopes around the world, to act like one Earth sized telescope.",
      B(0, 1, SCATTER("📡", [[120, 60], [320, 140], [520, 50], [720, 150], [900, 60]], 40, size=80), H("an *Earth-sized* telescope", 400, 120, at=1.2))),
    S("🔥", "It captured the glowing ring of hot gas around the black hole in galaxy M eighty seven, about fifty five million light years away.",
      B(0, 1, NUM(0, 55, 60, " million ly", label="distance to M87*", size=200, dur=1.0), H("a ring of *fire*", 420, 150, at=1.4))),
    S("⚫", "The dark centre is its shadow. The image was revealed in April twenty nineteen.",
      B(0, 1, CHK(["April 2019", "Telescopes worldwide", "Ring + shadow"], 80, step=1.0))),
))

# 7
T.append(topic(
    "moon-footprints-last-millions-of-years", "Footprints on the Moon could last millions of years",
    ("👣", "Moon footprints", "could last millions of years", "g", "Why <u>Moon footprints</u> last", ["no wind", "no water", "slow erosion"]),
    "The astronauts' footprints on the Moon are probably still there. 👣\n\nThe Moon has almost no atmosphere, so there's no wind or rain to wear them away. The only slow erosion comes from tiny micrometeorites and solar radiation. Scientists think the footprints could last for millions of years.",
    "#moon #apollo #space #science #astronomy",
    S("👣", "The footprints astronauts left on the Moon over fifty years ago are probably still there. Here's why.",
      B(0, 1, EMO("👣", 60, 220), H("*still* there", 400, 160, at=.6))),
    S("🌬️", "On Earth, wind and rain erase footprints in hours or days.",
      B(0, 1, TILES([("🌬️", "wind"), ("🌧️", "rain"), ("🌊", "water")], 60, step=.4), H("Earth *erases* fast", 440, 140, at=1.4))),
    S("🌕", "But the Moon has almost no atmosphere. No wind, no rain, no flowing water.",
      B(0, 1, VS(("Earth", "^wind + rain^", "", "a"), ("Moon", "*none*", "", "g"), 60, size=150))),
    S("☄️", "The only slow erosion comes from tiny micrometeorites and radiation from the Sun.",
      B(0, 1, EMO("☄️", 40, 200), H("*very* slow erosion", 330, 140, at=.4))),
    S("⏳", "So scientists think those footprints could last for millions of years.",
      B(0, 1, CHK(["No wind or rain", "Tiny meteorite wear", "Millions of years"], 80, step=1.0))),
))

# 8
T.append(topic(
    "why-space-is-silent", "Why space is completely silent",
    ("🔇", "In space, no one", "can hear you", "g", "Why <u>space is silent</u>", ["sound needs air", "vacuum", "radio"]),
    "Space is silent. 🔇\n\nSound is a vibration that travels by bumping molecules into each other — through air, water or solids. Space is nearly a vacuum, with almost no molecules to carry those vibrations, so explosions in space would make no sound. Astronauts talk using radio, which is light-like electromagnetic waves that don't need air.",
    "#space #physics #sound #science #astronomy",
    S("🔇", "In movies, space battles are loud. In real space, you'd hear absolutely nothing.",
      B(0, 1, EMO("🔇", 60, 220), H("total *silence*", 400, 150, at=.6))),
    S("🌊", "Sound is a vibration that travels by bumping molecules into each other. Through air, water, or solids.",
      B(0, 1, FLOW([("🔊", "vibration"), ("⚪⚪⚪", "molecules bump"), ("👂", "your ear")], 60, step=.6), H("sound needs *stuff*", 520, 140, at=2.0))),
    S("🌌", "Space is nearly a vacuum. Almost no molecules to carry the vibration.",
      B(0, 1, VS(("air", "*🔊*", "carries sound", "g"), ("vacuum", "~🔇~", "nothing to carry", "r"), 60))),
    S("💥", "So even a huge explosion in space would make no sound at all.",
      B(0, 1, EMO("💥", 40, 200), H("a *silent* explosion", 330, 140, at=.4))),
    S("📻", "Astronauts talk using radio. Radio waves are electromagnetic, like light, and don't need air.",
      B(0, 1, CHK(["Sound needs molecules", "Space is a vacuum", "Radio works anyway"], 80, step=1.0))),
))

# 9
T.append(topic(
    "iss-16-sunrises-a-day", "Astronauts see 16 sunrises every day",
    ("🌅", "16 sunrises", "every day", "g", "Life on the <u>ISS</u>", ["90-min orbit", "28,000 km/h", "400 km up"]),
    "Astronauts on the International Space Station see about 16 sunrises and 16 sunsets every day. 🌅\n\nThe ISS orbits about 400 km above Earth at roughly 28,000 km/h, going around the planet about every 90 minutes. So it passes from day to night and back again around 16 times in 24 hours. Astronauts stick to a regular schedule and use window covers to sleep.",
    "#iss #space #astronaut #nasa #science",
    S("🌅", "Astronauts on the International Space Station see about sixteen sunrises every single day.",
      B(0, 1, NUM(0, 16, 60, "", label="sunrises per day", size=260, dur=1.0), H("*every* day", 420, 160, at=1.4))),
    S("🛰️", "The station orbits about four hundred kilometres above Earth.",
      B(0, 1, EMO("🛰️", 40, 200), H("*400 km* up", 330, 160, at=.4))),
    S("⚡", "At roughly twenty eight thousand kilometres per hour. Fast enough to circle Earth in about ninety minutes.",
      B(0, 1, NUM(0, 28000, 60, " km/h", label="orbital speed", size=200, dur=1.0), H("one lap in *~90 min*", 420, 130, at=1.4))),
    S("🔁", "So it crosses from day to night and back again around sixteen times in twenty four hours.",
      B(0, 1, TOKS(["☀️", "🌑", "☀️", "🌑", "☀️", "🌑"], 60, step=.25), H("day, night, *repeat*", 360, 140, at=1.6))),
    S("😴", "Astronauts keep a regular schedule based on Earth time, and use window covers to sleep.",
      B(0, 1, CHK(["~400 km high", "~90 min per orbit", "~16 sunrises a day"], 80, step=1.0))),
))

# 10
T.append(topic(
    "astronauts-grow-taller-in-space", "Astronauts grow taller in space",
    ("📏", "Astronauts get", "taller in space", "g", "Why <u>astronauts grow</u>", ["spine stretches", "a few cm", "temporary"]),
    "Astronauts can grow a few centimetres taller in space. 📏\n\nOn Earth, gravity squeezes the discs between the bones of your spine. In microgravity, those discs expand and the spine stretches out, so astronauts can grow up to about 3% taller. It's temporary — back on Earth, gravity squeezes them back to normal height within months, and the stretch can cause back pain.",
    "#astronaut #space #humanbody #science #nasa",
    S("📏", "Astronauts come back from space a little taller. Then they shrink again.",
      B(0, 1, EMO("📏", 60, 220), H("*taller* in space", 400, 150, at=.6))),
    S("🌍", "On Earth, gravity constantly squeezes the soft discs between the bones of your spine.",
      B(0, 1, EMO("🌍", 40, 200), H("gravity *squeezes*", 330, 150, at=.4))),
    S("🛰️", "In microgravity, those discs expand, and the spine stretches out.",
      B(0, 1, VS(("on Earth", "^squeezed^", "", "a"), ("in space", "*stretched*", "", "g"), 60, size=110))),
    S("📐", "Astronauts can grow up to about three percent taller. A few centimetres.",
      B(0, 1, NUM(0, 3, 60, "%", label="up to", size=260, dur=1.0), H("a few *cm*", 420, 160, at=1.4))),
    S("⬇️", "It's temporary. Back on Earth, gravity squeezes them back to normal. The stretch can even cause back pain.",
      B(0, 1, CHK(["Spine discs expand", "Up to ~3% taller", "Back to normal on Earth"], 80, step=1.0))),
))

# 11
T.append(topic(
    "blue-sunsets-on-mars", "Sunsets on Mars are blue",
    ("🔵", "Mars has", "blue sunsets", "g", "Why <u>Mars sunsets</u> are blue", ["fine dust", "scattering", "rover photos"]),
    "On Earth, sunsets look orange and red. On Mars, they look blue. 🔵\n\nMars's air is full of very fine dust. Those particles scatter blue light in a way that keeps it close to the direction of the Sun, so near sunset the glow around the Sun looks bluish. NASA rovers like Curiosity have photographed these blue Martian sunsets.",
    "#mars #sunset #space #nasa #science",
    S("🔵", "Here on Earth, sunsets glow orange and red. On Mars, they glow blue.",
      B(0, 1, VS(("Earth sunset", "^🟠^", "orange, red", "a"), ("Mars sunset", "*🔵*", "bluish", "g"), 60))),
    S("🌫️", "Mars's thin air is full of very fine dust, kicked up from the surface.",
      B(0, 1, SCATTER("·", [[120, 60], [300, 140], [480, 50], [660, 150], [840, 60], [400, 260]], 40, size=80), H("*fine* dust", 380, 160, at=1.2))),
    S("💡", "Those dust particles scatter blue light in a way that keeps it close to the direction of the Sun.",
      B(0, 1, FLOW([("☀️", "sunlight"), ("🌫️", "fine dust"), ("🔵", "blue near Sun")], 60, step=.6), H("*scattering*", 520, 160, at=2.0))),
    S("🌅", "So near sunset, the glow around the Sun looks bluish.",
      B(0, 1, EMO("🌅", 40, 200), H("a *blue* glow", 330, 160, at=.4))),
    S("🤖", "NASA rovers like Curiosity have photographed these blue Martian sunsets.",
      B(0, 1, CHK(["Fine Martian dust", "Blue light scattered", "Captured by rovers"], 80, step=1.0))),
))

# 12
T.append(topic(
    "jupiters-great-red-spot", "A storm bigger than Earth on Jupiter",
    ("🌪️", "A storm bigger", "than Earth", "g", "Jupiter's <u>Great Red Spot</u>", ["giant storm", "centuries", "shrinking"]),
    "Jupiter has a storm wider than our entire planet. 🌪️\n\nThe Great Red Spot is a giant spinning storm in Jupiter's atmosphere, wide enough to swallow Earth. It has been observed for at least about 150 years — possibly far longer. Recent observations show it has been shrinking, and scientists are still studying why.",
    "#jupiter #storm #space #astronomy #science",
    S("🌪️", "There's a storm on Jupiter that's wider than the entire Earth. And it's been raging for a very long time.",
      B(0, 1, EMO("🌪️", 60, 220), H("bigger than *Earth*", 400, 140, at=.6))),
    S("🔴", "It's called the Great Red Spot. A giant spinning storm in Jupiter's atmosphere.",
      B(0, 1, H("the *Great Red Spot*", 60, 140), LAB("jupiter's giant storm", 260, at=.6))),
    S("🌍", "It's wide enough to swallow our whole planet.",
      B(0, 1, VS(("Earth", "^🌍^", "", "a"), ("the storm", "*🔴*", "wider", "g"), 60))),
    S("⏳", "It's been observed for at least about a hundred and fifty years. Possibly much longer.",
      B(0, 1, NUM(0, 150, 60, "+ years", label="observed for at least", size=220, dur=1.0), H("*ancient* storm", 420, 150, at=1.4))),
    S("📉", "Recent observations show it's been shrinking. Scientists are still studying why.",
      B(0, 1, CHK(["Wider than Earth", "Observed 150+ years", "Slowly shrinking"], 80, step=1.0))),
))

# 13
T.append(topic(
    "olympus-mons-biggest-volcano", "The biggest volcano in the solar system",
    ("🌋", "2.5× taller", "than Everest", "g", "<u>Olympus Mons</u> on Mars", ["~22 km tall", "~600 km wide", "shield volcano"]),
    "The biggest known volcano in the solar system is on Mars. 🌋\n\nOlympus Mons rises around 22 km high — about two and a half times the height of Mount Everest — and is roughly 600 km wide. It's a shield volcano with gentle slopes; standing on it, you might not even notice you were on a mountain. Mars's lower gravity and lack of moving plates let it grow so big.",
    "#mars #volcano #space #astronomy #science",
    S("🌋", "The tallest mountain in our solar system isn't on Earth. It's a volcano on Mars.",
      B(0, 1, EMO("🌋", 60, 220), H("the *biggest* volcano", 400, 140, at=.6))),
    S("🏔️", "Olympus Mons rises around twenty two kilometres high. About two and a half times taller than Everest.",
      B(0, 1, LAB("height", 20), BARS([("Everest ~8.8 km", 40, "a"), ("Olympus Mons ~22 km", 100, "g")], 100, show=False), H("*2.5×* Everest", 500, 150, at=1.4))),
    S("📏", "And it's roughly six hundred kilometres wide.",
      B(0, 1, NUM(0, 600, 60, " km", label="wide", size=240, dur=1.0), H("*huge* base", 420, 160, at=1.4))),
    S("🛡️", "It's a shield volcano with gentle slopes. Standing on it, you might not even notice you're on a mountain.",
      B(0, 1, EMO("🛡️", 40, 200), H("*gentle* slopes", 330, 150, at=.4))),
    S("🔴", "Mars's lower gravity, and plates that don't move, let it keep growing for ages.",
      B(0, 1, CHK(["~22 km tall", "~600 km wide", "Lower gravity helped"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-many-stars-in-milky-way", "How many stars are in our galaxy?",
    ("🌌", "100–400 billion", "stars in our galaxy", "g", "The <u>Milky Way</u> by numbers", ["billions of stars", "spiral", "we're in an arm"]),
    "Our galaxy, the Milky Way, contains an estimated 100 to 400 billion stars. 🌌\n\nIt's a barred spiral galaxy, and our solar system sits in one of its spiral arms, about halfway out from the centre. Light takes around 100,000 years to cross it. And it's just one of billions of galaxies in the observable universe.",
    "#milkyway #galaxy #space #astronomy #stars",
    S("🌌", "On a dark night, you can see a few thousand stars. Our galaxy has far, far more.",
      B(0, 1, SCATTER("✨", [[120, 60], [300, 150], [480, 40], [660, 150], [840, 60], [200, 270], [560, 280], [880, 260]], 40, size=60), H("how *many*?", 400, 150, at=1.2))),
    S("⭐", "The Milky Way contains an estimated one hundred to four hundred billion stars.",
      B(0, 1, H("*100–400*|billion stars", 60, 170), LAB("estimate", 420, at=.6))),
    S("🌀", "It's a barred spiral galaxy. Our solar system sits in one of its spiral arms, about halfway out from the centre.",
      B(0, 1, EMO("🌀", 40, 200), H("we live in an *arm*", 330, 140, at=.4))),
    S("📏", "Light takes around a hundred thousand years to cross it from one side to the other.",
      B(0, 1, NUM(0, 100000, 60, " years", label="for light to cross it", size=190, dur=1.2), H("*enormous*", 420, 160, at=1.6))),
    S("🔭", "And it's just one of billions of galaxies in the observable universe.",
      B(0, 1, CHK(["100–400 billion stars", "We're in a spiral arm", "One of billions"], 80, step=1.0))),
))

# 15
T.append(topic(
    "milky-way-andromeda-collision", "Our galaxy will collide with Andromeda",
    ("💥", "Our galaxy is on", "a collision course", "g", "<u>Milky Way</u> meets Andromeda", ["~4.5 billion years", "stars rarely hit", "new galaxy"]),
    "The Andromeda galaxy is heading towards us. 💥\n\nAndromeda is about 2.5 million light-years away and approaching at around 110 km per second. Astronomers expect it to merge with the Milky Way in roughly 4 to 5 billion years. But space between stars is so vast that individual stars will almost never collide — the two galaxies will slowly blend into one big galaxy.",
    "#andromeda #milkyway #galaxy #space #astronomy",
    S("💥", "Our galaxy is on a collision course with another galaxy. And we know roughly when.",
      B(0, 1, EMO("💥", 60, 220), H("a *galaxy* collision", 400, 140, at=.6))),
    S("🌀", "The Andromeda galaxy is about two and a half million light years away, and heading towards us.",
      B(0, 1, NUM(0, 2.5, 60, " million ly", dec=1, label="distance to Andromeda", size=200, dur=1.0), H("coming *closer*", 420, 150, at=1.4))),
    S("⚡", "It's approaching at around a hundred and ten kilometres every second.",
      B(0, 1, NUM(0, 110, 60, " km/s", label="approach speed", size=240, dur=1.0), H("*fast*, but far", 420, 150, at=1.4))),
    S("⏳", "Astronomers expect the two galaxies to merge in roughly four to five billion years.",
      B(0, 1, EMO("⏳", 40, 200), H("in *~4–5 billion* years", 330, 130, at=.4))),
    S("🌌", "But space between stars is so vast, individual stars will almost never crash. They'll slowly blend into one giant galaxy.",
      B(0, 1, CHK(["Andromeda approaching", "Merge in ~4–5 billion yrs", "Stars rarely collide"], 80, step=1.0))),
))

# 16
T.append(topic(
    "james-webb-space-telescope", "How the James Webb telescope sees the early universe",
    ("🔭", "A gold mirror", "1.5 million km away", "g", "How <u>James Webb</u> works", ["infrared", "gold mirror", "tennis-court shield"]),
    "The James Webb Space Telescope launched on 25 December 2021. 🔭\n\nIt observes mostly in infrared light, which lets it see through dust and spot very distant, early galaxies whose light has been stretched into infrared. Its 6.5-metre mirror is made of 18 gold-coated segments, and a sunshield about the size of a tennis court keeps it extremely cold. It works about 1.5 million km from Earth.",
    "#jameswebb #jwst #nasa #space #astronomy",
    S("🔭", "A golden mirror, floating one and a half million kilometres away, looking back to the early universe.",
      B(0, 1, EMO("🔭", 60, 220), H("the *James Webb* telescope", 400, 120, at=.6))),
    S("🚀", "The James Webb Space Telescope launched on Christmas Day, twenty twenty one.",
      B(0, 1, H("*25 Dec 2021*", 60, 180), LAB("launch day", 300, at=.6))),
    S("🔴", "It sees mostly in infrared. That lets it peer through dust, and spot very distant galaxies whose light has stretched into infrared.",
      B(0, 1, VS(("visible light", "^blocked^", "by dust", "a"), ("infrared", "*sees through*", "+ early galaxies", "g"), 60, size=120))),
    S("🪞", "Its mirror is six and a half metres wide, made of eighteen gold coated segments.",
      B(0, 1, NUM(0, 6.5, 60, " m", dec=1, label="mirror width", size=240, dur=1.0), H("*18* gold segments", 420, 140, at=1.4))),
    S("🎾", "A sunshield about the size of a tennis court keeps it extremely cold, about one and a half million kilometres from Earth.",
      B(0, 1, CHK(["Infrared vision", "Gold-coated mirror", "Tennis-court sunshield"], 80, step=1.0))),
))

# 17
T.append(topic(
    "voyager-1-farthest-human-object", "The farthest human-made object is still talking to us",
    ("🛰️", "Launched in 1977,", "still talking to us", "g", "<u>Voyager 1</u>'s journey", ["1977", "interstellar space", "~a day delay"]),
    "Voyager 1, launched in 1977, is the farthest human-made object — and it still sends data home. 🛰️\n\nAfter flying past Jupiter and Saturn, it kept going, and in 2012 it became the first spacecraft to enter interstellar space. It's now more than 24 billion km away, so its radio signals take nearly a day to reach Earth. It carries a Golden Record of sounds and images from Earth.",
    "#voyager #nasa #space #astronomy #science",
    S("🛰️", "A spacecraft launched in nineteen seventy seven is still flying, and still sending messages home.",
      B(0, 1, EMO("🛰️", 60, 220), H("*still* talking", 400, 150, at=.6))),
    S("🪐", "Voyager one flew past Jupiter and Saturn, then just kept going.",
      B(0, 1, FLOW([("🚀", "1977 launch"), ("🪐", "Jupiter, Saturn"), ("🌌", "kept going")], 60, step=.6), H("the *journey*", 520, 150, at=2.0))),
    S("🌌", "In twenty twelve, it became the first spacecraft to enter interstellar space. The space between the stars.",
      B(0, 1, H("*interstellar*", 60, 190), LAB("since 2012", 300, at=.6))),
    S("📡", "It's now more than twenty four billion kilometres away. Its radio signals take nearly a day to reach us.",
      B(0, 1, NUM(0, 24, 60, "+ billion km", label="distance from Earth", size=190, dur=1.0), H("signals take *~a day*", 420, 130, at=1.4))),
    S("💿", "And it carries a Golden Record, with sounds and images from Earth, for anyone who might find it.",
      B(0, 1, CHK(["Launched 1977", "Interstellar since 2012", "Carries a Golden Record"], 80, step=1.0))),
))

# 18
T.append(topic(
    "moon-moving-away-from-earth", "The Moon is slowly drifting away from Earth",
    ("🌕", "The Moon is", "drifting away", "g", "Why the <u>Moon</u> moves away", ["3.8 cm/year", "laser mirrors", "tides"]),
    "The Moon is moving away from Earth by about 3.8 cm every year. 🌕\n\nScientists measure this by bouncing lasers off mirrors left on the Moon by Apollo astronauts and timing the return. The cause is tides: Earth's tidal bulge gives the Moon a tiny forward tug, pushing it into a slightly higher orbit, while Earth's spin slowly slows down. Days were shorter in the distant past.",
    "#moon #space #science #astronomy #apollo",
    S("🌕", "The Moon is slowly drifting away from us. About as fast as your fingernails grow.",
      B(0, 1, NUM(0, 3.8, 60, " cm/year", dec=1, label="moving away", size=220, dur=1.0), H("*fingernail* speed", 420, 150, at=1.4))),
    S("🪞", "Apollo astronauts left special mirrors on the Moon.",
      B(0, 1, EMO("🪞", 40, 200), H("mirrors on the *Moon*", 330, 140, at=.4))),
    S("🔦", "Scientists fire lasers at them from Earth, and time how long the light takes to bounce back.",
      B(0, 1, FLOW([("🔦", "laser from Earth"), ("🪞", "Moon mirror"), ("⏱️", "time the return")], 60, step=.6), H("laser *timing*", 520, 150, at=2.0))),
    S("🌊", "The cause is tides. Earth's tidal bulge gives the Moon a tiny forward tug, nudging it into a higher orbit.",
      B(0, 1, EMO("🌊", 40, 200), H("*tides* push it away", 330, 140, at=.4))),
    S("⏳", "At the same time, Earth's spin slowly slows. Long ago, days on Earth were shorter.",
      B(0, 1, CHK(["~3.8 cm a year", "Measured by lasers", "Caused by tides"], 80, step=1.0))),
))

# 19
T.append(topic(
    "why-we-see-one-side-of-moon", "Why we only ever see one side of the Moon",
    ("🌗", "Why we never see", "the Moon's other side", "g", "<u>Tidal locking</u> explained", ["spins once per orbit", "~27 days", "far side"]),
    "We always see the same side of the Moon. 🌗\n\nThat's because of tidal locking: over billions of years, Earth's gravity slowed the Moon's spin until it now rotates exactly once for each orbit around Earth (about 27 days). So the same face always points at us. The \"far side\" isn't permanently dark — it gets sunlight too; we just can't see it from Earth.",
    "#moon #space #astronomy #science #tidallocking",
    S("🌗", "No matter where you are on Earth, you always see the same face of the Moon. Why?",
      B(0, 1, EMO("🌗", 60, 220), H("always the *same* face", 400, 130, at=.6))),
    S("🔄", "The Moon spins exactly once for every orbit around Earth. About twenty seven days for each.",
      B(0, 1, VS(("one spin", "*~27 days*", "", "g"), ("one orbit", "*~27 days*", "", "g"), 60, size=150))),
    S("🧲", "Over billions of years, Earth's gravity slowed the Moon's spin until it matched. That's called tidal locking.",
      B(0, 1, H("*tidal locking*", 60, 170), LAB("spin matches orbit", 300, at=.6))),
    S("🌑", "The far side isn't permanently dark, by the way. It gets sunlight too. We just can't see it from Earth.",
      B(0, 1, VS(("myth", "~dark side~", "", "r"), ("fact", "*far side*", "sunlit too", "g"), 60, size=150))),
    S("🛰️", "Spacecraft have photographed the far side. And China landed a rover there in twenty nineteen.",
      B(0, 1, CHK(["Spin = orbit", "Same face always", "Far side gets sunlight"], 80, step=1.0))),
))

# 20
T.append(topic(
    "what-are-shooting-stars", "Shooting stars are just tiny space pebbles",
    ("🌠", "Shooting stars", "aren't stars", "g", "What <u>shooting stars</u> really are", ["meteors", "sand-sized", "80–120 km up"]),
    "Shooting stars aren't stars at all. 🌠\n\nThey're meteors: tiny bits of space dust and rock, many no bigger than a grain of sand, slamming into Earth's atmosphere at tens of kilometres per second. Friction and compression heat the air around them until they glow, usually around 80–120 km up. Meteor showers happen when Earth passes through debris left by comets.",
    "#shootingstar #meteor #space #astronomy #science",
    S("🌠", "You see a shooting star and make a wish. But it isn't a star. It's usually a grain of space dust.",
      B(0, 1, EMO("🌠", 60, 220), H("not a *star*", 400, 160, at=.6))),
    S("🪨", "Shooting stars are meteors. Tiny bits of space dust and rock, many no bigger than a grain of sand.",
      B(0, 1, VS(("you think", "~a star~", "", "r"), ("actually", "*a dust grain*", "", "g"), 60, size=140))),
    S("⚡", "They slam into Earth's atmosphere at tens of kilometres every second.",
      B(0, 1, NUM(0, 40, 60, "+ km/s", label="typical entry speed", size=230, dur=1.0), H("*incredibly* fast", 420, 150, at=1.4))),
    S("🔥", "The air in front of them heats up so much that it glows. Usually around eighty to a hundred and twenty kilometres up.",
      B(0, 1, EMO("🔥", 40, 200), H("glowing *air*", 330, 160, at=.4))),
    S("☄️", "Meteor showers happen when Earth passes through dust left behind by comets.",
      B(0, 1, CHK(["Dust, not stars", "Burns up high", "Showers come from comets"], 80, step=1.0))),
))

# 21
T.append(topic(
    "saturn-would-float-in-water", "Saturn would float in a giant bathtub",
    ("🪐", "Saturn would", "float in water", "g", "<u>Saturn</u>'s low density", ["gas giant", "less dense than water", "rings"]),
    "Saturn is so light for its size that it would float in water — if you could find a bathtub big enough. 🪐\n\nSaturn is a gas giant made mostly of hydrogen and helium. Its average density is about 0.7 grams per cubic centimetre, lower than water's 1. It's the only planet in our solar system less dense than water. Its famous rings are made of countless chunks of ice and rock.",
    "#saturn #planets #space #astronomy #science",
    S("🪐", "Saturn is the second biggest planet in our solar system. And it would float in water.",
      B(0, 1, EMO("🪐", 60, 220), H("it would *float*", 400, 150, at=.6))),
    S("🎈", "It's a gas giant, made mostly of hydrogen and helium. The lightest elements.",
      B(0, 1, TILES([("🎈", "hydrogen"), ("🎈", "helium")], 60, step=.5, size=270), H("mostly *gas*", 440, 160, at=1.2))),
    S("⚖️", "Its average density is about point seven grams per cubic centimetre. Water's is one.",
      B(0, 1, LAB("density, g/cm³", 20), BARS([("Saturn ~0.7", 70, "g"), ("Water 1.0", 100, "a")], 100, show=False), H("*lighter* than water", 420, 140, at=1.4))),
    S("🛁", "So in a bathtub big enough, it would float. It's the only planet in our solar system less dense than water.",
      B(0, 1, EMO("🛁", 40, 200), H("the *only* floater", 330, 150, at=.4))),
    S("💍", "And its famous rings? Countless chunks of ice and rock, orbiting together.",
      B(0, 1, CHK(["Gas giant", "Less dense than water", "Rings of ice & rock"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
