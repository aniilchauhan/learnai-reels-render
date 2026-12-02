"""Learn AI Daily — Money & Side Hustle: 21 hand-written reels, light "notebook" theme.

Educational only: no income promises, no specific product picks. Figures are standard rules of thumb or
cited public studies; projections say "assuming" and are not guarantees.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="notebook", header="LEARN AI DAILY · MONEY EXPLAINED", end_tag="MONEY, EXPLAINED",
              end_line="Follow Learn AI Daily for more money, explained.",
              disclaimer="EDUCATIONAL ONLY · NOT FINANCIAL ADVICE")
CTA_TAGS = "#learnai #moneytips #personalfinance"
NOTE = "\n\n(Educational content, not financial advice.)"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}",
                scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "the-50-30-20-rule", "The 50/30/20 budget rule",
    ("💰", "Salary gone", "in 2 weeks?", "g", "Try the <u>50/30/20</u> rule", ["needs", "wants", "savings"]),
    "Salary comes in… and disappears in two weeks? 💰\n\nThe 50/30/20 rule is a simple starting point: about 50% for needs (rent, bills, food), 30% for wants (eating out, shopping, trips) and 20% for savings and paying off debt. Adjust the split to your life — the point is having one.\n\nTip: move the 20% out on salary day, before you can spend it.",
    "#budgeting #503020rule #savemoney #financetips #moneymanagement",
    S("💸", "Your salary hits your account and it's gone in two weeks. Here's a simple rule people use to fix that.",
      B(0, 1, EMO("💸", 60, 220), H("gone in *2 weeks*?", 400, 140, at=.6))),
    S("📊", "It's called the fifty thirty twenty rule. Fifty percent needs, thirty percent wants, twenty percent savings.",
      B(0, 1, LAB("the 50/30/20 rule", 20), BARS([("🏠 Needs", 50, "g"), ("🎉 Wants", 30, "a"), ("🏦 Save", 20, "b")], 100),
        H("one simple *split*", 470, 140, at=1.4))),
    S("🏠", "Needs are things you can't skip: rent, bills, groceries, loan payments.",
      B(0, 1, TILES([("🏠", "rent"), ("💡", "bills"), ("🛒", "groceries")], 60, step=.4), H("can't *skip* these", 440, 140, at=1.4))),
    S("🎉", "Wants are everything that's nice but optional: eating out, shopping, subscriptions, trips.",
      B(0, 1, TILES([("🍕", "eating out"), ("🛍️", "shopping"), ("✈️", "trips")], 60, step=.4), H("nice but *optional*", 440, 140, at=1.4))),
    S("🏦", "The twenty percent goes to savings and paying off debt. Move it out on salary day, before you can spend it.",
      B(0, 1, FLOW([("💰", "salary"), ("🏦", "20% out"), ("🛒", "spend rest")], 60, step=.6), H("save *first*", 520, 160, at=2.0))),
    S("✏️", "It's a starting point, not a law. Adjust the split to your life. What matters is having one.",
      B(0, 1, CHK(["Pick your split", "Automate the savings", "Check it monthly"], 80, step=1.0))),
))

# 2
T.append(topic(
    "the-rule-of-72", "The rule of 72",
    ("⏳", "When will your", "money double?", "g", "The <u>rule of 72</u>", ["72 ÷ rate", "doubling", "compounding"]),
    "Want to know when your money doubles? Divide 72 by the yearly return. ⏳\n\nAt 8% a year: 72 ÷ 8 = about 9 years. At 12%: about 6 years. It's a quick estimate for compounding — and it works backwards too: at 6% inflation, prices roughly double in 12 years.\n\nReturns are never guaranteed, but the math shows why starting early matters.",
    "#ruleof72 #compoundinterest #investing #financialliteracy #moneytips",
    S("⏳", "Want to know how long your money takes to double? There's a two second trick called the rule of seventy two.",
      B(0, 1, NUM(0, 72, 60, "", label="the magic number", size=280, dur=1.2), H("the rule of *72*", 420, 140, at=1.4))),
    S("➗", "Divide seventy two by your yearly return. At eight percent a year, seventy two divided by eight is nine years.",
      B(0, 1, TOKS(["72", "÷", "8%", "="], 60, last="9 years"), H("money *doubles*", 380, 150, at=1.8))),
    S("🚀", "At twelve percent, it's about six years. Higher return, faster doubling.",
      B(0, 1, LAB("years to double", 20), BARS([("6% a year", 100, "a"), ("8% a year", 75, "g"), ("12% a year", 50, "g")], 100, show=False),
        H("72 ÷ 12 = *6 years*", 470, 130, at=1.4))),
    S("📉", "It works backwards too. At six percent inflation, prices roughly double in twelve years.",
      B(0, 1, EMO("🛒", 40, 200), H("inflation *doubles*|prices too", 330, 140, at=.4), H("_72 ÷ 6 = 12 years_", 640, 90, at=1.2))),
    S("🌱", "Returns are never guaranteed. But the math shows why starting early beats starting big.",
      B(0, 1, VS(("start at 25", "*more*", "doublings", "g"), ("start at 35", "^fewer^", "doublings", "a"), 60, size=150))),
))

# 3
T.append(topic(
    "how-compounding-really-works", "Why compounding feels slow, then fast",
    ("📈", "Compounding is boring", "until it isn't", "g", "Why <u>time</u> beats timing", ["interest on interest", "time", "patience"]),
    "Compounding feels useless for years… then suddenly it isn't. 📈\n\nYou earn returns on your money, then returns on those returns. Example (assuming 12% a year, not guaranteed): investing 10,000 a month for 20 years means 24 lakh invested, which could grow to around 1 crore. Most of that growth comes in the later years.\n\nThe hardest part is not stopping early.",
    "#compounding #sip #investing #wealthbuilding #financialfreedom",
    S("📈", "Compounding feels boring for years. Then suddenly it isn't. Here's why.",
      B(0, 1, EMO("📈", 60, 220), H("boring… then *boom*", 400, 140, at=.6))),
    S("🔁", "You earn returns on your money. Then you earn returns on those returns. Interest on interest.",
      B(0, 1, FLOW([("💰", "money"), ("🌱", "returns"), ("🌳", "returns on returns")], 60, step=.7), H("interest on *interest*", 520, 120, at=2.2))),
    S("🧮", "Say you invest ten thousand a month for twenty years, assuming twelve percent a year. You put in twenty four lakh.",
      B(0, 1, NUM(0, 24, 60, " lakh", label="you invest (10,000 × 240 months)", size=220, dur=1.2), H("_assuming 12% a year_", 420, 90, at=1.4))),
    S("🌳", "It could grow to around one crore. And most of that growth happens in the last few years.",
      B(0, 1, LAB("value over time", 20), BARS([("Year 5", 8, "a"), ("Year 10", 23, "a"), ("Year 15", 50, "g"), ("Year 20", 100, "g")], 100, show=False),
        H("≈ *1 crore*", 600, 160, at=1.6))),
    S("🧘", "Returns aren't guaranteed, and markets go up and down. The hardest part is simply not stopping early.",
      B(0, 1, CHK(["Start small, start now", "Stay consistent", "Don't stop in a dip"], 80, step=1.0))),
))

# 4
T.append(topic(
    "why-you-need-an-emergency-fund", "Why you need an emergency fund first",
    ("🛟", "Before investing,", "build this first", "a", "The <u>emergency fund</u>", ["3–6 months", "separate", "liquid"]),
    "Before investing a single rupee, build this first. 🛟\n\nAn emergency fund is money set aside for job loss, medical bills or sudden repairs — a common guideline is 3 to 6 months of essential expenses. Keep it separate and easy to access, not in risky investments.\n\nIt's what stops one bad month from becoming debt.",
    "#emergencyfund #personalfinance #savingmoney #financialplanning #moneytips",
    S("🛟", "Before you invest anything, build this first. Your emergency fund.",
      B(0, 1, EMO("🛟", 60, 220), H("build this *first*", 400, 140, at=.6))),
    S("⚠️", "Life throws surprise bills. A job loss, a hospital visit, a broken phone right when you need it.",
      B(0, 1, TILES([("💼", "job loss"), ("🏥", "medical"), ("📱", "repairs")], 60, step=.4), H("surprise *bills*", 440, 150, at=1.4))),
    S("📏", "A common guideline is three to six months of your essential expenses, set aside.",
      B(0, 1, NUM(0, 6, 60, " months", label="of essential expenses (3–6)", size=220, dur=1.0), H("your *safety net*", 420, 140, at=1.2))),
    S("🏦", "Keep it separate and easy to reach, not in risky investments that might be down when you need it.",
      B(0, 1, VS(("emergency fund", "*safe*", "easy to access", "g"), ("risky assets", "^swing^", "may be down", "a"), 60, size=150))),
    S("💳", "Without it, one bad month goes straight onto a credit card. With it, it's just a bad month.",
      B(0, 1, FLOW([("⚠️", "surprise bill"), ("🛟", "fund pays"), ("😌", "no debt")], 60, step=.6), H("bad month, *not debt*", 520, 120, at=2.0))),
))

# 5
T.append(topic(
    "credit-card-minimum-due-trap", "The credit card minimum-due trap",
    ("💳", "Paying the minimum", "costs you a lot", "r", "The <u>minimum due</u> trap", ["interest", "full balance", "debt"]),
    "Paying only the \"minimum due\" on your credit card feels responsible. It isn't. 💳\n\nCard interest is often around 20–40% a year depending on country and card. Pay only the minimum and interest keeps running on the unpaid balance — and on many cards you also lose the interest-free period on new spends.\n\nPay the full statement amount whenever you can.",
    "#creditcard #debt #minimumpayment #personalfinance #moneymistakes",
    S("💳", "Paying only the minimum due on your credit card feels responsible. It's one of the most expensive habits in finance.",
      B(0, 1, CARD('<div class="lab">statement</div><div style="margin-top:10px">Total due: 40,000<br><b>Minimum due: 2,000</b></div>', 60),
        STAMP("trap", 400, 300, at=1.2), H("the *minimum* trap", 560, 130, at=1.6))),
    S("📈", "Credit card interest is often around twenty to forty percent a year, depending on your country and card.",
      B(0, 1, NUM(0, 40, 60, "%", label="yearly interest can reach", size=240, dur=1.2, color="r"), H("~very expensive~", 420, 130, at=1.4))),
    S("🔁", "Pay only the minimum and interest keeps running on everything you didn't pay.",
      B(0, 1, FLOW([("💳", "pay minimum"), ("📈", "interest on rest"), ("🔁", "balance grows")], 60, step=.7), H("the debt *snowballs*", 520, 120, at=2.2))),
    S("🛒", "On many cards, you also lose the interest free period, so even new purchases start charging interest.",
      B(0, 1, EMO("🛒", 40, 200), H("new spends get|~charged too~", 330, 140, at=.4))),
    S("✅", "Pay the full statement amount whenever you can. If you can't, stop using the card until it's cleared.",
      B(0, 1, CHK(["Pay the full amount", "Set up autopay", "Pause the card if behind"], 80, step=1.0))),
))

# 6
T.append(topic(
    "what-affects-your-credit-score", "What actually moves your credit score",
    ("📊", "What actually moves", "your credit score", "g", "The <u>big factors</u>", ["on-time pay", "usage", "history"]),
    "What actually moves your credit score? 📊\n\nThe biggest factor is paying on time, every time. Next is how much of your credit limit you use — keeping it under about 30% is a common guideline. Older accounts and a healthy mix help; lots of new loan applications in a short time can hurt.\n\nAutopay is the easiest win.",
    "#creditscore #cibil #creditcard #personalfinance #financetips",
    S("📊", "Your credit score decides your loan rates. So what actually moves it?",
      B(0, 1, NUM(300, 780, 60, "", label="credit score", size=260, dur=1.4), H("what *moves* it?", 420, 140, at=1.4))),
    S("⏰", "The biggest factor is payment history. Paying every bill on time, every single month.",
      B(0, 1, LAB("what matters most", 20), BARS([("⏰ On-time payments", 100, "g"), ("💳 Credit usage", 70, "g"), ("📅 History length", 40, "a")], 100, show=False),
        H("pay *on time*", 560, 150, at=1.4))),
    S("💳", "Next is how much of your limit you use. A common guideline is keeping it under thirty percent.",
      B(0, 1, NUM(0, 30, 60, "%", label="of your limit, or less", size=240, dur=1.0), H("use *less* of it", 420, 140, at=1.2))),
    S("📅", "Older accounts help, and many new loan applications in a short time can pull it down.",
      B(0, 1, VS(("old accounts", "*help*", "longer history", "g"), ("many new apps", "~hurt~", "in a short time", "r"), 60, size=150))),
    S("🤖", "The easiest win? Turn on autopay, so you never miss a due date.",
      B(0, 1, CHK(["Autopay every bill", "Keep usage under ~30%", "Don't apply for many loans at once"], 80, step=1.0))),
))

# 7
T.append(topic(
    "how-inflation-eats-savings", "How inflation quietly eats your savings",
    ("🫠", "Your savings are", "shrinking", "r", "How <u>inflation</u> works", ["prices up", "value down", "beat it"]),
    "Money sitting still is quietly shrinking. 🫠\n\nInflation means prices rise over time, so the same money buys less. At 6% inflation, prices roughly double in 12 years (rule of 72). If your savings earn less than inflation, you're losing buying power even though the number looks the same.\n\nThat's why long-term money usually needs to grow, not just sit.",
    "#inflation #savings #investing #financialliteracy #moneytips",
    S("🫠", "Money sitting in your account isn't just sitting there. It's quietly shrinking.",
      B(0, 1, EMO("🫠", 60, 220), H("quietly *shrinking*", 400, 140, at=.6))),
    S("🛒", "That's inflation. Prices go up over time, so the same money buys less.",
      B(0, 1, VS(("today", "*🛒🛒🛒*", "full cart", "g"), ("years later", "~🛒~", "same money", "r"), 60, size=120))),
    S("⏳", "At six percent inflation, prices roughly double in twelve years. That's the rule of seventy two.",
      B(0, 1, NUM(0, 12, 60, " years", label="for prices to double at 6%", size=220, dur=1.0), H("72 ÷ 6 = *12*", 420, 140, at=1.2))),
    S("📉", "If your savings earn less than inflation, you're losing buying power, even though the number looks the same.",
      B(0, 1, LAB("real growth", 20), BARS([("Earns 3%, inflation 6%", 20, "r"), ("Earns 9%, inflation 6%", 70, "g")], 100, show=False),
        H("same number, *less value*", 470, 110, at=1.4))),
    S("🌱", "That's why long term money usually needs to grow, not just sit. Keep the emergency fund safe, and invest the rest for the long run.",
      B(0, 1, CHK(["Emergency fund: safe", "Long-term money: grow", "Review once a year"], 80, step=1.0))),
))

# 8
T.append(topic(
    "how-sip-rupee-cost-averaging-works", "How a monthly SIP smooths out the market",
    ("📆", "Investing monthly", "beats guessing", "g", "How <u>SIPs</u> work", ["fixed amount", "more units", "habit"]),
    "Trying to time the market is hard. A monthly SIP takes the guessing out. 📆\n\nYou invest a fixed amount every month. When prices are low, that amount buys more units; when prices are high, it buys fewer. Over time your average cost smooths out — this is called rupee (or dollar) cost averaging.\n\nIt doesn't guarantee profit, but it builds the habit.",
    "#sip #mutualfunds #investing #rupeecostaveraging #personalfinance",
    S("📆", "Nobody can reliably guess when the market is at its lowest. A monthly SIP takes that guessing out.",
      B(0, 1, EMO("🔮", 60, 220), STAMP("no guessing", 260, 330, at=.8, color="g"), H("just *every month*", 600, 130, at=1.4))),
    S("💸", "You invest the same fixed amount every month, automatically.",
      B(0, 1, TOKS(["Jan", "Feb", "Mar", "Apr", "May"], 60, step=.25), H("same amount, *every month*", 360, 110, at=1.6))),
    S("🛒", "When prices are low, that amount buys more units. When prices are high, it buys fewer.",
      B(0, 1, VS(("price low", "*more*", "units bought", "g"), ("price high", "^fewer^", "units bought", "a"), 60, size=150))),
    S("⚖️", "Over time your average cost smooths out. This is called rupee, or dollar, cost averaging.",
      B(0, 1, WAVE(40, "market price", amp=60, color="a"), H("average cost *smooths out*", 360, 110, at=1.0))),
    S("✅", "It doesn't guarantee profit. But it builds the habit, and habits are what grow wealth.",
      B(0, 1, CHK(["Pick a date after salary", "Automate it", "Don't stop in a dip"], 80, step=1.0))),
))

# 9
T.append(topic(
    "index-funds-explained", "Index funds explained in 40 seconds",
    ("🧺", "Buy the whole market", "in one go", "g", "<u>Index funds</u> explained", ["low cost", "diversified", "simple"]),
    "What's an index fund? 🧺\n\nInstead of picking stocks, an index fund simply buys all the companies in an index, like the Nifty 50 or S&P 500. It's diversified, usually low-cost, and doesn't depend on a fund manager's picks. S&P's SPIVA reports have found that most actively managed funds trail their benchmark over long periods.\n\nSimple, boring, effective for many long-term investors.",
    "#indexfunds #investing #nifty50 #sp500 #passiveinvesting",
    S("🧺", "Picking winning stocks is hard. An index fund just buys the whole basket.",
      B(0, 1, EMO("🧺", 60, 220), H("buy the *whole basket*", 400, 130, at=.6))),
    S("📋", "An index is a list of companies, like the Nifty fifty or the S and P five hundred. An index fund buys all of them.",
      B(0, 1, TILES([("🇮🇳", "Nifty 50"), ("🇺🇸", "S&P 500")], 60, step=.5, size=250), H("buys *all* of them", 440, 140, at=1.4))),
    S("🧩", "So one fund spreads your money across many companies. If one falls, it's a small slice.",
      B(0, 1, DOTS(10, 5, 60, color="g", cell=64, odd=(2, 4)), H("one falls = *small slice*", 480, 120, at=1.2))),
    S("💸", "Costs are usually low, because there's no manager picking stocks.",
      B(0, 1, LAB("yearly fees (typical)", 20), BARS([("Index fund", 15, "g"), ("Active fund", 60, "a")], 100, show=False), H("lower *costs*", 420, 150, at=1.4))),
    S("📊", "And S and P's SPIVA reports have found most actively managed funds trail their benchmark over long periods.",
      B(0, 1, EMO("📊", 40, 200), H("most active funds|~trail the index~", 330, 130, at=.4), H("_SPIVA reports, long periods_", 640, 80, at=1.2))),
))

# 10
T.append(topic(
    "why-most-fo-traders-lose", "Why 9 in 10 F&O traders lose money",
    ("📉", "9 out of 10", "F&O traders lost money", "r", "What <u>SEBI's study</u> found", ["SEBI data", "leverage", "costs"]),
    "Thinking of trading futures & options for quick money? 📉\n\nSEBI's studies of individual F&O traders found about 9 out of 10 lost money (its 2024 study put it at 93% over FY22–FY24). Leverage magnifies losses, costs and taxes add up, and you're often trading against professionals with faster systems.\n\nIf you're learning, start with long-term investing, not leverage.",
    "#sebi #fno #optionstrading #stockmarketindia #tradingpsychology",
    S("📉", "Futures and options trading looks like quick money. Here's what India's market regulator found.",
      B(0, 1, EMO("🎰", 60, 220), H("quick money*?*", 400, 150, at=.6))),
    S("📋", "A SEBI study of individual traders found about nine out of ten lost money in F and O.",
      B(0, 1, DOTS(10, 1, 120, color="r", cell=90, odd=None), H("about *9 in 10* lost", 360, 140, at=1.2), H("_SEBI study_", 560, 90, at=1.8))),
    S("🎢", "Leverage is why. You control a big position with a small amount, so small moves cause big losses.",
      B(0, 1, VS(("your money", "*small*", "margin", "g"), ("your exposure", "~big~", "losses too", "r"), 60, size=150))),
    S("🧾", "Then brokerage, taxes and fees eat into every trade, win or lose.",
      B(0, 1, TILES([("🧾", "brokerage"), ("🏛️", "taxes"), ("💸", "fees")], 60, step=.4), H("costs on *every* trade", 440, 120, at=1.4))),
    S("🐢", "If you're starting out, learn long term investing first. Leverage can wait, maybe forever.",
      B(0, 1, CHK(["Long-term investing first", "Never trade borrowed money", "Paper-trade to learn"], 80, step=1.0))),
))

# 11
T.append(topic(
    "pay-yourself-first", "Pay yourself first",
    ("🥇", "Save first,", "spend the rest", "g", "The <u>pay yourself first</u> rule", ["automate", "salary day", "habit"]),
    "Most people save whatever is left at the end of the month. Usually that's nothing. 🥇\n\n\"Pay yourself first\" flips the order: on salary day, a fixed amount moves automatically to savings or investments, and you live on the rest. You stop relying on willpower.\n\nStart with even 5–10% and increase it with every raise.",
    "#payyourselffirst #savingmoney #budgeting #moneyhabits #financialfreedom",
    S("🥇", "Most people save whatever is left at the end of the month. Usually, that's nothing.",
      B(0, 1, NUM(50000, 0, 60, "", label="left at month end", size=240, dur=1.6, color="r"), H("usually *nothing*", 420, 140, at=1.6))),
    S("🔄", "Pay yourself first flips the order. Save first, then spend what's left.",
      B(0, 1, VS(("usual", "^spend → save^", "nothing left", "a"), ("better", "*save → spend*", "always saves", "g"), 60, size=90))),
    S("🤖", "Set an automatic transfer on salary day, straight to savings or investments.",
      B(0, 1, FLOW([("💰", "salary in"), ("🤖", "auto-transfer"), ("🏦", "savings")], 60, step=.6), H("*automatic*", 520, 160, at=2.0))),
    S("💪", "You stop relying on willpower. The money is gone before you can be tempted, and you simply learn to live on the rest.",
      B(0, 1, EMO("🧠", 40, 200), H("no *willpower* needed", 330, 130, at=.4))),
    S("📈", "Start with even five or ten percent, and increase it with every raise.",
      B(0, 1, LAB("savings rate", 20), BARS([("Year 1", 10, "a"), ("Year 2", 15, "g"), ("Year 3", 20, "g")], 100, show=False),
        H("raise it with *every raise*", 470, 110, at=1.4))),
))

# 12
T.append(topic(
    "lifestyle-inflation", "Why a bigger salary doesn't make you richer",
    ("🎈", "Bigger salary,", "same savings?", "a", "Beware <u>lifestyle inflation</u>", ["raise", "upgrades", "save half"]),
    "Got a raise… and somehow still broke? 🎈\n\nThat's lifestyle inflation: spending rises with income — a bigger flat, a new phone, more food delivery — so savings never grow. A simple fix: when your income goes up, save at least half of the increase before upgrading anything.\n\nRich isn't what you earn. It's what you keep.",
    "#lifestyleinflation #moneymindset #savingmoney #personalfinance #financetips",
    S("🎈", "You got a raise. A year later, you're somehow still broke. Sound familiar?",
      B(0, 1, EMO("🎈", 60, 220), H("raise… still *broke*?", 400, 140, at=.6))),
    S("📈", "It's called lifestyle inflation. When income goes up, spending quietly goes up with it.",
      B(0, 1, LAB("over the years", 20), BARS([("Income", 90, "g"), ("Spending", 88, "r"), ("Savings", 5, "a")], 100, show=False),
        H("spending *follows* income", 470, 110, at=1.4))),
    S("📱", "A bigger flat, a new phone, more food delivery. Each upgrade feels small, but together they eat the raise.",
      B(0, 1, TILES([("🏢", "bigger flat"), ("📱", "new phone"), ("🛵", "delivery")], 60, step=.4), H("small upgrades *add up*", 440, 120, at=1.4))),
    S("✂️", "A simple rule: when your income goes up, save at least half of the increase before upgrading anything.",
      B(0, 1, VS(("save", "*50%*", "of the raise", "g"), ("enjoy", "^50%^", "of the raise", "a"), 60))),
    S("💡", "Being rich isn't about what you earn. It's about what you keep.",
      B(0, 1, H("not what you earn —|what you *keep*", 200, 140))),
))

# 13
T.append(topic(
    "how-to-start-freelancing", "How to start freelancing on the side",
    ("💻", "Your first", "freelance client", "g", "Start <u>freelancing</u> the smart way", ["one skill", "portfolio", "outreach"]),
    "Want to start freelancing on the side? 💻\n\nPick one skill people already pay for (design, video editing, writing, coding). Build 3 small portfolio samples — even self-made projects. Then reach out directly to people who need that skill, with a specific idea for them, instead of waiting on job boards.\n\nYour first client is the hardest. The second comes faster.",
    "#freelancing #sidehustle #freelancer #workfromhome #remotework",
    S("💻", "Want to earn on the side as a freelancer? Here's a simple way to land your first client.",
      B(0, 1, EMO("💻", 60, 220), H("your *first* client", 400, 140, at=.6))),
    S("🎯", "Pick one skill people already pay for. Design, video editing, writing or coding. Not five skills. One.",
      B(0, 1, TILES([("🎨", "design"), ("🎬", "video editing"), ("✍️", "writing"), ("💻", "coding")], 60, step=.4, size=210),
        H("pick *one*", 420, 160, at=1.8))),
    S("🗂️", "Build three small portfolio samples. They can be your own projects. Clients want proof, not promises.",
      B(0, 1, NUM(0, 3, 60, " samples", size=220, dur=.8), H("proof, *not promises*", 400, 130, at=1.0))),
    S("📩", "Then reach out directly to people who need your skill, with one specific idea for them.",
      B(0, 1, BUB("your DM", "Hi! I noticed your reels have no captions. I made a sample for your last one 👇", 60, typed=False),
        H("*specific* beats generic", 460, 120, at=1.2))),
    S("🔁", "The first client is the hardest. Do great work, ask for a testimonial, and the second comes faster.",
      B(0, 1, FLOW([("🤝", "client 1"), ("⭐", "testimonial"), ("🚀", "client 2")], 60, step=.6), H("it gets *easier*", 520, 140, at=2.0))),
))

# 14
T.append(topic(
    "how-to-price-freelance-work", "How to price your freelance work",
    ("🏷️", "Stop charging", "too little", "a", "How to <u>price</u> freelance work", ["hourly", "per project", "value"]),
    "Underpricing is the most common freelance mistake. 🏷️\n\nWork out a minimum hourly rate (what you need ÷ realistic billable hours — remember not every hour is billable). Then quote per project, based on the value to the client, not just your hours. Raise prices as your portfolio grows.\n\nCheap clients are often the hardest clients.",
    "#freelancing #pricing #freelancetips #sidehustle #smallbusiness",
    S("🏷️", "The most common freelance mistake isn't bad work. It's charging way too little.",
      B(0, 1, EMO("🏷️", 60, 220), H("charging *too little*", 400, 140, at=.6))),
    S("🧮", "First, find your minimum hourly rate. What you need to earn, divided by your realistic billable hours.",
      B(0, 1, TOKS(["target income", "÷", "billable hours"], 60, last="= min rate"), H("your *floor*", 380, 160, at=1.8))),
    S("⏱️", "Remember, not every hour is billable. Messages, revisions and finding clients all take time.",
      B(0, 1, LAB("a typical week", 20), BARS([("Client work", 60, "g"), ("Admin & emails", 25, "a"), ("Finding clients", 15, "r")], 100, show=False),
        H("not every hour *pays*", 520, 120, at=1.4))),
    S("📦", "Then quote per project, based on the value to the client, not just your hours.",
      B(0, 1, VS(("per hour", "^time^", "faster = less pay", "a"), ("per project", "*value*", "faster = better", "g"), 60, size=150))),
    S("📈", "Raise your prices as your portfolio grows. Cheap clients are often the hardest ones to work with.",
      B(0, 1, CHK(["Know your minimum", "Quote per project", "Raise prices yearly"], 80, step=1.0))),
))

# 15
T.append(topic(
    "selling-digital-products", "The truth about selling digital products",
    ("📦", "\"Passive income\"", "isn't passive at first", "a", "Selling <u>digital products</u>", ["templates", "audience", "effort"]),
    "\"Make it once, sell it forever.\" The truth about digital products. 📦\n\nTemplates, presets, e-books and courses can be sold many times without extra stock. But the hard part isn't making the product — it's getting people to see it. Most sellers who succeed build an audience or solve a very specific problem first.\n\nIt's passive later, not at the start.",
    "#digitalproducts #passiveincome #sidehustle #creatoreconomy #onlinebusiness",
    S("📦", "Make it once, sell it forever. That's the promise of digital products. Here's the truth.",
      B(0, 1, EMO("📦", 60, 220), H("sell it *forever*?", 400, 150, at=.6))),
    S("🧩", "Templates, presets, e-books and courses can be sold many times, with no stock and no shipping.",
      B(0, 1, TILES([("📋", "templates"), ("🎨", "presets"), ("📘", "e-books"), ("🎓", "courses")], 60, step=.4, size=210),
        H("no stock, *no shipping*", 420, 120, at=1.8))),
    S("👀", "But the hard part isn't making the product. It's getting people to see it.",
      B(0, 1, LAB("where the effort goes", 20), BARS([("Making it", 30, "g"), ("Getting it seen", 90, "r")], 100, show=False),
        H("*visibility* is the job", 420, 120, at=1.4))),
    S("🎯", "People who succeed usually build an audience first, or solve one very specific problem.",
      B(0, 1, VS(("generic", "~📘~", "\"productivity tips\"", "r"), ("specific", "*📋*", "\"invoice template for designers\"", "g"), 60, size=150))),
    S("⏳", "It can become passive later. At the start, it's a lot of work.",
      B(0, 1, H("passive *later*|not at the start", 200, 140))),
))

# 16
T.append(topic(
    "how-creators-make-money", "How creators actually make money",
    ("🎥", "Followers don't pay.", "These do.", "g", "How <u>creators</u> earn", ["brand deals", "affiliate", "products"]),
    "How do content creators actually make money? 🎥\n\nNot from followers directly. Common streams: brand sponsorships, affiliate links (a commission when someone buys), platform payouts, and selling their own products or services. Most full-time creators combine several, because each one alone is unpredictable.\n\nAudience trust is the real asset.",
    "#contentcreator #creatoreconomy #influencer #brandDeals #affiliatemarketing",
    S("🎥", "Followers don't pay creators. So where does the money actually come from?",
      B(0, 1, NUM(0, 100000, 60, "", label="followers", size=200, dur=1.2), STAMP("₹0 from this", 230, 300, at=1.4), H("so *who* pays?", 600, 130, at=1.8))),
    S("🤝", "Brand sponsorships. Companies pay to be featured in content, and the price usually depends on how engaged the audience is, not just follower count.",
      B(0, 1, EMO("🤝", 40, 200), H("*brand* deals", 330, 160, at=.4))),
    S("🔗", "Affiliate links. The creator earns a commission when someone buys through their link.",
      B(0, 1, FLOW([("🔗", "link"), ("🛒", "you buy"), ("💸", "commission")], 60, step=.6), H("*affiliate* income", 520, 140, at=2.0))),
    S("🛍️", "Platform payouts, plus selling their own products, courses or services.",
      B(0, 1, TILES([("📺", "platform pay"), ("🛍️", "own products"), ("🎓", "courses")], 60, step=.4), H("*own* products", 440, 150, at=1.4))),
    S("🧺", "Most full time creators combine several streams, because each one alone is unpredictable. Trust is the real asset.",
      B(0, 1, CHK(["Multiple streams", "Honest recommendations", "Disclose paid deals"], 80, step=1.0))),
))

# 17
T.append(topic(
    "task-scams-explained", "How 'like and earn' task scams work",
    ("🚨", "\"Like videos,", "earn money\"", "r", "How <u>task scams</u> trap you", ["small payouts", "deposits", "lost money"]),
    "\"Earn money by liking videos or rating hotels!\" 🚨\n\nThese task scams follow the same script: they pay you a few small amounts first to build trust, then move you to a \"premium\" task that needs you to deposit money — and that money never comes back. Indian cybercrime authorities have repeatedly warned about them.\n\nNo real job asks you to pay to earn. Report at cybercrime.gov.in or call 1930.",
    "#scamalert #cybersecurity #taskscam #onlinefraud #cybercrime",
    S("🚨", "Earn money just by liking videos or rating hotels? Here's how this scam works.",
      B(0, 1, BUB("unknown number", "Part-time job! Like 3 videos, earn 150 💰 Join our Telegram", 60, color="r", typed=False),
        H("too *easy*?", 460, 160, at=1.2))),
    S("💸", "First, they actually pay you small amounts. That builds trust.",
      B(0, 1, TOKS(["+150", "+300", "+450"], 60, step=.4), H("real money… *at first*", 340, 130, at=1.4))),
    S("🏦", "Then comes a premium task. To unlock bigger earnings, you must deposit money first.",
      B(0, 1, BUB("task group", "Deposit 5,000 to unlock VIP tasks and earn 8,000!", 60, color="r", typed=False), STAMP("trap", 380, 330, at=1.2))),
    S("🕳️", "Your balance shows big profits, but you can never withdraw. They ask for more fees, then disappear.",
      B(0, 1, FLOW([("🏦", "deposit"), ("📈", "fake balance"), ("🕳️", "gone")], 60, step=.6), H("you ~can't withdraw~", 520, 120, at=2.0))),
    S("🛡️", "No real job asks you to pay to earn. In India, report it at cybercrime dot gov dot in, or call nineteen thirty.",
      B(0, 1, CHK(["Never pay to earn", "Don't join task groups", "Report: 1930 / cybercrime.gov.in"], 80, step=1.0))),
))

# 18
T.append(topic(
    "get-rich-quick-red-flags", "5 red flags of a money scam",
    ("🚩", "\"Guaranteed returns\"", "is a red flag", "r", "Spot a <u>money scam</u>", ["guarantees", "urgency", "secrecy"]),
    "Spot a money scam before it spots you. 🚩\n\nRed flags: guaranteed high returns, pressure to decide fast, rewards for bringing in friends, unregistered platforms, and asking you to keep it secret. Real investments carry risk and are regulated.\n\nIf it sounds too good to be true, walk away.",
    "#scamalert #investmentfraud #ponzischeme #financialliteracy #moneytips",
    S("🚩", "Money scams all sound different, but they share the same red flags. Here are five.",
      B(0, 1, NUM(0, 5, 60, "", label="red flags", size=280, dur=.8, color="r"), H("spot them *fast*", 420, 140, at=1.0))),
    S("1️⃣", "One, guaranteed high returns. Real investments carry risk. Nobody can guarantee big profits.",
      B(0, 1, BUB("ad", "Guaranteed 5% returns every month! 💯", 60, color="r", typed=False), STAMP("red flag", 330, 330, at=1.0))),
    S("⏰", "Two, pressure to decide fast, before you can check anything. Three, rewards for bringing in friends, because new money pays the old.",
      B(0, 1, TILES([("⏰", "act now!"), ("👥", "refer & earn")], 60, step=.5, size=250), H("urgency + *recruiting*", 420, 120, at=1.4))),
    S("🏛️", "Four, platforms that aren't registered with the regulator. Five, being asked to keep it secret.",
      B(0, 1, TILES([("🏛️", "unregistered"), ("🤫", "keep it secret")], 60, step=.5, size=250), H("check *registration*", 420, 130, at=1.4))),
    S("🚶", "If it sounds too good to be true, it usually is. Walk away.",
      B(0, 1, CHK(["No guarantees exist", "Check the regulator", "Take your time"], 80, step=1.0))),
))

# 19
T.append(topic(
    "term-insurance-vs-investment-plans", "Term insurance vs 'insurance + investment' plans",
    ("🛡️", "Insurance and investing:", "keep them separate", "g", "<u>Term</u> vs mixed plans", ["pure cover", "low cost", "invest apart"]),
    "Insurance and investing are two different jobs. 🛡️\n\nTerm insurance is pure protection: your family gets a large payout if you die during the term, and premiums are usually low for the cover. Plans that mix insurance with investment often give smaller cover and lower returns, because one product is trying to do both.\n\nMany planners suggest: buy term for protection, invest separately for growth. Compare carefully before buying.",
    "#terminsurance #lifeinsurance #personalfinance #financialplanning #investing",
    S("🛡️", "Insurance and investing are two different jobs. Mixing them often means doing both badly.",
      B(0, 1, VS(("protection", "*🛡️*", "insurance", "g"), ("growth", "*🌱*", "investing", "g"), 60))),
    S("☂️", "Term insurance is pure protection. If you die during the term, your family gets a large payout.",
      B(0, 1, EMO("☂️", 40, 200), H("pure *protection*", 330, 150, at=.4))),
    S("💰", "Because there's no investment part, the premium is usually low for the amount of cover.",
      B(0, 1, LAB("cover per rupee of premium", 20), BARS([("Term plan", 95, "g"), ("Mixed plan", 25, "a")], 100, show=False),
        H("big cover, *small premium*", 470, 110, at=1.4))),
    S("🧩", "Plans that mix insurance with investing often give smaller cover and lower returns, because one product tries to do both.",
      B(0, 1, EMO("🧩", 40, 200), H("one product,|^two jobs^", 330, 150, at=.4))),
    S("✅", "Many planners suggest: buy term for protection, invest separately for growth. Compare carefully before you buy.",
      B(0, 1, CHK(["Term plan for protection", "Invest separately", "Read the policy terms"], 80, step=1.0))),
))

# 20
T.append(topic(
    "side-income-and-taxes", "Your side income and taxes",
    ("🧾", "Side income", "is still income", "a", "Don't forget <u>taxes</u>", ["records", "declare", "set aside"]),
    "Started earning on the side? Don't forget taxes. 🧾\n\nIn most countries, freelance, creator and other side income counts as taxable income and needs to be declared. Keep invoices and expense records, and set aside a part of every payment for tax so it's not a shock later.\n\nRules differ by country — a tax professional can help you set it up right.",
    "#sidehustle #taxes #freelancing #incometax #personalfinance",
    S("🧾", "Started earning on the side? Here's the part nobody mentions. Taxes.",
      B(0, 1, EMO("🧾", 60, 220), H("the part *nobody* mentions", 400, 120, at=.6))),
    S("💼", "In most countries, freelance, creator and side hustle income counts as taxable income, and needs to be declared.",
      B(0, 1, TILES([("💻", "freelance"), ("🎥", "creator"), ("🛍️", "selling")], 60, step=.4), H("it's all *income*", 440, 150, at=1.4))),
    S("🗂️", "Keep records. Every invoice, every payment, and business expenses like software or equipment.",
      B(0, 1, CHK(["Invoices", "Payments received", "Business expenses"], 80, step=.8), H("keep *records*", 620, 140, at=2.6))),
    S("🏦", "Set aside a part of every payment for tax, in a separate account, so it's not a shock later.",
      B(0, 1, FLOW([("💸", "payment"), ("🏦", "tax pot"), ("😌", "no shock")], 60, step=.6), H("set it *aside*", 520, 150, at=2.0))),
    S("👩‍💼", "Rules differ by country. A tax professional can help you set it up right from day one.",
      B(0, 1, EMO("👩‍💼", 60, 200), H("ask a *pro*", 360, 160, at=.4))),
))

# 21
T.append(topic(
    "best-investment-is-skills", "The investment with the best return",
    ("🧠", "The best investment", "isn't a stock", "g", "Invest in <u>skills</u> first", ["income", "skills", "compounding"]),
    "Early in your career, the best \"investment\" often isn't a stock. 🧠\n\nWhen your savings are small, a 10% return is a small number. But a new skill that raises your income can change how much you save every single month — and skills compound too. Learn, then invest the extra.\n\nSkills first, then let money work.",
    "#careergrowth #upskilling #personalfinance #moneymindset #learning",
    S("🧠", "Early in your career, the investment with the best return often isn't a stock.",
      B(0, 1, EMO("🧠", 60, 220), H("not a *stock*", 400, 150, at=.6))),
    S("🔢", "If you have fifty thousand saved, a ten percent return is five thousand in a year. Helpful, but small.",
      B(0, 1, NUM(0, 5000, 60, "", label="10% of 50,000 in a year", size=220, dur=1.2, color="a"), H("helpful, but *small*", 420, 130, at=1.4))),
    S("📚", "A new skill that raises your income can add that much every single month.",
      B(0, 1, VS(("10% return", "^5,000^", "per year", "a"), ("skill raise", "*5,000*", "per month", "g"), 60, size=150))),
    S("🔁", "And skills compound too. Each one makes the next easier, and your earning power grows.",
      B(0, 1, FLOW([("📚", "learn"), ("💼", "earn more"), ("📈", "invest more")], 60, step=.6), H("skills *compound*", 520, 140, at=2.0))),
    S("✅", "So, skills first. Then invest the extra, and let the money work for you.",
      B(0, 1, CHK(["Learn a paid skill", "Raise your income", "Invest the difference"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
