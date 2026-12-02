"""Learn AI Daily — Your Data & Privacy: 21 hand-written reels, finance-blue theme.

How everyday tech collects data, and practical settings to protect it. Menu names vary by app/phone version.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="finance-blue", header="LEARN AI DAILY · YOUR DATA & PRIVACY", end_tag="PRIVACY, EXPLAINED",
              end_line="Follow Learn AI Daily for one privacy tip every day.")
CTA_TAGS = "#learnai #privacy #dataprivacy"
NOTE = "\n\nSetting names can vary by app and phone version."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "photos-hide-your-location", "Your photos may reveal where you live",
    ("📍", "Your photo knows", "where you took it", "r", "Photo <u>location data</u>", ["EXIF", "GPS", "strip it"]),
    "Photos can carry hidden information called metadata (EXIF), which may include the exact GPS location where they were taken. 📍\n\nMany social apps remove this when you post, but sending original files (as documents, via email or cloud links) may keep it. To protect yourself: turn off location tagging in your camera settings, or remove location when sharing — both iPhone and Android offer an option in the share or photo-info screen.",
    "#privacy #photos #exif #safety #techtips",
    S("📍", "A photo you share could reveal exactly where you live. Without you knowing.",
      B(0, 1, EMO("📍", 60, 220), H("hidden *location*", 400, 150, at=.6))),
    S("🏷️", "Photos carry hidden data called EXIF. Camera, time, and often GPS location.",
      B(0, 1, TERM(["Camera: Phone", "Date: 02 Dec, 08:14", "GPS: 23.02 N, 72.57 E"], 60, title="photo info"), H("hidden *metadata*", 420, 150, at=2.0))),
    S("📤", "Many social apps remove it when you post. But sending the original file may keep it.",
      B(0, 1, VS(("social post", "*usually stripped*", "", "g"), ("original file", "^may keep it^", "docs, email, links", "a"), 60, size=110))),
    S("📷", "Turn off location tagging in your camera settings if you don't need it.",
      B(0, 1, EMO("📷", 40, 200), H("camera location *off*", 330, 140, at=.4))),
    S("✅", "Or remove location when sharing. iPhone and Android both have an option for this.",
      B(0, 1, CHK(["Photos may hold GPS", "Camera location off", "Remove location when sharing"], 80, step=1.0))),
))

# 2
T.append(topic(
    "third-party-cookies-explained", "How ads follow you from site to site",
    ("🍪", "Why ads", "follow you", "g", "<u>Third-party cookies</u>", ["tracking", "ad networks", "clear & block"]),
    "Looked at shoes once and now see shoe ads everywhere? 🍪\n\nWebsites store small files called cookies. First-party cookies (from the site you're on) remember logins and carts. Third-party cookies come from ad and tracking companies embedded across many sites — letting them recognise you as you browse and build an interest profile. Many browsers now block or limit them. You can also clear cookies and use tracking protection settings.",
    "#cookies #privacy #ads #browser #techtips",
    S("🍪", "You look at shoes once, and now shoe ads follow you everywhere. Here's how.",
      B(0, 1, EMO("👟", 60, 220), H("ads that *follow* you", 400, 140, at=.6))),
    S("📁", "Websites store small files called cookies in your browser.",
      B(0, 1, EMO("🍪", 40, 200), H("small *files*", 330, 160, at=.4))),
    S("🏠", "First party cookies come from the site you're on. They remember your login and cart.",
      B(0, 1, VS(("first-party", "*helpful*", "login, cart", "g"), ("third-party", "^tracking^", "ad networks", "a"), 60, size=130))),
    S("🕸️", "Third party cookies come from ad companies embedded on many sites. They recognise you as you browse.",
      B(0, 1, FLOW([("🛒", "site A"), ("📰", "site B"), ("👤", "your profile")], 60, step=.6), H("you're *followed*", 520, 150, at=2.0))),
    S("✅", "Many browsers now limit them. You can also clear cookies, and turn on tracking protection.",
      B(0, 1, CHK(["Clear cookies", "Block third-party cookies", "Tracking protection on"], 80, step=1.0))),
))

# 3
T.append(topic(
    "browser-fingerprinting", "How websites recognise you without cookies",
    ("🖐️", "Tracked without", "cookies", "a", "Browser <u>fingerprinting</u>", ["device details", "unique combo", "harder to block"]),
    "Even without cookies, websites can sometimes recognise your browser. 🖐️\n\nThis is called fingerprinting. A site can check details like your screen size, fonts, time zone, language, browser version and graphics card behaviour. Each detail is common — but the combination can be surprisingly unique. Some browsers include anti-fingerprinting protections, and keeping your browser updated helps.",
    "#privacy #browser #tracking #cybersecurity #techtips",
    S("🖐️", "You cleared your cookies. Some websites can still recognise you. It's called fingerprinting.",
      B(0, 1, EMO("🖐️", 60, 220), H("a browser *fingerprint*", 400, 130, at=.6))),
    S("🔍", "A site can check details like your screen size, fonts, time zone, language, and browser version.",
      B(0, 1, TILES([("🖥️", "screen size"), ("🔤", "fonts"), ("🕐", "time zone")], 60, step=.4), H("*small* details", 440, 150, at=1.4))),
    S("🧩", "Each detail is common. But together, the combination can be surprisingly unique.",
      B(0, 1, VS(("one detail", "*common*", "", "g"), ("all combined", "^unique^", "", "a"), 60, size=140))),
    S("🍪", "Unlike cookies, there's nothing simple to delete.",
      B(0, 1, EMO("🍪", 40, 200), H("*nothing* to clear", 330, 150, at=.4))),
    S("🛡️", "Some browsers include anti fingerprinting protection. And keeping your browser updated helps.",
      B(0, 1, CHK(["Combination = fingerprint", "Hard to clear", "Use privacy protections"], 80, step=1.0))),
))

# 4
T.append(topic(
    "dpdp-act-india", "India's data protection law, explained simply",
    ("🇮🇳", "India's data", "protection law", "g", "The <u>DPDP Act</u>", ["consent", "your rights", "penalties"]),
    "India's Digital Personal Data Protection (DPDP) Act, 2023 sets rules for how organisations handle people's digital personal data. 🇮🇳\n\nIn general, companies need a valid reason — often your consent — to use your data, and must explain clearly why. You get rights such as accessing a summary of your data, correcting it and asking for it to be erased, plus a way to raise complaints. A Data Protection Board can impose large penalties. Its detailed rules are being phased in. (This is general information, not legal advice.)",
    "#dpdp #dataprotection #india #privacy #law",
    S("🇮🇳", "India has a law for how companies handle your digital personal data. It's called the DPDP Act.",
      B(0, 1, LAB("digital personal data protection", 40), H("*2023*", 100, 260), H("the *DPDP* Act", 420, 150, at=1.0))),
    S("✍️", "In general, companies need a valid reason, often your consent, to use your data. And must explain why.",
      B(0, 1, EMO("✍️", 40, 200), H("*consent* & purpose", 330, 140, at=.4))),
    S("🙋", "You get rights. To access a summary of your data, correct it, and ask for it to be erased.",
      B(0, 1, TILES([("👀", "access"), ("✏️", "correct"), ("🗑️", "erase")], 60, step=.4), H("your *rights*", 440, 160, at=1.4))),
    S("⚖️", "A Data Protection Board can impose large penalties on organisations that break the rules.",
      B(0, 1, EMO("⚖️", 40, 200), H("big *penalties*", 330, 150, at=.4))),
    S("📅", "Its detailed rules are being phased in. This is general info, not legal advice.",
      B(0, 1, CHK(["Consent & purpose", "Access, correct, erase", "Being phased in"], 80, step=1.0))),
))

# 5
T.append(topic(
    "what-are-passkeys", "Passkeys: logging in without passwords",
    ("🔑", "No more", "passwords?", "g", "<u>Passkeys</u> explained", ["device key", "fingerprint/face", "phish-proof"]),
    "Passkeys let you sign in without typing a password. 🔑\n\nWhen you create a passkey, your device makes a pair of cryptographic keys: a public key stored by the website, and a private key that stays on your device (or your password manager). To log in, you unlock with your fingerprint, face or PIN, and the device proves it has the private key. There's no password to steal or reuse, and passkeys only work on the real website — making them resistant to phishing.",
    "#passkeys #cybersecurity #passwords #google #techtips",
    S("🔑", "What if you never had to type a password again? That's what passkeys do.",
      B(0, 1, EMO("🔑", 60, 220), H("no more *passwords*", 400, 140, at=.6))),
    S("🔐", "Your device creates two linked keys. A public key goes to the website. A private key stays with you.",
      B(0, 1, VS(("website keeps", "*public key*", "", "g"), ("you keep", "*private key*", "on device", "g"), 60, size=125))),
    S("👆", "To log in, unlock with your fingerprint, face, or PIN. Your device proves it has the private key.",
      B(0, 1, FLOW([("🌐", "site asks"), ("👆", "you unlock"), ("✅", "device proves")], 60, step=.6), H("*no* typing", 520, 160, at=2.0))),
    S("🎣", "There's no password to steal or reuse. And passkeys only work on the real site, so they resist phishing.",
      B(0, 1, TILES([("🔓", "nothing to steal"), ("🎣", "phish-resistant"), ("⚡", "faster")], 60, step=.4))),
    S("✅", "Many big apps support them now. Look for create a passkey in your account security settings.",
      B(0, 1, CHK(["Key pair, not password", "Unlock with biometrics", "Turn it on where offered"], 80, step=1.0))),
))

# 6
T.append(topic(
    "why-use-a-password-manager", "Why a password manager beats your memory",
    ("🗝️", "One password", "to rule them all", "g", "<u>Password managers</u>", ["unique passwords", "autofill", "strong master"]),
    "Most people reuse passwords because remembering dozens is impossible. 🗝️\n\nA password manager creates and stores a strong, unique password for every account, locked behind one strong master password (plus 2FA). It autofills on the correct sites — which can also help you notice fake look-alike sites, because it won't autofill there. Built-in options exist in Google, Apple and major browsers, plus dedicated apps.",
    "#passwordmanager #cybersecurity #passwords #privacy #techtips",
    S("🗝️", "Most people use the same password everywhere. One leak, and every account is at risk.",
      B(0, 1, EMO("🗝️", 60, 220), H("one leak, *all* accounts", 400, 130, at=.6))),
    S("🗄️", "A password manager creates and stores a strong, unique password for every account.",
      B(0, 1, TERM(["bank:   x9#Lq2!vRt", "email:  p@7Mn3$kWz", "shop:   T4!gZ8qr#e"], 60, title="vault"), H("*unique* everywhere", 420, 140, at=2.0))),
    S("🔐", "All locked behind one strong master password. Plus two factor authentication.",
      B(0, 1, VS(("you remember", "*1 password*", "", "g"), ("it remembers", "*all the rest*", "", "g"), 60, size=125))),
    S("🎣", "It autofills only on the real site. If it doesn't autofill, that's a warning sign of a fake site.",
      B(0, 1, EMO("🎣", 40, 200), H("spots *fake* sites", 330, 150, at=.4))),
    S("✅", "Google, Apple, and major browsers have built in ones. Dedicated apps exist too.",
      B(0, 1, CHK(["Unique passwords", "Strong master + 2FA", "Autofill on real sites"], 80, step=1.0))),
))

# 7
T.append(topic(
    "masked-aadhaar", "Share a masked Aadhaar instead",
    ("🪪", "Don't share your", "full Aadhaar", "g", "<u>Masked Aadhaar</u>", ["last 4 digits", "UIDAI", "safer copies"]),
    "You don't always need to share your full Aadhaar number. 🪪\n\nA masked Aadhaar shows only the last four digits of your number, with the first eight hidden. You can download it from the official UIDAI website or app by choosing the masked option. Many places that just need ID verification can accept it. Also: write the purpose and date on any photocopy you hand over.",
    "#aadhaar #privacy #india #uidai #safety",
    S("🪪", "Every hotel, shop and form asks for an Aadhaar copy. You may not need to share the full number.",
      B(0, 1, EMO("🪪", 60, 220), H("share *less*", 400, 160, at=.6))),
    S("🙈", "A masked Aadhaar shows only the last four digits. The first eight are hidden.",
      B(0, 1, H("XXXX XXXX *1234*", 60, 150), LAB("only last 4 digits visible", 300, at=.6))),
    S("⬇️", "Download it from the official UIDAI website or app, by choosing the masked option.",
      B(0, 1, FLOW([("🏛️", "UIDAI site / app"), ("☑️", "masked option"), ("📄", "download")], 60, step=.6), H("*official* source only", 520, 130, at=2.0))),
    S("✅", "Many places that just need ID verification can accept it.",
      B(0, 1, VS(("full copy", "^12 digits^", "more exposed", "a"), ("masked", "*4 digits*", "safer", "g"), 60, size=140))),
    S("✍️", "Tip: on any photocopy you give, write the purpose and date across it.",
      B(0, 1, CHK(["Use masked Aadhaar", "Only from UIDAI", "Write purpose on copies"], 80, step=1.0))),
))

# 8
T.append(topic(
    "lock-aadhaar-biometrics", "Lock your Aadhaar fingerprints with one setting",
    ("🔒", "Lock your", "Aadhaar biometrics", "g", "Aadhaar <u>biometric lock</u>", ["UIDAI / mAadhaar", "unlock when needed", "extra safety"]),
    "You can lock your Aadhaar biometrics so they can't be used for authentication without your permission. 🔒\n\nThrough the official UIDAI website or the mAadhaar app, you can lock fingerprint, iris and face authentication. When you need them (for example, for a bank or SIM verification), you can temporarily unlock, then lock again. It's an extra layer of protection against biometric misuse.",
    "#aadhaar #biometrics #privacy #india #cybersafety",
    S("🔒", "Your Aadhaar fingerprints can be locked, so nobody can use them without your permission.",
      B(0, 1, EMO("🔒", 60, 220), H("lock your *biometrics*", 400, 140, at=.6))),
    S("🏛️", "Use the official UIDAI website, or the m Aadhaar app.",
      B(0, 1, VS(("website", "*UIDAI*", "official", "g"), ("app", "*mAadhaar*", "official", "g"), 60, size=140))),
    S("👆", "You can lock fingerprint, iris and face authentication.",
      B(0, 1, TILES([("👆", "fingerprint"), ("👁️", "iris"), ("🙂", "face")], 60, step=.4), H("*locked*", 440, 170, at=1.4))),
    S("🔓", "Need it for a bank or SIM verification? Unlock temporarily, then lock again.",
      B(0, 1, FLOW([("🔓", "unlock"), ("🏦", "verify"), ("🔒", "lock again")], 60, step=.6), H("*you* control it", 520, 150, at=2.0))),
    S("✅", "An extra layer of protection, against biometric misuse.",
      B(0, 1, CHK(["Official UIDAI / mAadhaar", "Lock biometrics", "Unlock only when needed"], 80, step=1.0))),
))

# 9
T.append(topic(
    "whatsapp-privacy-settings", "5 WhatsApp privacy settings to change today",
    ("💬", "WhatsApp privacy", "settings to change", "g", "<u>WhatsApp</u> privacy checkup", ["last seen", "groups", "unknown callers"]),
    "A few WhatsApp settings can make a big privacy difference. 💬\n\nIn Settings → Privacy: choose who can see your last seen, online status, profile photo and about (e.g. My Contacts). Change \"Groups\" so random people can't add you. Turn on \"Silence unknown callers\" in Calls. And enable Two-step verification (in Account) to add a PIN to your account.",
    "#whatsapp #privacy #whatsapptips #safety #techtips",
    S("💬", "Five WhatsApp settings most people never change. But should.",
      B(0, 1, EMO("💬", 60, 220), H("*5* quick settings", 400, 150, at=.6))),
    S("👀", "One and two: set last seen, online, and profile photo to my contacts. Or nobody.",
      B(0, 1, TILES([("🕐", "last seen"), ("🟢", "online"), ("🖼️", "profile photo")], 60, step=.4), H("*My Contacts*", 440, 150, at=1.4))),
    S("👥", "Three: change who can add you to groups. Stop random people adding you.",
      B(0, 1, VS(("everyone", "^random groups^", "", "a"), ("my contacts", "*fewer spam groups*", "", "g"), 60, size=110))),
    S("📵", "Four: turn on silence unknown callers, in call settings.",
      B(0, 1, EMO("📵", 40, 200), H("silence *unknown*", 330, 150, at=.4))),
    S("🔢", "Five: enable two step verification. It adds a PIN to your account.",
      B(0, 1, CHK(["Last seen & photo", "Groups: My Contacts", "Silence unknown", "Two-step verification"], 80, step=.8))),
))

# 10
T.append(topic(
    "why-free-apps-are-free", "If the app is free, how does it make money?",
    ("💸", "Free app?", "Here's the catch", "a", "How <u>free apps</u> earn", ["ads", "data", "subscriptions"]),
    "Free apps still need to pay their bills. 💸\n\nMany earn from advertising — and ads pay more when they're targeted, so apps collect data about your interests, location and behaviour. Others use in-app purchases or subscriptions. That's not always bad, but it's why it's worth checking an app's privacy label (App Store) or Data safety section (Play Store) before installing.",
    "#apps #privacy #ads #business #techtips",
    S("💸", "Millions of apps are free. Servers, staff and updates aren't. So who's paying?",
      B(0, 1, EMO("💸", 60, 220), H("who *pays*?", 400, 170, at=.6))),
    S("📢", "Many earn from advertising. And targeted ads pay more.",
      B(0, 1, FLOW([("📱", "you use app"), ("📊", "data collected"), ("📢", "targeted ads")], 60, step=.6), H("the *ad* model", 520, 160, at=2.0))),
    S("📍", "So apps may collect data about your interests, location, and behaviour.",
      B(0, 1, TILES([("❤️", "interests"), ("📍", "location"), ("👆", "behaviour")], 60, step=.4), H("what they *collect*", 440, 150, at=1.4))),
    S("💎", "Others earn from in app purchases, or subscriptions.",
      B(0, 1, VS(("ads", "*your attention*", "+ data", "g"), ("subscriptions", "*your money*", "", "g"), 60, size=125))),
    S("🔍", "Before installing, check the app's privacy label, or Data safety section in the Play Store.",
      B(0, 1, CHK(["Ads use your data", "Check privacy labels", "Install only what you need"], 80, step=1.0))),
))

# 11
T.append(topic(
    "is-your-smart-speaker-listening", "Is your smart speaker always listening?",
    ("🔊", "Is it always", "listening?", "g", "<u>Smart speakers</u> & privacy", ["wake word", "local check", "mute button"]),
    "Smart speakers listen for their wake word (like \"Alexa\" or \"Hey Google\"), but they're designed to process that locally on the device. 🔊\n\nOnly after hearing the wake word do they start recording and sending your request to the cloud. Accidental activations can happen. To stay in control: use the physical mute button, review and delete voice history in the app, and turn on auto-delete if available.",
    "#smartspeaker #alexa #googlehome #privacy #smarthome",
    S("🔊", "Is your smart speaker recording everything you say? Here's how it actually works.",
      B(0, 1, EMO("🔊", 60, 220), H("always *recording*?", 400, 140, at=.6))),
    S("👂", "It listens for its wake word, like Alexa, or Hey Google. That check is designed to happen on the device.",
      B(0, 1, BUB("you", "Alexa, what's the weather?", 60), H("the *wake word*", 420, 150, at=1.0))),
    S("☁️", "Only after it hears the wake word does it record your request, and send it to the cloud.",
      B(0, 1, VS(("before wake word", "*local only*", "", "g"), ("after", "*sent to cloud*", "your request", "g"), 60, size=115))),
    S("😬", "But accidental activations happen, when it mishears something similar.",
      B(0, 1, EMO("😬", 40, 200), H("*accidental* triggers", 330, 140, at=.4))),
    S("✅", "Use the mute button. Review and delete voice history in the app. Turn on auto delete.",
      B(0, 1, CHK(["Physical mute button", "Review voice history", "Turn on auto-delete"], 80, step=1.0))),
))

# 12
T.append(topic(
    "what-a-vpn-does-and-doesnt", "What a VPN does, and what it doesn't",
    ("🛡️", "VPN: what it", "really does", "g", "<u>VPNs</u> explained", ["encrypted tunnel", "hides IP", "not invisible"]),
    "A VPN creates an encrypted tunnel between your device and the VPN company's server. 🛡️\n\nIt hides your browsing from the local network (like public Wi-Fi) and from your internet provider, and websites see the VPN's IP address instead of yours. But it doesn't make you anonymous: if you log in to accounts, sites still know it's you, and the VPN company can see your traffic — so choose a trustworthy one. Free VPNs may make money from your data.",
    "#vpn #privacy #cybersecurity #wifi #techtips",
    S("🛡️", "VPN ads promise total privacy. Here's what a VPN really does, and doesn't do.",
      B(0, 1, EMO("🛡️", 60, 220), H("the *real* story", 400, 150, at=.6))),
    S("🚇", "A VPN creates an encrypted tunnel, from your device to the VPN company's server.",
      B(0, 1, FLOW([("📱", "you"), ("🚇", "encrypted tunnel"), ("🖥️", "VPN server")], 60, step=.6), H("a private *tunnel*", 520, 150, at=2.0))),
    S("👁️", "It hides your browsing from the local network and your internet provider. Sites see the VPN's address, not yours.",
      B(0, 1, TILES([("📶", "public Wi-Fi"), ("🏢", "internet provider"), ("🌐", "sites see VPN IP")], 60, step=.4), H("what it *hides*", 440, 150, at=1.4))),
    S("⚠️", "But log into accounts, and sites still know it's you. And the VPN company can see your traffic.",
      B(0, 1, VS(("it does", "*hide IP*", "encrypt link", "g"), ("it doesn't", "^make you invisible^", "", "a"), 60, size=110))),
    S("✅", "Choose a trustworthy VPN. Free ones may earn money from your data.",
      B(0, 1, CHK(["Encrypts your connection", "Not anonymous", "Pick a trusted provider"], 80, step=1.0))),
))

# 13
T.append(topic(
    "email-tracking-pixels", "Emails can tell the sender when you opened them",
    ("📧", "They know you", "opened that email", "a", "<u>Email tracking</u> pixels", ["invisible image", "open time", "block images"]),
    "Many marketing emails contain a tiny invisible image called a tracking pixel. 📧\n\nWhen your email app loads images, it requests that pixel from the sender's server — revealing that you opened the email, when, and sometimes roughly where and on what device. To reduce this, turn off automatic loading of remote images, or use Apple Mail's Mail Privacy Protection, which loads images privately.",
    "#email #privacy #marketing #gmail #techtips",
    S("📧", "Many emails can tell the sender exactly when you opened them. Using an invisible image.",
      B(0, 1, EMO("📧", 60, 220), H("they *know* you opened it", 400, 120, at=.6))),
    S("🔍", "It's called a tracking pixel. A tiny, invisible image hidden in the email.",
      B(0, 1, H("1 × 1 *pixel*", 60, 200), LAB("invisible image", 320, at=.6))),
    S("📡", "When your email app loads images, it asks the sender's server for that pixel. That request reveals you opened it.",
      B(0, 1, FLOW([("📧", "you open"), ("🖼️", "pixel loads"), ("📡", "sender notified")], 60, step=.6), H("a silent *ping*", 520, 150, at=2.0))),
    S("🕐", "It can show when you opened it, and sometimes roughly where, and on what device.",
      B(0, 1, TILES([("🕐", "time"), ("📍", "rough location"), ("📱", "device")], 60, step=.4))),
    S("✅", "Turn off automatic loading of remote images. Or use Apple's Mail Privacy Protection.",
      B(0, 1, CHK(["Pixels track opens", "Block remote images", "Use privacy features"], 80, step=1.0))),
))

# 14
T.append(topic(
    "auto-delete-google-activity", "Set your Google history to delete itself",
    ("🗑️", "History that", "deletes itself", "g", "Google <u>auto-delete</u>", ["My Activity", "3/18/36 months", "location history"]),
    "Your Google account can save searches, YouTube history and location data. 🗑️\n\nIn your Google Account → Data & privacy, you can review your activity (myactivity.google.com) and turn on auto-delete for Web & App Activity and YouTube history — for example, after 3, 18 or 36 months. You can also pause history entirely, or manually delete specific items. Check location (Timeline) settings too.",
    "#google #privacy #youtube #techtips #data",
    S("🗑️", "Google may have years of your searches, YouTube history, and places you've been. You can make it delete itself.",
      B(0, 1, EMO("🗑️", 60, 220), H("history that *self-deletes*", 400, 120, at=.6))),
    S("🔍", "Go to your Google account, then data and privacy. Or visit my activity dot google dot com.",
      B(0, 1, H("*myactivity.google.com*", 60, 120), LAB("review everything saved", 260, at=.6))),
    S("⏳", "Turn on auto delete for web and app activity, and YouTube history.",
      B(0, 1, TOKS(["3 months", "18 months", "36 months"], 60, step=.5), H("pick an *auto-delete*", 380, 140, at=1.6))),
    S("⏸️", "You can also pause history entirely, or delete specific items by hand.",
      B(0, 1, VS(("auto-delete", "*set & forget*", "", "g"), ("pause", "*stop saving*", "", "g"), 60, size=125))),
    S("📍", "Check your location history, or Timeline settings, too.",
      B(0, 1, CHK(["Review My Activity", "Turn on auto-delete", "Check location settings"], 80, step=1.0))),
))

# 15
T.append(topic(
    "dont-post-boarding-pass", "Why you shouldn't post your boarding pass",
    ("✈️", "Don't post your", "boarding pass", "r", "<u>Boarding pass</u> privacy", ["barcode", "PNR + name", "manage booking"]),
    "That \"Off on holiday ✈️\" boarding pass photo can reveal more than you think. ✈️\n\nThe barcode and printed details can include your name and booking reference (PNR). With your name and PNR, someone may be able to open \"manage booking\" on the airline's website and view details — or even make changes. Crop out the pass, or post a photo of the view instead. Also: shred or tear printed passes after your trip.",
    "#travel #privacy #airport #safety #traveltips",
    S("✈️", "Posting your boarding pass on social media? It may reveal more than your destination.",
      B(0, 1, EMO("🎫", 60, 220), H("more than a *ticket*", 400, 140, at=.6))),
    S("🔲", "The barcode and printed text can include your name, and booking reference, called a PNR.",
      B(0, 1, TERM(["NAME:  SHARMA / R MR", "PNR:   X7K2QM", "FROM:  AMD  →  DEL"], 60, title="boarding pass"), H("your *PNR*", 420, 160, at=2.0))),
    S("🔓", "With your name and PNR, someone may open manage booking on the airline's site. And view or change details.",
      B(0, 1, FLOW([("📸", "your post"), ("🔲", "name + PNR"), ("🔓", "manage booking")], 60, step=.6), H("an open *door*", 520, 150, at=2.0))),
    S("🌅", "Post the view from the window instead. Or crop the pass out.",
      B(0, 1, VS(("risky", "~boarding pass~", "", "r"), ("safe", "*window view*", "", "g"), 60, size=120))),
    S("✅", "And tear up printed passes after your trip.",
      B(0, 1, CHK(["Don't post the pass", "Crop out codes", "Destroy printed passes"], 80, step=1.0))),
))

# 16
T.append(topic(
    "hide-lock-screen-notifications", "Your lock screen is leaking your OTPs",
    ("🔒", "Your lock screen", "shows too much", "r", "Hide <u>lock screen</u> previews", ["OTPs", "messages", "one setting"]),
    "Your phone's lock screen may show full message previews — including OTPs and private chats — to anyone who glances at it. 🔒\n\nOn iPhone: Settings → Notifications → Show Previews → When Unlocked. On Android: Settings → Notifications → lock screen notifications → hide sensitive content (wording varies by brand). You'll still see that a message arrived, just not what it says until you unlock.",
    "#privacy #iphone #android #otp #techtips",
    S("🔒", "Your phone is locked. But anyone nearby can still read your OTP, and private messages, on the lock screen.",
      B(0, 1, BUB("bank", "Your OTP is 482913. Do not share.", 60, color="r"), H("visible to *anyone*", 420, 140, at=1.0))),
    S("🍎", "On iPhone: settings, notifications, show previews, when unlocked.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("🔔", "Notifications"), ("👁️", "When Unlocked")], 60, step=.6), H("on *iPhone*", 520, 160, at=2.0))),
    S("🤖", "On Android: notifications, lock screen, and hide sensitive content. Wording varies by brand.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("🔔", "Notifications"), ("🙈", "Hide sensitive")], 60, step=.6), H("on *Android*", 520, 160, at=2.0))),
    S("📩", "You'll still see that a message arrived. Just not what it says, until you unlock.",
      B(0, 1, VS(("before", "^full message^", "", "a"), ("after", "*'1 new message'*", "", "g"), 60, size=110))),
    S("✅", "Takes ten seconds. Protects your OTPs and chats.",
      B(0, 1, CHK(["Hide previews when locked", "Protects OTPs", "Still see alerts"], 80, step=1.0))),
))

# 17
T.append(topic(
    "reset-advertising-id", "Stop apps from tracking you for ads",
    ("📱", "Stop apps", "tracking you", "g", "Ad <u>tracking</u> controls", ["Ask not to track", "delete ad ID", "personalisation"]),
    "Your phone has an advertising identifier that apps can use to track you for ads. 📱\n\nOn iPhone: Settings → Privacy & Security → Tracking — turn off \"Allow Apps to Request to Track\", so apps are asked not to track you. On Android: Settings → Privacy (or Google) → Ads → Delete advertising ID. You may still see ads, but they'll be less based on tracking across apps.",
    "#privacy #ads #iphone #android #techtips",
    S("📱", "Your phone has an advertising ID. Apps can use it to follow you across other apps, for ads.",
      B(0, 1, EMO("📱", 60, 220), H("an *ad* ID", 400, 170, at=.6))),
    S("🍎", "On iPhone: privacy and security, tracking. Turn off allow apps to request to track.",
      B(0, 1, FLOW([("⚙️", "Privacy & Security"), ("🎯", "Tracking"), ("🚫", "off")], 60, step=.6), H("on *iPhone*", 520, 160, at=2.0))),
    S("🤖", "On Android: settings, privacy or Google, ads, and delete advertising ID.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("📢", "Ads"), ("🗑️", "Delete ad ID")], 60, step=.6), H("on *Android*", 520, 160, at=2.0))),
    S("📢", "You'll still see ads. But they'll be less based on tracking you across apps.",
      B(0, 1, VS(("before", "^tracked ads^", "", "a"), ("after", "*less tracking*", "", "g"), 60, size=125))),
    S("✅", "Two minutes, less cross app tracking.",
      B(0, 1, CHK(["iPhone: tracking off", "Android: delete ad ID", "Fewer tracked ads"], 80, step=1.0))),
))

# 18
T.append(topic(
    "apps-reading-your-clipboard", "Apps can read what you copy",
    ("📋", "Apps can see", "what you copy", "a", "<u>Clipboard</u> privacy", ["copied passwords", "paste alerts", "clear it"]),
    "Whatever you copy sits on your clipboard — and apps can sometimes read it. 📋\n\nCopied passwords, OTPs or bank details could be visible to an app that reads the clipboard. Newer iPhone and Android versions now show an alert when an app accesses the clipboard, and Android can clear it automatically after a while. Avoid copying sensitive info when possible — use a password manager's autofill instead.",
    "#privacy #clipboard #cybersecurity #android #iphone",
    S("📋", "You copy a password or OTP. It sits on your clipboard. And some apps can read it.",
      B(0, 1, EMO("📋", 60, 220), H("your *clipboard*", 400, 160, at=.6))),
    S("🔑", "Copied passwords, OTPs, or bank details could be visible to an app that reads the clipboard.",
      B(0, 1, TILES([("🔑", "passwords"), ("🔢", "OTPs"), ("🏦", "bank details")], 60, step=.4), H("*sensitive* copies", 440, 150, at=1.4))),
    S("🔔", "Newer iPhone and Android versions show an alert when an app accesses the clipboard.",
      B(0, 1, BUB("phone", "App pasted from your clipboard", 60), H("watch for *alerts*", 420, 150, at=1.0))),
    S("🧹", "Android can also clear the clipboard automatically after a while.",
      B(0, 1, EMO("🧹", 40, 200), H("auto *clear*", 330, 160, at=.4))),
    S("✅", "Avoid copying sensitive info. Use a password manager's autofill instead.",
      B(0, 1, CHK(["Clipboard can be read", "Notice paste alerts", "Use autofill instead"], 80, step=1.0))),
))

# 19
T.append(topic(
    "delete-old-accounts", "Old accounts you forgot are a privacy risk",
    ("🗃️", "Forgotten accounts", "are a risk", "a", "Clean up <u>old accounts</u>", ["old passwords", "breaches", "delete them"]),
    "That shopping site you used once in 2016 may still have your name, phone, address — and an old password. 🗃️\n\nOld accounts are easy targets: if the site is breached, your data leaks, and if you reused that password, other accounts are at risk. Search your email for \"welcome\" or \"verify your account\" to find them. Delete accounts you don't use (look for \"delete account\" in settings), and change reused passwords.",
    "#privacy #cybersecurity #accounts #databreach #techtips",
    S("🗃️", "That app you signed up for once, years ago, may still have your phone number, address, and an old password.",
      B(0, 1, EMO("🗃️", 60, 220), H("*forgotten* accounts", 400, 140, at=.6))),
    S("💥", "If that site is breached, your data leaks. And if you reused that password, other accounts are at risk.",
      B(0, 1, FLOW([("🗃️", "old account"), ("💥", "breach"), ("🔓", "reused password")], 60, step=.6), H("a *chain* reaction", 520, 150, at=2.0))),
    S("🔍", "Search your email for welcome, or verify your account, to find old sign ups.",
      B(0, 1, TOKS(["\"welcome\"", "\"verify your account\"", "\"confirm your email\""], 60, step=.5), H("*find* them", 380, 160, at=1.8))),
    S("🗑️", "Delete the ones you don't use. Look for delete account in settings.",
      B(0, 1, VS(("keep", "*accounts you use*", "", "g"), ("delete", "^the rest^", "", "a"), 60, size=125))),
    S("✅", "And change any reused passwords.",
      B(0, 1, CHK(["Find old sign-ups", "Delete unused accounts", "Change reused passwords"], 80, step=1.0))),
))

# 20
T.append(topic(
    "whatsapp-two-step-verification", "The WhatsApp setting that stops account takeover",
    ("🔢", "One PIN that", "protects WhatsApp", "g", "WhatsApp <u>two-step verification</u>", ["6-digit PIN", "stops hijack", "add email"]),
    "WhatsApp's two-step verification adds a 6-digit PIN to your account. 🔢\n\nWhen someone tries to register your number on a new phone, they need the SMS code — and your PIN. So even if a scammer tricks you into sharing the SMS code, they can't easily take over your account. Turn it on in WhatsApp → Settings → Account → Two-step verification, and add a recovery email.",
    "#whatsapp #cybersecurity #2fa #privacy #techtips",
    S("🔢", "Scammers try to steal WhatsApp accounts by tricking people into sharing a six digit code. This setting stops them.",
      B(0, 1, EMO("🔢", 60, 220), H("stop *takeovers*", 400, 150, at=.6))),
    S("📲", "To set up WhatsApp on a new phone, you need an SMS code.",
      B(0, 1, EMO("📲", 40, 200), H("normally: *SMS code*", 330, 140, at=.4))),
    S("🔐", "Two step verification adds a second lock. A six digit PIN only you know.",
      B(0, 1, VS(("without", "^SMS code only^", "", "a"), ("with", "*SMS + your PIN*", "", "g"), 60, size=115))),
    S("🛡️", "So even if a scammer gets your SMS code, they can't easily take over your account.",
      B(0, 1, FLOW([("🦹", "scammer"), ("📲", "has SMS code"), ("🔐", "blocked by PIN")], 60, step=.6), H("*blocked*", 520, 170, at=2.0))),
    S("✅", "Settings, account, two step verification. And add a recovery email.",
      B(0, 1, CHK(["Turn on 2-step", "Set a 6-digit PIN", "Add recovery email"], 80, step=1.0))),
))

# 21
T.append(topic(
    "how-digi-yatra-handles-data", "DigiYatra: where does your face data go?",
    ("🛫", "DigiYatra:", "where's my data?", "g", "<u>DigiYatra</u> & privacy", ["face boarding", "data on phone", "optional"]),
    "DigiYatra lets you pass through participating Indian airports using face recognition instead of showing your ID and boarding pass at each checkpoint. 🛫\n\nAccording to the DigiYatra Foundation, your identity credentials are stored in a wallet on your own phone, not in a central database, and the data shared with the departure airport is meant to be deleted within 24 hours after your flight. It's optional — you can still use the regular ID check. As with any app, only download the official version.",
    "#digiyatra #airport #privacy #india #travel",
    S("🛫", "DigiYatra lets you walk through airport gates using your face. But where does your face data go?",
      B(0, 1, EMO("🛫", 60, 220), H("boarding by *face*", 400, 150, at=.6))),
    S("🙂", "At participating Indian airports, face recognition replaces showing ID and boarding pass at checkpoints.",
      B(0, 1, FLOW([("🙂", "face scan"), ("✅", "match"), ("🚪", "gate opens")], 60, step=.6), H("*no* paper", 520, 170, at=2.0))),
    S("📱", "According to the DigiYatra Foundation, your ID credentials are stored in a wallet on your own phone. Not a central database.",
      B(0, 1, VS(("stored", "*on your phone*", "wallet", "g"), ("not in", "^central database^", "per DigiYatra", "a"), 60, size=110))),
    S("🗑️", "Data shared with the departure airport is meant to be deleted within twenty four hours after your flight.",
      B(0, 1, H("*24 hours*", 60, 220), LAB("deleted after the flight, per digiyatra", 330, at=.6))),
    S("✅", "It's optional. You can still use the regular ID check. And only download the official app.",
      B(0, 1, CHK(["Optional service", "Data on your phone", "Official app only"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
