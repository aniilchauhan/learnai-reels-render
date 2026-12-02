"""Learn AI Daily — Money Basics, Part 2: 21 hand-written reels, finance-blue theme.

Personal-finance concepts for young Indians. General education only — not financial advice; rules and rates change.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="finance-blue", header="LEARN AI DAILY · MONEY BASICS", end_tag="MONEY, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one money lesson every day.")
CTA_TAGS = "#learnai #personalfinance #moneytips"
NOTE = "\n\nGeneral information, not financial advice. Rules and rates change — check official sources or a SEBI-registered adviser."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "health-insurance-basics", "Health insurance: the 4 terms you must understand",
    ("🏥", "Health insurance", "in 4 terms", "g", "<u>Health insurance</u> basics", ["sum insured", "waiting period", "co-pay"]),
    "One hospital stay can wipe out years of savings. Health insurance helps — if you understand it. 🏥\n\nFour terms to know: Sum insured (the maximum the policy pays in a year), Waiting period (time before some illnesses or pre-existing conditions are covered), Co-pay (the share of the bill you pay yourself) and Room rent limits (which can reduce your whole claim). Read the policy wording, not just the brochure. Your employer's cover usually ends when you leave the job.",
    "#healthinsurance #insurance #india #finance #moneytips",
    S("🏥", "One hospital stay can wipe out years of savings. Health insurance protects you, if you understand four terms.",
      B(0, 1, EMO("🏥", 60, 220), H("*4* key terms", 400, 160, at=.6))),
    S("💰", "Sum insured. The maximum the policy will pay in a year.",
      B(0, 1, H("1. *Sum insured*", 60, 160), LAB("the yearly maximum", 300, at=.6))),
    S("⏳", "Waiting period. Time before some illnesses, or pre existing conditions, are covered.",
      B(0, 1, H("2. *Waiting period*", 60, 150), LAB("not covered from day one", 300, at=.6))),
    S("🧾", "Co pay, the share you pay yourself. And room rent limits, which can reduce your whole claim.",
      B(0, 1, VS(("3. co-pay", "*you pay %*", "", "g"), ("4. room limit", "^cuts claim^", "", "a"), 60, size=125))),
    S("✅", "Read the policy wording, not just the brochure. And remember, employer cover usually ends when you leave the job.",
      B(0, 1, CHK(["Know your sum insured", "Check waiting periods", "Watch co-pay & room limits"], 80, step=1.0))),
))

# 2
T.append(topic(
    "epf-explained", "Your EPF: the savings hidden in your salary slip",
    ("💼", "The hidden savings", "in your salary", "g", "<u>EPF</u> explained", ["12% + 12%", "long-term", "UAN"]),
    "If you're a salaried employee in India, part of your pay likely goes to EPF — the Employees' Provident Fund. 💼\n\nTypically, 12% of your basic pay (plus DA) is deducted, and your employer also contributes (part of it goes to the EPF account and part to the pension scheme, EPS). It earns interest declared by EPFO each year. Your UAN (Universal Account Number) stays with you across jobs — transfer your account when you switch. Check your passbook on the EPFO portal.",
    "#epf #pf #salary #india #moneytips",
    S("💼", "Look at your salary slip. There's a deduction called PF. That's not lost money. It's your savings.",
      B(0, 1, EMO("💼", 60, 220), H("PF = *your* savings", 400, 150, at=.6))),
    S("➗", "Typically, twelve percent of your basic pay goes to EPF. And your employer contributes too.",
      B(0, 1, VS(("you", "*12%*", "of basic", "g"), ("employer", "*12%*", "EPF + pension", "g"), 60, size=170))),
    S("📈", "It earns interest, declared by EPFO each year. Built for the long term.",
      B(0, 1, EMO("📈", 40, 200), H("long-term *growth*", 330, 150, at=.4))),
    S("🔢", "Your UAN stays with you across jobs. Transfer your account when you switch.",
      B(0, 1, FLOW([("🏢", "job 1"), ("🔢", "same UAN"), ("🏢", "job 2")], 60, step=.6), H("*transfer* it", 520, 160, at=2.0))),
    S("✅", "Check your passbook on the official EPFO portal.",
      B(0, 1, CHK(["12% + employer share", "UAN for life", "Check your passbook"], 80, step=1.0))),
))

# 3
T.append(topic(
    "ppf-explained", "PPF: a government-backed savings scheme explained",
    ("🏛️", "PPF in", "30 seconds", "g", "<u>PPF</u> explained", ["15 years", "govt-backed", "tax benefits"]),
    "The Public Provident Fund (PPF) is a long-term savings scheme backed by the Government of India. 🏛️\n\nIt has a 15-year lock-in (extendable in 5-year blocks), with partial withdrawals allowed after a few years. You can invest from ₹500 to ₹1.5 lakh per year. The interest rate is set by the government every quarter. Under the old tax regime, contributions can qualify for deductions, and interest and maturity are tax-free. It suits steady, long-term goals.",
    "#ppf #savings #india #tax #moneytips",
    S("🏛️", "Looking for a safe, long term savings option in India? Many people use PPF.",
      B(0, 1, EMO("🏛️", 60, 220), H("*PPF* explained", 400, 160, at=.6))),
    S("🛡️", "PPF means Public Provident Fund. It's backed by the Government of India.",
      B(0, 1, H("*Govt-backed*", 60, 200), LAB("public provident fund", 320, at=.6))),
    S("🔒", "It has a fifteen year lock in, extendable in five year blocks. Partial withdrawals are allowed after a few years.",
      B(0, 1, NUM(0, 15, 60, " years", label="lock-in period", size=240, dur=1.0))),
    S("💰", "You can invest from five hundred rupees, to one and a half lakh, per year. The rate is set every quarter.",
      B(0, 1, VS(("minimum", "*₹500*", "per year", "g"), ("maximum", "*₹1.5 lakh*", "per year", "g"), 60, size=130))),
    S("✅", "Under the old tax regime, contributions can get deductions. And interest is tax free. Good for steady long term goals.",
      B(0, 1, CHK(["15-year lock-in", "Govt-set rate", "Tax benefits"], 80, step=1.0))),
))

# 4
T.append(topic(
    "no-cost-emi-truth", "Is 'No Cost EMI' really free?",
    ("💳", "\"No Cost EMI\"", "— really free?", "a", "The <u>No Cost EMI</u> catch", ["discount = interest", "processing fee", "GST"]),
    "\"No Cost EMI\" sounds like free money — but read the fine print. 💳\n\nUsually the seller gives a discount equal to the interest, and the bank still charges interest — so it can work out close to the original price. But there may be a processing fee, GST on the interest, and you might lose a cash discount you'd get by paying upfront. Missing an EMI brings penalties and hurts your credit score. Compare the total you'll pay.",
    "#emi #creditcard #shopping #moneytips #india",
    S("💳", "No cost EMI. Buy that phone now, pay later, no extra cost. But is it really free?",
      B(0, 1, EMO("💳", 60, 220), H("really *free*?", 400, 170, at=.6))),
    S("🔄", "Usually, the seller gives a discount equal to the interest. And the bank still charges interest.",
      B(0, 1, VS(("seller", "*discount*", "", "g"), ("bank", "^interest^", "", "a"), 60, size=150))),
    S("🧾", "But there may be a processing fee, and GST on the interest.",
      B(0, 1, TILES([("🧾", "processing fee"), ("💸", "GST on interest"), ("🏷️", "lost cash discount")], 60, step=.4), H("hidden *costs*", 440, 150, at=1.4))),
    S("⚠️", "And missing an EMI means penalties, and a hit to your credit score.",
      B(0, 1, EMO("⚠️", 40, 200), H("missed EMI = *penalty*", 330, 130, at=.4))),
    S("✅", "Compare the total amount you'll pay. Not just the monthly EMI.",
      B(0, 1, CHK(["Check processing fee", "Count GST", "Compare total cost"], 80, step=1.0))),
))

# 5
T.append(topic(
    "buy-now-pay-later-risks", "The hidden risk of 'Buy Now, Pay Later'",
    ("🛒", "Buy now,", "pay later?", "a", "<u>BNPL</u> risks", ["easy spending", "late fees", "credit score"]),
    "Buy Now, Pay Later (BNPL) makes shopping feel effortless. 🛒\n\nThat's the risk: small amounts across many apps add up quickly, and it's easy to lose track. BNPL is a form of credit — late payments can bring fees and may be reported to credit bureaus, affecting your credit score. If you use it, track every due date in one place, set reminders, and only buy what you could afford to pay right now.",
    "#bnpl #shopping #creditscore #moneytips #india",
    S("🛒", "Buy now, pay later makes shopping feel effortless. That's exactly the risk.",
      B(0, 1, EMO("🛒", 60, 220), H("*too* easy", 400, 170, at=.6))),
    S("➕", "Small amounts, across many apps, add up quickly. And it's easy to lose track.",
      B(0, 1, TOKS(["₹499", "₹1,299", "₹799", "₹2,499", "₹999"], 60, step=.3), H("it *adds up*", 360, 160, at=1.8))),
    S("💳", "BNPL is a form of credit. Late payments can bring fees, and may hurt your credit score.",
      B(0, 1, VS(("feels like", "*shopping*", "", "g"), ("actually is", "^credit^", "", "a"), 60, size=150))),
    S("📅", "If you use it, track every due date in one place, and set reminders.",
      B(0, 1, EMO("📅", 40, 200), H("*track* due dates", 330, 150, at=.4))),
    S("✅", "And only buy what you could afford to pay for right now.",
      B(0, 1, CHK(["It's credit", "Track due dates", "Afford it today"], 80, step=1.0))),
))

# 6
T.append(topic(
    "sinking-funds", "Sinking funds: never be surprised by a big expense",
    ("🪣", "Big expenses", "without stress", "g", "<u>Sinking funds</u>", ["known costs", "save monthly", "no debt"]),
    "Diwali shopping, insurance premiums, a new phone, a wedding gift — big expenses rarely come as a surprise. 🪣\n\nA sinking fund means saving a small amount every month for a known future expense. Example: ₹24,000 for Diwali in 12 months = ₹2,000 a month. Keep each fund in a separate account, pocket or labelled savings. When the expense arrives, the money's ready — no credit card debt.",
    "#savings #budgeting #moneytips #india #diwali",
    S("🪣", "Diwali, insurance premiums, a new phone. Big expenses aren't really surprises. So plan for them.",
      B(0, 1, TILES([("🪔", "festivals"), ("🛡️", "premiums"), ("📱", "new phone")], 60, step=.4), H("*known* expenses", 440, 150, at=1.4))),
    S("📅", "A sinking fund means saving a small amount every month, for a known future expense.",
      B(0, 1, EMO("📅", 40, 200), H("save a *little* monthly", 330, 130, at=.4))),
    S("🧮", "Example: twenty four thousand for Diwali in twelve months. That's two thousand a month.",
      B(0, 1, TOKS(["₹24,000", "÷", "12 months", "="], 60, step=.4), H("*₹2,000* / month", 380, 160, at=1.8))),
    S("🗂️", "Keep each fund separate. A different account, or a labelled savings pocket.",
      B(0, 1, VS(("Diwali fund", "*₹2,000*", "per month", "g"), ("phone fund", "*₹1,500*", "per month", "g"), 60, size=140))),
    S("✅", "When the expense arrives, the money's ready. No credit card debt.",
      B(0, 1, CHK(["List known expenses", "Divide by months", "Keep funds separate"], 80, step=1.0))),
))

# 7
T.append(topic(
    "calculate-your-net-worth", "The one number that shows your financial health",
    ("📊", "Your real", "money number", "g", "<u>Net worth</u> explained", ["assets", "minus debts", "track yearly"]),
    "Salary shows what you earn. Net worth shows what you actually have. 📊\n\nNet worth = everything you own (savings, investments, EPF, gold, property) minus everything you owe (loans, credit card dues). It can be negative early in your career, especially with an education loan — that's normal. What matters is the direction: track it every 6–12 months and aim for it to grow.",
    "#networth #personalfinance #moneytips #india #wealth",
    S("📊", "Salary shows what you earn. Net worth shows what you actually have.",
      B(0, 1, VS(("salary", "*earn*", "", "g"), ("net worth", "*have*", "", "g"), 60, size=170))),
    S("➕", "Add up everything you own. Savings, investments, EPF, gold, property.",
      B(0, 1, TILES([("🏦", "savings"), ("📈", "investments"), ("🪙", "gold")], 60, step=.4), H("what you *own*", 440, 150, at=1.4))),
    S("➖", "Then subtract everything you owe. Loans, and credit card dues.",
      B(0, 1, TOKS(["own", "−", "owe", "="], 60, step=.4), H("*net worth*", 360, 180, at=1.6))),
    S("📉", "It can be negative early on, especially with an education loan. That's normal.",
      B(0, 1, EMO("📉", 40, 200), H("negative is *okay* early", 330, 130, at=.4))),
    S("📈", "What matters is the direction. Track it every six to twelve months, and aim for growth.",
      B(0, 1, CHK(["Own − owe", "Track every 6–12 months", "Watch the direction"], 80, step=1.0))),
))

# 8
T.append(topic(
    "asset-allocation-basics", "Asset allocation: don't put all your money in one place",
    ("🥧", "How to split", "your money", "g", "<u>Asset allocation</u>", ["equity", "debt", "gold & cash"]),
    "Asset allocation means deciding how to split your money across different types of investments. 🥧\n\nCommon buckets: equity (shares, equity mutual funds — higher growth, higher ups and downs), debt (FDs, PPF, debt funds — steadier, lower returns), gold, and cash for emergencies. The right mix depends on your goals, timeline and comfort with risk. Review it once a year and rebalance if it drifts a lot.",
    "#assetallocation #investing #mutualfunds #moneytips #india",
    S("🥧", "Should all your money go into stocks? Or all into FDs? Usually, neither. That's asset allocation.",
      B(0, 1, EMO("🥧", 60, 220), H("split your *money*", 400, 150, at=.6))),
    S("📈", "Equity, like shares and equity mutual funds. Higher growth potential, but bigger ups and downs.",
      B(0, 1, WAVE(120, "ups and downs", amp=70), H("*equity*", 440, 180, at=1.0))),
    S("🏦", "Debt, like FDs, PPF, or debt funds. Steadier, with lower returns.",
      B(0, 1, VS(("equity", "*growth*", "more risk", "g"), ("debt", "*stability*", "less risk", "g"), 60, size=140))),
    S("🪙", "Plus gold, and cash for emergencies.",
      B(0, 1, TILES([("📈", "equity"), ("🏦", "debt"), ("🪙", "gold & cash")], 60, step=.4), H("the *buckets*", 440, 160, at=1.4))),
    S("✅", "The right mix depends on your goals, timeline, and comfort with risk. Review it yearly.",
      B(0, 1, CHK(["Spread across buckets", "Match your goals", "Review yearly"], 80, step=1.0))),
))

# 9
T.append(topic(
    "mutual-fund-expense-ratio", "The small fee that eats your returns",
    ("📉", "A tiny %", "that costs lakhs", "a", "The <u>expense ratio</u>", ["yearly fee", "compounds", "compare"]),
    "Every mutual fund charges a yearly fee called the expense ratio. 📉\n\nIt's taken from the fund's value, so you never see a bill — but it reduces your returns every year. A difference of 1% a year may look tiny, but over 20 years of compounding it can add up to a large amount. Compare expense ratios of similar funds, along with their track record and risk, on the fund house or AMFI websites.",
    "#mutualfunds #investing #sip #moneytips #india",
    S("📉", "Your mutual fund charges a fee every year. You never see a bill, but it eats into your returns.",
      B(0, 1, EMO("📉", 60, 220), H("an *invisible* fee", 400, 150, at=.6))),
    S("💸", "It's called the expense ratio. A percentage taken from the fund's value, each year.",
      B(0, 1, H("*expense ratio*", 60, 180), LAB("a yearly % fee", 300, at=.6))),
    S("⏳", "One percent a year looks tiny. But over twenty years of compounding, it can add up to a large amount.",
      B(0, 1, BARS([("Lower fee fund", 100, "g"), ("1% higher fee", 82, "a")], 60, show=False), H("after *20 years*", 460, 140, at=1.0))),
    S("🔍", "Compare expense ratios of similar funds. Along with track record, and risk.",
      B(0, 1, VS(("fund A", "*0.5%*", "", "g"), ("fund B", "^1.5%^", "", "a"), 60, size=170))),
    S("✅", "You can check them on fund house websites, or AMFI.",
      B(0, 1, CHK(["Know the fee", "Fees compound too", "Compare similar funds"], 80, step=1.0))),
))

# 10
T.append(topic(
    "direct-vs-regular-mutual-funds", "Direct vs regular mutual funds",
    ("🔀", "Same fund,", "different cost", "g", "<u>Direct</u> vs <u>regular</u> plans", ["commission", "lower fee", "advice"]),
    "Most mutual funds have two versions of the same scheme: Direct and Regular. 🔀\n\nRegular plans include a commission paid to the distributor, so they have a higher expense ratio. Direct plans have no distributor commission, so the fee is lower and returns slightly higher over time. If you need guidance, a regular plan through a good distributor — or paying a SEBI-registered adviser — can still make sense. Know which one you're buying.",
    "#mutualfunds #directplan #investing #sip #india",
    S("🔀", "The same mutual fund can come in two versions. Direct, and regular. And they cost differently.",
      B(0, 1, VS(("direct plan", "*lower fee*", "", "g"), ("regular plan", "^higher fee^", "", "a"), 60, size=130))),
    S("🤝", "Regular plans include a commission paid to the distributor who sold it.",
      B(0, 1, FLOW([("👤", "you"), ("🤝", "distributor"), ("🏦", "fund")], 60, step=.6), H("*commission* inside", 520, 140, at=2.0))),
    S("💡", "Direct plans have no distributor commission. So the fee is lower, and returns slightly higher over time.",
      B(0, 1, EMO("💡", 40, 200), H("lower *cost*", 330, 160, at=.4))),
    S("🧭", "If you need guidance, a good distributor, or a SEBI registered adviser, can still be worth it.",
      B(0, 1, TILES([("🧭", "need guidance?"), ("📜", "SEBI-registered"), ("📊", "know the cost")], 60, step=.4))),
    S("✅", "Just know which version you're buying.",
      B(0, 1, CHK(["Same fund, 2 versions", "Regular has commission", "Know what you buy"], 80, step=1.0))),
))

# 11
T.append(topic(
    "add-a-nominee", "Add a nominee to every account, today",
    ("📝", "One form that", "saves your family stress", "g", "Why <u>nominees</u> matter", ["bank", "investments", "insurance"]),
    "Adding a nominee is one of the simplest and most important money tasks. 📝\n\nIf something happens to you, a nominee makes it much easier for your family to access your bank accounts, FDs, mutual funds, demat account, EPF and insurance. Without one, the process can take months of paperwork. Check each account today, and tell your family where your important documents are.",
    "#nominee #familyfinance #insurance #moneytips #india",
    S("📝", "One small form can save your family months of stress. Add a nominee.",
      B(0, 1, EMO("📝", 60, 220), H("add a *nominee*", 400, 160, at=.6))),
    S("👨‍👩‍👧", "If something happens to you, a nominee makes it much easier for your family to access your money.",
      B(0, 1, VS(("with nominee", "*smoother*", "", "g"), ("without", "^months^", "of paperwork", "a"), 60, size=130))),
    S("🏦", "Check your bank accounts, FDs, mutual funds, demat account, EPF, and insurance.",
      B(0, 1, TILES([("🏦", "bank & FDs"), ("📈", "funds & demat"), ("🛡️", "EPF & insurance")], 60, step=.4), H("check *every* one", 440, 150, at=1.4))),
    S("📱", "Most can be updated online, in a few minutes.",
      B(0, 1, EMO("📱", 40, 200), H("*minutes* online", 330, 160, at=.4))),
    S("✅", "And tell your family where your important documents are kept.",
      B(0, 1, CHK(["Add nominees everywhere", "Update after life changes", "Share where documents are"], 80, step=1.0))),
))

# 12
T.append(topic(
    "debt-avalanche-vs-snowball", "Two ways to pay off multiple loans",
    ("⛰️", "Many debts?", "Pick a method", "g", "<u>Avalanche</u> vs <u>snowball</u>", ["highest rate", "smallest debt", "keep going"]),
    "Juggling several debts? Two popular methods help. ⛰️\n\nPay the minimum on all of them, then put every extra rupee toward one debt: Avalanche = target the highest interest rate first (usually saves the most money). Snowball = target the smallest balance first (quick wins keep you motivated). When one is cleared, roll that payment into the next. Credit cards usually have the highest rates — tackle those early.",
    "#debtfree #creditcard #loans #moneytips #india",
    S("⛰️", "Credit card, personal loan, BNPL. Many debts at once? Here are two ways to clear them.",
      B(0, 1, EMO("⛰️", 60, 220), H("*two* methods", 400, 160, at=.6))),
    S("💳", "First, pay the minimum on all of them. Then put every extra rupee toward one debt.",
      B(0, 1, EMO("💳", 40, 200), H("focus on *one*", 330, 160, at=.4))),
    S("🏔️", "Avalanche: target the highest interest rate first. Usually saves the most money.",
      B(0, 1, VS(("avalanche", "*highest rate*", "saves most", "g"), ("snowball", "*smallest debt*", "quick wins", "g"), 60, size=120))),
    S("⛄", "Snowball: target the smallest balance first. Quick wins keep you motivated.",
      B(0, 1, FLOW([("✅", "clear one"), ("➕", "roll payment"), ("🎯", "next debt")], 60, step=.6), H("*roll* it over", 520, 160, at=2.0))),
    S("✅", "Credit cards usually have the highest rates. Tackle those early.",
      B(0, 1, CHK(["Pay all minimums", "Pick a method", "Roll payments forward"], 80, step=1.0))),
))

# 13
T.append(topic(
    "ctc-vs-in-hand-salary", "Why your in-hand salary is less than your CTC",
    ("💼", "₹12 LPA, but", "in-hand is less?", "a", "<u>CTC</u> vs <u>in-hand</u>", ["PF", "tax", "variable pay"]),
    "Got a ₹12 LPA offer, but the monthly credit is much less than ₹1 lakh? 💼\n\nCTC (Cost to Company) is everything the company spends on you: basic pay, allowances, employer PF, gratuity, insurance and variable/bonus pay. In-hand salary is what reaches your bank after deductions like your PF, professional tax and income tax (TDS), and excludes variable pay until it's paid. Ask HR for a monthly breakup before accepting an offer.",
    "#salary #ctc #jobs #india #moneytips",
    S("💼", "Your offer says twelve lakh per annum. But your monthly salary is way less than one lakh. Why?",
      B(0, 1, VS(("CTC", "*₹12 LPA*", "on paper", "g"), ("in-hand", "^less^", "in your bank", "a"), 60, size=140))),
    S("📦", "CTC is everything the company spends on you. Including things you don't get monthly.",
      B(0, 1, TILES([("🏦", "employer PF"), ("🎁", "gratuity"), ("🎯", "variable pay")], 60, step=.4), H("inside your *CTC*", 440, 150, at=1.4))),
    S("➖", "Then deductions. Your PF, professional tax, and income tax.",
      B(0, 1, TERM(["Gross monthly     ₹90,000", "– PF               ₹3,600", "– Tax + PT        ₹6,500", "In-hand          ~₹79,900"], 60, title="illustrative"), H("*deductions*", 460, 160, at=2.0))),
    S("🎯", "And variable pay only comes if and when it's paid.",
      B(0, 1, EMO("🎯", 40, 200), H("variable = *later*", 330, 150, at=.4))),
    S("✅", "Ask HR for a monthly breakup, before accepting an offer.",
      B(0, 1, CHK(["CTC ≠ in-hand", "Know your deductions", "Ask for a breakup"], 80, step=1.0))),
))

# 14
T.append(topic(
    "check-sebi-registration", "Check if that 'stock tips' guru is SEBI-registered",
    ("📜", "Stock tips guru?", "Check this first", "r", "Verify <u>SEBI registration</u>", ["RA / IA", "SEBI website", "guaranteed = red flag"]),
    "Telegram channels and social media are full of people selling stock tips and \"guaranteed\" returns. 📜\n\nIn India, people who give paid investment advice or research recommendations generally need to be registered with SEBI as an Investment Adviser (IA) or Research Analyst (RA). You can check registrations on SEBI's website. Red flags: guaranteed returns, pressure to pay fast, \"insider\" tips, and asking you to transfer money to personal accounts.",
    "#sebi #stockmarket #scamalert #investing #india",
    S("📜", "Someone on Telegram promises guaranteed stock market profits. Pay for premium tips. Stop and check this first.",
      B(0, 1, BUB("Telegram", "🔥 100% sure-shot calls! Join premium ₹9,999", 60, color="r"), STAMP("red flag", 560, 330, at=1.4))),
    S("🏛️", "In India, people giving paid investment advice or research generally need to be registered with SEBI.",
      B(0, 1, VS(("advice", "*IA*", "investment adviser", "g"), ("research", "*RA*", "research analyst", "g"), 60, size=170))),
    S("🔍", "You can check registrations on SEBI's official website.",
      B(0, 1, EMO("🔍", 40, 200), H("check on *SEBI's site*", 330, 140, at=.4))),
    S("🚩", "Red flags: guaranteed returns, pressure to pay fast, insider tips, and personal account payments.",
      B(0, 1, TILES([("💯", "'guaranteed'"), ("⏰", "pay fast"), ("🤫", "'insider tips'")], 60, step=.4), H("*red* flags", 440, 160, at=1.4))),
    S("✅", "No genuine investment can guarantee returns.",
      B(0, 1, CHK(["Check SEBI registration", "Avoid 'guaranteed' returns", "Never pay personal accounts"], 80, step=1.0))),
))

# 15
T.append(topic(
    "24-hour-rule-impulse-buying", "The 24-hour rule that stops impulse buying",
    ("⏰", "Wait 24 hours", "before buying", "g", "The <u>24-hour rule</u>", ["add to cart", "wait", "still want it?"]),
    "Sale notifications are designed to make you buy now. ⏰\n\nTry the 24-hour rule: for any non-essential purchase above an amount you choose (say ₹2,000), add it to your cart or wishlist and wait a day. Often the urge fades. If you still want it tomorrow, and it fits your budget, buy it guilt-free. For bigger purchases, some people use a 7-day or 30-day rule.",
    "#impulsebuying #savings #budgeting #moneytips #sale",
    S("⏰", "Flash sale. Only two hours left. Buy now. That urgency is designed to make you spend.",
      B(0, 1, BUB("app", "⚡ 70% OFF ends in 01:59:43!", 60, color="r"), H("*designed* urgency", 420, 150, at=1.0))),
    S("🛒", "Try the twenty four hour rule. Add it to your cart, and wait a day.",
      B(0, 1, FLOW([("🛒", "add to cart"), ("⏳", "wait 24h"), ("🤔", "still want it?")], 60, step=.6), H("just *wait*", 520, 170, at=2.0))),
    S("💭", "Often, the urge simply fades.",
      B(0, 1, EMO("💭", 40, 200), H("the urge *fades*", 330, 150, at=.4))),
    S("✅", "If you still want it tomorrow, and it fits your budget, buy it guilt free.",
      B(0, 1, VS(("urge gone", "*saved*", "", "g"), ("still want it", "*buy guilt-free*", "", "g"), 60, size=120))),
    S("📅", "For bigger purchases, try a seven day, or thirty day rule.",
      B(0, 1, CHK(["Set an amount", "Wait 24 hours", "Bigger buy, longer wait"], 80, step=1.0))),
))

# 16
T.append(topic(
    "diversification-explained", "Diversification: why not to bet everything on one stock",
    ("🧺", "Don't put all eggs", "in one basket", "g", "<u>Diversification</u>", ["spread risk", "many companies", "not zero risk"]),
    "Putting all your money into one stock is like betting everything on one horse. 🧺\n\nDiversification spreads money across many companies, sectors and asset types, so one bad event doesn't sink everything. Mutual funds and index funds diversify automatically by holding many stocks. Diversification reduces risk — it doesn't eliminate it, especially in market-wide falls.",
    "#diversification #investing #stockmarket #mutualfunds #india",
    S("🧺", "Putting all your money into one stock is like betting everything on one horse.",
      B(0, 1, EMO("🧺", 60, 220), H("*one* basket?", 400, 160, at=.6))),
    S("📉", "If that one company has a bad year, your whole investment takes the hit.",
      B(0, 1, VS(("1 stock", "^all at risk^", "", "a"), ("many stocks", "*spread out*", "", "g"), 60, size=140))),
    S("🌐", "Diversification spreads money across many companies, sectors, and asset types.",
      B(0, 1, TILES([("🏢", "companies"), ("🏭", "sectors"), ("🪙", "asset types")], 60, step=.4), H("*spread* it out", 440, 150, at=1.4))),
    S("📦", "Mutual funds and index funds do this automatically, by holding many stocks.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("many stocks, *one* fund", 420, 130, at=1.0))),
    S("⚠️", "It reduces risk. But it doesn't eliminate it, especially when the whole market falls.",
      B(0, 1, CHK(["Don't bet on one", "Spread across many", "Risk reduced, not zero"], 80, step=1.0))),
))

# 17
T.append(topic(
    "gold-investment-options", "Ways to own gold, beyond jewellery",
    ("🪙", "Buying gold?", "Know your options", "g", "Ways to <u>own gold</u>", ["jewellery", "coins/bars", "gold ETFs & funds"]),
    "Gold is popular in India — but jewellery isn't the only way to own it. 🪙\n\nJewellery includes making charges (and sometimes wastage), so you may get less back when you sell. Coins and bars avoid most making charges but need safe storage. Gold ETFs and gold mutual funds track gold prices and are held electronically. Check purity (BIS hallmark) for physical gold, and compare costs before choosing.",
    "#gold #investing #india #dhanteras #moneytips",
    S("🪙", "Buying gold as an investment? Jewellery isn't the only option. And not always the best one.",
      B(0, 1, EMO("🪙", 60, 220), H("know your *options*", 400, 140, at=.6))),
    S("💍", "Jewellery includes making charges. So you may get less back when you sell.",
      B(0, 1, VS(("you pay", "*gold + making*", "", "g"), ("you get back", "^mostly gold value^", "", "a"), 60, size=110))),
    S("🧱", "Coins and bars avoid most making charges. But you need safe storage.",
      B(0, 1, TILES([("💍", "jewellery"), ("🧱", "coins & bars"), ("📈", "ETFs & funds")], 60, step=.4), H("*three* ways", 440, 160, at=1.4))),
    S("📲", "Gold ETFs and gold mutual funds track gold prices, and are held electronically. No locker needed.",
      B(0, 1, EMO("📲", 40, 200), H("*digital* gold options", 330, 130, at=.4))),
    S("✅", "Check the BIS hallmark for purity, and compare costs before choosing.",
      B(0, 1, CHK(["Making charges matter", "Check BIS hallmark", "Compare costs"], 80, step=1.0))),
))

# 18
T.append(topic(
    "home-loan-prepayment-basics", "How prepaying a home loan saves interest",
    ("🏠", "Prepay your", "home loan?", "g", "Loan <u>prepayment</u> basics", ["less principal", "less interest", "tenure vs EMI"]),
    "Early in a home loan, a big part of each EMI goes toward interest. 🏠\n\nA prepayment directly reduces the outstanding principal, so future interest is calculated on a smaller amount. You can usually choose to reduce the tenure (often saves more interest) or reduce the EMI. Check for prepayment charges (often none on floating-rate home loans for individuals), and keep your emergency fund intact before prepaying.",
    "#homeloan #emi #loans #moneytips #india",
    S("🏠", "In the early years of a home loan, a big part of each EMI goes toward interest. Not the loan itself.",
      B(0, 1, BARS([("Interest (early years)", 75, "a"), ("Principal", 25, "g")], 60, show=False), H("early *EMIs*", 460, 150, at=1.0))),
    S("💰", "A prepayment directly reduces the principal. The amount you still owe.",
      B(0, 1, EMO("💰", 40, 200), H("cuts the *principal*", 330, 140, at=.4))),
    S("📉", "So future interest is calculated on a smaller amount.",
      B(0, 1, FLOW([("💰", "prepay"), ("📉", "less principal"), ("✅", "less interest")], 60, step=.6), H("interest *drops*", 520, 150, at=2.0))),
    S("⚖️", "You can usually reduce the tenure, which often saves more. Or reduce the EMI.",
      B(0, 1, VS(("reduce tenure", "*more saving*", "", "g"), ("reduce EMI", "*more breathing room*", "", "g"), 60, size=110))),
    S("✅", "Check for prepayment charges, and keep your emergency fund intact first.",
      B(0, 1, CHK(["Prepay cuts principal", "Tenure vs EMI", "Keep emergency fund"], 80, step=1.0))),
))

# 19
T.append(topic(
    "short-vs-long-term-goals", "Match your money to your goal's timeline",
    ("🎯", "When do you need", "the money?", "g", "<u>Goal timelines</u>", ["< 3 years", "3–7 years", "7+ years"]),
    "Where you keep money should depend on when you need it. 🎯\n\nShort-term goals (under ~3 years — a trip, a laptop) usually suit stable options like savings, FDs or similar, because you can't wait out a market fall. Long-term goals (7+ years — retirement, a child's education) can usually take more ups and downs for growth, such as equity funds. Medium-term goals often use a mix. Your own risk comfort matters too.",
    "#financialplanning #goals #investing #moneytips #india",
    S("🎯", "Investing for a trip next year, and retirement in thirty years, shouldn't look the same.",
      B(0, 1, VS(("trip", "*1 year*", "", "g"), ("retirement", "*30 years*", "", "g"), 60, size=150))),
    S("✈️", "Short term goals, under about three years, usually suit stable options. Savings or FDs.",
      B(0, 1, EMO("✈️", 40, 200), H("short-term: *stability*", 330, 130, at=.4))),
    S("📉", "Because if the market falls, you may not have time to wait for it to recover.",
      B(0, 1, WAVE(120, "market ups and downs", amp=70), H("no time to *wait*", 440, 150, at=1.0))),
    S("🌱", "Long term goals, seven years or more, can usually handle more ups and downs, for growth.",
      B(0, 1, TOKS(["< 3 yrs: stable", "3–7 yrs: mix", "7+ yrs: growth"], 60, step=.5), H("match the *timeline*", 380, 140, at=1.6))),
    S("✅", "And your own comfort with risk matters too.",
      B(0, 1, CHK(["Know the timeline", "Short = stable", "Long = can take ups & downs"], 80, step=1.0))),
))

# 20
T.append(topic(
    "track-expenses-for-30-days", "Track every rupee for 30 days",
    ("📒", "Where does", "your money go?", "g", "The <u>30-day</u> tracking challenge", ["write it all", "categories", "find leaks"]),
    "Most people don't know where their money actually goes. 📒\n\nFor 30 days, track every expense — UPI, card, cash — in an app, a spreadsheet or a notebook. At the end, group them into categories: food delivery, shopping, travel, subscriptions, bills. You'll often find surprises, like small daily spends adding up. Then pick one category to cut, not everything at once.",
    "#budgeting #expensetracking #moneytips #savings #india",
    S("📒", "Ask most people where their salary went last month. They don't really know.",
      B(0, 1, EMO("📒", 60, 220), H("where did it *go*?", 400, 150, at=.6))),
    S("✍️", "For thirty days, track every expense. UPI, card, and cash.",
      B(0, 1, NUM(0, 30, 60, " days", label="track everything", size=240, dur=1.0))),
    S("🗂️", "Then group them into categories. Food delivery, shopping, travel, subscriptions.",
      B(0, 1, BARS([("Food delivery", 80, "a"), ("Shopping", 60, "a"), ("Subscriptions", 25, "g")], 60, show=False), H("find the *leaks*", 460, 150, at=1.0))),
    S("😲", "You'll often find surprises. Small daily spends, adding up to big totals.",
      B(0, 1, VS(("daily chai & snacks", "*₹150*", "per day", "g"), ("per month", "^₹4,500^", "", "a"), 60, size=130))),
    S("✅", "Then pick one category to cut. Not everything at once.",
      B(0, 1, CHK(["Track 30 days", "Group by category", "Cut one thing"], 80, step=1.0))),
))

# 21
T.append(topic(
    "financial-first-aid-checklist", "The money checklist every young earner needs",
    ("✅", "Your money", "first-aid kit", "g", "The <u>basics</u> checklist", ["emergency fund", "insurance", "nominees"]),
    "Before chasing high returns, get the basics in place. ✅\n\nA simple checklist: an emergency fund (often suggested at 3–6 months of expenses), health insurance for you and your family, term insurance if someone depends on your income, no high-interest credit card debt, nominees on all accounts, and a basic budget. Then start investing regularly for your goals. Boring basics protect you from big setbacks.",
    "#personalfinance #moneytips #india #financialfreedom #youngindia",
    S("✅", "Before chasing high returns, get the boring basics right. Here's the checklist.",
      B(0, 1, EMO("✅", 60, 220), H("the *basics* first", 400, 150, at=.6))),
    S("🛟", "An emergency fund, often suggested at three to six months of expenses.",
      B(0, 1, H("*3–6 months*", 60, 200), LAB("of expenses, kept safe", 320, at=.6))),
    S("🛡️", "Health insurance. And term insurance, if someone depends on your income.",
      B(0, 1, TILES([("🏥", "health cover"), ("🛡️", "term cover"), ("📝", "nominees")], 60, step=.4), H("*protection*", 440, 170, at=1.4))),
    S("💳", "No high interest credit card debt. And a simple budget.",
      B(0, 1, VS(("avoid", "~card debt~", "", "r"), ("have", "*a budget*", "", "g"), 60, size=150))),
    S("📈", "Then invest regularly for your goals. Boring basics protect you from big setbacks.",
      B(0, 1, CHK(["Emergency fund", "Insurance + nominees", "No card debt, then invest"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
