"""Learn AI Daily — Fitness Science: 21 hand-written reels, dark theme.

General, evidence-based fitness education (WHO guidelines and well-established exercise science). No diet targets.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="dark", header="LEARN AI DAILY · FITNESS SCIENCE", end_tag="FITNESS, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one fitness fact every day.")
CTA_TAGS = "#learnai #fitness #fitnesstips"
NOTE = "\n\nGeneral information, not medical advice. If you have a health condition, injury or are pregnant, check with a doctor before starting a new exercise routine."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "who-150-minutes-guideline", "How much exercise you actually need each week",
    ("🏃", "How much exercise", "do you need?", "g", "The <u>WHO</u> guideline", ["150–300 min", "2× strength", "move more"]),
    "How much exercise do adults need? The World Health Organization's guideline is a good starting point. 🏃\n\nAdults should aim for at least 150–300 minutes a week of moderate activity (like brisk walking or cycling), or 75–150 minutes of vigorous activity — or a mix. Plus muscle-strengthening activities on 2 or more days a week. And reduce long periods of sitting. Some activity is better than none — start small and build up.",
    "#who #exercise #health #walking #workout",
    S("🏃", "How much exercise do you actually need? The World Health Organization gives a clear answer.",
      B(0, 1, EMO("🏃", 60, 220), H("how *much*?", 400, 170, at=.6))),
    S("🚶", "At least one hundred fifty to three hundred minutes a week, of moderate activity. Like brisk walking.",
      B(0, 1, NUM(0, 150, 60, "+ min", label="moderate activity per week", size=220, dur=1.0))),
    S("⚡", "Or seventy five to one fifty minutes of vigorous activity. Or a mix of both.",
      B(0, 1, VS(("moderate", "*150–300*", "min / week", "g"), ("vigorous", "*75–150*", "min / week", "g"), 60, size=140))),
    S("💪", "Plus muscle strengthening activities, on two or more days a week.",
      B(0, 1, H("*2+ days*", 60, 220), LAB("of strength training", 340, at=.6))),
    S("✅", "And sit less. Some activity is better than none. Start small, and build up.",
      B(0, 1, CHK(["150+ min moderate", "Strength 2× a week", "Sit less"], 80, step=1.0))),
))

# 2
T.append(topic(
    "talk-test-exercise-intensity", "The talk test: how hard are you working?",
    ("🗣️", "Can you talk", "while exercising?", "g", "The <u>talk test</u>", ["moderate", "vigorous", "no gadgets"]),
    "You don't need a fitness watch to judge exercise intensity. Try the talk test. 🗣️\n\nModerate intensity: you can talk, but not sing. Vigorous intensity: you can only say a few words before needing a breath. Very easy: you could sing comfortably. It's a simple way to make sure your brisk walk is actually brisk.",
    "#walking #cardio #exercise #fitness #health",
    S("🗣️", "How do you know if your workout is moderate or vigorous? You don't need a watch. Just talk.",
      B(0, 1, EMO("🗣️", 60, 220), H("the *talk* test", 400, 160, at=.6))),
    S("🎤", "If you could sing comfortably, it's very light.",
      B(0, 1, H("can *sing*", 60, 200), LAB("= very light", 320, at=.6))),
    S("💬", "If you can talk, but not sing, that's moderate intensity.",
      B(0, 1, H("can *talk*, not sing", 60, 150), LAB("= moderate", 320, at=.6))),
    S("😮‍💨", "If you can only say a few words before needing a breath, that's vigorous.",
      B(0, 1, BARS([("Sing", 20, "g"), ("Talk", 60, "a"), ("Few words", 95, "r")], 60, show=False), H("effort *levels*", 460, 150, at=1.0))),
    S("✅", "Use it to make sure your brisk walk is actually brisk.",
      B(0, 1, CHK(["Sing = light", "Talk = moderate", "Few words = vigorous"], 80, step=1.0))),
))

# 3
T.append(topic(
    "progressive-overload", "The one rule that makes you stronger",
    ("📈", "The rule behind", "getting stronger", "g", "<u>Progressive overload</u>", ["a bit more", "over time", "recover"]),
    "Doing the same workout forever stops working. Your body adapts. 📈\n\nProgressive overload means gradually increasing the challenge over time — a little more weight, a few more reps, an extra set, slower controlled reps, or a harder variation. Small increases, with good form and enough recovery, signal your muscles to keep adapting. Too much too fast raises injury risk.",
    "#strengthtraining #gym #workout #progressiveoverload #fitness",
    S("📈", "You've done the same workout for months, and stopped seeing progress. Your body adapted.",
      B(0, 1, EMO("📈", 60, 220), H("progress *stalled*?", 400, 150, at=.6))),
    S("⬆️", "Progressive overload means gradually increasing the challenge, over time.",
      B(0, 1, TOKS(["week 1", "week 2", "week 3", "week 4"], 60, step=.4), H("a little *more*", 380, 160, at=1.8))),
    S("🏋️", "A bit more weight. A few more reps. An extra set. Or a harder variation.",
      B(0, 1, TILES([("🏋️", "more weight"), ("🔁", "more reps"), ("🧗", "harder version")], 60, step=.4), H("*ways* to progress", 440, 150, at=1.4))),
    S("😴", "Small increases, with good form and recovery, keep your muscles adapting.",
      B(0, 1, VS(("small steps", "*progress*", "", "g"), ("too much, fast", "^injury risk^", "", "a"), 60, size=125))),
    S("✅", "Track your workouts, so you know what to beat next time.",
      B(0, 1, CHK(["Increase gradually", "Keep good form", "Track & recover"], 80, step=1.0))),
))

# 4
T.append(topic(
    "spot-reduction-myth", "You can't burn belly fat with crunches alone",
    ("🔥", "Crunches burn", "belly fat?", "a", "The <u>spot reduction</u> myth", ["fat loss is whole-body", "core still useful", "overall habits"]),
    "Doing hundreds of crunches won't specifically burn belly fat. 🔥\n\nResearch generally shows you can't choose where your body loses fat from — \"spot reduction\" doesn't work well. Fat loss tends to happen across the whole body, influenced by overall activity, food habits, sleep and genetics. Core exercises still matter — for strength, posture and stability — just not as a targeted fat burner.",
    "#fitnessmyths #absworkout #fatloss #fitness #health",
    S("🔥", "Doing a hundred crunches a day to burn belly fat? That's not how it works.",
      B(0, 1, H("crunches = belly fat loss?", 60, 100), STAMP("myth", 700, 260, at=1.0))),
    S("🔬", "Research generally shows you can't choose where your body loses fat from.",
      B(0, 1, EMO("🔬", 40, 200), H("no *spot* reduction", 330, 140, at=.4))),
    S("🧍", "Fat loss tends to happen across the whole body. Shaped by activity, food habits, sleep, and genetics.",
      B(0, 1, TILES([("🏃", "activity"), ("🍽️", "food habits"), ("😴", "sleep")], 60, step=.4), H("*whole-body* change", 440, 140, at=1.4))),
    S("💪", "Core exercises still matter. For strength, posture, and stability.",
      B(0, 1, VS(("crunches for", "^fat loss^", "", "a"), ("core work for", "*strength*", "& posture", "g"), 60, size=130))),
    S("✅", "Just not as a targeted fat burner.",
      B(0, 1, CHK(["No spot reduction", "Whole-body habits", "Core for strength"], 80, step=1.0))),
))

# 5
T.append(topic(
    "sweat-does-not-mean-fat-loss", "More sweat doesn't mean a better workout",
    ("💦", "More sweat =", "more fat burned?", "a", "The <u>sweat</u> myth", ["cooling system", "water weight", "hydrate"]),
    "Sweating a lot doesn't mean you're burning more fat. 💦\n\nSweat is your body's cooling system — how much you sweat depends on heat, humidity, genetics and fitness level. Any weight drop right after a sweaty session is mostly water, which comes back when you drink. Wearing sweat suits or plastic wraps just increases dehydration and overheating risk. Judge a workout by effort and consistency, not sweat.",
    "#fitnessmyths #sweat #workout #hydration #fitness",
    S("💦", "Drenched in sweat after a workout? That doesn't mean you burned more fat.",
      B(0, 1, EMO("💦", 60, 220), H("sweat ≠ *fat loss*", 400, 150, at=.6))),
    S("🌡️", "Sweat is your body's cooling system. It depends on heat, humidity, genetics, and fitness.",
      B(0, 1, TILES([("🌡️", "heat"), ("💧", "humidity"), ("🧬", "genetics")], 60, step=.4), H("why you *sweat*", 440, 150, at=1.4))),
    S("⚖️", "The weight drop right after a sweaty session is mostly water. It comes back when you drink.",
      B(0, 1, VS(("after workout", "*−1 kg*", "", "g"), ("after drinking", "^back^", "it was water", "a"), 60, size=150))),
    S("🚫", "Sweat suits and plastic wraps just raise dehydration and overheating risk.",
      B(0, 1, EMO("🚫", 40, 200), H("*skip* sweat suits", 330, 150, at=.4))),
    S("✅", "Judge a workout by effort and consistency. Not sweat.",
      B(0, 1, CHK(["Sweat = cooling", "Water weight returns", "Stay hydrated"], 80, step=1.0))),
))

# 6
T.append(topic(
    "dynamic-warm-up", "Why you should warm up before exercise",
    ("🔥", "Skip the", "warm-up?", "g", "The <u>warm-up</u>", ["raise heart rate", "dynamic moves", "5–10 min"]),
    "A good warm-up prepares your body for exercise. 🔥\n\nSpend about 5–10 minutes gradually raising your heart rate and moving your joints through the ranges you'll use: light jogging or marching, arm circles, leg swings, bodyweight squats, lunges. These are dynamic (moving) stretches. Save long, held static stretches for after your workout or a separate session.",
    "#warmup #workout #fitness #injuryprevention #gym",
    S("🔥", "Jumping straight into heavy exercise? A few minutes of warm up prepares your body.",
      B(0, 1, EMO("🔥", 60, 220), H("warm *up* first", 400, 160, at=.6))),
    S("❤️", "Spend about five to ten minutes gradually raising your heart rate. Light jogging, or marching in place.",
      B(0, 1, NUM(0, 10, 60, " min", label="a simple warm-up", size=240, dur=1.0))),
    S("🔄", "Move your joints through the ranges you'll use. Arm circles, leg swings, bodyweight squats.",
      B(0, 1, TILES([("🔄", "arm circles"), ("🦵", "leg swings"), ("🏋️", "light squats")], 60, step=.4), H("*dynamic* moves", 440, 150, at=1.4))),
    S("🧘", "These are dynamic stretches. Save long, held stretches for after your workout.",
      B(0, 1, VS(("before", "*dynamic*", "moving", "g"), ("after", "*static*", "held", "g"), 60, size=150))),
    S("✅", "A warm body moves better.",
      B(0, 1, CHK(["5–10 minutes", "Raise heart rate", "Dynamic moves"], 80, step=1.0))),
))

# 7
T.append(topic(
    "doms-muscle-soreness", "Why you're sore 2 days after a workout",
    ("😣", "Sore 2 days", "after the gym?", "g", "<u>DOMS</u> explained", ["new exercise", "peaks 24–72 h", "keeps moving"]),
    "Sore muscles a day or two after a workout? That's DOMS — delayed onset muscle soreness. 😣\n\nIt's common after new exercises, more intensity, or movements where muscles lengthen under load (like walking downhill or lowering weights). It usually peaks around 24–72 hours and fades on its own. Gentle movement often helps. Soreness isn't required for progress. Sharp pain, swelling or very dark urine are not normal — see a doctor.",
    "#doms #musclesoreness #gym #recovery #fitness",
    S("😣", "You feel fine after the gym. Then two days later, you can barely climb stairs. That's DOMS.",
      B(0, 1, EMO("😣", 60, 220), H("sore *later*", 400, 170, at=.6))),
    S("🏋️", "D O M S means delayed onset muscle soreness. Common after new exercises, or more intensity.",
      B(0, 1, H("*DOMS*", 60, 240), LAB("delayed onset muscle soreness", 340, at=.6))),
    S("⏱️", "It usually peaks around one to three days later, and fades on its own.",
      B(0, 1, BARS([("Day 1", 50, "a"), ("Day 2", 90, "a"), ("Day 4", 30, "g")], 60, show=False), H("peaks, then *fades*", 440, 140, at=1.0))),
    S("🚶", "Gentle movement often helps. And soreness isn't required for progress.",
      B(0, 1, VS(("myth", "^no pain, no gain^", "", "a"), ("reality", "*progress ≠ pain*", "", "g"), 60, size=115))),
    S("⚠️", "But sharp pain, swelling, or very dark urine aren't normal. See a doctor.",
      B(0, 1, CHK(["Normal after new workouts", "Fades in a few days", "Sharp pain? See a doctor"], 80, step=1.0))),
))

# 8
T.append(topic(
    "rest-days-build-muscle", "Your muscles grow on rest days",
    ("😴", "Muscles grow", "while you rest", "g", "Why <u>rest days</u> matter", ["stress", "repair", "adapt"]),
    "Training creates the stimulus. Recovery is when your body adapts. 😴\n\nExercise stresses muscles; during rest, your body repairs and strengthens them. Without enough recovery, performance can drop and injury risk rises. Many people train the same muscle group hard 2–3 times a week with rest in between. Rest days can still include light activity like walking. And sleep is a big part of recovery.",
    "#restday #recovery #musclegrowth #gym #fitness",
    S("😴", "Training every single day, harder and harder? Your muscles actually grow when you rest.",
      B(0, 1, EMO("😴", 60, 220), H("rest *builds* you", 400, 150, at=.6))),
    S("🏋️", "Exercise stresses your muscles. During rest, your body repairs, and strengthens them.",
      B(0, 1, FLOW([("🏋️", "stress"), ("🛠️", "repair"), ("💪", "stronger")], 60, step=.6), H("the *cycle*", 520, 170, at=2.0))),
    S("⚠️", "Without enough recovery, performance can drop, and injury risk rises.",
      B(0, 1, VS(("with rest", "*adapt*", "", "g"), ("no rest", "^burn out^", "", "a"), 60, size=150))),
    S("🚶", "Rest days can still include light activity, like walking, or gentle stretching.",
      B(0, 1, TILES([("🚶", "walking"), ("🧘", "stretching"), ("🚴", "easy cycling")], 60, step=.4), H("*active* rest", 440, 160, at=1.4))),
    S("✅", "And sleep is a huge part of recovery.",
      B(0, 1, CHK(["Rest = growth", "Light activity is fine", "Prioritise sleep"], 80, step=1.0))),
))

# 9
T.append(topic(
    "sleep-and-fitness", "Why sleep matters as much as your workout",
    ("🌙", "Sleep: the", "free supplement", "g", "<u>Sleep</u> & fitness", ["recovery", "energy", "7+ hours"]),
    "Sleep might be the most underrated part of fitness. 🌙\n\nDuring sleep, your body does important repair and recovery work. Poor sleep can reduce energy, motivation and performance, and affect appetite. Health organisations generally recommend that adults get 7 or more hours per night. A consistent sleep schedule, a dark, cool room and less screen time before bed can help.",
    "#sleep #recovery #fitness #health #wellness",
    S("🌙", "You train hard, but sleep five hours a night. You're leaving progress on the table.",
      B(0, 1, EMO("🌙", 60, 220), H("sleep *matters*", 400, 160, at=.6))),
    S("🛠️", "During sleep, your body does important repair and recovery work.",
      B(0, 1, EMO("🛠️", 40, 200), H("*repair* time", 330, 160, at=.4))),
    S("📉", "Poor sleep can lower energy, motivation, and performance. And affect appetite.",
      B(0, 1, TILES([("🔋", "less energy"), ("😑", "less motivation"), ("🍩", "appetite")], 60, step=.4), H("short sleep *costs*", 440, 140, at=1.4))),
    S("⏰", "Health organisations generally recommend adults get seven or more hours a night.",
      B(0, 1, H("*7+ hours*", 60, 220), LAB("for most adults", 340, at=.6))),
    S("✅", "Keep a consistent schedule, a dark, cool room, and less screen time before bed.",
      B(0, 1, CHK(["7+ hours", "Same schedule", "Screens off earlier"], 80, step=1.0))),
))

# 10
T.append(topic(
    "break-up-sitting", "Sitting all day? Move every 30–60 minutes",
    ("🪑", "Sitting all day?", "Do this", "g", "Break up <u>sitting time</u>", ["stand up", "walk", "set reminders"]),
    "Long hours of sitting are linked to health risks — even for people who exercise. 🪑\n\nThe WHO advises adults to limit sedentary time and replace it with any activity. A simple habit: every 30–60 minutes, stand up, stretch, refill water or walk for a couple of minutes. Take calls standing, use stairs, and set a reminder if you forget. Small breaks add up over a day.",
    "#deskjob #workfromhome #health #fitness #posture",
    S("🪑", "Gym for an hour, then sitting for ten. Long sitting has its own health risks.",
      B(0, 1, VS(("gym", "*1 hour*", "", "g"), ("sitting", "^10 hours^", "", "a"), 60, size=150))),
    S("🏛️", "The WHO advises limiting sedentary time, and replacing it with any activity.",
      B(0, 1, EMO("🏛️", 40, 200), H("sit *less*", 330, 170, at=.4))),
    S("⏰", "Every thirty to sixty minutes, stand up. Stretch, refill water, or walk for a couple of minutes.",
      B(0, 1, FLOW([("🪑", "sit"), ("⏰", "30–60 min"), ("🚶", "move 2 min")], 60, step=.6), H("a simple *loop*", 520, 160, at=2.0))),
    S("📞", "Take calls standing. Use the stairs. Walk to a colleague, instead of messaging.",
      B(0, 1, TILES([("📞", "standing calls"), ("🪜", "stairs"), ("🚶", "walk over")], 60, step=.4), H("sneak in *movement*", 440, 140, at=1.4))),
    S("✅", "Set a reminder if you forget. Small breaks add up.",
      B(0, 1, CHK(["Stand every 30–60 min", "Move 2 minutes", "Set reminders"], 80, step=1.0))),
))

# 11
T.append(topic(
    "push-up-progression", "Can't do a push-up yet? Start here",
    ("💪", "Can't do", "a push-up?", "g", "<u>Push-up</u> progression", ["wall", "incline", "knees → full"]),
    "Can't do a full push-up yet? Build up to it step by step. 💪\n\nStart with wall push-ups. Move to incline push-ups (hands on a table or bench). Then knee push-ups, and finally full push-ups. Keep a straight line from head to heels (or knees), lower with control, and stop a rep or two before your form breaks. Add reps or lower the incline as you get stronger.",
    "#pushups #homeworkout #beginner #calisthenics #fitness",
    S("💪", "Can't do a single push up yet? No problem. There's a ladder to climb.",
      B(0, 1, EMO("💪", 60, 220), H("a *ladder* to climb", 400, 140, at=.6))),
    S("🧱", "Start with wall push ups. Then incline push ups, with hands on a table or bench.",
      B(0, 1, FLOW([("🧱", "wall"), ("🪑", "incline"), ("🦵", "knees")], 60, step=.6), H("step by *step*", 520, 160, at=2.0))),
    S("⬇️", "Then knee push ups. And finally, full push ups.",
      B(0, 1, TOKS(["wall", "incline", "knees", "full ✓"], 60, step=.4), H("the *progression*", 380, 150, at=1.8))),
    S("📏", "Keep a straight line from head to heels. Lower with control.",
      B(0, 1, VS(("good form", "*straight line*", "", "g"), ("bad form", "^sagging hips^", "", "a"), 60, size=125))),
    S("✅", "Stop a rep or two before your form breaks. Add reps, or lower the incline, as you get stronger.",
      B(0, 1, CHK(["Start where you can", "Straight body line", "Progress gradually"], 80, step=1.0))),
))

# 12
T.append(topic(
    "squat-form-basics", "Squat basics: 4 cues for better form",
    ("🦵", "Squat better", "in 4 cues", "g", "<u>Squat</u> form basics", ["feet", "hips back", "knees track"]),
    "The squat is one of the most useful movements — sitting down and standing up is a squat. 🦵\n\nFour simple cues: feet about shoulder-width apart, toes slightly out. Push your hips back and down, like sitting on a chair. Let your knees track in line with your toes. Keep your chest up and heels on the floor. Go only as low as you can with control. Start with bodyweight before adding load.",
    "#squats #legday #homeworkout #form #fitness",
    S("🦵", "Every time you sit down and stand up, you're doing a squat. Here's how to do it well.",
      B(0, 1, EMO("🦵", 60, 220), H("*4* simple cues", 400, 160, at=.6))),
    S("👣", "One. Feet about shoulder width apart, toes slightly out.",
      B(0, 1, H("1. *Feet* set", 60, 180), LAB("shoulder-width, toes slightly out", 300, at=.6))),
    S("🪑", "Two. Push your hips back and down, like sitting on a chair.",
      B(0, 1, H("2. *Hips back*", 60, 180), LAB("like sitting on a chair", 300, at=.6))),
    S("🎯", "Three. Knees track in line with your toes. Four. Chest up, heels down.",
      B(0, 1, VS(("3. knees", "*over toes*", "not caving in", "g"), ("4. chest", "*up*", "heels down", "g"), 60, size=130))),
    S("✅", "Go only as low as you can, with control. Master bodyweight before adding load.",
      B(0, 1, CHK(["Feet set", "Hips back", "Knees track toes", "Chest up, heels down"], 80, step=.8))),
))

# 13
T.append(topic(
    "neat-everyday-movement", "The calories you burn without exercising",
    ("🚶", "Burn energy", "without a gym", "g", "<u>NEAT</u> explained", ["daily movement", "adds up", "easy wins"]),
    "Not all movement happens in the gym. 🚶\n\nNEAT — non-exercise activity thermogenesis — is the energy you use in everyday movement: walking around, taking stairs, cleaning, cooking, standing, even fidgeting. It can vary a lot between people and adds up over a day. Easy wins: walk during calls, take stairs, park further away, get off the bus a stop early, do household chores.",
    "#neat #walking #health #dailyhabits #fitness",
    S("🚶", "Your workout is one hour. What you do in the other twenty three hours matters too.",
      B(0, 1, VS(("workout", "*1 hour*", "", "g"), ("the rest", "*23 hours*", "", "g"), 60, size=150))),
    S("🔤", "Scientists call everyday movement NEAT. Non exercise activity thermogenesis.",
      B(0, 1, H("*NEAT*", 60, 240), LAB("non-exercise activity", 340, at=.6))),
    S("🧹", "Walking around, taking stairs, cleaning, cooking, standing. Even fidgeting.",
      B(0, 1, TILES([("🪜", "stairs"), ("🧹", "chores"), ("🧍", "standing")], 60, step=.4), H("it all *counts*", 440, 160, at=1.4))),
    S("📈", "It varies a lot between people, and adds up over a day.",
      B(0, 1, EMO("📈", 40, 200), H("it *adds up*", 330, 170, at=.4))),
    S("✅", "Walk during calls, take the stairs, and get off the bus a stop early.",
      B(0, 1, CHK(["Walk during calls", "Take the stairs", "Do the chores"], 80, step=1.0))),
))

# 14
T.append(topic(
    "plank-form-basics", "You might be doing planks wrong",
    ("🧱", "Plank form", "check", "g", "<u>Plank</u> basics", ["straight line", "brace", "quality > time"]),
    "Holding a plank for 3 minutes with sagging hips isn't helping much. 🧱\n\nGood form: elbows under shoulders, body in a straight line from head to heels, squeeze your glutes, brace your stomach as if about to be poked, and keep breathing. Don't let hips sag or pike up. Hold for as long as you keep good form — 20–30 seconds done well beats minutes done badly. Build up gradually.",
    "#plank #coreworkout #abs #homeworkout #fitness",
    S("🧱", "Holding a plank for three minutes with your hips sagging? Quality beats time.",
      B(0, 1, EMO("🧱", 60, 220), H("quality > *time*", 400, 160, at=.6))),
    S("💪", "Elbows under shoulders. Body in a straight line, from head to heels.",
      B(0, 1, H("a *straight line*", 60, 170), LAB("head to heels", 300, at=.6))),
    S("🍑", "Squeeze your glutes, brace your stomach, and keep breathing.",
      B(0, 1, TILES([("🍑", "squeeze glutes"), ("🧱", "brace core"), ("🌬️", "keep breathing")], 60, step=.4), H("*active* plank", 440, 160, at=1.4))),
    S("⚠️", "Don't let your hips sag, or pike up into the air.",
      B(0, 1, VS(("sagging", "~hips down~", "", "r"), ("piking", "^hips up^", "", "a"), 60, size=140))),
    S("✅", "Twenty to thirty seconds done well beats minutes done badly. Build up gradually.",
      B(0, 1, CHK(["Straight line", "Brace & breathe", "Stop when form breaks"], 80, step=1.0))),
))

# 15
T.append(topic(
    "consistency-beats-intensity", "Why consistency beats intense workouts",
    ("📅", "Consistency", "beats intensity", "g", "The <u>consistency</u> rule", ["sustainable", "habits", "long game"]),
    "An extreme workout plan you quit after two weeks does less than a moderate one you keep for a year. 📅\n\nResults come from what you do repeatedly over months. Pick an activity you actually enjoy, start at a level that feels manageable, and schedule it like an appointment. Missing a day is normal — just don't miss two in a row if you can help it. Small wins build the habit.",
    "#consistency #fitnessmotivation #habits #workout #fitness",
    S("📅", "A brutal workout plan you quit in two weeks does less than a simple one you keep for a year.",
      B(0, 1, VS(("2 weeks", "^extreme^", "then quit", "a"), ("12 months", "*moderate*", "kept going", "g"), 60, size=115))),
    S("🎯", "Results come from what you do repeatedly, over months.",
      B(0, 1, DOTS(12, 5, 60, at=.2), H("*repeated* effort", 420, 150, at=1.0))),
    S("😊", "Pick an activity you actually enjoy. Walking, dance, sport, cycling, or the gym.",
      B(0, 1, TILES([("💃", "dance"), ("🏸", "sport"), ("🚴", "cycling")], 60, step=.4), H("enjoy *it*", 440, 170, at=1.4))),
    S("🗓️", "Start at a level that feels manageable, and schedule it like an appointment.",
      B(0, 1, EMO("🗓️", 40, 200), H("*schedule* it", 330, 160, at=.4))),
    S("✅", "Missing a day is normal. Just try not to miss two in a row.",
      B(0, 1, CHK(["Enjoyable", "Manageable", "Don't miss twice"], 80, step=1.0))),
))

# 16
T.append(topic(
    "walking-benefits", "Why walking is underrated exercise",
    ("🚶", "The most", "underrated exercise", "g", "The power of <u>walking</u>", ["free", "joint-friendly", "brisk pace"]),
    "Walking is free, needs no equipment and is gentle on joints — and it counts as exercise. 🚶\n\nBrisk walking (where you can talk but not sing) is moderate-intensity activity. Regular walking is linked to better heart health, mood and fitness. Build up gradually, add hills or stairs for more challenge, and walk after meals or during calls. Comfortable shoes help.",
    "#walking #health #fitness #dailywalk #wellness",
    S("🚶", "No gym, no equipment, no fees. Walking is one of the most underrated exercises.",
      B(0, 1, EMO("🚶", 60, 220), H("simply *walk*", 400, 160, at=.6))),
    S("💬", "Brisk walking, where you can talk but not sing, counts as moderate intensity activity.",
      B(0, 1, H("*brisk* = moderate", 60, 160), LAB("talk, but not sing", 300, at=.6))),
    S("❤️", "Regular walking is linked to better heart health, mood, and fitness.",
      B(0, 1, TILES([("❤️", "heart health"), ("😊", "mood"), ("🫁", "fitness")], 60, step=.4), H("real *benefits*", 440, 150, at=1.4))),
    S("⛰️", "Want more challenge? Add hills, stairs, or a faster pace.",
      B(0, 1, VS(("easy walk", "*flat*", "", "g"), ("harder", "*hills & stairs*", "", "g"), 60, size=130))),
    S("✅", "Walk after meals, or during calls. And wear comfortable shoes.",
      B(0, 1, CHK(["Brisk pace", "Build up gradually", "Walk after meals"], 80, step=1.0))),
))

# 17
T.append(topic(
    "static-vs-dynamic-stretching", "When to do which kind of stretching",
    ("🧘", "Stretch before", "or after?", "g", "<u>Static</u> vs <u>dynamic</u>", ["before: moving", "after: holding", "no bouncing"]),
    "There are two main types of stretching, and timing matters. 🧘\n\nDynamic stretching uses controlled movement (leg swings, arm circles, walking lunges) and suits warm-ups. Static stretching means holding a stretch, typically around 15–30 seconds, and suits cool-downs or separate flexibility sessions. Stretch to mild tension, not pain, and avoid bouncing.",
    "#stretching #flexibility #mobility #warmup #fitness",
    S("🧘", "Should you stretch before exercise, or after? It depends on the type.",
      B(0, 1, EMO("🧘", 60, 220), H("which *type*?", 400, 160, at=.6))),
    S("🔄", "Dynamic stretching uses controlled movement. Leg swings, arm circles, walking lunges.",
      B(0, 1, TILES([("🦵", "leg swings"), ("🔄", "arm circles"), ("🚶", "walking lunges")], 60, step=.4), H("*dynamic*", 440, 180, at=1.4))),
    S("⏸️", "Static stretching means holding a position. Typically around fifteen to thirty seconds.",
      B(0, 1, NUM(0, 30, 60, " s", label="a typical static hold", size=240, dur=1.0))),
    S("⏱️", "Dynamic suits warm ups. Static suits cool downs, or separate flexibility sessions.",
      B(0, 1, VS(("before workout", "*dynamic*", "", "g"), ("after workout", "*static*", "", "g"), 60, size=150))),
    S("✅", "Stretch to mild tension, not pain. And avoid bouncing.",
      B(0, 1, CHK(["Dynamic before", "Static after", "Mild tension, no pain"], 80, step=1.0))),
))

# 18
T.append(topic(
    "home-workout-no-equipment", "A full-body home workout with zero equipment",
    ("🏠", "Full workout,", "zero equipment", "g", "A <u>no-equipment</u> circuit", ["squats", "push-ups", "plank"]),
    "No gym? No problem. Your bodyweight is enough to start. 🏠\n\nA simple full-body circuit: squats, push-ups (or an easier version), lunges, glute bridges and a plank. Do each for about 30–40 seconds with a short rest, then repeat 2–3 rounds. Warm up first and scale every exercise to your level. Do it 2–3 times a week and progress as it gets easier.",
    "#homeworkout #noequipment #bodyweight #beginner #fitness",
    S("🏠", "No gym, no dumbbells. Your bodyweight is enough to get a solid full body workout.",
      B(0, 1, EMO("🏠", 60, 220), H("*zero* equipment", 400, 150, at=.6))),
    S("🦵", "A simple circuit. Squats, push ups, lunges, glute bridges, and a plank.",
      B(0, 1, TOKS(["squats", "push-ups", "lunges", "glute bridges", "plank"], 60, step=.35), H("the *circuit*", 380, 160, at=2.2))),
    S("⏱️", "Do each for about thirty to forty seconds, with a short rest. Repeat two or three rounds.",
      B(0, 1, VS(("work", "*30–40 s*", "each move", "g"), ("rounds", "*2–3*", "", "g"), 60, size=150))),
    S("📉", "Scale every move to your level. Knee push ups, shorter holds, fewer reps.",
      B(0, 1, EMO("📉", 40, 200), H("*scale* it", 330, 170, at=.4))),
    S("✅", "Warm up first. Do it two or three times a week, and progress as it gets easier.",
      B(0, 1, CHK(["Warm up", "2–3 rounds", "2–3× a week"], 80, step=1.0))),
))

# 19
T.append(topic(
    "hydration-during-exercise", "How to stay hydrated during workouts",
    ("💧", "Water before, during,", "and after", "g", "Workout <u>hydration</u>", ["thirst", "heat", "long sessions"]),
    "Staying hydrated helps you perform and feel better, especially in Indian summers. 💧\n\nDrink water through the day, sip during exercise, and rehydrate after. Needs vary with heat, humidity, sweat rate and workout length. Pale yellow urine is a rough sign you're well hydrated. For long or very sweaty sessions (over about an hour), drinks with electrolytes can help. Signs like dizziness, confusion or stopping sweating in heat need urgent attention.",
    "#hydration #summer #workout #health #fitness",
    S("💧", "Working out in Indian summer heat? Hydration matters more than you think.",
      B(0, 1, EMO("💧", 60, 220), H("stay *hydrated*", 400, 160, at=.6))),
    S("🥤", "Drink water through the day. Sip during exercise. And rehydrate after.",
      B(0, 1, FLOW([("🥤", "before"), ("💧", "during"), ("🚰", "after")], 60, step=.6), H("*all* day", 520, 180, at=2.0))),
    S("🌡️", "Needs vary with heat, humidity, how much you sweat, and how long you train.",
      B(0, 1, TILES([("🌡️", "heat"), ("💦", "sweat rate"), ("⏱️", "duration")], 60, step=.4), H("needs *vary*", 440, 160, at=1.4))),
    S("🟡", "Pale yellow urine is a rough sign you're well hydrated. For long, sweaty sessions, electrolytes can help.",
      B(0, 1, VS(("pale yellow", "*hydrated*", "", "g"), ("dark", "^drink more^", "", "a"), 60, size=140))),
    S("⚠️", "Dizziness, confusion, or no longer sweating in heat need urgent attention.",
      B(0, 1, CHK(["Sip regularly", "Electrolytes for long sessions", "Know heat warning signs"], 80, step=1.0))),
))

# 20
T.append(topic(
    "strength-training-for-everyone", "Why strength training isn't just for bodybuilders",
    ("🏋️", "Strength training", "is for everyone", "g", "Why <u>strength</u> matters", ["bones", "daily tasks", "ageing well"]),
    "Strength training isn't only about big muscles. 🏋️\n\nIt helps maintain muscle and bone strength as you age, supports balance, makes daily tasks like carrying groceries and climbing stairs easier, and is part of the WHO's recommendations for adults (2+ days a week). It can be bodyweight exercises, resistance bands or weights. Women don't \"bulk up\" accidentally — building large muscles takes years of targeted training.",
    "#strengthtraining #womenwholift #healthyageing #gym #fitness",
    S("🏋️", "Think strength training is only for bodybuilders? It's for almost everyone.",
      B(0, 1, EMO("🏋️", 60, 220), H("for *everyone*", 400, 160, at=.6))),
    S("🦴", "It helps maintain muscle and bone strength as you age, and supports balance.",
      B(0, 1, TILES([("💪", "muscle"), ("🦴", "bones"), ("⚖️", "balance")], 60, step=.4), H("*ageing* well", 440, 160, at=1.4))),
    S("🛍️", "It makes daily life easier. Carrying groceries, climbing stairs, lifting kids.",
      B(0, 1, EMO("🛍️", 40, 200), H("*everyday* strength", 330, 140, at=.4))),
    S("🎗️", "It can be bodyweight, resistance bands, or weights.",
      B(0, 1, VS(("myth", "^women bulk up^", "", "a"), ("reality", "*takes years*", "of targeted training", "g"), 60, size=120))),
    S("✅", "The WHO recommends muscle strengthening on two or more days a week.",
      B(0, 1, CHK(["Bones & balance", "Easier daily life", "2+ days a week"], 80, step=1.0))),
))

# 21
T.append(topic(
    "start-small-fitness-habit", "Start with 10 minutes a day",
    ("⏱️", "Just 10", "minutes a day", "g", "The <u>start small</u> rule", ["easy start", "habit first", "build up"]),
    "Waiting for the perfect time to start a big fitness plan? Start with 10 minutes. ⏱️\n\nA 10-minute walk, a short bodyweight routine or some stretching is easier to start — and once it's a habit, you can build up. The WHO notes that some physical activity is better than none, and more is better. Tie it to a fixed time, like after your morning tea or before dinner.",
    "#fitnessmotivation #habits #beginner #health #fitness",
    S("⏱️", "Waiting for the perfect time to start a big fitness plan? Start with just ten minutes.",
      B(0, 1, NUM(0, 10, 60, " min", label="a day, to start", size=260, dur=1.0))),
    S("🚶", "A ten minute walk. A short bodyweight routine. Or some stretching.",
      B(0, 1, TILES([("🚶", "walk"), ("🏋️", "bodyweight"), ("🧘", "stretch")], 60, step=.4), H("pick *one*", 440, 170, at=1.4))),
    S("🔗", "Tie it to a fixed time. After your morning tea, or before dinner.",
      B(0, 1, FLOW([("☕", "morning tea"), ("➡️", "then"), ("🚶", "10-min walk")], 60, step=.6), H("a fixed *trigger*", 520, 150, at=2.0))),
    S("📈", "Once it's a habit, build up. Fifteen minutes, then twenty, then more.",
      B(0, 1, BARS([("Week 1", 30, "g"), ("Week 4", 60, "g"), ("Week 8", 100, "g")], 60, show=False), H("*build* up", 440, 170, at=1.0))),
    S("✅", "Some activity is better than none. And more is better.",
      B(0, 1, CHK(["Start with 10 min", "Same time daily", "Build up slowly"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
