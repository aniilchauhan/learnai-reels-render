"""Learn AI Daily — Productivity Methods: 21 hand-written reels, notebook theme.

Well-known, practical productivity techniques, each credited to its originator where there is one.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="notebook", header="LEARN AI DAILY · GET MORE DONE", end_tag="PRODUCTIVITY, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one productivity method every day.")
CTA_TAGS = "#learnai #productivity #studytips"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "pomodoro-technique", "The tomato timer trick for deep focus",
    ("🍅", "Focus for 25,", "rest for 5", "g", "The <u>Pomodoro</u> Technique", ["25 min", "5 min break", "repeat ×4"]),
    "Can't focus for long? Try the Pomodoro Technique. 🍅\n\nCreated by Francesco Cirillo in the late 1980s and named after his tomato-shaped kitchen timer: work on one task for 25 minutes, then take a 5-minute break. After four rounds, take a longer break of 15–30 minutes. Short sprints make starting easier and breaks stop burnout.",
    "#pomodoro #focus #studywithme #timemanagement #productivityhacks",
    S("🍅", "If you can't focus for more than ten minutes, try a trick named after a tomato.",
      B(0, 1, EMO("🍅", 60, 220), H("the *tomato* trick", 400, 150, at=.6))),
    S("⏲️", "Francesco Cirillo created it in the late nineteen eighties, using a tomato shaped kitchen timer. Pomodoro means tomato, in Italian.",
      B(0, 1, H("*Pomodoro*", 60, 200), LAB("italian for tomato", 320, at=.6))),
    S("⏱️", "Work on one task for twenty five minutes. Then take a five minute break.",
      B(0, 1, VS(("focus", "*25 min*", "one task", "g"), ("break", "*5 min*", "rest", "g"), 60, size=140))),
    S("🔁", "After four rounds, take a longer break. Fifteen to thirty minutes.",
      B(0, 1, TOKS(["🍅 25", "☕ 5", "🍅 25", "☕ 5", "🍅 25", "☕ 5", "🍅 25", "🛋️ 15–30"], 60, step=.3), H("×4, then *rest*", 420, 150, at=2.4))),
    S("✅", "Short sprints make starting easy. And breaks stop you burning out.",
      B(0, 1, CHK(["25 min focus", "5 min break", "Long break after 4"], 80, step=1.0))),
))

# 2
T.append(topic(
    "two-minute-rule", "The 2-minute rule that kills small tasks",
    ("⏱️", "If it takes", "under 2 minutes…", "g", "The <u>2-minute rule</u>", ["do it now", "GTD", "no pile-up"]),
    "Small tasks pile up and drain your mind. ⏱️\n\nThe 2-minute rule, from David Allen's book Getting Things Done: if a task takes less than two minutes, do it right now instead of writing it down or postponing it. Reply to that message, file that document, put that dish away. Anything longer goes on your list.",
    "#gtd #gettingthingsdone #timemanagement #habits #productivityhacks",
    S("⏱️", "Little tasks pile up. A reply here, a form there. Until your to do list feels impossible.",
      B(0, 1, SCATTER("📌", [[180, 100], [480, 60], [780, 120], [300, 280], [640, 300]], 40, size=100), H("tiny tasks *pile up*", 460, 140, at=1.0))),
    S("📘", "The two minute rule comes from David Allen's book, Getting Things Done.",
      B(0, 1, H("*Getting Things Done*", 60, 140), LAB("david allen", 300, at=.6))),
    S("⚡", "If a task takes less than two minutes, do it right now. Don't write it down. Don't postpone it.",
      B(0, 1, VS(("under 2 min", "*do it now*", "", "g"), ("longer", "*list it*", "", "g"), 60, size=125))),
    S("📨", "Reply to that message. File that document. Put that dish away.",
      B(0, 1, TILES([("📨", "reply"), ("🗂️", "file it"), ("🍽️", "dish away")], 60, step=.4), H("*done*, gone", 440, 160, at=1.4))),
    S("✅", "Planning to do it takes longer than just doing it.",
      B(0, 1, CHK(["Under 2 min: do now", "Over 2 min: list it", "Stop the pile-up"], 80, step=1.0))),
))

# 3
T.append(topic(
    "eisenhower-matrix", "Urgent vs important: the 4-box method",
    ("🗂️", "Urgent or", "important?", "g", "The <u>Eisenhower Matrix</u>", ["do", "schedule", "delegate · delete"]),
    "Busy all day but nothing important done? 🗂️\n\nThe Eisenhower Matrix sorts tasks into four boxes: Urgent + Important → do it now. Important, not urgent → schedule it. Urgent, not important → delegate it. Neither → delete it. It's named after US President Dwight Eisenhower, who talked about the difference between urgent and important.",
    "#eisenhowermatrix #prioritization #timemanagement #leadership #productivityhacks",
    S("🗂️", "Busy all day, but nothing important got done? You're confusing urgent with important.",
      B(0, 1, VS(("urgent", "^now!^", "loud", "a"), ("important", "*matters*", "quiet", "g"), 60, size=130))),
    S("🔴", "Urgent and important? Do it now. A deadline today, a real emergency.",
      B(0, 1, H("1. *Do* it now", 60, 160), LAB("urgent + important", 300, at=.6))),
    S("📅", "Important, but not urgent? Schedule it. Exercise, learning, planning. This box changes your life.",
      B(0, 1, H("2. *Schedule* it", 60, 160), LAB("important, not urgent", 300, at=.6))),
    S("🤝", "Urgent, but not important? Delegate it. Neither? Delete it.",
      B(0, 1, VS(("urgent only", "*delegate*", "", "g"), ("neither", "~delete~", "", "r"), 60, size=125))),
    S("🎖️", "It's named after US President Dwight Eisenhower, who talked about urgent versus important.",
      B(0, 1, CHK(["Do", "Schedule", "Delegate", "Delete"], 80, step=.8))),
))

# 4
T.append(topic(
    "eat-the-frog", "Eat the frog: do the hardest task first",
    ("🐸", "Eat the frog", "first thing", "g", "The <u>Eat the Frog</u> method", ["hardest first", "morning", "momentum"]),
    "Do your hardest, most important task first. 🐸\n\n\"Eat the frog\" was popularised by Brian Tracy's book Eat That Frog! The idea: your \"frog\" is the task you're most likely to put off. Do it first thing, before email and messages. Everything after feels easier, and the day already has a win.",
    "#eatthefrog #procrastination #morningroutine #discipline #productivityhacks",
    S("🐸", "There's a task you keep avoiding. Productivity people call it your frog. And you should eat it first.",
      B(0, 1, EMO("🐸", 60, 220), H("eat the *frog*", 400, 160, at=.6))),
    S("📘", "The idea was popularised by Brian Tracy's book, Eat That Frog.",
      B(0, 1, H("*Eat That Frog!*", 60, 160), LAB("brian tracy", 300, at=.6))),
    S("😬", "Your frog is the important task you're most likely to put off.",
      B(0, 1, EMO("😬", 40, 200), H("the task you *avoid*", 330, 140, at=.4))),
    S("🌅", "Do it first thing. Before email, before messages, before scrolling.",
      B(0, 1, FLOW([("🐸", "frog first"), ("📧", "then email"), ("📱", "then the rest")], 60, step=.6), H("*order* matters", 520, 150, at=2.0))),
    S("🏆", "Everything after feels easier. And your day already has a win.",
      B(0, 1, CHK(["Pick your frog", "Do it first", "Win the day early"], 80, step=1.0))),
))

# 5
T.append(topic(
    "parkinsons-law", "Why tasks take as long as you give them",
    ("⌛", "Work expands to", "fill the time", "g", "<u>Parkinson's Law</u>", ["1955", "deadlines", "time boxes"]),
    "Ever noticed a task takes exactly as long as you give it? ⌛\n\nThat's Parkinson's Law: \"work expands so as to fill the time available for its completion\" — from a 1955 essay by C. Northcote Parkinson in The Economist. Use it: give tasks shorter, realistic deadlines (time boxes), and you'll often finish faster.",
    "#parkinsonslaw #deadlines #timemanagement #focus #productivityhacks",
    S("⌛", "Give yourself a week for a task, it takes a week. Give yourself a day, somehow it takes a day.",
      B(0, 1, VS(("given 1 week", "*1 week*", "", "g"), ("given 1 day", "*1 day*", "", "g"), 60, size=140))),
    S("📜", "That's Parkinson's Law. Work expands to fill the time available.",
      B(0, 1, H("work *expands*", 60, 180), LAB("to fill the time available", 300, at=.6))),
    S("📰", "It comes from a nineteen fifty five essay by C. Northcote Parkinson, in The Economist.",
      B(0, 1, H("*1955*", 60, 240), LAB("the economist essay", 340, at=.6))),
    S("⏳", "Extra time doesn't make work better. We just polish, wait, and overthink.",
      B(0, 1, TILES([("✨", "over-polish"), ("⏳", "wait"), ("🤔", "overthink")], 60, step=.4), H("time *leaks*", 440, 160, at=1.4))),
    S("🎯", "So use it. Give each task a shorter, realistic deadline. A time box.",
      B(0, 1, CHK(["Set a time box", "Short but realistic", "Stop when time's up"], 80, step=1.0))),
))

# 6
T.append(topic(
    "time-blocking", "Plan your day like a calendar, not a list",
    ("📅", "Stop to-do lists.", "Block time.", "g", "<u>Time blocking</u>", ["calendar", "one task per block", "buffers"]),
    "A to-do list tells you WHAT to do. A calendar tells you WHEN. 📅\n\nTime blocking means giving each task its own slot in your calendar — e.g. 9–11 report, 11–11:30 email, 2–3 calls. Group small tasks together, leave buffer time for surprises, and protect your blocks like meetings.",
    "#timeblocking #calendar #planning #timemanagement #productivityhacks",
    S("📅", "Your to do list has twenty items, and you finish three. The problem? A list has no time.",
      B(0, 1, EMO("📝", 60, 220), H("a list has no *time*", 400, 140, at=.6))),
    S("🧱", "Time blocking means giving each task its own slot in your calendar.",
      B(0, 1, TERM(["09:00  Write report", "11:00  Email + messages", "14:00  Calls", "16:00  Buffer"], 60, title="today"), H("each task gets a *slot*", 460, 130, at=2.0))),
    S("📦", "Group small tasks, like email and calls, into one block. Instead of doing them all day.",
      B(0, 1, VS(("scattered", "^all day^", "", "a"), ("batched", "*one block*", "", "g"), 60, size=125))),
    S("🛟", "Leave buffer time. Something unexpected always comes up.",
      B(0, 1, EMO("🛟", 40, 200), H("add *buffers*", 330, 160, at=.4))),
    S("🛡️", "Then protect your blocks, like meetings you can't skip.",
      B(0, 1, CHK(["Task → time slot", "Batch small tasks", "Add buffers"], 80, step=1.0))),
))

# 7
T.append(topic(
    "task-switching-cost", "Why multitasking makes you slower",
    ("🔀", "Multitasking", "is a myth", "r", "The cost of <u>task switching</u>", ["switch cost", "mistakes", "single-task"]),
    "Multitasking feels productive — but your brain mostly switches between tasks, it doesn't do them at the same time. 🔀\n\nResearch on task switching shows each switch has a cost: you slow down and make more mistakes while your brain refocuses. Constantly checking messages while working adds up. Try single-tasking: one task, one window, until a natural break.",
    "#multitasking #focus #deepwork #brain #productivityhacks",
    S("🔀", "You think you're multitasking. Your brain is actually switching, back and forth. And every switch costs you.",
      B(0, 1, EMO("🔀", 60, 220), H("not multi, *switching*", 400, 130, at=.6))),
    S("🧠", "For most thinking tasks, the brain doesn't do two things at once. It jumps between them.",
      B(0, 1, FLOW([("📄", "task A"), ("🔀", "switch"), ("📊", "task B")], 60, step=.6), H("*jump*, jump, jump", 520, 150, at=2.0))),
    S("🐢", "Research on task switching shows each switch slows you down, and causes more mistakes.",
      B(0, 1, TILES([("🐢", "slower"), ("❌", "more mistakes"), ("😩", "more tired")], 60, step=.4), H("the *switch cost*", 440, 150, at=1.4))),
    S("📱", "Checking messages every few minutes while working? That's dozens of switches a day.",
      B(0, 1, EMO("📱", 40, 200), H("*dozens* of switches", 330, 140, at=.4))),
    S("🎯", "Try single tasking. One task, one window, until a natural break.",
      B(0, 1, CHK(["One task at a time", "Close extra tabs", "Check messages in batches"], 80, step=1.0))),
))

# 8
T.append(topic(
    "pareto-80-20-rule", "The 80/20 rule: most results come from a few things",
    ("📊", "20% of effort,", "80% of results?", "g", "The <u>Pareto Principle</u>", ["80/20", "focus", "rule of thumb"]),
    "A few things usually create most of your results. 📊\n\nThe Pareto Principle (the 80/20 rule) is named after economist Vilfredo Pareto, who observed that about 80% of land in Italy was owned by about 20% of people. It's a rule of thumb, not a law: often a small share of tasks, clients or habits drives most of the outcome. Find your 20% and protect time for it.",
    "#pareto #8020rule #focus #business #productivityhacks",
    S("📊", "Most of your results probably come from a small number of things you do. That's the eighty twenty rule.",
      B(0, 1, VS(("effort", "*20%*", "", "g"), ("results", "*80%*", "", "g"), 60, size=200))),
    S("🇮🇹", "It's named after economist Vilfredo Pareto. He noticed about eighty percent of land in Italy was owned by about twenty percent of people.",
      B(0, 1, H("*Vilfredo Pareto*", 60, 150), LAB("italian economist", 300, at=.6))),
    S("🔍", "People later noticed similar patterns everywhere. A few clients bring most revenue. A few habits drive most progress.",
      B(0, 1, BARS([("Top 20% of tasks", 80, "g"), ("Other 80%", 20, "a")], 60, show=False), H("a *lopsided* world", 380, 140, at=1.0))),
    S("⚠️", "It's a rule of thumb, not an exact law. The numbers won't always be eighty and twenty.",
      B(0, 1, EMO("⚠️", 40, 200), H("a *rule of thumb*", 330, 150, at=.4))),
    S("🎯", "So find your twenty percent. And protect time for it.",
      B(0, 1, CHK(["List your tasks", "Find the high-impact few", "Do those first"], 80, step=1.0))),
))

# 9
T.append(topic(
    "ivy-lee-method", "The 100-year-old to-do list method",
    ("📋", "A to-do method", "from 1918", "g", "The <u>Ivy Lee</u> method", ["6 tasks", "in order", "one at a time"]),
    "One of the simplest productivity methods is over 100 years old. 📋\n\nThe Ivy Lee Method, from consultant Ivy Lee around 1918: at the end of each day, write down the six most important tasks for tomorrow. Rank them in order. Tomorrow, work on task 1 until it's done, then task 2. Move unfinished ones to the next day's list. Repeat.",
    "#ivylee #todolist #planning #simplicity #productivityhacks",
    S("📋", "One of the simplest to do list methods is over a hundred years old. And it still works.",
      B(0, 1, EMO("📋", 60, 220), H("*100+* years old", 400, 150, at=.6))),
    S("🌙", "At the end of each day, write down the six most important tasks for tomorrow. No more than six.",
      B(0, 1, TOKS(["1", "2", "3", "4", "5", "6"], 60, step=.3), H("*six* tasks", 360, 170, at=1.8))),
    S("🔢", "Rank them, in order of importance.",
      B(0, 1, H("*rank* them", 60, 200), LAB("most important first", 320, at=.6))),
    S("1️⃣", "Tomorrow, work on task one until it's done. Then task two. Don't jump around.",
      B(0, 1, FLOW([("1️⃣", "finish"), ("2️⃣", "then"), ("3️⃣", "then")], 60, step=.6), H("*one* at a time", 520, 150, at=2.0))),
    S("🔁", "Unfinished tasks move to the next day's list. That's it. Simple, and hard to argue with.",
      B(0, 1, CHK(["Write 6 tasks tonight", "Rank them", "Work in order"], 80, step=1.0))),
))

# 10
T.append(topic(
    "rule-of-three", "Pick just 3 things for today",
    ("3️⃣", "Pick only", "3 things", "g", "The <u>Rule of Three</u>", ["3 outcomes", "realistic", "daily win"]),
    "Long to-do lists make you feel behind all day. 3️⃣\n\nTry the Rule of Three: each morning, choose just three outcomes that would make today a success. Not 20 tasks — three results. Do them before anything else. If you finish them, the day is a win, and everything else is a bonus.",
    "#ruleofthree #goals #focus #planning #productivityhacks",
    S("3️⃣", "A twenty item to do list makes you feel behind before you even start. Try three.",
      B(0, 1, VS(("20 tasks", "^😩^", "always behind", "a"), ("3 outcomes", "*😌*", "doable", "g"), 60))),
    S("🌅", "Each morning, choose just three outcomes that would make today a success.",
      B(0, 1, H("*3* outcomes", 60, 200), LAB("not 20 tasks", 320, at=.6))),
    S("🎯", "Outcomes, not activities. Not work on report. But, send the report.",
      B(0, 1, VS(("activity", "^work on report^", "", "a"), ("outcome", "*send report*", "", "g"), 60, size=100))),
    S("⚡", "Do those three first, before anything else.",
      B(0, 1, EMO("⚡", 40, 200), H("those *first*", 330, 160, at=.4))),
    S("🏆", "Finish them, and the day's a win. Everything else is a bonus.",
      B(0, 1, CHK(["Outcome 1", "Outcome 2", "Outcome 3"], 80, step=1.0))),
))

# 11
T.append(topic(
    "kanban-board", "The Toyota board that organises any project",
    ("🗂️", "To do → Doing", "→ Done", "g", "The <u>Kanban</u> board", ["3 columns", "limit WIP", "Toyota"]),
    "A simple board can organise almost any project. 🗂️\n\nKanban comes from Toyota's factories, where cards signalled what to make next. A personal Kanban board has three columns: To Do, Doing, Done. Move sticky notes or cards across. The key rule: limit how many things are in \"Doing\" at once, so you finish before you start more.",
    "#kanban #projectmanagement #agile #organization #productivityhacks",
    S("🗂️", "One of the simplest ways to organise a project came from a car factory.",
      B(0, 1, EMO("🏭", 60, 220), H("from a *car factory*", 400, 140, at=.6))),
    S("🚗", "Kanban was developed at Toyota, where cards signalled what to make next. Kanban means signboard, in Japanese.",
      B(0, 1, H("*Kanban*", 60, 200), LAB("japanese: signboard", 320, at=.6))),
    S("📋", "A personal Kanban board has three columns. To do. Doing. Done.",
      B(0, 1, FLOW([("📝", "To Do"), ("⚙️", "Doing"), ("✅", "Done")], 60, step=.6), H("move cards →", 520, 150, at=2.0))),
    S("✋", "The key rule: limit how many things are in doing, at once. Say, three.",
      B(0, 1, H("Doing: *max 3*", 60, 170), LAB("limit work in progress", 300, at=.6))),
    S("🏁", "So you finish things, before starting more. Works on paper, a whiteboard, or an app.",
      B(0, 1, CHK(["3 columns", "Limit 'Doing'", "Finish before starting"], 80, step=1.0))),
))

# 12
T.append(topic(
    "capture-everything-gtd", "Stop using your brain as a to-do list",
    ("🧠", "Your brain is", "for ideas, not storage", "g", "<u>Capture</u> everything", ["one inbox", "write it down", "clear mind"]),
    "Trying to remember everything is exhausting. 🧠\n\nA core idea of David Allen's Getting Things Done: your mind is for having ideas, not for storing them. Capture every task, idea and reminder in one trusted place — a notes app or notebook — the moment it appears. Then review that inbox regularly. A clear head makes it easier to focus.",
    "#gtd #gettingthingsdone #mentalload #notes #productivityhacks",
    S("🧠", "Remember to call the bank. Buy milk. Reply to that email. Your brain is trying to hold all of it.",
      B(0, 1, SCATTER("💭", [[180, 100], [500, 60], [800, 120], [340, 280], [660, 300]], 40, size=100), H("*too much* to hold", 460, 140, at=1.0))),
    S("📘", "A core idea from Getting Things Done: your mind is for having ideas, not storing them.",
      B(0, 1, VS(("mind", "*ideas*", "", "g"), ("not for", "^storage^", "", "a"), 60, size=150))),
    S("📥", "So capture everything in one trusted place, the moment it appears. A notes app or a notebook.",
      B(0, 1, FLOW([("💭", "a thought"), ("✍️", "write it"), ("📥", "one inbox")], 60, step=.6), H("*capture* it", 520, 150, at=2.0))),
    S("🔁", "Then review that inbox regularly, and decide what each item needs.",
      B(0, 1, EMO("🔁", 40, 200), H("*review* often", 330, 160, at=.4))),
    S("😌", "When your brain stops juggling reminders, it's easier to focus.",
      B(0, 1, CHK(["One capture place", "Write it immediately", "Review regularly"], 80, step=1.0))),
))

# 13
T.append(topic(
    "smart-goals", "How to set goals you actually achieve",
    ("🎯", "Make your goals", "SMART", "g", "<u>SMART</u> goals", ["specific", "measurable", "time-bound"]),
    "\"Get fit\" isn't a goal — it's a wish. 🎯\n\nSMART goals are Specific, Measurable, Achievable, Relevant and Time-bound. The idea is often credited to George T. Doran's 1981 article. Compare \"get fit\" with \"walk 30 minutes, 5 days a week, for the next 8 weeks\". The second one tells you exactly what to do and when you've done it.",
    "#smartgoals #goalsetting #motivation #planning #productivityhacks",
    S("🎯", "Get fit isn't a goal. It's a wish. Here's how to turn it into a real goal.",
      B(0, 1, H("\"Get fit\"", 60, 180), STAMP("wish", 640, 240, at=1.0))),
    S("🔤", "Make it SMART. Specific, Measurable, Achievable, Relevant, Time bound.",
      B(0, 1, TOKS(["Specific", "Measurable", "Achievable", "Relevant", "Time-bound"], 60, step=.4), H("*S·M·A·R·T*", 420, 160, at=2.2))),
    S("📏", "Specific and measurable: what exactly, and how will you know you did it?",
      B(0, 1, EMO("📏", 40, 200), H("what, exactly, and *how much*?", 330, 120, at=.4))),
    S("⏰", "Compare: get fit. Versus: walk thirty minutes, five days a week, for eight weeks.",
      B(0, 1, VS(("vague", "^get fit^", "", "a"), ("SMART", "*30 min × 5*", "for 8 weeks", "g"), 60, size=115))),
    S("✅", "The second one tells you exactly what to do today, and when you've succeeded.",
      B(0, 1, CHK(["Specific & measurable", "Realistic & relevant", "Has a deadline"], 80, step=1.0))),
))

# 14
T.append(topic(
    "habit-stacking", "Build new habits by stacking them",
    ("🔗", "Stack a new habit", "on an old one", "g", "<u>Habit stacking</u>", ["after I…", "I will…", "tiny start"]),
    "Struggling to build a new habit? Attach it to one you already have. 🔗\n\nHabit stacking (popularised by James Clear's Atomic Habits, building on BJ Fogg's Tiny Habits) uses a simple formula: \"After I [current habit], I will [new habit].\" For example: after I pour my morning tea, I will read one page. Start tiny, so it's easy to repeat.",
    "#habits #atomichabits #selfimprovement #routine #productivityhacks",
    S("🔗", "New habits fail because they have no trigger. So borrow one, from a habit you already have.",
      B(0, 1, EMO("🔗", 60, 220), H("*borrow* a trigger", 400, 150, at=.6))),
    S("📝", "The formula: after I do my current habit, I will do my new habit.",
      B(0, 1, H("After I *[old habit]*,", 60, 130), H("I will *[new habit]*.", 260, 130, at=.8))),
    S("☕", "For example. After I pour my morning tea, I will read one page.",
      B(0, 1, FLOW([("☕", "pour tea"), ("➡️", "then"), ("📖", "read 1 page")], 60, step=.6), H("*stacked*", 520, 170, at=2.0))),
    S("🐜", "Start tiny. One page, one push up, one minute. So it's easy to repeat every day.",
      B(0, 1, TILES([("📖", "1 page"), ("💪", "1 push-up"), ("🧘", "1 minute")], 60, step=.4), H("start *tiny*", 440, 160, at=1.4))),
    S("📚", "This idea was popularised by James Clear's book Atomic Habits, building on BJ Fogg's work on tiny habits.",
      B(0, 1, CHK(["Pick an anchor habit", "Add a tiny new one", "Repeat daily"], 80, step=1.0))),
))

# 15
T.append(topic(
    "one-percent-better-math", "The math of getting 1% better every day",
    ("📈", "1% better daily", "= 37× in a year", "g", "The <u>1% rule</u>", ["1.01³⁶⁵", "compounding", "small steps"]),
    "Small daily improvements compound. 📈\n\nThe maths: 1.01 multiplied by itself 365 times is about 37.8. And 0.99 to the power of 365 is about 0.03. It's a metaphor — real life isn't that neat — but the point stands: tiny habits, repeated daily, add up to big differences over a year.",
    "#compounding #selfimprovement #habits #motivation #productivityhacks",
    S("📈", "Get just one percent better every day, and the maths gets surprising.",
      B(0, 1, EMO("📈", 60, 220), H("just *1%* a day", 400, 150, at=.6))),
    S("🔢", "One point zero one, multiplied by itself three hundred and sixty five times, is about thirty seven point eight.",
      B(0, 1, H("1.01 ^ 365", 60, 150), NUM(1, 37.8, 260, "", dec=1, label="≈ after one year", size=220, dur=1.2))),
    S("📉", "But one percent worse every day? Point nine nine to the power three sixty five is about zero point zero three.",
      B(0, 1, VS(("1% better", "*37.8*", "", "g"), ("1% worse", "~0.03~", "", "r"), 60, size=150))),
    S("💭", "It's a metaphor. Real life isn't that neat. But the point stands.",
      B(0, 1, EMO("💭", 40, 200), H("a *metaphor*", 330, 160, at=.4))),
    S("🌱", "Tiny habits, repeated daily, add up to big differences over a year.",
      B(0, 1, CHK(["Small steps", "Every day", "Compounding wins"], 80, step=1.0))),
))

# 16
T.append(topic(
    "phone-in-another-room", "Your phone hurts focus, even when it's face down",
    ("📵", "Phone face down?", "Still distracting", "a", "The <u>phone-nearby</u> effect", ["another room", "attention", "study"]),
    "Your phone may distract you even when you're not using it. 📵\n\nA 2017 study by Adrian Ward and colleagues found people did slightly worse on attention and memory tests when their phone was on the desk — even face down and silent — than when it was in another room. The effect is debated, but it's an easy experiment: put your phone in another room for your next focus session.",
    "#phoneaddiction #focus #digitalwellbeing #study #productivityhacks",
    S("📵", "You put your phone face down on silent, and think you're focused. It might still be pulling your attention.",
      B(0, 1, EMO("📵", 60, 220), H("face down, still *distracting*", 400, 120, at=.6))),
    S("🔬", "In a twenty seventeen study, people took attention and memory tests, with their phone in different places.",
      B(0, 1, TILES([("🖥️", "on the desk"), ("🎒", "in a bag"), ("🚪", "other room")], 60, step=.4), H("where's your *phone*?", 440, 140, at=1.4))),
    S("📊", "Those with the phone in another room did a bit better, than those with it on the desk. Even face down and silent.",
      B(0, 1, VS(("on desk", "^worse^", "", "a"), ("other room", "*better*", "", "g"), 60, size=150))),
    S("🤔", "The effect is debated by researchers. But it costs nothing to test on yourself.",
      B(0, 1, EMO("🤔", 40, 200), H("*test* it yourself", 330, 140, at=.4))),
    S("🚪", "For your next focus session, put your phone in another room.",
      B(0, 1, CHK(["Phone in another room", "Set a focus timer", "Check it on breaks"], 80, step=1.0))),
))

# 17
T.append(topic(
    "deep-work-blocks", "Deep work: the skill that's getting rare",
    ("🧘", "Deep work", "beats busy work", "g", "<u>Deep work</u> vs shallow work", ["no distractions", "hard thinking", "Cal Newport"]),
    "Answering messages all day feels busy — but it's shallow work. 🧘\n\nIn his 2016 book Deep Work, Cal Newport describes deep work as focused, distraction-free effort on cognitively demanding tasks — the kind that creates real value and improves your skills. Schedule deep work blocks (start with 60–90 minutes), turn off distractions, and treat them as appointments.",
    "#deepwork #calnewport #focus #career #productivityhacks",
    S("🧘", "You were busy all day, replying, scrolling, attending. But did you do any deep work?",
      B(0, 1, EMO("🧘", 60, 220), H("busy ≠ *deep*", 400, 160, at=.6))),
    S("📘", "Cal Newport's book Deep Work describes it as focused, distraction free effort on hard thinking tasks.",
      B(0, 1, H("*Deep Work*", 60, 200), LAB("cal newport, 2016", 320, at=.6))),
    S("⚖️", "Shallow work is easy, and easy to interrupt. Deep work creates real value, and builds skills.",
      B(0, 1, VS(("shallow", "^email^", "easy", "a"), ("deep", "*build*", "valuable", "g"), 60, size=150))),
    S("⏰", "Schedule deep work blocks. Start with sixty to ninety minutes.",
      B(0, 1, NUM(0, 90, 60, " min", label="a deep work block", size=240, dur=1.0))),
    S("🔕", "Turn off distractions, and treat the block like an appointment.",
      B(0, 1, CHK(["Block 60–90 min", "No notifications", "One hard task"], 80, step=1.0))),
))

# 18
T.append(topic(
    "weekly-review", "The 30-minute weekly habit that keeps life on track",
    ("🗓️", "30 minutes a week", "saves your week", "g", "The <u>weekly review</u>", ["clear inbox", "check calendar", "plan next week"]),
    "One 30-minute habit can keep everything on track. 🗓️\n\nThe weekly review (a key habit in Getting Things Done): once a week, clear your inboxes and notes, look back at last week's calendar for loose ends, look ahead at next week, update your task list, and pick your top priorities. Many people do it on Friday afternoon or Sunday evening.",
    "#weeklyreview #gtd #planning #routine #productivityhacks",
    S("🗓️", "Things slip through the cracks because nobody steps back to look. That's what a weekly review fixes.",
      B(0, 1, EMO("🗓️", 60, 220), H("step *back*", 400, 160, at=.6))),
    S("📥", "Once a week, clear your inboxes and notes. Process everything you captured.",
      B(0, 1, EMO("📥", 40, 200), H("clear the *inbox*", 330, 150, at=.4))),
    S("🔙", "Look back at last week's calendar. Any loose ends, or follow ups?",
      B(0, 1, VS(("look back", "*last week*", "loose ends", "g"), ("look ahead", "*next week*", "prepare", "g"), 60, size=125))),
    S("📋", "Look ahead at next week. Update your task list, and pick your top priorities.",
      B(0, 1, FLOW([("📥", "clear"), ("🔙", "review"), ("🎯", "plan")], 60, step=.6), H("*30* minutes", 520, 160, at=2.0))),
    S("✅", "Many people do it on Friday afternoon, or Sunday evening. Pick a time and stick to it.",
      B(0, 1, CHK(["Clear inboxes", "Review last week", "Plan next week"], 80, step=1.0))),
))

# 19
T.append(topic(
    "five-second-rule-start", "Count 5-4-3-2-1 and just start",
    ("🚀", "5 · 4 · 3 · 2 · 1", "Go", "g", "The <u>5 Second Rule</u>", ["count down", "move", "no overthinking"]),
    "Overthinking before you start? Count down. 🚀\n\nThe 5 Second Rule, popularised by Mel Robbins: when you know you should do something, count 5-4-3-2-1 and physically move before your brain talks you out of it. It's a simple tool to interrupt hesitation — useful for getting out of bed, starting a workout or making that call.",
    "#5secondrule #melrobbins #motivation #procrastination #productivityhacks",
    S("🚀", "You know you should start. But your brain says, five more minutes. Try this.",
      B(0, 1, BUB("brain", "Just 5 more minutes… 😴", 60), H("the *hesitation*", 420, 150, at=1.0))),
    S("⏳", "Count backwards. Five, four, three, two, one.",
      B(0, 1, TOKS(["5", "4", "3", "2", "1"], 60, step=.4), H("*count down*", 360, 170, at=2.0))),
    S("🏃", "And on one, physically move. Stand up. Open the file. Pick up the phone.",
      B(0, 1, EMO("🏃", 40, 200), H("on 1, *move*", 330, 170, at=.4))),
    S("🧠", "The countdown interrupts the overthinking, before your brain talks you out of it.",
      B(0, 1, VS(("without", "^overthink^", "", "a"), ("with countdown", "*act*", "", "g"), 60, size=140))),
    S("📘", "It was popularised by Mel Robbins. Use it for getting up, workouts, or that call you're avoiding.",
      B(0, 1, CHK(["Notice hesitation", "Count 5-4-3-2-1", "Move on 1"], 80, step=1.0))),
))

# 20
T.append(topic(
    "batch-similar-tasks", "Batch your tasks and save hours",
    ("📦", "Do similar tasks", "together", "g", "<u>Task batching</u>", ["group", "one block", "less switching"]),
    "Doing similar tasks together saves time and energy. 📦\n\nTask batching means grouping similar work — replying to emails, making calls, running errands, editing videos — and doing them in one block instead of scattering them across the day. You stay in one mode, switch less, and finish faster. For example: all calls 4–5 PM; all errands on Saturday morning.",
    "#batching #timemanagement #focus #efficiency #productivityhacks",
    S("📦", "Email, then a call, then editing, then email again. Your day feels like a blender.",
      B(0, 1, TOKS(["📧", "📞", "🎬", "📧", "📞", "🎬"], 60, step=.3), H("a *blender* day", 360, 150, at=1.8))),
    S("🗂️", "Task batching means grouping similar work, and doing it all in one block.",
      B(0, 1, VS(("scattered", "^mixed^", "all day", "a"), ("batched", "*grouped*", "one block", "g"), 60, size=125))),
    S("⚙️", "You stay in one mode. Fewer switches, less warm up time each time.",
      B(0, 1, EMO("⚙️", 40, 200), H("stay in *one mode*", 330, 140, at=.4))),
    S("🕓", "For example. All calls from four to five. All errands on Saturday morning.",
      B(0, 1, TERM(["10:00  All emails", "16:00  All calls", "Sat AM  All errands"], 60, title="batched"), H("*grouped*", 420, 160, at=2.0))),
    S("✅", "Try batching just one type of task this week, and notice the difference.",
      B(0, 1, CHK(["Group similar tasks", "One block each", "Fewer switches"], 80, step=1.0))),
))

# 21
T.append(topic(
    "inbox-zero", "Inbox Zero isn't about having zero emails",
    ("📧", "Inbox Zero", "isn't what you think", "g", "The real <u>Inbox Zero</u>", ["Merlin Mann", "decide", "act"]),
    "Inbox Zero isn't really about having zero emails. 📧\n\nThe idea, from productivity writer Merlin Mann, is about how little of your attention the inbox takes. Check email at set times and process each message once: delete, delegate, respond (if quick), defer (add to your task list), or do. The inbox becomes a place to decide, not a to-do list.",
    "#inboxzero #email #timemanagement #worklife #productivityhacks",
    S("📧", "Inbox zero sounds like having no emails. But that's not really the point.",
      B(0, 1, H("Inbox *0*", 60, 220), STAMP("not really", 480, 260, at=1.0))),
    S("🧠", "The idea, from Merlin Mann, is about how little of your attention your inbox takes.",
      B(0, 1, EMO("🧠", 40, 200), H("*attention*, not count", 330, 140, at=.4))),
    S("⏰", "Check email at set times. Not every five minutes.",
      B(0, 1, VS(("always on", "^every 5 min^", "", "a"), ("set times", "*2–3×/day*", "", "g"), 60, size=110))),
    S("✂️", "Process each message once. Delete, delegate, respond, defer, or do.",
      B(0, 1, TOKS(["Delete", "Delegate", "Respond", "Defer", "Do"], 60, step=.4), H("*decide* once", 380, 160, at=2.2))),
    S("✅", "Your inbox becomes a place to decide. Not a to do list.",
      B(0, 1, CHK(["Set email times", "Touch each email once", "Tasks go to your list"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
