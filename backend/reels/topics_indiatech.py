"""Learn AI Daily — India Tech: 21 hand-written reels, cream-gold theme.

India's space missions, digital public infrastructure and engineering stories. Documented facts only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · INDIA TECH", end_tag="INDIA, EXPLAINED",
              end_line="Follow Learn AI Daily for India's tech stories, explained.")
CTA_TAGS = "#learnai #indiatech #madeinindia"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "chandrayaan-3-south-pole-landing", "How India landed near the Moon's south pole",
    ("🌙", "First near the", "Moon's south pole", "g", "How <u>Chandrayaan-3</u> landed", ["Vikram", "Pragyan", "23 Aug 2023"]),
    "On 23 August 2023, India's Chandrayaan-3 made history. 🌙\n\nThe Vikram lander touched down near the Moon's south pole — the first mission ever to land in that region — making India the fourth country to soft-land on the Moon. The Pragyan rover then rolled out to study the surface. India now marks 23 August as National Space Day.",
    "#chandrayaan3 #isro #moon #space #india",
    S("🌙", "On the twenty third of August, twenty twenty three, India did something no country had done before.",
      B(0, 1, EMO("🌙", 60, 220), H("*23 August 2023*", 400, 140, at=.6))),
    S("🛬", "Chandrayaan three's Vikram lander touched down near the Moon's south pole. The first mission ever to land in that region.",
      B(0, 1, H("first near the|*south pole*", 60, 150), LAB("Vikram lander", 420, at=.8))),
    S("🌍", "That made India the fourth country to soft land on the Moon, after the Soviet Union, the United States and China.",
      B(0, 1, TOKS(["🇷🇺 USSR", "🇺🇸 USA", "🇨🇳 China", "🇮🇳 India"], 60, step=.5), H("country *number 4*", 360, 140, at=2.2))),
    S("🤖", "Then the Pragyan rover rolled out of the lander, and studied the lunar surface.",
      B(0, 1, FLOW([("🛬", "Vikram lands"), ("🤖", "Pragyan rolls out"), ("🔬", "studies soil")], 60, step=.6), H("rover *on the Moon*", 520, 140, at=2.0))),
    S("🇮🇳", "Why the south pole? Scientists think its shadowed craters may hold water ice. India now celebrates twenty third August as National Space Day.",
      B(0, 1, EMO("🧊", 40, 200), H("water ice *hunt*", 330, 150, at=.4), H("_23 Aug = National Space Day_", 520, 80, at=1.2))),
))

# 2
T.append(topic(
    "mangalyaan-mars-on-first-try", "How India reached Mars on its first try",
    ("🔴", "Mars on the", "first attempt", "g", "The <u>Mangalyaan</u> story", ["2014", "first try", "low cost"]),
    "India reached Mars on its very first attempt. 🔴\n\nThe Mars Orbiter Mission, Mangalyaan, entered Mars orbit on 24 September 2014. India became the first country to do it on a maiden attempt, and the first Asian nation to reach Mars orbit. It cost around ₹450 crore — famously less than some Hollywood space movies.",
    "#mangalyaan #isro #mars #space #india",
    S("🔴", "Most countries' first missions to Mars failed. India got there on its very first try.",
      B(0, 1, EMO("🔴", 60, 220), H("Mars, *first try*", 400, 150, at=.6))),
    S("🚀", "The Mars Orbiter Mission, Mangalyaan, launched in November twenty thirteen, and entered Mars orbit on twenty fourth September twenty fourteen.",
      B(0, 1, FLOW([("🚀", "Nov 2013 launch"), ("🌌", "300 days"), ("🔴", "Sep 2014 orbit")], 60, step=.6), H("the *journey*", 520, 150, at=2.0))),
    S("🏆", "India became the first country to reach Mars orbit on its maiden attempt, and the first Asian nation to reach Mars orbit.",
      B(0, 1, TILES([("🥇", "first try"), ("🌏", "first in Asia")], 60, step=.5, size=280), H("*two* records", 440, 150, at=1.2))),
    S("💰", "And it cost around four hundred and fifty crore rupees. Famously less than some Hollywood space movies.",
      B(0, 1, NUM(0, 450, 60, " crore", prefix="₹", label="mission cost", size=220, dur=1.0), H("*frugal* engineering", 420, 130, at=1.4))),
    S("💡", "The secret: smart reuse of proven rocket tech, and patient orbit raising using Earth's gravity, instead of a giant rocket.",
      B(0, 1, CHK(["Reused proven rockets", "Gradual orbit raising", "Small, focused payload"], 80, step=1.0))),
))

# 3
T.append(topic(
    "isro-104-satellites-one-launch", "How ISRO launched 104 satellites in one go",
    ("🛰️", "104 satellites,", "one rocket", "g", "ISRO's <u>PSLV-C37</u> record", ["2017", "PSLV", "precise timing"]),
    "In February 2017, one ISRO rocket put 104 satellites into orbit. 🛰️\n\nPSLV-C37 carried one main Indian satellite and 103 small ones, mostly from other countries. They were released one after another in a precise sequence so none would collide. It was a world record for a single launch at the time.",
    "#isro #pslv #space #satellites #india",
    S("🛰️", "One rocket. One hundred and four satellites. ISRO did that in February twenty seventeen.",
      B(0, 1, NUM(0, 104, 60, "", label="satellites, one launch", size=260, dur=1.2), H("*one* rocket", 420, 150, at=1.6))),
    S("🚀", "The rocket was PSLV C thirty seven. India's reliable workhorse launcher.",
      B(0, 1, EMO("🚀", 40, 200), H("the *PSLV*", 330, 160, at=.4))),
    S("📦", "It carried one main Indian satellite, and a hundred and three small ones, mostly from other countries.",
      B(0, 1, VS(("main", "*1*", "Indian satellite", "g"), ("small", "^103^", "mostly foreign", "a"), 60, size=200))),
    S("⏱️", "They were released one after another, in a precise sequence and direction, so none of them would collide.",
      B(0, 1, SCATTER("🛰️", [[150, 50], [300, 120], [460, 60], [620, 140], [780, 60], [900, 150], [380, 250], [700, 260]], 40, size=60),
        H("released in *sequence*", 400, 130, at=1.2))),
    S("🏆", "It was a world record for a single launch at the time. And it earned ISRO a lot of business from other countries.",
      B(0, 1, CHK(["World record in 2017", "Precise release timing", "Global customers"], 80, step=1.0))),
))

# 4
T.append(topic(
    "aditya-l1-sun-mission", "How India studies the Sun from 15 lakh km away",
    ("☀️", "India's mission", "to watch the Sun", "g", "How <u>Aditya-L1</u> works", ["L1 point", "1.5 million km", "no eclipses"]),
    "India has a spacecraft watching the Sun all day, every day. ☀️\n\nAditya-L1 launched in September 2023 and reached a halo orbit around Lagrange point L1 in January 2024 — about 1.5 million km from Earth. At L1, the pull of the Sun and Earth balance out, so it can stay in position and watch the Sun without any eclipses.",
    "#adityal1 #isro #sun #space #india",
    S("☀️", "India has a spacecraft that watches the Sun every second of every day. No night. No eclipses.",
      B(0, 1, EMO("☀️", 60, 220), H("watching the *Sun*", 400, 140, at=.6))),
    S("🚀", "Aditya L one launched in September twenty twenty three, and reached its special orbit in January twenty twenty four.",
      B(0, 1, FLOW([("🚀", "Sep 2023"), ("🌌", "long cruise"), ("🎯", "Jan 2024 at L1")], 60, step=.6), H("the *journey*", 520, 150, at=2.0))),
    S("📏", "It sits near a point called L one, about one point five million kilometres from Earth. Roughly four times farther than the Moon.",
      B(0, 1, NUM(0, 15, 60, " lakh km", label="distance from Earth", size=220, dur=1.0), H("*4×* the Moon's distance", 420, 130, at=1.4))),
    S("⚖️", "At L one, the pulls of the Sun and Earth balance out, so the spacecraft can stay in position with very little fuel.",
      B(0, 1, VS(("Sun's pull", "*☀️*", "", "g"), ("Earth's pull", "*🌍*", "", "g"), 60), H("*balance*", 580, 160, at=1.6))),
    S("🔭", "From there, nothing ever blocks its view. It studies solar flares and solar wind that can affect satellites and power grids.",
      B(0, 1, CHK(["No eclipses", "Watches solar flares", "Protects satellites"], 80, step=1.0))),
))

# 5
T.append(topic(
    "navic-indias-own-gps", "India has its own GPS. It's called NavIC",
    ("🧭", "India has", "its own GPS", "g", "How <u>NavIC</u> works", ["satellites", "India region", "phones"]),
    "Did you know India has its own satellite navigation system? 🧭\n\nNavIC (Navigation with Indian Constellation), built by ISRO, uses a group of satellites designed to cover India and the region around it — up to about 1,500 km beyond India's borders. It means India isn't fully dependent on foreign systems like the US-run GPS. Some newer phones support NavIC alongside GPS.",
    "#navic #isro #gps #navigation #india",
    S("🧭", "When you open maps, your phone probably uses GPS, run by the United States. But India has its own system too.",
      B(0, 1, EMO("🧭", 60, 220), H("India's *own* GPS", 400, 140, at=.6))),
    S("🛰️", "It's called NavIC, short for Navigation with Indian Constellation. Built by ISRO.",
      B(0, 1, H("*NavIC*", 60, 220), LAB("navigation with indian constellation", 330, at=.6))),
    S("🗺️", "Instead of covering the whole world, its satellites are designed to cover India, and about fifteen hundred kilometres around it.",
      B(0, 1, VS(("GPS", "^🌍^", "whole world", "a"), ("NavIC", "*🇮🇳*", "India + region", "g"), 60))),
    S("🛡️", "Why does it matter? In a crisis, India isn't fully dependent on a foreign navigation system.",
      B(0, 1, EMO("🛡️", 40, 200), H("*independence*", 330, 160, at=.4))),
    S("📱", "Some newer phones support NavIC alongside GPS. Check your phone's specs for NavIC support.",
      B(0, 1, CHK(["Built by ISRO", "Covers India + region", "Check your phone specs"], 80, step=1.0))),
))

# 6
T.append(topic(
    "chandrayaan-1-water-on-moon", "How an Indian mission helped find water on the Moon",
    ("💧", "Water on", "the Moon?", "g", "<u>Chandrayaan-1</u>'s big find", ["2008", "NASA instrument", "water signs"]),
    "India's first Moon mission helped change what we know about the Moon. 💧\n\nChandrayaan-1 launched in October 2008. One of its instruments, NASA's Moon Mineralogy Mapper, detected signs of water molecules and hydroxyl on the lunar surface — results announced in 2009. It showed the Moon isn't as bone-dry as scientists believed.",
    "#chandrayaan1 #isro #moon #nasa #space",
    S("💧", "For decades, scientists thought the Moon was bone dry. India's first Moon mission helped prove otherwise.",
      B(0, 1, EMO("🌕", 60, 220), H("a *dry* Moon?", 400, 150, at=.6))),
    S("🚀", "Chandrayaan one launched in October twenty zero eight, carrying instruments from India and other countries.",
      B(0, 1, EMO("🚀", 40, 200), H("*Oct 2008*", 330, 160, at=.4))),
    S("🔬", "One of them, NASA's Moon Mineralogy Mapper, measured how sunlight reflected off the surface.",
      B(0, 1, FLOW([("☀️", "sunlight"), ("🌕", "Moon surface"), ("🔬", "light sensor")], 60, step=.6), H("reading the *light*", 520, 140, at=2.0))),
    S("💧", "It detected signs of water molecules and hydroxyl, spread across the lunar surface. The results were announced in twenty zero nine.",
      B(0, 1, VS(("before", "~dry~", "old belief", "r"), ("after", "*water signs*", "2009 results", "g"), 60, size=150))),
    S("🌙", "That discovery is a big reason missions like Chandrayaan three went looking near the south pole.",
      B(0, 1, CHK(["2008 launch", "Water signs found", "Led to south pole missions"], 80, step=1.0))),
))

# 7
T.append(topic(
    "isro-reusable-launch-vehicle-landing", "ISRO's space plane that lands itself",
    ("✈️", "A rocket that", "lands like a plane", "g", "ISRO's <u>reusable launch vehicle</u>", ["autonomous", "runway", "reuse"]),
    "ISRO is building a space plane that can land itself on a runway. ✈️\n\nIn its Reusable Launch Vehicle landing experiments (RLV-LEX), starting in 2023, a winged test vehicle was dropped from a helicopter at a height and then glided and landed autonomously on a runway in Chitradurga, Karnataka. The goal: rockets that can be reused instead of thrown away, cutting launch costs.",
    "#isro #rlv #space #reusablerocket #india",
    S("✈️", "Most rockets are used once and thrown away. ISRO is working on one that comes back and lands on a runway.",
      B(0, 1, VS(("today", "^🚀 once^", "thrown away", "a"), ("goal", "*✈️ reuse*", "land & fly again", "g"), 60, size=140))),
    S("🚁", "In landing experiments starting in twenty twenty three, a winged test vehicle was lifted by a helicopter, and released high above the ground.",
      B(0, 1, FLOW([("🚁", "helicopter lift"), ("🪂", "released"), ("✈️", "glides")], 60, step=.6), H("dropped from the *sky*", 520, 130, at=2.0))),
    S("🛬", "Then it glided down and landed on a runway in Chitradurga, Karnataka, completely on its own.",
      B(0, 1, EMO("🛬", 40, 200), H("*autonomous* landing", 330, 140, at=.4))),
    S("💰", "Why? Reusing a vehicle can cut the cost of reaching space dramatically.",
      B(0, 1, LAB("cost per launch", 20), BARS([("Use once", 90, "a"), ("Reuse", 35, "g")], 100, show=False), H("reuse = *cheaper*", 420, 140, at=1.4))),
    S("🚀", "It's an early step. But it's the same idea that's transforming spaceflight around the world.",
      B(0, 1, CHK(["Winged vehicle", "Self-landing", "Aim: reusable rockets"], 80, step=1.0))),
))

# 8
T.append(topic(
    "how-aadhaar-works", "How Aadhaar knows it's really you",
    ("🪪", "12 digits that", "prove it's you", "g", "How <u>Aadhaar</u> works", ["biometrics", "UIDAI", "authentication"]),
    "How does Aadhaar prove you are you? 🪪\n\nAadhaar is a 12-digit number issued by UIDAI, linked to your demographic details and biometrics — fingerprints, iris scans and a photo. When you verify (eKYC), your fingerprint or an OTP to your registered mobile is checked against UIDAI's records, which reply yes or no. More than 130 crore Aadhaar numbers have been generated.\n\nTip: lock your biometrics in the mAadhaar app or UIDAI site when not in use.",
    "#aadhaar #uidai #digitalindia #india #identity",
    S("🪪", "One twelve digit number that can prove it's really you, almost anywhere in India. How does Aadhaar work?",
      B(0, 1, TOKS(["XXXX", "XXXX", "1234"], 60, step=.4), H("*12 digits*", 360, 160, at=1.4))),
    S("👆", "When you enrol, UIDAI records your details and biometrics. Fingerprints, iris scans and a photo.",
      B(0, 1, TILES([("👆", "fingerprints"), ("👁️", "iris scans"), ("📷", "photo")], 60, step=.4), H("your *biometrics*", 440, 140, at=1.4))),
    S("✅", "To verify, your fingerprint or an OTP to your registered mobile is checked against UIDAI's records. They reply, yes or no.",
      B(0, 1, FLOW([("👆", "fingerprint / OTP"), ("🏛️", "UIDAI check"), ("✅", "yes / no")], 60, step=.6), H("a simple *yes or no*", 520, 130, at=2.0))),
    S("🇮🇳", "More than a hundred and thirty crore Aadhaar numbers have been generated. It's one of the largest ID systems in the world.",
      B(0, 1, NUM(0, 130, 60, "+ crore", label="Aadhaar numbers generated", size=220, dur=1.2), H("*massive* scale", 420, 140, at=1.6))),
    S("🔒", "Safety tip: lock your biometrics in the m Aadhaar app or on the UIDAI website when you don't need them.",
      B(0, 1, CHK(["Lock biometrics", "Use masked Aadhaar", "Never share OTPs"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-digilocker-works", "Why you don't need to carry physical documents",
    ("📂", "Your documents,", "officially on your phone", "g", "How <u>DigiLocker</u> works", ["issued docs", "legally valid", "no photocopies"]),
    "Forgot your driving licence at home? DigiLocker can help. 📂\n\nDigiLocker is the government's digital document wallet. Documents \"issued\" into it — like driving licence, vehicle RC, marksheets — come directly from the issuing authority, so they can't be faked. Issued documents in DigiLocker are treated as valid like the originals under IT rules, and traffic police have been advised to accept them.",
    "#digilocker #digitalindia #documents #india #govtech",
    S("📂", "Forgot your driving licence at home? There's an official way to show it on your phone.",
      B(0, 1, EMO("📂", 60, 220), H("documents *on your phone*", 400, 120, at=.6))),
    S("🏛️", "DigiLocker is the government's digital document wallet. Linked to your Aadhaar.",
      B(0, 1, TILES([("🚗", "driving licence"), ("📄", "vehicle RC"), ("🎓", "marksheets")], 60, step=.4), H("*official* wallet", 440, 140, at=1.4))),
    S("🔗", "The key idea: issued documents come directly from the issuing authority, like the transport department or a board. Not a scanned photo.",
      B(0, 1, VS(("scanned copy", "~📷~", "easy to fake", "r"), ("issued doc", "*🏛️*", "straight from source", "g"), 60))),
    S("⚖️", "Issued documents in DigiLocker are treated as valid like the originals under IT rules. Traffic police have been advised to accept them.",
      B(0, 1, EMO("⚖️", 40, 200), H("*legally valid*", 330, 160, at=.4))),
    S("✅", "Set it up once, pull your documents in, and stop carrying photocopies everywhere.",
      B(0, 1, CHK(["Sign up with Aadhaar", "Pull issued documents", "Show at checks"], 80, step=1.0))),
))

# 10
T.append(topic(
    "what-is-india-stack", "India Stack: the digital rails behind everything",
    ("🧱", "The digital rails", "India runs on", "g", "What is <u>India Stack</u>?", ["identity", "payments", "data"]),
    "Aadhaar, UPI and DigiLocker aren't separate ideas — together they're called India Stack. 🧱\n\nIt's a set of open digital building blocks: identity (Aadhaar, eKYC), payments (UPI) and data sharing with consent (DigiLocker, Account Aggregator). Because they're open, banks and startups can plug in and build services quickly. Other countries now study it as \"digital public infrastructure\".",
    "#indiastack #upi #aadhaar #digitalindia #fintech",
    S("🧱", "Opening a bank account in minutes, paying with a QR code, showing documents on your phone. They all run on the same digital rails.",
      B(0, 1, EMO("🧱", 60, 220), H("India's *digital rails*", 400, 130, at=.6))),
    S("🪪", "Layer one, identity. Aadhaar and eKYC prove who you are, instantly.",
      B(0, 1, H("1 · *IDENTITY*", 60, 150), LAB("aadhaar · ekyc", 280, at=.4))),
    S("💸", "Layer two, payments. UPI moves money between any bank and any app.",
      B(0, 1, H("2 · *PAYMENTS*", 60, 150), LAB("upi", 280, at=.4))),
    S("📂", "Layer three, data, shared only with your consent. DigiLocker for documents, and Account Aggregators for financial data.",
      B(0, 1, H("3 · *DATA*", 60, 150), LAB("digilocker · account aggregator", 280, at=.4), H("_shared only with consent_", 420, 80, at=1.2))),
    S("🌍", "Because these blocks are open, banks and startups plug in and build fast. Together they're called India Stack, and other countries now study it.",
      B(0, 1, CHK(["Identity", "Payments", "Data with consent", "Open for anyone to build"], 80, step=.8))),
))

# 11
T.append(topic(
    "how-cowin-scaled", "How CoWIN handled 220 crore vaccine doses",
    ("💉", "220 crore doses,", "one platform", "g", "How <u>CoWIN</u> scaled", ["registration", "slots", "QR certificate"]),
    "During India's COVID-19 vaccination drive, one platform kept track of over 220 crore doses. 💉\n\nCoWIN handled registration, slot booking and vaccination records, and issued digital certificates with a QR code that could be verified anywhere. People without smartphones could be registered at centres. It became one of the largest digital health platforms in the world.",
    "#cowin #digitalindia #vaccination #govtech #india",
    S("💉", "India gave over two hundred and twenty crore vaccine doses. One digital platform recorded every single one.",
      B(0, 1, NUM(0, 220, 60, "+ crore", label="vaccine doses recorded", size=220, dur=1.2), H("*one* platform", 420, 150, at=1.6))),
    S("📱", "CoWIN handled registration and slot booking. With apps and websites plugging into it.",
      B(0, 1, FLOW([("📱", "register"), ("📅", "book slot"), ("💉", "get dose")], 60, step=.6), H("book in *minutes*", 520, 140, at=2.0))),
    S("🏥", "People without smartphones could be registered directly at vaccination centres.",
      B(0, 1, EMO("🏥", 40, 200), H("*walk-in* registration", 330, 130, at=.4))),
    S("📜", "Each dose was recorded, and you got a digital certificate with a QR code, verifiable anywhere, even abroad.",
      B(0, 1, VS(("paper card", "^📄^", "easy to fake", "a"), ("QR certificate", "*📲*", "instantly verifiable", "g"), 60))),
    S("🌍", "It became one of the largest digital health platforms in the world.",
      B(0, 1, CHK(["Registration + slots", "Every dose recorded", "QR certificates"], 80, step=1.0))),
))

# 12
T.append(topic(
    "what-is-rupay", "RuPay: India's own card network",
    ("💳", "Visa, Mastercard…", "and RuPay", "g", "What is <u>RuPay</u>?", ["NPCI", "2012", "UPI credit"]),
    "Visa and Mastercard are American. RuPay is India's own. 💳\n\nRuPay is a card payment network launched in 2012 by NPCI — the same organisation behind UPI. Because transactions are processed within India, costs can be lower for banks and merchants. RuPay credit cards can also be linked to UPI, so you can pay by scanning a QR code using your credit card.",
    "#rupay #npci #upi #creditcard #fintech",
    S("💳", "Look at your debit card. Visa, Mastercard, or RuPay? The first two are American. RuPay is India's own.",
      B(0, 1, TILES([("🇺🇸", "Visa"), ("🇺🇸", "Mastercard"), ("🇮🇳", "RuPay")], 60, step=.4), H("*India's* network", 440, 140, at=1.4))),
    S("🏛️", "RuPay was launched in twenty twelve by NPCI. The same organisation that later built UPI.",
      B(0, 1, EMO("🏛️", 40, 200), H("by *NPCI*", 330, 160, at=.4), H("_launched 2012_", 520, 80, at=1.0))),
    S("🔁", "A card network is what carries a payment from the shop's machine to your bank and back.",
      B(0, 1, FLOW([("🏪", "shop"), ("💳", "card network"), ("🏦", "your bank")], 60, step=.6), H("the *network*", 520, 150, at=2.0))),
    S("💰", "Because RuPay processes payments within India, costs can be lower for banks and merchants.",
      B(0, 1, EMO("💰", 40, 200), H("*lower* costs", 330, 160, at=.4))),
    S("📲", "Bonus: RuPay credit cards can be linked to UPI. So you can pay by scanning a QR code, using your credit card.",
      B(0, 1, CHK(["India's own network", "Lower costs", "Credit card on UPI"], 80, step=1.0))),
))

# 13
T.append(topic(
    "what-is-digital-rupee", "What is the digital rupee (e₹)?",
    ("₹", "Cash, but", "digital", "g", "What is the <u>digital rupee</u>?", ["RBI", "CBDC", "pilot 2022"]),
    "Is the digital rupee the same as UPI? No. ₹\n\nThe e₹ is a central bank digital currency (CBDC) issued by the Reserve Bank of India — like cash, but in digital form. RBI started pilots in 2022. With UPI, money moves between bank accounts; with e₹, the digital currency itself sits in your wallet, like notes in your pocket.",
    "#digitalrupee #rbi #cbdc #fintech #india",
    S("₹", "UPI, wallets, and now the digital rupee. Isn't that all the same thing? Not quite.",
      B(0, 1, H("*e₹*", 60, 260), LAB("the digital rupee", 360, at=.6))),
    S("🏛️", "The digital rupee is issued directly by the Reserve Bank of India. It's a central bank digital currency, or CBDC.",
      B(0, 1, EMO("🏛️", 40, 200), H("issued by *RBI*", 330, 150, at=.4))),
    S("💵", "Think of it as cash, but digital. The currency itself sits in your e rupee wallet, like notes in your pocket.",
      B(0, 1, VS(("UPI", "^bank → bank^", "moves account money", "a"), ("e₹", "*digital cash*", "sits in your wallet", "g"), 60, size=120))),
    S("🧪", "RBI started pilots in twenty twenty two, first for banks, then for the public in selected cities and banks.",
      B(0, 1, FLOW([("🏦", "wholesale pilot"), ("👥", "retail pilot"), ("📈", "expanding")], 60, step=.6), H("started *2022*", 520, 150, at=2.0))),
    S("✅", "It's still growing. But it shows how even cash is going digital.",
      B(0, 1, CHK(["Issued by RBI", "Digital cash", "Not the same as UPI"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-india-got-cheap-mobile-data", "How India got some of the cheapest mobile data in the world",
    ("📶", "Why is data", "so cheap in India?", "g", "India's <u>data price</u> crash", ["2016", "4G", "competition"]),
    "Why is mobile data in India so cheap? 📶\n\nAfter Reliance Jio launched its 4G service in 2016 with free data and very low prices, competitors had to cut prices too. Data costs fell dramatically, data use exploded, and India became one of the cheapest places in the world for mobile data. Cheap data fuelled UPI, short videos and online classes.",
    "#jio #mobiledata #4g #digitalindia #telecom",
    S("📶", "Today, many Indians use one point five GB or more of data every day. A few years ago, one GB a month felt like a lot.",
      B(0, 1, VS(("before", "^1 GB / month^", "", "a"), ("now", "*1.5 GB / day*", "", "g"), 60, size=110))),
    S("🚀", "In twenty sixteen, Reliance Jio launched its 4G network with free data at first, then very low prices.",
      B(0, 1, EMO("🚀", 40, 200), H("*2016* changed it", 330, 150, at=.4))),
    S("📉", "Competitors had to cut prices too. Data costs in India fell dramatically.",
      B(0, 1, LAB("price of 1 GB", 20), BARS([("Before 2016", 90, "a"), ("After", 10, "g")], 100, show=False), H("price *crash*", 420, 150, at=1.4))),
    S("📈", "Data use exploded, and India became one of the cheapest places in the world for mobile data.",
      B(0, 1, EMO("📈", 40, 200), H("usage *exploded*", 330, 150, at=.4))),
    S("📱", "Cheap data fuelled UPI payments, short videos, online classes and millions of new internet users.",
      B(0, 1, TILES([("💸", "UPI"), ("🎬", "short videos"), ("🎓", "online classes")], 60, step=.4), H("what it *unlocked*", 440, 140, at=1.4))),
))

# 15
T.append(topic(
    "how-vande-bharat-works", "Why Vande Bharat has no engine in front",
    ("🚄", "Where's the", "engine?", "g", "How <u>Vande Bharat</u> works", ["no locomotive", "motors under coaches", "made in India"]),
    "Ever noticed Vande Bharat has no separate engine? 🚄\n\nVande Bharat Express is India's semi-high-speed train, built by the Integral Coach Factory in Chennai. Instead of one locomotive pulling everything, motors are spread under coaches along the train. That gives faster acceleration and braking, and the train can run in either direction. The first one started in 2019 between New Delhi and Varanasi.",
    "#vandebharat #indianrailways #train #makeinindia #engineering",
    S("🚄", "Look at a Vande Bharat train. There's no separate engine pulling it. So what's moving it?",
      B(0, 1, EMO("🚄", 60, 220), H("where's the *engine*?", 400, 140, at=.6))),
    S("⚙️", "Instead of one big locomotive at the front, electric motors are spread under coaches along the train.",
      B(0, 1, VS(("normal train", "^🚂 + coaches^", "one engine pulls", "a"), ("Vande Bharat", "*motors spread*", "many coaches push", "g"), 60, size=110))),
    S("⚡", "That means faster acceleration and braking. Great for a route with many stops.",
      B(0, 1, LAB("time to reach speed", 20), BARS([("Loco-hauled", 80, "a"), ("Vande Bharat", 40, "g")], 100, show=False), H("*quicker* pickup", 420, 140, at=1.4))),
    S("🔁", "It has a driver cab at both ends, so it can run in either direction without turning an engine around.",
      B(0, 1, EMO("🔁", 40, 200), H("cab at *both ends*", 330, 140, at=.4))),
    S("🇮🇳", "It's built by the Integral Coach Factory in Chennai. The first one started in twenty nineteen, between New Delhi and Varanasi.",
      B(0, 1, CHK(["Made in Chennai", "No separate engine", "First run: 2019"], 80, step=1.0))),
))

# 16
T.append(topic(
    "how-kavach-stops-train-collisions", "Kavach: the system that brakes a train by itself",
    ("🛡️", "A train that", "brakes itself", "g", "How <u>Kavach</u> works", ["RFID tags", "radio", "auto-brake"]),
    "What if a train could stop itself before a collision? 🛡️\n\nKavach is India's indigenous automatic train protection system, developed under RDSO. RFID tags on the tracks tell the train exactly where it is, and radio links share signal information. If the loco pilot misses a red signal or goes too fast, Kavach warns them — and applies the brakes automatically if they don't respond. It's being rolled out across the network.",
    "#kavach #indianrailways #safety #technology #india",
    S("🛡️", "What if a train could stop itself, before a collision, even if the driver misses a signal?",
      B(0, 1, EMO("🛡️", 60, 220), H("a train that *brakes itself*", 400, 120, at=.6))),
    S("🏷️", "That's Kavach. RFID tags on the tracks tell the train exactly where it is.",
      B(0, 1, TOKS(["🏷️", "—", "🏷️", "—", "🏷️"], 60, step=.3), H("tags on the *tracks*", 360, 140, at=1.6))),
    S("📡", "Radio links share signal information and the positions of nearby trains with the loco cab.",
      B(0, 1, FLOW([("🗼", "station"), ("📡", "radio"), ("🚆", "loco cab")], 60, step=.6), H("always *talking*", 520, 150, at=2.0))),
    S("🛑", "If the loco pilot misses a red signal or goes too fast, Kavach warns them, and brakes automatically if they don't respond.",
      B(0, 1, VS(("pilot reacts", "*✅*", "normal", "g"), ("no reaction", "^🛑 auto-brake^", "Kavach steps in", "a"), 60, size=130))),
    S("🇮🇳", "It's developed in India, and being rolled out across the railway network.",
      B(0, 1, CHK(["Made in India", "RFID + radio", "Automatic braking"], 80, step=1.0))),
))

# 17
T.append(topic(
    "param-8000-supercomputer-story", "How India built a supercomputer after being refused one",
    ("🖥️", "Refused a", "supercomputer?", "g", "The <u>PARAM 8000</u> story", ["C-DAC", "1991", "self-reliance"]),
    "In the late 1980s, India was refused a supercomputer — so it built its own. 🖥️\n\nWhen India couldn't get the US Cray supercomputer it wanted, the government set up C-DAC in 1988. By 1991, C-DAC unveiled PARAM 8000, which linked many processors to work in parallel. It became the start of India's PARAM supercomputer family.",
    "#param #cdac #supercomputer #indianhistory #techhistory",
    S("🖥️", "In the late nineteen eighties, India wanted to buy a supercomputer. The answer was no.",
      B(0, 1, EMO("🖥️", 60, 220), H("the answer was *no*", 400, 140, at=.6))),
    S("🚫", "India had sought a Cray supercomputer from the United States, but couldn't get the one it wanted.",
      B(0, 1, STAMP("refused", 340, 120, at=.4), H("so India *built its own*", 380, 130, at=1.2))),
    S("🏛️", "In nineteen eighty eight, the government set up C DAC, the Centre for Development of Advanced Computing.",
      B(0, 1, H("*C-DAC*", 60, 220), LAB("founded 1988", 330, at=.6))),
    S("🧩", "By nineteen ninety one, C DAC unveiled PARAM eight thousand. It linked many processors to work on a problem in parallel.",
      B(0, 1, DOTS(8, 4, 60, at=.2), H("many processors, *in parallel*", 360, 120, at=1.4))),
    S("🚀", "It launched India's PARAM supercomputer family, used today for weather, science and research.",
      B(0, 1, CHK(["Refused in the 80s", "PARAM 8000 in 1991", "A family of supercomputers"], 80, step=1.0))),
))

# 18
T.append(topic(
    "india-and-the-number-zero", "Every computer runs on an idea from ancient India",
    ("0️⃣", "Your phone runs", "on India's zero", "g", "India and the <u>number zero</u>", ["Brahmagupta", "628 CE", "binary"]),
    "Every computer counts in 0s and 1s. And zero as a number has deep roots in India. 0️⃣\n\nIn 628 CE, the Indian mathematician Brahmagupta wrote rules for calculating with zero as a number in its own right — adding, subtracting and multiplying with it. Along with India's place-value number system, these ideas travelled through the Arab world to Europe, and underpin all modern maths and computing.",
    "#zero #brahmagupta #mathematics #indianhistory #computing",
    S("0️⃣", "Every app, every photo, every message on your phone is stored as zeros and ones. And zero has a deep Indian story.",
      B(0, 1, TERM(["0 1 1 0 1 0 0 1", "1 0 0 1 1 0 1 0"], 60, title="your phone"), H("all *0s and 1s*", 380, 150, at=1.6))),
    S("📜", "In six twenty eight CE, the Indian mathematician Brahmagupta wrote rules for using zero as a number in its own right.",
      B(0, 1, NUM(0, 628, 60, " CE", label="Brahmagupta's rules", size=240, dur=1.0), H("zero as a *number*", 420, 140, at=1.4))),
    S("➕", "Not just an empty placeholder. Rules for adding, subtracting and multiplying with zero.",
      B(0, 1, TOKS(["5 + 0 = 5", "5 − 5 = 0", "5 × 0 = 0"], 60, step=.5), H("maths *with* zero", 380, 150, at=1.8))),
    S("🌍", "Along with India's place value number system, these ideas travelled through the Arab world into Europe.",
      B(0, 1, FLOW([("🇮🇳", "India"), ("🕌", "Arab world"), ("🏰", "Europe")], 60, step=.6), H("it *travelled*", 520, 150, at=2.0))),
    S("💻", "Today, the digits we use, and the zeros in every computer, build on that journey.",
      B(0, 1, CHK(["Brahmagupta, 628 CE", "Place-value numbers", "Foundation of computing"], 80, step=1.0))),
))

# 19
T.append(topic(
    "mumbai-dabbawala-coding-system", "The Mumbai dabbawalas' genius coding system",
    ("🍱", "2 lakh lunches,", "almost no mistakes", "g", "The <u>dabbawala</u> code", ["colour codes", "trains", "no apps"]),
    "Mumbai's dabbawalas deliver around 2 lakh lunchboxes a day — mostly without apps or smartphones. 🍱\n\nAround 5,000 dabbawalas pick up home-cooked lunches and deliver them to offices by bicycle, train and on foot. Each box is marked with simple colours, numbers and letters showing pickup area, station and destination building. The handover relay is so well organised that mistakes are famously rare.",
    "#dabbawala #mumbai #logistics #supplychain #india",
    S("🍱", "Every working day, Mumbai's dabbawalas deliver around two lakh lunchboxes. Mostly without apps, GPS or smartphones.",
      B(0, 1, NUM(0, 200000, 60, "", label="lunchboxes a day", size=200, dur=1.2), H("*no apps*", 420, 160, at=1.6))),
    S("🚲", "Around five thousand dabbawalas pick up home cooked lunches, and move them by bicycle, local train, and on foot.",
      B(0, 1, FLOW([("🏠", "home"), ("🚆", "local train"), ("🏢", "office")], 60, step=.6), H("a human *relay*", 520, 150, at=2.0))),
    S("🔤", "The secret is a code painted on each box. Simple colours, numbers and letters.",
      B(0, 1, CARD('<div class="lab">lid code</div><div style="margin-top:10px;font-size:64px;font-weight:700;letter-spacing:6px">VLP · 9 · EX · 12</div>', 60),
        H("the *code*", 460, 160, at=1.4))),
    S("📍", "It tells every handler the pickup area, the destination station, and the building and floor.",
      B(0, 1, TILES([("🏠", "pickup area"), ("🚉", "station"), ("🏢", "building")], 60, step=.4), H("readable by *anyone*", 440, 140, at=1.4))),
    S("🏆", "The relay is so well organised that mistakes are famously rare. Business schools around the world study it.",
      B(0, 1, CHK(["Simple code", "Clear handovers", "Same route daily"], 80, step=1.0))),
))

# 20
T.append(topic(
    "what-is-ondc", "ONDC: could it be UPI for online shopping?",
    ("🛒", "UPI, but for", "online shopping?", "g", "What is <u>ONDC</u>?", ["open network", "any app", "any seller"]),
    "What if you could buy from any seller using any shopping app? 🛒\n\nThat's the idea behind ONDC — the Open Network for Digital Commerce, a government-backed initiative launched in 2022. Instead of each platform being a closed marketplace, buyer apps and seller apps connect through common open rules. A small shop can list once and be discovered from many apps — similar to how UPI works between banks and payment apps.",
    "#ondc #ecommerce #digitalindia #startups #upi",
    S("🛒", "Today, if a shop sells on one app, you can only buy it on that app. ONDC wants to change that.",
      B(0, 1, EMO("🛒", 60, 220), H("one shop, *one app*?", 400, 140, at=.6))),
    S("🌐", "ONDC means Open Network for Digital Commerce. A government backed initiative, launched in twenty twenty two.",
      B(0, 1, H("*ONDC*", 60, 220), LAB("open network for digital commerce", 330, at=.6))),
    S("🔗", "Instead of closed marketplaces, buyer apps and seller apps connect through common open rules.",
      B(0, 1, VS(("closed", "^🏬 one app^", "sellers locked in", "a"), ("open", "*🌐 any app*", "shared network", "g"), 60, size=130))),
    S("🏪", "So a small shop can list once, and be discovered from many different apps.",
      B(0, 1, FLOW([("🏪", "small shop"), ("🌐", "ONDC"), ("📱", "many buyer apps")], 60, step=.6), H("list *once*", 520, 160, at=2.0))),
    S("💸", "It's similar to how UPI lets any payment app talk to any bank. Now, for shopping.",
      B(0, 1, CHK(["Open network", "Any buyer app", "Any seller app"], 80, step=1.0))),
))

# 21
T.append(topic(
    "skyroot-vikram-s-private-rocket", "India's first privately built rocket",
    ("🚀", "India's first", "private rocket", "g", "<u>Vikram-S</u> by Skyroot", ["Nov 2022", "Sriharikota", "space startups"]),
    "On 18 November 2022, India launched its first privately developed rocket. 🚀\n\nVikram-S, built by Hyderabad startup Skyroot Aerospace, flew a suborbital mission from ISRO's Sriharikota spaceport. It was named after Vikram Sarabhai, the father of India's space programme. It marked the opening of India's space sector to private companies, with many space startups now building rockets and satellites.",
    "#skyroot #vikrams #spacestartup #isro #india",
    S("🚀", "For decades, every Indian rocket was built by ISRO. Then, in November twenty twenty two, a startup launched one.",
      B(0, 1, EMO("🚀", 60, 220), H("a *startup* rocket", 400, 140, at=.6))),
    S("🏢", "The rocket was Vikram S, built by Hyderabad based startup Skyroot Aerospace.",
      B(0, 1, H("*Vikram-S*", 60, 200), LAB("skyroot aerospace · hyderabad", 330, at=.6))),
    S("🛫", "It flew a short suborbital mission from ISRO's spaceport at Sriharikota, on the eighteenth of November.",
      B(0, 1, FLOW([("🏗️", "Sriharikota"), ("🚀", "launch"), ("🌊", "suborbital arc")], 60, step=.6), H("*18 Nov 2022*", 520, 150, at=2.0))),
    S("🙏", "It was named after Vikram Sarabhai, the father of India's space programme.",
      B(0, 1, EMO("🙏", 40, 200), H("named for *Vikram Sarabhai*", 330, 120, at=.4))),
    S("🌱", "It marked India opening its space sector to private companies. Many space startups are now building rockets and satellites.",
      B(0, 1, CHK(["First private Indian rocket", "Launched from Sriharikota", "Space startups rising"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
