"""Learn AI Daily — AI Tools & Tips: 30 hand-written reels, "midnight-purple" theme (morning slot).

Practical, tool-agnostic AI skills that work in ChatGPT, Gemini, Claude and similar assistants.
Features named here are long-established; illustrative bars use show=False.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="midnight-purple", header="LEARN AI DAILY · AI TOOLS & TIPS", end_tag="AI, MADE USEFUL",
              end_line="Follow Learn AI Daily for one AI trick every morning.")
CTA_TAGS = "#learnai #aitools #aitips"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "the-perfect-prompt-formula", "The 4-part formula for better AI answers",
    ("🧩", "Bad answers?", "Fix your prompt", "g", "The <u>4-part prompt</u> formula", ["role", "task", "context", "format"]),
    "Getting generic answers from AI? Use this 4-part formula. 🧩\n\nRole: who should it act as. Task: what exactly to do. Context: the details only you know. Format: how the answer should look.\n\nSave this and try it on your next prompt.",
    "#promptengineering #chatgpt #gemini #claude #productivity",
    S("🧩", "Getting boring, generic answers from AI? The problem is usually the prompt. Here's a four part formula.",
      B(0, 1, BUB("you", "write a post about fitness", 60, color="m", typed=False), STAMP("too vague", 330, 300, at=1.2), H("the *formula*", 520, 150, at=1.8))),
    S("🎭", "One, role. Tell it who to be. Act as a friendly fitness coach for busy office workers.",
      B(0, 1, H("1 · *ROLE*", 60, 170), LAB("who should it be?", 280, at=.4), H("_\"Act as a fitness coach…\"_", 420, 80, at=1.0))),
    S("🎯", "Two, task. Say exactly what you want. Write a three day workout plan.",
      B(0, 1, H("2 · *TASK*", 60, 170), LAB("what exactly to do?", 280, at=.4), H("_\"Write a 3-day plan…\"_", 420, 80, at=1.0))),
    S("📋", "Three, context. Add what only you know. I have twenty minutes a day, no gym, and a bad knee.",
      B(0, 1, H("3 · *CONTEXT*", 60, 170), LAB("details only you know", 280, at=.4), H("_\"20 min, no gym, bad knee\"_", 420, 80, at=1.0))),
    S("📐", "Four, format. Tell it how the answer should look. A table, with day, exercise and time. Try it on your next prompt.",
      B(0, 1, CHK(["Role", "Task", "Context", "Format"], 80, step=.8))),
))

# 2
T.append(topic(
    "show-ai-an-example", "Show AI one example and it copies the style",
    ("🪞", "Show one example,", "get perfect copies", "g", "The <u>example trick</u> for AI", ["few-shot", "style", "format"]),
    "Struggling to explain the style you want? Just show an example. 🪞\n\nPaste one or two samples of what you like — a caption, an email, a product description — and ask the AI to write new ones in the same style. This is called few-shot prompting, and it's one of the most reliable tricks.",
    "#promptengineering #chatgpt #fewshot #aiwriting #productivity",
    S("🪞", "Trying to describe the exact style you want from AI? Stop describing. Show it an example.",
      B(0, 1, EMO("🪞", 60, 220), H("*show*, don't describe", 400, 130, at=.6))),
    S("📝", "Paste one or two samples you like. A caption, an email, a product description.",
      B(0, 1, CARD('<div class="lab">example</div><div style="margin-top:10px">\"Your phone has a secret… 🤫 Here\'s what it is.\"</div>', 60),
        H("paste a *sample*", 440, 140, at=1.2))),
    S("🔁", "Then ask: write five new ones in exactly this style, about my topic.",
      B(0, 1, BUB("you", "Write 5 new captions in exactly this style, about budgeting.", 60, color="m", typed=False), H("same *style*, new topic", 420, 120, at=1.2))),
    S("🎯", "AI is a pattern copier. A real example beats any amount of explaining. This is called few shot prompting.",
      B(0, .55, H("*few-shot*", 120, 200), LAB("prompting", 360, at=.4)),
      B(.55, 1, VS(("describe it", "^😐^", "hit or miss", "a"), ("show it", "*🎯*", "spot on", "g"), 60))),
    S("✅", "Works for emails, posts, code comments, anything with a style. Try it today.",
      B(0, 1, CHK(["Paste 1–2 examples", "Ask for the same style", "Give a new topic"], 80, step=1.0))),
))

# 3
T.append(topic(
    "let-ai-ask-you-questions", "Make AI ask you questions first",
    ("❓", "Let AI interview you", "before it answers", "g", "The <u>ask-me-first</u> prompt", ["clarify", "better plans", "one line"]),
    "The best AI prompt might be one line at the end: \"Ask me questions before you answer.\" ❓\n\nInstead of guessing what you need, the AI asks about your goals, budget and constraints first. The final answer fits you, not an average person.\n\nGreat for plans, resumes, trips and business ideas.",
    "#chatgpt #prompttips #gemini #claude #productivity",
    S("❓", "Add one line to the end of your prompt, and AI answers become ten times more useful.",
      B(0, 1, EMO("❓", 60, 220), H("*one line*", 400, 160, at=.6))),
    S("💬", "The line is: before you answer, ask me any questions you need.",
      B(0, 1, BUB("you", "…Before you answer, ask me any questions you need.", 60, color="m", typed=False), H("*ask me first*", 420, 150, at=1.2))),
    S("🤔", "Instead of guessing, the AI asks about your goals, budget, time and constraints.",
      B(0, 1, TILES([("🎯", "your goal"), ("💰", "budget"), ("⏰", "time")], 60, step=.4), H("it *interviews* you", 440, 140, at=1.4))),
    S("🎯", "So the final answer fits you, not an average person.",
      B(0, 1, VS(("without", "^generic^", "fits everyone", "a"), ("with", "*yours*", "fits you", "g"), 60, size=170))),
    S("✅", "Use it for trip plans, resumes, workout plans and business ideas.",
      B(0, 1, CHK(["Trip plans", "Resumes", "Workout plans", "Business ideas"], 80, step=.8))),
))

# 4
T.append(topic(
    "summarise-long-documents-with-ai", "Read a 50-page PDF in 2 minutes",
    ("📄", "50 pages?", "Read it in 2 minutes", "g", "Summarise <u>long documents</u> with AI", ["upload", "key points", "check"]),
    "Got a 50-page PDF you don't have time to read? 📄\n\nMost AI assistants let you upload a file. Ask for the key points, then ask follow-up questions like \"what does it say about fees?\". Ask it to quote the exact line so you can check.\n\nDon't upload confidential documents to tools you don't trust.",
    "#chatgpt #productivity #studytips #pdf #aitools",
    S("📄", "A fifty page report, and you have two minutes. Here's how to read it with AI.",
      B(0, 1, NUM(0, 50, 60, " pages", label="the report", size=230, dur=1.0), H("in *2 minutes*", 420, 150, at=1.2))),
    S("📎", "Upload the file to your AI assistant. Most of them accept PDFs and documents.",
      B(0, 1, FLOW([("📄", "your PDF"), ("📎", "upload"), ("🤖", "AI reads it")], 60, step=.6), H("just *upload*", 520, 150, at=2.0))),
    S("📌", "Ask for the five key points, in simple words. You get the big picture in seconds.",
      B(0, 1, BUB("you", "Give me the 5 key points in simple words.", 60, color="m", typed=False), H("the *big picture*", 420, 140, at=1.2))),
    S("🔍", "Then ask specific questions. What does it say about fees? And ask it to quote the exact line, so you can check.",
      B(0, 1, BUB("you", "What does it say about fees? Quote the exact line.", 60, color="m", typed=False), H("ask for the *quote*", 420, 140, at=1.2))),
    S("🔒", "One rule: don't upload confidential or personal documents to tools you don't trust.",
      B(0, 1, CHK(["Upload the file", "Ask for key points", "Quote to verify", "Skip private docs"], 80, step=.8))),
))

# 5
T.append(topic(
    "turn-notes-into-a-quiz", "Turn your notes into a quiz with AI",
    ("📚", "Stop re-reading.", "Get quizzed", "g", "AI <u>quiz</u> study trick", ["active recall", "flashcards", "weak spots"]),
    "Re-reading notes feels productive, but testing yourself works better. 📚\n\nPaste your notes into an AI assistant and ask: \"Quiz me with 10 questions, one at a time, and explain my mistakes.\" This is active recall — one of the best-studied ways to remember more.",
    "#studytips #studygram #chatgpt #exams #activerecall",
    S("📚", "Re-reading your notes feels productive. But testing yourself works much better.",
      B(0, 1, VS(("re-reading", "^😴^", "feels good", "a"), ("self-testing", "*🧠*", "sticks better", "g"), 60))),
    S("📋", "Paste your notes into an AI assistant, or upload the chapter.",
      B(0, 1, FLOW([("📒", "your notes"), ("📋", "paste"), ("🤖", "AI")], 60, step=.6), H("paste your *notes*", 520, 140, at=2.0))),
    S("❓", "Then ask: quiz me with ten questions, one at a time, and explain my mistakes.",
      B(0, 1, BUB("you", "Quiz me with 10 questions, one at a time. Explain my mistakes.", 60, color="m", typed=False), H("*one at a time*", 420, 140, at=1.2))),
    S("🧠", "Trying to remember an answer is called active recall. It's one of the best studied ways to remember more.",
      B(0, 1, EMO("🧠", 40, 200), H("*active recall*", 330, 150, at=.4))),
    S("✅", "At the end, ask it which topics you got wrong most. That's your revision list.",
      B(0, 1, CHK(["Paste notes", "Quiz one by one", "Explain mistakes", "List weak topics"], 80, step=.8))),
))

# 6
T.append(topic(
    "make-ai-write-in-your-voice", "Make AI write emails that sound like you",
    ("✉️", "AI emails that", "sound like YOU", "g", "Teach AI <u>your tone</u>", ["samples", "tone", "edit"]),
    "AI emails often sound robotic. Here's the fix. ✉️\n\nPaste 2–3 emails or messages you actually wrote and say: \"Learn my tone from these. Now write a reply to this email in my style.\" Then edit the final draft — you're still the author.",
    "#emailtips #chatgpt #productivity #aiwriting #worksmarter",
    S("✉️", "AI written emails often sound robotic. Dear Sir, I hope this email finds you well. Here's the fix.",
      B(0, 1, BUB("AI", "I hope this email finds you well…", 60, color="r", typed=False), STAMP("robotic", 350, 300, at=1.2))),
    S("📋", "Paste two or three emails you actually wrote, and tell the AI: learn my tone from these.",
      B(0, 1, TILES([("✉️", "email 1"), ("✉️", "email 2"), ("💬", "message")], 60, step=.4), H("*your* real writing", 440, 140, at=1.4))),
    S("🖊️", "Then: now write a reply to this email, in my style.",
      B(0, 1, BUB("you", "Now reply to this email in my style. Keep it short.", 60, color="m", typed=False), H("in *my style*", 420, 150, at=1.2))),
    S("🎯", "It picks up your length, greetings and favourite phrases. The draft sounds like you wrote it.",
      B(0, 1, VS(("before", "^robotic^", "formal & long", "a"), ("after", "*you*", "your tone", "g"), 60, size=170))),
    S("✍️", "Always read and edit the final draft before sending. You're still the author.",
      B(0, 1, CHK(["Paste 2–3 samples", "Ask for your style", "Edit before sending"], 80, step=1.0))),
))

# 7
T.append(topic(
    "meeting-notes-to-action-items", "Turn messy meeting notes into a to-do list",
    ("📝", "Messy notes →", "clear to-do list", "g", "AI for <u>meeting notes</u>", ["decisions", "owners", "deadlines"]),
    "Messy meeting notes? Let AI sort them. 📝\n\nPaste your notes or transcript and ask: \"List decisions, action items with owner and deadline, and open questions.\" You get a clean summary to share in seconds.\n\nCheck names and dates before you send it — AI can mix them up.",
    "#productivity #meetings #chatgpt #worksmarter #aitools",
    S("📝", "Your meeting notes are a mess. Half sentences, arrows, random names. AI can clean that up in seconds.",
      B(0, 1, TERM(["- rahul -> deck?? fri", "- budget ok-ish", "- ask vendor re dates"], 60, title="your notes"), H("a *mess*", 480, 160, at=2.0))),
    S("📋", "Paste your notes or transcript, and ask for three lists.",
      B(0, 1, TILES([("✅", "decisions"), ("📌", "action items"), ("❓", "open questions")], 60, step=.4), H("*three* lists", 440, 150, at=1.4))),
    S("👤", "For action items, ask for an owner and a deadline for each one.",
      B(0, 1, CARD('<div class="lab">action items</div><div style="margin-top:10px">📌 Rahul · send deck · Friday<br>📌 Priya · call vendor · Tuesday</div>', 60),
        H("who, what, *when*", 460, 140, at=1.4))),
    S("📤", "Now you have a clean summary to share with the team.",
      B(0, 1, FLOW([("📝", "messy notes"), ("🤖", "AI"), ("📤", "clean summary")], 60, step=.6), H("ready to *share*", 520, 140, at=2.0))),
    S("⚠️", "Check names and dates before sending. AI can mix them up.",
      B(0, 1, CHK(["Paste notes", "Ask for 3 lists", "Owner + deadline", "Check names & dates"], 80, step=.8))),
))

# 8
T.append(topic(
    "explain-like-im-twelve", "Learn anything fast with one prompt",
    ("👶", "\"Explain it like", "I'm 12\"", "g", "Learn <u>anything</u> faster", ["simple words", "analogies", "go deeper"]),
    "Stuck on a hard topic? Ask AI: \"Explain it like I'm 12, using an everyday analogy.\" 👶\n\nThen go up a level: \"Now explain it like I'm a college student.\" Finally, explain it back in your own words and ask the AI what you got wrong.\n\nThat last step is where the learning sticks.",
    "#learning #studytips #chatgpt #selfimprovement #education",
    S("👶", "Stuck on a hard topic? This one prompt makes almost anything easy to understand.",
      B(0, 1, EMO("👶", 60, 220), H("explain it like *I'm 12*", 400, 130, at=.6))),
    S("🍕", "Ask AI to explain it like you're twelve, using an everyday analogy.",
      B(0, 1, BUB("you", "Explain inflation like I'm 12, with an everyday analogy.", 60, color="m", typed=False), H("use an *analogy*", 420, 140, at=1.2))),
    S("📈", "Once it clicks, level up. Now explain it like I'm a college student.",
      B(0, 1, TOKS(["age 12", "college", "expert"], 60, step=.5), H("*level up*", 360, 160, at=1.6))),
    S("🔁", "Finally, explain it back in your own words, and ask the AI what you got wrong.",
      B(0, 1, FLOW([("🗣️", "you explain"), ("🤖", "AI checks"), ("🧠", "it sticks")], 60, step=.6), H("*teach it back*", 520, 150, at=2.0))),
    S("✅", "That last step is where real learning happens.",
      B(0, 1, CHK(["Explain like I'm 12", "Level up", "Teach it back"], 80, step=1.0))),
))

# 9
T.append(topic(
    "plan-a-trip-with-ai", "Plan a whole trip with one AI prompt",
    ("🧳", "A full trip plan", "in one prompt", "g", "AI <u>trip planner</u> prompt", ["budget", "days", "pace"]),
    "Planning a trip? Give AI your real constraints. 🧳\n\nTell it: destination, number of days, budget, who's travelling, pace, and what you love. Ask for a day-by-day plan with rough costs. Then check timings, prices and bookings on official sites — AI can be out of date.",
    "#travel #travelplanning #chatgpt #aitools #budgettravel",
    S("🧳", "Planning a trip takes hours of tabs. AI can give you a full draft in one minute, if you prompt it right.",
      B(0, 1, EMO("🧳", 60, 220), H("a full plan in *1 minute*", 400, 120, at=.6))),
    S("📋", "Give it your real constraints. Where, how many days, budget, and who's going.",
      B(0, 1, TILES([("📍", "destination"), ("📅", "days"), ("💰", "budget"), ("👨‍👩‍👧", "who's going")], 60, step=.4, size=210))),
    S("🐢", "Add your pace and what you love. Relaxed or packed? Food, nature, history?",
      B(0, 1, VS(("pace", "*relaxed*", "or packed?", "g"), ("love", "^food & views^", "what excites you", "a"), 60, size=120))),
    S("🗓️", "Ask for a day by day plan, with rough costs and travel time between places.",
      B(0, 1, CARD('<div class="lab">day 1</div><div style="margin-top:10px">🌅 Fort · ☕ café · 🍛 street food<br>~₹1,800 · 40 min travel</div>', 60),
        H("*day by day*", 460, 150, at=1.4))),
    S("⚠️", "Then check timings, prices and bookings on official sites. AI info can be out of date.",
      B(0, 1, CHK(["Give real constraints", "Ask day by day", "Verify on official sites"], 80, step=1.0))),
))

# 10
T.append(topic(
    "excel-formulas-from-plain-english", "Get any Excel formula by describing it",
    ("📊", "Describe it.", "Get the formula", "g", "AI for <u>Excel & Sheets</u>", ["formulas", "explain", "test"]),
    "Can't remember Excel formulas? Describe what you want in plain English. 📊\n\nTell AI your columns and goal: \"Column A has dates, B has amounts. Total B for March only.\" It gives you the formula and explains each part. Test it on a few rows before trusting it.",
    "#excel #googlesheets #exceltips #chatgpt #productivity",
    S("📊", "You don't need to memorise Excel formulas anymore. Just describe what you want.",
      B(0, 1, EMO("📊", 60, 220), H("*describe* it", 400, 160, at=.6))),
    S("💬", "Tell the AI your columns and your goal. Column A has dates, B has amounts. Total B for March only.",
      B(0, 1, BUB("you", "A has dates, B has amounts. Total B for March only.", 60, color="m", typed=False), H("plain *English*", 420, 150, at=1.2))),
    S("🧮", "It gives you the formula, ready to paste.",
      B(0, 1, TERM(["=SUMIFS(B:B, A:A, \">=2026-03-01\",", "         A:A, \"<=2026-03-31\")"], 60, title="formula"), H("ready to *paste*", 460, 140, at=2.0))),
    S("🔍", "Ask it to explain each part, so you actually learn it.",
      B(0, 1, EMO("🔍", 40, 200), H("ask it to *explain*", 330, 140, at=.4))),
    S("✅", "Always test it on a few rows you can check by hand, before trusting it on the whole sheet.",
      B(0, 1, CHK(["Describe columns + goal", "Paste the formula", "Test on a few rows"], 80, step=1.0))),
))

# 11
T.append(topic(
    "fix-errors-with-ai", "Paste the error, not just the problem",
    ("🐞", "Stuck on an error?", "Paste the whole thing", "g", "Debug faster with <u>AI</u>", ["full error", "what you tried", "explain"]),
    "Stuck on an error message — in code, an app or a spreadsheet? 🐞\n\nPaste the full error, what you were trying to do, and what you already tried. Ask AI to explain the cause in simple words before giving the fix. You'll solve it faster and learn why.",
    "#coding #programming #debugging #chatgpt #developers",
    S("🐞", "Stuck on an error? Most people tell AI, it's not working. That's why the answer doesn't help.",
      B(0, 1, BUB("you", "it's not working pls fix", 60, color="r", typed=False), STAMP("too vague", 330, 300, at=1.2))),
    S("📋", "Paste the full error message. Every line. The details matter.",
      B(0, 1, TERM(["TypeError: Cannot read properties", "of undefined (reading 'map')", "at App.jsx:14"], 60, title="error"), H("the *full* error", 480, 140, at=2.0))),
    S("🎯", "Add what you were trying to do, and what you already tried.",
      B(0, 1, TILES([("📋", "full error"), ("🎯", "your goal"), ("🔁", "what you tried")], 60, step=.4), H("give it *context*", 440, 140, at=1.4))),
    S("💡", "Ask it to explain the cause in simple words, before giving the fix.",
      B(0, 1, BUB("AI", "The list is empty on first load, so .map runs on undefined…", 60, typed=False), H("*why*, then fix", 420, 150, at=1.2))),
    S("✅", "You'll solve it faster, and understand it next time.",
      B(0, 1, CHK(["Paste the full error", "Say your goal", "List what you tried", "Ask why first"], 80, step=.8))),
))

# 12
T.append(topic(
    "google-lens-tricks", "5 things you can do with Google Lens",
    ("📸", "Point your camera.", "Get answers", "g", "<u>Google Lens</u> tricks", ["translate", "copy text", "identify"]),
    "Your phone camera can do a lot more than take photos. 📸\n\nWith Google Lens you can translate menus and signs, copy text from paper, identify plants and landmarks, find a product you see, and get help with homework problems.\n\nIt's built into the Google app and many Android cameras.",
    "#googlelens #google #phonetricks #android #techtips",
    S("📸", "Your phone camera can do much more than take photos. Here's what Google Lens can do.",
      B(0, 1, EMO("📸", 60, 220), H("*point* and ask", 400, 150, at=.6))),
    S("🌐", "Point it at a menu or sign in another language, and see the translation on top of the image.",
      B(0, 1, VS(("menu", "^🇯🇵^", "can't read it", "a"), ("Lens", "*🇬🇧*", "translated live", "g"), 60))),
    S("📋", "Copy text from paper, a whiteboard or a book, straight to your phone or computer.",
      B(0, 1, FLOW([("📄", "paper"), ("📸", "Lens"), ("📋", "copied text")], 60, step=.6), H("paper *→* text", 520, 150, at=2.0))),
    S("🌿", "Identify plants, animals and landmarks. Or find a product you just saw.",
      B(0, 1, TILES([("🌿", "plants"), ("🏛️", "landmarks"), ("👟", "products")], 60, step=.4), H("*what* is this?", 440, 150, at=1.4))),
    S("✅", "It's in the Google app, and built into many Android cameras. Try it on your next menu.",
      B(0, 1, CHK(["Translate", "Copy text", "Identify", "Shop similar"], 80, step=.8))),
))

# 13
T.append(topic(
    "circle-to-search", "Search anything on your screen without leaving the app",
    ("⭕", "Circle it.", "Search it.", "g", "<u>Circle to Search</u> explained", ["long-press", "circle", "results"]),
    "See something on your screen you want to look up? ⭕\n\nOn many newer Android phones, Circle to Search lets you long-press the home button or navigation bar, then circle, tap or scribble on anything — a product in a video, a word, a place — to search it without switching apps.\n\nCheck your phone's settings to see if it's supported.",
    "#circletosearch #android #samsung #pixel #phonetricks",
    S("⭕", "Watching a video and spot shoes you like? You don't need to screenshot and switch apps.",
      B(0, 1, EMO("👟", 60, 220), H("*don't* switch apps", 400, 140, at=.6))),
    S("👆", "On many newer Android phones, long press the home button or the navigation bar.",
      B(0, 1, EMO("👆", 40, 200), H("*long-press* home", 330, 150, at=.4))),
    S("⭕", "Then circle, tap or scribble on anything on screen. A product, a word, a place.",
      B(0, 1, TILES([("👟", "a product"), ("🔤", "a word"), ("📍", "a place")], 60, step=.4), H("just *circle* it", 440, 150, at=1.4))),
    S("🔎", "Search results appear right there, on top of the app you're using.",
      B(0, 1, FLOW([("📱", "any app"), ("⭕", "circle"), ("🔎", "results")], 60, step=.6), H("search *in place*", 520, 140, at=2.0))),
    S("⚙️", "It's called Circle to Search. Check your phone's settings to see if yours supports it.",
      B(0, 1, CHK(["Long-press home", "Circle anything", "Results on top"], 80, step=1.0))),
))

# 14
T.append(topic(
    "better-ai-image-prompts", "How to write AI image prompts that look pro",
    ("🎨", "Better AI images", "start with 5 words", "g", "The <u>image prompt</u> recipe", ["subject", "style", "lighting"]),
    "AI images look generic when the prompt is generic. 🎨\n\nUse this recipe: subject + setting + style + lighting + camera/composition. Example: \"a chai stall at dawn in old Ahmedabad, watercolour style, soft golden light, wide shot.\" Change one part at a time to see what it does.\n\nDon't use real people's faces or famous characters.",
    "#aiart #aiimage #midjourney #promptengineering #digitalart",
    S("🎨", "Your AI images look generic? The prompt is probably generic too. Here's the recipe.",
      B(0, 1, BUB("you", "a tea shop", 60, color="m", typed=False), STAMP("too plain", 330, 300, at=1.2), H("the *recipe*", 520, 150, at=1.8))),
    S("🧩", "Five parts. Subject, setting, style, lighting, and camera or composition.",
      B(0, 1, TOKS(["subject", "setting", "style", "lighting", "camera"], 60, step=.3), H("*five* parts", 380, 150, at=1.8))),
    S("☕", "Example: a chai stall at dawn in an old city street, watercolour style, soft golden light, wide shot.",
      B(0, 1, CARD('<div class="lab">prompt</div><div style="margin-top:10px">a chai stall at dawn in an old city street, watercolour style, soft golden light, wide shot</div>', 60),
        H("*specific* = beautiful", 480, 130, at=1.6))),
    S("🔁", "Change one part at a time. Swap watercolour for photo, or dawn for night, and see what happens.",
      B(0, 1, VS(("watercolour", "*🎨*", "soft & artsy", "g"), ("photo", "^📷^", "realistic", "a"), 60))),
    S("⚠️", "And skip real people's faces and famous characters. Create something original.",
      B(0, 1, CHK(["Subject + setting", "Style + lighting", "Camera / shot", "Keep it original"], 80, step=.8))),
))

# 15
T.append(topic(
    "magic-eraser-photo-cleanup", "Remove anything from your photos in seconds",
    ("🧽", "Erase strangers", "from your photos", "g", "AI <u>object eraser</u>", ["select", "erase", "fill"]),
    "A stranger walked into your perfect photo? 🧽\n\nMany phones now have an AI eraser built into the gallery or photos app — names include Magic Eraser, Object Eraser and Clean Up. Circle the object, and AI fills the gap with what it guesses was behind it.\n\nWorks best on small objects and simple backgrounds.",
    "#photoediting #smartphone #aiphotos #phonetricks #photography",
    S("🧽", "The perfect photo, ruined by a stranger in the background. Your phone can fix that in seconds.",
      B(0, 1, EMO("📸", 60, 220), H("*erase* the stranger", 400, 140, at=.6))),
    S("📱", "Many phones have an AI eraser built into the gallery. Names include Magic Eraser, Object Eraser and Clean Up.",
      B(0, 1, TILES([("🧽", "Magic Eraser"), ("🧹", "Object Eraser"), ("✨", "Clean Up")], 60, step=.4), H("check your *gallery*", 440, 130, at=1.4))),
    S("⭕", "Open the photo, choose edit, then circle or tap the object you want gone.",
      B(0, 1, FLOW([("🖼️", "photo"), ("⭕", "circle it"), ("✨", "erase")], 60, step=.6), H("*circle* it", 520, 160, at=2.0))),
    S("🧠", "AI fills the gap with what it guesses was behind the object.",
      B(0, 1, EMO("🧠", 40, 200), H("AI *imagines* the gap", 330, 130, at=.4))),
    S("✅", "It works best on small objects and simple backgrounds. Zoom in to check the edges.",
      B(0, 1, CHK(["Small objects", "Simple backgrounds", "Zoom to check"], 80, step=1.0))),
))

# 16
T.append(topic(
    "auto-captions-for-videos", "Add captions to your videos automatically",
    ("💬", "Captions in", "one tap", "g", "Auto <u>captions</u> for reels", ["speech to text", "edit", "style"]),
    "Lots of people watch videos on mute — captions keep them watching. 💬\n\nMost video editors, including CapCut and Instagram's own editor, can auto-generate captions using speech-to-text. Generate, then fix names and spellings, and style them big and readable.",
    "#contentcreator #reels #capcut #videoediting #captions",
    S("💬", "Lots of people watch videos on mute. Without captions, they swipe away.",
      B(0, 1, EMO("🔇", 60, 220), H("watching on *mute*", 400, 140, at=.6))),
    S("🎙️", "Most video editors can now generate captions automatically, using speech to text.",
      B(0, 1, FLOW([("🎙️", "your voice"), ("🤖", "speech to text"), ("💬", "captions")], 60, step=.6), H("*auto* captions", 520, 150, at=2.0))),
    S("📱", "Look for auto captions in editors like CapCut, or in Instagram's own editor.",
      B(0, 1, TILES([("✂️", "CapCut"), ("📸", "Instagram"), ("🎬", "other editors")], 60, step=.4), H("one *tap*", 440, 160, at=1.4))),
    S("✏️", "Then fix names and spellings. AI often gets brand names and Indian names wrong.",
      B(0, 1, VS(("AI heard", "^Pre ya^", "oops", "a"), ("you fix", "*Priya*", "correct", "g"), 60, size=170))),
    S("✅", "Make them big, high contrast, and away from the bottom edge, where buttons cover them.",
      B(0, 1, CHK(["Auto-generate", "Fix names", "Big & readable", "Avoid bottom edge"], 80, step=.8))),
))

# 17
T.append(topic(
    "tailor-your-resume-with-ai", "Tailor your resume to every job in 2 minutes",
    ("📄", "One resume", "for every job? No", "g", "Tailor your <u>resume</u> with AI", ["job description", "keywords", "truthful"]),
    "Sending the same resume everywhere? 📄\n\nPaste your resume and the job description into AI. Ask: \"Which skills from the job are missing or buried in my resume? Rewrite my bullet points to highlight them — without inventing anything.\" Then edit it yourself.\n\nNever add skills you don't have.",
    "#resume #jobsearch #careertips #chatgpt #jobs",
    S("📄", "Sending the same resume to every job? That's why you're not getting calls.",
      B(0, 1, EMO("📄", 60, 220), H("same resume *everywhere*?", 400, 120, at=.6))),
    S("📋", "Paste your resume and the job description into AI.",
      B(0, 1, VS(("your", "*resume*", "", "g"), ("their", "^job post^", "", "a"), 60, size=150))),
    S("🔍", "Ask: which skills from this job are missing or buried in my resume?",
      B(0, 1, BUB("you", "Which skills from this job are missing or buried in my resume?", 60, color="m", typed=False), H("find the *gaps*", 420, 150, at=1.2))),
    S("✍️", "Then ask it to rewrite your bullet points to highlight those skills, without inventing anything.",
      B(0, 1, BUB("you", "Rewrite my bullets to highlight them. Don't invent anything.", 60, color="m", typed=False), H("*don't invent*", 420, 150, at=1.2))),
    S("✅", "Edit the result yourself. Never add skills you don't really have.",
      B(0, 1, CHK(["Paste resume + job post", "Find the gaps", "Rewrite bullets", "Stay truthful"], 80, step=.8))),
))

# 18
T.append(topic(
    "practice-interviews-with-ai", "Practice job interviews with AI",
    ("🎤", "Mock interview,", "anytime, free", "g", "AI <u>interview practice</u>", ["role-play", "voice mode", "feedback"]),
    "Nervous about an interview? Practise with AI first. 🎤\n\nAsk it to act as an interviewer for the exact role, ask one question at a time, and give feedback on each answer. If your assistant has a voice mode, practise out loud — it feels much closer to the real thing.",
    "#interviewtips #jobsearch #careertips #chatgpt #jobinterview",
    S("🎤", "Nervous about a job interview? You can practise with AI, anytime, for free.",
      B(0, 1, EMO("🎤", 60, 220), H("*practise* first", 400, 150, at=.6))),
    S("🎭", "Ask it to act as an interviewer for the exact role and company type.",
      B(0, 1, BUB("you", "Act as an interviewer for a junior data analyst role at a fintech startup.", 60, color="m", typed=False), H("*role-play*", 440, 160, at=1.2))),
    S("❓", "Tell it to ask one question at a time, and wait for your answer.",
      B(0, 1, EMO("❓", 40, 200), H("*one* question at a time", 330, 120, at=.4))),
    S("📝", "After each answer, ask for feedback. What was strong, what was missing, and a better version.",
      B(0, 1, TILES([("💪", "strong"), ("🕳️", "missing"), ("✨", "better version")], 60, step=.4), H("honest *feedback*", 440, 140, at=1.4))),
    S("🗣️", "If your assistant has a voice mode, practise out loud. It feels much closer to the real thing.",
      B(0, 1, CHK(["Set the role", "One question at a time", "Feedback each answer", "Practise out loud"], 80, step=.8))),
))

# 19
T.append(topic(
    "ai-language-practice-partner", "Use AI as your language practice partner",
    ("🗣️", "A language partner", "that never gets tired", "g", "Practise <u>any language</u> with AI", ["role-play", "corrections", "level"]),
    "Learning a new language? AI can be a patient practice partner. 🗣️\n\nTell it your level and ask it to chat with you in that language using simple words, correct your mistakes gently, and explain them in your own language. Role-play real situations like ordering food or a job interview.",
    "#languagelearning #learnenglish #chatgpt #studytips #aitools",
    S("🗣️", "Learning English, French, or any language? AI can be a practice partner that never gets tired.",
      B(0, 1, EMO("🗣️", 60, 220), H("a *patient* partner", 400, 140, at=.6))),
    S("📶", "Tell it your level. I'm a beginner. Use simple words and short sentences.",
      B(0, 1, TOKS(["beginner", "intermediate", "advanced"], 60, step=.5), H("set your *level*", 360, 150, at=1.6))),
    S("✏️", "Ask it to correct your mistakes gently, and explain each one in your own language.",
      B(0, 1, BUB("AI", "Small fix: \"I goed\" → \"I went\". 'Go' is irregular.", 60, typed=False), H("gentle *corrections*", 420, 140, at=1.2))),
    S("🍽️", "Role play real situations. Ordering food, asking for directions, a job interview.",
      B(0, 1, TILES([("🍽️", "ordering food"), ("🗺️", "directions"), ("💼", "interview")], 60, step=.4), H("*real* situations", 440, 140, at=1.4))),
    S("✅", "Ten minutes a day adds up fast.",
      B(0, 1, CHK(["Set your level", "Ask for corrections", "Role-play situations", "10 min a day"], 80, step=.8))),
))

# 20
T.append(topic(
    "compare-anything-in-a-table", "Ask AI for a comparison table",
    ("📋", "Confused between", "two options?", "g", "The <u>comparison table</u> prompt", ["criteria", "table", "verify"]),
    "Can't decide between two phones, courses or plans? 📋\n\nAsk AI: \"Compare A and B in a table on price, pros, cons and who it's best for.\" Tables make differences obvious. Then verify prices and specs on official sites — AI data can be outdated.",
    "#chatgpt #productivity #decisionmaking #techtips #aitools",
    S("📋", "Confused between two phones, two courses, or two plans? Ask AI for a table.",
      B(0, 1, VS(("option", "*A*", "", "g"), ("option", "^B^", "", "a"), 60, size=220))),
    S("💬", "Prompt: compare A and B in a table, on price, pros, cons, and who it's best for.",
      B(0, 1, BUB("you", "Compare A and B in a table: price, pros, cons, best for.", 60, color="m", typed=False), H("ask for a *table*", 420, 140, at=1.2))),
    S("👀", "Tables make differences jump out. Much easier than reading paragraphs.",
      B(0, 1, CARD('<div class="lab">comparison</div><div style="margin-top:10px">💰 Price · A ₹ · B ₹₹<br>👍 Pros · A battery · B camera<br>🎯 Best for · A students · B creators</div>', 60),
        H("differences *jump out*", 520, 120, at=1.6))),
    S("➕", "Add your own criteria. Battery life, resale value, after sales service.",
      B(0, 1, TILES([("🔋", "battery"), ("💸", "resale"), ("🛠️", "service")], 60, step=.4), H("*your* criteria", 440, 150, at=1.4))),
    S("⚠️", "Then verify prices and specs on official sites. AI data can be outdated.",
      B(0, 1, CHK(["Ask for a table", "Add your criteria", "Verify on official sites"], 80, step=1.0))),
))

# 21
T.append(topic(
    "ask-ai-to-argue-against-you", "Ask AI to argue against your idea",
    ("🥊", "Make AI disagree", "with you", "g", "The <u>devil's advocate</u> prompt", ["blind spots", "risks", "decide"]),
    "AI tends to agree with you. Flip that. 🥊\n\nBefore a big decision, ask: \"Argue against this plan. What are the strongest reasons it could fail?\" Then ask what would need to be true for it to work. You'll spot blind spots before they cost you.",
    "#decisionmaking #criticalthinking #chatgpt #startups #productivity",
    S("🥊", "AI chatbots tend to agree with you. Great idea! That's not always helpful.",
      B(0, 1, BUB("AI", "What a great idea! 🎉", 60, typed=False), STAMP("not helpful", 300, 300, at=1.2))),
    S("😈", "Before a big decision, ask it to argue against you. What are the strongest reasons this could fail?",
      B(0, 1, BUB("you", "Argue against my plan. Give the strongest reasons it could fail.", 60, color="m", typed=False), H("play *devil's advocate*", 440, 120, at=1.2))),
    S("🕳️", "You'll see risks and blind spots you missed.",
      B(0, 1, TILES([("💸", "hidden costs"), ("⏰", "timing"), ("🧍", "competition")], 60, step=.4), H("*blind spots*", 440, 150, at=1.4))),
    S("🔧", "Then ask: what would need to be true for this to work? That turns fears into a checklist.",
      B(0, 1, FLOW([("😈", "risks"), ("🔧", "what must be true"), ("✅", "checklist")], 60, step=.6), H("fears *→* checklist", 520, 140, at=2.0))),
    S("✅", "Use it for business ideas, job offers, and big purchases.",
      B(0, 1, CHK(["Argue against me", "List blind spots", "What must be true?"], 80, step=1.0))),
))

# 22
T.append(topic(
    "summarise-youtube-videos", "Get the key points of a long video in seconds",
    ("▶️", "1-hour video?", "Get the key points", "g", "Summarise <u>long videos</u> with AI", ["transcript", "key points", "timestamps"]),
    "Don't have an hour for that video? ▶️\n\nMany YouTube videos have a transcript (look for \"Show transcript\" in the description). Copy it into an AI assistant and ask for the key points with timestamps — then watch only the parts you need. Some assistants can also read a video link directly.",
    "#youtube #productivity #studytips #chatgpt #learning",
    S("▶️", "A one hour video, and you only need the useful bits. Here's the shortcut.",
      B(0, 1, NUM(0, 60, 60, " min", label="the video", size=240, dur=1.0), H("you need *5*", 420, 160, at=1.2))),
    S("📜", "Many YouTube videos have a transcript. Look for show transcript in the description.",
      B(0, 1, EMO("📜", 40, 200), H("*show transcript*", 330, 140, at=.4))),
    S("📋", "Copy it into an AI assistant, and ask for the key points with timestamps.",
      B(0, 1, FLOW([("📜", "transcript"), ("🤖", "AI"), ("📌", "key points")], 60, step=.6), H("+ *timestamps*", 520, 150, at=2.0))),
    S("⏩", "Now watch only the parts you actually need.",
      B(0, 1, TOKS(["03:10 setup", "18:45 the trick", "41:20 results"], 60, step=.5), H("jump *straight there*", 380, 130, at=1.8))),
    S("✅", "Some assistants can read a video link directly. Either way, you save a lot of time.",
      B(0, 1, CHK(["Open transcript", "Ask for key points", "Jump to timestamps"], 80, step=1.0))),
))

# 23
T.append(topic(
    "notebooklm-audio-overviews", "Turn your notes into a podcast with AI",
    ("🎧", "Your notes,", "as a podcast", "g", "<u>NotebookLM</u> audio overviews", ["upload sources", "AI hosts", "listen"]),
    "Want to listen to your notes while you commute? 🎧\n\nGoogle's NotebookLM lets you upload your own sources — PDFs, docs, links — and generate an \"audio overview\": two AI voices discussing your material like a podcast. Its answers are grounded in what you uploaded, with citations.\n\nStill double-check anything important.",
    "#notebooklm #google #studytips #productivity #aitools",
    S("🎧", "What if your study notes could become a podcast you listen to on the way to college or work?",
      B(0, 1, EMO("🎧", 60, 220), H("notes *→* podcast", 400, 140, at=.6))),
    S("📚", "Google's NotebookLM lets you upload your own sources. PDFs, docs, and links.",
      B(0, 1, TILES([("📄", "PDFs"), ("📝", "docs"), ("🔗", "links")], 60, step=.4), H("*your* sources", 440, 150, at=1.4))),
    S("🎙️", "Then generate an audio overview. Two AI voices discuss your material, like a podcast.",
      B(0, 1, BUB("host 1", "So the big idea in chapter three is…", 60, typed=False), BUB("host 2", "Right, and here's why it matters…", 360, color="v", typed=False, at=.8))),
    S("📌", "Its answers are grounded in what you uploaded, with citations back to your sources.",
      B(0, 1, EMO("📌", 40, 200), H("grounded in *your* files", 330, 130, at=.4))),
    S("✅", "Great for revision and long reports. But still double check anything important.",
      B(0, 1, CHK(["Upload sources", "Generate audio", "Listen on the go", "Double-check facts"], 80, step=.8))),
))

# 24
T.append(topic(
    "never-share-this-with-ai", "5 things you should never paste into an AI chatbot",
    ("🔒", "Never paste these", "into AI", "r", "AI <u>privacy</u> rules", ["passwords", "OTPs", "ID numbers"]),
    "AI chatbots are useful, but don't treat them like a diary or a vault. 🔒\n\nNever paste passwords, OTPs, card or bank details, government ID numbers, or confidential work data. Chats may be stored and, depending on settings, used to improve models. Check your assistant's privacy settings and remove personal details before pasting.",
    "#privacy #cybersecurity #chatgpt #aisafety #datasafety",
    S("🔒", "AI chatbots are useful. But there are things you should never paste into them.",
      B(0, 1, EMO("🔒", 60, 220), H("*never* paste these", 400, 140, at=.6))),
    S("🔑", "Passwords and OTPs. No real service needs an AI chat to see them.",
      B(0, 1, TILES([("🔑", "passwords"), ("🔢", "OTPs")], 60, step=.5, size=260), H("~never~", 440, 160, at=1.2))),
    S("💳", "Card numbers, bank details, and government ID numbers.",
      B(0, 1, TILES([("💳", "card numbers"), ("🏦", "bank details"), ("🪪", "ID numbers")], 60, step=.4), H("~never~", 440, 160, at=1.4))),
    S("💼", "And confidential work data, unless your company approves that tool. Chats may be stored, and depending on settings, used to improve models.",
      B(0, 1, EMO("💼", 40, 200), H("check your *privacy settings*", 330, 120, at=.4))),
    S("✅", "Tip: replace names and numbers with placeholders before pasting.",
      B(0, 1, CHK(["No passwords or OTPs", "No card / ID numbers", "Use placeholders", "Check privacy settings"], 80, step=.8))),
))

# 25
T.append(topic(
    "fact-check-ai-in-3-steps", "Fact-check any AI answer in 3 steps",
    ("✅", "AI sounded sure.", "Was it right?", "a", "<u>Fact-check</u> AI in 3 steps", ["sources", "cross-check", "official"]),
    "AI can sound confident and still be wrong. ✅\n\nThree quick checks: 1) Ask for sources and open them — make sure they exist and say what AI claims. 2) Ask a second AI or search the claim yourself. 3) For money, health or legal topics, confirm with an official site or a professional.",
    "#factcheck #ai #chatgpt #misinformation #criticalthinking",
    S("✅", "AI can sound one hundred percent sure, and still be wrong. Here's a three step fact check.",
      B(0, 1, BUB("AI", "Definitely! The deadline is March 31st. ✅", 60, typed=False), STAMP("really?", 380, 300, at=1.2))),
    S("🔗", "Step one: ask for sources, and actually open them. Do they exist? Do they say what the AI claims?",
      B(0, 1, H("1 · *open the sources*", 60, 130), TILES([("🔗", "does it exist?"), ("📖", "does it match?")], 280, step=.5, size=260, at=.4))),
    S("🔁", "Step two: cross check. Search the claim yourself, or ask a different AI.",
      B(0, 1, H("2 · *cross-check*", 60, 130), FLOW([("🤖", "AI #1"), ("🔎", "search"), ("🤖", "AI #2")], 300, step=.6, at=.4))),
    S("🏛️", "Step three: for money, health or legal topics, confirm on an official site, or with a professional.",
      B(0, 1, H("3 · *go official*", 60, 130), TILES([("💰", "money"), ("🩺", "health"), ("⚖️", "legal")], 280, step=.4, at=.4))),
    S("🧠", "AI is a great first draft. Not the final word.",
      B(0, 1, CHK(["Open the sources", "Cross-check", "Official for big stuff"], 80, step=1.0))),
))

# 26
T.append(topic(
    "set-custom-instructions", "Set up AI once so it always answers your way",
    ("⚙️", "Tell AI once.", "It remembers", "g", "AI <u>custom instructions</u>", ["who you are", "tone", "format"]),
    "Tired of repeating \"keep it short\" in every chat? ⚙️\n\nMost AI assistants have a personalisation setting — called custom instructions, personalisation or similar. Tell it once who you are, how you like answers (short, bullet points, simple English, Hinglish) and what to avoid. Every new chat follows it.",
    "#chatgpt #productivity #aitips #gemini #claude",
    S("⚙️", "Typing keep it short and use simple English in every single chat? Set it once instead.",
      B(0, 1, EMO("⚙️", 60, 220), H("set it *once*", 400, 150, at=.6))),
    S("🛠️", "Most AI assistants have a personalisation setting, called custom instructions or similar.",
      B(0, 1, FLOW([("⚙️", "settings"), ("👤", "personalise"), ("📝", "instructions")], 60, step=.6), H("find it in *settings*", 520, 140, at=2.0))),
    S("👤", "Tell it who you are. I'm a student, a developer, a small business owner.",
      B(0, 1, TILES([("🎓", "student"), ("💻", "developer"), ("🏪", "business")], 60, step=.4), H("*who* you are", 440, 150, at=1.4))),
    S("📐", "And how you like answers. Short, bullet points, simple English, examples from India.",
      B(0, 1, CARD('<div class="lab">my instructions</div><div style="margin-top:10px">• Keep it short<br>• Bullet points<br>• Indian examples</div>', 60),
        H("*how* you like it", 480, 140, at=1.4))),
    S("✅", "Every new chat follows it automatically. You can change it anytime.",
      B(0, 1, CHK(["Open settings", "Who you are", "How to answer", "Update anytime"], 80, step=.8))),
))

# 27
T.append(topic(
    "break-big-tasks-into-steps", "Why AI does better with one step at a time",
    ("🪜", "Big task?", "Break it into steps", "g", "<u>Step-by-step</u> prompting", ["outline", "one part", "review"]),
    "Asking AI for a whole business plan, essay or app in one go usually gives a shallow result. 🪜\n\nInstead, ask for an outline first. Approve or change it, then ask for one section at a time, reviewing each before moving on. You stay in control, and each part gets more depth.",
    "#promptengineering #chatgpt #productivity #writing #aitips",
    S("🪜", "Asking AI to write a full business plan in one go? You'll get something long, and shallow.",
      B(0, 1, BUB("you", "Write my full business plan.", 60, color="m", typed=False), STAMP("too big", 350, 300, at=1.2))),
    S("📑", "Instead, ask for an outline first.",
      B(0, 1, TERM(["1. Problem", "2. Customers", "3. Pricing", "4. Marketing"], 60, title="outline"), H("*outline* first", 480, 150, at=2.0))),
    S("✏️", "Approve it, or change it. Add sections, remove others. You're in control.",
      B(0, 1, EMO("✏️", 40, 200), H("*you* decide the shape", 330, 130, at=.4))),
    S("🔁", "Then ask for one section at a time, and review each before moving on.",
      B(0, 1, FLOW([("1️⃣", "section 1"), ("👀", "review"), ("2️⃣", "next")], 60, step=.6), H("*one* at a time", 520, 150, at=2.0))),
    S("✅", "Each part gets more depth, and you catch mistakes early.",
      B(0, 1, VS(("one shot", "^shallow^", "", "a"), ("step by step", "*deep*", "", "g"), 60, size=170))),
))

# 28
T.append(topic(
    "plan-meals-and-groceries-with-ai", "Plan a week of meals and groceries in one prompt",
    ("🥗", "A week of meals", "+ grocery list", "g", "AI <u>meal planner</u>", ["preferences", "budget", "list"]),
    "\"What should we cook?\" every day? 🥗\n\nTell AI your diet, family size, budget, cooking time and what's already in your kitchen. Ask for a 7-day plan using overlapping ingredients, plus one combined grocery list grouped by section.\n\nFor medical diets, follow your doctor's or dietitian's advice.",
    "#mealprep #mealplanning #chatgpt #cooking #lifehacks",
    S("🥗", "What should we cook today? Asked every single day. Let AI plan the whole week.",
      B(0, 1, EMO("🥗", 60, 220), H("plan the *whole week*", 400, 130, at=.6))),
    S("📋", "Tell it your diet, family size, budget, and how much time you have to cook.",
      B(0, 1, TILES([("🥦", "veg / non-veg"), ("👨‍👩‍👧", "family size"), ("💰", "budget"), ("⏰", "time")], 60, step=.4, size=210))),
    S("🧺", "Add what's already in your kitchen, so nothing goes to waste.",
      B(0, 1, BUB("you", "I already have rice, dal, potatoes, paneer and spinach.", 60, color="m", typed=False), H("*use* what you have", 420, 140, at=1.2))),
    S("🛒", "Ask for a seven day plan using overlapping ingredients, plus one grocery list grouped by section.",
      B(0, 1, FLOW([("📅", "7-day plan"), ("🔁", "shared items"), ("🛒", "one list")], 60, step=.6), H("*one* grocery list", 520, 140, at=2.0))),
    S("✅", "For medical diets, follow your doctor's or dietitian's advice.",
      B(0, 1, CHK(["Diet + budget + time", "What you already have", "7 days + one list"], 80, step=1.0))),
))

# 29
T.append(topic(
    "ai-for-quick-presentations", "Make a presentation outline in 60 seconds",
    ("🖥️", "A presentation", "in 60 seconds", "g", "AI for <u>presentations</u>", ["audience", "slides", "speaker notes"]),
    "Presentation tomorrow? Start with AI, finish with you. 🖥️\n\nTell it the topic, audience, time limit and goal. Ask for a slide-by-slide outline — title, 3 bullets and speaker notes for each. Then add your own examples and data, and check every fact.\n\nThe ideas should be yours; AI just saves the blank-page time.",
    "#presentation #powerpoint #chatgpt #productivity #students",
    S("🖥️", "Presentation tomorrow, and you're staring at a blank slide? Start with AI.",
      B(0, 1, EMO("🖥️", 60, 220), H("no more *blank slide*", 400, 130, at=.6))),
    S("📋", "Tell it the topic, the audience, the time limit, and your goal.",
      B(0, 1, TILES([("📌", "topic"), ("👥", "audience"), ("⏰", "10 minutes"), ("🎯", "goal")], 60, step=.4, size=210))),
    S("🗂️", "Ask for a slide by slide outline. A title, three bullets, and speaker notes for each.",
      B(0, 1, CARD('<div class="lab">slide 3</div><div style="margin-top:10px">Why it matters<br>• point · point · point<br><span style="opacity:.7">🗣️ speaker notes…</span></div>', 60),
        H("slide *by* slide", 500, 140, at=1.4))),
    S("✍️", "Then add your own examples and data, and check every fact.",
      B(0, 1, EMO("✍️", 40, 200), H("add *your* examples", 330, 140, at=.4))),
    S("✅", "AI saves the blank page time. The ideas and story should be yours.",
      B(0, 1, CHK(["Topic + audience + time", "Slide-by-slide outline", "Add your examples", "Check facts"], 80, step=.8))),
))

# 30
T.append(topic(
    "voice-typing-is-faster", "Stop typing your prompts — speak them",
    ("🎙️", "Speak your prompts,", "get better answers", "g", "Use <u>voice typing</u> with AI", ["faster", "more detail", "edit"]),
    "Typing long prompts on a phone is slow — so we write short, vague ones. 🎙️\n\nUse your keyboard's microphone or the assistant's voice input and just talk through the whole situation. You naturally give more context, which gets better answers. Quickly fix any wrongly heard words before sending.",
    "#voicetyping #productivity #chatgpt #phonetricks #aitips",
    S("🎙️", "Typing on a phone is slow, so our prompts end up short and vague. Try speaking instead.",
      B(0, 1, VS(("typing", "^😩^", "short & vague", "a"), ("speaking", "*🎙️*", "rich & detailed", "g"), 60))),
    S("⌨️", "Tap the microphone on your keyboard, or the voice input in your AI app.",
      B(0, 1, EMO("🎙️", 40, 200), H("tap the *mic*", 330, 160, at=.4))),
    S("🗣️", "Just talk through the whole situation, like you're explaining it to a friend.",
      B(0, 1, BUB("you (speaking)", "So I'm planning a birthday for my mom, around 20 people, budget is about ten thousand…", 60, color="m", typed=False),
        H("talk like a *friend*", 460, 140, at=1.4))),
    S("📈", "You naturally give much more context when you speak. And more context means better answers.",
      B(0, 1, LAB("context in your prompt", 20), BARS([("Typed", 25, "a"), ("Spoken", 85, "g")], 100, show=False), H("more context = *better*", 420, 120, at=1.4))),
    S("✅", "Quickly fix any wrongly heard words before you send.",
      B(0, 1, CHK(["Tap the mic", "Explain everything", "Fix misheard words"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 30
