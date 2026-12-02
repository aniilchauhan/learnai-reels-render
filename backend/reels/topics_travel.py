"""Learn AI Daily — Smart Travel: 21 hand-written reels, cream-gold theme.

Practical, widely-applicable travel tips with Indian context. Rules (airlines, visas, rail) change — captions say check official sources.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · SMART TRAVEL", end_tag="TRAVEL, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one travel tip every day.")
CTA_TAGS = "#learnai #travel #traveltips"
NOTE = "\n\nRules vary by airline, country and route — always check official sources before you travel."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "power-banks-in-cabin-baggage", "Why power banks can't go in checked luggage",
    ("🔋", "Power bank in", "checked bag?", "r", "<u>Power bank</u> flight rules", ["cabin only", "fire risk", "check limits"]),
    "Packing your power bank in checked luggage? Don't. 🔋\n\nPower banks and spare lithium batteries are generally allowed only in cabin baggage, not in checked bags, because lithium batteries can rarely overheat and catch fire — and crew can respond quickly in the cabin. Airlines also set capacity limits (often based on watt-hours), and some now restrict using them during flights. Check your airline's current rules.",
    "#airtravel #powerbank #flying #airport #traveltips",
    S("🔋", "Packed your power bank in your check in bag? It could be pulled out at security.",
      B(0, 1, EMO("🔋", 60, 220), H("checked bag? *no*", 400, 150, at=.6))),
    S("🎒", "Power banks and spare lithium batteries generally go in cabin baggage only.",
      B(0, 1, VS(("cabin bag", "*allowed*", "", "g"), ("checked bag", "~not allowed~", "", "r"), 60, size=130))),
    S("🔥", "Lithium batteries can rarely overheat, and catch fire. In the cabin, crew can respond quickly.",
      B(0, 1, EMO("🔥", 40, 200), H("*fire* risk", 330, 170, at=.4))),
    S("📏", "Airlines also set capacity limits, often in watt hours. Some restrict using them during flights.",
      B(0, 1, TILES([("📏", "capacity limits"), ("🚫", "in-flight use rules"), ("🔢", "number limits")], 60, step=.4), H("check the *rules*", 440, 150, at=1.4))),
    S("✅", "Check your airline's current rules before you pack.",
      B(0, 1, CHK(["Power bank in cabin", "Check capacity limit", "Follow in-flight rules"], 80, step=1.0))),
))

# 2
T.append(topic(
    "liquids-rule-cabin-bag", "The 100 ml liquids rule for cabin bags",
    ("🧴", "Why liquids get", "confiscated", "g", "The <u>100 ml</u> rule", ["≤100 ml each", "one clear bag", "rules vary"]),
    "Losing your perfume at airport security hurts. 🧴\n\nMany airports — especially for international flights — limit liquids, gels and creams in cabin bags to containers of 100 ml or less each, all fitting in one clear, resealable bag. The container size matters, not how much is left inside. Some airports with new scanners have relaxed this, but rules differ by country and airport, so check before you fly. Larger liquids can go in checked baggage.",
    "#airtravel #airport #packingtips #liquids #traveltips",
    S("🧴", "Your favourite perfume, confiscated at security. All because of a rule about liquids.",
      B(0, 1, EMO("🧴", 60, 220), H("*confiscated*", 400, 160, at=.6))),
    S("📏", "Many airports limit liquids, gels and creams in cabin bags to one hundred millilitres per container.",
      B(0, 1, H("*100 ml*", 60, 240), LAB("per container, often", 340, at=.6))),
    S("🛍️", "All in one clear, resealable bag.",
      B(0, 1, EMO("🛍️", 40, 200), H("one *clear* bag", 330, 160, at=.4))),
    S("⚠️", "The container size matters. A two hundred millilitre bottle that's half empty can still be refused.",
      B(0, 1, VS(("100 ml bottle", "*ok*", "", "g"), ("200 ml, half full", "~not ok~", "", "r"), 60, size=130))),
    S("✅", "Some airports have relaxed this. Rules differ, so check before you fly. Bigger bottles go in checked baggage.",
      B(0, 1, CHK(["≤100 ml each", "One clear bag", "Check the airport's rules"], 80, step=1.0))),
))

# 3
T.append(topic(
    "passport-six-month-validity", "Why your passport may need 6 months validity",
    ("🛂", "Passport valid,", "but refused?", "a", "The <u>6-month</u> rule", ["entry rules", "airline checks", "renew early"]),
    "Your passport hasn't expired — but you could still be refused boarding. 🛂\n\nMany countries require your passport to be valid for a minimum period (often 6 months) beyond your arrival or departure date. Some also need blank pages for stamps. Airlines check this before letting you board. Check the destination's official rules and renew early — passport renewal can take time.",
    "#passport #travelabroad #visa #internationaltravel #traveltips",
    S("🛂", "Your passport is still valid. But the airline won't let you board. Why?",
      B(0, 1, EMO("🛂", 60, 220), H("*refused* boarding", 400, 150, at=.6))),
    S("📅", "Many countries require your passport to be valid for a minimum period beyond your travel dates. Often six months.",
      B(0, 1, H("*6 months*", 60, 220), LAB("often required beyond your trip", 320, at=.6))),
    S("📖", "Some also require blank pages, for entry and exit stamps.",
      B(0, 1, TILES([("📅", "validity"), ("📖", "blank pages"), ("📝", "visa")], 60, step=.4), H("entry *rules*", 440, 160, at=1.4))),
    S("✈️", "Airlines check this before letting you board.",
      B(0, 1, VS(("expires in 2 months", "^risky^", "", "a"), ("valid 1+ year", "*safe*", "", "g"), 60, size=140))),
    S("✅", "Check the destination's official rules. And renew early, because it can take time.",
      B(0, 1, CHK(["Check validity rules", "Enough blank pages", "Renew early"], 80, step=1.0))),
))

# 4
T.append(topic(
    "travel-insurance-basics", "What travel insurance actually covers",
    ("🛡️", "Travel insurance:", "worth it?", "g", "<u>Travel insurance</u> basics", ["medical", "cancellations", "read exclusions"]),
    "One medical emergency abroad can cost lakhs. Travel insurance can help. 🛡️\n\nPolicies often cover emergency medical treatment, trip cancellation or delays, lost or delayed baggage and passport loss — but coverage varies widely. Some countries require it for a visa. Read what's excluded (like pre-existing conditions, adventure sports or alcohol-related incidents), check the claim process, and carry the emergency helpline number.",
    "#travelinsurance #internationaltravel #insurance #visa #traveltips",
    S("🛡️", "A medical emergency abroad can cost a fortune. That's why travel insurance exists.",
      B(0, 1, EMO("🛡️", 60, 220), H("a *safety net*", 400, 160, at=.6))),
    S("🏥", "Policies often cover emergency medical treatment, cancellations or delays, and lost baggage.",
      B(0, 1, TILES([("🏥", "medical"), ("✈️", "cancellations"), ("🧳", "baggage")], 60, step=.4), H("often *covered*", 440, 150, at=1.4))),
    S("📄", "Some countries require travel insurance for a visa.",
      B(0, 1, EMO("📄", 40, 200), H("sometimes *required*", 330, 140, at=.4))),
    S("⚠️", "Read the exclusions. Like pre existing conditions, or adventure sports.",
      B(0, 1, VS(("covered", "*emergency*", "", "g"), ("often excluded", "^pre-existing^", "adventure sports", "a"), 60, size=105))),
    S("✅", "Check the claim process, and save the emergency helpline number.",
      B(0, 1, CHK(["Medical cover", "Read exclusions", "Save helpline number"], 80, step=1.0))),
))

# 5
T.append(topic(
    "altitude-sickness-ladakh", "Going to Ladakh? Respect the altitude",
    ("🏔️", "Flying to Leh?", "Rest first", "g", "<u>Altitude sickness</u> basics", ["less oxygen", "acclimatise", "go down"]),
    "Leh is about 3,500 m high — flying in directly can bring altitude sickness. 🏔️\n\nThere's less oxygen at high altitude, and symptoms like headache, nausea, tiredness and trouble sleeping are common if you go up too fast. Health advice usually includes resting for the first day or two, going up gradually, drinking water, and avoiding alcohol early on. If symptoms get worse — confusion, breathlessness at rest, trouble walking — descend and get medical help immediately.",
    "#ladakh #leh #altitudesickness #himalayas #traveltips",
    S("🏔️", "You fly into Leh, and want to explore right away. That's exactly how people get altitude sickness.",
      B(0, 1, EMO("🏔️", 60, 220), H("*slow* down", 400, 160, at=.6))),
    S("🫁", "Leh is about three thousand five hundred metres high. There's less oxygen in each breath.",
      B(0, 1, NUM(0, 3500, 60, " m", label="leh, approximate altitude", size=220, dur=1.0))),
    S("🤕", "Going up too fast can cause headache, nausea, tiredness, and trouble sleeping.",
      B(0, 1, TILES([("🤕", "headache"), ("🤢", "nausea"), ("😴", "fatigue")], 60, step=.4), H("common *symptoms*", 440, 150, at=1.4))),
    S("🛌", "Rest for the first day or two. Go higher gradually, drink water, and avoid alcohol early on.",
      B(0, 1, FLOW([("🛌", "rest 1–2 days"), ("💧", "hydrate"), ("⬆️", "go up slowly")], 60, step=.6), H("*acclimatise*", 520, 170, at=2.0))),
    S("⚠️", "If it gets worse, like confusion, or breathlessness at rest, go down, and get medical help immediately.",
      B(0, 1, CHK(["Rest first", "Ascend gradually", "Worse? Descend & get help"], 80, step=1.0))),
))

# 6
T.append(topic(
    "digilocker-for-travel", "Carry your ID documents on your phone",
    ("📱", "Forgot your", "ID card?", "g", "<u>DigiLocker</u> for travel", ["official app", "Aadhaar, DL", "check acceptance"]),
    "DigiLocker is the Government of India's official app for storing digital copies of documents. 📱\n\nYou can fetch documents like Aadhaar, driving licence and vehicle RC directly from issuing authorities. These digital documents are legally recognised in many situations (for example, your DL and RC for traffic checks). Airports and hotels may have their own ID rules, so carry the original ID too, or check their policy.",
    "#digilocker #aadhaar #india #travel #documents",
    S("📱", "Forgot your driving licence at home? If it's in DigiLocker, you may still be covered.",
      B(0, 1, EMO("📱", 60, 220), H("ID on your *phone*", 400, 150, at=.6))),
    S("🏛️", "DigiLocker is the Government of India's official app for digital documents.",
      B(0, 1, H("*DigiLocker*", 60, 220), LAB("official government app", 320, at=.6))),
    S("📄", "You can fetch documents like Aadhaar, driving licence, and vehicle RC, directly from issuing authorities.",
      B(0, 1, TILES([("🪪", "Aadhaar"), ("🚗", "driving licence"), ("📄", "vehicle RC")], 60, step=.4), H("*official* copies", 440, 150, at=1.4))),
    S("✅", "These digital documents are legally recognised in many situations. Like traffic checks.",
      B(0, 1, VS(("photo of ID", "^may not count^", "", "a"), ("DigiLocker copy", "*accepted*", "in many cases", "g"), 60, size=115))),
    S("🏨", "Airports and hotels may have their own rules. So carry the original ID too.",
      B(0, 1, CHK(["Use official app", "Fetch from issuer", "Carry originals too"], 80, step=1.0))),
))

# 7
T.append(topic(
    "pack-light-rule", "The packing rule that saves your back",
    ("🎒", "Packing", "too much?", "g", "The <u>pack light</u> rule", ["lay it out", "remove half", "rewear"]),
    "Most people come home having never worn a third of what they packed. 🎒\n\nA classic tip: lay out everything you plan to bring, then remove what you won't definitely use. Pick clothes in a few matching colours so everything mixes, plan to rewear or wash, and wear your bulkiest items while travelling. Lighter bags are easier on trains, stairs and buses — and help avoid excess baggage fees.",
    "#packingtips #travellight #backpacking #travel #traveltips",
    S("🎒", "You packed for every possible situation. And came home without wearing half of it.",
      B(0, 1, EMO("🎒", 60, 220), H("*over*packed?", 400, 160, at=.6))),
    S("🛏️", "Lay out everything you plan to bring. Then remove anything you won't definitely use.",
      B(0, 1, FLOW([("🛏️", "lay it all out"), ("✂️", "remove extras"), ("🎒", "pack")], 60, step=.6), H("*edit* your bag", 520, 160, at=2.0))),
    S("🎨", "Pick clothes in a few matching colours, so everything mixes and matches.",
      B(0, 1, TOKS(["navy", "white", "beige", "black"], 60, step=.4), H("*mix & match*", 380, 160, at=1.8))),
    S("🧥", "Plan to rewear, or wash. And wear your bulkiest items while travelling.",
      B(0, 1, VS(("heavy bag", "^stairs & fees^", "", "a"), ("light bag", "*freedom*", "", "g"), 60, size=140))),
    S("✅", "Lighter bags are easier on trains, stairs, and buses. And avoid excess baggage fees.",
      B(0, 1, CHK(["Lay out & cut", "Matching colours", "Rewear or wash"], 80, step=1.0))),
))

# 8
T.append(topic(
    "forex-card-vs-cash", "Cash, card or forex card for travel abroad?",
    ("💱", "Cash, card,", "or forex card?", "g", "Paying <u>abroad</u>", ["forex card", "markups", "carry backup"]),
    "Travelling abroad? How you pay can change how much you spend. 💱\n\nCommon options: a prepaid forex card (load foreign currency in advance, locks the rate), your regular debit/credit card (convenient, but check foreign transaction markups and fees) and some cash for small expenses. Airport currency counters often have less favourable rates. When a card machine asks to charge in rupees or local currency, compare — paying in local currency is often cheaper. Carry a backup card.",
    "#forex #travelmoney #internationaltravel #creditcard #traveltips",
    S("💱", "Travelling abroad? How you pay can quietly add to your costs.",
      B(0, 1, EMO("💱", 60, 220), H("how will you *pay*?", 400, 150, at=.6))),
    S("💳", "A prepaid forex card lets you load foreign currency in advance, and locks the rate.",
      B(0, 1, TILES([("💳", "forex card"), ("🏦", "debit/credit"), ("💵", "some cash")], 60, step=.4), H("the *options*", 440, 160, at=1.4))),
    S("🧾", "Regular cards are convenient. But check foreign transaction markups and fees.",
      B(0, 1, VS(("forex card", "*rate locked*", "", "g"), ("regular card", "^markup fees^", "check them", "a"), 60, size=125))),
    S("🏧", "Airport currency counters often have less favourable rates.",
      B(0, 1, EMO("🏧", 40, 200), H("airport rates: *higher*", 330, 130, at=.4))),
    S("✅", "When a card machine offers rupees or local currency, compare. Local currency is often cheaper. Carry a backup card.",
      B(0, 1, CHK(["Compare options", "Avoid airport counters", "Carry a backup card"], 80, step=1.0))),
))

# 9
T.append(topic(
    "jet-lag-tips", "How to beat jet lag faster",
    ("🌍", "Jet lag?", "Reset your clock", "g", "Beat <u>jet lag</u>", ["daylight", "local schedule", "short naps"]),
    "Jet lag happens when your body clock doesn't match the new time zone. 🌍\n\nYour body clock is strongly influenced by daylight. Tips that often help: switch to the local schedule for meals and sleep as soon as you arrive, get daylight (especially in the morning when travelling east), keep naps short, stay hydrated and go easy on caffeine and alcohol near bedtime. Many people adjust by roughly a day per time zone crossed.",
    "#jetlag #internationaltravel #sleep #travel #traveltips",
    S("🌍", "Wide awake at three AM in a new country? That's jet lag. Your body clock hasn't caught up.",
      B(0, 1, EMO("🌍", 60, 220), H("body clock *confused*", 400, 140, at=.6))),
    S("☀️", "Your body clock is strongly influenced by daylight.",
      B(0, 1, EMO("☀️", 40, 200), H("light *resets* it", 330, 150, at=.4))),
    S("🍽️", "Switch to local time for meals and sleep, as soon as you arrive.",
      B(0, 1, TILES([("🍽️", "local meals"), ("🛏️", "local bedtime"), ("☀️", "morning light")], 60, step=.4), H("go *local*", 440, 170, at=1.4))),
    S("😴", "Keep naps short. Stay hydrated, and go easy on caffeine and alcohol near bedtime.",
      B(0, 1, VS(("short nap", "*refresh*", "", "g"), ("long nap", "^night ruined^", "", "a"), 60, size=140))),
    S("✅", "Many people adjust by roughly a day per time zone crossed.",
      B(0, 1, CHK(["Daylight", "Local schedule", "Short naps"], 80, step=1.0))),
))

# 10
T.append(topic(
    "share-itinerary-solo-travel", "Solo travel safety: share your plans",
    ("🧭", "Travelling solo?", "Share this", "g", "<u>Solo travel</u> safety", ["share itinerary", "live location", "check-ins"]),
    "Solo travel can be amazing — a little planning makes it safer. 🧭\n\nShare your itinerary (stays, transport, dates) with someone you trust, and set regular check-in times. Use live location sharing with a trusted contact when moving between places. Save local emergency numbers (112 in India and many other countries), keep a copy of your ID separate from the original, and trust your instincts.",
    "#solotravel #travelsafety #womentravel #backpacking #traveltips",
    S("🧭", "Travelling solo? It's amazing. A little planning makes it safer.",
      B(0, 1, EMO("🧭", 60, 220), H("solo, but *safe*", 400, 150, at=.6))),
    S("📋", "Share your itinerary with someone you trust. Stays, transport, and dates.",
      B(0, 1, TERM(["Day 1: Jaipur · Hotel A", "Day 3: Train to Udaipur", "Day 5: Hostel B"], 60, title="shared itinerary"), H("*share* your plan", 420, 150, at=2.0))),
    S("📍", "Set check in times. And share live location, with a trusted contact, when moving between places.",
      B(0, 1, FLOW([("📋", "itinerary"), ("📍", "live location"), ("✅", "check-ins")], 60, step=.6), H("stay *connected*", 520, 150, at=2.0))),
    S("📞", "Save local emergency numbers. In India and many other countries, it's one one two.",
      B(0, 1, H("*112*", 60, 260), LAB("emergency number in india", 360, at=.6))),
    S("✅", "Keep a copy of your ID separate from the original. And trust your instincts.",
      B(0, 1, CHK(["Share itinerary", "Live location", "Trust your instincts"], 80, step=1.0))),
))

# 11
T.append(topic(
    "travel-off-season-save-money", "Travel off-season and save a lot",
    ("📉", "Same trip,", "half the price?", "g", "<u>Off-season</u> travel", ["shoulder season", "fewer crowds", "check weather"]),
    "Travelling during peak season means higher prices and bigger crowds. 📉\n\nThe \"shoulder season\" — just before or after peak — often brings lower prices for flights and hotels, fewer crowds and still-decent weather. Weekday travel can also be cheaper than weekends. Check what the weather and local events are like, as some places close or become risky in certain seasons (like monsoon landslides in hill areas).",
    "#budgettravel #travelhacks #offseason #travel #traveltips",
    S("📉", "Same destination, same hotel. But half the crowd, and often a lower price. That's off season travel.",
      B(0, 1, VS(("peak season", "^₹₹₹^", "big crowds", "a"), ("shoulder season", "*₹₹*", "fewer crowds", "g"), 60, size=140))),
    S("📅", "The shoulder season, just before or after peak, often has lower prices, and decent weather.",
      B(0, 1, BARS([("Peak", 100, "a"), ("Shoulder", 65, "g"), ("Off-peak", 45, "g")], 60, show=False), H("typical *prices*", 460, 140, at=1.0))),
    S("📆", "Weekday trips can also be cheaper than weekends.",
      B(0, 1, EMO("📆", 40, 200), H("go *midweek*", 330, 160, at=.4))),
    S("🌧️", "But check the weather and local events. Some places close, or get risky in certain seasons.",
      B(0, 1, TILES([("🌧️", "monsoon"), ("⛰️", "landslides"), ("🔒", "closures")], 60, step=.4), H("*check* first", 440, 160, at=1.4))),
    S("✅", "Plan around the shoulder season, and save.",
      B(0, 1, CHK(["Shoulder season", "Midweek travel", "Check weather & closures"], 80, step=1.0))),
))

# 12
T.append(topic(
    "motion-sickness-tips", "How to reduce motion sickness on hill roads",
    ("🤢", "Ghat roads make", "you sick?", "g", "Beat <u>motion sickness</u>", ["front seat", "look ahead", "fresh air"]),
    "Winding hill roads can make many people motion sick. 🤢\n\nIt happens when your eyes and inner ear send different signals about movement. Things that often help: sit in the front seat or over the wheels, look at the horizon, avoid reading or scrolling your phone, get fresh air, and eat light before the journey. Over-the-counter medicines exist — ask a pharmacist or doctor which suits you, as some cause drowsiness.",
    "#motionsickness #roadtrip #hillstation #travel #traveltips",
    S("🤢", "Winding ghat roads, and your stomach starts turning. Here's why, and what helps.",
      B(0, 1, EMO("🤢", 60, 220), H("motion *sickness*", 400, 150, at=.6))),
    S("🧠", "Your eyes and inner ear send different signals about movement. Your brain gets confused.",
      B(0, 1, VS(("inner ear", "*moving!*", "", "g"), ("eyes on phone", "^still^", "", "a"), 60, size=150))),
    S("🚗", "Sit in the front seat, and look at the horizon.",
      B(0, 1, TILES([("🚗", "front seat"), ("🌄", "look ahead"), ("🪟", "fresh air")], 60, step=.4), H("what *helps*", 440, 160, at=1.4))),
    S("📵", "Avoid reading, or scrolling your phone. And eat light before the trip.",
      B(0, 1, EMO("📵", 40, 200), H("put the phone *down*", 330, 140, at=.4))),
    S("💊", "Medicines exist. Ask a pharmacist or doctor which suits you, as some cause drowsiness.",
      B(0, 1, CHK(["Front seat", "Watch the horizon", "No phone, eat light"], 80, step=1.0))),
))

# 13
T.append(topic(
    "travel-first-aid-kit", "The mini first-aid kit every traveller should carry",
    ("🩹", "Pack a mini", "first-aid kit", "g", "Travel <u>first aid</u>", ["basics", "your medicines", "prescriptions"]),
    "A small first-aid kit can save a trip. 🩹\n\nUseful basics: plasters/bandages, antiseptic, ORS sachets, a thermometer, mosquito repellent, sunscreen, and any over-the-counter medicines your doctor is comfortable with you using. Most importantly, carry enough of your regular prescription medicines (plus a few extra days), in original packaging, with a copy of the prescription — especially when flying internationally.",
    "#firstaid #travelessentials #packingtips #travelhealth #traveltips",
    S("🩹", "A small cut, an upset stomach, a mosquito bite. A mini first aid kit can save your trip.",
      B(0, 1, EMO("🩹", 60, 220), H("pack a *mini kit*", 400, 150, at=.6))),
    S("🧰", "Basics: plasters, antiseptic, ORS sachets, and a thermometer.",
      B(0, 1, TILES([("🩹", "plasters"), ("🧴", "antiseptic"), ("💧", "ORS")], 60, step=.4), H("the *basics*", 440, 160, at=1.4))),
    S("🦟", "Plus mosquito repellent, and sunscreen.",
      B(0, 1, EMO("🦟", 40, 200), H("repellent + *SPF*", 330, 150, at=.4))),
    S("💊", "Most important: enough of your regular prescription medicines, plus a few extra days.",
      B(0, 1, VS(("trip length", "*7 days*", "", "g"), ("pack meds for", "*10 days*", "buffer", "g"), 60, size=150))),
    S("📄", "Keep them in original packaging, with a copy of the prescription. Especially for international flights.",
      B(0, 1, CHK(["Basics + ORS", "Repellent & sunscreen", "Prescriptions + extra days"], 80, step=1.0))),
))

# 14
T.append(topic(
    "international-roaming-vs-local-sim", "Roaming, local SIM or eSIM abroad?",
    ("📶", "Data abroad:", "which option?", "g", "<u>Roaming</u> vs local SIM", ["roaming packs", "local SIM", "travel eSIM"]),
    "Don't land abroad and get a shock data bill. 📶\n\nOptions: an international roaming pack from your Indian operator (keep your number, often more expensive per GB), a local SIM at your destination (usually cheaper data, needs ID and an unlocked phone), or a travel eSIM (buy online, install before you go, if your phone supports eSIM). Turn off data roaming until you've chosen a plan, and download offline maps before you leave.",
    "#internationalroaming #esim #travelabroad #mobiledata #traveltips",
    S("📶", "Landing abroad, and your phone starts using data. Without a plan, that bill could be huge.",
      B(0, 1, EMO("📶", 60, 220), H("avoid a *bill shock*", 400, 140, at=.6))),
    S("🇮🇳", "Option one: an international roaming pack from your Indian operator. You keep your number. Often costlier per GB.",
      B(0, 1, TILES([("🇮🇳", "roaming pack"), ("🏪", "local SIM"), ("📲", "travel eSIM")], 60, step=.4), H("*three* options", 440, 150, at=1.4))),
    S("🏪", "Option two: a local SIM at your destination. Usually cheaper data. Needs ID, and an unlocked phone.",
      B(0, 1, VS(("roaming", "*convenient*", "costlier", "g"), ("local SIM", "*cheaper*", "needs ID", "g"), 60, size=110))),
    S("📲", "Option three: a travel eSIM, bought online and installed before you go, if your phone supports it.",
      B(0, 1, EMO("📲", 40, 200), H("*eSIM* before you fly", 330, 140, at=.4))),
    S("✅", "Turn off data roaming until you've chosen. And download offline maps before you leave.",
      B(0, 1, CHK(["Pick a plan first", "Roaming off until then", "Offline maps"], 80, step=1.0))),
))

# 15
T.append(topic(
    "leave-no-trace-travel", "Leave no trace: travel without leaving a mess",
    ("🏞️", "Take only photos,", "leave no trash", "g", "<u>Leave No Trace</u>", ["carry trash back", "stay on trails", "respect wildlife"]),
    "Beautiful places stay beautiful only if visitors take care of them. 🏞️\n\nLeave No Trace principles include: carry back all your trash (including wrappers and bottles), stay on marked trails, don't pick plants or disturb wildlife, keep noise down, and respect local customs and rules. In fragile mountain and beach areas, avoid single-use plastic by carrying a reusable bottle.",
    "#responsibletravel #leavenotrace #ecotourism #himalayas #traveltips",
    S("🏞️", "Mountains, beaches, forests. They stay beautiful only if visitors take care of them.",
      B(0, 1, EMO("🏞️", 60, 220), H("leave *no trace*", 400, 150, at=.6))),
    S("🗑️", "Carry back all your trash. Including wrappers, and bottles.",
      B(0, 1, VS(("leave behind", "~trash~", "", "r"), ("carry back", "*all of it*", "", "g"), 60, size=120))),
    S("🥾", "Stay on marked trails. Don't pick plants, or disturb wildlife.",
      B(0, 1, TILES([("🥾", "stay on trails"), ("🌿", "don't pick"), ("🐒", "don't feed")], 60, step=.4), H("*respect* nature", 440, 150, at=1.4))),
    S("🫙", "Carry a reusable bottle to avoid single use plastic, especially in fragile areas.",
      B(0, 1, EMO("🫙", 40, 200), H("*reusable* bottle", 330, 150, at=.4))),
    S("✅", "And respect local customs, and rules.",
      B(0, 1, CHK(["Carry trash back", "Stay on trails", "Respect wildlife & locals"], 80, step=1.0))),
))

# 16
T.append(topic(
    "golden-hour-travel-photos", "Better travel photos with one timing trick",
    ("📸", "Better photos,", "same phone", "g", "The <u>golden hour</u>", ["after sunrise", "before sunset", "soft light"]),
    "Want better travel photos without new gear? Change when you shoot. 📸\n\nThe \"golden hour\" — roughly the first hour after sunrise and the last hour before sunset — gives soft, warm, flattering light with long shadows. Harsh midday sun often creates strong shadows and squinting faces. Bonus: popular spots are usually less crowded early in the morning.",
    "#travelphotography #goldenhour #photographytips #mobilephotography #traveltips",
    S("📸", "Your travel photos look flat and harsh? It might not be your phone. It's the timing.",
      B(0, 1, EMO("📸", 60, 220), H("it's the *timing*", 400, 150, at=.6))),
    S("🌅", "The golden hour is roughly the first hour after sunrise, and the last hour before sunset.",
      B(0, 1, VS(("after sunrise", "*golden*", "~1 hour", "g"), ("before sunset", "*golden*", "~1 hour", "g"), 60, size=150))),
    S("✨", "The light is soft, warm, and flattering, with long gentle shadows.",
      B(0, 1, TILES([("✨", "soft light"), ("🟠", "warm tones"), ("👤", "flattering")], 60, step=.4), H("why it *works*", 440, 150, at=1.4))),
    S("😎", "Harsh midday sun creates strong shadows, and squinting faces.",
      B(0, 1, EMO("😎", 40, 200), H("midday = *harsh*", 330, 150, at=.4))),
    S("✅", "Bonus: popular spots are usually less crowded early in the morning.",
      B(0, 1, CHK(["Shoot at golden hour", "Avoid harsh midday", "Go early, fewer crowds"], 80, step=1.0))),
))

# 17
T.append(topic(
    "check-visa-requirements-officially", "Check visa rules on official sites only",
    ("🛂", "Visa rules:", "check officially", "g", "<u>Visa</u> research tips", ["embassy sites", "e-visa portals", "avoid fake sites"]),
    "Visa rules change — and fake visa websites exist. 🛂\n\nCheck requirements on official sources: the destination country's embassy or consulate website, its official e-visa portal, or India's Ministry of External Affairs advisories. Look carefully at the web address. Some third-party agents are legitimate, but they charge extra; fake sites may steal money and passport details. Apply well before your trip.",
    "#visa #evisa #travelabroad #passport #traveltips",
    S("🛂", "Planning an international trip? The first step is checking visa rules. Officially.",
      B(0, 1, EMO("🛂", 60, 220), H("check *officially*", 400, 150, at=.6))),
    S("🏛️", "Use the destination's embassy or consulate website, or its official e visa portal.",
      B(0, 1, TILES([("🏛️", "embassy site"), ("🌐", "official e-visa"), ("🇮🇳", "MEA advisories")], 60, step=.4), H("*official* sources", 440, 150, at=1.4))),
    S("🔍", "Look carefully at the web address. Fake visa sites exist, and copy official designs.",
      B(0, 1, VS(("official", "*gov domain*", "", "g"), ("fake", "^look-alike URL^", "", "a"), 60, size=130))),
    S("💸", "Some agents are legitimate, but charge extra. Fake sites may steal money and passport details.",
      B(0, 1, EMO("💸", 40, 200), H("*protect* your data", 330, 140, at=.4))),
    S("✅", "And apply well before your trip. Processing can take time.",
      B(0, 1, CHK(["Embassy / official portal", "Check the URL", "Apply early"], 80, step=1.0))),
))

# 18
T.append(topic(
    "carry-photocopies-and-backups", "Back up your travel documents before you go",
    ("📄", "Lost passport?", "Have backups", "g", "Document <u>backups</u>", ["photos", "cloud", "separate copies"]),
    "Losing your passport or ID while travelling is stressful — backups make it easier to recover. 📄\n\nBefore you go: take clear photos of your passport, visa, ID, tickets and insurance, and store them securely (like a password-protected cloud folder or DigiLocker). Carry a printed copy separately from the originals, and share copies with a trusted person at home. Note your embassy's contact details for international trips.",
    "#travelsafety #passport #documents #travelabroad #traveltips",
    S("📄", "Lost passport abroad? Having copies makes the recovery process much easier.",
      B(0, 1, EMO("📄", 60, 220), H("have *backups*", 400, 160, at=.6))),
    S("📸", "Before you go, take clear photos of your passport, visa, ID, tickets and insurance.",
      B(0, 1, TILES([("🛂", "passport"), ("📝", "visa"), ("🎫", "tickets")], 60, step=.4), H("*photograph* them", 440, 150, at=1.4))),
    S("☁️", "Store them securely. A password protected cloud folder, or DigiLocker.",
      B(0, 1, EMO("☁️", 40, 200), H("*secure* cloud copy", 330, 140, at=.4))),
    S("🖨️", "Carry a printed copy, separate from the originals. And share copies with someone at home.",
      B(0, 1, VS(("originals", "*bag 1*", "", "g"), ("copies", "*bag 2*", "", "g"), 60, size=160))),
    S("🏛️", "For international trips, note your embassy's contact details too.",
      B(0, 1, CHK(["Photos of documents", "Secure cloud copy", "Printed copy, separate"], 80, step=1.0))),
))

# 19
T.append(topic(
    "check-in-online-save-time", "Check in online and skip the airport queue",
    ("✈️", "Skip the", "check-in queue", "g", "<u>Web check-in</u>", ["boarding pass", "seat choice", "bag drop"]),
    "Long queues at the airport check-in counter? Web check-in can save time. ✈️\n\nMost airlines open online check-in some time before departure (often 24–48 hours). You can choose an available seat (some are paid), and get a digital boarding pass. If you have checked luggage, you'll usually just use the bag-drop counter. Note airline cut-off times for bag drop and boarding — they're strict.",
    "#webcheckin #airtravel #airport #flying #traveltips",
    S("✈️", "Standing in a long check in line at the airport? You might not need to.",
      B(0, 1, EMO("✈️", 60, 220), H("skip the *queue*", 400, 150, at=.6))),
    S("💻", "Most airlines open web check in some time before departure. Often twenty four to forty eight hours.",
      B(0, 1, H("*24–48 h*", 60, 220), LAB("before departure, often", 340, at=.6))),
    S("💺", "Choose an available seat, and get a digital boarding pass on your phone.",
      B(0, 1, FLOW([("💻", "check in online"), ("💺", "pick seat"), ("📱", "boarding pass")], 60, step=.6), H("*done* in minutes", 520, 150, at=2.0))),
    S("🧳", "With checked luggage, you'll usually just use the bag drop counter.",
      B(0, 1, VS(("no bags", "*straight to security*", "", "g"), ("with bags", "*bag drop only*", "", "g"), 60, size=110))),
    S("⏰", "Note the airline's cut off times for bag drop and boarding. They're strict.",
      B(0, 1, CHK(["Web check-in early", "Digital boarding pass", "Respect cut-off times"], 80, step=1.0))),
))

# 20
T.append(topic(
    "street-food-safety-while-travelling", "Enjoy street food without getting sick",
    ("🍢", "Street food,", "safely", "g", "Street food <u>safety</u>", ["busy stalls", "cooked hot", "safe water"]),
    "Street food is one of the best parts of travel — a few habits reduce the risk of an upset stomach. 🍢\n\nChoose busy stalls with high turnover, where food is cooked fresh and served hot. Be careful with raw salads, cut fruit that's been sitting out, and ice or water of unknown source — drink sealed or treated water. Carry hand sanitiser, and some ORS in case you do get an upset stomach.",
    "#streetfood #foodsafety #travelhealth #indianfood #traveltips",
    S("🍢", "Street food is one of the best parts of travel. A few habits help you enjoy it, without getting sick.",
      B(0, 1, EMO("🍢", 60, 220), H("eat *smart*", 400, 170, at=.6))),
    S("👥", "Choose busy stalls. High turnover means fresher food.",
      B(0, 1, VS(("empty stall", "^food sitting^", "", "a"), ("busy stall", "*fresh food*", "", "g"), 60, size=130))),
    S("🔥", "Pick food that's cooked fresh, and served hot.",
      B(0, 1, EMO("🔥", 40, 200), H("*hot* & fresh", 330, 160, at=.4))),
    S("💧", "Be careful with raw salads, cut fruit sitting out, and ice or water of unknown source.",
      B(0, 1, TILES([("🥗", "raw salads"), ("🍉", "cut fruit"), ("🧊", "unknown ice")], 60, step=.4), H("be *careful*", 440, 160, at=1.4))),
    S("✅", "Drink sealed or treated water. Carry hand sanitiser, and some ORS, just in case.",
      B(0, 1, CHK(["Busy stalls", "Cooked hot", "Safe water + ORS"], 80, step=1.0))),
))

# 21
T.append(topic(
    "plan-trip-budget-categories", "Plan a trip budget in 5 categories",
    ("💰", "Plan your", "trip budget", "g", "Trip <u>budget</u> basics", ["5 categories", "10–15% buffer", "track daily"]),
    "Trips often cost more than expected because small things add up. 💰\n\nSplit your budget into five categories: transport (getting there and around), stay, food, activities/entry fees, and extras (shopping, tips, SIM). Add a buffer — many travellers keep 10–15% extra for surprises. Track spending daily on your phone, so you can adjust before you run out.",
    "#travelbudget #budgettravel #moneytips #travelplanning #traveltips",
    S("💰", "Trips usually cost more than planned. Because small things quietly add up.",
      B(0, 1, EMO("💰", 60, 220), H("costs *add up*", 400, 160, at=.6))),
    S("🗂️", "Split your budget into five categories. Transport, stay, food, activities, and extras.",
      B(0, 1, TOKS(["transport", "stay", "food", "activities", "extras"], 60, step=.35), H("*5* categories", 380, 160, at=2.2))),
    S("🛍️", "Extras include shopping, tips, local SIM, and small surprises.",
      B(0, 1, TILES([("🛍️", "shopping"), ("💁", "tips"), ("📶", "local SIM")], 60, step=.4), H("the *forgotten* costs", 440, 140, at=1.4))),
    S("🛟", "Add a buffer. Many travellers keep ten to fifteen percent extra.",
      B(0, 1, VS(("planned", "*₹40,000*", "", "g"), ("+ buffer", "*₹46,000*", "~15%", "g"), 60, size=140))),
    S("📱", "Track spending daily on your phone, so you can adjust before you run out.",
      B(0, 1, CHK(["5 budget categories", "10–15% buffer", "Track daily"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
