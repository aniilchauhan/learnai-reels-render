"""Learn AI Daily — Quick Recipes: 21 hand-written reels, notebook theme.

Simple, quick home recipes (mostly Indian, vegetarian-friendly) in 5 short steps. Quantities are approximate; adjust to taste.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="notebook", header="LEARN AI DAILY · QUICK RECIPES", end_tag="COOKING, SIMPLIFIED",
              end_line="Follow Learn AI Daily for one quick recipe every day.")
CTA_TAGS = "#learnai #recipes #quickrecipes"
NOTE = "\n\nQuantities are approximate — adjust salt and spice to taste. Check ingredients if you have allergies."


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption + NOTE, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "10-minute-poha", "Kanda poha in 10 minutes",
    ("🍚", "Poha in", "10 minutes", "g", "Quick <u>kanda poha</u>", ["rinse, don't soak", "tadka", "lemon"]),
    "A classic quick breakfast: kanda poha. 🍚\n\n1. Rinse 1.5 cups thick poha in a strainer until soft (don't soak), add salt, a pinch of sugar and turmeric, and set aside. 2. Heat oil, add mustard seeds, cumin, curry leaves, green chilli and a handful of peanuts. 3. Add 1 chopped onion and cook till soft. 4. Add the poha, mix gently, cover and steam for 2 minutes. 5. Finish with lemon juice and coriander.",
    "#poha #breakfast #indianfood #quickrecipe #recipes",
    S("🍚", "Breakfast in ten minutes? Make kanda poha.",
      B(0, 1, EMO("🍚", 60, 220), H("poha in *10 min*", 400, 160, at=.6))),
    S("🚿", "Rinse thick poha in a strainer until soft. Don't soak it. Add salt, a pinch of sugar, and turmeric.",
      B(0, 1, VS(("rinse", "*soft*", "", "g"), ("soak", "~mushy~", "", "r"), 60, size=160))),
    S("🔥", "Heat oil. Add mustard seeds, cumin, curry leaves, green chilli, and peanuts.",
      B(0, 1, TOKS(["mustard", "cumin", "curry leaves", "chilli", "peanuts"], 60, step=.35), H("the *tadka*", 380, 170, at=2.0))),
    S("🧅", "Add a chopped onion, cook till soft. Then add the poha, mix gently, and cover for two minutes.",
      B(0, 1, FLOW([("🧅", "onion"), ("🍚", "add poha"), ("⏱️", "cover 2 min")], 60, step=.6), H("gentle *mix*", 520, 170, at=2.0))),
    S("🍋", "Finish with lemon juice, and fresh coriander. Done.",
      B(0, 1, CHK(["Rinse, don't soak", "Tadka + onion", "Lemon & coriander"], 80, step=1.0))),
))

# 2
T.append(topic(
    "masala-oats-savory", "Savory masala oats for a filling breakfast",
    ("🥣", "Masala oats,", "not sweet", "g", "<u>Masala oats</u>", ["veggies", "spices", "5 minutes cook"]),
    "Bored of sweet oats? Make them savory. 🥣\n\n1. Heat a little oil, add cumin, chopped onion and green chilli. 2. Add chopped vegetables (carrot, peas, capsicum, tomato) and cook 2–3 minutes. 3. Add turmeric, salt and a pinch of garam masala. 4. Add ½ cup rolled oats and about 1.5 cups water. 5. Simmer 3–5 minutes, stirring, until creamy. Top with coriander and lemon.",
    "#oats #healthybreakfast #masalaoats #quickrecipe #recipes",
    S("🥣", "Bored of sweet oats? Make them savory, like a quick khichdi.",
      B(0, 1, EMO("🥣", 60, 220), H("*masala* oats", 400, 170, at=.6))),
    S("🧅", "Heat a little oil. Add cumin, chopped onion, and green chilli.",
      B(0, 1, EMO("🧅", 40, 200), H("start the *base*", 330, 150, at=.4))),
    S("🥕", "Add chopped vegetables. Carrot, peas, capsicum, tomato. Cook two to three minutes.",
      B(0, 1, TILES([("🥕", "carrot"), ("🫛", "peas"), ("🍅", "tomato")], 60, step=.4), H("add *veggies*", 440, 160, at=1.4))),
    S("🌾", "Add turmeric, salt, garam masala. Then half a cup of oats, and about one and a half cups of water.",
      B(0, 1, VS(("oats", "*½ cup*", "", "g"), ("water", "*1½ cups*", "", "g"), 60, size=150))),
    S("✅", "Simmer three to five minutes until creamy. Top with coriander and lemon.",
      B(0, 1, CHK(["Onion + veggies", "Oats + water", "Simmer 3–5 min"], 80, step=1.0))),
))

# 3
T.append(topic(
    "quick-paneer-bhurji", "Paneer bhurji in 15 minutes",
    ("🧀", "Paneer bhurji,", "15 minutes", "g", "Quick <u>paneer bhurji</u>", ["crumble", "masala", "high protein"]),
    "Paneer bhurji is quick, filling and great with roti or in a wrap. 🧀\n\n1. Crumble about 200 g paneer. 2. Heat oil, add cumin, then 1 chopped onion and green chilli; cook till soft. 3. Add 1 chopped tomato, turmeric, chilli powder, salt and a pinch of garam masala; cook till soft. 4. Add the paneer and mix for 2–3 minutes (don't overcook — it turns rubbery). 5. Finish with coriander.",
    "#paneer #paneerbhurji #protein #vegetarian #recipes",
    S("🧀", "Need a quick, filling meal? Paneer bhurji, ready in fifteen minutes.",
      B(0, 1, EMO("🧀", 60, 220), H("paneer *bhurji*", 400, 160, at=.6))),
    S("🤏", "Crumble about two hundred grams of paneer with your hands.",
      B(0, 1, H("*200 g*", 60, 240), LAB("crumbled paneer", 340, at=.6))),
    S("🧅", "Heat oil, add cumin, then onion and green chilli. Then tomato and spices.",
      B(0, 1, FLOW([("🧅", "onion"), ("🍅", "tomato"), ("🌶️", "spices")], 60, step=.6), H("the *masala*", 520, 170, at=2.0))),
    S("⏱️", "Add the paneer, and mix for just two to three minutes. Overcooking makes it rubbery.",
      B(0, 1, VS(("2–3 min", "*soft*", "", "g"), ("10 min", "^rubbery^", "", "a"), 60, size=120))),
    S("🌯", "Finish with coriander. Great with roti, or in a wrap.",
      B(0, 1, CHK(["Crumble paneer", "Onion-tomato masala", "Don't overcook"], 80, step=1.0))),
))

# 4
T.append(topic(
    "one-pot-dal-khichdi", "One-pot dal khichdi in a pressure cooker",
    ("🍲", "One pot,", "one comfort meal", "g", "<u>Dal khichdi</u>", ["rice + dal", "cooker", "tadka"]),
    "Comfort food in one pot. 🍲\n\n1. Rinse ½ cup rice and ½ cup moong dal together. 2. In a pressure cooker, heat ghee, add cumin, a pinch of hing and turmeric. 3. Add the rice and dal, salt and about 3–3.5 cups water (more for a softer khichdi). 4. Pressure cook for about 3 whistles. 5. Optional: a tadka of ghee, garlic and red chilli on top. Serve with curd or pickle.",
    "#khichdi #comfortfood #indianfood #onepot #recipes",
    S("🍲", "Tired, hungry, and want something comforting? Dal khichdi. One pot, minimal effort.",
      B(0, 1, EMO("🍲", 60, 220), H("*comfort* in one pot", 400, 140, at=.6))),
    S("🚿", "Rinse half a cup of rice, and half a cup of moong dal, together.",
      B(0, 1, VS(("rice", "*½ cup*", "", "g"), ("moong dal", "*½ cup*", "", "g"), 60, size=150))),
    S("🔥", "In a pressure cooker, heat ghee. Add cumin, a pinch of hing, and turmeric.",
      B(0, 1, TOKS(["ghee", "cumin", "hing", "turmeric"], 60, step=.4), H("the *base*", 380, 170, at=1.8))),
    S("💧", "Add the rice and dal, salt, and about three to three and a half cups of water. Cook for about three whistles.",
      B(0, 1, FLOW([("🍚", "rice + dal"), ("💧", "3–3.5 cups water"), ("🔔", "~3 whistles")], 60, step=.6), H("let it *cook*", 520, 160, at=2.0))),
    S("✅", "Optional garlic and chilli tadka on top. Serve with curd or pickle.",
      B(0, 1, CHK(["Rice + moong dal", "Cooker, 3 whistles", "Tadka optional"], 80, step=1.0))),
))

# 5
T.append(topic(
    "sprouts-chaat", "Healthy sprouts chaat in 5 minutes",
    ("🥗", "Sprouts chaat", "in 5 minutes", "g", "<u>Sprouts chaat</u>", ["no cooking*", "crunchy", "tangy"]),
    "A quick, crunchy snack: sprouts chaat. 🥗\n\n1. Take 1 cup sprouted moong (lightly steam or boil for 2–3 minutes if you prefer them softer and safer to digest). 2. Add chopped onion, tomato, cucumber and green chilli. 3. Add salt, chaat masala and roasted cumin powder. 4. Squeeze lemon juice. 5. Top with coriander and a few peanuts or sev. Eat fresh.",
    "#sprouts #healthysnack #chaat #protein #recipes",
    S("🥗", "Hungry in the evening? Skip the chips. Sprouts chaat takes five minutes.",
      B(0, 1, EMO("🥗", 60, 220), H("5-minute *chaat*", 400, 160, at=.6))),
    S("🌱", "Take a cup of sprouted moong. Lightly steam it for two to three minutes, if you prefer it softer.",
      B(0, 1, H("*1 cup*", 60, 240), LAB("sprouted moong", 340, at=.6))),
    S("🥒", "Add chopped onion, tomato, cucumber, and green chilli.",
      B(0, 1, TILES([("🧅", "onion"), ("🍅", "tomato"), ("🥒", "cucumber")], 60, step=.4), H("add *crunch*", 440, 160, at=1.4))),
    S("🍋", "Add salt, chaat masala, roasted cumin powder, and a squeeze of lemon.",
      B(0, 1, TOKS(["salt", "chaat masala", "jeera powder", "lemon"], 60, step=.4), H("make it *tangy*", 380, 160, at=1.8))),
    S("✅", "Top with coriander, and a few peanuts. Eat it fresh.",
      B(0, 1, CHK(["Sprouts (lightly steamed)", "Chopped veggies", "Chaat masala + lemon"], 80, step=1.0))),
))

# 6
T.append(topic(
    "easy-jeera-rice", "Fluffy jeera rice, every time",
    ("🍚", "Fluffy", "jeera rice", "g", "Perfect <u>jeera rice</u>", ["rinse & soak", "ratio", "rest"]),
    "Sticky rice? A few steps give you fluffy jeera rice. 🍚\n\n1. Rinse 1 cup basmati rice until the water runs clearer, then soak 20 minutes and drain. 2. Heat ghee, add 1 tsp cumin, a bay leaf and a couple of cloves. 3. Add the rice and gently stir for a minute. 4. Add about 1.75–2 cups water and salt, bring to a boil, then cover and cook on low for about 12–15 minutes. 5. Turn off and rest 5 minutes before fluffing with a fork.",
    "#jeerarice #rice #indianfood #cookingtips #recipes",
    S("🍚", "Your rice turns sticky and mushy? A few simple steps give you fluffy jeera rice.",
      B(0, 1, EMO("🍚", 60, 220), H("*fluffy*, not sticky", 400, 140, at=.6))),
    S("🚿", "Rinse one cup of basmati rice until the water runs clearer. Soak twenty minutes, then drain.",
      B(0, 1, FLOW([("🚿", "rinse"), ("⏳", "soak 20 min"), ("🫗", "drain")], 60, step=.6), H("rinse & *soak*", 520, 160, at=2.0))),
    S("🔥", "Heat ghee. Add cumin, a bay leaf, and a couple of cloves. Then stir in the rice for a minute.",
      B(0, 1, TOKS(["ghee", "jeera", "bay leaf", "cloves"], 60, step=.4), H("*toast* the rice", 380, 160, at=1.8))),
    S("💧", "Add about one and three quarter to two cups of water, and salt. Boil, then cover and cook on low.",
      B(0, 1, VS(("rice", "*1 cup*", "", "g"), ("water", "*1¾–2 cups*", "", "g"), 60, size=140))),
    S("⏳", "Turn off the heat, rest five minutes, then fluff with a fork.",
      B(0, 1, CHK(["Rinse & soak", "Right water ratio", "Rest before fluffing"], 80, step=1.0))),
))

# 7
T.append(topic(
    "besan-chilla", "Besan chilla: a quick protein breakfast",
    ("🥞", "Besan chilla", "in 10 minutes", "g", "<u>Besan chilla</u>", ["smooth batter", "veggies", "thin & crisp"]),
    "Besan chilla is a quick, savoury pancake made from gram flour. 🥞\n\n1. Mix 1 cup besan with salt, turmeric, ajwain and a pinch of chilli. 2. Add water slowly and whisk to a smooth, pourable batter (like dosa batter). 3. Stir in chopped onion, tomato, green chilli and coriander. 4. Pour a ladle onto a hot greased tawa and spread thin. 5. Cook 2–3 minutes per side until golden. Serve with green chutney.",
    "#besanchilla #breakfast #protein #vegetarian #recipes",
    S("🥞", "Want a quick breakfast that keeps you full? Try besan chilla. Ready in ten minutes.",
      B(0, 1, EMO("🥞", 60, 220), H("besan *chilla*", 400, 160, at=.6))),
    S("🥣", "Mix a cup of besan, with salt, turmeric, ajwain, and a pinch of chilli.",
      B(0, 1, TOKS(["besan", "salt", "turmeric", "ajwain"], 60, step=.4), H("the *dry mix*", 380, 160, at=1.8))),
    S("💧", "Add water slowly, and whisk to a smooth, pourable batter. Like dosa batter.",
      B(0, 1, VS(("too thick", "^lumpy^", "", "a"), ("just right", "*pourable*", "", "g"), 60, size=140))),
    S("🧅", "Stir in chopped onion, tomato, chilli, and coriander. Spread a ladle thin on a hot tawa.",
      B(0, 1, FLOW([("🥣", "batter"), ("🫓", "spread thin"), ("🔄", "flip")], 60, step=.6), H("*thin* & crisp", 520, 160, at=2.0))),
    S("✅", "Cook two to three minutes per side, until golden. Serve with green chutney.",
      B(0, 1, CHK(["Smooth batter", "Add veggies", "Thin on hot tawa"], 80, step=1.0))),
))

# 8
T.append(topic(
    "curd-rice", "Cooling curd rice for hot days",
    ("🍚", "Curd rice for", "hot days", "g", "South Indian <u>curd rice</u>", ["soft rice", "curd", "tempering"]),
    "Curd rice is simple, cooling and comforting. 🍚\n\n1. Mash 1 cup cooked rice (slightly soft, cooled). 2. Mix in about 1 cup curd, a little milk (helps keep it from turning too sour) and salt. 3. Heat oil or ghee, add mustard seeds, urad dal, curry leaves, green chilli and a pinch of hing. 4. Pour the tempering over the rice and mix. 5. Add grated carrot, cucumber or pomegranate if you like. Serve cool.",
    "#curdrice #southindianfood #summerfood #comfortfood #recipes",
    S("🍚", "Hot day, and you want something cooling? Curd rice. Simple and comforting.",
      B(0, 1, EMO("🍚", 60, 220), H("*cooling* comfort", 400, 150, at=.6))),
    S("🥄", "Mash a cup of cooked rice, slightly soft, and cooled.",
      B(0, 1, EMO("🥄", 40, 200), H("*mash* the rice", 330, 160, at=.4))),
    S("🥛", "Mix in about a cup of curd, a little milk, and salt. The milk helps stop it turning too sour.",
      B(0, 1, VS(("curd", "*1 cup*", "", "g"), ("+ milk", "*splash*", "less sour later", "g"), 60, size=120))),
    S("🔥", "Temper mustard seeds, urad dal, curry leaves, chilli, and hing in oil. Pour over.",
      B(0, 1, TOKS(["mustard", "urad dal", "curry leaves", "chilli", "hing"], 60, step=.35), H("the *tempering*", 380, 160, at=2.0))),
    S("✅", "Add grated carrot, cucumber, or pomegranate if you like. Serve cool.",
      B(0, 1, CHK(["Soft cooled rice", "Curd + splash of milk", "Tempering on top"], 80, step=1.0))),
))

# 9
T.append(topic(
    "aloo-paratha-tips", "Aloo paratha that doesn't tear",
    ("🫓", "Aloo paratha", "without tearing", "g", "<u>Aloo paratha</u> tips", ["dry filling", "soft dough", "seal well"]),
    "Aloo paratha tearing while rolling? The fix is in the filling. 🫓\n\n1. Boil potatoes, cool completely, then grate or mash smooth — no lumps, no extra moisture. 2. Mix with salt, chopped green chilli, coriander, amchur and roasted jeera. 3. Make a soft dough and rest it 15 minutes. 4. Stuff a ball of filling into a dough cup, seal well and dust with flour. 5. Roll gently from the centre, then cook on a hot tawa with ghee until golden spots appear.",
    "#alooparatha #paratha #punjabifood #breakfast #recipes",
    S("🫓", "Your aloo paratha tears, and the filling spills out? The fix is in the filling.",
      B(0, 1, EMO("🫓", 60, 220), H("no more *tearing*", 400, 150, at=.6))),
    S("🥔", "Boil potatoes, cool them completely, then mash them smooth. No lumps, no extra moisture.",
      B(0, 1, VS(("lumpy, wet", "^tears^", "", "a"), ("smooth, dry", "*rolls well*", "", "g"), 60, size=130))),
    S("🌶️", "Mix with salt, green chilli, coriander, amchur, and roasted jeera.",
      B(0, 1, TOKS(["chilli", "coriander", "amchur", "jeera"], 60, step=.4), H("the *filling*", 380, 160, at=1.8))),
    S("🤲", "Use a soft, rested dough. Stuff, seal well, and dust with flour.",
      B(0, 1, FLOW([("🤲", "stuff"), ("🔒", "seal"), ("🌾", "dust")], 60, step=.6), H("seal *well*", 520, 170, at=2.0))),
    S("✅", "Roll gently from the centre. Cook on a hot tawa with ghee, till golden spots appear.",
      B(0, 1, CHK(["Smooth, dry filling", "Soft rested dough", "Roll gently"], 80, step=1.0))),
))

# 10
T.append(topic(
    "masala-chai-at-home", "Masala chai the right way",
    ("☕", "Proper", "masala chai", "g", "<u>Masala chai</u> steps", ["boil spices", "tea", "milk"]),
    "A good cup of masala chai in a few simple steps. ☕\n\n1. Crush 2 cardamom pods, a small piece of ginger and (optional) a clove or small cinnamon piece. 2. Boil them in about 1 cup water for 1–2 minutes. 3. Add 2 tsp tea leaves and boil 1–2 minutes for colour. 4. Add about 1 cup milk and sugar to taste, and simmer until it rises and turns a rich colour. 5. Strain and serve hot.",
    "#chai #masalachai #indiantea #teatime #recipes",
    S("☕", "Watery chai? Here's how to make proper masala chai.",
      B(0, 1, EMO("☕", 60, 220), H("proper *chai*", 400, 170, at=.6))),
    S("🫚", "Crush cardamom, ginger, and optionally a clove, or cinnamon.",
      B(0, 1, TILES([("🟢", "cardamom"), ("🫚", "ginger"), ("🟤", "cinnamon")], 60, step=.4), H("*crush* the spices", 440, 150, at=1.4))),
    S("💧", "Boil them in about a cup of water, for one to two minutes. Then add tea leaves.",
      B(0, 1, FLOW([("💧", "water + spices"), ("🍃", "tea leaves"), ("🥛", "milk")], 60, step=.6), H("the *order*", 520, 170, at=2.0))),
    S("🥛", "Add about a cup of milk, and sugar to taste. Simmer until it rises, and turns rich.",
      B(0, 1, VS(("water", "*1 cup*", "", "g"), ("milk", "*1 cup*", "", "g"), 60, size=160))),
    S("✅", "Strain, and serve hot.",
      B(0, 1, CHK(["Crush spices", "Boil spices first", "Simmer with milk"], 80, step=1.0))),
))

# 11
T.append(topic(
    "vegetable-upma", "Soft vegetable upma, no lumps",
    ("🥣", "Upma", "without lumps", "g", "<u>Vegetable upma</u>", ["roast rava", "hot water", "stir"]),
    "Lumpy upma? The trick is roasting the rava and using hot water. 🥣\n\n1. Dry-roast 1 cup rava (sooji) until fragrant, then set aside. 2. Heat oil or ghee, add mustard seeds, urad dal, chana dal, curry leaves, green chilli and ginger. 3. Add onion and chopped vegetables; cook 2–3 minutes. 4. Add about 2.5 cups hot water and salt, bring to a boil. 5. Lower the heat and add rava slowly while stirring continuously; cover 2 minutes. Add lemon and coriander.",
    "#upma #southindianbreakfast #breakfast #quickrecipe #recipes",
    S("🥣", "Your upma turns lumpy? The fix is roasting the rava, and adding it slowly.",
      B(0, 1, EMO("🥣", 60, 220), H("no more *lumps*", 400, 150, at=.6))),
    S("🔥", "Dry roast one cup of rava until fragrant, then set it aside.",
      B(0, 1, H("*roast* the rava", 60, 180), LAB("until fragrant", 300, at=.6))),
    S("🌿", "Temper mustard seeds, urad dal, chana dal, curry leaves, chilli, and ginger. Add onion and vegetables.",
      B(0, 1, TOKS(["mustard", "dals", "curry leaves", "ginger", "veggies"], 60, step=.35), H("the *tempering*", 380, 160, at=2.0))),
    S("💧", "Add about two and a half cups of hot water, and salt. Bring to a boil.",
      B(0, 1, VS(("rava", "*1 cup*", "", "g"), ("hot water", "*2½ cups*", "", "g"), 60, size=140))),
    S("✅", "Lower the heat. Add rava slowly, stirring continuously. Cover two minutes. Add lemon and coriander.",
      B(0, 1, CHK(["Roast rava", "Hot water", "Add slowly, keep stirring"], 80, step=1.0))),
))

# 12
T.append(topic(
    "simple-veg-pulao", "One-pot vegetable pulao",
    ("🍛", "Veg pulao", "in one pot", "g", "Easy <u>veg pulao</u>", ["whole spices", "veggies", "rice"]),
    "A simple one-pot pulao for lunch or a lunchbox. 🍛\n\n1. Rinse and soak 1 cup basmati rice for 20 minutes. 2. Heat ghee, add whole spices (bay leaf, cinnamon, cloves, cardamom, cumin). 3. Add sliced onion and cook till golden, then ginger-garlic paste. 4. Add mixed vegetables (carrot, beans, peas), the drained rice, salt and about 1.75–2 cups water. 5. Cook covered on low (or 1–2 whistles in a cooker), then rest 5 minutes.",
    "#pulao #vegpulao #lunchbox #onepotmeal #recipes",
    S("🍛", "Need a quick lunchbox meal? One pot vegetable pulao.",
      B(0, 1, EMO("🍛", 60, 220), H("*one-pot* pulao", 400, 160, at=.6))),
    S("🚿", "Rinse and soak a cup of basmati rice, for twenty minutes.",
      B(0, 1, EMO("🚿", 40, 200), H("soak *20 min*", 330, 160, at=.4))),
    S("🌰", "Heat ghee. Add whole spices. Bay leaf, cinnamon, cloves, cardamom, and cumin.",
      B(0, 1, TOKS(["bay leaf", "cinnamon", "cloves", "cardamom", "jeera"], 60, step=.35), H("whole *spices*", 380, 160, at=2.0))),
    S("🥕", "Add sliced onion, then ginger garlic paste, then mixed vegetables, rice, salt, and water.",
      B(0, 1, FLOW([("🧅", "onion"), ("🥕", "veggies"), ("🍚", "rice + water")], 60, step=.6), H("layer it *up*", 520, 160, at=2.0))),
    S("✅", "Cook covered on low, or one or two whistles. Rest five minutes before serving.",
      B(0, 1, CHK(["Soak rice", "Whole spices", "Rest before serving"], 80, step=1.0))),
))

# 13
T.append(topic(
    "green-chutney-that-stays-green", "Green chutney that stays bright green",
    ("🌿", "Green chutney", "that stays green", "g", "Bright <u>green chutney</u>", ["coriander + mint", "lemon", "ice cubes"]),
    "Your green chutney turns dark quickly? A few tricks help. 🌿\n\n1. Blend a big bunch of coriander with a handful of mint leaves, 1–2 green chillies, a small piece of ginger and salt. 2. Add a few roasted peanuts or a spoon of roasted chana for body (optional). 3. Add lemon juice — the acid helps preserve the colour. 4. Use an ice cube or chilled water while blending to stop the blender heating the herbs. 5. Store in an airtight jar in the fridge.",
    "#greenchutney #chutney #indianfood #kitchenhacks #recipes",
    S("🌿", "Your green chutney turns dark within hours? These tricks keep it bright green.",
      B(0, 1, EMO("🌿", 60, 220), H("stay *green*", 400, 170, at=.6))),
    S("🌱", "Blend coriander, mint, green chilli, ginger, and salt.",
      B(0, 1, TILES([("🌿", "coriander"), ("🌱", "mint"), ("🌶️", "chilli")], 60, step=.4), H("the *base*", 440, 170, at=1.4))),
    S("🥜", "Optionally, add a few roasted peanuts, or roasted chana, for body.",
      B(0, 1, EMO("🥜", 40, 200), H("add *body*", 330, 170, at=.4))),
    S("🍋", "Add lemon juice. The acid helps keep the colour. And blend with an ice cube, so the herbs don't heat up.",
      B(0, 1, VS(("trick 1", "*lemon juice*", "", "g"), ("trick 2", "*ice cube*", "", "g"), 60, size=140))),
    S("✅", "Store in an airtight jar, in the fridge.",
      B(0, 1, CHK(["Coriander + mint", "Lemon juice", "Blend with ice"], 80, step=1.0))),
))

# 14
T.append(topic(
    "egg-bhurji-quick", "Egg bhurji, desi style, in 10 minutes",
    ("🍳", "Desi egg", "bhurji", "g", "<u>Egg bhurji</u>", ["masala first", "low heat", "soft eggs"]),
    "Egg bhurji is a quick, protein-rich meal. 🍳\n\n1. Heat oil or butter, add cumin, then 1 chopped onion and green chilli; cook till soft. 2. Add 1 chopped tomato, turmeric, chilli powder and salt; cook till soft. 3. Lower the heat and add 3 beaten eggs. 4. Stir gently and keep moving them — take off the heat while still slightly soft, as they keep cooking. 5. Add coriander and a pinch of garam masala. Serve with pav or toast.",
    "#eggbhurji #eggs #protein #breakfast #recipes",
    S("🍳", "Quick, protein rich, and full of flavour. Desi egg bhurji in ten minutes.",
      B(0, 1, EMO("🍳", 60, 220), H("egg *bhurji*", 400, 170, at=.6))),
    S("🧅", "Heat oil or butter. Add cumin, onion, and green chilli. Then tomato and spices.",
      B(0, 1, FLOW([("🧅", "onion"), ("🍅", "tomato"), ("🌶️", "spices")], 60, step=.6), H("masala *first*", 520, 160, at=2.0))),
    S("🥚", "Lower the heat, and add three beaten eggs.",
      B(0, 1, H("*3 eggs*", 60, 240), LAB("on low heat", 340, at=.6))),
    S("🥄", "Stir gently. Take it off the heat while still slightly soft. It keeps cooking.",
      B(0, 1, VS(("high heat", "^dry & rubbery^", "", "a"), ("low heat", "*soft & creamy*", "", "g"), 60, size=125))),
    S("✅", "Add coriander, and a pinch of garam masala. Serve with pav or toast.",
      B(0, 1, CHK(["Masala first", "Low heat", "Stop while soft"], 80, step=1.0))),
))

# 15
T.append(topic(
    "rajma-tips", "Rajma that's soft and creamy",
    ("🫘", "Soft, creamy", "rajma", "g", "<u>Rajma</u> tips", ["soak overnight", "cook well", "mash a little"]),
    "Hard rajma or a watery gravy? A few tips help. 🫘\n\n1. Soak 1 cup rajma overnight (8+ hours), drain and rinse. 2. Pressure cook with fresh water and salt until completely soft (often 6–8 whistles, or about 15–20 minutes on low after the first whistle) — properly cooking kidney beans is important for safety. 3. Make a masala: onion, ginger-garlic, tomato and spices, cooked until oil separates. 4. Add the rajma with its cooking water. 5. Mash a few beans to thicken, and simmer 10 minutes.",
    "#rajma #rajmachawal #punjabifood #comfortfood #recipes",
    S("🫘", "Rajma still hard, or the gravy too watery? These tips make it soft and creamy.",
      B(0, 1, EMO("🫘", 60, 220), H("soft & *creamy*", 400, 160, at=.6))),
    S("🌙", "Soak a cup of rajma overnight. At least eight hours. Then drain and rinse.",
      B(0, 1, H("*8+ hours*", 60, 220), LAB("soak overnight", 340, at=.6))),
    S("🔔", "Pressure cook with fresh water until completely soft. Proper cooking is important for kidney beans.",
      B(0, 1, VS(("undercooked", "^hard & unsafe^", "", "a"), ("fully cooked", "*soft*", "", "g"), 60, size=130))),
    S("🍅", "Make a masala of onion, ginger garlic, tomato and spices. Cook until the oil separates. Add the rajma.",
      B(0, 1, FLOW([("🧅", "onion"), ("🍅", "tomato"), ("🫘", "rajma")], 60, step=.6), H("the *masala*", 520, 170, at=2.0))),
    S("✅", "Mash a few beans to thicken the gravy, and simmer ten minutes.",
      B(0, 1, CHK(["Soak overnight", "Cook till fully soft", "Mash a few to thicken"], 80, step=1.0))),
))

# 16
T.append(topic(
    "overnight-oats-no-cook", "No-cook overnight oats",
    ("🫙", "Breakfast", "made last night", "g", "<u>Overnight oats</u>", ["oats + milk", "fridge", "toppings"]),
    "Busy mornings? Make breakfast the night before. 🫙\n\n1. In a jar, add ½ cup rolled oats. 2. Add about ½–¾ cup milk (or curd for thicker oats). 3. Add 1 tsp chia seeds (optional) and a little honey or chopped dates. 4. Stir, close and refrigerate overnight. 5. In the morning, top with fruit and nuts. Eat cold, or warm it if you prefer.",
    "#overnightoats #healthybreakfast #mealprep #oats #recipes",
    S("🫙", "No time for breakfast in the morning? Make it the night before. No cooking needed.",
      B(0, 1, EMO("🫙", 60, 220), H("*no-cook* breakfast", 400, 140, at=.6))),
    S("🌾", "In a jar, add half a cup of rolled oats.",
      B(0, 1, H("*½ cup*", 60, 240), LAB("rolled oats", 340, at=.6))),
    S("🥛", "Add milk, or curd for thicker oats. Plus chia seeds, and a little honey or chopped dates.",
      B(0, 1, TILES([("🥛", "milk / curd"), ("⚫", "chia (optional)"), ("🍯", "honey / dates")], 60, step=.4), H("mix it *in*", 440, 160, at=1.4))),
    S("❄️", "Stir, close the jar, and refrigerate overnight.",
      B(0, 1, FLOW([("🥄", "stir"), ("🫙", "close"), ("❄️", "fridge overnight")], 60, step=.6), H("let it *rest*", 520, 160, at=2.0))),
    S("✅", "In the morning, top with fruit and nuts. Eat cold, or warm it up.",
      B(0, 1, CHK(["Oats + milk", "Overnight in fridge", "Top & eat"], 80, step=1.0))),
))

# 17
T.append(topic(
    "crispy-dosa-tips", "Why your dosa isn't crispy",
    ("🥞", "Crispy dosa", "every time", "g", "<u>Crispy dosa</u> tips", ["fermented batter", "hot tawa", "thin spread"]),
    "Soft, thick dosa when you wanted crispy? A few fixes help. 🥞\n\n1. Use well-fermented batter at room temperature, with the right consistency — flowing but not watery. 2. Heat the tawa well; sprinkle water — it should sizzle and evaporate. 3. Wipe with a little oil (using half an onion helps). 4. Pour a ladle in the centre and spread quickly in circles to a thin layer. 5. Drizzle oil around the edges and cook until golden; fold and serve.",
    "#dosa #southindianfood #crispydosa #cookingtips #recipes",
    S("🥞", "Your dosa comes out thick and soft, when you wanted it crispy? Here's what to fix.",
      B(0, 1, EMO("🥞", 60, 220), H("make it *crispy*", 400, 160, at=.6))),
    S("🫙", "Use well fermented batter, at room temperature. Flowing, but not watery.",
      B(0, 1, VS(("too thick", "^soft dosa^", "", "a"), ("flowing", "*crispy dosa*", "", "g"), 60, size=130))),
    S("🔥", "Heat the tawa well. Sprinkle water. It should sizzle, and disappear.",
      B(0, 1, EMO("🔥", 40, 200), H("*hot* tawa", 330, 170, at=.4))),
    S("🧅", "Wipe with a little oil, using half an onion. Then spread the batter quickly, in thin circles.",
      B(0, 1, FLOW([("🧅", "wipe tawa"), ("🥄", "pour centre"), ("🌀", "spread thin")], 60, step=.6), H("spread *thin*", 520, 160, at=2.0))),
    S("✅", "Drizzle oil around the edges, cook until golden, then fold.",
      B(0, 1, CHK(["Fermented batter", "Very hot tawa", "Spread thin"], 80, step=1.0))),
))

# 18
T.append(topic(
    "simple-tomato-soup", "Homemade tomato soup in 20 minutes",
    ("🍅", "Tomato soup,", "homemade", "g", "Easy <u>tomato soup</u>", ["cook", "blend", "season"]),
    "A warm, simple tomato soup. 🍅\n\n1. Heat butter or oil, add 1 chopped onion and 2 cloves garlic; cook till soft. 2. Add 4–5 chopped ripe tomatoes, a small chopped carrot (adds natural sweetness), salt and pepper; cook 5 minutes. 3. Add about 1.5 cups water and simmer 10 minutes. 4. Cool slightly and blend until smooth (strain if you like). 5. Heat again, adjust seasoning, and add a little cream or butter if you like.",
    "#tomatosoup #soup #winterfood #comfortfood #recipes",
    S("🍅", "Cold evening? Make a warm, homemade tomato soup in about twenty minutes.",
      B(0, 1, EMO("🍅", 60, 220), H("homemade *soup*", 400, 160, at=.6))),
    S("🧅", "Heat butter, add onion and garlic, cook till soft.",
      B(0, 1, EMO("🧅", 40, 200), H("onion + *garlic*", 330, 160, at=.4))),
    S("🥕", "Add ripe tomatoes, a small carrot for natural sweetness, salt and pepper.",
      B(0, 1, TILES([("🍅", "4–5 tomatoes"), ("🥕", "1 carrot"), ("🧂", "salt & pepper")], 60, step=.4), H("add the *veg*", 440, 160, at=1.4))),
    S("💧", "Add water, simmer ten minutes. Cool slightly, then blend smooth.",
      B(0, 1, FLOW([("💧", "simmer 10 min"), ("🌀", "blend"), ("🔥", "reheat")], 60, step=.6), H("*blend* smooth", 520, 160, at=2.0))),
    S("✅", "Adjust seasoning, and add a little cream or butter if you like.",
      B(0, 1, CHK(["Onion + garlic", "Tomato + carrot", "Simmer & blend"], 80, step=1.0))),
))

# 19
T.append(topic(
    "chana-salad-lunchbox", "High-protein chana salad for your lunchbox",
    ("🥗", "Protein-packed", "chana salad", "g", "<u>Chana salad</u>", ["boiled chana", "veggies", "lemon dressing"]),
    "A filling, no-fuss lunchbox salad. 🥗\n\n1. Take 1.5 cups boiled chickpeas (kabuli chana) or black chana, drained. 2. Add chopped onion, tomato, cucumber, capsicum and green chilli. 3. Dress with lemon juice, a little olive or mustard oil, salt, pepper, chaat masala and roasted cumin. 4. Add coriander and mint. 5. Pack the dressing separately if making ahead, so the veggies stay crunchy.",
    "#chanasalad #protein #lunchbox #healthyeating #recipes",
    S("🥗", "Need a filling lunchbox meal, with no cooking in the morning? Chana salad.",
      B(0, 1, EMO("🥗", 60, 220), H("*chana* salad", 400, 170, at=.6))),
    S("🫘", "Take one and a half cups of boiled chickpeas, or black chana. Drained.",
      B(0, 1, H("*1½ cups*", 60, 230), LAB("boiled chana", 340, at=.6))),
    S("🥒", "Add chopped onion, tomato, cucumber, capsicum, and green chilli.",
      B(0, 1, TILES([("🧅", "onion"), ("🥒", "cucumber"), ("🫑", "capsicum")], 60, step=.4), H("add *crunch*", 440, 160, at=1.4))),
    S("🍋", "Dress with lemon juice, a little oil, salt, pepper, chaat masala, and roasted cumin.",
      B(0, 1, TOKS(["lemon", "oil", "chaat masala", "jeera"], 60, step=.4), H("the *dressing*", 380, 160, at=1.8))),
    S("✅", "Making ahead? Pack the dressing separately, so the veggies stay crunchy.",
      B(0, 1, CHK(["Boiled chana", "Fresh veggies", "Dressing separate"], 80, step=1.0))),
))

# 20
T.append(topic(
    "perfect-soft-roti-tips", "5 tips for soft rotis",
    ("🫓", "Soft rotis,", "every time", "g", "<u>Soft roti</u> tips", ["soft dough", "rest", "hot tawa"]),
    "Hard rotis? Small changes make a big difference. 🫓\n\n1. Knead a soft dough (softer than you think) with water added little by little; some people add a little oil. 2. Rest the dough, covered, for 15–20 minutes. 3. Roll evenly, using only a little dry flour. 4. Cook on a hot tawa: flip when small bubbles appear, cook the other side, then puff on direct flame or press with a cloth. 5. Brush with ghee and keep in a covered container.",
    "#roti #chapati #indianfood #cookingtips #recipes",
    S("🫓", "Your rotis turn hard, or chewy? Five small changes make a big difference.",
      B(0, 1, EMO("🫓", 60, 220), H("*soft* rotis", 400, 170, at=.6))),
    S("🤲", "One. Knead a soft dough. Softer than you think. Add water little by little.",
      B(0, 1, H("1. *Soft dough*", 60, 180), LAB("add water slowly", 300, at=.6))),
    S("⏳", "Two. Rest the dough, covered, for fifteen to twenty minutes. Three. Roll evenly, with little dry flour.",
      B(0, 1, VS(("2. rest", "*15–20 min*", "covered", "g"), ("3. roll", "*evenly*", "little flour", "g"), 60, size=130))),
    S("🔥", "Four. Use a hot tawa. Flip when small bubbles appear. Then puff it up.",
      B(0, 1, FLOW([("🫓", "bubbles"), ("🔄", "flip"), ("🎈", "puff")], 60, step=.6), H("4. *hot tawa*", 520, 170, at=2.0))),
    S("✅", "Five. Brush with ghee, and keep them in a covered container.",
      B(0, 1, CHK(["Soft dough", "Rest it", "Hot tawa", "Cover after"], 80, step=.8))),
))

# 21
T.append(topic(
    "batch-cook-sunday-prep", "Sunday prep that makes weekday cooking easy",
    ("🗓️", "1 hour Sunday", "= easy week", "g", "<u>Weekly meal prep</u>", ["chop", "pastes", "boil & store"]),
    "Spend about an hour on Sunday and weekday cooking becomes much faster. 🗓️\n\nIdeas: chop onions and store in airtight boxes for a couple of days, make ginger-garlic paste, boil a batch of chana or rajma and refrigerate, knead roti dough for 2 days, wash and dry greens, and make a chutney. Store everything in clean airtight containers in the fridge, and use cooked food within about 2–3 days.",
    "#mealprep #sundayprep #cookingtips #busylife #recipes",
    S("🗓️", "Coming home tired, and cooking feels like a mountain? One hour on Sunday can change that.",
      B(0, 1, EMO("🗓️", 60, 220), H("*1 hour* on Sunday", 400, 150, at=.6))),
    S("🔪", "Chop onions, and store them in airtight boxes. Make ginger garlic paste.",
      B(0, 1, TILES([("🧅", "chopped onions"), ("🫚", "ginger-garlic"), ("🌿", "washed greens")], 60, step=.4), H("*prep* ahead", 440, 160, at=1.4))),
    S("🫘", "Boil a batch of chana or rajma. Knead roti dough for two days. Make a chutney.",
      B(0, 1, FLOW([("🫘", "boil pulses"), ("🫓", "knead dough"), ("🌿", "chutney")], 60, step=.6), H("*batch* it", 520, 170, at=2.0))),
    S("❄️", "Store in clean airtight containers in the fridge. Use cooked food within about two to three days.",
      B(0, 1, VS(("weekday cooking", "*15 min*", "with prep", "g"), ("without prep", "^45 min^", "", "a"), 60, size=140))),
    S("✅", "A little prep, a much easier week.",
      B(0, 1, CHK(["Chop & store", "Boil pulses", "Use within 2–3 days"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
