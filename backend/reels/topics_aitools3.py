"""Learn AI Daily — AI Tools & Tips, Part 3: 21 hand-written reels, midnight-purple theme.

AI for everyday work, study, creators and small businesses. Tool-agnostic; honest about checking outputs.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="midnight-purple", header="LEARN AI DAILY · AI TOOLS & TIPS", end_tag="AI, MADE USEFUL",
              end_line="Follow Learn AI Daily for one AI trick every day.")
CTA_TAGS = "#learnai #aitools #chatgpt"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "ai-product-descriptions-small-business", "Write product descriptions in minutes with AI",
    ("🛍️", "Product listings", "in minutes", "g", "AI for <u>product descriptions</u>", ["key features", "buyer benefits", "check facts"]),
    "Selling on Instagram, Meesho, Amazon or your own site? AI can draft product descriptions fast. 🛍️\n\nGive it the real facts — material, size, use, price range, who it's for — and ask: \"Write a 60-word product description focused on benefits for the buyer, plus 5 bullet points and 3 search keywords.\" Then check every claim. Never let AI invent features, certifications or reviews.",
    "#smallbusiness #ecommerce #ai #chatgpt #seller",
    S("🛍️", "Running a small online shop? Writing descriptions for fifty products takes forever. AI can draft them in minutes.",
      B(0, 1, EMO("🛍️", 60, 220), H("50 listings, *fast*", 400, 150, at=.6))),
    S("📋", "Give it the real facts. Material, size, use, and who it's for.",
      B(0, 1, TILES([("🧵", "material"), ("📏", "size"), ("👤", "who it's for")], 60, step=.4), H("*real* facts only", 440, 150, at=1.4))),
    S("💬", "Ask for a short description focused on buyer benefits, plus bullet points and search keywords.",
      B(0, 1, CARD("Write a <b>60-word</b> description focused on <b>buyer benefits</b>, plus <b>5 bullets</b> and <b>3 search keywords</b>.", 60))),
    S("⚖️", "Features say what it is. Benefits say why the buyer should care.",
      B(0, 1, VS(("feature", "*cotton*", "", "g"), ("benefit", "*cool in summer*", "", "g"), 60, size=130))),
    S("✅", "Then check every claim. Never let AI invent features, certifications, or reviews.",
      B(0, 1, CHK(["Feed real facts", "Benefits + keywords", "No invented claims"], 80, step=1.0))),
))

# 2
T.append(topic(
    "reply-to-customer-reviews-with-ai", "Reply to bad reviews without losing your cool",
    ("⭐", "Bad review?", "Reply calmly", "g", "AI for <u>review replies</u>", ["acknowledge", "fix", "move offline"]),
    "A 1-star review can feel personal. AI can help you reply calmly and professionally. ⭐\n\nPaste the review and add what actually happened, then ask: \"Draft a polite reply that thanks them, acknowledges the problem, explains what we're doing to fix it, and invites them to contact us directly. Under 70 words. No excuses.\" Edit it so it sounds like you, and never reveal customer details publicly.",
    "#smallbusiness #customerservice #ai #reviews #google",
    S("⭐", "A one star review. Your first reaction is to argue. Don't. Let AI help you reply calmly.",
      B(0, 1, EMO("⭐", 60, 220), H("stay *calm*", 400, 170, at=.6))),
    S("📝", "Paste the review, and add what actually happened.",
      B(0, 1, BUB("review", "⭐ Late delivery, item damaged. Very disappointed.", 60, color="r"), H("the *facts*", 420, 160, at=1.0))),
    S("💬", "Ask for a reply that thanks them, acknowledges the problem, and invites them to contact you directly.",
      B(0, 1, CARD("Draft a polite reply: <b>thank</b>, <b>acknowledge</b>, say <b>how we'll fix it</b>, invite them to <b>contact us directly</b>. Under 70 words. <b>No excuses.</b>", 60))),
    S("👀", "Other customers read your replies. A calm, helpful reply builds trust.",
      B(0, 1, VS(("defensive reply", "^lose trust^", "", "a"), ("calm reply", "*build trust*", "", "g"), 60, size=125))),
    S("✅", "Edit it to sound like you. And never reveal customer details publicly.",
      B(0, 1, CHK(["Thank & acknowledge", "Offer a fix", "Keep details private"], 80, step=1.0))),
))

# 3
T.append(topic(
    "ai-study-flashcards-from-notes", "Turn your notes into flashcards with AI",
    ("🗂️", "Notes →", "flashcards", "g", "AI <u>flashcards</u>", ["Q&A pairs", "spaced revision", "self-test"]),
    "Reading notes again and again isn't the best way to remember them. Testing yourself is. 🗂️\n\nPaste a chapter's notes and ask AI: \"Make 20 flashcards as question and answer pairs. Keep answers short. Include 5 tricky ones.\" Revise them over several days, spending more time on the ones you get wrong. Check answers against your textbook — AI can make mistakes.",
    "#studytips #flashcards #ai #students #exam",
    S("🗂️", "Rereading notes feels like studying. But testing yourself helps you remember much better.",
      B(0, 1, VS(("rereading", "^feels easy^", "", "a"), ("self-testing", "*sticks*", "", "g"), 60, size=140))),
    S("💬", "Paste a chapter's notes, and ask AI for twenty flashcards, as question and answer pairs.",
      B(0, 1, CARD("Make <b>20 flashcards</b> as <b>Q&A pairs</b>. Short answers. Include <b>5 tricky ones</b>.", 60))),
    S("🃏", "Cover the answer, try to recall it, then check.",
      B(0, 1, BUB("card", "Q: What does mitochondria produce?", 60), H("*recall* first", 420, 160, at=1.0))),
    S("📅", "Revise over several days. Spend more time on the ones you got wrong.",
      B(0, 1, TOKS(["Day 1", "Day 3", "Day 7", "Day 14"], 60, step=.4), H("*spaced* revision", 380, 150, at=1.8))),
    S("✅", "Check answers against your textbook. AI can make mistakes.",
      B(0, 1, CHK(["Notes → flashcards", "Test yourself", "Verify with textbook"], 80, step=1.0))),
))

# 4
T.append(topic(
    "ai-explain-error-messages", "Paste that error message into AI",
    ("⚠️", "Confusing", "error message?", "g", "Decode <u>errors</u> with AI", ["what it means", "likely cause", "safe fix"]),
    "Cryptic error on your laptop, app or printer? AI can translate it. ⚠️\n\nCopy the exact error text (or screenshot it) and ask: \"What does this error mean in simple words, what usually causes it, and what are safe steps to fix it? I'm not technical.\" Be careful with suggestions to delete system files, disable security or run unfamiliar commands — if unsure, ask a professional.",
    "#techsupport #ai #chatgpt #windows #techtips",
    S("⚠️", "Error code zero x eight zero zero seven. Means nothing to you? Ask AI.",
      B(0, 1, TERM(["Error 0x80070005", "Access is denied.", "Operation failed."], 60, title="error"), H("what does it *mean*?", 420, 140, at=2.0))),
    S("📋", "Copy the exact error text, or take a screenshot.",
      B(0, 1, EMO("📋", 40, 200), H("the *exact* text", 330, 150, at=.4))),
    S("💬", "Ask what it means in simple words, what usually causes it, and safe steps to fix it.",
      B(0, 1, CARD("What does this error mean <b>in simple words</b>? What <b>usually causes</b> it? <b>Safe steps</b> to fix? I'm not technical.", 60))),
    S("🛑", "Be careful with suggestions to delete system files, turn off security, or run unfamiliar commands.",
      B(0, 1, VS(("safe", "*restart, update*", "", "g"), ("risky", "^delete, disable^", "", "a"), 60, size=125))),
    S("✅", "If unsure, ask a professional before trying risky fixes.",
      B(0, 1, CHK(["Paste exact error", "Ask for safe steps", "Avoid risky fixes"], 80, step=1.0))),
))

# 5
T.append(topic(
    "ai-video-script-structure", "Script a 30-second reel with AI",
    ("🎬", "A 30-second", "reel script", "g", "AI <u>reel scripts</u>", ["hook", "3 beats", "ending"]),
    "Turn an idea into a tight short-video script with AI. 🎬\n\nAsk: \"Write a 30-second reel script on [topic] for [audience]. Format: hook (1 line), 3 short points, ending line. Around 75 words. Spoken, casual, no jargon.\" Then read it aloud — cut anything that sounds unnatural, and add your own examples and experience so it doesn't sound generic.",
    "#reels #contentcreator #ai #scriptwriting #youtube",
    S("🎬", "Have an idea for a reel, but ramble when you record? Get AI to give it a tight structure.",
      B(0, 1, EMO("🎬", 60, 220), H("no more *rambling*", 400, 150, at=.6))),
    S("💬", "Ask for a thirty second script, with a hook, three short points, and an ending line.",
      B(0, 1, CARD("<b>30-second</b> reel on <b>[topic]</b> for <b>[audience]</b>: hook · 3 points · ending. <b>~75 words</b>, spoken & casual.", 60))),
    S("⏱️", "About seventy five words fills thirty seconds, at a natural speaking pace.",
      B(0, 1, FLOW([("🪝", "hook"), ("📌", "3 points"), ("🔚", "ending")], 60, step=.6), H("~*75* words", 520, 170, at=2.0))),
    S("🗣️", "Read it out loud. Cut anything that sounds unnatural.",
      B(0, 1, EMO("🗣️", 40, 200), H("read it *aloud*", 330, 150, at=.4))),
    S("✅", "Then add your own examples and experience, so it doesn't sound generic.",
      B(0, 1, CHK(["Hook + 3 points + end", "~75 words", "Add your own story"], 80, step=1.0))),
))

# 6
T.append(topic(
    "ai-translate-with-context", "Translate messages naturally with AI",
    ("🌐", "Translate like", "a human", "g", "<u>Context</u> translation", ["tone", "audience", "back-translate"]),
    "Word-for-word translation often sounds odd. AI can translate with context. 🌐\n\nTell it who it's for and the tone: \"Translate this into Hindi for my elderly landlord — respectful and simple. Keep it natural, not word-for-word.\" Then ask it to translate back to English, to check the meaning stayed the same. For legal or medical text, use a professional translator.",
    "#translation #hindi #ai #chatgpt #language",
    S("🌐", "Word for word translation can sound robotic, or even rude. AI can translate with context.",
      B(0, 1, VS(("word-for-word", "^odd^", "", "a"), ("with context", "*natural*", "", "g"), 60, size=150))),
    S("👵", "Tell it who it's for, and the tone. Respectful and simple, for an elderly landlord.",
      B(0, 1, CARD("Translate into <b>Hindi</b> for my <b>elderly landlord</b>. <b>Respectful, simple</b>. Natural, not word-for-word.", 60))),
    S("🎚️", "The same message changes for a friend, a boss, or a customer.",
      B(0, 1, TILES([("😄", "friend"), ("💼", "boss"), ("🛒", "customer")], 60, step=.4), H("tone *matters*", 440, 160, at=1.4))),
    S("🔁", "Then ask it to translate back to English, to check the meaning stayed the same.",
      B(0, 1, FLOW([("🇬🇧", "English"), ("🇮🇳", "Hindi"), ("🔁", "back-check")], 60, step=.6), H("*back*-translate", 520, 160, at=2.0))),
    S("⚖️", "For legal or medical text, use a professional translator.",
      B(0, 1, CHK(["Say who & tone", "Back-translate", "Pros for legal/medical"], 80, step=1.0))),
))

# 7
T.append(topic(
    "ai-to-understand-your-bill", "Ask AI to explain a confusing bill",
    ("🧾", "Confusing bill?", "Ask AI", "g", "Decode a <u>bill</u> with AI", ["line items", "unusual charges", "hide your info"]),
    "Electricity, phone, hospital or credit card bill full of codes and charges? 🧾\n\nRemove your name, account number and address, then paste the text (or a cropped screenshot) and ask: \"Explain each charge in simple words, and point out anything unusual or worth questioning.\" Use the answer to ask the right questions to the company — the company's official explanation is what counts.",
    "#bills #moneytips #ai #chatgpt #india",
    S("🧾", "Your bill has twelve charges, and you understand three of them. AI can explain the rest.",
      B(0, 1, EMO("🧾", 60, 220), H("what's this *charge*?", 400, 140, at=.6))),
    S("🙈", "First, remove your name, account number, and address.",
      B(0, 1, EMO("🙈", 40, 200), H("*hide* personal info", 330, 140, at=.4))),
    S("💬", "Then ask it to explain each charge in simple words, and point out anything unusual.",
      B(0, 1, CARD("Explain <b>each charge</b> in simple words. Point out anything <b>unusual or worth questioning</b>.", 60))),
    S("❓", "Use the answer to ask the company the right questions.",
      B(0, 1, VS(("before", "^confused^", "", "a"), ("after", "*right questions*", "", "g"), 60, size=125))),
    S("✅", "The company's official explanation is what counts. AI just helps you understand.",
      B(0, 1, CHK(["Remove personal info", "Explain each charge", "Confirm with company"], 80, step=1.0))),
))

# 8
T.append(topic(
    "ai-feedback-on-your-writing", "Ask AI to critique, not rewrite",
    ("🖊️", "Critique,", "don't rewrite", "g", "AI <u>feedback</u>", ["strengths", "weak spots", "you fix it"]),
    "Want to actually get better at writing? Ask AI for feedback instead of a rewrite. 🖊️\n\nPrompt: \"Don't rewrite this. Give me 3 strengths, 3 specific weaknesses with examples from my text, and one suggestion to improve each.\" Then fix it yourself. You'll learn faster than if AI just hands you a polished version.",
    "#writing #learning #ai #chatgpt #students",
    S("🖊️", "If AI rewrites your essay, you get a better essay. But you don't become a better writer.",
      B(0, 1, VS(("rewrite", "^better essay^", "", "a"), ("feedback", "*better writer*", "", "g"), 60, size=125))),
    S("💬", "Instead, ask: don't rewrite this. Give me three strengths, and three specific weaknesses.",
      B(0, 1, CARD("<b>Don't rewrite this.</b> Give <b>3 strengths</b>, <b>3 specific weaknesses</b> with examples from my text, and <b>one fix</b> for each.", 60))),
    S("🔍", "Specific feedback, with examples from your own text, is what helps.",
      B(0, 1, BUB("feedback", "Para 2: your main point comes too late. Move it to line 1.", 60), H("*specific* feedback", 420, 140, at=1.0))),
    S("🛠️", "Then fix it yourself.",
      B(0, 1, EMO("🛠️", 40, 200), H("*you* fix it", 330, 170, at=.4))),
    S("✅", "You'll learn faster than if AI hands you a polished version.",
      B(0, 1, CHK(["Ask for critique", "Specific examples", "Fix it yourself"], 80, step=1.0))),
))

# 9
T.append(topic(
    "ai-agents-explained", "What 'AI agents' actually are",
    ("🤖", "AI that does tasks,", "not just chats", "g", "<u>AI agents</u> explained", ["goal", "tools", "check its work"]),
    "An AI agent is an AI system that can take actions to complete a goal — not just answer in chat. 🤖\n\nGiven a task like \"find three flights under ₹6,000 and put them in a sheet\", an agent can plan steps, use tools (browser, search, files, apps), check results and continue. Agents can save time on multi-step work, but they can also make mistakes — so give clear limits, and review before anything important happens, like payments or sending emails.",
    "#aiagents #ai #automation #tech #future",
    S("🤖", "A chatbot answers questions. An AI agent goes and does the task.",
      B(0, 1, VS(("chatbot", "*answers*", "", "g"), ("agent", "*acts*", "", "g"), 60, size=125))),
    S("🎯", "You give it a goal. Find three flights under six thousand rupees, and put them in a sheet.",
      B(0, 1, CARD("Find <b>3 flights</b> under <b>₹6,000</b> for next Friday and put them in a <b>sheet</b>.", 60))),
    S("🛠️", "It plans steps, and uses tools. A browser, search, files, or apps.",
      B(0, 1, FLOW([("🧠", "plan"), ("🛠️", "use tools"), ("🔁", "check & continue")], 60, step=.6), H("plan, act, *check*", 520, 150, at=2.0))),
    S("⚠️", "Agents save time on multi step work. But they can also make mistakes.",
      B(0, 1, EMO("⚠️", 40, 200), H("can make *mistakes*", 330, 140, at=.4))),
    S("✅", "Give clear limits. And review before anything important, like payments or sending emails.",
      B(0, 1, CHK(["Clear goal", "Set limits", "Review before it acts"], 80, step=1.0))),
))

# 10
T.append(topic(
    "ai-hallucination-red-flags", "Signs an AI answer might be made up",
    ("🫥", "Is AI", "making it up?", "r", "Spot <u>hallucinations</u>", ["fake sources", "too precise", "verify"]),
    "AI can confidently state things that are false — called hallucinations. 🫥\n\nRed flags: very specific numbers or quotes with no source, citations you can't find, names of studies, laws or books that don't show up in a search, and answers that change when you ask again. Ask \"What's your source, and how sure are you?\" and check important facts in a reliable source yourself.",
    "#ai #chatgpt #factcheck #hallucination #techtips",
    S("🫥", "AI can sound completely confident, and still be completely wrong. Here's how to spot it.",
      B(0, 1, EMO("🫥", 60, 220), H("confident but *wrong*", 400, 140, at=.6))),
    S("🔢", "Red flag one: very precise numbers or quotes, with no source.",
      B(0, 1, BUB("AI", "Exactly 73.4% of Indians prefer… (no source)", 60, color="r"), H("*too* precise?", 420, 150, at=1.0))),
    S("📚", "Red flag two: studies, laws, or books that don't show up when you search for them.",
      B(0, 1, TILES([("📄", "fake studies"), ("⚖️", "fake laws"), ("📚", "fake books")], 60, step=.4), H("can't be *found*", 440, 150, at=1.4))),
    S("🔁", "Red flag three: the answer changes when you ask again.",
      B(0, 1, VS(("ask once", "*answer A*", "", "g"), ("ask again", "^answer B^", "", "a"), 60, size=140))),
    S("✅", "Ask for sources, and how sure it is. Then verify important facts yourself.",
      B(0, 1, CHK(["Watch for no-source precision", "Search the citations", "Verify important facts"], 80, step=1.0))),
))

# 11
T.append(topic(
    "ai-research-with-sources", "Use AI search that shows its sources",
    ("🔎", "AI answers", "with sources", "g", "<u>Cited</u> AI search", ["links", "click & check", "recent info"]),
    "Some AI tools can search the web and show links to their sources. 🔎\n\nUse this for anything recent or factual — prices, news, rules, product specs. Then actually click two or three sources to check the AI summarised them correctly and that they're reliable (official sites, reputable news). Without web search, an AI may not know about recent events.",
    "#ai #research #factcheck #perplexity #chatgpt",
    S("🔎", "For facts that change, like prices, news, or rules, use AI that shows its sources.",
      B(0, 1, EMO("🔎", 60, 220), H("show me *sources*", 400, 150, at=.6))),
    S("🔗", "Many AI tools can now search the web, and show links next to the answer.",
      B(0, 1, TERM(["Answer… [1] [2]", "[1] rbi.org.in", "[2] reputable news site"], 60, title="cited answer"), H("*linked* sources", 420, 150, at=2.0))),
    S("👆", "Click two or three sources. Check the AI summarised them correctly.",
      B(0, 1, FLOW([("🤖", "AI answer"), ("🔗", "open sources"), ("✅", "confirm")], 60, step=.6), H("*click* & check", 520, 160, at=2.0))),
    S("🏛️", "Prefer official sites and reputable news, over random blogs.",
      B(0, 1, VS(("trust more", "*official sites*", "", "g"), ("trust less", "^random blogs^", "", "a"), 60, size=125))),
    S("📅", "Without web search, AI may not know about recent events.",
      B(0, 1, CHK(["Use cited AI search", "Open the sources", "Prefer official sites"], 80, step=1.0))),
))

# 12
T.append(topic(
    "ai-meeting-agenda", "Plan a better meeting with AI in 1 minute",
    ("📅", "A useful meeting", "agenda", "g", "AI <u>meeting agendas</u>", ["goal", "time boxes", "decisions"]),
    "Meetings without an agenda tend to run long and decide nothing. 📅\n\nTell AI the meeting goal, who's attending and how long it is: \"30-minute meeting to decide the launch date for our app. 5 people. Make an agenda with time boxes, questions to answer, and decisions we need by the end.\" Share it beforehand so people come prepared.",
    "#meetings #productivity #ai #work #management",
    S("📅", "Most meetings run long, and decide nothing. A clear agenda fixes that. AI can make one in a minute.",
      B(0, 1, EMO("📅", 60, 220), H("meetings that *decide*", 400, 140, at=.6))),
    S("🎯", "Tell it the goal, who's attending, and how long you have.",
      B(0, 1, CARD("<b>30-min</b> meeting to <b>decide the launch date</b>. <b>5 people</b>. Agenda with <b>time boxes</b>, questions to answer, and <b>decisions needed</b>.", 60))),
    S("⏱️", "You get an agenda, with time boxes for each topic.",
      B(0, 1, TERM(["0–5   Goal & context", "5–20  Options & risks", "20–30 Decide date + owners"], 60, title="agenda"), H("*time-boxed*", 420, 160, at=2.0))),
    S("✅", "End with clear decisions, and who does what.",
      B(0, 1, VS(("no agenda", "^talk^", "", "a"), ("agenda", "*decide*", "", "g"), 60, size=150))),
    S("📨", "Share it beforehand, so people come prepared.",
      B(0, 1, CHK(["Goal + people + time", "Time boxes", "Share beforehand"], 80, step=1.0))),
))

# 13
T.append(topic(
    "ai-alt-text-for-images", "Use AI to write alt text for your posts",
    ("🖼️", "Alt text for", "every post", "g", "<u>Alt text</u> with AI", ["describe image", "screen readers", "accessibility"]),
    "Alt text is a short description of an image for people using screen readers. 🖼️\n\nMost platforms, including Instagram, let you add it. Upload your image to an AI assistant and ask: \"Write alt text under 125 characters describing what matters in this image.\" Check it's accurate, then add it in your post's accessibility settings. It makes your content usable for more people.",
    "#accessibility #alttext #instagram #ai #contentcreator",
    S("🖼️", "People who are blind or low vision use screen readers. If your image has no description, they miss it.",
      B(0, 1, EMO("🖼️", 60, 220), H("describe your *images*", 400, 140, at=.6))),
    S("🔊", "That description is called alt text. Screen readers read it aloud.",
      B(0, 1, H("*alt text*", 60, 220), LAB("read aloud by screen readers", 320, at=.6))),
    S("🤖", "Upload your image to an AI assistant, and ask for short alt text.",
      B(0, 1, CARD("Write <b>alt text under 125 characters</b> describing what matters in this image.", 60))),
    S("📱", "Check it's accurate, then add it in your post's accessibility settings. Instagram has this.",
      B(0, 1, FLOW([("🖼️", "image"), ("🤖", "AI drafts"), ("✏️", "check & add")], 60, step=.6), H("*easy* habit", 520, 160, at=2.0))),
    S("✅", "Your content becomes usable for more people.",
      B(0, 1, CHK(["Short & accurate", "Describe what matters", "Add before posting"], 80, step=1.0))),
))

# 14
T.append(topic(
    "ai-spreadsheet-data-insights", "Ask AI questions about your spreadsheet",
    ("📊", "Talk to your", "spreadsheet", "g", "AI <u>data analysis</u>", ["upload", "ask questions", "check numbers"]),
    "Some AI assistants can read a spreadsheet and analyse it for you. 📊\n\nUpload a sales or expense sheet (with personal details removed) and ask: \"Which month had the highest sales? What are the top 5 products? Show it as a chart.\" Tools that run code for calculations tend to be more reliable. Still spot-check a few numbers against the original sheet.",
    "#excel #dataanalysis #ai #chatgpt #smallbusiness",
    S("📊", "A spreadsheet with a thousand rows. Instead of formulas, you can just ask it questions.",
      B(0, 1, EMO("📊", 60, 220), H("ask your *sheet*", 400, 160, at=.6))),
    S("⬆️", "Upload it to an AI assistant that supports files. Remove personal details first.",
      B(0, 1, EMO("⬆️", 40, 200), H("upload, *anonymised*", 330, 140, at=.4))),
    S("💬", "Ask: which month had the highest sales? What are the top five products? Show it as a chart.",
      B(0, 1, TOKS(["best month?", "top 5 products?", "make a chart"], 60, step=.5), H("plain *questions*", 380, 150, at=1.6))),
    S("🧮", "Tools that run code for calculations tend to be more reliable.",
      B(0, 1, VS(("guesses", "^text only^", "", "a"), ("calculates", "*runs code*", "", "g"), 60, size=130))),
    S("✅", "Still spot check a few numbers against the original sheet.",
      B(0, 1, CHK(["Remove personal data", "Ask plain questions", "Spot-check numbers"], 80, step=1.0))),
))

# 15
T.append(topic(
    "ai-job-description-decoder", "Decode a job description with AI",
    ("💼", "What does this", "job really want?", "g", "Decode <u>job ads</u>", ["must-haves", "nice-to-haves", "your gaps"]),
    "Job descriptions are long and full of buzzwords. AI can help you understand what really matters. 💼\n\nPaste the job ad and ask: \"Separate the must-have skills from nice-to-haves. What will I actually do day to day? Compare with my skills: [list]. What are my gaps, and how can I show related experience?\" Use the answer to prepare — and stay honest on your application.",
    "#jobsearch #career #ai #resume #interview",
    S("💼", "Job ads list twenty requirements. Most aren't deal breakers. AI can help you see what really matters.",
      B(0, 1, EMO("💼", 60, 220), H("what *really* matters", 400, 140, at=.6))),
    S("📋", "Paste the ad, and ask AI to separate must have skills from nice to haves.",
      B(0, 1, VS(("must-have", "*core skills*", "", "g"), ("nice-to-have", "*bonus*", "", "g"), 60, size=140))),
    S("📅", "Ask what you'd actually do, day to day.",
      B(0, 1, CARD("What will I <b>actually do day to day</b>? Compare with my skills: <b>[list]</b>. What are my <b>gaps</b>?", 60))),
    S("🧩", "Then find your gaps, and related experience you can highlight.",
      B(0, 1, FLOW([("📋", "job ad"), ("🧩", "your gaps"), ("📝", "prepare")], 60, step=.6), H("*prepare* smarter", 520, 150, at=2.0))),
    S("✅", "Use it to prepare. And always stay honest on your application.",
      B(0, 1, CHK(["Must vs nice-to-have", "Day-to-day work", "Stay honest"], 80, step=1.0))),
))

# 16
T.append(topic(
    "ai-voice-mode-conversations", "Talk to AI out loud, hands-free",
    ("🎙️", "Talk to AI", "like a person", "g", "AI <u>voice mode</u>", ["hands-free", "practice", "quick answers"]),
    "Many AI assistants now have a voice mode — you speak, it replies out loud. 🎙️\n\nIt's handy when your hands are busy (cooking, walking), for practising a new language or a presentation, or for thinking out loud about a problem. Be mindful of where you use it: anyone nearby can hear, and avoid saying private information out loud in public.",
    "#ai #voiceassistant #chatgpt #gemini #techtips",
    S("🎙️", "You don't have to type to AI. Many assistants now let you just talk, and they talk back.",
      B(0, 1, EMO("🎙️", 60, 220), H("just *talk*", 400, 170, at=.6))),
    S("🍳", "Useful when your hands are busy. Cooking, walking, or driving with a hands free setup.",
      B(0, 1, TILES([("🍳", "cooking"), ("🚶", "walking"), ("🧹", "chores")], 60, step=.4), H("*hands-free*", 440, 160, at=1.4))),
    S("🗣️", "Practise speaking a new language, or rehearse a presentation out loud.",
      B(0, 1, BUB("you", "Can we practise ordering food in French?", 60), H("*practise* aloud", 420, 150, at=1.0))),
    S("💭", "Or think out loud about a problem. Talking it through often helps.",
      B(0, 1, EMO("💭", 40, 200), H("think *out loud*", 330, 150, at=.4))),
    S("🔒", "But anyone nearby can hear. Avoid saying private info out loud in public.",
      B(0, 1, CHK(["Hands-free help", "Language & speaking practice", "Mind who's listening"], 80, step=1.0))),
))

# 17
T.append(topic(
    "ai-image-to-recipe-from-fridge", "Snap your fridge, get a recipe",
    ("🥕", "What can I cook", "with this?", "g", "<u>Fridge-to-recipe</u> with AI", ["photo", "what you have", "less waste"]),
    "Don't know what to cook? Take a photo of what's in your fridge. 🥕\n\nAsk an AI assistant that understands images: \"Suggest 3 quick vegetarian dinners using mostly these ingredients. I also have basic spices, rice and atta. Under 30 minutes.\" It helps use up leftovers and reduce waste. Double-check it identified things correctly, and use your own judgement on food freshness and allergies.",
    "#cooking #recipes #ai #foodwaste #lifehacks",
    S("🥕", "Half a cabbage, two tomatoes, some paneer. What do you make? Ask AI with a photo.",
      B(0, 1, EMO("🥕", 60, 220), H("what can I *cook*?", 400, 150, at=.6))),
    S("📷", "Take a photo of what's in your fridge.",
      B(0, 1, TILES([("🥬", "cabbage"), ("🍅", "tomatoes"), ("🧀", "paneer")], 60, step=.4), H("snap your *fridge*", 440, 150, at=1.4))),
    S("💬", "Ask for three quick dinners, using mostly those ingredients. Mention what basics you have.",
      B(0, 1, CARD("Suggest <b>3 quick vegetarian dinners</b> using these. I also have <b>spices, rice, atta</b>. <b>Under 30 minutes</b>.", 60))),
    S("♻️", "It helps use up leftovers, and reduces food waste.",
      B(0, 1, VS(("before", "^wasted food^", "", "a"), ("after", "*dinner sorted*", "", "g"), 60, size=125))),
    S("✅", "Double check it identified things correctly. And use your own judgement on freshness and allergies.",
      B(0, 1, CHK(["Snap the fridge", "Say what basics you have", "Check freshness"], 80, step=1.0))),
))

# 18
T.append(topic(
    "ai-social-media-calendar", "Plan a month of posts with AI",
    ("🗓️", "A month of posts", "in 10 minutes", "g", "AI <u>content calendar</u>", ["pillars", "formats", "your edit"]),
    "Posting randomly makes growth harder. AI can help you plan a month. 🗓️\n\nGive it your niche, audience, 3–4 content themes and how often you post: \"Make a 4-week content calendar for an Instagram page about personal finance for young Indians. 5 posts a week. Mix reels, carousels and stories. Include a hook for each.\" Then adjust it to what you can realistically create, and what your analytics show works.",
    "#contentcalendar #instagram #contentcreator #ai #socialmedia",
    S("🗓️", "Posting whenever you remember makes growth harder. Plan a month of posts with AI, in ten minutes.",
      B(0, 1, EMO("🗓️", 60, 220), H("a *month* planned", 400, 150, at=.6))),
    S("🎯", "Tell it your niche, your audience, three or four themes, and how often you post.",
      B(0, 1, TILES([("🎯", "niche"), ("👥", "audience"), ("🗂️", "themes")], 60, step=.4), H("the *inputs*", 440, 160, at=1.4))),
    S("💬", "Ask for a four week calendar, mixing reels, carousels and stories, with a hook for each.",
      B(0, 1, CARD("<b>4-week</b> calendar, Instagram, <b>personal finance for young Indians</b>. <b>5 posts/week</b>. Mix reels, carousels, stories. <b>Hook for each.</b>", 60))),
    S("📊", "Then adjust it to what you can realistically make, and what your analytics show works.",
      B(0, 1, VS(("AI plan", "*a draft*", "", "g"), ("your edit", "*the real plan*", "", "g"), 60, size=130))),
    S("✅", "A plan beats posting randomly.",
      B(0, 1, CHK(["Niche + audience + themes", "Mix formats", "Adjust to analytics"], 80, step=1.0))),
))

# 19
T.append(topic(
    "ai-difficult-email-polite-no", "Say no politely, with AI's help",
    ("🙅", "Say no", "without guilt", "g", "<u>Polite decline</u> drafts", ["clear no", "short reason", "alternative"]),
    "Saying no is hard. AI can help you write a clear, kind refusal. 🙅\n\nTell it the situation and what you want: \"Help me decline an extra project from my manager politely. I'm at full capacity. Keep it short, positive, and suggest an alternative — maybe next month.\" A good no is clear, brief, and doesn't over-apologise. Edit it so it sounds like you.",
    "#communication #worklife #boundaries #ai #email",
    S("🙅", "Your manager asks you to take on one more project. You're already overloaded. How do you say no?",
      B(0, 1, EMO("🙅", 60, 220), H("how to say *no*", 400, 150, at=.6))),
    S("💬", "Tell AI the situation, and what you want to say.",
      B(0, 1, CARD("Help me <b>decline an extra project</b> politely. I'm at <b>full capacity</b>. Short, positive, suggest an <b>alternative</b>.", 60))),
    S("✉️", "A good no is clear, short, and offers an alternative if possible.",
      B(0, 1, BUB("draft", "I'd love to help, but I'm at full capacity this month. Could we revisit it in January?", 60), H("clear and *kind*", 440, 150, at=1.2))),
    S("🙏", "It doesn't over apologise, or invent excuses.",
      B(0, 1, VS(("weak no", "^sorry sorry…^", "", "a"), ("strong no", "*clear & kind*", "", "g"), 60, size=125))),
    S("✅", "Edit it, so it sounds like you.",
      B(0, 1, CHK(["Clear no", "Short reason", "Offer an alternative"], 80, step=1.0))),
))

# 20
T.append(topic(
    "ai-learn-from-mistakes-in-code", "Ask AI to explain code line by line",
    ("💻", "Understand code", "line by line", "g", "AI <u>code explainer</u>", ["what it does", "why", "try changes"]),
    "Copying code you don't understand makes it hard to fix later. 💻\n\nPaste a piece of code and ask: \"Explain this line by line for a beginner. What does each part do, and why? What would happen if I changed X?\" Then experiment yourself. Never paste passwords, API keys or private company code into tools that aren't approved for it.",
    "#coding #programming #ai #learntocode #python",
    S("💻", "Copying code you don't understand works, until something breaks. Ask AI to explain it instead.",
      B(0, 1, EMO("💻", 60, 220), H("understand, don't *copy*", 400, 130, at=.6))),
    S("💬", "Paste the code, and ask: explain this line by line, for a beginner.",
      B(0, 1, CARD("Explain this <b>line by line</b> for a beginner. What does each part do, and <b>why</b>? What if I change <b>X</b>?", 60))),
    S("📖", "You learn what each part does, and why it's there.",
      B(0, 1, TERM(["for i in range(5):", "  # repeat 5 times", "print(i)  # show it"], 60, title="explained"), H("line by *line*", 420, 160, at=2.0))),
    S("🧪", "Then experiment. Change something, run it, and see what happens.",
      B(0, 1, FLOW([("📖", "understand"), ("🧪", "experiment"), ("💡", "learn")], 60, step=.6), H("*try* changes", 520, 160, at=2.0))),
    S("🔒", "Never paste passwords, API keys, or private company code into unapproved tools.",
      B(0, 1, CHK(["Line-by-line", "Experiment yourself", "No secrets in prompts"], 80, step=1.0))),
))

# 21
T.append(topic(
    "dont-outsource-your-thinking", "Use AI to think better, not to stop thinking",
    ("🧠", "Don't let AI", "think for you", "g", "AI as a <u>thinking partner</u>", ["your first draft", "then AI", "you decide"]),
    "AI is most useful when it improves your thinking, not replaces it. 🧠\n\nA good habit: spend a few minutes on your own first — write your rough ideas, answer, or plan. Then ask AI to challenge it, fill gaps or suggest improvements. You stay in charge of the final decision. This keeps your skills sharp while still getting AI's speed.",
    "#ai #learning #productivity #criticalthinking #chatgpt",
    S("🧠", "AI can answer almost anything. That makes it tempting to stop thinking. Don't.",
      B(0, 1, EMO("🧠", 60, 220), H("keep *thinking*", 400, 160, at=.6))),
    S("✍️", "Spend a few minutes on your own first. Write your rough ideas, answer, or plan.",
      B(0, 1, EMO("✍️", 40, 200), H("*you* go first", 330, 160, at=.4))),
    S("🤖", "Then ask AI to challenge it, fill gaps, or suggest improvements.",
      B(0, 1, FLOW([("✍️", "your draft"), ("🤖", "AI challenges"), ("🧠", "you decide")], 60, step=.6), H("a *thinking* partner", 520, 140, at=2.0))),
    S("⚖️", "You stay in charge of the final decision.",
      B(0, 1, VS(("AI only", "^skills fade^", "", "a"), ("you + AI", "*skills grow*", "", "g"), 60, size=130))),
    S("✅", "Sharper skills, plus AI speed. Best of both.",
      B(0, 1, CHK(["Think first", "AI challenges", "You decide"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
