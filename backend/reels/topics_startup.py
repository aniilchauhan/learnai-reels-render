"""Learn AI Daily — Startup & Business Tech: how the apps you use every day work and make money.
21 hand-written reels, light "paper-mint" theme. Documented facts only; illustrative bars use show=False.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="paper-mint", header="LEARN AI DAILY · STARTUP TECH", end_tag="BUSINESS, EXPLAINED",
              end_line="Follow Learn AI Daily for more business and tech, explained.")
CTA_TAGS = "#learnai #startups #businessmodel"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "how-upi-works", "How UPI moves money in seconds",
    ("📲", "Scan, PIN,", "money moved", "g", "How <u>UPI</u> works behind the scenes", ["NPCI", "bank to bank", "seconds"]),
    "You scan a QR, enter a PIN, and money moves in seconds. How? 📲\n\nYour UPI app sends the request to NPCI's UPI switch, which routes it to your bank to debit and the receiver's bank to credit — bank to bank, in real time. The app (PhonePe, GPay, Paytm) is just the front door.\n\nUPI now handles over ten billion transactions a month.",
    "#upi #npci #fintech #digitalindia #payments",
    S("📲", "You scan a QR code, type a PIN, and the money moves in two seconds. Here's what happens behind the scenes.",
      B(0, 1, EMO("📲", 60, 220), H("money moved in|*2 seconds*", 380, 140, at=.6))),
    S("🏷️", "The QR code holds the receiver's UPI ID, like a payment address for their bank account.",
      B(0, 1, BUB("QR contains", "upi://pay?pa=shop@okbank", 60, typed=True), H("a payment *address*", 420, 140, at=1.6))),
    S("🔀", "Your app sends the request to NPCI's UPI switch, which routes it between the two banks.",
      B(0, 1, FLOW([("📱", "your app"), ("🔀", "NPCI switch"), ("🏦", "banks")], 60, step=.6), H("NPCI *routes* it", 520, 140, at=2.0))),
    S("🏦", "Your bank checks your PIN and debits you. The receiver's bank credits them. Bank to bank, in real time.",
      B(0, 1, VS(("your bank", "~−₹500~", "debit", "r"), ("their bank", "*+₹500*", "credit", "g"), 60, size=150))),
    S("🚪", "PhonePe, Google Pay and Paytm are just front doors. The money moves between banks.",
      B(0, 1, TILES([("🟣", "PhonePe"), ("🔵", "Google Pay"), ("🔷", "Paytm")], 60, step=.4), H("apps = *front doors*", 440, 130, at=1.4))),
    S("📈", "That's why it's so fast and cheap. UPI now handles over ten billion transactions every month.",
      B(0, 1, NUM(0, 10, 60, " billion+", label="UPI transactions per month", size=200, dur=1.2), H("and *growing*", 420, 150, at=1.4))),
))

# 2
T.append(topic(
    "how-food-delivery-assigns-riders", "How food apps pick your delivery rider",
    ("🛵", "Who picks", "your delivery rider?", "g", "Inside <u>food delivery</u> logistics", ["prep time", "rider match", "ETA"]),
    "You order food — but who decides which rider picks it up? 🛵\n\nDelivery apps predict how long the restaurant will take, then match a rider who can arrive just as the food is ready, considering distance, traffic and other orders nearby. Your ETA is a prediction that's updated live.\n\nIt's a giant real-time matching puzzle.",
    "#zomato #swiggy #fooddelivery #logistics #algorithms",
    S("🛵", "You order food. Within seconds, an algorithm decides which rider will bring it. How does it choose?",
      B(0, 1, EMO("🛵", 60, 220), H("who *picks* the rider?", 400, 130, at=.6))),
    S("⏱️", "First, it predicts how long the restaurant will take to cook, based on the dish, time of day and how busy they are.",
      B(0, 1, NUM(0, 18, 60, " min", label="predicted prep time", size=220, dur=1.0, color="a"), H("predict the *kitchen*", 420, 130, at=1.2))),
    S("🧩", "Then it matches a rider who can reach the restaurant just as the food is ready. Not too early, not too late.",
      B(0, 1, SCATTER("🛵", [[160, 60], [380, 160], [620, 40], [840, 180]], 0, size=80), EMO("🏪", 300, 120, at=.6),
        H("arrive *just in time*", 480, 130, at=1.4))),
    S("🗺️", "It weighs distance, traffic, and whether that rider can pick up another order on the same route.",
      B(0, 1, TILES([("📏", "distance"), ("🚦", "traffic"), ("📦", "batching")], 60, step=.4), H("many things at *once*", 440, 130, at=1.4))),
    S("📍", "Your ETA is a live prediction, updated as the food is cooked and the rider moves.",
      B(0, 1, FLOW([("🍳", "cooking"), ("🛵", "pickup"), ("🏠", "your door")], 60, step=.6), H("a *live* prediction", 520, 140, at=2.0))),
))

# 3
T.append(topic(
    "how-surge-pricing-works", "How surge pricing works",
    ("⚡", "Why your cab costs", "2× right now", "a", "How <u>surge pricing</u> works", ["demand", "supply", "price"]),
    "Rain starts, and your cab price jumps. Why? ⚡\n\nRide apps compare demand (people requesting rides) with supply (drivers nearby). When demand is much higher, prices rise in that area. The idea: higher prices pull more drivers in and reduce some requests, so the people who really need a ride can get one.\n\nWait 10 minutes or walk a few blocks, and the price can change.",
    "#uber #ola #surgepricing #economics #businessmodel",
    S("🌧️", "It starts raining, and suddenly your cab costs twice as much. Here's how surge pricing works.",
      B(0, 1, NUM(1, 2, 60, "×", dec=1, label="price right now", size=260, dur=1.2, color="r"), H("why *2×*?", 420, 160, at=1.4))),
    S("⚖️", "The app constantly compares demand, people requesting rides, with supply, drivers nearby.",
      B(0, 1, VS(("demand", "*🙋🙋🙋*", "riders requesting", "g"), ("supply", "^🚗^", "drivers nearby", "a"), 60, size=120))),
    S("📈", "When demand is much higher than supply in an area, the price goes up there.",
      B(0, 1, LAB("price multiplier", 20), BARS([("Normal evening", 30, "g"), ("Rain + office rush", 75, "a"), ("Big concert ends", 100, "r")], 100, show=False),
        H("more demand = *higher price*", 560, 110, at=1.4))),
    S("🚗", "Higher prices pull more drivers into that area, and some people decide to wait. That rebalances things.",
      B(0, 1, FLOW([("💰", "higher price"), ("🚗", "more drivers"), ("⚖️", "rebalanced")], 60, step=.6), H("it *rebalances*", 520, 150, at=2.0))),
    S("🚶", "Tip: wait ten minutes or walk a few blocks. Surge is local, and it changes fast.",
      B(0, 1, CHK(["Wait 10 minutes", "Walk a few blocks", "Compare apps"], 80, step=1.0))),
))

# 4
T.append(topic(
    "how-next-day-delivery-works", "How next-day delivery is even possible",
    ("📦", "Your parcel was near you", "before you ordered", "g", "How <u>next-day delivery</u> works", ["forecasting", "warehouses", "routing"]),
    "How does a parcel reach you by tomorrow? Often, it was already near you before you ordered. 📦\n\nBig e-commerce companies forecast what each region will buy and stock those items in warehouses close to customers. When you order, it's picked, packed and routed through sorting centres and the last-mile hub overnight.\n\nPrediction does most of the work.",
    "#amazon #flipkart #ecommerce #supplychain #logistics",
    S("📦", "How can a parcel reach you by tomorrow? Often, it was already near you before you even ordered.",
      B(0, 1, EMO("📦", 60, 220), H("already *near you*", 400, 140, at=.6))),
    S("🔮", "Big e-commerce companies forecast what each region is likely to buy, using past orders, seasons and trends.",
      B(0, 1, TILES([("📊", "past orders"), ("🌦️", "seasons"), ("📈", "trends")], 60, step=.4), H("they *forecast* demand", 440, 120, at=1.4))),
    S("🏭", "Then they stock those items in warehouses close to customers, called fulfilment centres.",
      B(0, 1, SCATTER("🏭", [[180, 60], [420, 140], [680, 50], [860, 180], [300, 280]], 40, size=90), H("stock *close* to you", 480, 130, at=1.4))),
    S("🌙", "When you order, it's picked, packed and moved through sorting centres overnight.",
      B(0, 1, FLOW([("🧺", "pick & pack"), ("🔀", "sort centre"), ("🚚", "last-mile hub")], 60, step=.6), H("moves *overnight*", 520, 140, at=2.0))),
    S("🚚", "Then software plans each driver's route for the day. Prediction does most of the work.",
      B(0, 1, EMO("🗺️", 40, 200), H("prediction does|*most of the work*", 330, 130, at=.4))),
))

# 5
T.append(topic(
    "how-10-minute-delivery-works", "How 10-minute grocery delivery works",
    ("⏱️", "10-minute delivery", "isn't fast driving", "g", "The <u>dark store</u> trick", ["dark stores", "few km", "fast picking"]),
    "Groceries in 10 minutes? The trick isn't fast driving. ⏱️\n\nQuick-commerce apps use \"dark stores\" — small warehouses closed to the public, placed within a few kilometres of customers. They stock a limited set of popular items in a layout built for speed, so staff can pick an order in a couple of minutes, and the rider's trip is short.\n\nIt's distance, not speed.",
    "#blinkit #zepto #quickcommerce #darkstores #startups",
    S("⏱️", "Groceries at your door in ten minutes. The trick isn't fast driving.",
      B(0, 1, NUM(0, 10, 60, " min", label="delivery promise", size=260, dur=1.0), STAMP("not speeding", 250, 350, at=1.4))),
    S("🏪", "Quick commerce apps use dark stores. Small warehouses, closed to the public, built only for online orders.",
      B(0, 1, EMO("🏪", 40, 200), H("*dark* stores", 330, 170, at=.4))),
    S("📍", "They're placed within a few kilometres of customers, so the ride itself is short.",
      B(0, 1, NUM(0, 3, 60, " km", label="typical distance (a few km)", size=220, dur=1.0), H("short *trip*", 420, 160, at=1.2))),
    S("🧺", "They stock a limited set of popular items, in a layout built for speed. Staff can pick an order in a couple of minutes.",
      B(0, 1, FLOW([("📱", "order"), ("🧺", "pick ~2 min"), ("🛵", "ride")], 60, step=.6), H("built for *speed*", 520, 150, at=2.0))),
    S("📏", "So it's not about driving fast. It's about being close.",
      B(0, 1, H("not speed.|*distance.*", 200, 180))),
))

# 6
T.append(topic(
    "how-netflix-avoids-buffering", "How Netflix streams without buffering",
    ("🍿", "Netflix keeps servers", "inside your internet", "g", "Meet <u>Open Connect</u>", ["CDN", "near you", "pre-loaded"]),
    "Why does Netflix rarely buffer, even in 4K? 🍿\n\nNetflix runs its own content delivery network, Open Connect. It places its servers inside or next to internet providers' networks and pre-loads popular shows overnight. When you press play, the video often comes from a box just a few hops away instead of across the world.\n\nThe show is already close to you.",
    "#netflix #cdn #streaming #systemdesign #tech",
    S("🍿", "Millions press play at the same time, and Netflix rarely buffers. Here's the secret.",
      B(0, 1, EMO("🍿", 60, 220), H("rarely *buffers*", 400, 150, at=.6))),
    S("🌍", "If every video came from one data centre far away, the internet would choke.",
      B(0, 1, FLOW([("🏢", "far server"), ("🌍", "long trip"), ("🐢", "buffering")], 60, step=.6), H("too ~far~", 520, 170, at=2.0))),
    S("📦", "So Netflix built its own delivery network, called Open Connect. It places servers inside or next to internet providers.",
      B(0, 1, SCATTER("📦", [[180, 60], [400, 160], [640, 40], [860, 170], [290, 300]], 40, size=90), H("servers *near you*", 480, 140, at=1.4))),
    S("🌙", "Overnight, when traffic is low, popular shows are pre-loaded onto those boxes.",
      B(0, 1, EMO("🌙", 40, 200), H("pre-loaded *overnight*", 330, 130, at=.4))),
    S("▶️", "When you press play, the video often comes from a box just a few hops away. The show is already close to you.",
      B(0, 1, FLOW([("▶️", "you press play"), ("📦", "nearby box"), ("📺", "instant video")], 60, step=.6), H("already *close*", 520, 150, at=2.0))),
))

# 7
T.append(topic(
    "how-google-makes-money", "How Google makes money from free search",
    ("🔍", "Search is free.", "You're not the customer.", "a", "How <u>search ads</u> work", ["advertisers", "auction", "clicks"]),
    "Google search is free. So who pays? 🔍\n\nAdvertisers. When you search, an instant auction decides which ads appear. Ranking isn't just about the highest bid — it also weighs how relevant and useful the ad is. Advertisers usually pay only when someone clicks.\n\nSearch ads are one of the biggest money machines ever built.",
    "#google #advertising #searchengine #digitalmarketing #businessmodel",
    S("🔍", "Google search is free. So who's paying for all those data centres?",
      B(0, 1, EMO("🔍", 60, 220), H("free… so *who pays*?", 400, 140, at=.6))),
    S("📢", "Advertisers. Those sponsored results at the top are ads, and businesses pay for them.",
      B(0, 1, CARD('<div class="lab" style="color:var(--green)">sponsored</div><div style="margin-top:10px">Best running shoes — 40% off</div>', 60),
        H("*advertisers* pay", 420, 150, at=1.0))),
    S("⚡", "Every time you search, an instant auction decides which ads to show, in a fraction of a second.",
      B(0, 1, FLOW([("⌨️", "you search"), ("⚡", "auction"), ("📢", "ads shown")], 60, step=.6), H("an *instant auction*", 520, 130, at=2.0))),
    S("⚖️", "It's not just the highest bid. Google also weighs how relevant and useful the ad is.",
      B(0, 1, VS(("bid", "*💰*", "how much they pay", "g"), ("quality", "*⭐*", "how relevant", "g"), 60))),
    S("👆", "Advertisers usually pay only when someone clicks. Multiply that by billions of searches.",
      B(0, 1, EMO("👆", 40, 200), H("pay per *click*", 330, 160, at=.4), H("_× billions of searches_", 560, 90, at=1.0))),
))

# 8
T.append(topic(
    "how-upi-apps-make-money", "How UPI apps make money if UPI is free",
    ("💸", "UPI is free.", "So how do apps earn?", "g", "The <u>UPI app</u> business model", ["loans", "soundbox", "insurance"]),
    "Most UPI payments cost you nothing — so how do PhonePe and Paytm make money? 💸\n\nNot from the transfer itself. They earn from what they build around it: lending and credit products, insurance and investment distribution, merchant devices like payment soundboxes, and advertising. UPI brings you in; other products earn.\n\nFree payments are the hook.",
    "#upi #phonepe #paytm #fintech #businessmodel",
    S("💸", "Most UPI payments cost you nothing. So how do payment apps make money?",
      B(0, 1, NUM(0, 0, 60, "", prefix="₹", label="fee on a normal UPI payment", size=260, dur=.4), H("so how do they *earn*?", 420, 130, at=.8))),
    S("🪝", "Not from the transfer itself. Free payments bring you in, and keep you opening the app every day.",
      B(0, 1, EMO("🪝", 40, 200), H("free payments =|*the hook*", 330, 140, at=.4))),
    S("🏦", "They earn from what's built around it. Loans and credit, insurance, and investment products.",
      B(0, 1, TILES([("🏦", "loans & credit"), ("🛡️", "insurance"), ("📈", "investments")], 60, step=.4), H("built *around* payments", 440, 120, at=1.4))),
    S("🔊", "Shops pay for devices like payment soundboxes, and brands pay for ads inside the app.",
      B(0, 1, TILES([("🔊", "soundbox"), ("📢", "ads")], 60, step=.5, size=250), H("merchants & *brands* pay", 440, 120, at=1.4))),
    S("🧲", "So UPI is the magnet. The other products are the business.",
      B(0, 1, VS(("UPI", "^🧲^", "brings users", "a"), ("products", "*💰*", "make money", "g"), 60))),
))

# 9
T.append(topic(
    "how-freemium-works", "How freemium apps make money",
    ("🆓", "Free for millions,", "paid by a few", "g", "The <u>freemium</u> model", ["free tier", "upgrade", "conversion"]),
    "Spotify, Canva, Duolingo… free for millions. How do they survive? 🆓\n\nFreemium: the free version attracts a huge audience, and a smaller share upgrades to premium for more features or no ads. Free users still help — through ads, word of mouth and data that improves the product.\n\nThe free plan is marketing; premium pays the bills.",
    "#freemium #saas #spotify #canva #businessmodel",
    S("🆓", "Spotify, Canva, Duolingo. Free for millions of people. So how do they make money?",
      B(0, 1, TILES([("🎵", "music"), ("🎨", "design"), ("🦉", "languages")], 60, step=.4), H("free for *millions*", 440, 140, at=1.4))),
    S("🧲", "It's called freemium. A useful free version attracts a huge audience.",
      B(0, 1, SCATTER("🧍", [[150, 60], [290, 30], [430, 70], [570, 40], [710, 80], [850, 50]], 60, size=80), H("*freemium*", 400, 170, at=1.2))),
    S("⭐", "A smaller share upgrades to premium, for more features or no ads. They pay for everyone.",
      B(0, 1, LAB("users", 20), BARS([("Free", 80, "a"), ("Premium", 20, "g")], 100, show=False), H("a few *pay for all*", 420, 140, at=1.4))),
    S("📢", "Free users still help. Through ads, word of mouth, and usage that improves the product.",
      B(0, 1, TILES([("📢", "ads"), ("🗣️", "word of mouth"), ("🔧", "feedback")], 60, step=.4), H("free users *matter*", 440, 140, at=1.4))),
    S("🎯", "The free plan is marketing. Premium pays the bills.",
      B(0, 1, H("free = *marketing*|premium = bills", 200, 140))),
))

# 10
T.append(topic(
    "how-airline-prices-change", "Why flight prices keep changing",
    ("✈️", "Same seat,", "different price", "a", "How <u>dynamic pricing</u> works", ["fare buckets", "demand", "timing"]),
    "Checked a flight, came back an hour later, and it's pricier? ✈️\n\nAirlines sell the same seats at different prices in \"fare buckets\". Cheaper buckets sell out first, and pricing systems adjust based on demand, time to departure and competitors. That's dynamic pricing.\n\nBook early, stay flexible on dates, and compare.",
    "#flights #airfare #dynamicpricing #travelhacks #revenuemanagement",
    S("✈️", "You check a flight, come back an hour later, and the price went up. Same seat. Why?",
      B(0, 1, VS(("10 AM", "*4,200*", "", "g"), ("11 AM", "~5,100~", "", "r"), 60), H("same *seat*", 640, 140, at=1.4))),
    S("🪣", "Airlines sell the same seats at different prices, in groups called fare buckets.",
      B(0, 1, LAB("fare buckets", 20), BARS([("Saver", 30, "g"), ("Regular", 60, "a"), ("Flexi", 95, "r")], 100, show=False),
        H("*fare buckets*", 470, 150, at=1.4))),
    S("📉", "The cheapest buckets sell out first. Once they're gone, the next price is higher.",
      B(0, 1, TOKS(["~Saver~", "~Regular~"], 60, last="Flexi"), H("cheap seats *go first*", 380, 130, at=1.4))),
    S("🧠", "Pricing systems also adjust for demand, days left before the flight, and competitors' prices.",
      B(0, 1, TILES([("📈", "demand"), ("📅", "days left"), ("🏷️", "competitors")], 60, step=.4), H("*dynamic* pricing", 440, 140, at=1.4))),
    S("✅", "Your move: book early, be flexible with dates, and compare before you pay.",
      B(0, 1, CHK(["Book early", "Flexible dates", "Compare sites"], 80, step=1.0))),
))

# 11
T.append(topic(
    "how-sale-day-servers-survive", "How shopping sites survive sale-day traffic",
    ("🛒", "Sale day:", "millions click at 12:00", "g", "How sites <u>survive the rush</u>", ["auto-scaling", "queues", "caching"]),
    "Midnight sale: millions of people hit \"Buy\" at the same second. How doesn't it crash? 🛒\n\nBig shopping sites prepare for weeks: load testing, extra servers that scale up automatically, caching pages so they don't rebuild for every visitor, and virtual queues that let people in gradually. The checkout is protected the most.\n\nWhen it does break, it's usually the busiest single point.",
    "#ecommerce #bigbillionday #systemdesign #cloudcomputing #devops",
    S("🛒", "Midnight sale. Millions of people hit buy at the same second. Why doesn't the site crash?",
      B(0, 1, NUM(0, 12, 60, ":00", label="sale starts at", size=260, dur=1.0), H("millions, *same second*", 420, 120, at=1.2))),
    S("🧪", "Weeks before, engineers run load tests, simulating huge crowds to find what breaks first.",
      B(0, 1, TERM(["simulating 5,000,000 users…", "checkout latency ↑ at 3.2M", "→ fix before sale day"], 60, title="load test"),
        H("break it *before* sale day", 520, 110, at=3.0))),
    S("📈", "On the day, cloud servers scale up automatically as traffic rises.",
      B(0, 1, LAB("servers running", 20), BARS([("Normal day", 25, "g"), ("Sale night", 95, "a")], 100, show=False), H("*auto*-scaling", 420, 150, at=1.4))),
    S("🧊", "Pages are cached, so they aren't rebuilt for every visitor. And virtual queues let people in gradually.",
      B(0, 1, TILES([("🧊", "caching"), ("🚶", "virtual queue"), ("🛡️", "checkout first")], 60, step=.4), H("protect the *checkout*", 440, 120, at=1.4))),
    S("💥", "When it does break, it's usually one overloaded piece, like login, payments or the cart.",
      B(0, 1, EMO("💥", 40, 200), H("one weak *point*", 330, 150, at=.4))),
))

# 12
T.append(topic(
    "how-otp-sms-reach-you", "How OTP messages reach you in seconds",
    ("🔐", "Your OTP travels", "through 4 systems", "g", "How <u>OTP SMS</u> work", ["SMS gateway", "telecom", "DLT"]),
    "You click \"Send OTP\" and it arrives in seconds. What's in between? 🔐\n\nThe app generates a one-time code, sends it to an SMS gateway, which passes it to your telecom operator to deliver. In India, business SMS must be registered on TRAI's DLT system, which helps block spam and fake senders.\n\nNever share an OTP — no bank or app will ask for it.",
    "#otp #sms #cybersecurity #trai #fintech",
    S("🔐", "You tap send OTP, and a code arrives in seconds. It just passed through four different systems.",
      B(0, 1, BUB("SMS", "482915 is your OTP. Do not share it with anyone.", 60, typed=False), H("*4* systems", 420, 170, at=1.0))),
    S("🎲", "First, the app's server generates a random one time code, and remembers it for a few minutes.",
      B(0, 1, NUM(0, 482915, 60, "", label="random one-time code", size=200, dur=1.2), H("valid for *minutes*", 420, 140, at=1.4))),
    S("📡", "It sends the message to an SMS gateway, which hands it to your telecom operator to deliver.",
      B(0, 1, FLOW([("🖥️", "app server"), ("📡", "SMS gateway"), ("🗼", "telecom")], 60, step=.6), H("handed *along*", 520, 150, at=2.0))),
    S("📋", "In India, business messages must be registered on TRAI's DLT system, which helps block spam and fake senders.",
      B(0, 1, CARD('<div class="lab" style="color:var(--green)">DLT registered</div><div style="margin-top:10px">Sender ID + message template approved ✓</div>', 60),
        H("registered *senders*", 420, 140, at=1.2))),
    S("🛡️", "Remember: never share an OTP. No bank or real app will ever ask you for it.",
      B(0, 1, CHK(["Never share an OTP", "Read the full message", "Ignore OTPs you didn't request"], 80, step=1.0))),
))

# 13
T.append(topic(
    "how-startups-raise-money", "How startups raise money",
    ("🚀", "How a startup", "gets funded", "g", "Seed, <u>Series A</u> and beyond", ["equity", "rounds", "dilution"]),
    "How do startups get money before they make money? 🚀\n\nThey sell a slice of ownership (equity) to investors in rounds: pre-seed and seed for an idea and early product, then Series A, B, C as they grow. Each round brings cash but shrinks the founders' share — that's dilution. Investors bet that a few winners will pay for many failures.\n\nFunding is fuel, not success.",
    "#startups #venturecapital #funding #seriesa #entrepreneur",
    S("🚀", "Most startups spend money long before they make any. So where does it come from?",
      B(0, 1, EMO("🚀", 60, 220), H("spend *before* earning", 400, 130, at=.6))),
    S("🥧", "They sell a slice of the company, called equity, to investors in exchange for cash.",
      B(0, 1, VS(("founders give", "^equity^", "a slice of ownership", "a"), ("investors give", "*cash*", "to grow", "g"), 60, size=150))),
    S("🪜", "It happens in rounds. Pre-seed and seed for the idea, then Series A, B and C as the company grows.",
      B(0, 1, TOKS(["Pre-seed", "Seed", "Series A", "Series B"], 60, step=.3), H("*rounds* of funding", 360, 140, at=1.6))),
    S("📉", "Each round brings cash, but shrinks the founders' share. That's called dilution.",
      B(0, 1, LAB("founders' ownership (illustrative)", 20), BARS([("Start", 100, "g"), ("After seed", 80, "g"), ("After Series A", 60, "a")], 100, show=False),
        H("*dilution*", 520, 160, at=1.4))),
    S("🎲", "Investors know most startups fail. They bet that a few big winners will pay for many losses. Funding is fuel, not success.",
      B(0, 1, H("funding is *fuel*,|not success", 200, 150))),
))

# 14
T.append(topic(
    "what-is-a-unicorn-valuation", "What a 'unicorn' valuation really means",
    ("🦄", "Worth $1 billion", "but not profitable?", "a", "What <u>valuation</u> really means", ["valuation", "revenue", "profit"]),
    "How can a company be \"worth\" $1 billion and still lose money? 🦄\n\nA unicorn is a private startup valued at $1 billion or more. But valuation is what investors agree to pay for a share, based on future expectations — not cash in the bank, and not profit. Revenue is money coming in; profit is what's left after costs.\n\nValuation is a bet on the future.",
    "#unicorn #startups #valuation #venturecapital #business",
    S("🦄", "A startup is worth one billion dollars, and still losing money. How?",
      B(0, 1, NUM(0, 1, 60, " billion $", label="valuation", size=220, dur=1.0), STAMP("not profitable", 220, 340, at=1.4))),
    S("🦄", "A unicorn is a private startup valued at one billion dollars or more.",
      B(0, 1, EMO("🦄", 40, 200), H("$1B+ = *unicorn*", 330, 150, at=.4))),
    S("🔮", "But valuation is what investors agree to pay for a share, based on what they expect the company to become.",
      B(0, 1, FLOW([("📈", "expected growth"), ("🤝", "investor deal"), ("🦄", "valuation")], 60, step=.6), H("based on the *future*", 520, 130, at=2.0))),
    S("💵", "It isn't cash in the bank, and it isn't profit.",
      B(0, 1, TILES([("💵", "≠ cash"), ("📊", "≠ profit")], 60, step=.5, size=250), H("not *money in hand*", 440, 130, at=1.4))),
    S("🧮", "Revenue is money coming in. Profit is what's left after costs. Valuation is a bet on the future.",
      B(0, 1, VS(("revenue", "*in*", "sales", "g"), ("profit", "^left^", "after costs", "a"), 60, size=200))),
))

# 15
T.append(topic(
    "cac-vs-ltv", "Why startups burn so much money",
    ("🔥", "Why startups", "burn cash", "r", "<u>CAC</u> vs <u>LTV</u>", ["acquisition cost", "lifetime value", "payback"]),
    "Why do startups give away discounts and still lose money? 🔥\n\nTwo numbers: CAC (customer acquisition cost — what it costs to win one customer through ads, offers, cashback) and LTV (lifetime value — what that customer brings in over time). Burning cash makes sense only if LTV ends up clearly higher than CAC.\n\nWhen it isn't, the discounts stop.",
    "#startups #cac #ltv #unitEconomics #business",
    S("🔥", "Startups throw discounts and cashback at you, and lose money doing it. Here's the math they're betting on.",
      B(0, 1, EMO("🔥", 60, 220), H("losing money *on purpose*?", 400, 120, at=.6))),
    S("💸", "First number, CAC. Customer acquisition cost. What it costs to win one new customer through ads, offers and cashback.",
      B(0, 1, H("*CAC*", 60, 220), TILES([("📢", "ads"), ("🎁", "offers"), ("💸", "cashback")], 320, step=.4, at=.6))),
    S("💰", "Second number, LTV. Lifetime value. How much that customer brings in over the whole time they stay.",
      B(0, 1, H("*LTV*", 60, 220), H("_everything you'll spend there, over time_", 330, 70, at=.6))),
    S("⚖️", "Burning cash only makes sense if lifetime value ends up clearly higher than acquisition cost.",
      B(0, 1, VS(("healthy", "*LTV > CAC*", "", "g"), ("trouble", "~CAC > LTV~", "", "r"), 60, size=110))),
    S("✂️", "When it isn't, the discounts stop, prices go up, and the free delivery quietly disappears.",
      B(0, 1, TILES([("🏷️", "fewer discounts"), ("💰", "higher prices"), ("🚚", "delivery fees")], 60, step=.4), H("the *party ends*", 440, 140, at=1.4))),
))

# 16
T.append(topic(
    "how-food-apps-make-money", "How food delivery apps make money",
    ("🍔", "Who pays for", "your food delivery?", "g", "The <u>food app</u> business model", ["commission", "fees", "ads"]),
    "Who actually pays for your food delivery? 🍔\n\nFood apps earn from several sides: a commission from the restaurant on each order, delivery and platform fees from you, ads where restaurants pay to appear higher, and subscriptions like delivery passes. The rider's pay and discounts come out of that.\n\nEvery order is split many ways.",
    "#zomato #swiggy #fooddelivery #businessmodel #startups",
    S("🍔", "You pay for your food and a delivery fee. But who else is paying the app?",
      B(0, 1, EMO("🍔", 60, 220), H("who *else* pays?", 400, 150, at=.6))),
    S("🏪", "Restaurants pay a commission on each order that comes through the app.",
      B(0, 1, FLOW([("🛒", "your order"), ("🏪", "restaurant"), ("💰", "commission")], 60, step=.6), H("restaurants *pay* too", 520, 130, at=2.0))),
    S("🧾", "You pay delivery and platform fees, and some people pay for a monthly delivery pass.",
      B(0, 1, CARD('<div class="lab">bill</div><div style="margin-top:10px">Delivery fee ✓<br>Platform fee ✓<br>Pass member ✓</div>', 60),
        H("*fees* add up", 460, 150, at=1.2))),
    S("📢", "Restaurants also pay for ads, to show up higher when you scroll.",
      B(0, 1, BUB("", "⭐ Promoted · 30% off on your first order", 60, typed=False), H("*ads* inside the app", 420, 130, at=1.0))),
    S("🍕", "Out of all that come the rider's pay, discounts and costs. Every single order is split many ways.",
      B(0, 1, LAB("one order, split", 20), BARS([("Restaurant", 70, "g"), ("App", 20, "a"), ("Rider", 10, "b")], 100, show=False),
        H("split *many ways*", 420, 140, at=1.4), H("_illustrative_", 600, 70, at=1.8))),
))

# 17
T.append(topic(
    "how-app-stores-take-a-cut", "How app stores take a cut",
    ("📱", "Every app purchase", "pays a toll", "a", "The <u>app store</u> commission", ["15–30%", "in-app", "fees"]),
    "Bought a subscription inside an app? A slice went to Apple or Google. 📱\n\nApp stores generally take a commission on paid apps and in-app purchases — typically 15% to 30%, depending on the program and the developer's size. That's why some services ask you to subscribe on their website instead, and why app pricing has become a legal battle in several countries.\n\nCheck the website price before you buy in-app.",
    "#appstore #googleplay #apple #apps #businessmodel",
    S("📱", "You buy a subscription inside an app. A slice of that money goes to Apple or Google.",
      B(0, 1, EMO("📱", 60, 220), H("a slice goes to|*the store*", 380, 140, at=.6))),
    S("💰", "App stores generally take a commission on paid apps and in-app purchases. Typically fifteen to thirty percent.",
      B(0, 1, NUM(0, 30, 60, "%", label="typical commission (15–30%)", size=260, dur=1.0, color="a"), H("the *toll*", 420, 170, at=1.2))),
    S("📊", "The exact rate depends on the program, like smaller developers or long running subscriptions.",
      B(0, 1, LAB("commission", 20), BARS([("Standard", 30, "a"), ("Small dev / subscription yr 2", 15, "g")], 100, show=False),
        H("it *depends*", 420, 160, at=1.4))),
    S("🌐", "That's why some services ask you to subscribe on their website instead. No store cut.",
      B(0, 1, VS(("in-app", "^₹499^", "store takes a cut", "a"), ("website", "*₹399*", "no cut", "g"), 60), H("_example_", 640, 70, at=1.4))),
    S("⚖️", "App store fees have turned into legal battles in several countries. Tip: check the website price before buying in-app.",
      B(0, 1, CHK(["Check the website price", "Compare plans", "Cancel unused subs"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-cashback-really-works", "How cashback really works",
    ("🎁", "Who pays for", "your cashback?", "g", "The <u>cashback</u> business", ["marketing budget", "habits", "breakage"]),
    "Cashback feels like free money. Who's actually paying? 🎁\n\nUsually it's a marketing budget — from the app, a brand or a bank — spent to win you over and build a habit. Some rewards are never redeemed or expire (called breakage), and \"up to\" offers mean most people get less than the headline.\n\nCompare the final price, not the cashback.",
    "#cashback #rewards #fintech #marketing #moneytips",
    S("🎁", "Cashback feels like free money. But somebody is paying for it.",
      B(0, 1, BUB("app", "🎉 You won ₹25 cashback!", 60, typed=False), H("*free* money?", 420, 160, at=1.0))),
    S("📢", "Usually it's a marketing budget, from the app, a brand, or a bank, spent to win you over.",
      B(0, 1, TILES([("📱", "app"), ("🏷️", "brand"), ("🏦", "bank")], 60, step=.4), H("a *marketing* budget", 440, 130, at=1.4))),
    S("🔁", "The goal is a habit. Once you use the app every day, the cashback can shrink.",
      B(0, 1, FLOW([("🎁", "cashback"), ("🔁", "habit"), ("📉", "less cashback")], 60, step=.6), H("buying your *habit*", 520, 130, at=2.0))),
    S("⏳", "Some rewards are never used or simply expire. The industry calls that breakage.",
      B(0, 1, CARD('<div class="lab">rewards</div><div style="margin-top:10px">₹50 voucher · <b style="color:var(--red)">expired</b></div>', 60),
        H("*breakage*", 420, 170, at=1.0))),
    S("🔍", "And up to offers mean most people get less than the headline. Compare the final price, not the cashback.",
      B(0, 1, CHK(["Read \"up to\" carefully", "Compare final prices", "Use rewards before expiry"], 80, step=1.0))),
))

# 19
T.append(topic(
    "how-instagram-makes-money", "How Instagram makes money",
    ("📸", "Instagram is free.", "Ads pay for it.", "g", "How <u>social apps</u> make money", ["ads", "targeting", "attention"]),
    "Instagram is free to use. So how does it make money? 📸\n\nMostly ads. Brands pay to show posts and reels to people likely to be interested, based on signals like what you follow, watch and interact with. The more time people spend, the more ad slots there are.\n\nYour attention is the product being sold.",
    "#instagram #meta #socialmedia #digitalmarketing #businessmodel",
    S("📸", "Instagram is free to use. So how does it make money?",
      B(0, 1, EMO("📸", 60, 220), H("free… so *how*?", 400, 160, at=.6))),
    S("📢", "Mostly ads. Every few posts or reels, there's a sponsored one.",
      B(0, 1, TOKS(["post", "reel", "post", "*ad*", "reel"], 60, step=.3), H("mostly *ads*", 360, 170, at=1.6))),
    S("🎯", "Brands pay to show ads to people likely to be interested, based on what you follow, watch and interact with.",
      B(0, 1, TILES([("👤", "who you follow"), ("⏱️", "what you watch"), ("❤️", "what you like")], 60, step=.4), H("*targeted* ads", 440, 150, at=1.4))),
    S("⏳", "The more time people spend in the app, the more ad slots there are to sell.",
      B(0, 1, LAB("ad slots", 20), BARS([("10 min a day", 25, "a"), ("60 min a day", 95, "g")], 100, show=False), H("time = *ad slots*", 420, 150, at=1.4))),
    S("👀", "So the real product being sold is attention. Yours.",
      B(0, 1, H("the product is|*your attention*", 200, 150))),
))

# 20
T.append(topic(
    "how-saas-recurring-revenue-works", "Why every app wants a subscription",
    ("🔁", "Why every app wants", "a subscription", "g", "The magic of <u>recurring revenue</u>", ["MRR", "churn", "predictable"]),
    "Why is every app turning into a monthly subscription? 🔁\n\nBecause recurring revenue is predictable. Instead of selling once, a company earns every month (MRR — monthly recurring revenue), can plan ahead, and grows as long as new subscribers outpace those who cancel (churn). Investors often value predictable revenue more highly.\n\nThat's why \"buy once\" is disappearing.",
    "#saas #subscription #mrr #startups #businessmodel",
    S("🔁", "Why is every app turning into a monthly subscription? Even ones you used to buy once.",
      B(0, 1, VS(("before", "^buy once^", "", "a"), ("now", "*₹/month*", "", "g"), 60, size=120))),
    S("📅", "Because recurring revenue is predictable. Instead of one sale, the company earns every single month.",
      B(0, 1, TOKS(["Jan", "Feb", "Mar", "Apr", "May", "Jun"], 60, step=.2), H("earns *every month*", 360, 140, at=1.6))),
    S("📊", "Founders track MRR, monthly recurring revenue, to plan hiring and spending ahead.",
      B(0, 1, H("*MRR*", 60, 220), LAB("monthly recurring revenue", 320, at=.4), LAB("growing month by month", 400, at=.8), BARS([("Month 1", 30, "a"), ("Month 6", 60, "g"), ("Month 12", 95, "g")], 470, at=1.0, show=False))),
    S("🚪", "It grows as long as new subscribers outpace people who cancel. That's called churn.",
      B(0, 1, VS(("new subs", "*+120*", "joined", "g"), ("churn", "~-40~", "cancelled", "r"), 60, size=200))),
    S("💼", "Investors often value predictable revenue more highly. That's why buy once is disappearing.",
      B(0, 1, EMO("💼", 40, 200), H("predictable = *valuable*", 330, 130, at=.4))),
))

# 21
T.append(topic(
    "how-google-maps-makes-money", "How Google Maps makes money",
    ("🗺️", "Maps is free.", "Businesses pay.", "g", "How <u>Google Maps</u> earns", ["local ads", "APIs", "businesses"]),
    "Google Maps is free for you. So who pays? 🗺️\n\nBusinesses. Shops and restaurants can pay for promoted pins and ads in local search results. And other apps — like ride-hailing or delivery companies — can pay Google to use its maps, places and directions data through APIs.\n\nYour searches for \"near me\" are valuable.",
    "#googlemaps #google #localbusiness #api #businessmodel",
    S("🗺️", "Google Maps is free, and it's incredibly expensive to run. So who's paying?",
      B(0, 1, EMO("🗺️", 60, 220), H("free… *who pays*?", 400, 150, at=.6))),
    S("📍", "Businesses. Shops and restaurants can pay for promoted pins and ads in local results.",
      B(0, 1, BUB("search", "coffee near me → ☕ Promoted: Brew Lab · 0.4 km", 60, typed=False), H("*promoted* pins", 440, 150, at=1.2))),
    S("🔍", "Near me searches are valuable, because people searching are often ready to go somewhere right now.",
      B(0, 1, VS(("normal ad", "^maybe^", "someday", "a"), ("near me", "*now*", "ready to go", "g"), 60, size=150))),
    S("🔌", "Other companies can also pay Google to use its maps, places and directions inside their own apps, through APIs.",
      B(0, 1, FLOW([("📱", "other apps"), ("🔌", "Maps API"), ("💰", "Google")], 60, step=.6), H("apps *pay* for maps", 520, 130, at=2.0))),
    S("🧭", "So every time you search for something near you, you're part of a big local advertising business.",
      B(0, 1, H("\"near me\" =|*big business*", 200, 150))),
))

TOPICS = T
assert len(TOPICS) == 21
