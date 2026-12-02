"""Learn AI Daily — Business & Marketing Basics: 21 hand-written reels, finance-blue theme.

Classic, widely-taught marketing ideas explained simply for creators and small businesses. Ethical practice only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="finance-blue", header="LEARN AI DAILY · MARKETING BASICS", end_tag="MARKETING, EXPLAINED",
              end_line="Follow Learn AI Daily for one business lesson every day.")
CTA_TAGS = "#learnai #marketing #smallbusiness"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "unique-selling-proposition", "Why should anyone buy from you? Your USP",
    ("⭐", "Why buy", "from YOU?", "g", "Your <u>USP</u>", ["unique", "valuable", "one sentence"]),
    "If you can't explain why someone should choose you over others, customers won't know either. ⭐\n\nA USP (unique selling proposition) is the specific benefit that makes you different and matters to your customer. Not \"good quality\" (everyone says that), but something like \"home-cooked tiffin delivered hot by 1 PM\" or \"English coaching for working professionals, only on weekends\". Try writing yours in one sentence.",
    "#usp #branding #business #entrepreneur #marketing",
    S("⭐", "Why should someone buy from you, and not the shop next door? That answer is your USP.",
      B(0, 1, EMO("⭐", 60, 220), H("why *you*?", 400, 170, at=.6))),
    S("🎯", "A USP is a specific benefit that makes you different, and matters to your customer.",
      B(0, 1, H("*USP*", 60, 240), LAB("unique selling proposition", 340, at=.6))),
    S("🙅", "Not good quality, or best service. Everyone says that.",
      B(0, 1, VS(("vague", "^best quality^", "everyone says it", "a"), ("specific", "*hot by 1 PM*", "home-cooked tiffin", "g"), 60, size=110))),
    S("💡", "Something specific. Like, English coaching for working professionals, only on weekends.",
      B(0, 1, CARD("<b>English coaching</b> for <b>working professionals</b> — <b>weekends only</b>.", 60))),
    S("✅", "Try writing your USP in one sentence.",
      B(0, 1, CHK(["Specific", "Matters to customers", "One sentence"], 80, step=1.0))),
))

# 2
T.append(topic(
    "know-your-target-customer", "Marketing to everyone means marketing to no one",
    ("🎯", "Who is your", "customer?", "g", "Your <u>target customer</u>", ["who", "problem", "where they are"]),
    "\"My product is for everyone\" usually means the message connects with no one. 🎯\n\nDefine your ideal customer: who they are (age, job, city), what problem they have, what they care about, and where they spend time (Instagram, YouTube, WhatsApp groups, offline). Then write your posts and ads as if talking to that one person. You can always expand later.",
    "#targetaudience #customerpersona #marketing #business #entrepreneur",
    S("🎯", "My product is for everyone. That's one of the most common marketing mistakes.",
      B(0, 1, H("\"for everyone\"", 60, 170), STAMP("mistake", 640, 240, at=1.0))),
    S("👤", "Define your ideal customer. Who they are. Age, job, city.",
      B(0, 1, TILES([("👤", "who"), ("😩", "their problem"), ("📍", "where they are")], 60, step=.4), H("your *ideal* customer", 440, 140, at=1.4))),
    S("😩", "What problem do they have? What do they care about?",
      B(0, 1, EMO("😩", 40, 200), H("their *problem*", 330, 160, at=.4))),
    S("📱", "And where do they spend time? Instagram, YouTube, WhatsApp groups, or offline?",
      B(0, 1, VS(("everyone", "^generic message^", "", "a"), ("one person", "*message lands*", "", "g"), 60, size=120))),
    S("✅", "Write as if talking to that one person. You can expand later.",
      B(0, 1, CHK(["Who exactly", "Their problem", "Where they hang out"], 80, step=1.0))),
))

# 3
T.append(topic(
    "aida-marketing-model", "AIDA: the 4-step formula behind most ads",
    ("📢", "The formula", "behind ads", "g", "The <u>AIDA</u> model", ["attention", "interest", "desire → action"]),
    "AIDA is a classic marketing model that describes the steps from first seeing something to taking action. 📢\n\nAttention: grab it with a strong first line or visual. Interest: show you understand their problem. Desire: show the benefit or result. Action: tell them clearly what to do next — \"DM 'MENU'\", \"Book a free trial\". Use it to structure reels, posts, landing pages and emails.",
    "#aida #copywriting #marketing #ads #contentmarketing",
    S("📢", "Most good ads follow the same four steps. It's called AIDA.",
      B(0, 1, TOKS(["Attention", "Interest", "Desire", "Action"], 60, step=.4), H("*A·I·D·A*", 380, 200, at=1.8))),
    S("👀", "Attention. Grab it with a strong first line, or visual.",
      B(0, 1, H("1. *Attention*", 60, 180), LAB("a strong first line", 300, at=.6))),
    S("🤔", "Interest. Show you understand their problem.",
      B(0, 1, H("2. *Interest*", 60, 180), LAB("you get their problem", 300, at=.6))),
    S("💫", "Desire. Show the benefit, or the result they want.",
      B(0, 1, VS(("3. desire", "*the result*", "", "g"), ("4. action", "*what next*", "", "g"), 60, size=140))),
    S("👉", "Action. Tell them clearly what to do next. Like, DM menu, or book a free trial.",
      B(0, 1, CHK(["Grab attention", "Build interest", "Create desire", "Clear action"], 80, step=.8))),
))

# 4
T.append(topic(
    "four-ps-of-marketing", "The 4 Ps of marketing, explained simply",
    ("🧩", "Marketing in", "4 Ps", "g", "The <u>4 Ps</u>", ["product", "price", "place · promotion"]),
    "The 4 Ps are a classic way to think about marketing any product. 🧩\n\nProduct: what you sell and the problem it solves. Price: what you charge and how it compares. Place: where and how customers can buy it (shop, website, Instagram, delivery). Promotion: how people find out (ads, posts, word of mouth). If sales are slow, check which P is weakest.",
    "#4ps #marketingmix #business #marketing #mba",
    S("🧩", "Marketing isn't just ads. A classic way to think about it is the four Ps.",
      B(0, 1, TILES([("📦", "Product"), ("🏷️", "Price"), ("📍", "Place")], 60, step=.4), H("+ *Promotion*", 440, 170, at=1.4))),
    S("📦", "Product. What you sell, and the problem it solves.",
      B(0, 1, H("*Product*", 60, 220), LAB("what problem it solves", 320, at=.6))),
    S("🏷️", "Price. What you charge, and how it compares to alternatives.",
      B(0, 1, VS(("product", "*what*", "", "g"), ("price", "*how much*", "", "g"), 60, size=160))),
    S("📍", "Place. Where people can buy it. Promotion. How they find out about it.",
      B(0, 1, VS(("place", "*where*", "shop, online", "g"), ("promotion", "*how they hear*", "ads, posts", "g"), 60, size=125))),
    S("✅", "If sales are slow, check which P is the weakest.",
      B(0, 1, CHK(["Product", "Price", "Place", "Promotion"], 80, step=.8))),
))

# 5
T.append(topic(
    "social-proof-marketing", "Why reviews make people buy",
    ("⭐", "Why reviews", "sell", "g", "<u>Social proof</u>", ["others did it", "reviews", "real only"]),
    "When we're unsure, we look at what other people did. That's social proof. ⭐\n\nReviews, ratings, testimonials, \"500+ customers served\", and photos of real customers help new buyers trust you. Ask happy customers for a review — make it easy with a direct link. Only use real reviews: fake reviews mislead customers and can break consumer protection rules and platform policies.",
    "#socialproof #reviews #testimonials #smallbusiness #marketing",
    S("⭐", "Two restaurants. One full, one empty. Which do you pick? That's social proof.",
      B(0, 1, VS(("empty", "^hmm…^", "", "a"), ("busy", "*must be good*", "", "g"), 60, size=140))),
    S("👥", "When we're unsure, we look at what other people did.",
      B(0, 1, EMO("👥", 40, 200), H("we *follow* others", 330, 150, at=.4))),
    S("💬", "Reviews, ratings, testimonials, and photos of real customers help new buyers trust you.",
      B(0, 1, TILES([("⭐", "ratings"), ("💬", "testimonials"), ("📸", "customer photos")], 60, step=.4), H("*trust* builders", 440, 150, at=1.4))),
    S("🔗", "Ask happy customers for a review. Make it easy, with a direct link.",
      B(0, 1, FLOW([("😊", "happy customer"), ("🔗", "review link"), ("⭐", "new review")], 60, step=.6), H("just *ask*", 520, 170, at=2.0))),
    S("⚠️", "Only real reviews. Fake ones mislead customers, and can break consumer rules.",
      B(0, 1, CHK(["Collect real reviews", "Make it easy", "Never fake reviews"], 80, step=1.0))),
))

# 6
T.append(topic(
    "clear-call-to-action", "Your post needs a clear call to action",
    ("👉", "Tell people", "what to do next", "g", "A clear <u>CTA</u>", ["one action", "specific", "easy"]),
    "Great post, lots of likes — but no orders? You might be missing a clear call to action (CTA). 👉\n\nA CTA tells people exactly what to do next: \"DM 'PRICE' for the menu\", \"Save this for later\", \"Book via link in bio\". Use one main action per post, make it specific, and make it easy — the fewer steps, the better. Then track which CTAs actually work.",
    "#calltoaction #instagrammarketing #sales #smallbusiness #marketing",
    S("👉", "Your post got lots of likes. But zero orders. You might be missing one line.",
      B(0, 1, VS(("likes", "*500*", "", "g"), ("orders", "^0^", "", "a"), 60, size=180))),
    S("📣", "It's called a call to action. Telling people exactly what to do next.",
      B(0, 1, H("*CTA*", 60, 240), LAB("call to action", 340, at=.6))),
    S("💬", "DM price for the menu. Save this for later. Book through the link in bio.",
      B(0, 1, TOKS(["DM 'PRICE'", "Save this", "Link in bio"], 60, step=.5), H("*clear* next steps", 380, 150, at=1.6))),
    S("1️⃣", "Use one main action per post. Make it specific, and easy.",
      B(0, 1, VS(("vague", "^contact us^", "", "a"), ("specific", "*DM 'MENU'*", "", "g"), 60, size=140))),
    S("✅", "Then track which calls to action actually work.",
      B(0, 1, CHK(["One action", "Specific", "Few steps"], 80, step=1.0))),
))

# 7
T.append(topic(
    "charm-pricing-99", "Why prices end in 99",
    ("🏷️", "Why ₹499,", "not ₹500?", "g", "<u>Charm pricing</u>", ["left digit", "feels cheaper", "use honestly"]),
    "Why do so many prices end in 99? 🏷️\n\nIt's called charm pricing. We tend to read prices from left to right and focus on the first digit — so ₹499 can feel noticeably cheaper than ₹500, even though it's just ₹1 less. Research suggests it can influence choices in some situations. Some premium brands avoid it and use round numbers to signal quality. Test what works for your audience.",
    "#pricing #psychology #marketing #retail #business",
    S("🏷️", "Why is it four hundred ninety nine, and not five hundred? It's not about one rupee.",
      B(0, 1, VS(("feels like", "*₹400-something*", "", "g"), ("actually", "*₹1 less*", "than ₹500", "g"), 60, size=110))),
    S("👀", "We tend to read prices left to right, and focus on the first digit.",
      B(0, 1, H("*4*99", 60, 260), LAB("the first digit grabs attention", 360, at=.6))),
    S("🧠", "So four ninety nine can feel noticeably cheaper than five hundred. It's called charm pricing.",
      B(0, 1, EMO("🧠", 40, 200), H("*charm* pricing", 330, 160, at=.4))),
    S("💎", "Some premium brands avoid it, and use round numbers, to signal quality.",
      B(0, 1, VS(("value brands", "*₹499*", "", "g"), ("premium brands", "*₹500*", "round", "g"), 60, size=150))),
    S("✅", "Test what works for your audience.",
      B(0, 1, CHK(["Left digit effect", "Round = premium feel", "Test it"], 80, step=1.0))),
))

# 8
T.append(topic(
    "price-anchoring", "Why there's always an expensive option on the menu",
    ("⚓", "The expensive", "option trick", "g", "<u>Price anchoring</u>", ["first price", "comparison", "3 tiers"]),
    "Ever noticed a very expensive item on a menu or pricing page that few people buy? ⚓\n\nThat's often price anchoring: the first or highest price we see becomes a reference point, making other options look more reasonable. That's one reason many businesses offer three tiers — Basic, Standard, Premium — and many customers pick the middle. Use it honestly: every tier should be genuinely useful.",
    "#pricing #psychology #marketing #saas #business",
    S("⚓", "There's always one very expensive option on the menu. Few people buy it. So why is it there?",
      B(0, 1, EMO("⚓", 60, 220), H("the *expensive* option", 400, 130, at=.6))),
    S("🧠", "The first, or highest price we see becomes a reference point. An anchor.",
      B(0, 1, H("*anchor* price", 60, 200), LAB("our reference point", 320, at=.6))),
    S("⚖️", "Next to it, other options look more reasonable.",
      B(0, 1, BARS([("₹2,999", 100, "a"), ("₹1,499", 50, "g"), ("₹699", 23, "g")], 60, show=False), H("the middle looks *fair*", 460, 130, at=1.0))),
    S("3️⃣", "That's why many businesses offer three tiers. And many customers pick the middle.",
      B(0, 1, TOKS(["Basic", "Standard ⭐", "Premium"], 60, step=.5), H("*three* tiers", 380, 160, at=1.6))),
    S("✅", "Use it honestly. Every tier should be genuinely useful.",
      B(0, 1, CHK(["Anchor sets reference", "3 tiers", "Every tier must be real"], 80, step=1.0))),
))

# 9
T.append(topic(
    "retention-cheaper-than-acquisition", "Keeping a customer is cheaper than finding a new one",
    ("🔁", "Old customers", "are gold", "g", "<u>Customer retention</u>", ["repeat buys", "referrals", "follow up"]),
    "Many businesses spend most of their effort finding new customers — and forget existing ones. 🔁\n\nFinding a new customer often costs more than keeping one you already have, and happy repeat customers also bring referrals. Simple retention habits: thank customers, follow up after a purchase, remember their preferences, offer loyalty perks, and fix complaints quickly.",
    "#customerretention #loyalty #smallbusiness #marketing #business",
    S("🔁", "Chasing new customers all the time? Your existing ones might be your best opportunity.",
      B(0, 1, EMO("🔁", 60, 220), H("don't *forget* them", 400, 150, at=.6))),
    S("💸", "Finding a new customer often costs more than keeping one you already have.",
      B(0, 1, VS(("new customer", "^costs more^", "", "a"), ("repeat customer", "*costs less*", "", "g"), 60, size=125))),
    S("🗣️", "And happy repeat customers often bring referrals.",
      B(0, 1, FLOW([("😊", "happy customer"), ("🔁", "buys again"), ("🗣️", "tells friends")], 60, step=.6), H("a *growth* loop", 520, 150, at=2.0))),
    S("💝", "Thank them. Follow up after a purchase. Remember their preferences.",
      B(0, 1, TILES([("🙏", "thank you"), ("📞", "follow up"), ("🎁", "loyalty perks")], 60, step=.4), H("simple *habits*", 440, 150, at=1.4))),
    S("✅", "And fix complaints quickly. That alone can turn an unhappy customer into a loyal one.",
      B(0, 1, CHK(["Thank & follow up", "Loyalty perks", "Fix complaints fast"], 80, step=1.0))),
))

# 10
T.append(topic(
    "google-business-profile", "Get your local business on Google Maps",
    ("📍", "Get found on", "Google Maps", "g", "<u>Google Business Profile</u>", ["free", "photos & hours", "reviews"]),
    "When people search \"cafe near me\" or \"tailor near me\", Google shows local businesses on Maps. 📍\n\nA free Google Business Profile lets you appear there with your address, hours, phone number, photos and reviews. Keep it complete and up to date, add real photos, post updates, and reply to reviews. For many local businesses, it's one of the most valuable free marketing tools.",
    "#googlemaps #localbusiness #smallbusiness #seo #marketing",
    S("📍", "Someone searches, cafe near me. Does your business show up?",
      B(0, 1, BUB("Google search", "cafe near me", 60), H("are you *there*?", 420, 150, at=1.0))),
    S("🆓", "A free Google Business Profile lets you appear on Google Maps and search.",
      B(0, 1, H("*free* listing", 60, 200), LAB("google business profile", 320, at=.6))),
    S("🕐", "Add your address, hours, phone number, and real photos.",
      B(0, 1, TILES([("📍", "address"), ("🕐", "hours"), ("📸", "photos")], 60, step=.4), H("keep it *complete*", 440, 150, at=1.4))),
    S("⭐", "Post updates, and reply to reviews. Good and bad.",
      B(0, 1, VS(("empty profile", "^ignored^", "", "a"), ("active profile", "*chosen*", "", "g"), 60, size=140))),
    S("✅", "For local businesses, it's one of the most valuable free marketing tools.",
      B(0, 1, CHK(["Claim your profile", "Photos & hours", "Reply to reviews"], 80, step=1.0))),
))

# 11
T.append(topic(
    "build-an-email-or-whatsapp-list", "Why you need your own customer list",
    ("📋", "Own your", "audience", "g", "Build your <u>own list</u>", ["algorithms change", "consent", "direct reach"]),
    "Your followers live on someone else's platform. If the algorithm changes or your account has issues, you can lose reach overnight. 📋\n\nBuilding your own list — email subscribers or a WhatsApp broadcast/channel — gives you a direct way to reach interested customers. Offer something useful in return (a guide, early access, a discount). Always get clear permission, and make it easy to unsubscribe.",
    "#emailmarketing #whatsappbusiness #audience #creator #marketing",
    S("📋", "You have ten thousand followers. But if the algorithm changes, your reach can drop overnight.",
      B(0, 1, EMO("📋", 60, 220), H("you don't *own* followers", 400, 120, at=.6))),
    S("🏠", "Your own list, like email subscribers or a WhatsApp channel, gives you direct reach.",
      B(0, 1, VS(("followers", "^their rules^", "", "a"), ("your list", "*direct reach*", "", "g"), 60, size=115))),
    S("🎁", "Offer something useful in return. A guide, early access, or a discount.",
      B(0, 1, TILES([("📘", "free guide"), ("⏰", "early access"), ("🏷️", "discount")], 60, step=.4), H("give *value*", 440, 160, at=1.4))),
    S("✅", "Always get clear permission. And make it easy to unsubscribe.",
      B(0, 1, FLOW([("🎁", "offer value"), ("✅", "get consent"), ("📩", "send useful stuff")], 60, step=.6), H("*permission* first", 520, 150, at=2.0))),
    S("📈", "Over time, your list becomes one of your most valuable assets.",
      B(0, 1, CHK(["Build your own list", "Offer value", "Consent & easy opt-out"], 80, step=1.0))),
))

# 12
T.append(topic(
    "vanity-metrics-vs-real-metrics", "Likes don't pay the bills: track the right numbers",
    ("📊", "Likes vs", "real results", "g", "<u>Vanity</u> vs <u>real</u> metrics", ["followers", "leads", "sales"]),
    "Big follower counts feel good, but don't always mean business. 📊\n\nVanity metrics: likes, views, follower counts — nice, but not the goal by themselves. Business metrics: enquiries/DMs, leads, sales, repeat customers, revenue, cost per customer. Track the numbers connected to your actual goal, and use vanity metrics to understand what content attracts attention.",
    "#analytics #metrics #socialmediamarketing #business #marketing",
    S("📊", "A hundred thousand views on your reel. But zero sales. Which number actually matters?",
      B(0, 1, VS(("views", "*100K*", "", "g"), ("sales", "^0^", "", "a"), 60, size=180))),
    S("💅", "Vanity metrics: likes, views, follower counts. Nice, but not the goal by themselves.",
      B(0, 1, TILES([("❤️", "likes"), ("👁️", "views"), ("👥", "followers")], 60, step=.4), H("*vanity* metrics", 440, 150, at=1.4))),
    S("💰", "Business metrics: enquiries, leads, sales, repeat customers, and revenue.",
      B(0, 1, TILES([("💬", "enquiries"), ("🛒", "sales"), ("🔁", "repeat buyers")], 60, step=.4), H("*business* metrics", 440, 150, at=1.4))),
    S("🎯", "Track the numbers connected to your actual goal.",
      B(0, 1, FLOW([("👁️", "attention"), ("💬", "enquiry"), ("💰", "sale")], 60, step=.6), H("follow the *funnel*", 520, 150, at=2.0))),
    S("✅", "Use views and likes to learn what content gets attention. Use sales to judge success.",
      B(0, 1, CHK(["Know your goal", "Track enquiries & sales", "Views = signal, not goal"], 80, step=1.0))),
))

# 13
T.append(topic(
    "marketing-funnel-basics", "The marketing funnel, explained",
    ("🔻", "From stranger", "to customer", "g", "The <u>marketing funnel</u>", ["awareness", "consideration", "purchase"]),
    "Most people don't buy the first time they see you. That's where the marketing funnel helps. 🔻\n\nAwareness: people discover you (reels, ads, word of mouth). Consideration: they check your profile, reviews, prices. Conversion: they buy. Then loyalty: they buy again and recommend you. Each stage needs different content — fun reach content at the top, proof and details in the middle, clear offers at the bottom.",
    "#marketingfunnel #salesfunnel #digitalmarketing #business #marketing",
    S("🔻", "Most people don't buy the first time they see you. They move through a funnel.",
      B(0, 1, EMO("🔻", 60, 220), H("the *funnel*", 400, 170, at=.6))),
    S("👀", "Awareness. People discover you, through reels, ads, or word of mouth.",
      B(0, 1, BARS([("Awareness", 100, "g"), ("Consideration", 60, "g"), ("Purchase", 25, "g")], 60, show=False), H("fewer at each *step*", 460, 140, at=1.0))),
    S("🔍", "Consideration. They check your profile, reviews, and prices.",
      B(0, 1, TILES([("📱", "profile"), ("⭐", "reviews"), ("🏷️", "prices")], 60, step=.4), H("they *check* you", 440, 150, at=1.4))),
    S("🛒", "Conversion, they buy. Then loyalty, they buy again, and recommend you.",
      B(0, 1, FLOW([("👀", "discover"), ("🔍", "consider"), ("🛒", "buy")], 60, step=.6), H("+ *loyalty*", 520, 180, at=2.0))),
    S("✅", "Each stage needs different content. Reach at the top, proof in the middle, offers at the bottom.",
      B(0, 1, CHK(["Top: reach", "Middle: proof", "Bottom: clear offer"], 80, step=1.0))),
))

# 14
T.append(topic(
    "ab-testing-basics", "Test two versions, keep the winner",
    ("🆎", "A or B?", "Test it", "g", "<u>A/B testing</u>", ["one change", "same audience", "measure"]),
    "Not sure which headline, thumbnail or price works better? Test it. 🆎\n\nA/B testing means showing two versions (A and B) that differ in just one thing, then measuring which gets better results — clicks, sign-ups, sales. Change only one element at a time so you know what caused the difference, and give it enough time and audience to be meaningful. Many ad and email tools have this built in.",
    "#abtesting #growthmarketing #marketing #ads #business",
    S("🆎", "Two headlines. Which one gets more clicks? Don't guess. Test it.",
      B(0, 1, VS(("version A", "*headline 1*", "", "g"), ("version B", "*headline 2*", "", "g"), 60, size=130))),
    S("1️⃣", "Change only one thing at a time. Headline, image, price, or button.",
      B(0, 1, TILES([("🔤", "headline"), ("🖼️", "image"), ("🔘", "button")], 60, step=.4), H("*one* change", 440, 160, at=1.4))),
    S("📊", "Show both to similar audiences, and measure. Clicks, sign ups, or sales.",
      B(0, 1, BARS([("Version A", 45, "a"), ("Version B", 80, "g")], 60, show=False), H("B *wins*", 460, 170, at=1.0))),
    S("⏳", "Give it enough time, and enough people, for the result to be meaningful.",
      B(0, 1, EMO("⏳", 40, 200), H("enough *data*", 330, 160, at=.4))),
    S("✅", "Many ad and email tools have A B testing built in.",
      B(0, 1, CHK(["Two versions", "One change", "Measure results"], 80, step=1.0))),
))

# 15
T.append(topic(
    "brand-consistency", "Why consistent branding builds trust",
    ("🎨", "Same look,", "more trust", "g", "<u>Brand consistency</u>", ["colours", "fonts", "voice"]),
    "Seeing the same colours, fonts, logo and tone again and again helps people recognise and remember you. 🎨\n\nPick 2–3 brand colours, 1–2 fonts and a consistent tone of voice, and use them across your posts, packaging, website and messages. Consistency doesn't mean boring — it means people instantly know it's you. Templates make it much easier to stay consistent.",
    "#branding #brandidentity #design #smallbusiness #marketing",
    S("🎨", "Every post looks different. New colours, new fonts. People struggle to recognise you.",
      B(0, 1, EMO("🎨", 60, 220), H("*recognisable*?", 400, 160, at=.6))),
    S("🖌️", "Pick two or three brand colours, and one or two fonts.",
      B(0, 1, TILES([("🎨", "2–3 colours"), ("🔤", "1–2 fonts"), ("🗣️", "one voice")], 60, step=.4), H("your *brand kit*", 440, 150, at=1.4))),
    S("📦", "Use them everywhere. Posts, packaging, website, and messages.",
      B(0, 1, FLOW([("📱", "posts"), ("📦", "packaging"), ("🌐", "website")], 60, step=.6), H("*everywhere*", 520, 170, at=2.0))),
    S("🔁", "Repetition builds recognition. And recognition builds trust.",
      B(0, 1, VS(("random looks", "^forgotten^", "", "a"), ("consistent", "*remembered*", "", "g"), 60, size=100))),
    S("✅", "Templates make it much easier to stay consistent.",
      B(0, 1, CHK(["Fixed colours & fonts", "Same tone", "Use templates"], 80, step=1.0))),
))

# 16
T.append(topic(
    "user-generated-content", "Let your customers create your content",
    ("📸", "Customers as", "creators", "g", "<u>User-generated content</u>", ["real photos", "ask permission", "credit them"]),
    "Content made by real customers — photos, videos, reviews — often feels more trustworthy than polished ads. 📸\n\nThis is called user-generated content (UGC). Encourage it: ask customers to tag you, create a simple hashtag, or run a small photo contest. Always ask permission before reposting, credit the creator, and never edit their words to say something they didn't.",
    "#ugc #usergeneratedcontent #socialmedia #smallbusiness #marketing",
    S("📸", "A customer posts a photo of your product, in real life. That can be more convincing than any ad.",
      B(0, 1, EMO("📸", 60, 220), H("*real* customers", 400, 150, at=.6))),
    S("🤳", "It's called user generated content. Photos, videos, and reviews from real customers.",
      B(0, 1, H("*UGC*", 60, 240), LAB("user-generated content", 340, at=.6))),
    S("#️⃣", "Encourage it. Ask customers to tag you, create a hashtag, or run a small photo contest.",
      B(0, 1, TILES([("🏷️", "tag us"), ("#️⃣", "hashtag"), ("🏆", "contest")], 60, step=.4), H("*encourage* it", 440, 160, at=1.4))),
    S("🙏", "Always ask permission before reposting, and credit the creator.",
      B(0, 1, VS(("without asking", "~repost~", "", "r"), ("with permission", "*repost + credit*", "", "g"), 60, size=115))),
    S("✅", "And never edit their words, to say something they didn't.",
      B(0, 1, CHK(["Encourage tagging", "Ask permission", "Credit creators"], 80, step=1.0))),
))

# 17
T.append(topic(
    "positioning-statement", "Position your business in one clear sentence",
    ("🧭", "What are you", "known for?", "g", "Your <u>positioning</u>", ["for whom", "what", "why different"]),
    "Positioning is the place you want to own in your customer's mind. 🧭\n\nA simple template: \"For [target customer] who [need], [brand] is a [category] that [key benefit], unlike [alternative] because [reason].\" Example: \"For busy working parents in Pune who want healthy meals, our tiffin service delivers home-style food by 1 PM, unlike restaurant delivery, because it's cooked fresh daily with less oil.\"",
    "#positioning #branding #strategy #business #marketing",
    S("🧭", "When customers think of you, what one idea comes to mind? That's your positioning.",
      B(0, 1, EMO("🧭", 60, 220), H("your *place* in their mind", 400, 120, at=.6))),
    S("📝", "A simple template. For target customer, who has a need.",
      B(0, 1, CARD("For <b>[who]</b> who <b>[need]</b>, <b>[brand]</b> is a <b>[category]</b> that <b>[benefit]</b>, unlike <b>[alternative]</b>, because <b>[reason]</b>.", 60))),
    S("🍱", "Example: for busy working parents who want healthy meals, our tiffin delivers home style food by one PM.",
      B(0, 1, CARD("For <b>busy working parents</b> wanting healthy meals — <b>home-style tiffin by 1 PM</b>, unlike restaurant delivery, <b>cooked fresh daily</b>.", 60))),
    S("🎯", "Clear positioning makes every decision easier. What to post, who to target, what to charge.",
      B(0, 1, TILES([("📱", "content"), ("🎯", "targeting"), ("🏷️", "pricing")], 60, step=.4), H("*guides* decisions", 440, 150, at=1.4))),
    S("✅", "Write yours in one sentence.",
      B(0, 1, CHK(["Who it's for", "Key benefit", "Why different"], 80, step=1.0))),
))

# 18
T.append(topic(
    "storytelling-in-marketing", "Stories sell better than features",
    ("📖", "Stories", "sell", "g", "<u>Storytelling</u> in marketing", ["problem", "journey", "result"]),
    "People remember stories more easily than lists of features. 📖\n\nA simple story structure: a relatable problem (\"I couldn't find a comfortable kurta for long workdays\"), the journey or attempt (\"so I started designing my own\"), and the result (\"now 2,000 customers wear them to office\"). Use real stories — yours, your team's or your customers' (with permission). Keep it honest; exaggerated stories damage trust.",
    "#storytelling #brandstory #contentmarketing #business #marketing",
    S("📖", "Breathable cotton, three sizes, five colours. Or a story about why you started. Which do people remember?",
      B(0, 1, VS(("features", "^forgotten^", "", "a"), ("a story", "*remembered*", "", "g"), 60, size=100))),
    S("😩", "Start with a relatable problem. I couldn't find a comfortable kurta for long workdays.",
      B(0, 1, H("1. *Problem*", 60, 200), LAB("relatable struggle", 320, at=.6))),
    S("🛠️", "Then the journey. So I started designing my own.",
      B(0, 1, H("2. *Journey*", 60, 200), LAB("what you tried", 320, at=.6))),
    S("🏆", "Then the result. Now thousands of customers wear them to office.",
      B(0, 1, FLOW([("😩", "problem"), ("🛠️", "journey"), ("🏆", "result")], 60, step=.6), H("a simple *arc*", 520, 160, at=2.0))),
    S("✅", "Use real stories. Exaggerated ones damage trust.",
      B(0, 1, CHK(["Relatable problem", "Real journey", "Honest result"], 80, step=1.0))),
))

# 19
T.append(topic(
    "seo-basics-for-small-business", "SEO basics: get found on Google",
    ("🔎", "Get found", "on Google", "g", "<u>SEO</u> basics", ["keywords", "helpful pages", "patience"]),
    "SEO (search engine optimisation) means helping your website show up when people search on Google. 🔎\n\nBasics: understand what words customers actually search (\"birthday cake delivery Ahmedabad\"), create clear, genuinely helpful pages for those needs, use descriptive titles, make your site fast and mobile-friendly, and earn mentions from other sites. SEO takes time — think months, not days — and there are no shortcuts that are safe long-term.",
    "#seo #googlesearch #website #smallbusiness #marketing",
    S("🔎", "When someone searches for what you sell, do they find you? That's what SEO is about.",
      B(0, 1, EMO("🔎", 60, 220), H("get *found*", 400, 170, at=.6))),
    S("🔤", "Understand what words customers actually search. Like, birthday cake delivery Ahmedabad.",
      B(0, 1, BUB("Google search", "birthday cake delivery ahmedabad", 60), H("real *search words*", 420, 140, at=1.0))),
    S("📄", "Create clear, genuinely helpful pages for those needs. With descriptive titles.",
      B(0, 1, TILES([("📄", "helpful pages"), ("🏷️", "clear titles"), ("📱", "mobile-friendly")], 60, step=.4), H("the *basics*", 440, 160, at=1.4))),
    S("⚡", "Make your site fast, and mobile friendly. And earn mentions from other sites.",
      B(0, 1, VS(("slow, unclear", "^page 5^", "", "a"), ("fast, helpful", "*page 1*", "over time", "g"), 60, size=130))),
    S("⏳", "SEO takes months, not days. And there are no safe shortcuts.",
      B(0, 1, CHK(["Know search words", "Helpful pages", "Be patient"], 80, step=1.0))),
))

# 20
T.append(topic(
    "referral-programs", "Turn happy customers into your sales team",
    ("🤝", "Customers who", "bring customers", "g", "<u>Referral programs</u>", ["reward both", "easy to share", "track"]),
    "Word of mouth is powerful — people trust recommendations from friends. 🤝\n\nA referral program rewards customers for bringing new ones. Common designs reward both sides (\"Give ₹100, get ₹100\"), make sharing easy (a personal link or code) and track referrals properly. It works best when your product is already good — referrals amplify satisfaction, they don't create it.",
    "#referralmarketing #wordofmouth #growth #smallbusiness #marketing",
    S("🤝", "A friend recommends a restaurant. You trust that more than any ad. That's the power of referrals.",
      B(0, 1, EMO("🤝", 60, 220), H("friends *trust* friends", 400, 130, at=.6))),
    S("🎁", "A referral program rewards customers, for bringing new ones.",
      B(0, 1, FLOW([("😊", "customer"), ("🔗", "shares code"), ("🆕", "new customer")], 60, step=.6), H("*referrals*", 520, 170, at=2.0))),
    S("💝", "Many reward both sides. Give one hundred, get one hundred.",
      B(0, 1, VS(("you get", "*₹100*", "", "g"), ("friend gets", "*₹100*", "", "g"), 60, size=170))),
    S("🔗", "Make sharing easy with a personal link or code. And track referrals properly.",
      B(0, 1, TILES([("🔗", "personal link"), ("🔢", "unique code"), ("📊", "tracking")], 60, step=.4))),
    S("✅", "It works best when your product is already good. Referrals amplify happy customers.",
      B(0, 1, CHK(["Reward both sides", "Easy to share", "Good product first"], 80, step=1.0))),
))

# 21
T.append(topic(
    "dont-use-fake-urgency", "Why fake urgency hurts your business",
    ("⏰", "\"Only 2 left!\"", "— really?", "a", "<u>Fake urgency</u> backfires", ["lost trust", "dark patterns", "be honest"]),
    "\"Only 2 left!\" \"Offer ends in 10 minutes!\" — when it's fake, customers notice. ⏰\n\nGenuine urgency (a real festival sale end date, real limited stock) is fine. But fake countdown timers, false scarcity or hidden charges are considered \"dark patterns\" — they damage trust, can lead to refunds and bad reviews, and India's consumer protection authority has issued guidelines against such practices. Honest marketing builds long-term customers.",
    "#ethicalmarketing #darkpatterns #consumerrights #business #marketing",
    S("⏰", "Only two left. Offer ends in ten minutes. Then you refresh, and the timer restarts.",
      B(0, 1, BUB("website", "⏳ Offer ends in 09:59! Only 2 left!", 60, color="r"), H("fake *urgency*?", 420, 150, at=1.0))),
    S("✅", "Genuine urgency is fine. A real sale end date, or real limited stock.",
      B(0, 1, VS(("real", "*festival sale ends*", "", "g"), ("fake", "~restarting timer~", "", "r"), 60, size=110))),
    S("🕳️", "But fake timers, false scarcity, or hidden charges are called dark patterns.",
      B(0, 1, TILES([("⏳", "fake timers"), ("📉", "false scarcity"), ("🧾", "hidden charges")], 60, step=.4), H("*dark* patterns", 440, 150, at=1.4))),
    S("⚖️", "They damage trust, lead to bad reviews, and India's consumer authority has issued guidelines against them.",
      B(0, 1, EMO("⚖️", 40, 200), H("trust *lost*", 330, 170, at=.4))),
    S("🤝", "Honest marketing builds customers who come back.",
      B(0, 1, CHK(["Real urgency only", "No hidden charges", "Build long-term trust"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
