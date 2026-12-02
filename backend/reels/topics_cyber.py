"""Learn AI Daily — Cybersecurity & Scams: 21 hand-written reels, light "cream-gold" theme.

Each reel: how the scam works + what to do. Documented cases only; India helpline 1930 / cybercrime.gov.in where relevant.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · STAY SAFE ONLINE", end_tag="SAFETY, EXPLAINED",
              end_line="Follow Learn AI Daily and share this with someone who needs it.")
CTA_TAGS = "#learnai #cybersecurity #scamalert"
REPORT = "\n\nIn India: call 1930 or report at cybercrime.gov.in."


GLOBAL_ONLY = {'app-permissions-check', 'password-reuse-credential-stuffing', 'why-updates-matter', 'public-wifi-safety', 'deepfake-video-call-fraud', 'public-charging-usb-risk', 'instagram-account-takeover-dm', 'check-if-you-were-breached'}  # no India helpline line in these captions


def topic(slug, title, cover, caption, tags, *scenes):
    india = slug not in GLOBAL_ONLY
    return dict(slug=slug, title=title, cover=cover, caption=caption + (REPORT if india else ""), tags=f"{tags} {CTA_TAGS}",
                scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "digital-arrest-scam", "There is no such thing as 'digital arrest'",
    ("🚔", "\"Digital arrest\"", "does not exist", "r", "How the <u>fake police</u> scam works", ["video call", "fear", "pay to clear"]),
    "A video call from \"police\" says you're under digital arrest. It's a scam. 🚔\n\nScammers pose as police, CBI or customs, claim a parcel or account in your name is linked to a crime, keep you on a video call for hours, and demand money to \"clear your name\". Real police don't arrest anyone over video calls or ask for money transfers. Indian authorities have repeatedly warned about this.\n\nHang up. Tell family. Report it.",
    "#digitalarrest #scamalert #cybercrime #fraudawareness #india",
    S("🚔", "A video call. A man in police uniform says you're under digital arrest. It's a scam. Here's how it works.",
      B(0, 1, BUB("video call · \"Mumbai Police\"", "You are under digital arrest. Do not disconnect.", 60, color="r", typed=False),
        STAMP("fake", 380, 330, at=1.4), H("*digital arrest*?", 600, 130, at=1.8))),
    S("📦", "They claim a parcel or bank account in your name is linked to drugs or money laundering.",
      B(0, 1, CARD('<div class="lab">\"evidence\"</div><div style="margin-top:10px">📦 Parcel in your name · drugs found<br>🏦 Account flagged for laundering</div>', 60),
        H("a *scary* story", 460, 150, at=1.2))),
    S("📹", "They keep you on video for hours, tell you not to speak to anyone, and show fake documents and uniforms.",
      B(0, 1, TILES([("📹", "hours on video"), ("🤫", "tell no one"), ("📄", "fake documents")], 60, step=.4), H("*isolate* and scare", 440, 140, at=1.4))),
    S("💸", "Then comes the demand. Transfer money to a safe account to clear your name. That money is gone.",
      B(0, 1, FLOW([("😨", "fear"), ("💸", "\"safe account\""), ("🕳️", "gone")], 60, step=.6), H("pay to *clear your name*", 520, 120, at=2.0))),
    S("✋", "Real police don't arrest people over video calls, and never ask for money transfers. Indian authorities have repeatedly warned about this.",
      B(0, 1, EMO("✋", 40, 200), H("no such thing as|*digital arrest*", 330, 140, at=.4))),
    S("📞", "Hang up. Tell your family. In India, report it on nineteen thirty or cybercrime dot gov dot in.",
      B(0, 1, CHK(["Hang up immediately", "Tell family", "Report: 1930 / cybercrime.gov.in"], 80, step=1.0))),
))

# 2
T.append(topic(
    "upi-collect-request-scam", "You never need a PIN to receive money",
    ("📲", "Entering your PIN", "sends money", "r", "The <u>UPI collect</u> trick", ["collect request", "PIN = pay", "never to receive"]),
    "\"Enter your UPI PIN to receive the payment.\" That's the scam. 📲\n\nYour UPI PIN is only for sending money. Scammers — often posing as buyers on OLX-style sites — send a \"collect request\" or QR code and say you'll receive money. When you enter your PIN, you actually pay them.\n\nRule: you never need a PIN or QR scan to receive money.",
    "#upi #upiscam #scamalert #onlinefraud #digitalpayments",
    S("📲", "Enter your UPI PIN to receive the payment. If you ever hear that, it's a scam.",
      B(0, 1, BUB("buyer", "I've sent a request. Just enter your PIN to receive ₹5,000 😊", 60, color="r", typed=False),
        STAMP("scam", 400, 330, at=1.4))),
    S("🔐", "Here's the rule. Your UPI PIN is only for sending money. Never for receiving.",
      B(0, 1, VS(("PIN", "*send*", "money goes OUT", "g"), ("receive", "~no PIN~", "money comes IN", "r"), 60, size=150))),
    S("🛍️", "Scammers often pose as buyers on resale sites. They say they'll pay you, and send a collect request instead.",
      B(0, 1, FLOW([("🛍️", "fake buyer"), ("📩", "collect request"), ("🔢", "you enter PIN")], 60, step=.6), H("it's a *request to pay*", 520, 120, at=2.0))),
    S("💸", "When you approve it with your PIN, the money leaves your account, and goes to them.",
      B(0, 1, NUM(0, 5000, 60, "", prefix="−₹", label="your account", size=220, dur=1.0, color="r"), H("you *paid* them", 420, 150, at=1.2))),
    S("✅", "Remember: no PIN and no QR scan is needed to receive money. Ever.",
      B(0, 1, CHK(["PIN only to pay", "Never scan to receive", "Decline unknown requests"], 80, step=1.0))),
))

# 3
T.append(topic(
    "fake-customer-care-numbers", "The fake customer care number trap",
    ("☎️", "That helpline number", "on Google is fake", "r", "Fake <u>customer care</u> scams", ["search ads", "fake agents", "remote apps"]),
    "Searched \"bank customer care number\" and called the first result? Careful. ☎️\n\nScammers post fake helpline numbers on search results, maps listings and social media. The \"agent\" asks for card details, an OTP, or to install a screen-sharing app — and empties your account.\n\nOnly use numbers from the official app, website or the back of your card.",
    "#customercare #scamalert #bankfraud #onlinesafety #cybercrime",
    S("☎️", "Your refund is stuck, so you search for the customer care number and call the first result. That's the trap.",
      B(0, 1, BUB("search result", "📞 XYZ Bank Customer Care 24×7 · 98xxxxxxx", 60, typed=False), STAMP("fake", 380, 300, at=1.4))),
    S("📍", "Scammers post fake helpline numbers on search results, map listings and social media pages.",
      B(0, 1, TILES([("🔍", "search"), ("🗺️", "maps"), ("📱", "social")], 60, step=.4), H("fake numbers *everywhere*", 440, 120, at=1.4))),
    S("🎧", "The agent sounds professional. Then asks for card details, an OTP, or to install a screen sharing app.",
      B(0, 1, TILES([("💳", "card details"), ("🔢", "OTP"), ("🖥️", "screen-share app")], 60, step=.4), H("then the *ask*", 440, 150, at=1.4))),
    S("💸", "Once they have that, they can move money out of your account in minutes.",
      B(0, 1, FLOW([("📞", "fake agent"), ("🔢", "your OTP"), ("💸", "money gone")], 60, step=.6), H("gone in *minutes*", 520, 150, at=2.0))),
    S("✅", "Only use numbers from the official app, the official website, or the back of your card.",
      B(0, 1, CHK(["Official app or website", "Back of your card", "Never share OTP on calls"], 80, step=1.0))),
))

# 4
T.append(topic(
    "screen-sharing-app-scam", "Why you should never install a screen-sharing app for a stranger",
    ("🖥️", "\"Install this app", "so I can help\"", "r", "The <u>screen-sharing</u> scam", ["remote access", "OTP visible", "control"]),
    "\"Install this app so I can fix your problem.\" Don't. 🖥️\n\nScreen-sharing and remote-access apps let someone see — and sometimes control — your phone. Scammers posing as bank or support staff use them to watch you type passwords and read OTPs as they arrive.\n\nNever install remote apps because a caller asked you to.",
    "#screensharing #remoteaccess #scamalert #bankfraud #cybersecurity",
    S("🖥️", "Install this app so I can fix your problem. That one sentence has emptied a lot of bank accounts.",
      B(0, 1, BUB("caller · \"bank support\"", "Please download this app and share the code 🙂", 60, color="r", typed=False), H("*don't*", 420, 200, at=1.2))),
    S("👀", "Screen sharing and remote access apps let someone see your screen, and sometimes control your phone.",
      B(0, 1, VS(("you see", "*📱*", "your screen", "g"), ("they see", "~📱~", "the same screen", "r"), 60))),
    S("🔢", "So when an OTP arrives, or you type a password, they see it too.",
      B(0, 1, BUB("SMS", "Your OTP is 482915", 60, typed=False), EMO("👀", 320, 160, at=.8), H("they see *everything*", 560, 130, at=1.4))),
    S("💸", "Some apps even let them tap and type for you, and send money while you watch.",
      B(0, 1, FLOW([("🖥️", "remote app"), ("👆", "they control"), ("💸", "money out")], 60, step=.6), H("*remote control*", 520, 150, at=2.0))),
    S("✅", "Real banks won't ask you to install these. If you already did, uninstall it and call your bank from the official number.",
      B(0, 1, CHK(["Never install for a caller", "Uninstall if you did", "Call bank from official number"], 80, step=1.0))),
))

# 5
T.append(topic(
    "apk-file-scam", "The wedding invite that steals your money",
    ("📩", "\"Wedding invite.apk\"", "is not an invite", "r", "Fake <u>APK file</u> scams", ["APK", "permissions", "SMS access"]),
    "A WhatsApp message: \"Our wedding invitation 💐\" — attached file ends in .apk. Don't open it. 📩\n\nAn APK is an Android app. Scammers disguise malicious apps as invitations, bills or bank updates. Once installed, they can ask for permissions to read SMS (including OTPs) and more.\n\nOnly install apps from the Play Store. Never from a chat.",
    "#apk #android #malware #whatsappscam #cybersecurity",
    S("📩", "A WhatsApp message says, our wedding invitation. The file ends in dot A P K. Don't open it.",
      B(0, 1, BUB("unknown number", "Our wedding invitation 💐  📎 invitation.apk", 60, color="r", typed=False), STAMP("not an invite", 230, 330, at=1.4))),
    S("📱", "An APK isn't a photo or a PDF. It's an Android app, and installing it runs code on your phone.",
      B(0, 1, VS(("looks like", "^💌^", "an invitation", "a"), ("actually is", "~📱~", "an app", "r"), 60))),
    S("🎭", "Scammers disguise these apps as invitations, electricity bills, bank updates and traffic challans.",
      B(0, 1, TILES([("💌", "invites"), ("⚡", "bills"), ("🏦", "bank updates"), ("🚦", "challans")], 60, step=.4, size=210))),
    S("🔓", "Once installed, it may ask to read your SMS, including OTPs, and more. Then accounts can be drained.",
      B(0, 1, TERM(["permission: read SMS ✓", "permission: notifications ✓", "→ OTPs forwarded"], 60, title="malicious app"), H("~reads your OTPs~", 560, 130, at=3.0))),
    S("✅", "Only install apps from the Play Store. Never from a chat link or file.",
      B(0, 1, CHK(["Play Store only", "Don't open .apk files", "Keep \"unknown apps\" off"], 80, step=1.0))),
))

# 6
T.append(topic(
    "kyc-update-sms-scam", "The 'your KYC is expiring' SMS scam",
    ("⚠️", "\"Your account will be", "blocked today\"", "r", "Fake <u>KYC update</u> messages", ["urgency", "fake link", "details stolen"]),
    "\"Dear customer, your KYC has expired. Your account will be blocked today. Update here: link.\" ⚠️\n\nThat's a classic phishing SMS. The link opens a fake bank page that collects your login, card details and OTP. Banks don't block accounts through SMS links, and won't ask for OTPs or passwords this way.\n\nUpdate KYC only through your bank's official app or branch.",
    "#kyc #phishing #bankfraud #scamalert #smsscam",
    S("⚠️", "Dear customer, your KYC has expired. Your account will be blocked today. Update here. Sound familiar?",
      B(0, 1, BUB("SMS", "Your KYC has expired. A/c will be blocked today. Update: bit.ly/xyz", 60, color="r", typed=False), H("*sound familiar*?", 460, 140, at=1.2))),
    S("⏰", "The trick is urgency. Blocked today makes you act before you think.",
      B(0, 1, EMO("⏰", 40, 200), H("urgency = *red flag*", 330, 140, at=.4))),
    S("🎣", "The link opens a fake bank page that collects your login, card details and OTP.",
      B(0, 1, FLOW([("🔗", "SMS link"), ("🏦", "fake bank page"), ("🔑", "details stolen")], 60, step=.6), H("a *fake* bank page", 520, 130, at=2.0))),
    S("🏦", "Banks don't block accounts through SMS links, and never ask for OTPs or passwords this way.",
      B(0, 1, VS(("real bank", "*app / branch*", "official channels", "g"), ("scam", "~SMS link~", "urgent & short", "r"), 60, size=120))),
    S("✅", "Update KYC only through your bank's official app, website, or branch.",
      B(0, 1, CHK(["Ignore KYC links in SMS", "Use the official app", "Report the number"], 80, step=1.0))),
))

# 7
T.append(topic(
    "hi-mum-new-number-scam", "The 'Hi, this is my new number' scam",
    ("📱", "\"Hi, it's me.", "This is my new number\"", "r", "The <u>family emergency</u> scam", ["new number", "urgent money", "verify"]),
    "\"Hi Mum/Dad, my phone broke, this is my new number.\" 📱\n\nThen comes an urgent request: a bill to pay, a payment stuck, money needed right now. Scammers pretend to be a family member from a new number and rely on panic and love. Variations of this have been widely reported in many countries.\n\nCall the old number or ask a question only they would know.",
    "#scamalert #whatsappscam #familysafety #fraudawareness #cybersecurity",
    S("📱", "Hi Mum, my phone broke. This is my new number. That message has cost families a lot of money.",
      B(0, 1, BUB("unknown number", "Hi Mum, my phone broke 😩 this is my new number. Save it!", 60, color="r", typed=False), H("a *new number*?", 460, 140, at=1.2))),
    S("💸", "Then comes the urgent request. A bill to pay, a payment stuck, money needed right now.",
      B(0, 1, BUB("\"your child\"", "Can you pay this bill for me? I'll return it tomorrow, it's urgent 🙏", 60, color="r", typed=False),
        H("*urgent* money", 460, 150, at=1.2))),
    S("❤️", "It works because it uses panic and love. You want to help before you check.",
      B(0, 1, EMO("❤️", 40, 200), H("panic + love =|*no checking*", 330, 140, at=.4))),
    S("🌍", "Variations of this scam have been widely reported in many countries, often on WhatsApp.",
      B(0, 1, SCATTER("💬", [[160, 60], [380, 140], [620, 40], [840, 160], [270, 280], [700, 300]], 40, size=80), H("*worldwide*", 480, 160, at=1.2))),
    S("✅", "Before you pay, call their old number, or ask a question only they would know.",
      B(0, 1, CHK(["Call the old number", "Ask a family-only question", "Agree on a family code word"], 80, step=1.0))),
))

# 8
T.append(topic(
    "public-charging-usb-risk", "Is public USB charging safe?",
    ("🔌", "Free charging port.", "Free risk?", "a", "The <u>juice jacking</u> warning", ["data pins", "FBI warning", "own adapter"]),
    "Is that free USB charging port at the airport safe? 🔌\n\nUSB cables carry power and data. Security agencies, including the FBI in 2023, have warned that tampered public ports could be used to push malware or access data (\"juice jacking\"). Real-world cases are rare, but the fix is easy.\n\nUse your own adapter in a wall socket, or a power bank.",
    "#juicejacking #usb #travelsafety #cybersecurity #phonesafety",
    S("🔌", "Free USB charging at the airport. Convenient. But is it safe?",
      B(0, 1, EMO("🔌", 60, 220), H("free charging,|*free risk*?", 380, 140, at=.6))),
    S("🔀", "A USB cable carries two things. Power, and data. Your charger only needs the first one.",
      B(0, 1, VS(("power", "*⚡*", "what you want", "g"), ("data", "^🔁^", "also possible", "a"), 60))),
    S("⚠️", "Security agencies, including the FBI in twenty twenty three, warned that tampered public ports could be used to push malware or access data.",
      B(0, 1, CARD('<div class="lab">FBI, 2023</div><div style="margin-top:10px">Avoid free public charging stations; bring your own charger and USB cord.</div>', 60),
        H("\"*juice jacking*\"", 460, 140, at=1.2))),
    S("📊", "Real world cases are rare. But the fix is so easy, it's worth doing anyway.",
      B(0, 1, LAB("risk vs effort", 20), BARS([("Risk", 15, "a"), ("Effort to avoid", 5, "g")], 100, show=False), H("rare, but *easy to avoid*", 420, 120, at=1.4))),
    S("✅", "Use your own adapter in a wall socket, or carry a power bank. And if your phone asks to trust this device, say no.",
      B(0, 1, CHK(["Your own adapter + wall socket", "Carry a power bank", "Tap \"Don't trust\""], 80, step=1.0))),
))

# 9
T.append(topic(
    "public-wifi-safety", "What can someone see on public Wi-Fi?",
    ("📶", "Free café Wi-Fi:", "what can they see?", "a", "<u>Public Wi-Fi</u> explained", ["HTTPS", "fake hotspots", "VPN"]),
    "Using free café Wi-Fi — what can someone actually see? 📶\n\nThanks to HTTPS (the padlock), most sites encrypt what you send, so others on the network can't read your passwords. The bigger risks: fake hotspots with real-sounding names, and sites or apps without encryption.\n\nConnect to the official network, avoid banking on public Wi-Fi if unsure, and use mobile data for sensitive stuff.",
    "#publicwifi #wifi #vpn #cybersecurity #travelsafety",
    S("📶", "You connect to free café Wi-Fi. What can someone else on that network actually see?",
      B(0, 1, EMO("☕", 60, 220), H("what can *they* see?", 400, 140, at=.6))),
    S("🔒", "Good news: most sites use HTTPS. Your passwords and messages are encrypted, so others can't read them.",
      B(0, 1, TERM(["what others see: x9#Lq@2!vP0&…"], 60, title="HTTPS traffic"), H("*encrypted*", 360, 170, at=1.6))),
    S("🎭", "The bigger risk is fake hotspots. A network named Free Café WiFi might be someone's laptop.",
      B(0, 1, TOKS(["Cafe_Guest", "*FREE Cafe WiFi*", "Cafe_Staff"], 60, step=.4), STAMP("fake?", 380, 260, at=1.6), H("check the *real name*", 520, 130, at=2.0))),
    S("⚠️", "And sites or apps without encryption can still leak what you type.",
      B(0, 1, VS(("https://", "*🔒*", "encrypted", "g"), ("http://", "~🔓~", "readable", "r"), 60))),
    S("✅", "Ask staff for the real network name, and use mobile data for banking if you're unsure.",
      B(0, 1, CHK(["Confirm the network name", "Mobile data for banking", "Forget the network after"], 80, step=1.0))),
))

# 10
T.append(topic(
    "password-reuse-credential-stuffing", "Why reusing one password is dangerous",
    ("🔑", "One leaked password", "opens 10 accounts", "r", "How <u>credential stuffing</u> works", ["data breach", "bots", "reuse"]),
    "Using the same password everywhere? One leak can unlock all of it. 🔑\n\nWhen a website gets breached, email-password lists end up online. Attackers use bots to try those same combos on email, banking and shopping sites — that's credential stuffing. If you reused the password, they're in.\n\nUse unique passwords (a password manager helps) and turn on 2FA.",
    "#passwords #databreach #credentialstuffing #cybersecurity #2fa",
    S("🔑", "You use the same password everywhere. One small website gets hacked. Now all your accounts are at risk.",
      B(0, 1, EMO("🔑", 60, 220), H("one password,|~every account~", 380, 140, at=.6))),
    S("💥", "When a site is breached, lists of emails and passwords often end up online.",
      B(0, 1, TERM(["you@mail.com : sunshine123", "raj@mail.com : qwerty2020", "…millions more"], 60, title="leaked list"), H("leaked *lists*", 560, 150, at=3.0))),
    S("🤖", "Attackers use bots to try those same combos on email, banking and shopping sites. That's credential stuffing.",
      B(0, 1, FLOW([("📋", "leaked combo"), ("🤖", "bots try it"), ("🏦", "other sites")], 60, step=.6), H("*credential stuffing*", 520, 120, at=2.0))),
    S("🔓", "If you reused the password, they're in. No hacking skill needed.",
      B(0, 1, LAB("accounts at risk", 20), BARS([("Unique passwords", 10, "g"), ("One reused password", 95, "r")], 100, show=False), H("reuse = *open door*", 420, 140, at=1.4))),
    S("✅", "Use a different password for every site. A password manager makes that easy. And turn on 2FA.",
      B(0, 1, CHK(["Unique password per site", "Password manager", "2FA on important accounts"], 80, step=1.0))),
))

# 11
T.append(topic(
    "check-if-you-were-breached", "How to check if your email was leaked",
    ("🕵️", "Was your email", "in a data breach?", "a", "Check with <u>Have I Been Pwned</u>", ["breaches", "free check", "what to do"]),
    "Want to know if your email has appeared in a data breach? 🕵️\n\nHave I Been Pwned (haveibeenpwned.com), run by security researcher Troy Hunt, lets you check your email against billions of leaked records for free. If it shows up, it means your details were in a breach — not that you were hacked.\n\nChange that password everywhere you reused it, and turn on 2FA.",
    "#haveibeenpwned #databreach #cybersecurity #privacy #passwords",
    S("🕵️", "Your email has probably appeared in a data breach. Here's how to check, for free.",
      B(0, 1, EMO("🕵️", 60, 220), H("check it *free*", 400, 150, at=.6))),
    S("🔍", "The site is called Have I Been Pwned, run by security researcher Troy Hunt.",
      B(0, 1, CARD('<div style="font:700 50px Jakarta;text-align:center">haveibeenpwned.com</div>', 60), H("by *Troy Hunt*", 360, 150, at=1.0))),
    S("📧", "Type your email, and it checks it against billions of records from known breaches.",
      B(0, 1, NUM(0, 10, 60, " billion+", label="leaked accounts in its database", size=200, dur=1.2), H("known *breaches*", 420, 150, at=1.4))),
    S("⚠️", "If it shows up, it means your details were in a breach. Not necessarily that your account was hacked.",
      B(0, 1, BUB("result", "Oh no — pwned! Found in 4 data breaches", 60, color="r", typed=False), H("leaked ≠ *hacked*", 420, 150, at=1.2))),
    S("✅", "Change that password everywhere you reused it, and turn on two factor authentication.",
      B(0, 1, CHK(["Change reused passwords", "Turn on 2FA", "Check again every few months"], 80, step=1.0))),
))

# 12
T.append(topic(
    "deepfake-video-call-fraud", "The deepfake video call that cost $25 million",
    ("🎭", "Everyone on the call", "was fake", "r", "<u>Deepfake</u> video call fraud", ["fake CFO", "video call", "verify"]),
    "In 2024, an employee at engineering firm Arup's Hong Kong office joined a video call with the \"CFO\" and colleagues — and transferred about $25 million. Everyone else on the call was a deepfake. 🎭\n\nAI can now fake faces and voices convincingly in real time. If a call asks for money or secrets urgently, verify through a separate, known channel.\n\nSeeing is no longer believing.",
    "#deepfake #ai #fraud #cybersecurity #aisafety",
    S("🎭", "A video call with your boss and colleagues. You transfer money as asked. Everyone on the call was fake.",
      B(0, 1, TILES([("🧑‍💼", "\"CFO\""), ("👩‍💼", "\"colleague\""), ("👨‍💼", "\"colleague\"")], 60, step=.4), STAMP("deepfakes", 270, 330, at=1.6))),
    S("🏢", "This happened in twenty twenty four, at engineering firm Arup's Hong Kong office.",
      B(0, 1, EMO("🏢", 40, 200), H("a *real* case", 330, 150, at=.4), H("_Arup, Hong Kong, 2024_", 560, 90, at=1.0))),
    S("💸", "An employee joined a call with the CFO and colleagues, and transferred about twenty five million dollars.",
      B(0, 1, NUM(0, 25, 60, " million $", label="transferred", size=220, dur=1.2, color="r"), H("all on *one call*", 420, 140, at=1.4))),
    S("🤖", "AI can now fake faces and voices convincingly, even in real time.",
      B(0, 1, VS(("looks like", "*your boss*", "face + voice", "g"), ("actually", "~AI~", "deepfake", "r"), 60, size=150))),
    S("✅", "If any call asks for money or secrets urgently, verify through a separate channel you already know.",
      B(0, 1, CHK(["Verify on a known number", "Slow down urgent requests", "Use code words for big payments"], 80, step=1.0))),
))

# 13
T.append(topic(
    "fake-job-offer-scam", "How fake job offers steal your money",
    ("💼", "\"You're hired!\"", "Now pay the fee", "r", "Fake <u>job offer</u> scams", ["fake HR", "registration fee", "data theft"]),
    "\"Congratulations, you're selected! Pay ₹2,000 for registration and training.\" 💼\n\nFake job offers impersonate real companies, skip real interviews, and ask for fees, documents or bank details. Real employers don't charge you to get hired.\n\nCheck the company's official careers page and email domain before you send anything.",
    "#jobscam #fakejobs #scamalert #jobsearch #careers",
    S("💼", "Congratulations, you're selected! Just pay two thousand rupees for registration. Stop right there.",
      B(0, 1, BUB("\"HR\" · WhatsApp", "Congratulations! You're selected 🎉 Pay ₹2,000 registration fee to confirm.", 60, color="r", typed=False),
        STAMP("scam", 400, 330, at=1.4))),
    S("🏢", "Fake job offers often use the names of real, famous companies to look trustworthy.",
      B(0, 1, EMO("🏢", 40, 200), H("real company *names*", 330, 140, at=.4))),
    S("🚩", "Red flags: no real interview, very high pay for little work, and chats only on WhatsApp or Telegram.",
      B(0, 1, TILES([("🎤", "no interview"), ("💰", "too-high pay"), ("💬", "chat-only")], 60, step=.4), H("*red flags*", 440, 160, at=1.4))),
    S("💸", "Then they ask for a fee, your documents, or your bank details. Real employers don't charge you to get hired.",
      B(0, 1, VS(("real job", "*they pay you*", "", "g"), ("scam job", "~you pay them~", "", "r"), 60, size=110))),
    S("✅", "Check the company's official careers page, and make sure the email comes from the company's real domain.",
      B(0, 1, CHK(["Official careers page", "Real company email domain", "Never pay to get hired"], 80, step=1.0))),
))

# 14
T.append(topic(
    "pig-butchering-investment-scam", "The friendly stranger investment scam",
    ("🐷", "The friendly stranger", "with a crypto tip", "r", "How <u>pig butchering</u> scams work", ["trust", "fake profits", "can't withdraw"]),
    "A friendly stranger messages \"by mistake\", becomes a friend, then shares a \"sure-shot\" investment app. 🐷\n\nThis is often called a pig-butchering scam: build trust for weeks, show fake profits on a fake platform, encourage bigger deposits — then block withdrawals with endless \"tax\" or \"fees\". It's been reported globally, often involving crypto.\n\nNever invest on a platform recommended by someone you only know online.",
    "#cryptoscam #investmentscam #pigbutchering #scamalert #romancescam",
    S("🐷", "A friendly stranger texts you by mistake. Weeks later, they share an investment app. This is a well known scam.",
      B(0, 1, BUB("unknown", "Oh sorry, wrong number 😊 …but nice to meet you!", 60, typed=False), H("a *friendly* stranger", 440, 140, at=1.2))),
    S("🤝", "They build trust for days or weeks. Daily chats, photos, a successful lifestyle.",
      B(0, 1, TOKS(["day 1", "day 7", "day 21"], 60, step=.4), H("they build *trust*", 340, 140, at=1.4))),
    S("📈", "Then they share a secret investment tip, and a platform where your profits grow fast. The profits are fake.",
      B(0, 1, NUM(10000, 48000, 60, "", prefix="₹", label="your \"balance\"", size=220, dur=1.4), STAMP("fake numbers", 230, 330, at=1.8))),
    S("🔒", "When you try to withdraw, there's suddenly a tax, a fee, a freeze. Pay more to unlock. Then they vanish.",
      B(0, 1, FLOW([("💰", "withdraw"), ("🧾", "\"pay tax first\""), ("🕳️", "gone")], 60, step=.6), H("you ~can't withdraw~", 520, 130, at=2.0))),
    S("✅", "Never invest on a platform recommended by someone you only know online. Check the regulator's registration.",
      B(0, 1, CHK(["Online friend + investing = no", "Check regulator registration", "Test a small withdrawal first"], 80, step=1.0))),
))

# 15
T.append(topic(
    "app-permissions-check", "Why a torch app wants your contacts",
    ("🔦", "Why does a torch app", "want your contacts?", "a", "Check your <u>app permissions</u>", ["permissions", "data", "review"]),
    "Why would a flashlight app need your contacts, location and microphone? 🔦\n\nApps ask for permissions to access parts of your phone. Some need them; many don't. Extra permissions can mean extra data collected — or abused if the app is shady.\n\nOpen Settings → Privacy/Permissions and remove anything that doesn't make sense.",
    "#apppermissions #privacy #android #iphone #cybersecurity",
    S("🔦", "A torch app asks for your contacts, location and microphone. Why would it need that?",
      B(0, 1, TILES([("👥", "contacts"), ("📍", "location"), ("🎤", "microphone")], 60, step=.4), H("for a *torch*?", 440, 150, at=1.4))),
    S("🔐", "Apps ask for permissions to access parts of your phone. Some need them. Many don't.",
      B(0, 1, VS(("maps app", "*📍 ok*", "needs location", "g"), ("torch app", "~📍 why?~", "doesn't need it", "r"), 60, size=140))),
    S("📤", "Extra permissions can mean extra data collected about you, or abused if the app is shady.",
      B(0, 1, FLOW([("📱", "permission"), ("📊", "your data"), ("📤", "sent away")], 60, step=.6), H("extra *data*", 520, 160, at=2.0))),
    S("🔍", "Open settings, find privacy or permissions, and check which apps can use your camera, mic and location.",
      B(0, 1, FLOW([("⚙️", "settings"), ("🔐", "permissions"), ("📋", "review")], 60, step=.6), H("*review* them", 520, 150, at=2.0))),
    S("✅", "Remove anything that doesn't make sense, and delete apps you no longer use.",
      B(0, 1, CHK(["Remove odd permissions", "Location: only while using", "Delete unused apps"], 80, step=1.0))),
))

# 16
T.append(topic(
    "why-updates-matter", "Why you should stop ignoring updates",
    ("🔄", "That \"Update now\" button", "is protection", "g", "Why <u>updates</u> matter", ["patches", "vulnerabilities", "auto-update"]),
    "Always tapping \"Remind me later\" on updates? 🔄\n\nMany updates fix security holes (vulnerabilities). Once a fix is published, attackers can study what changed and target people who haven't updated yet. Outdated phones, browsers and apps are some of the easiest targets.\n\nTurn on automatic updates and restart when asked.",
    "#softwareupdate #cybersecurity #patch #android #iphone",
    S("🔄", "You keep tapping remind me later on updates. Here's why that's risky.",
      B(0, 1, BUB("system", "Update available · Remind me later", 60, typed=False), H("*remind me later*", 420, 140, at=1.0))),
    S("🕳️", "Many updates fix security holes, called vulnerabilities, that attackers could use to get in.",
      B(0, 1, EMO("🕳️", 40, 200), H("updates *fix holes*", 330, 140, at=.4))),
    S("🔍", "Once a fix is published, attackers can study what changed, and target people who haven't updated.",
      B(0, 1, FLOW([("🛠️", "fix released"), ("🔍", "attackers study it"), ("🎯", "target the slow")], 60, step=.6), H("the race *starts*", 520, 140, at=2.0))),
    S("🎯", "Outdated phones, browsers and apps are some of the easiest targets.",
      B(0, 1, LAB("risk", 20), BARS([("Updated", 15, "g"), ("Months behind", 80, "r")], 100, show=False), H("old = *easy target*", 420, 140, at=1.4))),
    S("✅", "Turn on automatic updates, and restart your phone when it asks.",
      B(0, 1, CHK(["Auto-updates on", "Update the browser too", "Restart when asked"], 80, step=1.0))),
))

# 17
T.append(topic(
    "instagram-account-takeover-dm", "The DM that steals Instagram accounts",
    ("📩", "\"Vote for me 🙏\"", "steals your account", "r", "Instagram <u>account takeover</u> DMs", ["friend's account", "login code", "locked out"]),
    "A DM from a friend: \"Can you vote for me in a contest? I'll send a link 🙏\" 📩\n\nIt's often a hacked account. The \"link\" or \"code\" they ask you to forward is actually a login or recovery code for YOUR account. Share it, and you're locked out — then your account messages your friends.\n\nNever share codes sent to your phone or email. Turn on 2FA.",
    "#instagram #accounthacked #socialmediasafety #scamalert #2fa",
    S("📩", "Your friend DMs you. Can you vote for me in a contest? I'm sending you a code. Careful.",
      B(0, 1, BUB("your friend", "Hey! Can you vote for me? I'll send a code to your number, just send it back 🙏", 60, color="r", typed=False),
        H("from a *friend*?", 460, 140, at=1.2))),
    S("🎭", "Often, your friend's account has already been hacked. The scammer is using it to message you.",
      B(0, 1, EMO("🎭", 40, 200), H("it's *not* your friend", 330, 130, at=.4))),
    S("🔢", "The code you receive isn't a voting code. It's a login or recovery code for your own account.",
      B(0, 1, BUB("SMS", "Your Instagram code is 482 915. Don't share it.", 60, typed=False), STAMP("your login", 300, 280, at=1.2))),
    S("🔒", "Send it, and they change your password. You're locked out, and your account starts messaging your friends.",
      B(0, 1, FLOW([("🔢", "you share code"), ("🔒", "locked out"), ("📩", "your friends next")], 60, step=.6), H("it *spreads*", 520, 160, at=2.0))),
    S("✅", "Never share codes sent to your phone or email, with anyone. And turn on two factor authentication.",
      B(0, 1, CHK(["Never share login codes", "Turn on 2FA", "Call your friend to check"], 80, step=1.0))),
))

# 18
T.append(topic(
    "atm-skimmer-check", "How to spot an ATM card skimmer",
    ("🏧", "That ATM might be", "copying your card", "a", "Spot a <u>card skimmer</u>", ["skimmer", "hidden camera", "cover PIN"]),
    "An ATM can look normal and still be copying your card. 🏧\n\nCriminals fit card skimmers over the card slot to copy card data, and hidden cameras or fake keypads to capture your PIN. Wiggle the card slot, look for anything loose or bulky, and always cover the keypad.\n\nUse ATMs inside bank branches when you can, and turn on transaction alerts.",
    "#atm #skimming #bankfraud #cardsafety #travelsafety",
    S("🏧", "An ATM can look completely normal, and still be copying your card.",
      B(0, 1, EMO("🏧", 60, 220), H("looks *normal*", 400, 150, at=.6))),
    S("💳", "Criminals fit a skimmer over the card slot. It reads your card data as you insert it.",
      B(0, 1, FLOW([("💳", "your card"), ("📟", "skimmer"), ("💾", "data copied")], 60, step=.6), H("a *skimmer*", 520, 160, at=2.0))),
    S("📷", "A hidden camera or a fake keypad overlay captures your PIN.",
      B(0, 1, TILES([("📷", "tiny camera"), ("⌨️", "fake keypad")], 60, step=.5, size=250), H("they need your *PIN* too", 440, 120, at=1.4))),
    S("🔍", "Before you insert your card, wiggle the slot. Look for anything loose, bulky or a different colour.",
      B(0, 1, CHK(["Wiggle the card slot", "Look for loose parts", "Check above the keypad"], 80, step=1.0))),
    S("✋", "Always cover the keypad with your hand. Use ATMs inside bank branches, and turn on transaction alerts.",
      B(0, 1, EMO("✋", 40, 200), H("*cover* your PIN", 330, 150, at=.4), H("_+ SMS alerts on every transaction_", 560, 80, at=1.0))),
))

# 19
T.append(topic(
    "fake-shopping-sites", "How to spot a fake shopping website",
    ("🛍️", "90% off iPhones?", "It's a fake store", "r", "Spot a <u>fake shopping site</u>", ["too cheap", "new domain", "prepaid only"]),
    "\"iPhone at 90% off, today only!\" 🛍️\n\nFake shopping sites copy real brand designs, run ads on social media, and offer impossible discounts. Red flags: brand-new or odd web address, prepaid-only payment, no real contact details, and reviews that look copied.\n\nIf the deal is unbelievable, believe that.",
    "#onlineshopping #fakewebsite #scamalert #ecommerce #shoppingtips",
    S("🛍️", "An ad says iPhone at ninety percent off, today only. Here's how to spot the fake store behind it.",
      B(0, 1, NUM(0, 90, 60, "% OFF", label="\"today only\"", size=240, dur=1.0, color="r"), STAMP("too good", 300, 330, at=1.4))),
    S("🎨", "Fake shopping sites copy real brand logos and designs, and run ads on social media.",
      B(0, 1, VS(("real store", "*🛒*", "", "g"), ("fake copy", "~🛒~", "same look", "r"), 60))),
    S("🚩", "Red flags: a strange or brand new web address, and prepaid only payment with no cash on delivery.",
      B(0, 1, TILES([("🌐", "odd address"), ("💳", "prepaid only"), ("📞", "no contact")], 60, step=.4), H("*red flags*", 440, 160, at=1.4))),
    S("⭐", "And reviews that all sound the same, or are copied from other sites.",
      B(0, 1, BUB("reviews", "⭐⭐⭐⭐⭐ Best product! · ⭐⭐⭐⭐⭐ Best product!!", 60, typed=False), H("*copy-paste* reviews", 440, 130, at=1.2))),
    S("✅", "If the deal is unbelievable, believe that. Buy from official stores or apps you already trust.",
      B(0, 1, CHK(["Check the web address", "Prefer COD / trusted apps", "Search \"site name + scam\""], 80, step=1.0))),
))

# 20
T.append(topic(
    "fake-delivery-sms", "The 'your parcel is on hold' SMS",
    ("📦", "\"Parcel on hold.", "Pay ₹25 to release\"", "r", "Fake <u>delivery SMS</u> scams", ["small fee", "fake link", "card stolen"]),
    "\"Your parcel is on hold due to incomplete address. Pay ₹25 to reschedule: link.\" 📦\n\nThe small fee is bait. The link opens a fake courier page that collects your card details and OTP — and then charges much more. This scam has been reported widely, using names of real courier and postal services.\n\nTrack parcels only in the official app or the seller's website.",
    "#deliveryscam #smsscam #phishing #scamalert #onlineshopping",
    S("📦", "Your parcel is on hold. Pay twenty five rupees to reschedule. It looks harmless. It isn't.",
      B(0, 1, BUB("SMS · \"India Post\"", "Parcel on hold: incomplete address. Pay ₹25 to reschedule: bit.ly/xyz", 60, color="r", typed=False),
        H("*just ₹25*?", 460, 150, at=1.2))),
    S("🪝", "The small fee is the bait. Nobody thinks twice about twenty five rupees.",
      B(0, 1, EMO("🪝", 40, 200), H("small fee =|*the hook*", 330, 140, at=.4))),
    S("🎣", "The link opens a fake courier page that asks for your card details and OTP.",
      B(0, 1, FLOW([("🔗", "SMS link"), ("📦", "fake courier page"), ("💳", "card + OTP")], 60, step=.6), H("a *fake* page", 520, 150, at=2.0))),
    S("💸", "Then they charge much more than twenty five rupees, or save your card for later.",
      B(0, 1, VS(("you think", "*₹25*", "", "g"), ("they take", "~₹25,000~", "", "r"), 60, size=140))),
    S("✅", "Track parcels only in the official courier app, or on the website where you bought it.",
      B(0, 1, CHK(["Ignore payment links in SMS", "Track in official apps", "Report the message"], 80, step=1.0))),
))

# 21
T.append(topic(
    "what-to-do-if-scammed", "What to do in the first hour after a scam",
    ("🚨", "Got scammed?", "Do this in the first hour", "r", "Your <u>scam emergency</u> checklist", ["1930", "block cards", "passwords"]),
    "Lost money to a scam? Speed matters. 🚨\n\n1) In India, call 1930 or report at cybercrime.gov.in as fast as possible — quick reports give the best chance of freezing money. 2) Call your bank to block cards/UPI. 3) Change passwords and log out other devices. 4) Save screenshots, numbers and transaction IDs.\n\nShare this checklist — someone you know will need it.",
    "#cybercrime #scamhelp #1930 #bankfraud #scamalert",
    S("🚨", "You realise you've been scammed. What you do in the first hour matters most.",
      B(0, 1, NUM(0, 60, 60, " min", label="act within", size=240, dur=1.0, color="r"), H("the *first hour*", 420, 150, at=1.2))),
    S("📞", "One. In India, call nineteen thirty, or report at cybercrime dot gov dot in, as fast as you can.",
      B(0, 1, H("*1930*", 60, 240), LAB("cybercrime.gov.in", 330, at=.4), H("report *fast*", 420, 150, at=1.0))),
    S("⏱️", "Quick reports give the best chance of stopping or freezing the money before it moves further.",
      B(0, 1, LAB("chance to freeze money", 20), BARS([("Within 1 hour", 90, "g"), ("Next day", 40, "a"), ("A week later", 10, "r")], 100, show=False),
        H("*speed* matters", 520, 150, at=1.4), H("_illustrative_", 690, 70, at=1.8))),
    S("🏦", "Two. Call your bank to block cards and UPI. Three. Change passwords, and log out of other devices.",
      B(0, 1, CHK(["Block cards & UPI", "Change passwords", "Log out other devices"], 80, step=1.0))),
    S("📸", "Four. Save screenshots, phone numbers and transaction IDs. Then share this with someone who might need it.",
      B(0, 1, TILES([("📸", "screenshots"), ("📞", "numbers"), ("🧾", "transaction IDs")], 60, step=.4), H("save the *evidence*", 440, 140, at=1.4))),
))

TOPICS = T
assert len(TOPICS) == 21
