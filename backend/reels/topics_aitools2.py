"""Learn AI Daily — AI Tools & Tips, Part 2: 21 hand-written reels, midnight-purple theme.

Tool-agnostic, practical ways to get better results from AI assistants (ChatGPT, Claude, Gemini and similar),
with honest notes on checking outputs and protecting privacy.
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
    "give-ai-a-role", "Tell AI who to be, and who it's talking to",
    ("🎭", "Give AI", "a role", "g", "The <u>role + audience</u> trick", ["act as…", "for whom", "better tone"]),
    "One line can change the quality of an AI answer: tell it who to be, and who it's talking to. 🎭\n\nExample: \"You're a patient maths teacher. Explain compound interest to a 15-year-old using a pocket-money example.\" The role sets the expertise and style; the audience sets the level and tone. Works for emails, explanations, plans and feedback.",
    "#chatgpt #prompting #ai #promptengineering #productivity",
    S("🎭", "Most people ask AI a plain question. Add one line, and the answer gets much better.",
      B(0, 1, EMO("🎭", 60, 220), H("*one* extra line", 400, 160, at=.6))),
    S("👩‍🏫", "Tell it who to be. A patient maths teacher. A strict editor. A travel planner.",
      B(0, 1, TILES([("👩‍🏫", "teacher"), ("✍️", "editor"), ("🧳", "planner")], 60, step=.4), H("give it a *role*", 440, 150, at=1.4))),
    S("👦", "Then tell it who it's talking to. A fifteen year old. A busy manager. A complete beginner.",
      B(0, 1, VS(("role", "*who it is*", "expertise", "g"), ("audience", "*who it's for*", "level & tone", "g"), 60, size=125))),
    S("💬", "Example: you're a patient maths teacher. Explain compound interest to a fifteen year old, with a pocket money example.",
      B(0, 1, CARD("<b>You're a patient maths teacher.</b><br>Explain compound interest to a <b>15-year-old</b> using a <b>pocket-money</b> example.", 60))),
    S("✅", "Role plus audience. Try it on your next prompt.",
      B(0, 1, CHK(["Give a role", "Name the audience", "Add an example"], 80, step=1.0))),
))

# 2
T.append(topic(
    "ask-ai-for-options", "Ask AI for options, not one answer",
    ("🔢", "Ask for 5,", "pick the best", "g", "The <u>options</u> trick", ["5 versions", "different styles", "mix & match"]),
    "Don't ask AI for one answer. Ask for several. 🔢\n\nInstead of \"Write a caption for my post\", try \"Give me 5 caption options: 2 funny, 2 professional, 1 short.\" You get to compare, pick the best, or combine parts. It works for titles, subject lines, names, hooks and ideas — anything where taste matters.",
    "#chatgpt #ai #prompting #contentcreator #productivity",
    S("🔢", "When you ask AI for one answer, you get its first guess. Ask for five, and you get choices.",
      B(0, 1, VS(("ask for 1", "^first guess^", "", "a"), ("ask for 5", "*real choice*", "", "g"), 60, size=130))),
    S("💬", "Instead of, write a caption, try: give me five caption options.",
      B(0, 1, CARD("Give me <b>5 caption options</b>:<br>2 funny · 2 professional · 1 very short", 60))),
    S("🎨", "Ask for different styles. Then compare, pick the best, or combine parts.",
      B(0, 1, FLOW([("🔢", "5 options"), ("👀", "compare"), ("✂️", "mix the best")], 60, step=.6), H("*you* choose", 520, 160, at=2.0))),
    S("📝", "Great for titles, subject lines, names, hooks, and ideas.",
      B(0, 1, TILES([("🏷️", "titles"), ("📧", "subject lines"), ("🪝", "hooks")], 60, step=.4), H("where *taste* matters", 440, 140, at=1.4))),
    S("✅", "More options, better final result.",
      B(0, 1, CHK(["Ask for several", "Vary the style", "Pick or combine"], 80, step=1.0))),
))

# 3
T.append(topic(
    "set-clear-constraints", "Give AI limits for better answers",
    ("📏", "Limits make", "AI better", "g", "Add <u>constraints</u>", ["length", "format", "what to avoid"]),
    "Vague prompts get vague answers. Constraints make AI focus. 📏\n\nAdd limits like: length (\"under 100 words\"), format (\"as a table\" or \"5 bullet points\"), reading level (\"simple English\"), and what to avoid (\"no jargon\", \"no emojis\"). Example: \"Explain UPI in under 80 words, simple English, no jargon, end with one safety tip.\"",
    "#chatgpt #prompting #ai #writing #productivity",
    S("📏", "AI answers too long, too vague, too fancy? Give it limits.",
      B(0, 1, EMO("📏", 60, 220), H("give it *limits*", 400, 160, at=.6))),
    S("📐", "Set a length. Under a hundred words. Or exactly three sentences.",
      B(0, 1, TILES([("📏", "length"), ("📋", "format"), ("🚫", "avoid")], 60, step=.4), H("three *limits*", 440, 160, at=1.4))),
    S("📋", "Set a format. A table, five bullet points, or a step by step list.",
      B(0, 1, VS(("no limits", "^long essay^", "", "a"), ("with limits", "*5 clear bullets*", "", "g"), 60, size=120))),
    S("🚫", "Say what to avoid. No jargon. No emojis. No made up statistics.",
      B(0, 1, CARD("Explain UPI in <b>under 80 words</b>, <b>simple English</b>, <b>no jargon</b>. End with <b>one safety tip</b>.", 60))),
    S("✅", "Clear limits, focused answers.",
      B(0, 1, CHK(["Length", "Format", "What to avoid"], 80, step=1.0))),
))

# 4
T.append(topic(
    "iterate-with-follow-ups", "Don't restart. Refine.",
    ("🔁", "Your first answer", "is a draft", "g", "<u>Iterate</u> with follow-ups", ["shorter", "warmer", "more specific"]),
    "The first AI answer is a draft, not the final result. 🔁\n\nInstead of starting a new chat, give quick follow-ups: \"Make it shorter.\" \"More friendly.\" \"Add an example from India.\" \"Remove the last paragraph.\" \"Keep point 2, rewrite the rest.\" The AI keeps the context, so each round gets closer to what you want.",
    "#chatgpt #ai #prompting #productivity #tips",
    S("🔁", "Got a so so answer from AI? Don't start over. Refine it.",
      B(0, 1, EMO("🔁", 60, 220), H("*refine*, don't restart", 400, 130, at=.6))),
    S("📝", "Treat the first answer as a draft. The AI remembers the conversation, so you can build on it.",
      B(0, 1, FLOW([("📝", "draft"), ("🔁", "feedback"), ("✨", "better")], 60, step=.6), H("round by *round*", 520, 150, at=2.0))),
    S("💬", "Give quick follow ups. Make it shorter. More friendly. Add an Indian example.",
      B(0, 1, TOKS(["shorter", "friendlier", "add an example", "simpler words", "keep point 2"], 60, step=.35), H("quick *tweaks*", 400, 150, at=2.2))),
    S("🎯", "Be specific about what to keep, and what to change.",
      B(0, 1, VS(("vague", "^make it better^", "", "a"), ("specific", "*keep 2, shorten 3*", "", "g"), 60, size=110))),
    S("✅", "Three or four rounds usually gets you something great.",
      B(0, 1, CHK(["First answer = draft", "Specific follow-ups", "Keep what works"], 80, step=1.0))),
))

# 5
T.append(topic(
    "proofread-without-losing-your-voice", "Use AI to proofread without sounding like a robot",
    ("✍️", "Fix mistakes,", "keep your voice", "g", "Smart <u>proofreading</u>", ["errors only", "show changes", "you decide"]),
    "AI can fix your grammar — but it may also rewrite you into robotic, over-polished text. ✍️\n\nTell it exactly what to do: \"Fix only spelling and grammar mistakes. Don't change my tone or word choice. List every change you made.\" That way you keep your voice, see what changed, and decide what to accept.",
    "#writing #grammar #chatgpt #ai #productivity",
    S("✍️", "Ask AI to fix your writing, and it often rewrites the whole thing. Now it doesn't sound like you.",
      B(0, 1, VS(("you wanted", "*typo fixes*", "", "g"), ("you got", "^a rewrite^", "", "a"), 60, size=140))),
    S("🎯", "Be precise. Fix only spelling and grammar mistakes.",
      B(0, 1, CARD("Fix <b>only</b> spelling and grammar mistakes.<br>Don't change my <b>tone</b> or <b>word choice</b>.<br><b>List every change</b> you made.", 60))),
    S("📋", "Ask it to list every change. So you can see exactly what it touched.",
      B(0, 1, TERM(["'recieve' → 'receive'", "'its' → 'it's'", "added comma after 'However'"], 60, title="changes"), H("see *every* change", 420, 140, at=2.0))),
    S("🧑", "Then you decide what to accept. Your voice stays yours.",
      B(0, 1, EMO("🧑", 40, 200), H("*you* decide", 330, 170, at=.4))),
    S("✅", "Errors fixed, personality intact.",
      B(0, 1, CHK(["Fix errors only", "Keep my tone", "List changes"], 80, step=1.0))),
))

# 6
T.append(topic(
    "rewrite-message-tone", "Make any message more polite, or more firm",
    ("💬", "Same message,", "better tone", "g", "Change the <u>tone</u>", ["polite", "firm", "warm"]),
    "Wrote an angry message? Or one that's too soft? AI can adjust the tone while keeping your point. 💬\n\nPaste your draft and ask: \"Rewrite this to be polite but firm. Keep it under 60 words.\" Or \"warmer\", \"more professional\", \"less apologetic\". Great for messages to landlords, colleagues, customers and clients. Read it before sending — make sure it still says what you mean.",
    "#communication #chatgpt #ai #worklife #email",
    S("💬", "You typed an angry message to your landlord. Before you send it, let AI fix the tone.",
      B(0, 1, BUB("your draft", "This is the THIRD time the tap is leaking!!! Fix it.", 60, color="r"), H("too *angry*?", 420, 160, at=1.0))),
    S("🎚️", "Paste your draft, and ask: rewrite this to be polite but firm.",
      B(0, 1, CARD("Rewrite this to be <b>polite but firm</b>. Keep it <b>under 60 words</b>.", 60))),
    S("✉️", "Same point. Better tone. More likely to get a good response.",
      B(0, 1, BUB("rewritten", "Hi, the tap is leaking again (3rd time). Could you get it fixed by Friday? Thanks.", 60), H("*same* point, better tone", 460, 120, at=1.2))),
    S("🎨", "Try warmer, more professional, or less apologetic.",
      B(0, 1, TOKS(["polite but firm", "warmer", "more professional", "less apologetic"], 60, step=.4), H("pick a *tone*", 400, 160, at=2.0))),
    S("✅", "Always read it before sending. Make sure it still says what you mean.",
      B(0, 1, CHK(["Paste your draft", "Name the tone", "Check before sending"], 80, step=1.0))),
))

# 7
T.append(topic(
    "understand-jargon-with-ai", "Use AI to decode confusing jargon",
    ("📄", "Confusing", "document?", "g", "Decode <u>jargon</u> with AI", ["plain English", "key terms", "verify"]),
    "Insurance policy, rental agreement, a tech article — full of jargon? AI can translate it into plain language. 📄\n\nAsk: \"Explain this in simple English. List the 5 most important points and any terms I should be careful about.\" Remove personal details before pasting. For important decisions (legal, medical, money), use AI to understand — then confirm with a qualified professional or the official source.",
    "#ai #chatgpt #learning #productivity #tips",
    S("📄", "A long document full of jargon. Insurance, a rent agreement, a technical article. AI can make it readable.",
      B(0, 1, EMO("📄", 60, 220), H("full of *jargon*", 400, 150, at=.6))),
    S("🗣️", "Ask it to explain in simple English. And list the most important points.",
      B(0, 1, CARD("Explain this in <b>simple English</b>.<br>List the <b>5 most important points</b> and any <b>terms I should be careful about</b>.", 60))),
    S("🔍", "Ask what specific terms mean. Like deductible, lock in period, or notice period.",
      B(0, 1, TOKS(["deductible", "lock-in period", "notice period", "exclusions"], 60, step=.4), H("decode *terms*", 400, 160, at=2.0))),
    S("🔒", "Remove personal details before pasting. Names, numbers, addresses.",
      B(0, 1, EMO("🔒", 40, 200), H("remove *personal* info", 330, 130, at=.4))),
    S("⚖️", "For important decisions, use AI to understand. Then confirm with a professional, or the official source.",
      B(0, 1, CHK(["Ask for plain English", "Remove personal info", "Verify important things"], 80, step=1.0))),
))

# 8
T.append(topic(
    "draft-email-replies-with-ai", "Reply to emails in half the time",
    ("📧", "Reply to emails", "faster", "g", "AI <u>email replies</u>", ["key points", "draft", "edit & send"]),
    "Staring at an email, not sure how to reply? 📧\n\nGive AI the email and your key points in a few words: \"Reply: thank them, agree to Tuesday 3 PM, ask for the agenda. Friendly, short.\" It drafts a clear reply; you edit and send. You decide the content — AI just handles the wording. Avoid pasting confidential information into tools your workplace hasn't approved.",
    "#email #productivity #ai #chatgpt #worksmarter",
    S("📧", "Spending ten minutes figuring out how to reply to one email? Let AI handle the wording.",
      B(0, 1, EMO("📧", 60, 220), H("*10 minutes* per email?", 400, 130, at=.6))),
    S("📝", "Give it the email, plus your key points, in a few words.",
      B(0, 1, CARD("Reply: <b>thank them</b>, <b>agree to Tuesday 3 PM</b>, <b>ask for the agenda</b>. Friendly, short.", 60))),
    S("✨", "It drafts a clear, polite reply in seconds.",
      B(0, 1, FLOW([("📧", "email + points"), ("🤖", "AI drafts"), ("✏️", "you edit")], 60, step=.6), H("*you* stay in charge", 520, 140, at=2.0))),
    S("🧠", "You decide what to say. AI just handles how to say it.",
      B(0, 1, VS(("you decide", "*content*", "", "g"), ("AI handles", "*wording*", "", "g"), 60, size=140))),
    S("🏢", "Don't paste confidential work info into tools your company hasn't approved.",
      B(0, 1, CHK(["Give key points", "Edit the draft", "Respect work policies"], 80, step=1.0))),
))

# 9
T.append(topic(
    "brainstorm-content-ideas-with-ai", "Never run out of content ideas",
    ("💡", "50 content ideas", "in a minute", "g", "AI <u>brainstorming</u>", ["your niche", "your audience", "you filter"]),
    "Out of ideas for your next post? 💡\n\nTell AI your niche, audience and format: \"I make 30-second reels about money tips for college students in India. Give me 20 video ideas, each with a hook.\" Ask for different angles: myths, mistakes, comparisons, how-tos, stories. Then filter — keep the ones you genuinely find interesting and can add your own experience to.",
    "#contentcreator #ai #chatgpt #reels #ideas",
    S("💡", "Content creator with no ideas today? AI can give you twenty, in a minute.",
      B(0, 1, EMO("💡", 60, 220), H("*20* ideas, fast", 400, 160, at=.6))),
    S("🎯", "Tell it your niche, your audience, and your format.",
      B(0, 1, CARD("I make <b>30-second reels</b> about <b>money tips</b> for <b>college students in India</b>. Give me <b>20 video ideas</b>, each with a hook.", 60))),
    S("🔀", "Ask for different angles. Myths, mistakes, comparisons, how tos, and stories.",
      B(0, 1, TOKS(["myths", "mistakes", "comparisons", "how-tos", "stories"], 60, step=.35), H("different *angles*", 400, 150, at=2.0))),
    S("✂️", "Then filter. Keep only ideas you find interesting, and can add your own experience to.",
      B(0, 1, VS(("AI gives", "*20 ideas*", "", "g"), ("you keep", "*the best 5*", "with your twist", "g"), 60, size=125))),
    S("✅", "AI generates. You curate. That's the combo.",
      B(0, 1, CHK(["Niche + audience + format", "Ask for angles", "Add your own twist"], 80, step=1.0))),
))

# 10
T.append(topic(
    "thirty-day-learning-plan", "Make AI your personal course planner",
    ("📚", "Learn anything", "in 30 days", "g", "A <u>30-day learning plan</u>", ["your level", "daily time", "small steps"]),
    "Want to learn Excel, Python, design or public speaking? AI can build a personal study plan. 📚\n\nTell it your current level, your goal and how much time you have: \"I'm a beginner. I want to build basic Excel dashboards. I have 30 minutes a day for 30 days. Make a day-by-day plan with one small practice task each day.\" Then ask it to explain each day's topic as you go — and use real practice, not just reading.",
    "#learning #ai #chatgpt #upskill #studytips",
    S("📚", "Want to learn a new skill, but don't know where to start? Ask AI to build you a course.",
      B(0, 1, EMO("📚", 60, 220), H("your own *course*", 400, 150, at=.6))),
    S("🎯", "Tell it three things. Your current level, your goal, and how much time you have.",
      B(0, 1, TILES([("📍", "your level"), ("🎯", "your goal"), ("⏰", "daily time")], 60, step=.4), H("the *three* inputs", 440, 150, at=1.4))),
    S("💬", "For example: beginner, basic Excel dashboards, thirty minutes a day, for thirty days.",
      B(0, 1, CARD("I'm a <b>beginner</b>. Goal: <b>basic Excel dashboards</b>. <b>30 min/day, 30 days</b>. Day-by-day plan with <b>one practice task</b> each day.", 60))),
    S("🗓️", "You get a day by day plan, with a small practice task each day.",
      B(0, 1, TERM(["Day 1: Cells, rows, basic formulas", "Day 2: SUM, AVERAGE, practice sheet", "Day 3: Sorting & filters"], 60, title="your plan"), H("*small* daily steps", 420, 140, at=2.0))),
    S("✅", "Ask it to explain each day's topic as you go. And practise, don't just read.",
      B(0, 1, CHK(["Level + goal + time", "Daily practice task", "Practise, don't just read"], 80, step=1.0))),
))

# 11
T.append(topic(
    "clean-messy-data-with-ai", "Clean up messy lists in seconds",
    ("🧹", "Messy list?", "Clean it in seconds", "g", "AI <u>data cleanup</u>", ["fix format", "remove duplicates", "as a table"]),
    "Copied a messy list of names, numbers or addresses? AI can tidy it up. 🧹\n\nPaste it and ask: \"Clean this list: fix capitalisation, remove duplicates, put phone numbers in one format, and return it as a table with columns Name and Phone.\" Then check the result — AI can occasionally drop or alter entries, so compare counts. Don't paste other people's personal data into tools that aren't approved for it.",
    "#excel #ai #chatgpt #productivity #data",
    S("🧹", "A messy list of names and numbers, copied from everywhere. AI can clean it in seconds.",
      B(0, 1, TERM(["RAHUL sharma , 98765 43210", "priya.k 9876543211", "Rahul Sharma - +91 9876543210"], 60, title="messy list"), H("a *mess*", 420, 170, at=2.0))),
    S("💬", "Paste it, and say exactly how you want it cleaned.",
      B(0, 1, CARD("Clean this list: <b>fix capitalisation</b>, <b>remove duplicates</b>, <b>one phone format</b>. Return a <b>table</b>: Name | Phone.", 60))),
    S("📋", "You get a tidy table you can paste into a spreadsheet.",
      B(0, 1, TERM(["Name          | Phone", "Rahul Sharma  | +91 98765 43210", "Priya K       | +91 98765 43211"], 60, title="clean table"), H("*tidy* table", 420, 160, at=2.0))),
    S("🔢", "Then check it. Compare how many rows went in, and came out. AI can occasionally drop entries.",
      B(0, 1, VS(("rows in", "*48*", "", "g"), ("rows out", "*45*", "3 duplicates?", "a"), 60, size=170))),
    S("🔒", "And don't paste other people's personal data into tools that aren't approved for it.",
      B(0, 1, CHK(["Say exactly how", "Ask for a table", "Check the counts"], 80, step=1.0))),
))

# 12
T.append(topic(
    "ask-ai-about-a-photo", "Ask AI questions about any photo",
    ("📷", "Snap a photo,", "ask anything", "g", "AI that can <u>see</u>", ["plants", "menus", "diagrams"]),
    "Many AI assistants can now understand photos. 📷\n\nTake a picture and ask questions: \"What plant is this and how often should I water it?\", \"Translate this menu and suggest a vegetarian dish\", \"Explain this diagram step by step\", or \"What does this dashboard warning light mean?\" AI can misidentify things, so double-check anything important — especially plants, mushrooms, medicines and safety warnings.",
    "#ai #chatgpt #gemini #multimodal #techtips",
    S("📷", "You don't have to type everything. You can show AI a photo, and ask about it.",
      B(0, 1, EMO("📷", 60, 220), H("AI can *see*", 400, 170, at=.6))),
    S("🪴", "What plant is this, and how often should I water it?",
      B(0, 1, BUB("you", "📷 What plant is this? How often to water?", 60), H("*identify* things", 420, 150, at=1.0))),
    S("🍜", "Translate this menu, and suggest a vegetarian dish.",
      B(0, 1, TILES([("🍜", "menus"), ("📊", "diagrams"), ("🚗", "warning lights")], 60, step=.4), H("so many *uses*", 440, 150, at=1.4))),
    S("📐", "Or: explain this diagram from my textbook, step by step.",
      B(0, 1, EMO("📐", 40, 200), H("*explain* it", 330, 160, at=.4))),
    S("⚠️", "AI can misidentify things. Double check anything important. Especially plants, medicines, and safety warnings.",
      B(0, 1, CHK(["Snap & ask", "Translate, identify, explain", "Verify important things"], 80, step=1.0))),
))

# 13
T.append(topic(
    "turn-ideas-into-an-outline", "Turn messy thoughts into a clear outline",
    ("🗂️", "Messy thoughts →", "clear structure", "g", "<u>Brain dump</u> to outline", ["dump it all", "organise", "fill gaps"]),
    "Have lots of ideas but no structure? Do a brain dump. 🗂️\n\nType or speak everything in your head about a topic — no order, no grammar. Then ask AI: \"Organise this into a clear outline with sections and bullet points. Point out anything that seems missing.\" Great for presentations, essays, YouTube scripts and project plans. The ideas stay yours; AI just arranges them.",
    "#productivity #writing #ai #chatgpt #planning",
    S("🗂️", "Lots of ideas in your head, but no idea how to organise them? Do a brain dump.",
      B(0, 1, SCATTER("💭", [[180, 100], [480, 60], [800, 120], [320, 280], [660, 300]], 40, size=100), H("*messy* thoughts", 460, 150, at=1.0))),
    S("🎤", "Type, or speak, everything about the topic. No order, no grammar.",
      B(0, 1, EMO("🎤", 40, 200), H("dump *everything*", 330, 150, at=.4))),
    S("🤖", "Then ask AI to organise it into a clear outline, and point out anything missing.",
      B(0, 1, CARD("Organise this into a <b>clear outline</b> with sections and bullet points. <b>Point out anything missing.</b>", 60))),
    S("📋", "You get a structure. Great for presentations, essays, scripts, and plans.",
      B(0, 1, FLOW([("💭", "brain dump"), ("🤖", "organise"), ("📋", "outline")], 60, step=.6), H("chaos → *clarity*", 520, 150, at=2.0))),
    S("✅", "The ideas stay yours. AI just arranges them.",
      B(0, 1, CHK(["Dump everything", "Ask for an outline", "Fill the gaps"], 80, step=1.0))),
))

# 14
T.append(topic(
    "ai-tutor-hints-not-answers", "Make AI a tutor, not an answer machine",
    ("🎓", "Hints,", "not answers", "g", "AI as a <u>tutor</u>", ["don't solve it", "ask me questions", "real learning"]),
    "If AI just gives you the answer, you don't learn much. 🎓\n\nTell it: \"Act as my tutor. Don't give me the answer. Ask me one question at a time and give hints if I'm stuck. Check my reasoning at each step.\" This makes you think through the problem — which is how you actually learn. Works for maths, coding, science and exam prep.",
    "#studytips #ai #chatgpt #students #learning",
    S("🎓", "If AI solves your homework, you learn nothing. Make it your tutor instead.",
      B(0, 1, VS(("answer machine", "^you copy^", "", "a"), ("tutor", "*you learn*", "", "g"), 60, size=140))),
    S("💬", "Tell it: act as my tutor. Don't give me the answer.",
      B(0, 1, CARD("<b>Act as my tutor.</b> Don't give me the answer. Ask me <b>one question at a time</b>, give <b>hints</b> if I'm stuck, and <b>check my reasoning</b>.", 60))),
    S("❓", "It asks you questions, one step at a time. And gives hints when you're stuck.",
      B(0, 1, BUB("tutor", "What do you think the first step is? 🤔", 60), H("*you* think", 420, 170, at=1.0))),
    S("🧠", "You work through the problem yourself. That's how you actually learn.",
      B(0, 1, FLOW([("❓", "question"), ("🤔", "you try"), ("💡", "hint")], 60, step=.6), H("*real* learning", 520, 160, at=2.0))),
    S("✅", "Works for maths, coding, science, and exam prep.",
      B(0, 1, CHK(["No direct answers", "One step at a time", "Hints when stuck"], 80, step=1.0))),
))

# 15
T.append(topic(
    "rehearse-hard-conversations", "Practise a difficult conversation with AI first",
    ("🗣️", "Practise the", "hard conversation", "g", "AI <u>role-play</u>", ["salary talk", "feedback", "confidence"]),
    "Nervous about asking for a raise, negotiating rent, or giving tough feedback? Practise with AI first. 🗣️\n\nSet the scene: \"Role-play as my manager. I want to ask for a raise based on my results this year. Push back realistically. After 5 exchanges, give me feedback on what I said.\" It helps you find your words and prepare for objections. Real people will react differently — but you'll feel more prepared.",
    "#career #ai #chatgpt #communication #confidence",
    S("🗣️", "Nervous about asking for a raise? Practise the conversation with AI first.",
      B(0, 1, EMO("🗣️", 60, 220), H("*practise* first", 400, 160, at=.6))),
    S("🎭", "Set the scene. Ask AI to role play as your manager, and push back realistically.",
      B(0, 1, CARD("<b>Role-play as my manager.</b> I want to ask for a raise based on this year's results. <b>Push back realistically.</b>", 60))),
    S("💬", "Have the conversation. Answer its objections, like you would in real life.",
      B(0, 1, BUB("'manager'", "Budgets are tight this year. Why now?", 60), H("handle *objections*", 420, 140, at=1.0))),
    S("📝", "Then ask for feedback on what you said, and how to say it better.",
      B(0, 1, FLOW([("🎭", "role-play"), ("💬", "practise"), ("📝", "feedback")], 60, step=.6), H("*improve* your words", 520, 140, at=2.0))),
    S("✅", "Real people will react differently. But you'll feel much more prepared.",
      B(0, 1, CHK(["Set the scene", "Practise objections", "Get feedback"], 80, step=1.0))),
))

# 16
T.append(topic(
    "summarise-long-chat-threads", "Catch up on a long thread in seconds",
    ("💬", "300 unread", "messages?", "g", "<u>Summarise</u> long threads", ["decisions", "action items", "privacy"]),
    "Came back to 300 messages in a work thread or project chat? 💬\n\nCopy the thread (or export it) and ask AI: \"Summarise this. List decisions made, open questions, and anything I need to do.\" Many work tools now have built-in AI summaries too. Be careful with privacy: don't paste other people's personal chats or confidential work conversations into tools that aren't approved for that.",
    "#productivity #ai #chatgpt #worksmarter #tips",
    S("💬", "Back from a break, and there are three hundred unread messages in the project group.",
      B(0, 1, NUM(0, 300, 60, "", label="unread messages", size=260, dur=1.0))),
    S("📋", "Ask AI to summarise. List decisions made, open questions, and anything you need to do.",
      B(0, 1, CARD("Summarise this thread. List: <b>decisions made</b>, <b>open questions</b>, and <b>what I need to do</b>.", 60))),
    S("✅", "Three minutes of reading becomes thirty seconds.",
      B(0, 1, TILES([("✅", "decisions"), ("❓", "open questions"), ("📌", "your tasks")], 60, step=.4), H("the *essentials*", 440, 150, at=1.4))),
    S("🛠️", "Many work tools now have built in AI summaries too.",
      B(0, 1, EMO("🛠️", 40, 200), H("*built-in* summaries", 330, 140, at=.4))),
    S("🔒", "Be careful: don't paste private chats or confidential work into tools that aren't approved for it.",
      B(0, 1, CHK(["Ask for decisions & tasks", "Use built-in tools", "Respect privacy"], 80, step=1.0))),
))

# 17
T.append(topic(
    "save-your-best-prompts", "Save your best prompts as templates",
    ("📌", "Stop rewriting", "the same prompt", "g", "<u>Prompt templates</u>", ["save", "fill blanks", "reuse"]),
    "If you type the same kind of prompt again and again, save it as a template. 📌\n\nKeep your best prompts in a notes app with blanks to fill: \"Write a [platform] caption for [topic]. Audience: [who]. Tone: [tone]. Max [N] words. Give 3 options.\" Many AI apps also let you save custom instructions or reusable prompts. Over time, you build a personal prompt library.",
    "#prompting #ai #chatgpt #productivity #templates",
    S("📌", "You keep typing the same long prompt, again and again. Save it as a template.",
      B(0, 1, EMO("📌", 60, 220), H("*save* your prompts", 400, 140, at=.6))),
    S("📝", "Keep your best prompts in a notes app, with blanks to fill in.",
      B(0, 1, CARD("Write a <b>[platform]</b> caption for <b>[topic]</b>.<br>Audience: <b>[who]</b> · Tone: <b>[tone]</b> · Max <b>[N]</b> words · 3 options", 60))),
    S("⚡", "Next time, just fill the blanks, and paste.",
      B(0, 1, FLOW([("📌", "template"), ("✏️", "fill blanks"), ("⚡", "great result")], 60, step=.6), H("*seconds*, not minutes", 520, 130, at=2.0))),
    S("⚙️", "Many AI apps also let you save custom instructions, or reusable prompts.",
      B(0, 1, EMO("⚙️", 40, 200), H("*built-in* saving", 330, 150, at=.4))),
    S("📚", "Over time, you build your own prompt library.",
      B(0, 1, CHK(["Save winning prompts", "Use [blanks]", "Build a library"], 80, step=1.0))),
))

# 18
T.append(topic(
    "write-reel-hooks-with-ai", "Use AI to write stronger hooks",
    ("🪝", "Better hooks", "with AI", "g", "<u>Hook</u> writing with AI", ["first 2 seconds", "10 options", "test"]),
    "The first 2–3 seconds decide whether people keep watching. 🪝\n\nGive AI your video topic and ask: \"Write 10 hooks under 10 words for a reel about [topic]. Use different styles: question, surprising fact, mistake, bold claim (but true), and 'stop doing this'.\" Pick 2–3 you'd actually say, and test them over different posts. Keep hooks honest — don't promise what the video doesn't deliver.",
    "#reels #contentcreator #ai #hooks #instagramtips",
    S("🪝", "On reels, the first two seconds decide if people keep watching. AI can help you write better hooks.",
      B(0, 1, EMO("🪝", 60, 220), H("the *first 2 seconds*", 400, 140, at=.6))),
    S("💬", "Give it your topic, and ask for ten hooks under ten words, in different styles.",
      B(0, 1, CARD("Write <b>10 hooks under 10 words</b> for a reel about <b>[topic]</b>. Mix styles: question, surprising fact, mistake, bold (but true) claim.", 60))),
    S("🎨", "Question. Surprising fact. Common mistake. Stop doing this.",
      B(0, 1, TOKS(["question?", "surprising fact", "common mistake", "stop doing this"], 60, step=.4), H("hook *styles*", 400, 160, at=2.0))),
    S("🧪", "Pick two or three you'd actually say. Test them across different posts.",
      B(0, 1, VS(("AI gives", "*10 hooks*", "", "g"), ("you test", "*the best 3*", "", "g"), 60, size=140))),
    S("✅", "Keep hooks honest. Never promise what the video doesn't deliver.",
      B(0, 1, CHK(["Ask for 10 options", "Mix styles", "Stay honest"], 80, step=1.0))),
))

# 19
T.append(topic(
    "plan-your-day-with-ai", "Turn a messy to-do list into a realistic day",
    ("🗓️", "A realistic", "daily plan", "g", "<u>Plan your day</u> with AI", ["tasks + time", "priorities", "buffers"]),
    "Long to-do list and no plan? Let AI help you turn it into a realistic schedule. 🗓️\n\nPaste your tasks, how long each might take, and your fixed commitments: \"I work 10–6 with a meeting at 2. Here are my tasks with rough times. Make a realistic schedule with breaks, put the most important task in the morning, and tell me what to move to tomorrow.\" Adjust it to your own energy and priorities.",
    "#productivity #planning #ai #chatgpt #timemanagement",
    S("🗓️", "Fifteen things on your to do list, and no idea where to start? Let AI build a realistic day.",
      B(0, 1, EMO("🗓️", 60, 220), H("a *realistic* day", 400, 150, at=.6))),
    S("📝", "Paste your tasks, rough times, and your fixed commitments.",
      B(0, 1, CARD("I work <b>10–6</b>, meeting at <b>2</b>. Tasks with rough times below. Make a <b>realistic schedule</b> with breaks. <b>Most important task first.</b> What should move to tomorrow?", 60))),
    S("⏰", "It builds a schedule with breaks, and the important work first.",
      B(0, 1, TERM(["10:00  Report (most important)", "12:00  Emails", "14:00  Meeting", "15:30  Calls + buffer"], 60, title="today"), H("a *real* plan", 460, 150, at=2.0))),
    S("➡️", "And it tells you honestly what won't fit today.",
      B(0, 1, VS(("today", "*fits*", "", "g"), ("tomorrow", "*moved*", "no guilt", "g"), 60, size=150))),
    S("✅", "Then adjust it to your own energy and priorities.",
      B(0, 1, CHK(["Tasks + times", "Important first", "Move the rest"], 80, step=1.0))),
))

# 20
T.append(topic(
    "check-ai-maths", "Don't trust AI with maths blindly",
    ("🧮", "AI can get", "maths wrong", "r", "Check <u>AI calculations</u>", ["show steps", "calculator", "spot checks"]),
    "AI chatbots can make arithmetic mistakes, especially with long calculations, percentages and dates. 🧮\n\nThey predict text rather than calculating like a calculator (though some tools can run code or calculators). Ask it to \"show each step\", then check key numbers yourself with a calculator or spreadsheet. For money decisions — EMIs, taxes, investments — always verify with a proper calculator or a professional.",
    "#ai #chatgpt #maths #finance #tips",
    S("🧮", "AI can write an essay in seconds. But it can still get simple maths wrong.",
      B(0, 1, EMO("🧮", 60, 220), H("maths *mistakes*", 400, 150, at=.6))),
    S("🔤", "Most chatbots predict text, rather than calculating like a calculator. Though some tools can run code.",
      B(0, 1, VS(("calculator", "*computes*", "", "g"), ("chatbot", "^predicts text^", "usually", "a"), 60, size=125))),
    S("📋", "So ask it to show each step. Mistakes become easier to spot.",
      B(0, 1, CARD("Calculate this and <b>show each step</b>. Tell me which values you assumed.", 60))),
    S("🔢", "Then check the key numbers yourself, with a calculator or spreadsheet.",
      B(0, 1, FLOW([("🤖", "AI answer"), ("📋", "show steps"), ("🧮", "you verify")], 60, step=.6), H("*trust*, but verify", 520, 140, at=2.0))),
    S("💰", "For money decisions like EMIs, taxes, or investments, always verify properly.",
      B(0, 1, CHK(["Ask for steps", "Check with a calculator", "Verify money maths"], 80, step=1.0))),
))

# 21
T.append(topic(
    "spot-ai-generated-images", "How to tell if an image might be AI-generated",
    ("🖼️", "Real or", "AI-made?", "g", "Spot <u>AI images</u>", ["details", "text", "reverse search"]),
    "AI images are getting very realistic, but there are still clues. 🖼️\n\nLook closely at details: hands and fingers, jewellery, ears, teeth, background text and signs, reflections and shadows. Check if things are oddly smooth or blend into each other. Then check the source: who posted it first? Use reverse image search, and look for labels or content credentials. No single clue is proof — and AI images keep improving.",
    "#ai #deepfake #factcheck #misinformation #techtips",
    S("🖼️", "That viral photo might not be real. Here's how to check if an image could be AI generated.",
      B(0, 1, EMO("🖼️", 60, 220), H("real or *AI*?", 400, 160, at=.6))),
    S("🔍", "Zoom in on details. Hands, fingers, ears, teeth, and jewellery.",
      B(0, 1, TILES([("✋", "hands"), ("👂", "ears"), ("💍", "jewellery")], 60, step=.4), H("check *details*", 440, 150, at=1.4))),
    S("🔤", "Look at text and signs in the background. And at shadows and reflections.",
      B(0, 1, VS(("text & signs", "^garbled?^", "", "a"), ("shadows", "^odd?^", "", "a"), 60, size=115))),
    S("🌐", "Check the source. Who posted it first? Try a reverse image search, and look for labels or content credentials.",
      B(0, 1, FLOW([("🖼️", "image"), ("🔎", "reverse search"), ("📰", "original source")], 60, step=.6), H("check the *source*", 520, 140, at=2.0))),
    S("⚠️", "No single clue is proof. And AI images keep improving. So when unsure, don't share.",
      B(0, 1, CHK(["Zoom into details", "Check text & shadows", "Verify the source"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
