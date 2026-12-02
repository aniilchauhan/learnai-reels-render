"""Learn AI Daily — Famous Tech Fails: 21 hand-written reels, cream-gold theme.

Well-documented engineering and software failures, and the lesson each one taught. Figures are as widely
reported; tone stays factual and respectful where people were harmed.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · FAMOUS TECH FAILS", end_tag="FAILS, EXPLAINED",
              end_line="Follow Learn AI Daily for one tech lesson every day.")
CTA_TAGS = "#learnai #techfails #engineering"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


def year(y, what, line=""):
    return B(0, 1, LAB(line, 40), H(f"*{y}*", 100, 260), H(what, 420, 140, at=1.0))


T = []

# 1
T.append(topic(
    "mars-climate-orbiter-units", "NASA lost a Mars probe over units",
    ("🚀", "Lost in space", "over units", "r", "The <u>Mars Climate Orbiter</u>", ["pounds vs newtons", "1999", "check units"]),
    "NASA lost a Mars spacecraft because of a unit mix-up. 🚀\n\nIn 1999, the Mars Climate Orbiter flew too close to Mars and was lost. Investigators found one team's software produced thruster data in imperial units (pound-force seconds), while another team's software expected metric (newton-seconds). The small error built up over months of flight. Lesson: always agree on — and check — units.",
    "#nasa #mars #engineering #space #lessons",
    S("🚀", "NASA lost a Mars spacecraft because two teams used different units.",
      B(0, 1, EMO("🚀", 60, 220), H("lost over *units*", 400, 150, at=.6))),
    S("🔴", "In nineteen ninety nine, the Mars Climate Orbiter flew too close to Mars, and was lost.",
      year(1999, "*lost* at Mars", "mars climate orbiter")),
    S("📏", "One team's software gave thruster data in imperial units. The other expected metric.",
      B(0, 1, VS(("team A sent", "^pound-force^", "imperial", "a"), ("team B expected", "*newtons*", "metric", "g"), 60, size=115))),
    S("📈", "The small mismatch built up over months, until the path was badly off.",
      B(0, 1, FLOW([("📏", "tiny error"), ("📈", "months of flight"), ("💥", "lost")], 60, step=.6), H("errors *add up*", 520, 150, at=2.0))),
    S("✅", "The lesson: always agree on units. And check them.",
      B(0, 1, CHK(["Agree on units", "Check interfaces", "Test end-to-end"], 80, step=1.0))),
))

# 2
T.append(topic(
    "ariane-5-number-overflow", "A rocket destroyed by one number that was too big",
    ("💥", "One number", "too big", "r", "The <u>Ariane 5</u> overflow", ["64-bit → 16-bit", "37 seconds", "reused code"]),
    "In 1996, Europe's new Ariane 5 rocket self-destructed about 37 seconds after its first launch. 💥\n\nNavigation software reused from the older Ariane 4 tried to squeeze a 64-bit number into a 16-bit space. Ariane 5 flew faster, so the value was too large — an overflow. The system crashed, the backup had the same bug, and the rocket veered off course. Lesson: reused code must be re-tested for new conditions.",
    "#ariane5 #software #bugs #space #engineering",
    S("💥", "In nineteen ninety six, a brand new rocket blew up seconds after launch. Because of one number.",
      B(0, 1, EMO("💥", 60, 220), H("one *number*", 400, 160, at=.6))),
    S("🚀", "Europe's Ariane five self destructed about thirty seven seconds into its first flight.",
      B(0, 1, NUM(0, 37, 60, " s", label="after launch", size=260, dur=1.0))),
    S("🔢", "Software reused from the older Ariane four tried to fit a sixty four bit number into a sixteen bit space.",
      B(0, 1, VS(("the value", "*64-bit*", "", "g"), ("the space", "^16-bit^", "too small", "a"), 60, size=140))),
    S("📈", "Ariane five flew faster, so the number was too big. An overflow. And the backup had the same bug.",
      B(0, 1, FLOW([("📈", "faster rocket"), ("🔢", "overflow"), ("💥", "crash")], 60, step=.6), H("same bug, *twice*", 520, 150, at=2.0))),
    S("✅", "The lesson: reused code must be tested again, for new conditions.",
      B(0, 1, CHK(["Re-test reused code", "Check value ranges", "Backups need diversity"], 80, step=1.0))),
))

# 3
T.append(topic(
    "gimli-glider-fuel-units", "The airliner that ran out of fuel mid-air",
    ("✈️", "Out of fuel", "at 41,000 ft", "r", "The <u>Gimli Glider</u>", ["kg vs pounds", "1983", "safe landing"]),
    "In 1983, an Air Canada Boeing 767 ran out of fuel in mid-air. ✈️\n\nCanada was switching to metric, and the fuel was calculated in pounds instead of kilograms — so the plane carried less than half the fuel needed. Both engines stopped. The pilots glided the jet to a former air base at Gimli, Manitoba, and landed. Everyone survived. It became known as the \"Gimli Glider\".",
    "#aviation #gimliglider #engineering #history #lessons",
    S("✈️", "In nineteen eighty three, a passenger jet ran out of fuel, high in the sky.",
      year(1983, "*no fuel* mid-air", "air canada 767")),
    S("⚖️", "Canada was switching to metric. The fuel was calculated in pounds instead of kilograms.",
      B(0, 1, VS(("should be", "*kilograms*", "", "g"), ("used", "^pounds^", "", "a"), 60, size=140))),
    S("⛽", "So the plane carried less than half the fuel it needed. Both engines stopped.",
      B(0, 1, BARS([("Needed", 100, "g"), ("On board", 45, "r")], 60, show=False), H("less than *half*", 380, 150, at=1.0))),
    S("🛬", "The pilots glided the jet to a former air base at Gimli, and landed it.",
      B(0, 1, EMO("🛬", 40, 200), H("*glided* to safety", 330, 150, at=.4))),
    S("✅", "Everyone survived. It's remembered as the Gimli Glider.",
      B(0, 1, CHK(["Unit mix-up", "Skilled pilots", "Everyone survived"], 80, step=1.0))),
))

# 4
T.append(topic(
    "kodak-invented-digital-camera", "Kodak invented the digital camera, then lost to it",
    ("📷", "Kodak invented", "digital cameras", "a", "<u>Kodak</u>'s missed future", ["1975", "film profits", "2012 bankruptcy"]),
    "Kodak invented the digital camera — and was later crushed by digital photography. 📷\n\nIn 1975, Kodak engineer Steven Sasson built an early digital camera prototype. But Kodak made huge profits from film, and was slow to fully shift. As digital cameras and then smartphones took over, film sales collapsed. Kodak filed for bankruptcy protection in 2012. Lesson: don't let today's profits stop tomorrow's product.",
    "#kodak #business #innovation #history #lessons",
    S("📷", "Kodak invented the digital camera. Then digital photography nearly destroyed Kodak.",
      B(0, 1, EMO("📷", 60, 220), H("invented, then *lost*", 400, 140, at=.6))),
    S("🔬", "In nineteen seventy five, Kodak engineer Steven Sasson built an early digital camera prototype.",
      year(1975, "a *digital* camera", "inside kodak")),
    S("🎞️", "But Kodak made huge profits from selling film. So it was slow to fully shift.",
      B(0, 1, VS(("film", "*$$$*", "today's profit", "g"), ("digital", "^later^", "tomorrow's market", "a"), 60, size=140))),
    S("📱", "Digital cameras, then smartphones, took over. Film sales collapsed.",
      B(0, 1, FLOW([("🎞️", "film"), ("📷", "digital"), ("📱", "phones")], 60, step=.6), H("the *shift*", 520, 160, at=2.0))),
    S("📉", "Kodak filed for bankruptcy protection in twenty twelve. Don't let today's profits block tomorrow.",
      year(2012, "*bankruptcy* filing", "the result")),
))

# 5
T.append(topic(
    "blockbuster-passed-on-netflix", "Blockbuster could have bought Netflix",
    ("📼", "Blockbuster said no", "to Netflix", "a", "The <u>$50 million</u> pass", ["2000", "late fees", "streaming"]),
    "Blockbuster reportedly had the chance to buy Netflix for about $50 million — and said no. 📼\n\nIn 2000, Netflix's founders reportedly offered to sell the company to Blockbuster, then the giant of video rentals. Blockbuster passed. Netflix moved into streaming, while Blockbuster, which earned a lot from late fees, was slow to change. Blockbuster filed for bankruptcy in 2010; Netflix became a global streaming giant.",
    "#netflix #blockbuster #business #startup #lessons",
    S("📼", "Blockbuster reportedly had the chance to buy Netflix, for about fifty million dollars. It said no.",
      B(0, 1, NUM(0, 50, 60, " million", prefix="$", label="the reported offer", size=200, dur=1.0))),
    S("🏪", "In two thousand, Blockbuster was the giant of video rentals. Netflix was a small DVD by mail company.",
      year(2000, "the *meeting*", "the offer")),
    S("🙅", "Blockbuster passed. It earned a lot from late fees, and was slow to change.",
      B(0, 1, EMO("🙅", 40, 200), H("*no* thanks", 330, 160, at=.4))),
    S("📺", "Netflix moved into streaming. Blockbuster filed for bankruptcy in twenty ten.",
      B(0, 1, VS(("Blockbuster", "^bankrupt^", "2010", "a"), ("Netflix", "*streaming*", "global", "g"), 60, size=130))),
    S("✅", "The lesson: the small company you ignore might be your future.",
      B(0, 1, CHK(["Watch small rivals", "Adapt early", "Don't rely on fees"], 80, step=1.0))),
))

# 6
T.append(topic(
    "knight-capital-45-minutes", "The trading bug that lost $440 million in 45 minutes",
    ("📉", "$440 million", "in 45 minutes", "r", "The <u>Knight Capital</u> glitch", ["old code", "bad deploy", "2012"]),
    "In 2012, trading firm Knight Capital lost about $440 million in roughly 45 minutes. 📉\n\nDuring a software update, new code wasn't deployed to all servers, and an old, unused feature was accidentally reactivated on one. It fired off huge numbers of unintended orders into the market. The losses nearly sank the company. Lesson: automate deployments, remove dead code and have a kill switch.",
    "#softwarebugs #trading #devops #finance #lessons",
    S("📉", "In twenty twelve, a software bug lost a trading firm about four hundred and forty million dollars. In forty five minutes.",
      B(0, 1, NUM(0, 440, 60, " million", prefix="$", label="lost in ~45 minutes", size=200, dur=1.2))),
    S("🖥️", "During a software update, new code wasn't installed on all servers.",
      B(0, 1, TOKS(["✅ server", "✅ server", "✅ server", "❌ server"], 60, step=.4), H("one *missed*", 380, 160, at=1.8))),
    S("🧟", "On one server, an old, unused feature was accidentally switched back on.",
      B(0, 1, EMO("🧟", 40, 200), H("*dead code* woke up", 330, 140, at=.4))),
    S("🌊", "It fired huge numbers of unintended orders into the market, until it was stopped.",
      B(0, 1, FLOW([("🧟", "old code"), ("📤", "rogue orders"), ("📉", "huge losses")], 60, step=.6), H("*45* minutes", 520, 160, at=2.0))),
    S("✅", "The lesson: automate deployments, delete dead code, and have a kill switch.",
      B(0, 1, CHK(["Automate deploys", "Remove dead code", "Have a kill switch"], 80, step=1.0))),
))

# 7
T.append(topic(
    "therac-25-software-safety", "The machine that taught software safety",
    ("⚕️", "When software", "safety failed", "r", "The <u>Therac-25</u> lesson", ["1985–87", "race condition", "safety rules"]),
    "The Therac-25 is one of the most studied software failures in history. ⚕️\n\nBetween 1985 and 1987, this radiation therapy machine gave several patients massive overdoses; some died. A software bug (a race condition triggered by fast operator input) could set it to a dangerous mode, and earlier models' hardware safety locks had been removed in favour of software checks. It changed how safety-critical software is designed and tested.",
    "#softwareengineering #safety #history #medicaldevices #lessons",
    S("⚕️", "This is one of the most important software failures ever. It changed how safety critical software is built.",
      B(0, 1, EMO("⚕️", 60, 220), H("a hard *lesson*", 400, 150, at=.6))),
    S("☢️", "Between nineteen eighty five and eighty seven, the Therac twenty five radiation therapy machine gave several patients massive overdoses. Some died.",
      B(0, 1, LAB("therac-25", 40), H("*1985–87*", 100, 220), H("massive *overdoses*", 420, 140, at=1.0))),
    S("⌨️", "A software bug, triggered when operators typed quickly, could set the machine to a dangerous mode.",
      B(0, 1, H("a *race condition*", 60, 150), LAB("timing-dependent bug", 300, at=.6))),
    S("🔒", "Earlier models had physical safety locks. This one relied on software checks alone.",
      B(0, 1, VS(("older models", "*hardware lock*", "", "g"), ("Therac-25", "^software only^", "", "a"), 60, size=115))),
    S("✅", "Today, safety critical systems use independent safety checks, and much stricter testing.",
      B(0, 1, CHK(["Independent safety layers", "Rigorous testing", "Take reports seriously"], 80, step=1.0))),
))

# 8
T.append(topic(
    "galaxy-note-7-battery-recall", "The phone that was banned from planes",
    ("🔥", "A phone banned", "from flights", "r", "The <u>Galaxy Note 7</u> recall", ["battery fires", "2016", "global recall"]),
    "In 2016, Samsung's Galaxy Note 7 was recalled worldwide after some batteries overheated and caught fire. 🔥\n\nEven replacement units had problems, so Samsung stopped making the phone. Airlines and regulators banned it from flights. Samsung's investigation pointed to battery design and manufacturing defects, and the company introduced a multi-step battery safety check for future phones.",
    "#samsung #battery #recall #tech #lessons",
    S("🔥", "In twenty sixteen, a brand new flagship phone was banned from aeroplanes.",
      year(2016, "*banned* from flights", "galaxy note 7")),
    S("🔋", "Some of the Galaxy Note seven's batteries overheated, and caught fire.",
      B(0, 1, EMO("🔋", 40, 200), H("batteries *overheated*", 330, 140, at=.4))),
    S("🔁", "Samsung recalled it worldwide. Even some replacement phones had problems, so production stopped.",
      B(0, 1, FLOW([("🔥", "fires"), ("🔁", "recall"), ("🛑", "production stops")], 60, step=.6), H("a *global* recall", 520, 150, at=2.0))),
    S("🔬", "Investigations pointed to battery design and manufacturing defects.",
      B(0, 1, TILES([("📐", "design"), ("🏭", "manufacturing"), ("🔋", "battery")], 60, step=.4), H("the *cause*", 440, 160, at=1.4))),
    S("✅", "Samsung then introduced a multi step battery safety check for future phones.",
      B(0, 1, CHK(["Test batteries hard", "Recall fast", "Learn and fix"], 80, step=1.0))),
))

# 9
T.append(topic(
    "crowdstrike-outage-2024", "The update that crashed millions of computers",
    ("💻", "One update,", "millions crashed", "r", "The <u>2024 CrowdStrike</u> outage", ["blue screens", "flights", "staged rollouts"]),
    "On 19 July 2024, a faulty update from cybersecurity company CrowdStrike crashed about 8.5 million Windows computers worldwide. 💻\n\nThe update was to its security software, which runs deep inside the operating system — so the error caused \"blue screen\" crashes on startup. Airlines, banks, hospitals and broadcasters were disrupted, including flight delays in India. Lesson: roll out updates in stages, so problems hit a few machines first.",
    "#crowdstrike #outage #cybersecurity #windows #lessons",
    S("💻", "In July twenty twenty four, a single software update crashed millions of computers around the world.",
      year(2024, "the *blue screen* day", "19 july")),
    S("🛡️", "It was an update to CrowdStrike's security software, which runs deep inside Windows.",
      B(0, 1, EMO("🛡️", 40, 200), H("deep in the *system*", 330, 140, at=.4))),
    S("🔵", "A faulty file caused blue screen crashes on startup. About eight and a half million computers were hit.",
      B(0, 1, NUM(0, 8.5, 60, " million", dec=1, label="windows devices affected", size=200, dur=1.0))),
    S("✈️", "Airlines, banks, hospitals and broadcasters were disrupted. Including flight delays in India.",
      B(0, 1, TILES([("✈️", "airlines"), ("🏦", "banks"), ("🏥", "hospitals")], 60, step=.4), H("*worldwide* chaos", 440, 140, at=1.4))),
    S("✅", "The lesson: roll out updates in stages, so problems hit a few machines first.",
      B(0, 1, CHK(["Staged rollouts", "Test before shipping", "Plan for recovery"], 80, step=1.0))),
))

# 10
T.append(topic(
    "heartbleed-bug", "The bug that leaked secrets from the internet",
    ("🩸", "The Heartbleed", "bug", "r", "<u>Heartbleed</u> explained", ["OpenSSL", "2014", "memory leak"]),
    "Heartbleed was a serious security bug found in 2014 in OpenSSL, software used by a huge share of secure websites. 🩸\n\nA feature called \"heartbeat\" let a computer ask a server to echo back some data. But the server didn't check the requested length — so an attacker could ask for more than they sent and receive extra memory, which could include passwords or encryption keys. Lesson: always validate input, and fund the open-source code the internet depends on.",
    "#heartbleed #cybersecurity #opensource #bugs #lessons",
    S("🩸", "In twenty fourteen, a bug was found in software protecting a huge share of secure websites. It was called Heartbleed.",
      year(2014, "*Heartbleed* found", "openssl")),
    S("💓", "A feature called heartbeat let a computer say: here's some data, send it back to prove you're alive.",
      B(0, 1, BUB("client", "Send back 'hat' (3 letters)", 60), H("a *heartbeat* check", 420, 140, at=1.0))),
    S("🐛", "But the server didn't check the length. Ask for more than you sent, and it sent extra memory too.",
      B(0, 1, BUB("attacker", "Send back 'hat' (500 letters)", 60, color="r"), H("*no* length check", 420, 140, at=1.0))),
    S("🔑", "That extra memory could include passwords, or secret encryption keys.",
      B(0, 1, TILES([("🔑", "keys"), ("🔒", "passwords"), ("📄", "private data")], 60, step=.4), H("*leaked*", 440, 170, at=1.4))),
    S("✅", "The lesson: always validate input. And support the open source code the internet relies on.",
      B(0, 1, CHK(["Validate every input", "Patch fast", "Fund open source"], 80, step=1.0))),
))

# 11
T.append(topic(
    "millennium-bridge-wobble", "The London bridge that wobbled on opening day",
    ("🌉", "The bridge that", "wobbled", "a", "London's <u>wobbly bridge</u>", ["2000", "footsteps", "dampers"]),
    "London's Millennium Bridge opened in June 2000 — and started swaying as crowds walked across. 🌉\n\nSmall sideways movements made walkers adjust their steps in sync with the sway, which pushed the bridge even more — a feedback loop. It closed two days later. Engineers added dampers (like shock absorbers), and it reopened in 2002, nicknamed the \"Wobbly Bridge\".",
    "#london #engineering #bridges #physics #lessons",
    S("🌉", "London opened a beautiful new footbridge in two thousand. Within hours, it started to wobble.",
      year(2000, "the *wobbly* bridge", "london")),
    S("🚶", "As crowds walked, the bridge swayed slightly sideways.",
      B(0, 1, WAVE(120, "sideways sway", amp=50), H("a small *sway*", 440, 150, at=1.0))),
    S("🔁", "People adjusted their steps to the sway, in sync. That pushed the bridge even more. A feedback loop.",
      B(0, 1, FLOW([("🌉", "sway"), ("🚶", "walkers sync"), ("↔️", "more sway")], 60, step=.6), H("a *feedback* loop", 520, 150, at=2.0))),
    S("🚧", "It closed two days after opening. Engineers added dampers, like shock absorbers.",
      B(0, 1, EMO("🚧", 40, 200), H("*dampers* added", 330, 150, at=.4))),
    S("✅", "It reopened in twenty oh two. Still nicknamed the Wobbly Bridge.",
      B(0, 1, CHK(["Footsteps synced", "Feedback loop", "Fixed with dampers"], 80, step=1.0))),
))

# 12
T.append(topic(
    "tacoma-narrows-bridge-collapse", "The bridge the wind twisted apart",
    ("🌬️", "Wind destroyed", "this bridge", "r", "<u>Tacoma Narrows</u>, 1940", ["flutter", "twisting", "wind tunnels"]),
    "In 1940, the Tacoma Narrows Bridge in the US collapsed just months after opening. 🌬️\n\nIt was slender and flexible. In a steady wind, it began twisting violently — an effect called aeroelastic flutter, where the motion and the wind feed each other. Dramatic film of the collapse is still shown to engineering students. No people died. Afterwards, bridge designs were tested for aerodynamics, often in wind tunnels.",
    "#engineering #bridges #physics #history #lessons",
    S("🌬️", "In nineteen forty, wind twisted a brand new bridge until it tore apart.",
      year(1940, "*Tacoma Narrows*", "usa")),
    S("🌉", "The bridge was very slender and flexible. Elegant, but too flexible.",
      B(0, 1, EMO("🌉", 40, 200), H("too *flexible*", 330, 160, at=.4))),
    S("🌀", "In a steady wind, it started twisting. The motion and the wind fed each other. This is called flutter.",
      B(0, 1, WAVE(120, "twisting motion", amp=70), H("aeroelastic *flutter*", 440, 140, at=1.0))),
    S("🎥", "The collapse was filmed. Engineering students still study that footage. No people died.",
      B(0, 1, EMO("🎥", 40, 200), H("studied to this *day*", 330, 140, at=.4))),
    S("✅", "Afterwards, bridges were tested for aerodynamics, often in wind tunnels.",
      B(0, 1, CHK(["Flexible + wind", "Flutter", "Wind-tunnel tests now"], 80, step=1.0))),
))

# 13
T.append(topic(
    "apple-maps-launch-2012", "When Apple had to apologise for its own Maps app",
    ("🗺️", "The maps that", "got lost", "a", "<u>Apple Maps</u> 2012", ["wrong places", "melted bridges", "CEO apology"]),
    "In 2012, Apple replaced Google Maps on iPhone with its own Apple Maps — and it went badly. 🗺️\n\nUsers found misplaced towns, missing places, wrong directions, and 3D views that made bridges look melted. Apple CEO Tim Cook published a public apology and even suggested people use rival map apps while Apple improved. Over the following years, Apple rebuilt much of its map data, and Maps improved a lot.",
    "#apple #applemaps #tech #business #lessons",
    S("🗺️", "In twenty twelve, Apple launched its own Maps app. Then had to apologise for it.",
      year(2012, "*Apple Maps* launch", "ios 6")),
    S("📍", "Users found misplaced towns, missing places, and wrong directions.",
      B(0, 1, TILES([("📍", "wrong places"), ("❓", "missing places"), ("↪️", "bad directions")], 60, step=.4), H("*lost* users", 440, 160, at=1.4))),
    S("🫠", "And the three D view made some bridges look like they were melting.",
      B(0, 1, EMO("🫠", 40, 200), H("*melted* bridges", 330, 150, at=.4))),
    S("✉️", "CEO Tim Cook published a public apology. He even suggested rival map apps, while Apple fixed it.",
      B(0, 1, BUB("Tim Cook", "We are extremely sorry…", 60), H("a public *apology*", 420, 140, at=1.0))),
    S("✅", "Apple rebuilt much of its map data over the next years. The lesson: maps need data, not just design.",
      B(0, 1, CHK(["Launched too early", "Owned the mistake", "Rebuilt the data"], 80, step=1.0))),
))

# 14
T.append(topic(
    "patriot-missile-clock-drift", "How a tiny clock error had tragic results",
    ("⏱️", "A tiny clock", "error", "r", "The <u>Patriot</u> timing bug", ["0.1 rounding", "100 hours", "0.34 s"]),
    "In 1991, during the Gulf War, a small timing bug had tragic consequences. ⏱️\n\nA Patriot missile defence system counted time in tenths of a second, but 0.1 can't be stored exactly in binary, so each tick was slightly off. After about 100 hours of running, the clock had drifted by about 0.34 seconds — enough to misjudge an incoming missile's position. It failed to intercept a Scud missile, and 28 US soldiers were killed. A software fix arrived a day later.",
    "#softwarebugs #history #engineering #math #lessons",
    S("⏱️", "A rounding error smaller than a millionth of a second, repeated for days, had tragic results.",
      B(0, 1, EMO("⏱️", 60, 220), H("a tiny *rounding* error", 400, 130, at=.6))),
    S("🔢", "In nineteen ninety one, a Patriot defence system counted time in tenths of a second. But point one can't be stored exactly in binary.",
      B(0, 1, VS(("decimal", "*0.1*", "exact", "g"), ("binary", "^0.0999…^", "slightly off", "a"), 60, size=125))),
    S("📈", "Each tick was slightly off. After about a hundred hours of running, the clock had drifted by about a third of a second.",
      B(0, 1, NUM(0, .34, 60, " s", dec=2, label="drift after ~100 hours", size=220, dur=1.0))),
    S("🎯", "That was enough to misjudge an incoming missile's position. It wasn't intercepted, and twenty eight US soldiers were killed.",
      B(0, 1, EMO("🎯", 40, 200), H("a *missed* intercept", 330, 140, at=.4))),
    S("✅", "A software fix arrived a day later. The lesson: tiny errors grow over time. Test long running systems.",
      B(0, 1, CHK(["Watch rounding errors", "Test long runtimes", "Ship fixes fast"], 80, step=1.0))),
))

# 15
T.append(topic(
    "pentium-fdiv-bug", "The chip that couldn't divide properly",
    ("🧮", "A CPU that", "got maths wrong", "a", "The <u>Pentium FDIV</u> bug", ["1994", "rare errors", "$475M"]),
    "In 1994, a maths professor discovered that Intel's Pentium chip sometimes gave slightly wrong answers to division. 🧮\n\nA few missing entries in a lookup table inside the chip caused rare errors in floating-point division. Intel first said most users wouldn't be affected, which angered customers. It then offered replacements and took a charge of about $475 million. Lesson: be open about flaws — trust is worth more than the cost of a fix.",
    "#intel #pentium #cpu #techhistory #lessons",
    S("🧮", "In nineteen ninety four, a professor discovered his computer's processor was getting division wrong.",
      year(1994, "a *maths* bug", "intel pentium")),
    S("📋", "A few missing entries in a lookup table inside the chip caused rare errors in division.",
      B(0, 1, TERM(["4195835 / 3145727", "correct: 1.333820…", "pentium: 1.333739…"], 60, title="fdiv bug"), H("*rare*, but wrong", 420, 150, at=2.0))),
    S("😠", "Intel first said most users wouldn't be affected. Customers were angry.",
      B(0, 1, EMO("😠", 40, 200), H("trust *lost*", 330, 160, at=.4))),
    S("💸", "Intel then offered replacements, and took a charge of about four hundred and seventy five million dollars.",
      B(0, 1, NUM(0, 475, 60, " million", prefix="$", label="intel's charge", size=200, dur=1.0))),
    S("✅", "The lesson: be open about flaws. Trust is worth more than the cost of a fix.",
      B(0, 1, CHK(["Admit mistakes fast", "Replace if needed", "Protect trust"], 80, step=1.0))),
))

# 16
T.append(topic(
    "facebook-outage-2021", "When Facebook disappeared from the internet",
    ("📴", "Facebook vanished", "for 6 hours", "r", "The <u>2021</u> outage", ["routing change", "DNS gone", "locked out"]),
    "On 4 October 2021, Facebook, Instagram and WhatsApp went offline for around six hours worldwide. 📴\n\nA mistaken command during network maintenance disconnected Facebook's data centres. As a result, the routes (BGP) telling the internet how to reach Facebook's servers disappeared, and its DNS servers became unreachable. Engineers also reportedly struggled to access systems remotely, slowing the fix. Lesson: safeguards for big changes, and backup access paths.",
    "#facebook #whatsapp #outage #networking #lessons",
    S("📴", "In October twenty twenty one, Facebook, Instagram and WhatsApp vanished from the internet, for about six hours.",
      B(0, 1, NUM(0, 6, 60, " hours", label="global outage, approx.", size=240, dur=1.0))),
    S("⌨️", "A mistaken command during network maintenance disconnected Facebook's data centres.",
      B(0, 1, EMO("⌨️", 40, 200), H("one *wrong* command", 330, 140, at=.4))),
    S("🗺️", "The routes telling the internet how to reach Facebook disappeared. Its DNS servers became unreachable.",
      B(0, 1, FLOW([("⌨️", "bad change"), ("🗺️", "routes gone"), ("❓", "DNS unreachable")], 60, step=.6), H("off the *map*", 520, 160, at=2.0))),
    S("🔐", "Engineers reportedly struggled to reach systems remotely, which slowed the fix.",
      B(0, 1, EMO("🔐", 40, 200), H("*locked out*", 330, 160, at=.4))),
    S("✅", "The lesson: safeguards for big changes, and backup ways to access your systems.",
      B(0, 1, CHK(["Safeguard big changes", "Backup access paths", "Practise recovery"], 80, step=1.0))),
))

# 17
T.append(topic(
    "excel-renamed-human-genes", "Scientists renamed human genes because of Excel",
    ("🧬", "Genes renamed", "because of Excel", "a", "The <u>Excel</u> gene problem", ["SEPT1 → date", "2020 rename", "check data types"]),
    "Scientists renamed some human genes because Microsoft Excel kept turning them into dates. 🧬\n\nGene names like SEPT1 or MARCH1 were automatically converted to dates like \"1-Sep\". A 2016 study found errors like this in many published gene lists. In 2020, the official gene naming committee (HGNC) renamed some genes — for example SEPT1 became SEPTIN1 and MARCH1 became MARCHF1. Lesson: check how your tools change your data.",
    "#excel #science #genetics #data #lessons",
    S("🧬", "Scientists actually renamed some human genes, because of Microsoft Excel.",
      B(0, 1, EMO("🧬", 60, 220), H("renamed for *Excel*", 400, 140, at=.6))),
    S("📅", "Gene names like SEPT one or MARCH one were automatically turned into dates.",
      B(0, 1, VS(("typed", "*SEPT1*", "a gene", "g"), ("Excel showed", "^1-Sep^", "a date", "a"), 60, size=140))),
    S("📄", "A twenty sixteen study found errors like this in many published gene lists.",
      B(0, 1, EMO("📄", 40, 200), H("errors in *papers*", 330, 150, at=.4))),
    S("✏️", "In twenty twenty, the gene naming committee renamed some genes. SEPT one became SEPTIN one.",
      B(0, 1, TOKS(["SEPT1 → SEPTIN1", "MARCH1 → MARCHF1"], 60, step=.6), H("*new* names", 380, 160, at=1.6))),
    S("✅", "The lesson: check how your tools quietly change your data.",
      B(0, 1, CHK(["Watch auto-formatting", "Set column types", "Double-check data"], 80, step=1.0))),
))

# 18
T.append(topic(
    "toy-story-2-almost-deleted", "Toy Story 2 was almost deleted",
    ("🗑️", "A movie almost", "deleted", "a", "The <u>Toy Story 2</u> rescue", ["delete command", "backup failed", "home copy"]),
    "Toy Story 2 was almost lost before release. 🗑️\n\nAccording to people who worked at Pixar, during production a command accidentally started deleting the film's files from the company's servers. The regular backups turned out not to be working properly. The film was largely saved because the technical director had a copy at home, used while working remotely after having a baby. Lesson: test your backups — a backup you've never restored is just a hope.",
    "#pixar #toystory #backup #tech #lessons",
    S("🗑️", "Toy Story two was almost deleted, before it was ever released.",
      B(0, 1, EMO("🗑️", 60, 220), H("almost *deleted*", 400, 150, at=.6))),
    S("⌨️", "According to Pixar staff, a command accidentally started deleting the film's files from the servers.",
      B(0, 1, TERM(["$ delete files...", "woody/ ... removed", "scenes/ ... removed"], 60, title="servers"), H("files *vanishing*", 420, 150, at=2.0))),
    S("💾", "And the regular backups turned out not to be working properly.",
      B(0, 1, VS(("expected", "*backup*", "", "g"), ("reality", "~not working~", "", "r"), 60, size=125))),
    S("🏠", "The film was largely saved, because the technical director had a copy at home. She'd been working remotely after having a baby.",
      B(0, 1, EMO("🏠", 40, 200), H("saved by a *home copy*", 330, 130, at=.4))),
    S("✅", "The lesson: test your backups. A backup you've never restored is just a hope.",
      B(0, 1, CHK(["Back up regularly", "Test restoring", "Keep an extra copy"], 80, step=1.0))),
))

# 19
T.append(topic(
    "google-glass-consumer-flop", "Why Google Glass flopped with consumers",
    ("👓", "Google Glass", "flopped. Why?", "a", "<u>Google Glass</u> lessons", ["$1,500", "privacy", "no clear use"]),
    "Google Glass looked like the future in 2013 — but the consumer version flopped. 👓\n\nThe early Explorer Edition cost about $1,500. Its built-in camera made people around wearers uncomfortable about privacy, and some venues banned it. It also lacked a clear everyday use, and the battery life was short. Google stopped selling the consumer prototype in 2015 and later focused Glass on workplaces like factories. Lesson: cool tech still needs social acceptance and a clear purpose.",
    "#googleglass #google #ar #tech #lessons",
    S("👓", "In twenty thirteen, Google Glass looked like the future. Then it flopped with consumers.",
      year(2013, "*Google Glass*", "explorer edition")),
    S("💰", "The early version cost about one thousand five hundred dollars.",
      B(0, 1, NUM(0, 1500, 60, "", prefix="$", label="explorer edition price", size=220, dur=1.0))),
    S("📷", "Its built in camera made people around wearers uncomfortable. Some places banned it.",
      B(0, 1, EMO("📷", 40, 200), H("*privacy* worries", 330, 150, at=.4))),
    S("🤷", "It also lacked a clear everyday use. And the battery didn't last long.",
      B(0, 1, TILES([("💰", "expensive"), ("📷", "privacy"), ("🤷", "unclear use")], 60, step=.4), H("why it *flopped*", 440, 150, at=1.4))),
    S("🏭", "Google later focused it on workplaces, like factories. The lesson: tech needs a clear purpose, and social acceptance.",
      B(0, 1, CHK(["Clear purpose", "Fair price", "Social acceptance"], 80, step=1.0))),
))

# 20
T.append(topic(
    "segway-hype-vs-reality", "The invention that was supposed to change cities",
    ("🛴", "Hyped to change", "cities", "a", "The <u>Segway</u> story", ["2001 hype", "$5,000", "2020 end"]),
    "The Segway was hyped as an invention that would change how cities are designed. 🛴\n\nThe self-balancing scooter, unveiled in 2001, used gyroscopes and sensors to stay upright. But it cost around $5,000, rules about where it could be ridden were unclear, and many people felt awkward using it. It found niches — tours, security patrols, warehouses — and production of the original model ended in 2020. Its ideas live on in today's self-balancing scooters.",
    "#segway #invention #startup #tech #lessons",
    S("🛴", "Before it launched, the Segway was hyped as an invention that would change how cities are built.",
      B(0, 1, EMO("🛴", 60, 220), H("massive *hype*", 400, 150, at=.6))),
    S("⚖️", "Unveiled in two thousand one, it used gyroscopes and sensors to balance itself.",
      year(2001, "*self-balancing*", "unveiled")),
    S("💰", "But it cost around five thousand dollars. And rules about where you could ride it were unclear.",
      B(0, 1, TILES([("💰", "~$5,000"), ("🚫", "unclear rules"), ("😬", "felt awkward")], 60, step=.4), H("the *problems*", 440, 150, at=1.4))),
    S("🏬", "It found niches. Tours, security patrols, and warehouses.",
      B(0, 1, VS(("promised", "^change cities^", "", "a"), ("reality", "*niches*", "", "g"), 60, size=125))),
    S("✅", "Production of the original model ended in twenty twenty. The lesson: hype isn't product market fit.",
      B(0, 1, CHK(["Clever tech", "Price & rules matter", "Hype ≠ demand"], 80, step=1.0))),
))

# 21
T.append(topic(
    "leap-second-bug-2012", "How one extra second crashed websites",
    ("⏰", "One extra second", "broke websites", "a", "The <u>leap second</u> bug", ["23:59:60", "2012", "time is hard"]),
    "On 30 June 2012, the world added one \"leap second\" to clocks — and some websites crashed. ⏰\n\nLeap seconds keep clock time aligned with Earth's slightly irregular rotation. A minute had 61 seconds (23:59:60). Bugs in how some Linux systems handled it caused heavy CPU usage and crashes; sites including Reddit reported problems. Many companies now \"smear\" the extra second gradually over a day, and leap seconds are planned to be phased out by 2035.",
    "#leapsecond #software #bugs #linux #lessons",
    S("⏰", "In twenty twelve, adding one extra second to the world's clocks crashed some websites.",
      year(2012, "the *leap second*", "30 june")),
    S("🌍", "Leap seconds keep clocks in step with Earth's slightly irregular spin.",
      B(0, 1, EMO("🌍", 40, 200), H("Earth isn't *perfect*", 330, 140, at=.4))),
    S("🕛", "That night, one minute had sixty one seconds. The clock showed twenty three, fifty nine, sixty.",
      B(0, 1, H("*23:59:60*", 60, 220), LAB("a 61-second minute", 340, at=.6))),
    S("🔥", "Bugs in how some Linux systems handled it caused heavy CPU use and crashes. Sites like Reddit reported problems.",
      B(0, 1, FLOW([("⏰", "extra second"), ("🐛", "time bug"), ("🔥", "CPU overload")], 60, step=.6), H("*crashes*", 520, 170, at=2.0))),
    S("✅", "Many companies now smear the extra second over a day. And leap seconds are planned to be phased out by twenty thirty five.",
      B(0, 1, CHK(["Time is hard", "Smear the second", "Phase-out by 2035"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
