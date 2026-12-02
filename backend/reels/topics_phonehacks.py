"""Learn AI Daily — Phone Hidden Features: 21 hand-written reels, midnight-purple theme.

Useful built-in iPhone and Android features. Menu names vary by phone model and OS version, so steps are
kept general and captions say so.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="midnight-purple", header="LEARN AI DAILY · PHONE HACKS", end_tag="PHONE, UNLOCKED",
              end_line="Follow Learn AI Daily for one phone trick every day.")
CTA_TAGS = "#learnai #phonetips #techtips"
NOTE = "\n\nMenu names can vary by phone model and software version."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "iphone-back-tap", "Your iPhone has a secret button on the back",
    ("📱", "A secret button", "on your iPhone's back", "g", "iPhone <u>Back Tap</u>", ["double tap", "triple tap", "shortcuts"]),
    "Your iPhone has a hidden button — on its back. 📱\n\nBack Tap lets you double-tap or triple-tap the back of your iPhone to trigger an action: screenshot, flashlight, mute, open the camera, or even a Shortcut. Find it in Settings → Accessibility → Touch → Back Tap.",
    "#iphone #iphonetips #ios #apple #hiddenfeatures",
    S("📱", "Your iPhone has a hidden button. It's on the back, and you've probably never used it.",
      B(0, 1, EMO("📱", 60, 220), H("a button on the *back*", 400, 130, at=.6))),
    S("👆", "It's called Back Tap. Double tap, or triple tap, the back of your iPhone, to trigger an action.",
      B(0, 1, VS(("double tap", "*👆👆*", "action 1", "g"), ("triple tap", "*👆👆👆*", "action 2", "g"), 60, size=110))),
    S("⚡", "Set it to take a screenshot, turn on the flashlight, mute, open the camera, or run a shortcut.",
      B(0, 1, TILES([("📸", "screenshot"), ("🔦", "flashlight"), ("🔇", "mute")], 60, step=.4), H("pick your *action*", 440, 140, at=1.4))),
    S("⚙️", "Find it in settings, accessibility, touch, back tap.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("♿", "Accessibility → Touch"), ("👆", "Back Tap")], 60, step=.6), H("where to *find* it", 520, 140, at=2.0))),
    S("✅", "It even works through most cases. Try double tap for screenshots.",
      B(0, 1, CHK(["Double or triple tap", "Choose any action", "Works through cases"], 80, step=1.0))),
))

# 2
T.append(topic(
    "spacebar-cursor-trick", "The spacebar trick that fixes typos fast",
    ("⌨️", "Stop tapping", "to fix typos", "g", "The <u>spacebar cursor</u> trick", ["hold", "slide", "precise"]),
    "Still trying to tap exactly between two letters to fix a typo? ⌨️\n\nOn iPhone, press and hold the spacebar until the keyboard goes blank, then slide your finger to move the cursor anywhere. On Android with Gboard, slide your finger left or right along the spacebar to move the cursor. Way faster and more precise.",
    "#typing #iphone #android #gboard #phonetips",
    S("⌨️", "Trying to tap exactly between two letters to fix a typo? There's a much better way.",
      B(0, 1, EMO("⌨️", 60, 220), H("stop *tapping*", 400, 160, at=.6))),
    S("🍎", "On iPhone, press and hold the spacebar until the keyboard goes blank. It turns into a trackpad.",
      B(0, 1, H("iPhone: *hold* spacebar", 60, 130), LAB("keyboard becomes a trackpad", 240, at=.6))),
    S("🤖", "On Android with Gboard, slide your finger left or right along the spacebar.",
      B(0, 1, H("Gboard: *slide* spacebar", 60, 130), LAB("cursor follows your finger", 240, at=.6))),
    S("🎯", "The cursor moves exactly where you want. No more zooming and mis tapping.",
      B(0, 1, VS(("tapping", "^😩^", "imprecise", "a"), ("spacebar", "*🎯*", "precise", "g"), 60))),
    S("✅", "Try it on your next message. You won't go back.",
      B(0, 1, CHK(["iPhone: hold space", "Android: slide space", "Precise cursor"], 80, step=1.0))),
))

# 3
T.append(topic(
    "find-my-phone-setup", "Set this up before you lose your phone",
    ("📍", "Lost phone?", "Set this up NOW", "g", "<u>Find My</u> / Find My Device", ["locate", "ring", "lock & erase"]),
    "The best time to set up phone tracking is before you lose it. 📍\n\niPhone has Find My; Android has Google's Find My Device. Once turned on, you can see your phone on a map, make it ring even on silent, lock it, or erase it remotely — from another phone or a computer. Some newer phones can even be found when offline, through nearby devices.",
    "#findmy #findmydevice #phonetips #security #android",
    S("📍", "Losing your phone is bad. Losing it without tracking turned on is worse. Do this today.",
      B(0, 1, EMO("📍", 60, 220), H("set it up *today*", 400, 150, at=.6))),
    S("🔍", "iPhone has Find My. Android has Google's Find My Device. Check they're turned on in settings.",
      B(0, 1, VS(("iPhone", "*Find My*", "", "g"), ("Android", "*Find My Device*", "", "g"), 60, size=110))),
    S("🗺️", "Then, from another phone or a computer, you can see your phone on a map.",
      B(0, 1, EMO("🗺️", 40, 200), H("see it on a *map*", 330, 150, at=.4))),
    S("🔔", "Make it ring, even on silent. Or lock it, and erase it remotely, if it's stolen.",
      B(0, 1, TILES([("🔔", "ring"), ("🔒", "lock"), ("🗑️", "erase")], 60, step=.4), H("*remote* control", 440, 150, at=1.4))),
    S("✅", "Some newer phones can even be found while offline, through other nearby devices.",
      B(0, 1, CHK(["Turn tracking on", "Test it once", "Remember your account password"], 80, step=1.0))),
))

# 4
T.append(topic(
    "emergency-sos-shortcut", "Your phone's emergency SOS shortcut",
    ("🆘", "Press this to", "call for help fast", "r", "Phone <u>Emergency SOS</u>", ["quick press", "calls 112", "shares location"]),
    "Your phone has an emergency shortcut — learn it before you need it. 🆘\n\nMost phones let you trigger Emergency SOS with a quick button sequence (for example, pressing the power/side button several times, or holding side + volume on iPhone). In India the emergency number is 112. Many phones can also share your location with emergency contacts. Check Settings → Emergency SOS / Safety & emergency to see and set it up.",
    "#emergency #safety #112 #phonetips #android",
    S("🆘", "In an emergency, you may not have time to unlock your phone and dial. That's why there's a shortcut.",
      B(0, 1, EMO("🆘", 60, 220), H("no time to *dial*", 400, 150, at=.6))),
    S("🔘", "Most phones trigger Emergency SOS with a quick button sequence. Like pressing the power button several times.",
      B(0, 1, TOKS(["press", "press", "press", "press", "press"], 60, step=.25), H("a quick *sequence*", 360, 140, at=1.6))),
    S("📞", "On iPhone, you can hold the side button and a volume button. In India, the emergency number is one one two.",
      B(0, 1, H("*112*", 60, 260), LAB("india emergency number", 360, at=.6))),
    S("📍", "Many phones can also send your location to emergency contacts automatically.",
      B(0, 1, FLOW([("🆘", "SOS"), ("📞", "call 112"), ("📍", "share location")], 60, step=.6), H("help *finds* you", 520, 140, at=2.0))),
    S("⚙️", "Open settings, and search Emergency SOS, or Safety and emergency. Set up contacts today.",
      B(0, 1, CHK(["Learn your SOS shortcut", "India: 112", "Add emergency contacts"], 80, step=1.0))),
))

# 5
T.append(topic(
    "medical-id-on-lock-screen", "Add this to your lock screen. It could save your life",
    ("🩺", "Info that could", "save your life", "g", "<u>Medical ID</u> / emergency info", ["blood group", "allergies", "contacts"]),
    "If you're ever unconscious, first responders can't unlock your phone — but they can see emergency info on the lock screen. 🩺\n\niPhone has Medical ID in the Health app; Android has Emergency information in Settings. Add your blood group, important conditions or allergies, and emergency contacts, and allow it to show when locked. It takes two minutes.",
    "#safety #medicalid #emergency #iphone #android",
    S("🩺", "If you're ever in an accident and can't speak, your phone could speak for you. If you set this up.",
      B(0, 1, EMO("🩺", 60, 220), H("your phone can *speak*", 400, 130, at=.6))),
    S("🔒", "Responders can't unlock your phone. But they can see emergency info from the lock screen.",
      B(0, 1, VS(("locked phone", "~can't open~", "", "r"), ("emergency info", "*visible*", "from lock screen", "g"), 60, size=110))),
    S("❤️", "On iPhone, it's Medical ID in the Health app. On Android, it's emergency information in settings.",
      B(0, 1, VS(("iPhone", "*Medical ID*", "Health app", "g"), ("Android", "*Emergency info*", "Settings", "g"), 60, size=105))),
    S("📝", "Add your blood group, important conditions or allergies, and emergency contacts.",
      B(0, 1, TILES([("🩸", "blood group"), ("⚠️", "allergies"), ("📞", "contacts")], 60, step=.4), H("what to *add*", 440, 150, at=1.4))),
    S("✅", "Turn on show when locked. It takes two minutes, and could matter a lot.",
      B(0, 1, CHK(["Fill in your info", "Add emergency contacts", "Show when locked"], 80, step=1.0))),
))

# 6
T.append(topic(
    "app-pinning-before-lending-phone", "Lending your phone? Lock it to one app",
    ("📌", "Lending your phone?", "Pin one app", "g", "<u>App pinning</u> & guest access", ["one app only", "no snooping", "kids"]),
    "Handing your phone to a friend or a kid? Lock it to one app first. 📌\n\nAndroid's App pinning (also called Screen pinning) keeps the phone on a single app until you unlock it. iPhone has Guided Access (Settings → Accessibility → Guided Access): triple-click the side button to lock to the current app. No more snooping through your photos or chats.",
    "#privacy #android #iphone #parenting #phonetips",
    S("📌", "A friend asks to borrow your phone to make a call. Now they can see your chats and photos too. Unless you do this.",
      B(0, 1, EMO("📌", 60, 220), H("lock it to *one* app", 400, 140, at=.6))),
    S("🤖", "On Android, use app pinning, also called screen pinning. The phone stays on one app until you unlock it.",
      B(0, 1, H("Android: *App pinning*", 60, 130), LAB("settings → security", 240, at=.6))),
    S("🍎", "On iPhone, use Guided Access. Triple click the side button to lock to the current app.",
      B(0, 1, H("iPhone: *Guided Access*", 60, 130), LAB("settings → accessibility", 240, at=.6))),
    S("🙈", "No more scrolling through your photos, messages, or banking apps.",
      B(0, 1, TILES([("🖼️", "photos"), ("💬", "chats"), ("🏦", "banking")], 60, step=.4), H("all *protected*", 440, 150, at=1.4))),
    S("👶", "Perfect for kids watching videos, or someone making a quick call.",
      B(0, 1, CHK(["Android: App pinning", "iPhone: Guided Access", "Unlock to exit"], 80, step=1.0))),
))

# 7
T.append(topic(
    "share-wifi-with-qr-code", "Share your Wi-Fi without saying the password",
    ("📶", "Share Wi-Fi", "without the password", "g", "<u>Wi-Fi QR</u> sharing", ["QR code", "scan", "no typing"]),
    "Tired of spelling out your long Wi-Fi password? 📶\n\nOn most Android phones, open Wi-Fi settings, tap your network and choose Share — it shows a QR code your guest can scan with their camera to join. On iPhone, when a nearby Apple device tries to join your network, your iPhone can offer to share the password with one tap.",
    "#wifi #android #iphone #phonetips #lifehacks",
    S("📶", "Guests ask for the Wi Fi password, and you spell out K, capital M, seven, hash. Stop. Share a QR code.",
      B(0, 1, BUB("guest", "What's the Wi-Fi password? 😅", 60, typed=False), H("*don't* spell it out", 420, 140, at=1.0))),
    S("🤖", "On most Android phones, open Wi Fi settings, tap your network, and choose share.",
      B(0, 1, FLOW([("⚙️", "Wi-Fi settings"), ("📶", "your network"), ("🔳", "Share")], 60, step=.6), H("show a *QR code*", 520, 140, at=2.0))),
    S("📷", "Your guest scans the QR code with their camera, and joins instantly. No typing.",
      B(0, 1, EMO("📷", 40, 200), H("scan and *join*", 330, 150, at=.4))),
    S("🍎", "On iPhone, when a nearby Apple device tries to join your network, your iPhone can offer to share the password in one tap.",
      B(0, 1, EMO("🍎", 40, 200), H("one-tap *share*", 330, 150, at=.4))),
    S("✅", "Faster, and your password stays private.",
      B(0, 1, CHK(["Android: Share → QR", "iPhone: tap to share", "No spelling needed"], 80, step=1.0))),
))

# 8
T.append(topic(
    "camera-mic-privacy-indicator", "That green dot means an app is using your camera",
    ("🟢", "That green dot", "means something", "g", "Camera & mic <u>privacy indicators</u>", ["green dot", "orange dot", "check apps"]),
    "Ever noticed a small green or orange dot near the top of your screen? 🟢\n\nOn newer iPhones and Android phones, it means an app is using your camera or microphone right now. Swipe down (Control Centre or quick settings) to see which app. If it's one you didn't expect, check its permissions and turn access off.",
    "#privacy #iphone #android #security #phonetips",
    S("🟢", "A tiny dot appears at the top of your screen. Most people ignore it. It's actually a privacy alarm.",
      B(0, 1, EMO("🟢", 60, 220), H("a *privacy* alarm", 400, 150, at=.6))),
    S("📸", "On newer phones, it means an app is using your camera or microphone, right now.",
      B(0, 1, VS(("camera", "*🟢*", "in use", "g"), ("microphone", "^🟠^", "in use", "a"), 60))),
    S("🔍", "Swipe down to open control centre or quick settings. It shows which app is using it.",
      B(0, 1, FLOW([("🟢", "see the dot"), ("⬇️", "swipe down"), ("📱", "which app?")], 60, step=.6), H("find the *app*", 520, 150, at=2.0))),
    S("🚫", "If it's an app you didn't expect, go to its permissions, and turn off camera or mic access.",
      B(0, 1, EMO("🚫", 40, 200), H("turn access *off*", 330, 150, at=.4))),
    S("✅", "Colours can differ by phone, but the idea is the same. Notice the dot.",
      B(0, 1, CHK(["Dot = camera/mic in use", "Swipe down to check", "Revoke odd access"], 80, step=1.0))),
))

# 9
T.append(topic(
    "scan-documents-with-phone", "Your phone is already a document scanner",
    ("📄", "No scanner app", "needed", "g", "Built-in <u>document scanner</u>", ["Notes / Drive", "auto-crop", "PDF"]),
    "You don't need a separate scanner app. 📄\n\nOn iPhone, open the Notes app, tap the camera/attachment icon and choose Scan Documents — it auto-detects edges and saves a clean PDF. On Android, the Google Drive app has a Scan option that does the same. Perfect for forms, receipts and ID copies (store those securely).",
    "#documents #iphone #android #productivity #phonetips",
    S("📄", "Need to send a signed form as a PDF? You don't need a scanner, or a separate app.",
      B(0, 1, EMO("📄", 60, 220), H("no *scanner* needed", 400, 140, at=.6))),
    S("🍎", "On iPhone, open the Notes app, tap the camera icon, and choose scan documents.",
      B(0, 1, H("iPhone: *Notes*", 60, 170), LAB("camera icon → scan documents", 300, at=.6))),
    S("🤖", "On Android, open the Google Drive app, and use its scan option.",
      B(0, 1, H("Android: *Drive*", 60, 170), LAB("+ → scan", 300, at=.6))),
    S("✂️", "It auto detects the page edges, straightens it, and saves a clean PDF.",
      B(0, 1, FLOW([("📷", "snap"), ("✂️", "auto-crop"), ("📄", "clean PDF")], 60, step=.6), H("*clean* PDF", 520, 160, at=2.0))),
    S("✅", "Great for forms and receipts. Store copies of ID documents somewhere secure.",
      B(0, 1, CHK(["iPhone: Notes", "Android: Drive", "Auto-cropped PDF"], 80, step=1.0))),
))

# 10
T.append(topic(
    "android-split-screen", "Use two apps at once on Android",
    ("📲", "Two apps,", "one screen", "g", "Android <u>split screen</u>", ["recents", "split", "multitask"]),
    "Watch a video while replying to messages? Use split screen. 📲\n\nOn most Android phones, open Recent apps, tap the app's icon at the top of its preview and choose Split screen (or similar), then pick the second app. Drag the divider to resize. Great for copying details between apps or following a recipe while chatting.",
    "#android #multitasking #productivity #phonetips #samsung",
    S("📲", "Copying an address from one app to another, switching back and forth ten times? Use two apps at once.",
      B(0, 1, EMO("📲", 60, 220), H("*two* apps at once", 400, 140, at=.6))),
    S("🗂️", "On most Android phones, open recent apps, and tap the app's icon at the top of its preview.",
      B(0, 1, FLOW([("🗂️", "recent apps"), ("👆", "tap app icon"), ("📲", "split screen")], 60, step=.6), H("open *recents*", 520, 150, at=2.0))),
    S("➕", "Choose split screen, then pick the second app.",
      B(0, 1, VS(("top", "*app 1*", "", "g"), ("bottom", "*app 2*", "", "g"), 60, size=150))),
    S("↕️", "Drag the divider in the middle to give either app more space.",
      B(0, 1, EMO("↕️", 40, 200), H("*drag* to resize", 330, 150, at=.4))),
    S("✅", "Great for copying details, or following a recipe while chatting. Names may differ by brand.",
      B(0, 1, CHK(["Recents → app icon", "Split screen", "Drag the divider"], 80, step=1.0))),
))

# 11
T.append(topic(
    "undo-typing-on-iphone", "How to undo typing on iPhone",
    ("↩️", "Deleted text by mistake?", "Undo it", "g", "<u>Undo typing</u> on iPhone", ["3-finger swipe", "shake", "redo"]),
    "Accidentally deleted a whole paragraph on your iPhone? ↩️\n\nSwipe left with three fingers to undo, and right with three fingers to redo. Or shake your iPhone to get an Undo Typing prompt (you can turn \"Shake to Undo\" on or off in Settings → Accessibility → Touch). On Gboard for Android, some versions show an undo button in the toolbar.",
    "#iphone #iphonetips #ios #typing #phonetips",
    S("↩️", "You accidentally delete a whole paragraph on your iPhone. Don't retype it. Undo it.",
      B(0, 1, EMO("↩️", 60, 220), H("don't *retype*", 400, 150, at=.6))),
    S("👈", "Swipe left with three fingers to undo. Swipe right with three fingers to redo.",
      B(0, 1, VS(("3 fingers ←", "*undo*", "", "g"), ("3 fingers →", "*redo*", "", "g"), 60, size=150))),
    S("📳", "Or simply shake your iPhone. An undo typing prompt pops up.",
      B(0, 1, BUB("iPhone", "Undo Typing?   Cancel · Undo", 60, typed=False), H("*shake* to undo", 420, 150, at=1.0))),
    S("⚙️", "You can turn shake to undo on or off in accessibility settings, under touch.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("♿", "Accessibility → Touch"), ("📳", "Shake to Undo")], 60, step=.6), H("on or *off*", 520, 150, at=2.0))),
    S("✅", "Some Gboard versions on Android also show an undo button in the toolbar.",
      B(0,1, CHK(["3-finger swipe left", "Shake to undo", "3-finger swipe right: redo"], 80, step=1.0))),
))

# 12
T.append(topic(
    "one-handed-mode", "Can't reach the top of your big phone? Do this",
    ("👍", "Big phone,", "small thumb?", "g", "<u>One-handed mode</u>", ["swipe down", "Reachability", "easy reach"]),
    "Big phone, small thumb? 👍\n\nOn iPhone, turn on Reachability (Settings → Accessibility → Touch), then swipe down on the bottom edge to bring the top of the screen within reach. Many Android phones have One-handed mode: swipe down on the bottom of the screen (turn it on in Settings, often under gestures or display).",
    "#android #iphone #accessibility #phonetips #smartphone",
    S("👍", "Phones keep getting bigger. Thumbs don't. Here's how to reach the top with one hand.",
      B(0, 1, EMO("👍", 60, 220), H("*one* hand", 400, 160, at=.6))),
    S("🍎", "On iPhone, turn on Reachability in accessibility settings, under touch.",
      B(0, 1, H("iPhone: *Reachability*", 60, 140), LAB("accessibility → touch", 260, at=.6))),
    S("⬇️", "Then swipe down on the bottom edge. The top of the screen drops down within reach.",
      B(0, 1, EMO("⬇️", 40, 200), H("top comes *down*", 330, 150, at=.4))),
    S("🤖", "Many Android phones have one handed mode. Turn it on in settings, then swipe down on the bottom of the screen.",
      B(0, 1, H("Android: *One-handed*", 60, 140), LAB("settings → gestures or display", 260, at=.6))),
    S("✅", "No more stretching, or dropping your phone on your face.",
      B(0, 1, CHK(["Turn it on once", "Swipe down at bottom", "Reach everything"], 80, step=1.0))),
))

# 13
T.append(topic(
    "locked-photos-folder", "Hide private photos behind your fingerprint",
    ("🔒", "Private photos?", "Lock them", "g", "Locked <u>photo folders</u>", ["Locked Folder", "Hidden album", "biometrics"]),
    "Want to keep some photos private when you show someone your gallery? 🔒\n\nGoogle Photos has a Locked Folder that needs your screen lock or fingerprint to open, and keeps those photos out of the main grid. On iPhone, the Hidden album can require Face ID or your passcode (in recent iOS versions). Note: some locked folders aren't backed up — check before relying on it.",
    "#privacy #googlephotos #iphone #android #phonetips",
    S("🔒", "You're showing a friend a photo, and they start swiping through your whole gallery. Here's how to lock private photos.",
      B(0, 1, EMO("🔒", 60, 220), H("*lock* private photos", 400, 140, at=.6))),
    S("🤖", "Google Photos has a Locked Folder. It needs your screen lock or fingerprint to open.",
      B(0, 1, H("Google Photos:|*Locked Folder*", 60, 120), LAB("library → utilities", 330, at=.6))),
    S("🍎", "On iPhone, the Hidden album can require Face ID, or your passcode, in recent iOS versions.",
      B(0, 1, H("iPhone: *Hidden album*", 60, 130), LAB("photos settings", 240, at=.6))),
    S("🙈", "Photos in these folders don't show up in your main photo grid.",
      B(0, 1, VS(("main gallery", "*clean*", "", "g"), ("locked folder", "*private*", "biometric", "g"), 60, size=140))),
    S("⚠️", "But some locked folders aren't backed up to the cloud. Check before relying on it.",
      B(0, 1, CHK(["Locked Folder / Hidden", "Needs fingerprint or Face ID", "Check backup settings"], 80, step=1.0))),
))

# 14
T.append(topic(
    "text-replacement-shortcuts", "Type your email address in 3 letters",
    ("✍️", "Type 3 letters,", "get your full email", "g", "<u>Text shortcuts</u>", ["text replacement", "Gboard dictionary", "save time"]),
    "Typing your email address or UPI ID again and again? ✍️\n\nSet up a shortcut. On iPhone: Settings → General → Keyboard → Text Replacement — e.g. \"@@\" becomes your full email. On Android with Gboard: Gboard settings → Dictionary → Personal dictionary — add a word with a shortcut. Great for addresses and common replies (don't store passwords this way).",
    "#productivity #iphone #android #gboard #phonetips",
    S("✍️", "How many times a week do you type your full email address? Set it up once, and type three letters.",
      B(0, 1, TOKS(["@@", "→", "you@example.com"], 60, step=.5), H("*3* letters", 360, 160, at=1.6))),
    S("🍎", "On iPhone, go to keyboard settings, and open text replacement.",
      B(0, 1, FLOW([("⚙️", "General"), ("⌨️", "Keyboard"), ("✍️", "Text swap")], 60, step=.6), H("on *iPhone*", 520, 150, at=2.0))),
    S("🤖", "On Android with Gboard, open Gboard settings, dictionary, personal dictionary.",
      B(0, 1, FLOW([("⌨️", "Gboard"), ("📖", "Dictionary"), ("👤", "Personal")], 60, step=.6), H("on *Android*", 520, 150, at=2.0))),
    S("⚡", "Add a shortcut like at at, for your email. Or adr, for your address.",
      B(0, 1, TILES([("📧", "@@ → email"), ("🏠", "adr → address"), ("👋", "ty → thank you!")], 60, step=.4))),
    S("🔒", "Great for addresses and common replies. But never store passwords this way.",
      B(0, 1, CHK(["Email & address", "Common replies", "No passwords"], 80, step=1.0))),
))

# 15
T.append(topic(
    "check-battery-health", "How to check your phone's battery health",
    ("🔋", "Is your battery", "dying?", "a", "Check <u>battery health</u>", ["capacity", "iPhone 80%", "Android varies"]),
    "Phone dying faster than before? Check its battery health. 🔋\n\nOn iPhone: Settings → Battery → Battery Health (& Charging) shows maximum capacity compared with new. Apple says a normal battery is designed to retain up to 80% of its original capacity at a certain number of cycles. On Android, the location varies by brand — look in Battery or Device care settings, or search \"battery health\" in Settings.",
    "#battery #iphone #android #phonetips #smartphone",
    S("🔋", "Your phone dies by evening, but it used to last all day. Is the battery wearing out? Check.",
      B(0, 1, EMO("🔋", 60, 220), H("is it *wearing out*?", 400, 140, at=.6))),
    S("🍎", "On iPhone, go to settings, battery, battery health. It shows maximum capacity, compared with new.",
      B(0, 1, NUM(100, 86, 60, "%", label="maximum capacity", size=240, dur=1.0), H("vs *new*", 420, 160, at=1.4))),
    S("📉", "Apple says a normal battery is designed to keep up to eighty percent of its original capacity, after a certain number of charge cycles.",
      B(0, 1, LAB("capacity over time (illustrative)", 20), BARS([("New", 100, "g"), ("After ~2 years", 85, "a"), ("Replace zone", 75, "r")], 100, show=False),
        H("*80%* is the line", 520, 140, at=1.4))),
    S("🤖", "On Android, it depends on the brand. Look in battery, or device care settings, or search battery health in settings.",
      B(0, 1, EMO("🔍", 40, 200), H("search *battery health*", 330, 130, at=.4))),
    S("✅", "If it's low, a battery replacement can make an older phone feel new again.",
      B(0, 1, CHK(["Check max capacity", "Below ~80%: consider replacing", "Use authorised service"], 80, step=1.0))),
))

# 16
T.append(topic(
    "silence-unknown-callers", "Stop spam calls with one setting",
    ("📵", "Spam calls?", "One setting", "g", "Silence <u>unknown callers</u>", ["iPhone", "Android spam filter", "voicemail"]),
    "Tired of spam calls? 📵\n\nOn iPhone: Settings → Phone → Silence Unknown Callers sends calls from numbers not in your contacts straight to voicemail (they still appear in Recents). On Android's Google Phone app: Settings → Caller ID & spam → Filter spam calls. Careful: you might miss genuine calls like deliveries, so check your call log.",
    "#spamcalls #iphone #android #privacy #phonetips",
    S("📵", "Loan offers, fake prizes, unknown numbers all day. There's a setting for that.",
      B(0, 1, EMO("📵", 60, 220), H("*stop* spam calls", 400, 150, at=.6))),
    S("🍎", "On iPhone, go to settings, phone, and turn on silence unknown callers.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("📞", "Phone"), ("📵", "Silence Unknown")], 60, step=.6), H("on *iPhone*", 520, 150, at=2.0))),
    S("📥", "Calls from numbers not in your contacts go silently to voicemail. They still show in recents.",
      B(0, 1, VS(("contacts", "*ring*", "", "g"), ("unknown", "^silent^", "to voicemail", "a"), 60, size=160))),
    S("🤖", "On Android's Google Phone app, open settings, caller ID and spam, and filter spam calls.",
      B(0, 1, FLOW([("📞", "Phone app"), ("⚙️", "Caller ID & spam"), ("🚫", "Filter spam")], 60, step=.6), H("on *Android*", 520, 150, at=2.0))),
    S("⚠️", "Careful: you might miss genuine calls like deliveries. Check your call log now and then.",
      B(0, 1, CHK(["iPhone: Silence Unknown", "Android: Filter spam", "Check missed calls"], 80, step=1.0))),
))

# 17
T.append(topic(
    "download-offline-google-maps", "Use Google Maps without internet",
    ("🗺️", "Maps with", "zero internet", "g", "<u>Offline maps</u>", ["download area", "navigation", "travel"]),
    "Going somewhere with bad signal? Download the map first. 🗺️\n\nIn Google Maps, tap your profile picture → Offline maps → Select your own map, and choose the area. You can then search and get driving directions in that area without internet (live traffic needs a connection). Perfect for hill stations, highways and travel abroad.",
    "#googlemaps #travel #roadtrip #phonetips #android",
    S("🗺️", "No signal on the highway, and your map goes blank. Avoid that with one download.",
      B(0, 1, EMO("🗺️", 60, 220), H("no signal, *no problem*", 400, 130, at=.6))),
    S("👤", "In Google Maps, tap your profile picture, then offline maps.",
      B(0, 1, FLOW([("👤", "profile pic"), ("📥", "Offline maps"), ("🔲", "select area")], 60, step=.6), H("*download* it", 520, 150, at=2.0))),
    S("🔲", "Choose select your own map, and drag the box over the area you're travelling to.",
      B(0, 1, EMO("🔲", 40, 200), H("pick your *area*", 330, 150, at=.4))),
    S("🚗", "Now you can search and get driving directions there, with no internet. Live traffic still needs a connection.",
      B(0, 1, VS(("offline", "*directions*", "search too", "g"), ("needs data", "^live traffic^", "", "a"), 60, size=120))),
    S("⛰️", "Perfect for hill stations, highways, and trips abroad.",
      B(0, 1, CHK(["Download before you go", "Directions offline", "Update maps occasionally"], 80, step=1.0))),
))

# 18
T.append(topic(
    "gmail-schedule-send", "Write emails now, send them later",
    ("⏰", "Write now,", "send later", "g", "Gmail <u>schedule send</u>", ["pick a time", "mobile + web", "edit anytime"]),
    "Thought of an email at midnight, but don't want to send it at midnight? ⏰\n\nIn the Gmail app or on the web, tap the three-dot menu (or the arrow next to Send) and choose Schedule send. Pick a time, and Gmail sends it automatically. Scheduled emails sit in the \"Scheduled\" folder, where you can edit or cancel them.",
    "#gmail #productivity #email #worksmarter #phonetips",
    S("⏰", "You finish a work email at midnight. Sending it now looks odd. Schedule it instead.",
      B(0, 1, EMO("🌙", 60, 220), H("*schedule* it", 400, 160, at=.6))),
    S("📧", "In the Gmail app, tap the three dot menu while writing, and choose schedule send.",
      B(0, 1, FLOW([("✍️", "write email"), ("⋮", "menu"), ("⏰", "Schedule send")], 60, step=.6), H("in the *app*", 520, 150, at=2.0))),
    S("💻", "On the web, click the small arrow next to send.",
      B(0, 1, EMO("💻", 40, 200), H("arrow next to *Send*", 330, 140, at=.4))),
    S("🕘", "Pick a time, like nine AM tomorrow. Gmail sends it automatically.",
      B(0, 1, TOKS(["Tomorrow 8 AM", "Monday 9 AM", "Pick date & time"], 60, step=.5), H("pick a *time*", 380, 150, at=1.8))),
    S("📂", "Scheduled emails wait in the scheduled folder. Edit or cancel them anytime before they go.",
      B(0, 1, CHK(["⋮ → Schedule send", "Pick the time", "Edit in 'Scheduled'"], 80, step=1.0))),
))

# 19
T.append(topic(
    "live-caption", "Your phone can caption any video",
    ("💬", "Captions for", "any video", "g", "<u>Live Caption</u>", ["on-device", "any app", "calls too"]),
    "Your phone can add captions to almost any video or audio — even ones without subtitles. 💬\n\nOn many Android phones, Live Caption is in Settings → Accessibility (or the volume panel) and works on-device. iPhone has Live Captions in Accessibility settings on supported models and languages. Great in noisy places, or when you can't turn the sound on.",
    "#accessibility #android #iphone #captions #phonetips",
    S("💬", "Watching a video in a noisy train, with no subtitles? Your phone can make captions itself.",
      B(0, 1, EMO("💬", 60, 220), H("captions for *anything*", 400, 130, at=.6))),
    S("🤖", "On many Android phones, Live Caption is in accessibility settings, or the volume panel.",
      B(0, 1, H("Android: *Live Caption*", 60, 140), LAB("accessibility · volume panel", 260, at=.6))),
    S("🍎", "iPhone has Live Captions too, in accessibility settings, on supported models and languages.",
      B(0, 1, H("iPhone: *Live Captions*", 60, 140), LAB("accessibility settings", 260, at=.6))),
    S("🔒", "It works on the device itself. Videos, podcasts, even some calls.",
      B(0, 1, TILES([("🎬", "videos"), ("🎧", "podcasts"), ("📞", "calls")], 60, step=.4), H("works *everywhere*", 440, 140, at=1.4))),
    S("✅", "Great in noisy places, quiet places, or for anyone who's hard of hearing.",
      B(0, 1, CHK(["On-device captions", "Any app", "Check language support"], 80, step=1.0))),
))

# 20
T.append(topic(
    "android-notification-history", "See notifications you accidentally dismissed",
    ("🔔", "Swiped away a", "notification by mistake?", "g", "Android <u>notification history</u>", ["turn on", "24 hours", "recover"]),
    "Swiped away a notification before reading it? 🔔\n\nOn many Android phones (Android 11 and later), turn on Notification history in Settings → Notifications. It keeps a list of notifications from the past 24 hours, including dismissed ones. Turn it on now, so it's ready when you need it.",
    "#android #notifications #phonetips #samsung #pixel",
    S("🔔", "A notification pops up, you swipe it away by accident, and now you don't know who messaged. Android can show it again.",
      B(0, 1, EMO("🔔", 60, 220), H("swiped by *mistake*?", 400, 140, at=.6))),
    S("⚙️", "On many Android phones, open settings, notifications, and turn on notification history.",
      B(0, 1, FLOW([("⚙️", "Settings"), ("🔔", "Notifications"), ("📜", "History: on")], 60, step=.6), H("turn it *on*", 520, 150, at=2.0))),
    S("📜", "It keeps a list of notifications from the past twenty four hours. Including dismissed ones.",
      B(0, 1, TERM(["10:41  WhatsApp · Mom", "10:38  Amazon · Out for delivery", "10:12  Bank · Debit alert"], 60, title="notification history"), H("*24 hours* of history", 420, 130, at=2.0))),
    S("⏱️", "It only starts recording after you turn it on. So do it now.",
      B(0, 1, EMO("⏱️", 40, 200), H("turn on *now*", 330, 160, at=.4))),
    S("✅", "Available on Android eleven and later. Exact menus may vary by brand.",
      B(0, 1, CHK(["Settings → Notifications", "Notification history: on", "Last 24 hours"], 80, step=1.0))),
))

# 21
T.append(topic(
    "speed-up-android-animations", "Make your Android phone feel faster in 30 seconds",
    ("⚡", "Make your phone", "feel faster", "g", "Speed up <u>Android animations</u>", ["developer options", "0.5x", "snappier"]),
    "Want your Android phone to feel snappier? ⚡\n\nEnable Developer options by tapping \"Build number\" seven times (Settings → About phone). Then in Developer options, set Window animation scale, Transition animation scale and Animator duration scale to 0.5x. Animations play twice as fast, so the phone feels quicker. Don't change other developer settings unless you know what they do.",
    "#android #phonetips #speed #developeroptions #techtips",
    S("⚡", "Your phone isn't slow. Its animations are. Here's how to make it feel twice as fast.",
      B(0, 1, EMO("⚡", 60, 220), H("feel *2× faster*", 400, 150, at=.6))),
    S("🔢", "Go to settings, about phone, and tap build number seven times. That unlocks developer options.",
      B(0, 1, TOKS(["tap", "tap", "tap", "tap", "tap", "tap", "tap"], 60, step=.2), H("*7 taps*", 360, 170, at=1.6))),
    S("🎚️", "In developer options, find the three animation scale settings.",
      B(0, 1, TILES([("🪟", "window"), ("🔁", "transition"), ("⏱️", "animator")], 60, step=.4), H("three *scales*", 440, 150, at=1.4))),
    S("✌️", "Set all three to point five x. Animations play twice as fast, so everything feels snappier.",
      B(0, 1, VS(("default", "^1x^", "", "a"), ("change to", "*0.5x*", "", "g"), 60, size=200))),
    S("⚠️", "Don't change other developer settings unless you know exactly what they do.",
      B(0, 1, CHK(["Tap Build number 7×", "Set 3 scales to 0.5x", "Leave the rest alone"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
