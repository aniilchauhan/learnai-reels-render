"""Learn AI Daily — Stay Safe Online, Part 2: 21 hand-written reels, cream-gold theme.

More common scams (mainly India) and practical protection steps. India helpline 1930 / cybercrime.gov.in where relevant.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · STAY SAFE ONLINE", end_tag="SAFETY, EXPLAINED",
              end_line="Follow Learn AI Daily and share this with someone who needs it.")
CTA_TAGS = "#learnai #cybersecurity #scamalert"
REPORT = "\n\nIn India: call 1930 or report at cybercrime.gov.in."

GLOBAL_ONLY = {"email-spoofing-check-sender", "secure-your-email-first"}


def topic(slug, title, cover, caption, tags, *scenes):
    india = slug not in GLOBAL_ONLY
    return dict(slug=slug, title=title, cover=cover, caption=caption + (REPORT if india else ""), tags=f"{tags} {CTA_TAGS}",
                scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "electricity-disconnection-sms-scam", "The 'your power will be cut tonight' scam",
    ("💡", "\"Power cut", "tonight\" SMS", "r", "The <u>electricity bill</u> scam", ["urgent SMS", "fake officer", "remote app"]),
    "\"Dear customer, your electricity will be disconnected tonight at 9:30 PM. Call this officer immediately.\" 💡\n\nThis is a common scam. The \"officer\" asks you to pay a small amount through a link, or to install a screen-sharing app — then empties your account. Real electricity boards don't send threats from personal mobile numbers. Check your bill only through the official website/app or your local office.",
    "#scamalert #electricitybill #cybercrime #fraudawareness #india",
    S("💡", "Your electricity will be disconnected tonight at nine thirty. Call this officer immediately. Sound familiar?",
      B(0, 1, BUB("SMS · +91 98xxx xxxxx", "Electricity will be disconnected tonight 9:30 PM. Call officer now.", 60, color="r"), STAMP("scam", 600, 330, at=1.4))),
    S("📞", "You call. The officer says your last bill wasn't updated. Just pay a small amount to avoid disconnection.",
      B(0, 1, EMO("📞", 40, 200), H("pay a *small* amount", 330, 140, at=.4))),
    S("📲", "Then they send a link, or ask you to install a screen sharing app. And empty your account.",
      B(0, 1, FLOW([("😨", "panic"), ("📲", "link / app"), ("🕳️", "money gone")], 60, step=.6), H("the *trap*", 520, 170, at=2.0))),
    S("🏢", "Real electricity boards don't send threats from personal mobile numbers.",
      B(0, 1, VS(("real board", "*official app*", "bill notices", "g"), ("scammer", "^personal number^", "threats", "a"), 60, size=120))),
    S("✅", "Check your bill only on the official website, app, or local office. Never install apps on a caller's request.",
      B(0, 1, CHK(["Ignore threat SMS", "Check official app", "Never install on request"], 80, step=1.0))),
))

# 2
T.append(topic(
    "fake-traffic-challan-link", "Fake traffic challan messages",
    ("🚦", "Got a challan", "link by SMS?", "r", "The <u>fake e-challan</u> scam", ["fake link", "card details", "check officially"]),
    "\"You have a pending traffic challan. Pay now to avoid court action\" — with a link. 🚦\n\nScammers send fake e-challan messages with look-alike websites that steal card or UPI details, or links to download malicious apps. Don't click links in such messages. Check pending challans yourself on the official Parivahan e-challan website or your state traffic police site by typing the address directly.",
    "#echallan #scamalert #traffic #cybercrime #india",
    S("🚦", "An SMS says you have a pending traffic challan. Pay now, or face court action. With a link.",
      B(0, 1, BUB("SMS", "Pending challan ₹500. Pay now to avoid court: bit.ly/xxxx", 60, color="r"), STAMP("fake?", 600, 330, at=1.4))),
    S("🌐", "The link opens a look alike website. It looks official.",
      B(0, 1, EMO("🌐", 40, 200), H("a *look-alike* site", 330, 140, at=.4))),
    S("💳", "But it steals your card or UPI details. Some links install a malicious app instead.",
      B(0, 1, TILES([("💳", "card details"), ("📲", "UPI PIN"), ("🦠", "malicious app")], 60, step=.4), H("what they *steal*", 440, 150, at=1.4))),
    S("🔍", "Don't click. Check challans yourself on the official Parivahan e challan site, or your state traffic police site.",
      B(0, 1, VS(("SMS link", "~don't click~", "", "r"), ("official site", "*type it yourself*", "", "g"), 60, size=120))),
    S("✅", "Type the address yourself. Never pay through a link in an SMS.",
      B(0, 1, CHK(["Don't click challan links", "Check official site", "Type the address yourself"], 80, step=1.0))),
))

# 3
T.append(topic(
    "illegal-instant-loan-apps", "The danger of instant loan apps",
    ("💸", "Instant loan", "in 5 minutes?", "r", "The <u>loan app</u> trap", ["contacts access", "huge fees", "harassment"]),
    "Some instant loan apps are traps. 💸\n\nIllegal apps give small loans fast, then charge hidden fees and huge interest, demand repayment within days, and use access to your contacts and photos to harass you and your family. Before borrowing, check that the lender is a bank or an RBI-registered NBFC (or partnered with one). Never give an app access to contacts or gallery for a loan. If you're being harassed, report it — you're not alone.",
    "#loanapp #scamalert #rbi #cybercrime #india",
    S("💸", "Need money urgently? An app offers a loan in five minutes, no documents. That's often a trap.",
      B(0, 1, EMO("💸", 60, 220), H("too *easy*?", 400, 160, at=.6))),
    S("📇", "Illegal loan apps ask for access to your contacts and photos.",
      B(0, 1, TILES([("📇", "contacts"), ("🖼️", "photos"), ("📍", "location")], 60, step=.4), H("why do they *need* this?", 440, 130, at=1.4))),
    S("📈", "Then they cut hidden fees, charge huge interest, and demand repayment within days.",
      B(0, 1, VS(("you get", "*₹5,000*", "after fees", "a"), ("they demand", "^₹8,000^", "in 7 days", "a"), 60, size=140))),
    S("😰", "If you can't pay, they harass you, and message your family and friends.",
      B(0, 1, EMO("😰", 40, 200), H("*harassment*", 330, 170, at=.4))),
    S("🏦", "Borrow only from banks or RBI registered lenders. Never give contacts access for a loan. And report harassment.",
      B(0, 1, CHK(["Check RBI-registered lender", "No contacts access", "Report harassment"], 80, step=1.0))),
))

# 4
T.append(topic(
    "scan-qr-to-receive-money-scam", "You never scan a QR code to receive money",
    ("🔳", "Scan to receive", "money?", "r", "The <u>QR receive</u> scam", ["scan = pay", "PIN = pay", "never to receive"]),
    "\"Scan this QR code to receive your payment.\" That's a lie. 🔳\n\nScammers — often posing as buyers on marketplace sites — send a QR code and say scanning it will send you money. But scanning a QR and entering your UPI PIN always sends money OUT of your account. To receive money, you never need to scan anything or enter your PIN. Just share your UPI ID or show your own QR.",
    "#upi #qrcode #scamalert #cybercrime #india",
    S("🔳", "A buyer says, scan this QR code to receive your payment. Stop right there.",
      B(0, 1, BUB("'buyer'", "Scan this QR to receive ₹15,000 😊", 60, color="r"), STAMP("scam", 600, 330, at=1.4))),
    S("➡️", "Scanning a QR code, and entering your UPI PIN, always sends money out. Never in.",
      B(0, 1, VS(("scan + PIN", "~money OUT~", "", "r"), ("to receive", "*nothing needed*", "", "g"), 60, size=120))),
    S("🔢", "Your UPI PIN is only for paying. Never for receiving.",
      B(0, 1, H("*PIN = PAY*", 60, 220), LAB("always", 340, at=.6))),
    S("🛒", "This scam is common on marketplace sites, with fake buyers.",
      B(0, 1, EMO("🛒", 40, 200), H("fake *buyers*", 330, 160, at=.4))),
    S("✅", "To receive money, just share your UPI ID, or show your own QR. Nothing else.",
      B(0, 1, CHK(["Never scan to receive", "PIN only to pay", "Share your UPI ID"], 80, step=1.0))),
))

# 5
T.append(topic(
    "sent-money-by-mistake-scam", "'I sent money to you by mistake' scam",
    ("📩", "\"Sent you money", "by mistake\"", "r", "The <u>wrong transfer</u> scam", ["fake SMS", "check your bank", "don't send back"]),
    "You get a message: \"₹5,000 credited to your account.\" Then a call: \"I sent it by mistake, please return it.\" 📩\n\nOften the \"credit\" SMS is fake — sent from a normal number, not your bank. Or the scammer sends a collect request instead of money. Always check your actual balance in your bank app. If money really was sent by mistake, ask them to contact their bank to reverse it — don't send it yourself.",
    "#upi #scamalert #banking #cybercrime #india",
    S("📩", "An SMS says five thousand rupees credited to your account. Then a call. I sent it by mistake, please return it.",
      B(0, 1, BUB("SMS", "Rs 5,000 credited to your a/c. Ref 8821…", 60), H("a *kind* request?", 420, 150, at=1.0))),
    S("🔍", "Look closely. Often the SMS came from a normal mobile number, not your bank.",
      B(0, 1, VS(("real bank SMS", "*bank sender ID*", "", "g"), ("scam SMS", "^+91 mobile no.^", "", "a"), 60, size=115))),
    S("📉", "Or they send a collect request that looks like a refund. Approving it sends your money.",
      B(0, 1, EMO("📉", 40, 200), H("a disguised *collect request*", 330, 120, at=.4))),
    S("🏦", "Always check your actual balance in your bank app. Not the SMS.",
      B(0, 1, EMO("🏦", 40, 200), H("check your *bank app*", 330, 140, at=.4))),
    S("✅", "If money really came by mistake, ask them to contact their bank to reverse it. Don't send it yourself.",
      B(0, 1, CHK(["Check real balance", "Don't approve requests", "Let banks reverse it"], 80, step=1.0))),
))

# 6
T.append(topic(
    "fake-army-buyer-seller-scam", "The 'army officer' buyer scam on marketplaces",
    ("🪖", "\"I'm an army", "officer\" buyer", "r", "The <u>fake uniform</u> scam", ["trust", "won't bargain", "send to receive"]),
    "Selling something online? Watch out for the \"army officer\" buyer. 🪖\n\nScammers pose as army or police personnel (with uniform photos and fake ID cards) to seem trustworthy. They agree to your price without bargaining, then say their department's payment process needs you to send a small amount first, or scan a QR to \"receive\". Real buyers never need you to pay to receive money.",
    "#olx #scamalert #marketplace #cybercrime #india",
    S("🪖", "You list your sofa online. A buyer says he's an army officer, posted far away. He'll pay full price.",
      B(0, 1, BUB("'buyer'", "I'm in army, transferred. Will pay full price, no bargain.", 60), H("too *good*?", 420, 160, at=1.0))),
    S("🪪", "He sends uniform photos and an ID card. To make you trust him.",
      B(0, 1, TILES([("🪖", "uniform photo"), ("🪪", "fake ID"), ("😊", "very polite")], 60, step=.4), H("building *trust*", 440, 150, at=1.4))),
    S("💸", "Then: our department payment system needs you to send one rupee first. Or scan this QR, to receive.",
      B(0, 1, FLOW([("✅", "agrees price"), ("💸", "'send ₹1 first'"), ("🕳️", "bigger amounts")], 60, step=.6), H("the *switch*", 520, 170, at=2.0))),
    S("🚫", "Real buyers never need you to pay, or scan, to receive money.",
      B(0, 1, VS(("real buyer", "*pays you*", "", "g"), ("scammer", "~you pay~", "", "r"), 60, size=150))),
    S("✅", "Meet locally, or accept payment only through methods you understand. Never send money to receive money.",
      B(0, 1, CHK(["Uniform ≠ proof", "Never pay to receive", "Meet locally if possible"], 80, step=1.0))),
))

# 7
T.append(topic(
    "lottery-kbc-prize-scam", "You won a lottery you never entered",
    ("🎰", "\"You won", "₹25 lakh!\"", "r", "The <u>fake prize</u> scam", ["no entry", "pay a fee", "never ends"]),
    "\"Congratulations! You've won ₹25 lakh in the KBC lucky draw!\" 🎰\n\nYou can't win a lottery you never entered. These scammers use famous show or brand names, fake certificates and voice notes. Then they ask for a \"tax\", \"processing fee\" or \"GST\" to release the prize — and keep inventing new fees. Real prizes don't require you to pay first. Block and report.",
    "#lotteryscam #kbc #scamalert #cybercrime #india",
    S("🎰", "Congratulations! You've won twenty five lakh rupees in the lucky draw. Except you never entered.",
      B(0, 1, BUB("WhatsApp", "🎉 You won ₹25,00,000 in KBC Lucky Draw!", 60, color="r"), STAMP("scam", 600, 330, at=1.4))),
    S("🏆", "They use famous show names, fake certificates, and voice notes, to look real.",
      B(0, 1, TILES([("📺", "famous names"), ("📜", "fake certificate"), ("🎙️", "voice notes")], 60, step=.4), H("looks *official*", 440, 150, at=1.4))),
    S("💰", "Then: pay tax, or a processing fee, to release your prize.",
      B(0, 1, TOKS(["tax ₹8,500", "GST ₹12,000", "RBI fee ₹25,000", "…"], 60, step=.4), H("fees that *never end*", 380, 140, at=1.8))),
    S("🚫", "You can't win a lottery you never entered. And real prizes never need you to pay first.",
      B(0, 1, VS(("real prize", "*no fee*", "", "g"), ("scam prize", "~pay first~", "", "r"), 60, size=150))),
    S("✅", "Block, report, and warn your family. Older relatives are often targeted.",
      B(0, 1, CHK(["No entry = no prize", "Never pay to claim", "Warn your family"], 80, step=1.0))),
))

# 8
T.append(topic(
    "fake-virus-popup-tech-support-scam", "The fake 'your computer is infected' popup",
    ("🖥️", "\"Your PC is", "infected!\"", "r", "The <u>tech support</u> scam", ["scary popup", "fake helpline", "remote access"]),
    "A loud popup says your computer is infected and to call a \"Microsoft\" helpline immediately. 🖥️\n\nIt's a scam webpage, not a real warning. The \"technicians\" ask you to install remote-access software, then fake a diagnosis, charge for useless \"fixes\", or steal banking details. Real companies don't put phone numbers in virus alerts. Close the browser tab (or force-quit the browser), and don't call.",
    "#techsupportscam #scamalert #microsoft #cybersecurity #india",
    S("🖥️", "A loud popup fills your screen. Your computer is infected. Call Microsoft support now.",
      B(0, 1, TERM(["⚠ WARNING: VIRUS DETECTED", "Your data is at risk!", "Call Microsoft: 1-800-XXX"], 60, title="browser popup"), STAMP("fake", 600, 330, at=1.6))),
    S("🌐", "It's just a scam webpage, designed to scare you. Not a real warning.",
      B(0, 1, EMO("🌐", 40, 200), H("just a *webpage*", 330, 150, at=.4))),
    S("🖱️", "If you call, they ask you to install remote access software, so they can control your computer.",
      B(0, 1, FLOW([("📞", "you call"), ("🖱️", "remote access"), ("💳", "fees & theft")], 60, step=.6), H("the *trap*", 520, 170, at=2.0))),
    S("🚫", "Real companies don't put phone numbers in virus alerts.",
      B(0, 1, VS(("real alert", "*no phone number*", "", "g"), ("scam popup", "^call now!^", "", "a"), 60, size=120))),
    S("✅", "Close the tab, or force quit the browser. Don't call.",
      B(0, 1, CHK(["It's a fake page", "Close the browser", "Never allow remote access"], 80, step=1.0))),
))

# 9
T.append(topic(
    "check-sim-cards-in-your-name", "Check how many SIM cards are in your name",
    ("📱", "SIMs in your", "name you don't know?", "g", "<u>Sanchar Saathi</u> SIM check", ["official portal", "report unknown", "1 minute"]),
    "Someone could be using a SIM card registered in your name — for fraud. 📱\n\nThe Government of India's Sanchar Saathi portal (sancharsaathi.gov.in) lets you check mobile connections registered against your identity, using OTP on your number. If you see a number you don't recognise, you can report it as \"not my number\". It takes a minute.",
    "#sancharsaathi #sim #cybersafety #india #dot",
    S("📱", "There might be SIM cards registered in your name, that you've never seen. Here's how to check.",
      B(0, 1, EMO("📱", 60, 220), H("SIMs in your *name*?", 400, 140, at=.6))),
    S("🏛️", "Use Sanchar Saathi, the Government of India's telecom safety portal.",
      B(0, 1, H("*sancharsaathi.gov.in*", 60, 130), LAB("official government portal", 260, at=.6))),
    S("🔍", "Enter your mobile number and OTP. It shows connections registered against your identity.",
      B(0, 1, TERM(["98xxx xxx10  ✓ mine", "97xxx xxx42  ✓ mine", "88xxx xxx07  ? unknown"], 60, title="your connections"), H("spot *unknown* ones", 420, 140, at=2.0))),
    S("🚫", "Don't recognise a number? Report it as not my number.",
      B(0, 1, VS(("known numbers", "*keep*", "", "g"), ("unknown", "~report~", "not my number", "r"), 60, size=140))),
    S("✅", "It takes a minute. And can stop your identity being misused.",
      B(0, 1, CHK(["Use the official portal", "Check every number", "Report unknown ones"], 80, step=1.0))),
))

# 10
T.append(topic(
    "report-fraud-calls-chakshu", "Report scam calls and messages with Chakshu",
    ("👁️", "Report scam", "calls & SMS", "g", "<u>Chakshu</u> on Sanchar Saathi", ["suspected fraud", "report number", "helps block"]),
    "Got a suspicious call, SMS or WhatsApp message? You can report it. 👁️\n\nChakshu, a facility on the Government of India's Sanchar Saathi portal and app, lets citizens report suspected fraud communication — like fake KYC messages, impersonation calls or fake job offers — with the number, time and a screenshot. Reports help authorities act against misused numbers. If you've actually lost money, call 1930 immediately.",
    "#chakshu #sancharsaathi #scamalert #india #cybersafety",
    S("👁️", "Got a scam call, or a fake KYC message? Don't just delete it. Report it.",
      B(0, 1, EMO("👁️", 60, 220), H("*report* it", 400, 170, at=.6))),
    S("🏛️", "Chakshu is a facility on the government's Sanchar Saathi portal and app.",
      B(0, 1, H("*Chakshu*", 60, 220), LAB("on sanchar saathi", 320, at=.6))),
    S("📝", "Report suspected fraud calls, SMS or WhatsApp messages. With the number, time, and a screenshot.",
      B(0, 1, TILES([("📞", "number"), ("🕐", "date & time"), ("📸", "screenshot")], 60, step=.4), H("what to *share*", 440, 150, at=1.4))),
    S("🚫", "Reports help authorities act against misused numbers.",
      B(0, 1, EMO("🚫", 40, 200), H("helps *block* scammers", 330, 130, at=.4))),
    S("📞", "But if you've lost money, call one nine three zero immediately.",
      B(0, 1, VS(("suspected fraud", "*Chakshu*", "report", "g"), ("lost money", "*1930*", "call now", "g"), 60, size=140))),
))

# 11
T.append(topic(
    "fake-customer-support-replies", "Complained on social media? Watch for fake support",
    ("🐦", "Complained online?", "Fake support replies", "r", "The <u>fake helpdesk</u> scam", ["look-alike handles", "DMs", "refund trick"]),
    "You post a complaint tagging your bank or airline on social media. Minutes later, \"support\" replies. 🐦\n\nScammers watch for public complaints and reply from look-alike accounts (similar names, logos), asking you to DM details or fill a \"refund form\", or to install an app. Check the account is official (verified, matching the company website). Real support never asks for your PIN, OTP or card details.",
    "#scamalert #customersupport #socialmedia #cybercrime #india",
    S("🐦", "You complain online about your bank, tagging their account. Minutes later, support replies. But is it them?",
      B(0, 1, BUB("@Bank_Help_Care", "Sorry! Please DM your account no. & card details to resolve.", 60, color="r"), STAMP("fake", 600, 330, at=1.4))),
    S("🎭", "Scammers watch public complaints, and reply from look alike accounts.",
      B(0, 1, VS(("official", "*verified*", "@YourBank", "g"), ("fake", "^look-alike^", "@YourBank_Help_Care", "a"), 60, size=110))),
    S("📝", "They ask you to DM details, fill a refund form, or install an app.",
      B(0, 1, TILES([("💬", "DM details"), ("📝", "refund form"), ("📲", "install app")], 60, step=.4), H("the *ask*", 440, 170, at=1.4))),
    S("🔍", "Check the account is official. Verified, and linked from the company's own website.",
      B(0, 1, EMO("🔍", 40, 200), H("verify the *account*", 330, 140, at=.4))),
    S("✅", "Real support never asks for your PIN, OTP, or card details.",
      B(0, 1, CHK(["Check it's official", "Never share PIN/OTP", "Use official channels"], 80, step=1.0))),
))

# 12
T.append(topic(
    "online-romance-scam-signs", "Signs an online romance might be a scam",
    ("💔", "Online love that", "needs money?", "r", "<u>Romance scam</u> red flags", ["fast feelings", "never meets", "money emergency"]),
    "Romance scams target people on dating, matrimonial and social apps. 💔\n\nRed flags: the person moves fast with strong feelings, avoids video calls or meeting, says they're abroad (or in the army, or on a ship), then has an emergency — customs fees for a gift, a medical bill, a stuck investment — and asks for money. Never send money or gift cards to someone you haven't met in person. Talk to a trusted friend if unsure.",
    "#romancescam #datingsafety #scamalert #matrimony #india",
    S("💔", "They're kind, attentive, and say they love you within weeks. But you've never actually met.",
      B(0, 1, EMO("💔", 60, 220), H("*fast* feelings", 400, 160, at=.6))),
    S("📵", "They avoid video calls, or always have an excuse not to meet. Often they say they're abroad.",
      B(0, 1, TILES([("📵", "no video"), ("✈️", "'abroad'"), ("🙈", "never meets")], 60, step=.4), H("red *flags*", 440, 160, at=1.4))),
    S("🎁", "Then an emergency. Customs fees for a gift. A medical bill. Money stuck somewhere.",
      B(0, 1, TOKS(["customs fee", "hospital bill", "visa problem", "stuck investment"], 60, step=.4), H("a sudden *emergency*", 380, 140, at=1.8))),
    S("💸", "And they ask you to send money, or gift cards.",
      B(0, 1, VS(("real partner", "*meets you*", "", "g"), ("scammer", "~needs money~", "", "r"), 60, size=140))),
    S("✅", "Never send money to someone you haven't met in person. And talk to a trusted friend if unsure.",
      B(0, 1, CHK(["Never met = no money", "Watch for emergencies", "Talk to someone you trust"], 80, step=1.0))),
))

# 13
T.append(topic(
    "fake-booking-websites", "Fake hotel and pilgrimage booking sites",
    ("🏨", "That booking site", "might be fake", "r", "<u>Fake booking</u> scams", ["ads & search", "too-cheap", "official sites"]),
    "Scammers create fake websites and social media pages for hotels, holiday homes, pilgrimage stays, helicopter services and taxi bookings. 🏨\n\nThey often appear in search ads or social posts, with real-looking photos and very attractive prices — then ask for full payment by UPI to a personal account. After payment, they disappear. Book through official websites or well-known platforms, check the URL carefully, and be cautious of payments to individuals.",
    "#travel #scamalert #booking #pilgrimage #india",
    S("🏨", "You find a great hotel deal online, near a famous temple. Pay now, and it's confirmed. Except the hotel never heard of you.",
      B(0, 1, EMO("🏨", 60, 220), H("a booking that *doesn't exist*", 400, 120, at=.6))),
    S("🔎", "Scammers make fake websites and pages, for hotels, holiday homes, pilgrimage stays, and helicopter rides.",
      B(0, 1, TILES([("🏨", "hotels"), ("🛕", "pilgrimage stays"), ("🚁", "helicopter rides")], 60, step=.4), H("popular *targets*", 440, 150, at=1.4))),
    S("📢", "They show up in search ads and social posts, with real photos and very cheap prices.",
      B(0, 1, VS(("real price", "*₹6,000*", "", "g"), ("fake site", "^₹1,999^", "too good", "a"), 60, size=120))),
    S("💸", "They ask for full payment by UPI, to a personal account. Then they disappear.",
      B(0, 1, FLOW([("🔎", "find deal"), ("💸", "pay by UPI"), ("👻", "disappear")], 60, step=.6), H("*gone*", 520, 180, at=2.0))),
    S("✅", "Book through official websites or well known platforms. Check the URL. Be cautious of payments to individuals.",
      B(0, 1, CHK(["Official sites only", "Check the URL", "Avoid personal-account payments"], 80, step=1.0))),
))

# 14
T.append(topic(
    "fake-government-scheme-messages", "Fake government scheme messages",
    ("🏛️", "\"Free ₹5,000", "from the govt!\"", "r", "Fake <u>scheme</u> messages", ["forwarded links", "registration fee", "official sites"]),
    "\"Government is giving ₹5,000 to every citizen! Register here before midnight.\" 🏛️\n\nFake scheme messages spread on WhatsApp with links that collect personal data, Aadhaar and bank details, or ask for a \"registration fee\". Real government schemes are announced on official .gov.in websites and through official channels. Check with PIB Fact Check or the official scheme website before believing or forwarding.",
    "#fakenews #scamalert #government #whatsapp #india",
    S("🏛️", "A forwarded message says, the government is giving five thousand rupees to every citizen. Register before midnight.",
      B(0, 1, BUB("Forwarded many times", "Govt giving ₹5,000 to all! Register before 12 AM 👉 link", 60, color="r"), STAMP("fake", 600, 330, at=1.4))),
    S("🪪", "The link asks for your Aadhaar, bank details, or a small registration fee.",
      B(0, 1, TILES([("🪪", "Aadhaar"), ("🏦", "bank details"), ("💸", "'fee'")], 60, step=.4), H("what they *collect*", 440, 150, at=1.4))),
    S("⏰", "The urgency is the trick. Before midnight. Limited slots.",
      B(0, 1, EMO("⏰", 40, 200), H("fake *urgency*", 330, 160, at=.4))),
    S("🔍", "Real schemes are announced on official dot gov dot in websites. Check PIB Fact Check before believing.",
      B(0, 1, VS(("real scheme", "*.gov.in*", "official", "g"), ("fake", "^random link^", "forwarded", "a"), 60, size=140))),
    S("✅", "Don't click, don't forward. Verify first.",
      B(0, 1, CHK(["Check .gov.in sites", "PIB Fact Check", "Don't forward"], 80, step=.8))),
))

# 15
T.append(topic(
    "set-upi-and-card-limits", "Set limits so a scam can't empty your account",
    ("🛡️", "Limits that", "protect your money", "g", "<u>Transaction limits</u>", ["daily limit", "intl off", "online off"]),
    "One of the simplest protections: set transaction limits. 🛡️\n\nIn your bank or card app, you can usually lower your daily UPI and card limits, turn off international transactions, and switch off online, contactless or ATM use when you don't need them. If something goes wrong, a lower limit means a smaller loss. You can turn features back on in seconds when you need them.",
    "#banking #upi #creditcard #cybersafety #india",
    S("🛡️", "If a scammer gets access, how much could they take? Limits decide that.",
      B(0, 1, EMO("🛡️", 60, 220), H("limits *protect* you", 400, 140, at=.6))),
    S("📉", "In your bank or card app, lower your daily UPI and card limits, to what you actually use.",
      B(0, 1, VS(("default", "^₹1 lakh^", "daily limit", "a"), ("yours", "*₹10k*", "daily limit", "g"), 60, size=130))),
    S("🌍", "Turn off international transactions, if you don't use them.",
      B(0, 1, TILES([("🌍", "intl: off"), ("🌐", "online: toggle"), ("📶", "tap-pay: off")], 60, step=.4), H("switch *off* extras", 440, 140, at=1.4))),
    S("🔁", "Switch features off when not needed. You can turn them back on in seconds.",
      B(0, 1, FLOW([("🔒", "off by default"), ("🔓", "on when needed"), ("🔒", "off again")], 60, step=.6), H("*you* control it", 520, 150, at=2.0))),
    S("✅", "If something goes wrong, a lower limit means a smaller loss.",
      B(0, 1, CHK(["Lower daily limits", "International off", "Toggle when needed"], 80, step=1.0))),
))

# 16
T.append(topic(
    "email-spoofing-check-sender", "How to spot a fake sender in emails",
    ("📧", "That email isn't", "from your bank", "r", "Spot <u>spoofed emails</u>", ["display name", "real address", "hover links"]),
    "The name on an email can say anything — like \"HDFC Bank\" or \"Amazon\". 📧\n\nTap or hover on the sender name to see the actual email address. Look for misspellings (amaz0n, hdfc-secure-alerts) or free email services. Hover over links (on a computer) to see where they really go. Be suspicious of urgency, attachments you didn't expect, and requests for passwords or OTPs. When in doubt, go to the official website yourself.",
    "#phishing #email #cybersecurity #scamalert #techtips",
    S("📧", "The email says it's from your bank. The name looks right. But the name can say anything.",
      B(0, 1, BUB("From: Your Bank", "Urgent: your account will be blocked today.", 60, color="r"), H("check the *real* sender", 420, 130, at=1.0))),
    S("👆", "Tap or hover on the sender name, to see the actual email address.",
      B(0, 1, VS(("shown name", "*Your Bank*", "looks fine", "g"), ("real address", "^odd domain^", "bank-secure-kyc.xyz", "a"), 60, size=110))),
    S("🔤", "Look for misspellings, strange domains, or free email services.",
      B(0, 1, TOKS(["amaz0n.in", "hdfc-secure-alerts", "sbi.kyc.update@gmail"], 60, step=.5), H("*spot* the fake", 380, 160, at=1.6))),
    S("🔗", "On a computer, hover over links to see where they really go, before clicking.",
      B(0, 1, EMO("🔗", 40, 200), H("*hover* before clicking", 330, 140, at=.4))),
    S("✅", "When in doubt, don't click. Go to the official website, or app, yourself.",
      B(0, 1, CHK(["Check the real address", "Hover over links", "Go to the site yourself"], 80, step=1.0))),
))

# 17
T.append(topic(
    "fake-friend-profile-asking-money", "When a 'friend' messages you asking for money",
    ("👤", "Your friend", "needs money?", "r", "<u>Impersonation</u> scams", ["cloned profile", "urgent need", "call to check"]),
    "You get a message from a friend's profile: \"Urgent, can you send ₹10,000? I'll return it tomorrow.\" 👤\n\nScammers create cloned profiles using a friend's photo and name, or take over real accounts, then message everyone on the contact list. Before sending money, call your friend on their known phone number — not via the same app. If it's fake, report the profile and warn your friend.",
    "#scamalert #facebook #instagram #cybercrime #india",
    S("👤", "A message from your friend's profile. Urgent, can you send ten thousand? I'll return it tomorrow.",
      B(0, 1, BUB("'Rahul'", "Urgent bro, send ₹10,000 to this UPI. Will return tomorrow 🙏", 60, color="r"), H("is it *really* them?", 420, 140, at=1.0))),
    S("🪞", "Scammers create cloned profiles, using a friend's photo and name. Or take over real accounts.",
      B(0, 1, VS(("real profile", "*your friend*", "", "g"), ("cloned profile", "^same photo^", "new account", "a"), 60, size=120))),
    S("📨", "Then they message everyone on the friend list, with the same request.",
      B(0, 1, SCATTER("📨", [[180, 100], [480, 60], [800, 120], [320, 280], [660, 300]], 40, size=90), H("*mass* messages", 460, 150, at=1.0))),
    S("📞", "Before sending money, call your friend, on their known phone number. Not through the same app.",
      B(0, 1, FLOW([("💬", "money request"), ("📞", "call to verify"), ("✅", "then decide")], 60, step=.6), H("*verify* first", 520, 160, at=2.0))),
    S("✅", "If it's fake, report the profile, and warn your friend.",
      B(0, 1, CHK(["Don't trust the profile", "Call to verify", "Report & warn"], 80, step=1.0))),
))

# 18
T.append(topic(
    "shoulder-surfing-pin-safety", "Someone might be watching you type your PIN",
    ("👀", "Someone's watching", "your PIN", "r", "<u>Shoulder surfing</u>", ["ATMs", "UPI in public", "cover the keypad"]),
    "Shoulder surfing is when someone watches you enter your PIN or password. 👀\n\nIt happens at ATMs, shop counters, and when you pay by UPI in public — sometimes with a hidden camera. Combined with a stolen phone or card, it can be enough to steal money. Cover the keypad with your hand, angle your screen away, be aware of people standing too close, and use fingerprint or face unlock where possible.",
    "#atm #upi #cybersafety #pin #india",
    S("👀", "You type your UPI PIN in a crowded shop. Someone behind you is watching.",
      B(0, 1, EMO("👀", 60, 220), H("someone's *watching*", 400, 140, at=.6))),
    S("🏧", "It's called shoulder surfing. At ATMs, shop counters, and on buses.",
      B(0, 1, TILES([("🏧", "ATMs"), ("🛒", "shop counters"), ("🚌", "public transport")], 60, step=.4), H("where it *happens*", 440, 150, at=1.4))),
    S("📷", "Sometimes, it's a hidden camera near the ATM keypad.",
      B(0, 1, EMO("📷", 40, 200), H("*hidden* cameras", 330, 150, at=.4))),
    S("📱", "Your PIN, plus a stolen phone or card, can be enough to steal money.",
      B(0, 1, VS(("PIN seen", "^+ phone stolen^", "", "a"), ("result", "~money gone~", "", "r"), 60, size=110))),
    S("✋", "Cover the keypad, angle your screen away, and use fingerprint or face unlock where possible.",
      B(0, 1, CHK(["Cover the keypad", "Angle your screen", "Use biometrics"], 80, step=1.0))),
))

# 19
T.append(topic(
    "never-lend-your-bank-account", "Never let anyone use your bank account",
    ("🏦", "\"Just receive money", "for me\"", "r", "<u>Money mule</u> scams", ["easy commission", "crime proceeds", "your account frozen"]),
    "\"Let me use your bank account to receive some payments — you'll get a commission.\" Say no. 🏦\n\nCriminals use other people's accounts (\"money mules\") to move stolen money. If scam money passes through your account, it can be frozen and you may face legal trouble — even if you didn't know where the money came from. Never share your account, UPI, debit card or SIM with anyone, or open accounts for others for money.",
    "#moneymule #banking #scamalert #cybercrime #india",
    S("🏦", "Someone offers you easy money. Just let us receive some payments in your account, you'll get a commission.",
      B(0, 1, BUB("'job offer'", "Earn ₹2,000/day. Just receive & forward payments 💰", 60, color="r"), STAMP("trap", 600, 330, at=1.4))),
    S("🔁", "Criminals use other people's accounts to move stolen money. They're called money mules.",
      B(0, 1, FLOW([("🦹", "scam money"), ("🏦", "your account"), ("🦹", "back to them")], 60, step=.6), H("you become a *mule*", 520, 140, at=2.0))),
    S("🧊", "If scam money passes through your account, it can be frozen.",
      B(0, 1, EMO("🧊", 40, 200), H("account *frozen*", 330, 150, at=.4))),
    S("⚖️", "And you may face legal trouble. Even if you didn't know where the money came from.",
      B(0, 1, VS(("you think", "*easy money*", "", "g"), ("reality", "~legal trouble~", "", "r"), 60, size=125))),
    S("✅", "Never share your account, UPI, debit card or SIM. And never open accounts for others.",
      B(0, 1, CHK(["Don't lend your account", "No 'commission' offers", "Never share card or SIM"], 80, step=1.0))),
))

# 20
T.append(topic(
    "secure-your-email-first", "Your email is the master key to your digital life",
    ("🔑", "Email = master", "key", "g", "Protect your <u>email</u> first", ["password resets", "2FA", "recovery info"]),
    "If someone gets into your email, they can reset passwords for almost everything else. 🔑\n\nMost apps send \"reset password\" links to your email. So protect it first: use a strong, unique password, turn on 2-step verification (an authenticator app or passkey is better than SMS where available), keep your recovery phone and email up to date, and check \"recent activity\" / signed-in devices for anything unfamiliar.",
    "#cybersecurity #gmail #2fa #passwords #techtips",
    S("🔑", "If a hacker gets into your email, they don't just read your mail. They can take over everything.",
      B(0, 1, EMO("🔑", 60, 220), H("the *master* key", 400, 150, at=.6))),
    S("🔁", "Most apps send password reset links to your email. Social media, shopping, sometimes banking.",
      B(0, 1, FLOW([("📧", "your email"), ("🔁", "reset links"), ("🔓", "every account")], 60, step=.6), H("one key, *many* doors", 520, 140, at=2.0))),
    S("🔐", "So protect it first. A strong, unique password, plus two step verification.",
      B(0, 1, TILES([("🔐", "unique password"), ("📱", "2-step verification"), ("🔑", "passkey")], 60, step=.4), H("*lock* it down", 440, 150, at=1.4))),
    S("📞", "Keep your recovery phone and email up to date.",
      B(0, 1, EMO("📞", 40, 200), H("update *recovery* info", 330, 130, at=.4))),
    S("✅", "And check signed in devices for anything unfamiliar.",
      B(0, 1, CHK(["Unique password", "2-step verification", "Check signed-in devices"], 80, step=1.0))),
))

# 21
T.append(topic(
    "fake-landlord-rental-scam", "The fake landlord who asks for a deposit first",
    ("🏠", "Great flat,", "pay deposit first?", "r", "<u>Rental</u> scams", ["too cheap", "'I'm abroad'", "see it first"]),
    "You find a great flat online at a surprisingly low rent. The \"owner\" says they're abroad, or in the army, and asks for a token deposit to \"hold\" it. 🏠\n\nAfter you pay, they ask for more — then vanish. Often the photos are copied from real listings. Always visit the property, meet the owner or verified agent, check ownership documents, and pay only after signing an agreement — preferably by traceable methods.",
    "#rentalscam #flat #scamalert #housing #india",
    S("🏠", "A great flat, at a surprisingly low rent. The owner can't show it, but wants a deposit to hold it for you.",
      B(0, 1, EMO("🏠", 60, 220), H("too *good* a deal", 400, 150, at=.6))),
    S("✈️", "The owner says they're abroad, or in the army. They'll courier the keys after you pay.",
      B(0, 1, BUB("'owner'", "I'm posted outside. Pay ₹10,000 token, I'll courier keys.", 60, color="r"), H("an *excuse*", 420, 160, at=1.0))),
    S("🖼️", "Often the photos are copied from real listings.",
      B(0, 1, EMO("🖼️", 40, 200), H("*copied* photos", 330, 150, at=.4))),
    S("💸", "After you pay, they ask for more. Then vanish.",
      B(0, 1, FLOW([("💸", "token"), ("💸", "'agreement fee'"), ("👻", "vanish")], 60, step=.6), H("then *gone*", 520, 170, at=2.0))),
    S("✅", "Visit the property. Meet the owner or a verified agent. Check documents. Pay only after signing an agreement.",
      B(0, 1, CHK(["See it in person", "Verify the owner", "Pay after agreement"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
