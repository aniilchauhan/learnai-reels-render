"""Learn AI Daily — Geography Facts: 21 hand-written reels, finance-blue theme.

Surprising, well-documented facts about countries, maps, oceans and places. Figures are rounded; where
measurements are debated, the reel says so.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="finance-blue", header="LEARN AI DAILY · WORLD GEOGRAPHY", end_tag="THE WORLD, EXPLAINED",
              end_line="Follow Learn AI Daily for one map fact every day.")
CTA_TAGS = "#learnai #geography #worldfacts"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "country-with-most-time-zones", "The country with the most time zones isn't Russia",
    ("🕐", "Most time zones?", "Not Russia", "g", "The <u>time zone</u> champion", ["France: 12", "Russia: 11", "overseas"]),
    "Which country has the most time zones? Not Russia — France. 🕐\n\nRussia spans 11 time zones on one continuous landmass. But France, counting its overseas territories scattered across the Atlantic, Pacific and Indian oceans (like French Polynesia and Réunion), uses 12 — more than any other country.",
    "#timezones #france #russia #geography #maps",
    S("🕐", "Which country has the most time zones? Most people guess Russia. It's actually France.",
      B(0, 1, EMO("🕐", 60, 220), H("not *Russia*?", 400, 160, at=.6))),
    S("🇷🇺", "Russia is huge. It spans eleven time zones, from Europe to the Pacific.",
      B(0, 1, NUM(0, 11, 60, "", label="russia's time zones", size=260, dur=1.0))),
    S("🌊", "But France has overseas territories, scattered across the Atlantic, Pacific and Indian oceans.",
      B(0, 1, TILES([("🌴", "Polynesia"), ("🏝️", "Réunion"), ("🌊", "Caribbean")], 60, step=.4), H("france *overseas*", 440, 150, at=1.4))),
    S("🏆", "Counting them all, France uses twelve time zones. More than any other country.",
      B(0, 1, VS(("Russia", "*11*", "", "g"), ("France", "*12*", "", "g"), 60, size=200))),
    S("🗺️", "The biggest country isn't always the most spread out.",
      B(0, 1, CHK(["Russia: 11 zones", "France: 12 zones", "Thanks to territories"], 80, step=1.0))),
))

# 2
T.append(topic(
    "india-one-time-zone", "India is huge, so why only one time zone?",
    ("🇮🇳", "India is wide.", "One clock?", "g", "India's <u>single time zone</u>", ["IST", "UTC+5:30", "~2 hours of sun"]),
    "India stretches nearly 3,000 km from east to west — yet the whole country uses one time zone. 🇮🇳\n\nIndian Standard Time (IST) is UTC+5:30, based on a longitude near Mirzapur in Uttar Pradesh. Because of the width, the sun rises in Arunachal Pradesh almost two hours before it does in Gujarat. There have been proposals for two time zones, but one zone keeps things simple nationwide.",
    "#india #ist #timezone #geography #indiafacts",
    S("🇮🇳", "India is nearly three thousand kilometres wide, east to west. But the whole country uses one clock.",
      B(0, 1, EMO("🇮🇳", 60, 220), H("*one* clock", 400, 170, at=.6))),
    S("🕐", "Indian Standard Time is U T C plus five thirty. Based on a line near Mirzapur, in Uttar Pradesh.",
      B(0, 1, H("*UTC +5:30*", 60, 180), LAB("indian standard time", 300, at=.6))),
    S("🌅", "Because India is so wide, the sun rises in Arunachal Pradesh almost two hours before Gujarat.",
      B(0, 1, VS(("Arunachal", "*early*", "sunrise", "g"), ("Gujarat", "^~2h later^", "sunrise", "a"), 60, size=130))),
    S("🌙", "So in the east, it can get dark by around five in winter. In the west, it's still light.",
      B(0, 1, EMO("🌙", 40, 200), H("*dark* early in the east", 330, 130, at=.4))),
    S("⚖️", "There have been proposals for two time zones. But one zone keeps things simple nationwide.",
      B(0, 1, CHK(["~3,000 km wide", "One time zone: IST", "~2 h sunrise gap"], 80, step=1.0))),
))

# 3
T.append(topic(
    "dead-sea-lowest-place", "The lowest place on land, where you can't sink",
    ("🌊", "You can't sink", "in this sea", "g", "The <u>Dead Sea</u>", ["~430 m below sea level", "~10× saltier", "you float"]),
    "The shore of the Dead Sea is the lowest point on land. 🌊\n\nIt lies around 430 metres below sea level (and is dropping as the sea shrinks). Its water is roughly ten times saltier than the ocean, making it so dense that people float easily. It's called \"dead\" because the saltiness means fish and plants can't live in it — only some microbes.",
    "#deadsea #geography #travel #science #facts",
    S("🌊", "There's a sea where you can't sink, even if you try. And it's the lowest place on land.",
      B(0, 1, EMO("🛟", 60, 220), H("you *can't* sink", 400, 150, at=.6))),
    S("⬇️", "The shore of the Dead Sea is around four hundred and thirty metres below sea level.",
      B(0, 1, NUM(0, -430, 60, " m", label="below sea level", size=240, dur=1.0))),
    S("🧂", "Its water is roughly ten times saltier than the ocean.",
      B(0, 1, BARS([("Ocean", 10, "g"), ("Dead Sea", 100, "a")], 60, show=False), H("~*10×* saltier", 380, 150, at=1.0))),
    S("🛟", "All that salt makes the water so dense, that people float easily.",
      B(0, 1, EMO("🧘", 40, 200), H("*float* like a log", 330, 150, at=.4))),
    S("🐟", "It's called dead because fish and plants can't live in it. Only some microbes can.",
      B(0, 1, CHK(["Lowest land on Earth", "~10× saltier", "No fish"], 80, step=1.0))),
))

# 4
T.append(topic(
    "mariana-trench-deeper-than-everest", "Everest would disappear in the Mariana Trench",
    ("🌊", "Drop Everest in", "the deepest trench", "g", "The <u>Mariana Trench</u>", ["~11 km deep", "Everest 8.8 km", "pitch dark"]),
    "If you dropped Mount Everest into the deepest part of the ocean, its peak would still be about 2 km underwater. 🌊\n\nThe Challenger Deep, in the Mariana Trench in the Pacific, is almost 11 km deep. Everest is 8,849 m tall. The water pressure at the bottom is more than 1,000 times that at the surface, and it's completely dark.",
    "#marianatrench #ocean #everest #geography #science",
    S("🌊", "Drop Mount Everest into the deepest part of the ocean, and its peak would still be underwater.",
      B(0, 1, EMO("🏔️", 60, 220), H("Everest, *underwater*", 400, 140, at=.6))),
    S("⬇️", "The Challenger Deep, in the Mariana Trench, is almost eleven kilometres deep.",
      B(0, 1, NUM(0, 11, 60, " km", label="deepest point, approx.", size=260, dur=1.0))),
    S("🏔️", "Everest is eight thousand eight hundred and forty nine metres tall. About two kilometres short.",
      B(0, 1, VS(("Everest", "*8.8 km*", "tall", "g"), ("Challenger Deep", "*~11 km*", "deep", "g"), 60, size=130))),
    S("🗜️", "At the bottom, water pressure is more than a thousand times that at the surface.",
      B(0, 1, H("*1,000×+*", 60, 220), LAB("surface pressure", 340, at=.6))),
    S("🌑", "And it's completely dark. Yet scientists have still found life down there.",
      B(0, 1, CHK(["~11 km deep", "Deeper than Everest is tall", "Life still exists"], 80, step=1.0))),
))

# 5
T.append(topic(
    "mauna-kea-taller-than-everest", "The mountain taller than Everest",
    ("🌋", "A mountain taller", "than Everest?", "g", "<u>Mauna Kea</u>, base to peak", ["~10 km", "mostly underwater", "Hawaii"]),
    "Everest has the highest peak above sea level — but it isn't the tallest mountain from base to peak. 🌋\n\nMauna Kea, a volcano in Hawaii, rises about 4,200 m above sea level, but its base sits deep on the ocean floor. Measured from base to summit, it's over 10,000 m tall — more than Everest's 8,849 m. Most of it is just hidden underwater.",
    "#maunakea #everest #hawaii #geography #volcano",
    S("🌋", "Everest is the highest mountain. But it might not be the tallest.",
      B(0, 1, EMO("🌋", 60, 220), H("highest ≠ *tallest*", 400, 150, at=.6))),
    S("🌺", "Meet Mauna Kea, a volcano in Hawaii. Above sea level, it's about four thousand two hundred metres.",
      B(0, 1, H("*Mauna Kea*", 60, 200), LAB("hawaii · ~4,200 m above sea", 320, at=.6))),
    S("🌊", "But its base sits deep on the ocean floor. Most of the mountain is hidden underwater.",
      B(0, 1, EMO("🌊", 40, 200), H("*hidden* underwater", 330, 150, at=.4))),
    S("📏", "From base to summit, it's over ten thousand metres. Taller than Everest.",
      B(0, 1, VS(("Everest", "*8,849 m*", "above sea", "g"), ("Mauna Kea", "*10,000+ m*", "base to peak", "g"), 60, size=110))),
    S("✅", "So Everest has the highest peak. Mauna Kea is the tallest, from base to top.",
      B(0, 1, CHK(["Highest: Everest", "Tallest base-to-peak: Mauna Kea", "Mostly underwater"], 80, step=1.0))),
))

# 6
T.append(topic(
    "canada-has-most-lakes", "One country has most of the world's lakes",
    ("🏞️", "Most of the world's", "lakes are here", "g", "Canada's <u>lakes</u>", ["~60%?", "glaciers", "huge"]),
    "Canada has more lakes than any other country — by some estimates, around 60% of the world's lakes. 🏞️\n\nMuch of Canada was scraped by huge ice sheets during the last Ice Age. When the glaciers melted, they left millions of hollows that filled with water. Estimates of the exact number vary, because it depends on how small a \"lake\" you count.",
    "#canada #lakes #geography #nature #facts",
    S("🏞️", "One country has more lakes than any other. By some estimates, around sixty percent of the world's lakes.",
      B(0, 1, EMO("🏞️", 60, 220), H("the *lake* country", 400, 150, at=.6))),
    S("🇨🇦", "That country is Canada.",
      B(0, 1, H("*Canada*", 60, 240), LAB("by some estimates, ~60%", 340, at=.6))),
    S("🧊", "During the last Ice Age, huge ice sheets scraped across the land.",
      B(0, 1, EMO("🧊", 40, 200), H("scraped by *ice*", 330, 150, at=.4))),
    S("💧", "When the glaciers melted, they left millions of hollows. These filled with water.",
      B(0, 1, FLOW([("🧊", "glaciers"), ("🕳️", "hollows"), ("💧", "lakes")], 60, step=.6), H("*millions* of lakes", 520, 140, at=2.0))),
    S("🔢", "The exact number varies, depending on how small a lake you count. But Canada wins easily.",
      B(0, 1, SCATTER("💧", [[180, 100], [480, 60], [800, 120], [320, 280], [660, 300], [900, 300]], 40, size=80), H("*countless*", 460, 160, at=1.0))),
))

# 7
T.append(topic(
    "largest-desert-is-antarctica", "The world's largest desert is cold",
    ("🥶", "The biggest desert", "is freezing", "g", "<u>Antarctica</u> is a desert", ["low precipitation", "~14 million km²", "Sahara 2nd"]),
    "The world's largest desert isn't the Sahara — it's Antarctica. 🥶\n\nA desert is defined by how little precipitation it gets, not by heat. Large parts of Antarctica get very little snow or rain each year. At about 14 million km², it's bigger than the Sahara (about 9 million km²), which is the largest hot desert.",
    "#antarctica #desert #sahara #geography #facts",
    S("🥶", "The largest desert on Earth is freezing cold.",
      B(0, 1, EMO("🥶", 60, 220), H("a *frozen* desert", 400, 150, at=.6))),
    S("🏜️", "A desert isn't about heat. It's about how little rain or snow falls.",
      B(0, 1, VS(("desert means", "*dry*", "little precipitation", "g"), ("not", "^hot^", "", "a"), 60, size=150))),
    S("🧊", "Large parts of Antarctica get very little snow or rain each year. So it counts.",
      B(0, 1, EMO("🧊", 40, 200), H("very *little* snowfall", 330, 140, at=.4))),
    S("📏", "Antarctica is about fourteen million square kilometres. The Sahara is about nine million.",
      B(0, 1, BARS([("Antarctica", 100, "g"), ("Sahara", 65, "a")], 60, show=False), H("*14M* vs 9M km²", 380, 140, at=1.0))),
    S("✅", "So, the Sahara is the largest hot desert. Antarctica is the largest desert overall.",
      B(0, 1, CHK(["Desert = dry, not hot", "Largest: Antarctica", "Largest hot: Sahara"], 80, step=1.0))),
))

# 8
T.append(topic(
    "no-bridges-across-amazon-river", "The giant river with no bridges",
    ("🌉", "Zero bridges", "across this river", "g", "Why the <u>Amazon</u> has no bridges", ["floods", "soft banks", "few roads"]),
    "No bridge crosses the main Amazon River. 🌉\n\nIt's one of the world's longest rivers, but it mostly flows through dense rainforest with few roads, so there's less need. It also floods heavily every rainy season, changing width dramatically, and its banks are soft and shifting — making bridges very hard and expensive to build. People cross by boat and ferry.",
    "#amazon #river #brazil #geography #facts",
    S("🌉", "The Amazon is one of the longest rivers on Earth. And not a single bridge crosses it.",
      B(0, 1, EMO("🌉", 60, 220), H("*zero* bridges", 400, 160, at=.6))),
    S("🌳", "It mostly flows through dense rainforest, with very few roads. So there's less need.",
      B(0, 1, EMO("🌳", 40, 200), H("few *roads*", 330, 160, at=.4))),
    S("🌊", "It floods heavily every rainy season. Its width can change dramatically.",
      B(0, 1, VS(("dry season", "*narrower*", "", "g"), ("wet season", "^much wider^", "", "a"), 60, size=125))),
    S("🏗️", "And its banks are soft, and shift over time. That makes bridges very hard and expensive to build.",
      B(0, 1, TILES([("🌊", "big floods"), ("🟫", "soft banks"), ("💰", "high cost")], 60, step=.4), H("hard to *build*", 440, 150, at=1.4))),
    S("⛴️", "So people cross the Amazon the old way. By boat and ferry.",
      B(0, 1, CHK(["Few roads", "Seasonal floods", "Boats instead"], 80, step=1.0))),
))

# 9
T.append(topic(
    "vatican-smallest-country", "The world's smallest country fits inside a city",
    ("🇻🇦", "A country smaller", "than a park", "g", "<u>Vatican City</u>", ["0.44 km²", "inside Rome", "smallest"]),
    "The world's smallest country is inside a city. 🇻🇦\n\nVatican City covers about 0.44 square kilometres and sits entirely within Rome, Italy. It's the headquarters of the Roman Catholic Church, has its own post office and stamps, and is surrounded by walls. You can walk across it in well under an hour.",
    "#vatican #rome #geography #travel #facts",
    S("🇻🇦", "The smallest country in the world is smaller than many city parks.",
      B(0, 1, EMO("🇻🇦", 60, 220), H("the *smallest* country", 400, 140, at=.6))),
    S("📏", "Vatican City covers about zero point four four square kilometres.",
      B(0, 1, NUM(0, .44, 60, " km²", dec=2, label="total area", size=220, dur=1.0))),
    S("🏛️", "It sits entirely inside Rome, in Italy. A country inside a city.",
      B(0, 1, VS(("inside", "*Rome*", "italy", "g"), ("is", "*a country*", "", "g"), 60, size=140))),
    S("✉️", "It's the headquarters of the Catholic Church, with its own post office and stamps.",
      B(0, 1, TILES([("⛪", "church HQ"), ("✉️", "own stamps"), ("🧱", "walled")], 60, step=.4))),
    S("🚶", "You can walk across the whole country in well under an hour.",
      B(0, 1, EMO("🚶", 40, 200), H("walk the whole *country*", 330, 130, at=.4))),
))

# 10
T.append(topic(
    "australia-wider-than-the-moon", "Australia is wider than the Moon",
    ("🌏", "Australia vs", "the Moon", "g", "<u>Australia</u> is huge", ["~4,000 km wide", "Moon 3,474 km", "really"]),
    "Australia is wider than the Moon. 🌏\n\nFrom east to west, mainland Australia is roughly 4,000 km across. The Moon's diameter is about 3,474 km. Of course, the Moon is a sphere with far more total surface area — but side to side, Australia is wider.",
    "#australia #moon #geography #space #facts",
    S("🌏", "Here's a fact that sounds wrong. Australia is wider than the Moon.",
      B(0, 1, EMO("🌏", 60, 220), H("wider than the *Moon*", 400, 140, at=.6))),
    S("📏", "From east to west, mainland Australia is roughly four thousand kilometres across.",
      B(0, 1, NUM(0, 4000, 60, " km", label="australia, east to west", size=220, dur=1.0))),
    S("🌕", "The Moon's diameter is about three thousand four hundred and seventy four kilometres.",
      B(0, 1, NUM(0, 3474, 60, " km", label="moon's diameter", size=220, dur=1.0))),
    S("⚖️", "So side to side, Australia wins.",
      B(0, 1, VS(("Australia", "*~4,000*", "km wide", "g"), ("Moon", "*3,474*", "km wide", "g"), 60, size=140))),
    S("🌕", "Of course, the Moon is a sphere, with far more total surface. But it's still a wild comparison.",
      B(0, 1, CHK(["Australia ~4,000 km", "Moon ~3,474 km", "Moon has more area"], 80, step=1.0))),
))

# 11
T.append(topic(
    "mawsynram-wettest-place", "One of the wettest places on Earth is in India",
    ("🌧️", "One of Earth's", "wettest places", "g", "<u>Mawsynram</u>, Meghalaya", ["~11,800 mm/yr", "Khasi Hills", "monsoon"]),
    "One of the wettest places on Earth is in India. 🌧️\n\nMawsynram, a village in Meghalaya's Khasi Hills, holds a Guinness record for the highest average annual rainfall — around 11,800 mm a year. Nearby Cherrapunji (Sohra) is famous for rain too. Monsoon winds carry moisture from the Bay of Bengal, and when they hit the hills, the air rises, cools and pours rain.",
    "#meghalaya #mawsynram #cherrapunji #monsoon #india",
    S("🌧️", "One of the wettest places on Earth is a village in India.",
      B(0, 1, EMO("🌧️", 60, 220), H("the *wettest* village", 400, 140, at=.6))),
    S("🏔️", "Mawsynram, in Meghalaya's Khasi Hills, holds a record for the highest average yearly rainfall.",
      B(0, 1, H("*Mawsynram*", 60, 200), LAB("meghalaya · khasi hills", 320, at=.6))),
    S("💧", "Around eleven thousand eight hundred millimetres of rain, a year. That's nearly twelve metres.",
      B(0, 1, NUM(0, 11800, 60, " mm", label="average rain per year", size=200, dur=1.2))),
    S("🌬️", "Monsoon winds carry moisture from the Bay of Bengal. When they hit the hills, the air rises, cools, and pours rain.",
      B(0, 1, FLOW([("🌊", "Bay of Bengal"), ("⛰️", "hits hills"), ("🌧️", "heavy rain")], 60, step=.6), H("why it *pours*", 520, 150, at=2.0))),
    S("☔", "Nearby Cherrapunji, or Sohra, is famous for rain too.",
      B(0, 1, CHK(["Mawsynram: ~11.8 m/yr", "Cherrapunji nearby", "Monsoon + hills"], 80, step=1.0))),
))

# 12
T.append(topic(
    "greenland-vs-africa-map-lie", "Your map is lying about Greenland",
    ("🗺️", "Greenland looks", "as big as Africa", "a", "The <u>Mercator</u> map problem", ["stretched", "Africa 14×", "true size"]),
    "On many world maps, Greenland looks about as big as Africa. In reality, Africa is about 14 times bigger. 🗺️\n\nThe common Mercator projection keeps shapes and directions right for navigation, but stretches areas more and more toward the poles. Greenland, far north, gets hugely inflated. Try a \"true size\" map tool online to drag countries around and compare.",
    "#maps #mercator #geography #africa #greenland",
    S("🗺️", "On many world maps, Greenland looks about as big as Africa. It's not even close.",
      B(0, 1, VS(("on the map", "*same size?*", "", "g"), ("in reality", "^Africa 14×^", "bigger", "a"), 60, size=125))),
    S("🌍", "Africa is about thirty million square kilometres. Greenland is about two million.",
      B(0, 1, BARS([("Africa", 100, "g"), ("Greenland", 7, "a")], 60, show=False), H("~*14×* bigger", 380, 150, at=1.0))),
    S("🧭", "The common Mercator map was designed for navigation. It keeps directions right.",
      B(0, 1, H("*Mercator* projection", 60, 140), LAB("made for sailors", 300, at=.6))),
    S("↕️", "But it stretches areas more and more, the closer you get to the poles. Greenland is far north, so it's inflated.",
      B(0, 1, EMO("↕️", 40, 200), H("stretched near the *poles*", 330, 130, at=.4))),
    S("🔍", "Try a true size map tool online, and drag countries around to compare.",
      B(0, 1, CHK(["Maps distort area", "Poles look bigger", "Africa is enormous"], 80, step=1.0))),
))

# 13
T.append(topic(
    "point-nemo-farthest-from-land", "The place where the nearest humans are in space",
    ("🌊", "The loneliest spot", "in the ocean", "g", "<u>Point Nemo</u>", ["~2,700 km to land", "ISS ~400 km up", "satellite graveyard"]),
    "Point Nemo is the spot in the ocean farthest from any land. 🌊\n\nIt's in the South Pacific, about 2,700 km from the nearest land. That's so remote that, when the International Space Station passes overhead at about 400 km up, the astronauts are often the closest humans. The area is also used as a \"spacecraft cemetery\", where old satellites and space stations are steered to crash safely.",
    "#pointnemo #ocean #space #geography #facts",
    S("🌊", "There's a place in the ocean where the nearest humans are often astronauts, in space.",
      B(0, 1, EMO("🌊", 60, 220), H("the *loneliest* spot", 400, 140, at=.6))),
    S("📍", "It's called Point Nemo, in the South Pacific. The farthest point in the ocean from any land.",
      B(0, 1, H("*Point Nemo*", 60, 200), LAB("south pacific ocean", 320, at=.6))),
    S("📏", "The nearest land is about two thousand seven hundred kilometres away.",
      B(0, 1, NUM(0, 2700, 60, " km", label="to the nearest land", size=220, dur=1.0))),
    S("🛰️", "The International Space Station orbits about four hundred kilometres up. So when it passes over, astronauts are often the closest people.",
      B(0, 1, VS(("nearest land", "^~2,700 km^", "", "a"), ("ISS above", "*~400 km*", "", "g"), 60, size=125))),
    S("🪦", "It's also a spacecraft cemetery. Old satellites are steered to crash there, safely away from people.",
      B(0, 1, CHK(["Farthest from land", "Astronauts are closest", "Satellite graveyard"], 80, step=1.0))),
))

# 14
T.append(topic(
    "lake-baikal-deepest-lake", "The deepest and oldest lake on Earth",
    ("💧", "The deepest lake", "on Earth", "g", "<u>Lake Baikal</u>", ["1,642 m deep", "~20% fresh water", "25M years"]),
    "Lake Baikal in Siberia, Russia, is the deepest lake on Earth — about 1,642 metres at its deepest. 💧\n\nIt holds roughly 20% of the world's unfrozen surface fresh water — more than all of North America's Great Lakes combined. It's also considered the oldest lake, at around 25 million years old, and is home to the Baikal seal, one of the only freshwater seals.",
    "#lakebaikal #russia #lakes #geography #nature",
    S("💧", "One lake in Siberia holds about a fifth of all the world's unfrozen surface fresh water.",
      B(0, 1, EMO("💧", 60, 220), H("a *fifth* of the water", 400, 140, at=.6))),
    S("⬇️", "Lake Baikal is the deepest lake on Earth. About one thousand six hundred and forty two metres.",
      B(0, 1, NUM(0, 1642, 60, " m", label="deepest point", size=220, dur=1.0))),
    S("🌊", "It holds more water than all of North America's Great Lakes, combined.",
      B(0, 1, VS(("5 Great Lakes", "*combined*", "", "g"), ("Baikal", "*more*", "", "g"), 60, size=140))),
    S("⏳", "It's also considered the oldest lake, at around twenty five million years.",
      B(0, 1, H("*~25 million*", 60, 180), LAB("years old", 300, at=.6))),
    S("🦭", "And it has its own seal. The Baikal seal, one of the only freshwater seals in the world.",
      B(0, 1, CHK(["Deepest lake", "~20% of surface fresh water", "Freshwater seals"], 80, step=1.0))),
))

# 15
T.append(topic(
    "nepal-flag-not-rectangle", "The only national flag that isn't a rectangle",
    ("🇳🇵", "The only flag", "that isn't rectangular", "g", "Nepal's <u>unique flag</u>", ["two pennants", "sun & moon", "maths rules"]),
    "Nepal has the world's only non-rectangular national flag. 🇳🇵\n\nIt's made of two stacked triangular pennants, with a white moon in the top one and a white sun in the bottom one. The triangles are often linked to the Himalayas and to two branches of the old ruling dynasty. Nepal's constitution even includes step-by-step geometric instructions for drawing it exactly.",
    "#nepal #flags #geography #himalayas #facts",
    S("🇳🇵", "Almost every country's flag is a rectangle. Except one.",
      B(0, 1, EMO("🇳🇵", 60, 220), H("the *only* one", 400, 160, at=.6))),
    S("🔺", "Nepal's flag is made of two stacked triangular pennants.",
      B(0, 1, H("*two* pennants", 60, 180), LAB("stacked triangles", 300, at=.6))),
    S("🌙", "The top one has a white moon. The bottom one has a white sun.",
      B(0, 1, VS(("top", "*🌙*", "moon", "g"), ("bottom", "*☀️*", "sun", "g"), 60))),
    S("🏔️", "The triangles are often linked to the Himalayas, and to two branches of a historic dynasty.",
      B(0, 1, EMO("🏔️", 40, 200), H("the *Himalayas*", 330, 150, at=.4))),
    S("📐", "And Nepal's constitution includes step by step geometry instructions to draw it exactly.",
      B(0, 1, CHK(["Not a rectangle", "Moon + sun", "Geometry in the constitution"], 80, step=1.0))),
))

# 16
T.append(topic(
    "istanbul-two-continents", "The city that sits on two continents",
    ("🌉", "One city,", "two continents", "g", "<u>Istanbul</u>: Europe + Asia", ["Bosphorus", "bridges", "tunnels"]),
    "Istanbul is in two continents at once. 🌉\n\nThe Bosphorus strait runs through the city, dividing it into a European side and an Asian side. Millions of people cross between continents daily by ferry, bridge or undersea tunnel. Turkey as a country also spans Europe and Asia.",
    "#istanbul #turkey #travel #geography #facts",
    S("🌉", "Imagine going to work on a different continent every morning. In Istanbul, millions do.",
      B(0, 1, EMO("🌉", 60, 220), H("a *two-continent* commute", 400, 120, at=.6))),
    S("🌊", "The Bosphorus strait runs right through the city.",
      B(0, 1, H("*Bosphorus*", 60, 200), LAB("a narrow strait", 320, at=.6))),
    S("🗺️", "On one side is Europe. On the other side is Asia.",
      B(0, 1, VS(("west side", "*Europe*", "", "g"), ("east side", "*Asia*", "", "g"), 60, size=150))),
    S("⛴️", "People cross between continents every day. By ferry, bridge, or undersea tunnel.",
      B(0, 1, TILES([("⛴️", "ferry"), ("🌉", "bridge"), ("🚇", "tunnel")], 60, step=.4), H("cross *daily*", 440, 160, at=1.4))),
    S("🇹🇷", "And Turkey as a whole spans both continents too.",
      B(0, 1, CHK(["One city", "Two continents", "Split by the Bosphorus"], 80, step=1.0))),
))

# 17
T.append(topic(
    "antarctica-holds-most-fresh-water", "Most of the world's fresh water is frozen in one place",
    ("🧊", "Most fresh water", "is frozen here", "g", "<u>Antarctica</u>'s ice", ["~70% of fresh water", "~90% of ice", "km thick"]),
    "Most of Earth's fresh water isn't in rivers or lakes — it's frozen in Antarctica. 🧊\n\nThe Antarctic ice sheet holds roughly 70% of the world's fresh water and about 90% of its ice. In places, the ice is over 4 km thick. If it all melted, global sea level would rise by around 58 metres — though that would take thousands of years.",
    "#antarctica #ice #climate #geography #science",
    S("🧊", "Most of the planet's fresh water isn't in rivers or lakes. It's frozen, at the bottom of the world.",
      B(0, 1, EMO("🧊", 60, 220), H("*frozen* fresh water", 400, 140, at=.6))),
    S("🌍", "The Antarctic ice sheet holds roughly seventy percent of the world's fresh water.",
      B(0, 1, NUM(0, 70, 60, "%", label="of earth's fresh water, approx.", size=240, dur=1.0))),
    S("❄️", "And about ninety percent of all the ice on Earth.",
      B(0, 1, BARS([("Antarctica", 90, "g"), ("Everywhere else", 10, "a")], 60, show=False), H("~*90%* of the ice", 380, 140, at=1.0))),
    S("📏", "In places, the ice is more than four kilometres thick.",
      B(0, 1, H("*4 km+*", 60, 240), LAB("thick ice", 340, at=.6))),
    S("🌊", "If it all melted, sea levels would rise by around fifty eight metres. Though that would take thousands of years.",
      B(0, 1, CHK(["~70% of fresh water", "~90% of ice", "~58 m sea-level potential"], 80, step=1.0))),
))

# 18
T.append(topic(
    "kanyakumari-three-seas", "Where three seas meet at India's tip",
    ("🌅", "Three seas meet", "at India's tip", "g", "<u>Kanyakumari</u>", ["Arabian Sea", "Bay of Bengal", "Indian Ocean"]),
    "At Kanyakumari, the southern tip of mainland India, three bodies of water meet. 🌅\n\nThe Arabian Sea to the west, the Bay of Bengal to the east, and the Indian Ocean to the south. It's one of the few places in India where you can watch the sun rise and set over the sea from the same spot. It's also home to the Vivekananda Rock Memorial and the Thiruvalluvar statue.",
    "#kanyakumari #tamilnadu #india #travel #geography",
    S("🌅", "At the southern tip of mainland India, three different seas meet.",
      B(0, 1, EMO("🌅", 60, 220), H("*three* seas meet", 400, 150, at=.6))),
    S("🗺️", "The Arabian Sea from the west. The Bay of Bengal from the east. And the Indian Ocean from the south.",
      B(0, 1, TILES([("⬅️", "Arabian Sea"), ("➡️", "Bay of Bengal"), ("⬇️", "Indian Ocean")], 60, step=.4), H("*Kanyakumari*", 440, 160, at=1.4))),
    S("🌄", "It's one of the few places in India where you can watch both sunrise and sunset over the sea, from the same spot.",
      B(0, 1, VS(("morning", "*sunrise*", "over the sea", "g"), ("evening", "*sunset*", "over the sea", "g"), 60, size=140))),
    S("🏛️", "Just offshore are the Vivekananda Rock Memorial, and the Thiruvalluvar statue.",
      B(0, 1, EMO("🏛️", 40, 200), H("*landmarks* at sea", 330, 140, at=.4))),
    S("✅", "Add it to your India travel list.",
      B(0, 1, CHK(["3 seas meet", "Sunrise & sunset", "Southern tip of India"], 80, step=1.0))),
))

# 19
T.append(topic(
    "tropic-of-cancer-indian-states", "The Tropic of Cancer crosses 8 Indian states",
    ("📍", "The Tropic of Cancer", "crosses 8 states", "g", "India's <u>tropic line</u>", ["23.4° N", "8 states", "sun overhead"]),
    "The Tropic of Cancer runs right across India — through 8 states. 📍\n\nGujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura and Mizoram. This line, at about 23.4° north, marks the farthest north the sun can be directly overhead — which happens around 21 June, the June solstice.",
    "#tropicofcancer #india #geography #upsc #facts",
    S("📍", "An invisible line runs across India, through eight states. It's called the Tropic of Cancer.",
      B(0, 1, EMO("📍", 60, 220), H("an invisible *line*", 400, 140, at=.6))),
    S("🗺️", "It passes through Gujarat, Rajasthan, Madhya Pradesh, and Chhattisgarh.",
      B(0, 1, TOKS(["Gujarat", "Rajasthan", "Madhya Pradesh", "Chhattisgarh"], 60, step=.4), H("states *1 to 4*", 420, 150, at=2.0))),
    S("🗺️", "Then Jharkhand, West Bengal, Tripura and Mizoram.",
      B(0, 1, TOKS(["Jharkhand", "West Bengal", "Tripura", "Mizoram"], 60, step=.4), H("states *5 to 8*", 420, 150, at=2.0))),
    S("☀️", "The line, at about twenty three point four degrees north, is the farthest north the sun can be directly overhead.",
      B(0, 1, H("*23.4° N*", 60, 220), LAB("sun directly overhead, at most", 340, at=.6))),
    S("📅", "That happens around the twenty first of June, the June solstice.",
      B(0, 1, CHK(["8 Indian states", "~23.4° north", "Sun overhead ~21 June"], 80, step=1.0))),
))

# 20
T.append(topic(
    "ecuador-named-after-equator", "The country literally named 'Equator'",
    ("🌐", "This country's name", "means 'Equator'", "g", "<u>Ecuador</u>", ["Spanish", "0° latitude", "two hemispheres"]),
    "Ecuador's name is simply the Spanish word for \"equator\". 🌐\n\nThe equator — 0° latitude — passes through the country, just north of its capital, Quito. Visitors can stand with one foot in the Northern Hemisphere and one in the Southern. Ecuador also governs the Galápagos Islands, which the equator crosses too.",
    "#ecuador #equator #geography #travel #facts",
    S("🌐", "One country is literally named after the equator.",
      B(0, 1, EMO("🌐", 60, 220), H("named after a *line*", 400, 140, at=.6))),
    S("🇪🇨", "Ecuador is simply the Spanish word for equator.",
      B(0, 1, VS(("Spanish", "*Ecuador*", "", "g"), ("English", "*Equator*", "", "g"), 60, size=140))),
    S("📍", "The equator, zero degrees latitude, passes through the country, just north of the capital, Quito.",
      B(0, 1, H("*0°* latitude", 60, 200), LAB("just north of quito", 320, at=.6))),
    S("🦶", "Visitors can stand with one foot in the northern hemisphere, and one in the southern.",
      B(0, 1, VS(("left foot", "*North*", "", "g"), ("right foot", "*South*", "", "g"), 60, size=150))),
    S("🐢", "Ecuador also governs the Galápagos Islands. The equator crosses those too.",
      B(0, 1, CHK(["Ecuador = Equator", "0° near Quito", "Galápagos too"], 80, step=1.0))),
))

# 21
T.append(topic(
    "nile-vs-amazon-longest-river", "Is the Nile really the longest river?",
    ("🏞️", "Nile or Amazon:", "which is longer?", "g", "The <u>longest river</u> debate", ["~6,650 km", "~6,400 km+", "measuring is hard"]),
    "Is the Nile the world's longest river? It's actually debated. 🏞️\n\nThe Nile is usually listed at about 6,650 km, and the Amazon at about 6,400 km. But some researchers argue the Amazon is longer, depending on which source stream is counted as its start, and where its mouth officially ends. Rivers have many branches, and they change over time, so measuring is surprisingly hard. The Amazon carries far more water either way.",
    "#nile #amazon #rivers #geography #facts",
    S("🏞️", "The Nile is the longest river in the world. Or is it? Scientists still argue about this.",
      B(0, 1, EMO("🏞️", 60, 220), H("still *debated*", 400, 160, at=.6))),
    S("📏", "The Nile is usually listed at about six thousand six hundred and fifty kilometres. The Amazon, about six thousand four hundred.",
      B(0, 1, VS(("Nile", "*~6,650 km*", "usual figure", "g"), ("Amazon", "*~6,400 km*", "usual figure", "g"), 60, size=115))),
    S("🔍", "But some researchers argue the Amazon is longer. It depends where you say each river starts and ends.",
      B(0, 1, FLOW([("💧", "which source?"), ("〰️", "which channel?"), ("🌊", "where's the mouth?")], 60, step=.6), H("measuring is *hard*", 520, 140, at=2.0))),
    S("🌊", "Rivers have many branches, and they change over time.",
      B(0, 1, EMO("〰️", 40, 200), H("rivers *shift*", 330, 160, at=.4))),
    S("💧", "One thing's clear: the Amazon carries far more water than any other river.",
      B(0, 1, CHK(["Nile: usually longest", "Amazon: maybe longer", "Amazon: most water"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
