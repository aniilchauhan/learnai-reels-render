"""Learn AI Daily — Skincare Science: 21 hand-written reels, paper-mint theme.

Evidence-based basics in line with mainstream dermatology advice. General education, not medical advice.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="paper-mint", header="LEARN AI DAILY · SKINCARE SCIENCE", end_tag="SKINCARE, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one skincare fact every day.")
CTA_TAGS = "#learnai #skincare #skincaretips"
NOTE = "\n\nGeneral information, not medical advice. For persistent skin problems, see a dermatologist."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "sunscreen-every-day", "Why sunscreen matters even on cloudy days",
    ("☀️", "Sunscreen", "every day?", "g", "Daily <u>sunscreen</u>", ["UV through clouds", "SPF 30+", "reapply"]),
    "UV rays reach your skin even on cloudy days and through some windows. ☀️\n\nDermatology groups generally recommend a broad-spectrum sunscreen of SPF 30 or higher on exposed skin, applied generously and reapplied about every 2 hours outdoors — and after swimming or sweating. UV exposure contributes to sunburn, skin ageing, dark spots and skin cancer risk. Add shade, hats and sunglasses when the sun is strong.",
    "#sunscreen #spf #skincareroutine #summer #skincare",
    S("☀️", "Skipping sunscreen because it's cloudy? UV rays still reach your skin.",
      B(0, 1, EMO("☁️", 60, 220), H("UV through *clouds*", 400, 150, at=.6))),
    S("🧴", "Dermatology groups generally recommend broad spectrum sunscreen, SPF thirty or higher.",
      B(0, 1, H("*SPF 30+*", 60, 240), LAB("broad-spectrum", 340, at=.6))),
    S("⏰", "Apply generously, and reapply about every two hours outdoors. And after sweating or swimming.",
      B(0, 1, FLOW([("🧴", "apply"), ("⏰", "~2 hours"), ("🔁", "reapply")], 60, step=.6), H("*reapply* outdoors", 520, 140, at=2.0))),
    S("🛡️", "UV contributes to sunburn, skin ageing, dark spots, and skin cancer risk.",
      B(0, 1, TILES([("🔥", "sunburn"), ("⏳", "ageing"), ("🟤", "dark spots")], 60, step=.4), H("why it *matters*", 440, 150, at=1.4))),
    S("✅", "Add shade, hats, and sunglasses when the sun is strong.",
      B(0, 1, CHK(["SPF 30+, broad-spectrum", "Reapply ~2 hours", "Shade & hat too"], 80, step=1.0))),
))

# 2
T.append(topic(
    "how-much-sunscreen-to-use", "You're probably using too little sunscreen",
    ("🧴", "Using enough", "sunscreen?", "a", "How <u>much</u> sunscreen", ["2-finger rule", "SPF tested thick", "don't skimp"]),
    "SPF ratings are tested with a fairly thick layer — most people apply much less, getting less protection. 🧴\n\nA popular guide for the face and neck is the \"two-finger\" rule: squeeze sunscreen along the length of your index and middle fingers. For the body, dermatologists often suggest about a shot-glass amount for an adult. Don't forget ears, neck and the back of your hands.",
    "#sunscreen #spf #skincaretips #dermatology #skincare",
    S("🧴", "You're wearing sunscreen. But you might be using far too little.",
      B(0, 1, EMO("🧴", 60, 220), H("too *little*?", 400, 160, at=.6))),
    S("🔬", "SPF is tested with a fairly thick layer. Most people apply much less, so they get less protection.",
      B(0, 1, VS(("tested amount", "*thick layer*", "", "g"), ("typical use", "^thin smear^", "", "a"), 60, size=125))),
    S("✌️", "A popular guide for face and neck: the two finger rule. Squeeze it along two fingers.",
      B(0, 1, H("*two-finger* rule", 60, 180), LAB("face & neck", 300, at=.6))),
    S("🥃", "For the body, dermatologists often suggest about a shot glass amount, for an adult.",
      B(0, 1, EMO("🥃", 40, 200), H("a *shot glass* for body", 330, 130, at=.4))),
    S("✅", "Don't forget ears, neck, and the back of your hands.",
      B(0, 1, CHK(["Two-finger rule", "Shot glass for body", "Ears, neck, hands"], 80, step=1.0))),
))

# 3
T.append(topic(
    "patch-test-new-products", "Always patch test a new skincare product",
    ("🩹", "New product?", "Patch test first", "g", "How to <u>patch test</u>", ["small area", "24–48 h", "watch for reaction"]),
    "Trying a new skincare product? Test it on a small area first. 🩹\n\nApply a small amount to a discreet spot, like behind the ear or on the inner arm, once or twice a day for a few days (product instructions may differ). If you notice redness, itching, burning or swelling, stop using it. A patch test lowers the risk of a reaction on your whole face — especially with strong actives or if you have sensitive skin.",
    "#patchtest #sensitiveskin #skincaretips #newproduct #skincare",
    S("🩹", "Before putting a new product all over your face, test it on a small patch first.",
      B(0, 1, EMO("🩹", 60, 220), H("test it *first*", 400, 160, at=.6))),
    S("👂", "Apply a little behind the ear, or on the inner arm.",
      B(0, 1, TILES([("👂", "behind ear"), ("💪", "inner arm"), ("🫲", "small spot")], 60, step=.4), H("a *hidden* spot", 440, 150, at=1.4))),
    S("📅", "Use it there for a few days. Product instructions may differ.",
      B(0, 1, TOKS(["day 1", "day 2", "day 3"], 60, step=.5), H("*watch* the spot", 380, 150, at=1.6))),
    S("🚫", "If you notice redness, itching, burning, or swelling, stop using it.",
      B(0, 1, VS(("no reaction", "*go ahead*", "", "g"), ("red / itchy", "~stop~", "", "r"), 60, size=140))),
    S("✅", "Especially important with strong actives, or sensitive skin.",
      B(0, 1, CHK(["Small hidden area", "Wait a few days", "Stop if it reacts"], 80, step=1.0))),
))

# 4
T.append(topic(
    "skincare-routine-order", "The right order for your skincare products",
    ("🧴", "Which product", "goes first?", "g", "Skincare <u>order</u>", ["thin to thick", "SPF last (AM)", "keep it simple"]),
    "The order you apply products can matter. 🧴\n\nA simple rule: thinnest to thickest. A basic morning routine: gentle cleanser → (optional) serum → moisturiser → sunscreen as the last step. At night: cleanser → treatment (if any, like a retinoid) → moisturiser. You don't need 10 steps — a cleanser, moisturiser and daytime sunscreen cover the basics for most people.",
    "#skincareroutine #skincareorder #morningroutine #skincaretips #skincare",
    S("🧴", "Serum, moisturiser, sunscreen. Which one goes first? There's a simple rule.",
      B(0, 1, EMO("🧴", 60, 220), H("which goes *first*?", 400, 150, at=.6))),
    S("💧", "The rule: thinnest to thickest.",
      B(0, 1, VS(("first", "*thin*", "watery", "g"), ("last", "*thick*", "creamy", "g"), 60, size=160))),
    S("🌅", "Morning: gentle cleanser, an optional serum, moisturiser, and sunscreen as the last step.",
      B(0, 1, FLOW([("🫧", "cleanser"), ("🧴", "moisturiser"), ("☀️", "sunscreen")], 60, step=.6), H("*morning*", 520, 180, at=2.0))),
    S("🌙", "Night: cleanser, a treatment if you use one, then moisturiser.",
      B(0, 1, FLOW([("🫧", "cleanser"), ("💊", "treatment"), ("🧴", "moisturiser")], 60, step=.6), H("*night*", 520, 180, at=2.0))),
    S("✅", "You don't need ten steps. Cleanser, moisturiser, and daytime sunscreen cover the basics.",
      B(0, 1, CHK(["Thin to thick", "Sunscreen last (AM)", "Keep it simple"], 80, step=1.0))),
))

# 5
T.append(topic(
    "oily-skin-still-needs-moisturiser", "Oily skin still needs moisturiser",
    ("💧", "Oily skin?", "Still moisturise", "g", "<u>Moisturiser</u> for oily skin", ["water vs oil", "lightweight gel", "non-comedogenic"]),
    "Oily skin can still be dehydrated. 💧\n\nOil (sebum) and water (hydration) aren't the same thing. Harsh products that strip oil can leave skin feeling tight and irritated. Many dermatologists suggest a lightweight, oil-free or gel moisturiser labelled \"non-comedogenic\" (less likely to clog pores) for oily or acne-prone skin. Moisturising helps keep your skin barrier healthy.",
    "#oilyskin #moisturiser #acneproneskin #skincaretips #skincare",
    S("💧", "Oily skin? Many people skip moisturiser, thinking it'll make things worse.",
      B(0, 1, EMO("💧", 60, 220), H("skip *moisturiser*?", 400, 150, at=.6))),
    S("⚖️", "But oil and water aren't the same. Oily skin can still be dehydrated.",
      B(0, 1, VS(("oil", "*sebum*", "", "g"), ("hydration", "*water*", "", "g"), 60, size=160))),
    S("😣", "Harsh products that strip oil can leave skin tight, and irritated.",
      B(0, 1, EMO("😣", 40, 200), H("stripped & *tight*", 330, 150, at=.4))),
    S("🧴", "Try a lightweight, oil free or gel moisturiser, labelled non comedogenic. Less likely to clog pores.",
      B(0, 1, TILES([("🧴", "gel / light"), ("🚫", "oil-free"), ("🕳️", "non-comedogenic")], 60, step=.4), H("what to *look for*", 440, 140, at=1.4))),
    S("✅", "Moisturising helps keep your skin barrier healthy.",
      B(0, 1, CHK(["Oily ≠ hydrated", "Lightweight formula", "Non-comedogenic"], 80, step=1.0))),
))

# 6
T.append(topic(
    "dont-pop-pimples", "Why you shouldn't pop your pimples",
    ("🙅", "Stop popping", "pimples", "r", "Why <u>not to pop</u>", ["deeper infection", "scars", "dark marks"]),
    "Popping a pimple feels satisfying, but dermatologists advise against it. 🙅\n\nSqueezing can push bacteria and debris deeper, increase inflammation, and lead to scars or dark marks that last much longer than the pimple. Instead, keep hands off, use gentle skincare, and consider pimple patches or over-the-counter treatments. For painful, deep or frequent acne, see a dermatologist.",
    "#acne #pimples #acnetreatment #skincaretips #skincare",
    S("🙅", "That pimple is so tempting to pop. But it could leave a mark for months.",
      B(0, 1, EMO("🙅", 60, 220), H("hands *off*", 400, 170, at=.6))),
    S("⬇️", "Squeezing can push bacteria and debris deeper into the skin.",
      B(0, 1, EMO("⬇️", 40, 200), H("pushed *deeper*", 330, 150, at=.4))),
    S("🔥", "That can increase inflammation, and lead to scars, or dark marks.",
      B(0, 1, VS(("the pimple", "*days*", "", "g"), ("the mark", "^months^", "", "a"), 60, size=160))),
    S("🩹", "Instead, keep hands off. Try pimple patches, or over the counter treatments.",
      B(0, 1, TILES([("🩹", "pimple patch"), ("🧴", "gentle care"), ("🙌", "hands off")], 60, step=.4), H("*better* options", 440, 150, at=1.4))),
    S("👩‍⚕️", "For painful, deep, or frequent acne, see a dermatologist.",
      B(0, 1, CHK(["Don't squeeze", "Use patches/treatments", "See a dermatologist if severe"], 80, step=1.0))),
))

# 7
T.append(topic(
    "over-exfoliation-signs", "Signs you're over-exfoliating your skin",
    ("🧽", "Scrubbing", "too much?", "a", "<u>Over-exfoliation</u>", ["redness", "stinging", "slow down"]),
    "Exfoliating removes dead skin cells — but too much can damage your skin barrier. 🧽\n\nSigns of over-exfoliation: redness, stinging when you apply normal products, tightness, flaking, a shiny \"tight\" look, or new breakouts. If you notice these, pause exfoliating products and use a gentle cleanser and moisturiser until your skin calms down. Many people only need to exfoliate once or a few times a week — some less.",
    "#exfoliation #skinbarrier #sensitiveskin #skincaretips #skincare",
    S("🧽", "Scrubs, acids, peels, every day? You might be damaging your skin barrier.",
      B(0, 1, EMO("🧽", 60, 220), H("*too* much?", 400, 160, at=.6))),
    S("🔴", "Signs include redness, stinging when you apply normal products, and tightness.",
      B(0, 1, TILES([("🔴", "redness"), ("⚡", "stinging"), ("😣", "tightness")], 60, step=.4), H("warning *signs*", 440, 150, at=1.4))),
    S("✨", "Or flaking, a shiny tight look, or new breakouts.",
      B(0, 1, EMO("✨", 40, 200), H("barrier *damage*", 330, 150, at=.4))),
    S("⏸️", "If you notice these, pause exfoliating. Use a gentle cleanser and moisturiser, until it calms down.",
      B(0, 1, FLOW([("⏸️", "pause"), ("🫧", "gentle care"), ("😌", "skin calms")], 60, step=.6), H("let it *heal*", 520, 160, at=2.0))),
    S("✅", "Many people only need to exfoliate once, or a few times a week.",
      B(0, 1, CHK(["Know the signs", "Pause actives", "Less is often more"], 80, step=1.0))),
))

# 8
T.append(topic(
    "what-is-the-skin-barrier", "What your 'skin barrier' actually is",
    ("🧱", "Your skin's", "brick wall", "g", "The <u>skin barrier</u>", ["cells + lipids", "keeps water in", "protects"]),
    "Your skin barrier is the outermost layer of skin — often compared to a brick wall. 🧱\n\nSkin cells are the bricks, and natural fats (lipids like ceramides) are the mortar. It keeps water in and irritants out. Harsh cleansers, over-exfoliation, very hot water and dry weather can weaken it, causing dryness, redness and sensitivity. Gentle cleansing and moisturisers (often with ceramides) help support it.",
    "#skinbarrier #ceramides #dryskin #skincaretips #skincare",
    S("🧱", "Everyone talks about the skin barrier. Here's what it actually is.",
      B(0, 1, EMO("🧱", 60, 220), H("the skin *barrier*", 400, 150, at=.6))),
    S("🏗️", "It's often compared to a brick wall. Skin cells are the bricks. Natural fats are the mortar.",
      B(0, 1, VS(("bricks", "*skin cells*", "", "g"), ("mortar", "*lipids*", "like ceramides", "g"), 60, size=130))),
    S("💧", "It keeps water in, and irritants out.",
      B(0, 1, FLOW([("💧", "water stays in"), ("🧱", "barrier"), ("🚫", "irritants out")], 60, step=.6), H("*two* jobs", 520, 170, at=2.0))),
    S("⚠️", "Harsh cleansers, over exfoliating, very hot water, and dry weather can weaken it.",
      B(0, 1, TILES([("🧼", "harsh cleansers"), ("🧽", "over-scrubbing"), ("🔥", "hot water")], 60, step=.4), H("what *weakens* it", 440, 140, at=1.4))),
    S("✅", "Gentle cleansing, and moisturisers, often with ceramides, help support it.",
      B(0, 1, CHK(["Bricks + mortar", "Keeps water in", "Be gentle"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-retinoids-work", "Retinoids: what they do and how to start",
    ("🌙", "Retinoids,", "explained", "g", "<u>Retinoids</u> basics", ["cell turnover", "start slow", "SPF in day"]),
    "Retinoids are vitamin A–derived ingredients widely used for acne and signs of skin ageing. 🌙\n\nThey speed up skin cell turnover and help keep pores clear. Common types include retinol (over the counter) and stronger prescription retinoids. They can cause dryness and irritation at first, so many dermatologists suggest starting with a pea-sized amount a few nights a week, using moisturiser, and wearing sunscreen daily. Retinoids are generally not recommended during pregnancy — talk to a doctor.",
    "#retinol #retinoids #antiaging #acne #skincare",
    S("🌙", "Retinoids are one of the most studied skincare ingredients. Here's what they do.",
      B(0, 1, EMO("🌙", 60, 220), H("*retinoids*", 400, 170, at=.6))),
    S("🔄", "They come from vitamin A. They speed up skin cell turnover, and help keep pores clear.",
      B(0, 1, TILES([("🔄", "cell turnover"), ("🕳️", "clearer pores"), ("⏳", "ageing signs")], 60, step=.4), H("what they *do*", 440, 150, at=1.4))),
    S("💊", "Retinol is available over the counter. Stronger retinoids need a prescription.",
      B(0, 1, VS(("retinol", "*OTC*", "milder", "g"), ("prescription", "*stronger*", "doctor", "g"), 60, size=115))),
    S("🫛", "They can cause dryness and irritation at first. Start with a pea sized amount, a few nights a week.",
      B(0, 1, FLOW([("🫛", "pea-sized"), ("📅", "few nights"), ("🧴", "+ moisturiser")], 60, step=.6), H("start *slow*", 520, 160, at=2.0))),
    S("⚠️", "Wear sunscreen daily. And retinoids are generally not recommended during pregnancy. Ask a doctor.",
      B(0, 1, CHK(["Start slow", "Moisturise", "Daily SPF", "Not in pregnancy"], 80, step=.8))),
))

# 10
T.append(topic(
    "read-skincare-ingredient-list", "How to read a skincare ingredient list",
    ("📋", "Read the", "ingredient list", "g", "Decode <u>ingredients</u>", ["highest first", "~1% line", "marketing vs label"]),
    "The front of the bottle is marketing. The ingredient list tells you more. 📋\n\nIngredients are usually listed from highest to lowest concentration (down to about 1%, after which they can appear in any order). If a \"hero\" ingredient on the front appears near the end of the list, there may be very little of it. Look up ingredients you're sensitive to, like added fragrance, if your skin reacts easily.",
    "#skincareingredients #inci #skincaretips #beautytips #skincare",
    S("📋", "The front of the bottle says, with vitamin C. The back might tell a different story.",
      B(0, 1, VS(("front label", "*marketing*", "", "g"), ("back label", "*the facts*", "", "g"), 60, size=115))),
    S("⬇️", "Ingredients are usually listed from highest to lowest concentration.",
      B(0, 1, TOKS(["Water", "Glycerin", "…", "Vitamin C", "Fragrance"], 60, step=.35), H("high → *low*", 380, 160, at=2.0))),
    S("📏", "Below about one percent, they can appear in any order.",
      B(0, 1, H("*~1%* line", 60, 220), LAB("after this, any order", 320, at=.6))),
    S("🔍", "If the hero ingredient appears near the very end, there may be very little of it.",
      B(0, 1, EMO("🔍", 40, 200), H("check the *position*", 330, 140, at=.4))),
    S("✅", "And look up ingredients you're sensitive to, like added fragrance.",
      B(0, 1, CHK(["Highest first", "Hero at the end? Little of it", "Check your triggers"], 80, step=1.0))),
))

# 11
T.append(topic(
    "niacinamide-explained", "Niacinamide: what it can and can't do",
    ("🧪", "Niacinamide:", "the hype check", "g", "<u>Niacinamide</u> basics", ["vitamin B3", "barrier & oil", "not magic"]),
    "Niacinamide is a form of vitamin B3 found in many serums and moisturisers. 🧪\n\nStudies suggest it can help support the skin barrier, reduce redness, and improve the look of oiliness, pores and uneven tone over time. It's generally well tolerated, but very high concentrations can irritate some people — more isn't always better. It works gradually over weeks, not overnight.",
    "#niacinamide #serum #skincareingredients #oilyskin #skincare",
    S("🧪", "Niacinamide is in almost every serum. Here's what it can, and can't do.",
      B(0, 1, EMO("🧪", 60, 220), H("the *hype* check", 400, 150, at=.6))),
    S("🅱️", "It's a form of vitamin B three.",
      B(0, 1, H("*vitamin B3*", 60, 220), LAB("niacinamide", 340, at=.6))),
    S("✨", "Studies suggest it can support the skin barrier, reduce redness, and improve the look of oiliness and uneven tone.",
      B(0, 1, TILES([("🧱", "barrier"), ("🔴", "redness"), ("✨", "even tone")], 60, step=.4), H("may *help*", 440, 170, at=1.4))),
    S("⚠️", "It's generally well tolerated. But very high concentrations can irritate some people.",
      B(0, 1, VS(("moderate %", "*well tolerated*", "", "g"), ("very high %", "^may irritate^", "", "a"), 60, size=125))),
    S("📅", "It works gradually, over weeks. Not overnight.",
      B(0, 1, CHK(["Vitamin B3", "Gradual benefits", "More isn't always better"], 80, step=1.0))),
))

# 12
T.append(topic(
    "vitamin-c-serum-basics", "Vitamin C serum: why it's popular",
    ("🍊", "Vitamin C", "serum basics", "g", "<u>Vitamin C</u> serums", ["antioxidant", "brightening", "store it right"]),
    "Vitamin C (often as L-ascorbic acid) is a popular antioxidant in skincare. 🍊\n\nResearch suggests it can help protect against some environmental damage and improve the look of dullness and dark spots over time. It's often used in the morning, under sunscreen (it doesn't replace sunscreen). Vitamin C can break down with light and air — store it well and notice if it turns dark orange or brown. Start with a lower strength if your skin is sensitive.",
    "#vitaminc #serum #glowingskin #skincareingredients #skincare",
    S("🍊", "Vitamin C serum is everywhere. Here's why, and how to use it well.",
      B(0, 1, EMO("🍊", 60, 220), H("vitamin *C*", 400, 170, at=.6))),
    S("🛡️", "It's an antioxidant. Research suggests it can help protect against some environmental damage.",
      B(0, 1, EMO("🛡️", 40, 200), H("an *antioxidant*", 330, 150, at=.4))),
    S("✨", "And improve the look of dullness and dark spots over time.",
      B(0, 1, TILES([("✨", "brightness"), ("🟤", "dark spots"), ("🛡️", "protection")], 60, step=.4), H("the *benefits*", 440, 160, at=1.4))),
    S("☀️", "It's often used in the morning, under sunscreen. It doesn't replace sunscreen.",
      B(0, 1, FLOW([("🫧", "cleanse"), ("🍊", "vitamin C"), ("☀️", "sunscreen")], 60, step=.6), H("*morning* routine", 520, 150, at=2.0))),
    S("🟠", "It breaks down with light and air. Store it well, and notice if it turns dark brown.",
      B(0, 1, CHK(["Morning, under SPF", "Store away from light", "Dark brown? Replace"], 80, step=1.0))),
))

# 13
T.append(topic(
    "gentle-cleanser-basics", "Why 'squeaky clean' skin isn't a good sign",
    ("🫧", "Squeaky clean", "= too harsh", "a", "<u>Gentle cleansing</u>", ["not tight", "lukewarm water", "twice a day"]),
    "That \"squeaky clean\" tight feeling after washing usually means your cleanser is stripping too much. 🫧\n\nDermatologists generally suggest a gentle, non-abrasive cleanser, lukewarm (not hot) water, and washing up to twice a day and after sweating. Use your fingertips, not rough scrubbing, and pat dry with a clean towel. Your skin should feel comfortable, not tight, after cleansing.",
    "#cleanser #facewash #skincareroutine #skincaretips #skincare",
    S("🫧", "Your face feels squeaky clean and tight after washing? That's not a good sign.",
      B(0, 1, EMO("🫧", 60, 220), H("tight = *too harsh*", 400, 150, at=.6))),
    S("🧼", "It usually means your cleanser is stripping away too much natural oil.",
      B(0, 1, VS(("tight feeling", "^stripped^", "", "a"), ("comfortable", "*just right*", "", "g"), 60, size=140))),
    S("🌡️", "Use a gentle cleanser, and lukewarm water. Not hot.",
      B(0, 1, TILES([("🫧", "gentle cleanser"), ("🌡️", "lukewarm water"), ("👆", "fingertips")], 60, step=.4), H("*gentle* wash", 440, 160, at=1.4))),
    S("🧖", "Use your fingertips, not rough scrubbing. Then pat dry, with a clean towel.",
      B(0, 1, EMO("🧖", 40, 200), H("pat, don't *rub*", 330, 150, at=.4))),
    S("✅", "Wash up to twice a day, and after sweating.",
      B(0, 1, CHK(["Gentle cleanser", "Lukewarm water", "Pat dry"], 80, step=1.0))),
))

# 14
T.append(topic(
    "spf-in-makeup-not-enough", "Why SPF in makeup usually isn't enough",
    ("💄", "SPF in your", "foundation?", "a", "<u>Makeup SPF</u>", ["too little applied", "uneven", "use real SPF"]),
    "Foundation or BB cream with SPF sounds convenient, but it usually isn't enough on its own. 💄\n\nTo get the SPF on the label, you'd need to apply a lot more makeup than most people use, and coverage tends to be uneven. Dermatologists generally suggest applying a dedicated sunscreen first, then makeup on top. SPF makeup or powders can be a helpful extra layer or for touch-ups.",
    "#sunscreen #makeup #spf #beautytips #skincare",
    S("💄", "Your foundation has SPF. So you can skip sunscreen, right? Usually, not quite.",
      B(0, 1, EMO("💄", 60, 220), H("makeup *SPF*?", 400, 160, at=.6))),
    S("📏", "To get the SPF on the label, you'd need far more makeup than most people use.",
      B(0, 1, VS(("needed for SPF", "*thick layer*", "", "g"), ("typical makeup", "^thin layer^", "", "a"), 60, size=125))),
    S("🎨", "And makeup coverage tends to be uneven.",
      B(0, 1, EMO("🎨", 40, 200), H("*uneven* coverage", 330, 150, at=.4))),
    S("🧴", "Apply a dedicated sunscreen first. Then makeup on top.",
      B(0, 1, FLOW([("🧴", "moisturiser"), ("☀️", "sunscreen"), ("💄", "makeup")], 60, step=.6), H("the *order*", 520, 170, at=2.0))),
    S("✅", "SPF makeup can be a helpful extra layer, or for touch ups.",
      B(0, 1, CHK(["Sunscreen first", "Makeup on top", "SPF makeup = bonus"], 80, step=1.0))),
))

# 15
T.append(topic(
    "pillowcases-phones-and-acne", "Everyday things that can touch off breakouts",
    ("📱", "Phone, pillow,", "hands", "g", "Hidden <u>breakout</u> triggers", ["friction", "oil & dirt", "clean them"]),
    "Some breakouts come from things that touch your face every day. 📱\n\nPhones, pillowcases, helmets, masks and your own hands can transfer oil and dirt, and friction can irritate skin (sometimes called acne mechanica). Wipe your phone regularly, change pillowcases often, wash helmet liners and fabric masks, and try not to rest your face on your hands. These are small habits that may help — acne has many causes.",
    "#acne #breakouts #skincaretips #helmet #skincare",
    S("📱", "Your skincare is perfect, but you still get breakouts in the same spots? Check what touches your face.",
      B(0, 1, EMO("📱", 60, 220), H("what *touches* your face?", 400, 120, at=.6))),
    S("🛏️", "Phones, pillowcases, helmets, masks, and your own hands.",
      B(0, 1, TILES([("📱", "phone"), ("🛏️", "pillowcase"), ("⛑️", "helmet")], 60, step=.4), H("daily *contact*", 440, 150, at=1.4))),
    S("🦠", "They can transfer oil and dirt. And friction can irritate skin too.",
      B(0, 1, EMO("🦠", 40, 200), H("oil + *friction*", 330, 150, at=.4))),
    S("🧼", "Wipe your phone, change pillowcases often, and wash helmet liners and masks.",
      B(0, 1, FLOW([("📱", "wipe phone"), ("🛏️", "fresh pillowcase"), ("⛑️", "wash liner")], 60, step=.6), H("easy *habits*", 520, 160, at=2.0))),
    S("✅", "Small habits that may help. Acne has many causes, so see a dermatologist if it persists.",
      B(0, 1, CHK(["Clean phone", "Change pillowcases", "Hands off face"], 80, step=1.0))),
))

# 16
T.append(topic(
    "lip-care-basics", "Your lips need sunscreen too",
    ("👄", "Dry, chapped", "lips?", "g", "<u>Lip care</u> basics", ["don't lick", "balm", "SPF lip balm"]),
    "Lips have very thin skin and no oil glands, so they dry out easily. 👄\n\nDermatology tips: avoid licking your lips (saliva evaporates and dries them more), use a simple, fragrance-free lip balm, and choose a lip balm with SPF 30 or higher when you're outdoors. Avoid peeling off flakes. Lips that stay cracked or sore despite care are worth checking with a doctor.",
    "#lipcare #chappedlips #winterskincare #spf #skincare",
    S("👄", "Your lips have very thin skin, and no oil glands. That's why they dry out so easily.",
      B(0, 1, EMO("👄", 60, 220), H("thin, *delicate* skin", 400, 140, at=.6))),
    S("👅", "Stop licking your lips. Saliva evaporates, and dries them even more.",
      B(0, 1, VS(("licking", "^drier lips^", "", "a"), ("balm", "*protected*", "", "g"), 60, size=115))),
    S("🧴", "Use a simple, fragrance free lip balm.",
      B(0, 1, EMO("🧴", 40, 200), H("*simple* balm", 330, 160, at=.4))),
    S("☀️", "Outdoors, choose a lip balm with SPF thirty or higher.",
      B(0, 1, H("*SPF 30+*", 60, 240), LAB("lip balm outdoors", 340, at=.6))),
    S("✅", "Don't peel flakes. And lips that stay cracked or sore are worth checking with a doctor.",
      B(0, 1, CHK(["Don't lick", "Fragrance-free balm", "SPF lip balm outside"], 80, step=1.0))),
))

# 17
T.append(topic(
    "know-your-skin-type", "How to figure out your skin type",
    ("🔍", "What's your", "skin type?", "g", "Find your <u>skin type</u>", ["oily", "dry", "combination"]),
    "Knowing your skin type helps you choose products. 🔍\n\nA simple check: wash with a gentle cleanser, pat dry, and wait about 30 minutes without applying anything. Oily: shiny all over. Dry: tight or flaky. Combination: oily T-zone (forehead, nose, chin), drier cheeks. Normal: comfortable, not very oily or dry. Sensitive skin reacts easily — stinging, redness — and can be any of these types. Skin can change with season and age.",
    "#skintype #oilyskin #dryskin #combinationskin #skincare",
    S("🔍", "Oily, dry, combination? Here's a simple way to find your skin type.",
      B(0, 1, EMO("🔍", 60, 220), H("your skin *type*", 400, 150, at=.6))),
    S("🫧", "Wash with a gentle cleanser, pat dry, and wait about thirty minutes, without applying anything.",
      B(0, 1, FLOW([("🫧", "wash"), ("⏳", "wait 30 min"), ("🔍", "check")], 60, step=.6), H("the *bare-face* test", 520, 140, at=2.0))),
    S("✨", "Shiny all over? Oily. Tight or flaky? Dry.",
      B(0, 1, VS(("shiny", "*oily*", "", "g"), ("tight / flaky", "*dry*", "", "g"), 60, size=160))),
    S("🔀", "Oily T zone with drier cheeks? Combination. Comfortable? Normal.",
      B(0, 1, TILES([("🔀", "combination"), ("😊", "normal"), ("⚡", "sensitive")], 60, step=.4), H("*more* types", 440, 160, at=1.4))),
    S("📅", "Sensitive skin reacts easily, and can be any type. And skin can change with season and age.",
      B(0, 1, CHK(["Bare-face test", "Oily, dry, combo, normal", "Changes with seasons"], 80, step=1.0))),
))

# 18
T.append(topic(
    "dark-circles-causes", "What really causes dark circles",
    ("👁️", "Why do I have", "dark circles?", "g", "<u>Dark circles</u> explained", ["genetics", "thin skin", "not just sleep"]),
    "Dark circles aren't always about lack of sleep. 👁️\n\nCommon causes include genetics, thin under-eye skin that shows blood vessels, extra pigmentation (common in darker skin tones), shadows from hollows or puffiness, rubbing your eyes, allergies and ageing. Sleep, sunscreen, not rubbing, and managing allergies may help some types. Persistent or sudden changes are worth discussing with a dermatologist.",
    "#darkcircles #undereye #skincaretips #sleep #skincare",
    S("👁️", "Slept eight hours, but still have dark circles? Sleep isn't the only cause.",
      B(0, 1, EMO("👁️", 60, 220), H("not *just* sleep", 400, 150, at=.6))),
    S("🧬", "Genetics play a big role. Some people simply have them.",
      B(0, 1, EMO("🧬", 40, 200), H("often *genetic*", 330, 150, at=.4))),
    S("🩸", "Thin under eye skin can show blood vessels. Extra pigmentation is common in darker skin tones.",
      B(0, 1, TILES([("🩸", "thin skin"), ("🟤", "pigmentation"), ("🌑", "shadows")], 60, step=.4), H("common *causes*", 440, 150, at=1.4))),
    S("🤧", "Rubbing your eyes, allergies, and ageing can make them worse.",
      B(0, 1, VS(("helps", "*sleep, SPF*", "", "g"), ("worsens", "^rubbing, allergies^", "", "a"), 60, size=115))),
    S("✅", "Sudden or persistent changes are worth discussing with a dermatologist.",
      B(0, 1, CHK(["Often genetic", "Don't rub", "SPF & sleep help some"], 80, step=1.0))),
))

# 19
T.append(topic(
    "dont-diy-lemon-on-face", "Why you shouldn't put lemon juice on your face",
    ("🍋", "Lemon on", "your face?", "r", "The <u>DIY lemon</u> risk", ["very acidic", "irritation", "sun reactions"]),
    "Lemon juice is a popular DIY \"brightening\" hack — dermatologists generally advise against it. 🍋\n\nIt's very acidic and can irritate or burn the skin. Lemon and lime juice can also cause a reaction when skin is exposed to sunlight (phytophotodermatitis), leading to blisters or dark patches. If you want brightening, choose tested skincare products, use sunscreen, and ask a dermatologist about stubborn dark spots.",
    "#diyskincare #skincaremyths #lemon #pigmentation #skincare",
    S("🍋", "Lemon juice to brighten your skin? It's a popular DIY hack. And a risky one.",
      B(0, 1, H("lemon = glow?", 60, 160), STAMP("risky", 680, 240, at=1.0))),
    S("⚗️", "Lemon juice is very acidic. It can irritate, or even burn the skin.",
      B(0, 1, EMO("⚗️", 40, 200), H("very *acidic*", 330, 160, at=.4))),
    S("☀️", "Lemon or lime on skin, plus sunlight, can cause a reaction. Blisters, or dark patches.",
      B(0, 1, FLOW([("🍋", "citrus juice"), ("☀️", "+ sunlight"), ("🟤", "reaction")], 60, step=.6), H("a *sun* reaction", 520, 150, at=2.0))),
    S("🧴", "For brightening, choose tested skincare products, and use sunscreen.",
      B(0, 1, VS(("DIY lemon", "~risky~", "", "r"), ("tested products", "*safer*", "", "g"), 60, size=140))),
    S("✅", "And ask a dermatologist about stubborn dark spots.",
      B(0, 1, CHK(["Skip lemon on skin", "Use tested products", "See a dermatologist"], 80, step=1.0))),
))

# 20
T.append(topic(
    "expensive-not-always-better", "Expensive skincare isn't always better",
    ("💰", "Expensive =", "better skin?", "a", "<u>Price</u> vs results", ["ingredients matter", "formulation", "consistency"]),
    "A higher price doesn't guarantee better results. 💰\n\nWhat matters more is suitable, well-formulated ingredients for your skin, good packaging that protects them, and using them consistently. Many affordable cleansers, moisturisers and sunscreens are recommended by dermatologists. Price can reflect branding, packaging and marketing. Focus on the basics — gentle cleanser, moisturiser, daily sunscreen — before expensive extras.",
    "#affordableskincare #skincaretips #budgetskincare #beauty #skincare",
    S("💰", "A five thousand rupee cream must be better than a five hundred rupee one, right? Not necessarily.",
      B(0, 1, VS(("₹5,000 cream", "^branding?^", "", "a"), ("₹500 cream", "*may work well*", "", "g"), 60, size=110))),
    S("🧪", "What matters more is suitable ingredients, good formulation, and packaging that protects them.",
      B(0, 1, TILES([("🧪", "ingredients"), ("⚗️", "formulation"), ("📦", "packaging")], 60, step=.4), H("what *matters*", 440, 160, at=1.4))),
    S("🏷️", "Price can reflect branding, packaging, and marketing.",
      B(0, 1, EMO("🏷️", 40, 200), H("paying for the *brand*?", 330, 130, at=.4))),
    S("📅", "And consistency matters. Using something daily, for weeks.",
      B(0, 1, EMO("📅", 40, 200), H("*consistency* wins", 330, 150, at=.4))),
    S("✅", "Many affordable basics are recommended by dermatologists. Start with cleanser, moisturiser, sunscreen.",
      B(0, 1, CHK(["Price ≠ results", "Ingredients matter", "Basics first"], 80, step=1.0))),
))

# 21
T.append(topic(
    "skincare-takes-weeks", "Why you need to give skincare time",
    ("📅", "Give it", "6–12 weeks", "g", "Skincare <u>patience</u>", ["skin renews", "one change at a time", "track"]),
    "Switching products every week makes it hard to know what works. 📅\n\nSkin renews gradually, and many ingredients take several weeks to show results — dermatologists often suggest giving acne treatments around 6–12 weeks. Introduce one new product at a time, so if your skin reacts, you know the cause. Take photos in the same light to track progress. Stop if you see irritation.",
    "#skincarejourney #acnetreatment #skincaretips #patience #skincare",
    S("📅", "Tried a new serum for one week, saw nothing, and switched again? Skin needs more time.",
      B(0, 1, EMO("📅", 60, 220), H("give it *time*", 400, 160, at=.6))),
    S("🔄", "Skin renews gradually. Many ingredients take several weeks to show results.",
      B(0, 1, BARS([("Week 1", 10, "a"), ("Week 4", 40, "a"), ("Week 8+", 90, "g")], 60, show=False), H("results *build*", 460, 150, at=1.0))),
    S("⏳", "Dermatologists often suggest giving acne treatments around six to twelve weeks.",
      B(0, 1, H("*6–12 weeks*", 60, 200), LAB("for many acne treatments", 320, at=.6))),
    S("1️⃣", "Introduce one new product at a time. So if your skin reacts, you know the cause.",
      B(0, 1, VS(("3 new at once", "^which one?^", "", "a"), ("1 at a time", "*clear answer*", "", "g"), 60, size=125))),
    S("📸", "Take photos in the same light to track progress. And stop if you see irritation.",
      B(0, 1, CHK(["Give it weeks", "One new product at a time", "Track with photos"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
