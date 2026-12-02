"""Learn AI Daily — AI Explained Simply: 21 hand-written reels, midnight-purple theme.

Core AI concepts in plain language. Avoids topics already covered in earlier series (tokens, hallucination,
context window, RAG, agents, training ChatGPT). Documented facts only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="midnight-purple", header="LEARN AI DAILY · AI EXPLAINED", end_tag="AI, EXPLAINED",
              end_line="Follow Learn AI Daily to understand AI, one idea a day.")
CTA_TAGS = "#learnai #ai #aiexplained"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


T = []

# 1
T.append(topic(
    "what-is-a-neural-network", "What is a neural network, really?",
    ("🧠", "A neural network", "is just maths", "g", "<u>Neural networks</u> explained", ["neurons", "weights", "layers"]),
    "\"Neural network\" sounds like a brain. It's really layers of simple maths. 🧠\n\nEach artificial neuron takes some numbers in, multiplies each by a \"weight\", adds them up and passes the result on. Neurons are stacked in layers. During training, the weights are adjusted bit by bit until the network's outputs get good. Stack enough layers and you get \"deep learning\".",
    "#neuralnetwork #deeplearning #machinelearning #ai #techexplained",
    S("🧠", "Neural network sounds like a digital brain. It's really just layers of simple maths.",
      B(0, 1, EMO("🧠", 60, 220), H("just *maths*", 400, 160, at=.6))),
    S("🔢", "Each artificial neuron takes in some numbers, multiplies each by a weight, adds them up, and passes the result on.",
      B(0, 1, FLOW([("🔢", "numbers in"), ("✖️", "× weights, add"), ("➡️", "pass it on")], 60, step=.6), H("one *neuron*", 520, 160, at=2.0))),
    S("🧱", "Neurons are stacked in layers. Input layer, hidden layers, output layer.",
      B(0, 1, TOKS(["input", "→ hidden", "→ hidden", "→ output"], 60, step=.4), H("*layers*", 360, 170, at=1.8))),
    S("🎛️", "During training, the weights are nudged bit by bit, millions of times, until the outputs get good.",
      B(0, 1, LAB("error during training", 20), BARS([("Start", 90, "r"), ("Halfway", 45, "a"), ("Trained", 10, "g")], 100, show=False), H("weights get *tuned*", 520, 140, at=1.4))),
    S("🏗️", "Stack many layers, and you get deep learning. That's the deep in deep learning.",
      B(0, 1, CHK(["Neuron = weighted sum", "Stacked in layers", "Training tunes weights"], 80, step=1.0))),
))

# 2
T.append(topic(
    "machine-learning-vs-programming", "Machine learning vs normal programming",
    ("💻", "Rules in, answers out?", "ML flips it", "g", "<u>Machine learning</u> vs coding", ["rules", "examples", "learned rules"]),
    "What's the actual difference between machine learning and normal programming? 💻\n\nIn traditional programming, a human writes the rules and the computer applies them. In machine learning, you give the computer lots of examples with the right answers, and it works out the rules itself. That's why ML is great for things too fuzzy to write rules for — like recognising a cat in a photo.",
    "#machinelearning #programming #ai #coding #techexplained",
    S("💻", "Machine learning and normal programming. What's actually different? It's one simple flip.",
      B(0, 1, EMO("💻", 60, 220), H("one simple *flip*", 400, 150, at=.6))),
    S("📝", "In normal programming, a human writes the rules. If temperature is above thirty, turn on the fan.",
      B(0, 1, FLOW([("📝", "human rules"), ("💾", "+ data"), ("✅", "answers")], 60, step=.6), H("*rules* in", 520, 160, at=2.0))),
    S("🖼️", "In machine learning, you give the computer lots of examples, with the right answers.",
      B(0, 1, FLOW([("🖼️", "examples"), ("✅", "+ answers"), ("🧠", "learned rules")], 60, step=.6), H("*examples* in", 520, 160, at=2.0))),
    S("🐈", "It works out the rules itself. Great for things too fuzzy to write rules for, like spotting a cat in a photo.",
      B(0, 1, VS(("easy to write rules", "*code it*", "tax maths", "g"), ("too fuzzy", "*learn it*", "cats, voices", "g"), 60, size=140))),
    S("✅", "So, programming: rules in, answers out. Machine learning: examples in, rules out.",
      B(0, 1, CHK(["Programming: write rules", "ML: learn from examples", "Best for fuzzy problems"], 80, step=1.0))),
))

# 3
T.append(topic(
    "training-vs-inference", "Training vs inference: the two lives of an AI model",
    ("🏋️", "Training once,", "answering millions", "g", "<u>Training</u> vs <u>inference</u>", ["learn", "use", "costs"]),
    "Every AI model has two phases: training and inference. 🏋️\n\nTraining is when the model learns — processing huge datasets on many powerful chips, often for weeks, adjusting its parameters. Inference is when you use it: your question goes in, an answer comes out, with the parameters frozen. Training happens once (or occasionally); inference happens every time anyone uses it.",
    "#ai #machinelearning #llm #techexplained #datascience",
    S("🏋️", "Every AI model lives two lives. First it learns. Then it works. They're called training and inference.",
      B(0, 1, VS(("life 1", "*training*", "learning", "g"), ("life 2", "*inference*", "answering", "g"), 60, size=110))),
    S("📚", "Training is the learning phase. The model processes huge amounts of data, adjusting its parameters.",
      B(0, 1, FLOW([("📚", "huge dataset"), ("🖥️", "many chips"), ("🎛️", "adjust parameters")], 60, step=.6), H("*training*", 520, 160, at=2.0))),
    S("⏳", "For big models, this can take weeks, on thousands of powerful chips. It's very expensive.",
      B(0, 1, EMO("⏳", 40, 200), H("*weeks* of compute", 330, 150, at=.4))),
    S("💬", "Inference is when you use it. Your question goes in, an answer comes out. The parameters stay frozen.",
      B(0, 1, FLOW([("💬", "your question"), ("🧊", "frozen model"), ("✍️", "answer")], 60, step=.6), H("*inference*", 520, 160, at=2.0))),
    S("🔁", "Training happens once, or occasionally. Inference happens every single time anyone uses the AI.",
      B(0, 1, CHK(["Training: learn once", "Inference: answer often", "Both cost compute"], 80, step=1.0))),
))

# 4
T.append(topic(
    "what-are-ai-parameters", "What does '70 billion parameters' mean?",
    ("🎛️", "70 billion", "parameters?", "g", "What <u>parameters</u> are", ["numbers", "knobs", "model file"]),
    "When people say a model has \"70 billion parameters\", what does that mean? 🎛️\n\nParameters are the numbers inside a model — mostly the weights connecting its neurons — that get tuned during training. Think of them as knobs. A trained AI model is essentially a giant file of these numbers. More parameters can mean more capacity, but data quality and training matter just as much.",
    "#ai #llm #machinelearning #parameters #techexplained",
    S("🎛️", "Seventy billion parameters. You hear numbers like this all the time with AI. What are they?",
      B(0, 1, NUM(0, 70, 60, " billion", label="parameters", size=230, dur=1.0), H("but *what* are they?", 420, 140, at=1.4))),
    S("🔢", "Parameters are the numbers inside a model. Mostly the weights connecting its neurons.",
      B(0, 1, TERM(["0.0213  -1.402  0.887", "-0.006  0.391  -2.115", "… billions more"], 60, title="model weights"), H("just *numbers*", 420, 150, at=2.0))),
    S("🎚️", "Think of them as knobs. During training, each knob is turned slightly, again and again, until the model works well.",
      B(0, 1, EMO("🎚️", 40, 200), H("billions of *knobs*", 330, 150, at=.4))),
    S("💾", "A trained AI model is basically a giant file full of these numbers.",
      B(0, 1, VS(("an AI model", "*a file*", "", "g"), ("inside", "*numbers*", "parameters", "g"), 60, size=160))),
    S("⚖️", "More parameters can mean more capacity. But data quality and training matter just as much. Bigger isn't automatically better.",
      B(0, 1, CHK(["Parameters = numbers", "Tuned in training", "Bigger ≠ always better"], 80, step=1.0))),
))

# 5
T.append(topic(
    "what-are-embeddings", "How AI turns meaning into numbers",
    ("📍", "King − man + woman", "≈ queen", "g", "What are <u>embeddings</u>?", ["meaning as numbers", "similar = close", "search"]),
    "How does AI understand that \"happy\" and \"joyful\" mean similar things? 📍\n\nIt turns words (or sentences, images) into lists of numbers called embeddings — like coordinates on a map of meaning. Similar meanings land close together. A famous 2013 example (word2vec) showed that king − man + woman lands near queen. Embeddings power search, recommendations and chatting with your documents.",
    "#embeddings #ai #machinelearning #nlp #techexplained",
    S("📍", "How does AI know that happy and joyful mean almost the same thing? It puts them on a map.",
      B(0, 1, EMO("🗺️", 60, 220), H("a *map* of meaning", 400, 140, at=.6))),
    S("🔢", "It turns each word, sentence or image into a list of numbers, called an embedding. Like coordinates.",
      B(0, 1, TERM(["happy  → [0.82, 0.11, -0.40, …]", "joyful → [0.79, 0.14, -0.37, …]"], 60, title="embeddings"), H("meaning as *numbers*", 420, 130, at=2.0))),
    S("📏", "Similar meanings land close together on this map. Different meanings land far apart.",
      B(0, 1, VS(("happy · joyful", "*close*", "similar", "g"), ("happy · tractor", "^far^", "unrelated", "a"), 60, size=150))),
    S("👑", "A famous twenty thirteen example showed: king, minus man, plus woman, lands near queen.",
      B(0, 1, TOKS(["👑 king", "− 👨 man", "+ 👩 woman", "≈ 👸 queen"], 60, step=.5), H("maths on *meaning*", 380, 140, at=2.2))),
    S("🔍", "Embeddings power search, recommendations, and chatting with your own documents.",
      B(0, 1, CHK(["Meaning → numbers", "Similar = close", "Powers search & recs"], 80, step=1.0))),
))

# 6
T.append(topic(
    "why-ai-needs-gpus", "Why AI runs on GPUs, not CPUs",
    ("🎮", "Why does AI need", "gaming chips?", "g", "Why AI uses <u>GPUs</u>", ["parallel", "matrix maths", "thousands of cores"]),
    "Why does AI run on GPUs — chips originally made for gaming graphics? 🎮\n\nAI mostly does one kind of maths: multiplying huge grids of numbers (matrices). A CPU has a handful of powerful cores that work through tasks step by step. A GPU has thousands of simpler cores that can do many multiplications at the same time. That parallel power is exactly what training and running AI needs.",
    "#gpu #ai #nvidia #hardware #techexplained",
    S("🎮", "The chips powering today's AI were originally designed to draw video game graphics. Why?",
      B(0, 1, EMO("🎮", 60, 220), H("*gaming* chips?", 400, 150, at=.6))),
    S("🔢", "AI mostly does one kind of maths, over and over. Multiplying huge grids of numbers, called matrices.",
      B(0, 1, DOTS(10, 5, 60, at=.2), H("*matrix* maths", 360, 150, at=1.4))),
    S("🧠", "A CPU has a handful of powerful cores. Great at complex tasks, one step after another.",
      B(0, 1, VS(("CPU", "^few cores^", "smart, sequential", "a"), ("GPU", "*thousands*", "simple, parallel", "g"), 60, size=105))),
    S("⚡", "A GPU has thousands of simpler cores, doing many multiplications at exactly the same time. Just like drawing millions of pixels.",
      B(0, 1, SCATTER("⚡", [[120, 60], [260, 140], [400, 50], [540, 150], [680, 60], [820, 140], [330, 260], [610, 260]], 40, size=60), H("all at *once*", 400, 150, at=1.2))),
    S("✅", "That parallel power is exactly what training and running AI needs. Which is why GPUs are in such demand.",
      B(0, 1, CHK(["AI = matrix maths", "GPUs = parallel", "Huge demand"], 80, step=1.0))),
))

# 7
T.append(topic(
    "three-types-of-machine-learning", "The 3 ways machines learn",
    ("🎓", "3 ways", "machines learn", "g", "Types of <u>machine learning</u>", ["supervised", "unsupervised", "reinforcement"]),
    "There are three main ways machines learn. 🎓\n\nSupervised learning: learn from labelled examples, like photos tagged \"cat\" or \"dog\". Unsupervised learning: find patterns in unlabelled data, like grouping similar customers. Reinforcement learning: learn by trial and error with rewards, like an AI playing a game and getting points for winning.",
    "#machinelearning #ai #datascience #reinforcementlearning #techexplained",
    S("🎓", "Machines can learn in three main ways. Once you know them, AI news makes much more sense.",
      B(0, 1, EMO("🎓", 60, 220), H("*three* ways", 400, 160, at=.6))),
    S("🏷️", "One, supervised learning. Learn from labelled examples. Thousands of photos, each tagged cat or dog.",
      B(0, 1, H("1 · *SUPERVISED*", 60, 140), TOKS(["🐈 cat", "🐕 dog", "🐈 cat"], 260, step=.4, at=.4))),
    S("🧩", "Two, unsupervised learning. No labels. Find patterns on its own, like grouping similar customers.",
      B(0, 1, H("2 · *UNSUPERVISED*", 60, 140), LAB("finds groups by itself", 260, at=.4))),
    S("🎮", "Three, reinforcement learning. Learn by trial and error, with rewards. Like an AI playing a game, and getting points for winning.",
      B(0, 1, H("3 · *REINFORCEMENT*", 60, 130), FLOW([("🎮", "try"), ("🏆", "reward"), ("🔁", "improve")], 260, step=.6, at=.4))),
    S("✅", "Labels, patterns, and rewards. Most AI you use mixes all three.",
      B(0, 1, CHK(["Supervised: labels", "Unsupervised: patterns", "Reinforcement: rewards"], 80, step=1.0))),
))

# 8
T.append(topic(
    "what-is-overfitting", "When AI memorises instead of learning",
    ("📝", "Memorising ≠", "learning", "a", "What is <u>overfitting</u>?", ["memorise", "new data", "test set"]),
    "Ever crammed answers for an exam and then failed a slightly different question? AI does that too. 📝\n\nOverfitting is when a model learns its training examples too precisely — including the noise — so it performs brilliantly on data it has seen but poorly on new data. To catch it, engineers keep a separate \"test set\" the model never trains on, and check it does well there too.",
    "#machinelearning #ai #datascience #overfitting #techexplained",
    S("📝", "A student memorises last year's answers, then fails when the questions change slightly. AI can do the same.",
      B(0, 1, EMO("📝", 60, 220), H("memorised, not *learned*", 400, 120, at=.6))),
    S("🧠", "It's called overfitting. The model learns its training examples too precisely, including random noise.",
      B(0, 1, H("*overfitting*", 60, 200), LAB("learns the noise too", 330, at=.6))),
    S("📊", "Result: brilliant on data it has already seen. Poor on new data.",
      B(0, 1, LAB("accuracy", 20), BARS([("Training data", 99, "g"), ("New data", 55, "r")], 100, show=False), H("the *gap* gives it away", 420, 120, at=1.4))),
    S("🧪", "To catch it, engineers keep a separate test set, that the model never trains on.",
      B(0, 1, VS(("training set", "*learn*", "", "g"), ("test set", "^check^", "never seen", "a"), 60, size=170))),
    S("✅", "A good model does well on both. That means it actually learned the pattern, not the answers.",
      B(0, 1, CHK(["Memorising ≠ learning", "Test on unseen data", "Look for the gap"], 80, step=1.0))),
))

# 9
T.append(topic(
    "how-bias-gets-into-ai", "How bias gets into AI",
    ("⚖️", "Can AI be", "biased?", "a", "How <u>AI bias</u> happens", ["training data", "Gender Shades", "testing"]),
    "Can a machine be biased? Yes — if its data is. ⚖️\n\nAI learns patterns from training data, so if that data under-represents some groups or reflects past unfairness, the model can repeat it. The 2018 \"Gender Shades\" study by Joy Buolamwini and Timnit Gebru found some commercial face-analysis systems were much less accurate for darker-skinned women. Diverse data and testing across groups help reduce this.",
    "#aibias #ethics #ai #responsibleai #techexplained",
    S("⚖️", "A computer can't have opinions. So how can AI be biased? It learns from us.",
      B(0, 1, EMO("⚖️", 60, 220), H("it *learns* from us", 400, 140, at=.6))),
    S("📚", "AI learns patterns from training data. If the data under represents some groups, the model learns less about them.",
      B(0, 1, FLOW([("📚", "skewed data"), ("🧠", "model learns"), ("⚠️", "skewed results")], 60, step=.6), H("bias *in*, bias *out*", 520, 130, at=2.0))),
    S("🔬", "A twenty eighteen study called Gender Shades tested commercial face analysis systems.",
      B(0, 1, H("*Gender Shades*", 60, 170), LAB("buolamwini & gebru · 2018", 300, at=.6))),
    S("📊", "Some were much less accurate for darker skinned women than for lighter skinned men.",
      B(0, 1, LAB("error rate (illustrative)", 20), BARS([("Lighter-skinned men", 5, "g"), ("Darker-skinned women", 60, "r")], 100, show=False), H("a *big* gap", 520, 150, at=1.4))),
    S("✅", "Fixes include more diverse data, and testing accuracy across different groups before launch.",
      B(0, 1, CHK(["Diverse training data", "Test across groups", "Keep humans in the loop"], 80, step=1.0))),
))

# 10
T.append(topic(
    "what-is-a-transformer", "The 2017 paper behind ChatGPT",
    ("📄", "The 2017 paper", "behind ChatGPT", "g", "<u>Transformers</u> & attention", ["Google 2017", "attention", "the T in GPT"]),
    "The \"T\" in ChatGPT stands for Transformer — an idea from a 2017 Google research paper titled \"Attention Is All You Need\". 📄\n\nThe key trick is \"attention\": when processing a word, the model looks at all the other words at once and decides which ones matter most for its meaning. In \"The animal didn't cross the road because it was tired\", attention helps link \"it\" to \"animal\". Transformers also train efficiently in parallel.",
    "#transformer #ai #chatgpt #deeplearning #techexplained",
    S("📄", "Almost every modern AI chatbot is built on an idea from one research paper, published in twenty seventeen.",
      B(0, 1, EMO("📄", 60, 220), H("one *paper*", 400, 160, at=.6))),
    S("🔤", "The paper, by Google researchers, was titled Attention Is All You Need. It introduced the Transformer.",
      B(0, 1, CARD('<div class="lab">google · 2017</div><div style="margin-top:10px;font-weight:700">Attention Is All You Need</div>', 60),
        H("the *Transformer*", 460, 150, at=1.4))),
    S("👀", "The key trick is attention. For each word, the model looks at every other word, and decides which matter most.",
      B(0, 1, TOKS(["The", "animal", "didn't", "cross", "…", "it", "was", "tired"], 60, step=.2), H("*attention*", 380, 170, at=2.0))),
    S("🔗", "In, the animal didn't cross the road because it was tired, attention links it, to animal.",
      B(0, 1, VS(("the word", "*it*", "", "g"), ("refers to", "*animal*", "not road", "g"), 60, size=170))),
    S("🤖", "Transformers also train efficiently, in parallel. That's the T in GPT. Generative Pre trained Transformer.",
      B(0, 1, CHK(["Google, 2017", "Attention mechanism", "The T in GPT"], 80, step=1.0))),
))

# 11
T.append(topic(
    "what-is-ai-temperature", "What 'temperature' means in AI",
    ("🌡️", "AI has a", "creativity dial", "g", "AI <u>temperature</u> explained", ["randomness", "low = focused", "high = creative"]),
    "AI models have a setting called \"temperature\" — and it has nothing to do with heat. 🌡️\n\nWhen a model picks its next word, it has probabilities for many options. Low temperature makes it pick the most likely words, so answers are focused and repeatable. High temperature lets it pick less likely words more often, so answers become more varied and creative — but also more likely to wander off. Developers can set it in the API.",
    "#ai #llm #chatgpt #promptengineering #techexplained",
    S("🌡️", "AI models have a setting called temperature. It has nothing to do with heat. It's a creativity dial.",
      B(0, 1, EMO("🌡️", 60, 220), H("a *creativity* dial", 400, 140, at=.6))),
    S("🎲", "When the model picks its next word, it has probabilities for many options.",
      B(0, 1, LAB("next word after 'The sky is'", 20), BARS([("blue", 70, "g"), ("clear", 20, "a"), ("singing", 2, "a")], 100, show=False), H("*options* with odds", 520, 130, at=1.4))),
    S("🧊", "Low temperature: it almost always picks the most likely word. Focused and repeatable.",
      B(0, 1, BUB("low temp", "The sky is blue.", 60, typed=False), H("*predictable*", 420, 160, at=1.0))),
    S("🔥", "High temperature: it picks less likely words more often. More creative, but more likely to wander off.",
      B(0, 1, BUB("high temp", "The sky is singing in violet whispers…", 60, typed=False), H("*creative*", 420, 160, at=1.0))),
    S("🎛️", "Developers set it in the API. Low for facts and code, higher for stories and brainstorming.",
      B(0, 1, CHK(["Low: facts & code", "High: ideas & stories", "Set by developers"], 80, step=1.0))),
))

# 12
T.append(topic(
    "narrow-ai-vs-agi", "What is AGI, and do we have it?",
    ("🤖", "Narrow AI vs", "AGI", "g", "What is <u>AGI</u>?", ["narrow AI", "general AI", "debated"]),
    "Is today's AI \"AGI\"? 🤖\n\nMost AI so far is narrow — built to do specific tasks, like recognising faces or translating text. AGI, artificial general intelligence, usually means AI that could learn and do almost any intellectual task a human can, across domains. Today's chatbots are more general than older AI, but there's no agreed definition of AGI, and experts strongly disagree on whether, or when, it will arrive.",
    "#agi #ai #artificialintelligence #future #techexplained",
    S("🤖", "You keep hearing about AGI. What does it actually mean, and do we have it?",
      B(0, 1, EMO("🤖", 60, 220), H("what is *AGI*?", 400, 160, at=.6))),
    S("🎯", "Most AI so far is narrow AI. Built to do specific tasks, like recognising faces, or recommending videos.",
      B(0, 1, TILES([("🙂", "face unlock"), ("🎬", "video picks"), ("🌐", "translation")], 60, step=.4), H("*narrow* AI", 440, 160, at=1.4))),
    S("🌍", "AGI, artificial general intelligence, usually means AI that could learn almost any intellectual task a human can.",
      B(0, 1, VS(("narrow AI", "^one job^", "", "a"), ("AGI", "*any task*", "human-level, general", "g"), 60, size=150))),
    S("📈", "Today's chatbots are much more general than older AI. They can write, code, and explain many topics.",
      B(0, 1, EMO("📈", 40, 200), H("*more* general", 330, 150, at=.4))),
    S("🤔", "But there's no agreed definition of AGI. And experts strongly disagree on whether, or when, it'll arrive.",
      B(0, 1, CHK(["Narrow: one task", "AGI: any task", "Still hotly debated"], 80, step=1.0))),
))

# 13
T.append(topic(
    "what-is-the-turing-test", "What is the Turing test?",
    ("🗣️", "Can a machine", "fool you?", "g", "The <u>Turing test</u>", ["1950", "imitation game", "limits"]),
    "In 1950, mathematician Alan Turing proposed a simple test for machine intelligence. 🗣️\n\nIn his \"imitation game\", a person chats by text with a hidden human and a hidden machine. If they can't reliably tell which is the machine, the machine passes. Today's chatbots can often sound very human, which has made many researchers argue the test alone isn't enough to measure intelligence.",
    "#turingtest #alanturing #ai #history #techexplained",
    S("🗣️", "In nineteen fifty, Alan Turing asked a big question. Can machines think? Then he proposed a test.",
      B(0, 1, H("*1950*", 60, 260), LAB("alan turing's question", 360, at=.6))),
    S("💬", "A person chats by text with two hidden partners. One is a human. One is a machine.",
      B(0, 1, VS(("hidden A", "*👤?*", "", "g"), ("hidden B", "*🤖?*", "", "g"), 60))),
    S("🎭", "If the person can't reliably tell which is the machine, the machine passes. Turing called it the imitation game.",
      B(0, 1, H("the *imitation game*", 60, 150), LAB("can it pass as human?", 270, at=.6))),
    S("🤖", "Today's chatbots can often sound very human in conversation.",
      B(0, 1, BUB("chatbot", "Honestly, Mondays are the worst 😅", 60, typed=False), H("sounds *human*", 420, 150, at=1.0))),
    S("🤔", "So many researchers argue the test alone isn't enough. Sounding human isn't the same as understanding.",
      B(0, 1, CHK(["Turing, 1950", "Text conversation test", "Not enough on its own"], 80, step=1.0))),
))

# 14
T.append(topic(
    "how-computer-vision-sees", "How AI sees an image",
    ("👁️", "How does AI", "see a photo?", "g", "How <u>computer vision</u> works", ["pixels", "edges → shapes", "labels"]),
    "To AI, a photo is just a grid of numbers. 👁️\n\nEach pixel is stored as numbers for red, green and blue. Vision models pass this grid through layers: early layers detect simple things like edges and colours, middle layers combine them into shapes like eyes or wheels, and later layers recognise whole objects. Trained on millions of labelled images, the model learns which patterns mean \"cat\" or \"car\".",
    "#computervision #ai #deeplearning #images #techexplained",
    S("👁️", "You see a cat. AI sees millions of numbers. Here's how it gets from one to the other.",
      B(0, 1, EMO("🐈", 60, 220), H("cat, or *numbers*?", 400, 140, at=.6))),
    S("🔢", "Each pixel is stored as three numbers. How much red, green and blue.",
      B(0, 1, TERM(["pixel (0,0): R 212  G 180  B 140", "pixel (0,1): R 208  G 177  B 133", "… millions more"], 60, title="your photo"), H("a grid of *numbers*", 420, 130, at=2.0))),
    S("〰️", "Early layers of a vision model detect simple things. Edges, lines and colours.",
      B(0, 1, FLOW([("〰️", "edges"), ("🔺", "shapes"), ("🐈", "objects")], 60, step=.6), H("layer by *layer*", 520, 150, at=2.0))),
    S("👀", "Middle layers combine them into parts, like eyes, ears or wheels. Later layers recognise whole objects.",
      B(0, 1, TOKS(["edges", "→ eyes, ears", "→ cat face", "→ 🐈 cat"], 60, step=.5), H("simple to *complex*", 380, 140, at=2.2))),
    S("🏷️", "Trained on millions of labelled images, the model learns which patterns mean cat, car, or face.",
      B(0, 1, CHK(["Pixels = numbers", "Edges → shapes → objects", "Learned from examples"], 80, step=1.0))),
))

# 15
T.append(topic(
    "what-is-fine-tuning", "What is fine-tuning an AI model?",
    ("🎯", "A generalist", "becomes a specialist", "g", "What is <u>fine-tuning</u>?", ["base model", "your examples", "specialist"]),
    "How do companies make a general AI model good at their specific job? Often, by fine-tuning. 🎯\n\nYou start with a pre-trained \"base\" model that already knows language broadly, then train it a bit more on a smaller set of examples for your task — like support replies in your company's style, or medical note summaries. It's much cheaper than training from scratch. For many uses, good prompts or retrieval are enough, so fine-tuning isn't always needed.",
    "#finetuning #ai #llm #machinelearning #techexplained",
    S("🎯", "How does a general AI model become an expert in one company's job? Often, through fine tuning.",
      B(0, 1, VS(("before", "^generalist^", "", "a"), ("after", "*specialist*", "", "g"), 60, size=105))),
    S("📚", "You start with a pre trained base model. It already knows language broadly.",
      B(0, 1, EMO("📚", 40, 200), H("a *base* model", 330, 150, at=.4))),
    S("🎓", "Then you train it a little more, on a smaller set of examples for your task. Like support replies in your company's style.",
      B(0, 1, FLOW([("🧠", "base model"), ("📝", "your examples"), ("🎯", "specialist")], 60, step=.6), H("*extra* training", 520, 150, at=2.0))),
    S("💰", "It's far cheaper than training a model from scratch.",
      B(0, 1, LAB("cost (illustrative)", 20), BARS([("Train from scratch", 100, "r"), ("Fine-tune", 8, "g")], 100, show=False), H("*much* cheaper", 420, 150, at=1.4))),
    S("🤔", "But for many uses, good prompts, or connecting it to your documents, is enough. Fine tuning isn't always needed.",
      B(0, 1, CHK(["Start from a base model", "Train on your examples", "Try prompts first"], 80, step=1.0))),
))

# 16
T.append(topic(
    "open-vs-closed-ai-models", "Open vs closed AI models",
    ("🔓", "Open model or", "closed model?", "g", "<u>Open-weight</u> vs closed AI", ["download", "API only", "trade-offs"]),
    "What's the difference between \"open\" and \"closed\" AI models? 🔓\n\nWith closed models, you can only use the AI through the company's app or API; the model's weights stay private. With open-weight models, the trained weights are published so anyone can download and run them on their own hardware and customise them (licences vary). Open gives control and privacy; closed often gives convenience and top performance. Both have safety trade-offs.",
    "#opensource #ai #llm #machinelearning #techexplained",
    S("🔓", "Some AI models you can download and run yourself. Others you can only use online. What's the difference?",
      B(0, 1, VS(("closed", "^🔒^", "use via app/API", "a"), ("open-weight", "*🔓*", "download & run", "g"), 60))),
    S("🔒", "Closed models are used only through the company's app or API. The model weights stay private.",
      B(0, 1, FLOW([("👤", "you"), ("🌐", "company API"), ("🔒", "private model")], 60, step=.6), H("*closed*", 520, 170, at=2.0))),
    S("💾", "Open weight models publish the trained weights. Anyone can download them, run them on their own hardware, and customise them.",
      B(0, 1, FLOW([("💾", "download weights"), ("🖥️", "your computer"), ("🛠️", "customise")], 60, step=.6), H("*open*", 520, 170, at=2.0))),
    S("⚖️", "Open gives control and privacy. Closed often gives convenience and top performance. Licences vary.",
      B(0, 1, TILES([("🛠️", "control"), ("🔒", "privacy"), ("⚡", "convenience")], 60, step=.4), H("the *trade-offs*", 440, 150, at=1.4))),
    S("🛡️", "Both approaches come with safety trade-offs, and it's an active debate in AI.",
      B(0, 1, CHK(["Closed: API only", "Open: download weights", "Check the licence"], 80, step=1.0))),
))

# 17
T.append(topic(
    "what-is-multimodal-ai", "What does 'multimodal AI' mean?",
    ("🖼️", "AI that sees,", "hears and reads", "g", "What is <u>multimodal AI</u>?", ["text", "images", "audio"]),
    "\"Multimodal\" AI just means AI that works with more than one type of data. 🖼️\n\nInstead of only text, multimodal models can take in images, audio, and sometimes video — and respond in different forms too. You can show it a photo of your fridge and ask for a recipe, or talk to it out loud. Under the hood, different inputs are converted into a shared numeric representation the model can reason over.",
    "#multimodal #ai #llm #computervision #techexplained",
    S("🖼️", "You show the AI a photo of your fridge, and ask what to cook. That's multimodal AI.",
      B(0, 1, BUB("you", "📷 [photo of fridge] What can I cook with this?", 60, color="m", typed=False), H("*multimodal*", 420, 160, at=1.2))),
    S("🔀", "Multimodal just means more than one mode, or type of data.",
      B(0, 1, TILES([("📝", "text"), ("🖼️", "images"), ("🎙️", "audio"), ("🎬", "video")], 60, step=.4, size=210))),
    S("🧠", "Under the hood, each input is converted into numbers, into a shared space the model can reason over together.",
      B(0, 1, FLOW([("🖼️", "image"), ("🔢", "shared numbers"), ("🧠", "one model")], 60, step=.6), H("a *shared* language", 520, 130, at=2.0))),
    S("💬", "So it can read a chart, describe a photo, listen to your voice, and reply in text or speech.",
      B(0, 1, EMO("💬", 40, 200), H("see, hear, *reply*", 330, 150, at=.4))),
    S("⚠️", "Like any AI, it can still misread things. Double check important details in images and charts.",
      B(0, 1, CHK(["More than text", "Shared representation", "Still double-check"], 80, step=1.0))),
))

# 18
T.append(topic(
    "content-credentials-ai-labels", "How to tell if an image was made by AI",
    ("🏷️", "Was this photo", "made by AI?", "g", "<u>Content credentials</u>", ["C2PA", "metadata", "not perfect"]),
    "How can you tell if an image was made or edited with AI? 🏷️\n\nA growing standard called C2PA \"Content Credentials\" lets cameras, apps and AI tools attach a tamper-evident record of how an image was made and edited. Some platforms show labels like \"Made with AI\". It's not perfect: metadata can be stripped by screenshots, so look for other clues and check the original source.",
    "#ai #deepfake #c2pa #medialiteracy #techexplained",
    S("🏷️", "Real photo, or AI generated? It's getting harder to tell by eye. So the industry is building labels.",
      B(0, 1, VS(("real photo", "*📷?*", "", "g"), ("AI image", "*🤖?*", "", "g"), 60))),
    S("📜", "A standard called C two P A, or Content Credentials, attaches a record of how an image was made and edited.",
      B(0, 1, H("*Content Credentials*", 60, 150), LAB("c2pa standard", 270, at=.6))),
    S("🔐", "Cameras, editing apps and AI tools can add it. It's designed to be tamper evident.",
      B(0, 1, FLOW([("📷", "made"), ("✂️", "edited"), ("📜", "recorded")], 60, step=.6), H("a *history* file", 520, 150, at=2.0))),
    S("📱", "Some platforms read it, and show labels like, made with AI.",
      B(0, 1, BUB("label", "ⓘ Made with AI", 60, typed=False), H("*visible* labels", 420, 150, at=1.0))),
    S("⚠️", "Not perfect though. Screenshots can strip the record. So check the original source, and look for other clues.",
      B(0, 1, CHK(["Look for AI labels", "Check the source", "Screenshots strip data"], 80, step=1.0))),
))

# 19
T.append(topic(
    "moravecs-paradox", "Why robots find easy things hard",
    ("🤖", "AI beats chess champions", "but can't fold laundry", "g", "<u>Moravec's paradox</u>", ["hard = easy", "easy = hard", "evolution"]),
    "Why can AI beat world champions at chess, but robots still struggle to fold laundry? 🤖\n\nThis is Moravec's paradox, named after robotics researcher Hans Moravec in the 1980s: tasks that feel hard to humans, like maths and chess, are often easy for computers, while things we find effortless — seeing, walking, grabbing soft objects — are very hard for machines. Our brains had millions of years of evolution to master those everyday skills.",
    "#robotics #ai #moravecsparadox #technology #techexplained",
    S("🤖", "AI can beat the world chess champion. But a robot still struggles to fold your laundry. Why?",
      B(0, 1, VS(("chess", "*easy*", "for AI", "g"), ("laundry", "^hard^", "for robots", "a"), 60, size=170))),
    S("🔄", "It's called Moravec's paradox, after robotics researcher Hans Moravec, in the nineteen eighties.",
      B(0, 1, H("*Moravec's* paradox", 60, 150), LAB("hans moravec · 1980s", 270, at=.6))),
    S("🧮", "Things that feel hard to humans, like maths and chess, are often easy for computers. Clear rules, pure calculation.",
      B(0, 1, TILES([("🧮", "maths"), ("♟️", "chess"), ("📊", "spreadsheets")], 60, step=.4), H("hard for us, *easy* for AI", 440, 120, at=1.4))),
    S("👕", "But things we find effortless, like seeing, walking, and grabbing soft objects, are very hard for machines.",
      B(0, 1, TILES([("👀", "seeing"), ("🚶", "walking"), ("👕", "folding")], 60, step=.4), H("easy for us, *hard* for AI", 440, 120, at=1.4))),
    S("🧬", "Why? Our brains had millions of years of evolution to master those everyday skills.",
      B(0, 1, CHK(["Chess: easy for AI", "Laundry: hard for robots", "Evolution's head start"], 80, step=1.0))),
))

# 20
T.append(topic(
    "what-is-synthetic-data", "Training AI on fake data?",
    ("🧪", "Training AI on", "made-up data?", "g", "What is <u>synthetic data</u>?", ["generated", "privacy", "rare cases"]),
    "Some AI is trained partly on data that was made up — on purpose. 🧪\n\nSynthetic data is artificially generated data that mimics real data's patterns. It's useful when real data is scarce, expensive or private: simulated road scenes to train self-driving systems on rare situations, or realistic but fake records to protect people's privacy. The risk: if it's not realistic enough, models learn the wrong lessons — so it's usually mixed with real data.",
    "#syntheticdata #ai #machinelearning #privacy #techexplained",
    S("🧪", "Some AI is trained on data that never actually happened. On purpose. It's called synthetic data.",
      B(0, 1, EMO("🧪", 60, 220), H("*synthetic* data", 400, 150, at=.6))),
    S("🎨", "Synthetic data is artificially generated, to mimic the patterns of real data.",
      B(0, 1, VS(("real data", "*collected*", "", "g"), ("synthetic", "*generated*", "same patterns", "g"), 60, size=105))),
    S("🚗", "It's useful for rare situations. Like simulated road scenes, to train self driving systems on accidents that rarely happen.",
      B(0, 1, EMO("🚗", 40, 200), H("practise the *rare* cases", 330, 120, at=.4))),
    S("🔒", "And for privacy. Realistic, but fake records, so real people's data isn't exposed.",
      B(0, 1, TILES([("🧩", "rare cases"), ("🔒", "privacy"), ("💰", "cheaper")], 60, step=.4), H("why use it", 440, 150, at=1.4))),
    S("⚠️", "The risk: if it isn't realistic, models learn the wrong lessons. So it's usually mixed with real data.",
      B(0, 1, CHK(["Generated on purpose", "Great for rare cases", "Mix with real data"], 80, step=1.0))),
))

# 21
T.append(topic(
    "adversarial-examples-fool-ai", "How tiny changes can fool AI",
    ("🐼", "A panda becomes", "a gibbon?", "a", "<u>Adversarial examples</u>", ["invisible noise", "2014 study", "robustness"]),
    "A few invisible pixel changes can make AI see something completely different. 🐼\n\nIn a famous 2014 paper by Ian Goodfellow and colleagues, adding carefully designed, nearly invisible noise to a photo of a panda made an image classifier label it a gibbon with high confidence. These \"adversarial examples\" show AI doesn't see the way we do. Researchers work on making models more robust, especially for safety-critical uses.",
    "#ai #machinelearning #adversarial #aisafety #techexplained",
    S("🐼", "To you, it's clearly a panda. Change a few pixels in a way you can't even see, and AI says gibbon.",
      B(0, 1, VS(("you see", "*🐼*", "panda", "g"), ("AI sees", "^🐒^", "gibbon?!", "a"), 60))),
    S("📄", "This comes from a famous twenty fourteen paper by Ian Goodfellow and colleagues.",
      B(0, 1, EMO("📄", 40, 200), H("Goodfellow et al., *2014*", 330, 130, at=.4))),
    S("✨", "They added carefully designed, nearly invisible noise to the image. The classifier became highly confident it was a gibbon.",
      B(0, 1, TOKS(["🐼 panda", "+ tiny noise", "= 🐒 'gibbon'"], 60, step=.5), H("invisible *noise*", 380, 150, at=2.0))),
    S("👁️", "These are called adversarial examples. They show AI doesn't see the way we do.",
      B(0, 1, H("*adversarial*|examples", 60, 160), LAB("tiny changes, big mistakes", 420, at=.6))),
    S("🛡️", "Researchers work on making models more robust, especially for safety critical uses like self driving cars.",
      B(0, 1, CHK(["Invisible changes", "Confident mistakes", "Robustness research"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
