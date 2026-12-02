"""Learn AI Daily — week 3: how AI apps and gaming apps work (flows + architecture). 21 hand-written reels.

Same rules as topics_21.py: well-documented facts only, illustrative bars use show=False.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

CTA_TAGS = "#learnai #techexplained #howitworks"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes))


T = []

# ============================== AI APPS ==============================

# 1
T.append(topic(
    "what-happens-when-you-message-chatgpt", "What happens when you hit send on ChatGPT",
    ("💬", "You hit send.", "Here's the journey", "g", "Inside an <u>AI app</u> request", ["servers", "GPUs", "streaming"]),
    "You hit send on ChatGPT. What happens in the next second? 💬\n\nYour message travels to the company's servers, gets added to your conversation history, and goes to a model running on powerful GPUs. The model predicts the reply one token at a time, and each piece is streamed back to your screen.\n\nThat's why answers appear word by word.",
    "#chatgpt #ai #systemdesign #llm #softwarearchitecture #cloud",
    S("💬", "You type a question into ChatGPT and hit send. Here's the journey your message takes in about a second.",
      B(0, 1, BUB("you", "Explain black holes in one line", 60, color="m", typed=False), H("the *journey*", 420, 160, at=.8))),
    S("🌐", "First, your message travels over the internet to the company's servers, along with your recent chat history.",
      B(0, 1, FLOW([("📱", "your app"), ("🌐", "internet"), ("🏢", "servers")], 60, step=.6), H("+ your chat *history*", 520, 120, at=2.0))),
    S("🧮", "There it's turned into tokens and sent to a model running on powerful GPUs in a data center.",
      B(0, 1, TOKS(["Explain", "black", "holes"], 40), FLOW([("🔢", "tokens"), ("🧠", "model"), ("🖥️", "GPUs")], 260, step=.6, at=.6),
        H("running on *GPUs*", 620, 120, at=2.4))),
    S("🔁", "The model predicts the reply one token at a time. Each new token is added, and it predicts the next.",
      B(0, 1, TOKS(["A", "black", "hole", "is", "…"], 60, step=.4), H("one *token* at a time", 380, 130, at=2.2))),
    S("📲", "Each token is streamed straight back to your screen as soon as it's ready. That's why the answer appears word by word.",
      B(0, 1, FLOW([("🖥️", "GPU"), ("📡", "stream"), ("📱", "your screen")], 60, step=.6), H("that's why it *types*", 520, 120, at=2.0))),
))

# 2
T.append(topic(
    "how-ai-apps-search-the-web", "How AI apps answer with fresh info",
    ("🔎", "AI doesn't know today.", "So it searches first", "g", "Meet <u>RAG</u>: retrieve, then answer", ["search", "context", "sources"]),
    "An AI model's knowledge stops at its training date. So how does it answer about today? 🔎\n\nApps use a trick called RAG — retrieval augmented generation. They search first, paste the best results into the prompt, and the model answers from that text, often with sources.\n\nAlways click the sources for anything important.",
    "#rag #ai #chatgpt #perplexity #llm #systemdesign",
    S("📅", "An AI model only knows what was in its training data. So how can it answer questions about today?",
      B(0, 1, EMO("📅", 60, 220), H("training has a|*cut-off date*", 380, 140, at=.4))),
    S("🔎", "Many AI apps search first. Your question becomes a web or database search, and the best results are fetched.",
      B(0, 1, FLOW([("❓", "question"), ("🔎", "search"), ("📄", "top results")], 60, step=.7), H("search *first*", 520, 150, at=2.2))),
    S("📋", "Those results are pasted into the prompt, right next to your question. The model reads them like notes.",
      B(0, 1, CARD('<div class="lab">prompt</div><div style="margin-top:10px">📄 result 1 …<br>📄 result 2 …<br>❓ your question</div>', 60),
        H("results go *in the prompt*", 460, 110, at=1.4))),
    S("✍️", "Then it writes the answer based on that text, often with links to the sources. This is called RAG.",
      B(0, .55, H("*RAG*", 120, 240), LAB("retrieval augmented generation", 380, at=.4)),
      B(.55, 1, BUB("answer", "Here's what changed today… [1] [2]", 60, typed=False), H("with *sources*", 420, 140, at=.8))),
    S("👆", "Tip: always open the sources for anything important. The answer is only as good as what it found.",
      B(0, 1, CHK(["Open the sources", "Check the dates", "Compare two results"], 80, step=1.0))),
))

# 3
T.append(topic(
    "how-ai-chats-with-your-documents", "How AI chats with your own documents",
    ("📚", "How AI reads", "your 500-page PDF", "g", "<u>Embeddings</u> + vector search", ["chunks", "embeddings", "vector DB"]),
    "Upload a huge PDF and ask a question — the AI finds the right page in seconds. 📚\n\nThe document is split into chunks, each chunk is turned into an embedding (a list of numbers that captures its meaning) and stored in a vector database. Your question is turned into numbers too, and the closest chunks are given to the model.\n\nThat's how \"chat with your docs\" apps work.",
    "#ai #embeddings #vectordatabase #rag #llm #softwarearchitecture",
    S("📚", "You upload a five hundred page PDF and ask a question. The AI finds the right part in seconds. How?",
      B(0, 1, NUM(0, 500, 60, " pages", size=200, dur=1.2), H("found in *seconds*", 400, 140, at=1.2))),
    S("✂️", "First, the document is cut into small chunks, a few paragraphs each.",
      B(0, 1, DOTS(10, 5, 60, color="g", cell=70), H("cut into *chunks*", 480, 150, at=1.0))),
    S("🔢", "Each chunk is turned into an embedding: a long list of numbers that captures its meaning, and stored in a vector database.",
      B(0, 1, FLOW([("📄", "chunk"), ("🔢", "embedding"), ("🗄️", "vector DB")], 60, step=.7), TERM(["[0.12, -0.83, 0.44, … ]"], 400, at=2.0, title="meaning as numbers"))),
    S("🧲", "Your question becomes numbers too. The database finds the chunks whose numbers are closest in meaning.",
      B(0, 1, LAB("closest in meaning", 20), BARS([("Chunk 42", 94, "g"), ("Chunk 7", 81, "g"), ("Chunk 310", 12, "r")], 100, show=False),
        H("closest *meaning* wins", 470, 120, at=1.4))),
    S("✍️", "Only those few chunks go to the model, which writes the answer. That's how chat with your docs apps work.",
      B(0, 1, FLOW([("🧲", "top chunks"), ("🧠", "model"), ("💬", "answer")], 60, step=.6), H("only the *relevant* parts", 520, 110, at=2.0))),
))

# 4
T.append(topic(
    "how-ai-agents-use-tools", "How AI agents actually do things",
    ("🤖", "AI agents don't click.", "They call tools", "g", "The <u>agent loop</u> explained", ["think", "call tool", "repeat"]),
    "How does an AI agent book, search or send things for you? 🤖\n\nThe model can't click buttons itself. It writes a structured request like \"call weather(city=Mumbai)\". The app runs that tool, sends the result back, and the model decides the next step — looping until the task is done.\n\nThat loop is what makes it an agent.",
    "#aiagents #ai #functioncalling #llm #automation #softwarearchitecture",
    S("🤖", "When an AI agent books a meeting or searches the web, it isn't clicking buttons. It's calling tools.",
      B(0, 1, EMO("🤖", 60, 220), STAMP("no clicking", 280, 330, at=.6), H("it *calls tools*", 600, 140, at=1.2))),
    S("📝", "The model writes a structured request, like: call the weather tool, with the city set to Mumbai.",
      B(0, 1, TERM(['{ "tool": "weather",', '  "city": "Mumbai" }'], 60, title="model output"), H("a tool *request*", 420, 140, at=2.0))),
    S("⚙️", "The app runs that tool for real, and sends the result back to the model.",
      B(0, 1, FLOW([("🧠", "model asks"), ("⚙️", "app runs it"), ("📨", "result back")], 60, step=.7), H("the *app* does it", 520, 140, at=2.2))),
    S("🔁", "The model reads the result and decides the next step. Another tool, or the final answer. It loops until the job is done.",
      B(0, 1, FLOW([("🧠", "think"), ("⚙️", "tool"), ("🔁", "repeat")], 40, step=.6), H("the *agent loop*", 420, 150, at=2.0))),
    S("🛡️", "That's why good agents ask before doing anything risky, like paying or deleting.",
      B(0, 1, CHK(["Ask before paying", "Ask before deleting", "Show what it did"], 80, step=1.0))),
))

# 5
T.append(topic(
    "inside-an-ai-image-app", "Inside an AI image app",
    ("🎨", "Your prompt passes", "4 stages to become art", "g", "The <u>image app</u> pipeline", ["text encoder", "diffusion", "upscale"]),
    "Type a prompt, get an image. Behind the scenes there's a whole pipeline. 🎨\n\n1) A text encoder turns your words into numbers. 2) A diffusion model turns random noise into an image, step by step, guided by those numbers. 3) An upscaler adds detail. 4) Safety filters check the prompt and the result.\n\nAll in a few seconds on GPUs.",
    "#aiart #midjourney #stablediffusion #generativeai #systemdesign #ai",
    S("🎨", "You type a prompt and get an image. Behind that button is a pipeline with four stages.",
      B(0, 1, BUB("prompt", "a cat astronaut, watercolor", 60, typed=False), H("*4* stages", 420, 180, at=.8))),
    S("🔤", "Stage one, a text encoder turns your words into numbers that capture what you mean.",
      B(0, 1, LAB("stage 1 · text encoder", 20), TOKS(["cat", "astronaut", "watercolor"], 90), H("words → *numbers*", 380, 140, at=1.4))),
    S("🌫️", "Stage two, a diffusion model starts from random noise and removes it step by step, guided by those numbers.",
      B(0, 1, LAB("stage 2 · diffusion", 20), DOTS(16, 6, 90, color="m", cell=44), H("noise → *image*", 480, 150, at=1.4))),
    S("🔍", "Stage three, an upscaler enlarges the image and adds fine detail.",
      B(0, 1, LAB("stage 3 · upscaler", 20), NUM(512, 2048, 100, " px", size=200, dur=1.2), H("sharper *details*", 420, 140, at=1.2))),
    S("🛡️", "Stage four, safety filters check both your prompt and the final image before you see it. All four stages run on GPUs in just a few seconds.",
      B(0, 1, FLOW([("📝", "prompt check"), ("🖼️", "image check"), ("✅", "delivered")], 60, step=.6), H("checked *twice*", 520, 150, at=2.0))),
))

# 6
T.append(topic(
    "how-ai-voice-chat-works", "How you can talk with an AI out loud",
    ("🎙️", "Talking to AI used", "3 separate models", "g", "How <u>voice mode</u> works", ["speech to text", "LLM", "text to speech"]),
    "How does voice chat with an AI work? 🎙️\n\nThe classic pipeline uses three models: speech-to-text turns your voice into words, a language model writes a reply, and text-to-speech reads it out. Newer speech-to-speech models handle audio directly in one model, which cuts the delay and keeps tone.\n\nThat's why newer voice modes feel more natural.",
    "#voiceai #chatgpt #ai #speechrecognition #texttospeech #llm",
    S("🎙️", "When you talk out loud with an AI, the classic setup is actually three different models working in a chain.",
      B(0, 1, EMO("🎙️", 60, 220), H("*3* models", 400, 180, at=.4))),
    S("📝", "First, speech to text turns your voice into written words.",
      B(0, 1, WAVE(40, "your voice", amp=55, color="g"), H("↓", 300, 120, at=.8, color="g"), BUB("", "what's the weather tomorrow", 450, typed=True, at=1.0))),
    S("🧠", "Second, a language model reads those words and writes a reply.",
      B(0, 1, FLOW([("📝", "your words"), ("🧠", "LLM"), ("💬", "reply text")], 60, step=.6), H("*thinks* in text", 520, 140, at=2.0))),
    S("🔊", "Third, text to speech turns that reply into a voice. Each handoff adds a little delay.",
      B(0, 1, FLOW([("💬", "reply"), ("🔊", "TTS"), ("👂", "you hear")], 60, step=.6), H("each step adds ^delay^", 520, 120, at=2.0))),
    S("⚡", "Newer speech to speech models handle audio directly in one model. Less delay, and they can hear your tone. That's why newer voice modes feel so much more natural.",
      B(0, 1, VS(("old", "^3^", "models chained", "a"), ("new", "*1*", "model, audio in & out", "g"), 60))),
))

# 7
T.append(topic(
    "how-ai-apps-block-harmful-content", "How AI apps filter harmful requests",
    ("🛡️", "Your prompt is checked", "before AI sees it", "g", "AI <u>safety layers</u>", ["input check", "model rules", "output check"]),
    "Ever had an AI refuse a request? That's not one decision — it's layers. 🛡️\n\nMany AI apps run safety checks on your prompt before it reaches the model, the model itself is trained to decline harmful requests, and the output can be checked again before you see it.\n\nLayers catch what a single check would miss.",
    "#aisafety #ai #chatgpt #contentmoderation #trustandsafety #llm",
    S("🛡️", "When an AI app refuses a request, it's usually not one decision. There are several safety layers.",
      B(0, 1, BUB("ai", "Sorry, I can't help with that.", 60, typed=False), H("not one check —|*layers*", 400, 140, at=.8))),
    S("1️⃣", "Layer one, your prompt can be checked by a separate classifier before it ever reaches the model.",
      B(0, 1, FLOW([("📝", "prompt"), ("🔍", "classifier"), ("🧠", "model")], 60, step=.6), H("checked *before*", 520, 140, at=2.0))),
    S("2️⃣", "Layer two, the model itself is trained to recognise harmful requests and decline them.",
      B(0, 1, EMO("🧠", 40, 200), H("trained to|*say no*", 330, 150, at=.4))),
    S("3️⃣", "Layer three, the reply can be checked again before it's shown to you.",
      B(0, 1, FLOW([("🧠", "reply"), ("🔍", "check again"), ("📱", "you")], 60, step=.6), H("checked *after*", 520, 140, at=2.0))),
    S("🧀", "Each layer has holes, like Swiss cheese slices. Stacked together, far fewer bad things get through. No single check has to be perfect.",
      B(0, 1, TILES([("🧀", "layer 1"), ("🧀", "layer 2"), ("🧀", "layer 3")], 60, step=.4), H("stacked = *safer*", 440, 140, at=1.4))),
))

# 8
T.append(topic(
    "how-on-device-ai-works", "How AI runs on your phone without internet",
    ("📱", "Some AI runs", "without internet", "g", "How <u>on-device AI</u> works", ["small models", "NPU", "privacy"]),
    "Some AI features work in airplane mode. How? 📱\n\nPhones now have a dedicated AI chip (often called an NPU) that runs smaller, compressed models right on the device. Your data doesn't have to leave the phone, and responses don't wait for the internet. Bigger tasks can still go to the cloud.\n\nSmall model, local; big model, cloud.",
    "#ondeviceai #ai #npu #smartphone #privacy #apple",
    S("✈️", "Some AI features on your phone still work in airplane mode. So where is the AI running?",
      B(0, 1, EMO("✈️", 60, 220), H("no internet,|*still works*", 380, 140, at=.4))),
    S("🧩", "Phones now have a dedicated AI chip, often called an NPU, built to run neural networks efficiently.",
      B(0, 1, TILES([("🧠", "CPU"), ("🎮", "GPU"), ("⚡", "NPU", "g")], 60, step=.4), H("a chip *for AI*", 440, 140, at=1.4))),
    S("🗜️", "It runs smaller, compressed models that fit in the phone's memory.",
      B(0, 1, VS(("cloud model", "^huge^", "data center GPUs", "a"), ("phone model", "*small*", "fits in memory", "g"), 60, size=150))),
    S("🔒", "Your data can stay on the phone, and answers don't wait for a network. Faster, and more private.",
      B(0, 1, CHK(["Data stays on device", "No network wait", "Works offline"], 80, step=1.0))),
    S("☁️", "Harder tasks can still be sent to bigger models in the cloud. Small and local, or big and remote.",
      B(0, 1, FLOW([("📱", "easy task"), ("🔀", "router"), ("☁️", "hard task")], 60, step=.6), H("small *local*, big *cloud*", 520, 110, at=2.0))),
))

# 9
T.append(topic(
    "how-ai-coding-assistants-work", "How AI coding assistants see your code",
    ("👨‍💻", "Your AI code assistant", "reads more than one line", "g", "How <u>code completion</u> works", ["context", "model", "suggestion"]),
    "How does an AI coding assistant know what you're about to type? 👨‍💻\n\nIt gathers context — the code around your cursor, other open files, function names — packs it into a prompt, and a model predicts the most likely next lines. It's still next-token prediction, just on code.\n\nAlways read the suggestion before you hit Tab.",
    "#coding #githubcopilot #ai #programming #developer #softwareengineering",
    S("👨‍💻", "You start typing a function and the AI finishes it. How does it know what you want?",
      B(0, 1, TERM(["function isEven(n) {", "  return n % 2 === 0;  ← AI"], 60, title="editor"), H("how does it *know*?", 420, 130, at=2.4))),
    S("📂", "First it gathers context. The code around your cursor, other open files, and the names you've used.",
      B(0, 1, TILES([("📍", "near cursor"), ("📂", "open files"), ("🏷️", "names")], 60, step=.5), H("gathers *context*", 440, 140, at=1.6))),
    S("📦", "That context is packed into a prompt and sent to a model trained on lots of code.",
      B(0, 1, FLOW([("📂", "context"), ("📦", "prompt"), ("🧠", "code model")], 60, step=.6), H("packed into a *prompt*", 520, 120, at=2.0))),
    S("🔮", "The model predicts the most likely next lines. It's the same next token trick, just on code.",
      B(0, 1, TOKS(["return", "n", "%", "2"], 60, last="=== 0"), H("next token, *on code*", 380, 130, at=1.4))),
    S("👀", "Likely isn't the same as correct. Read every suggestion before you press tab.",
      B(0, 1, CHK(["Read before Tab", "Run your tests", "Watch for old APIs"], 80, step=1.0))),
))

# 10
T.append(topic(
    "why-ai-apps-cost-so-much-to-run", "Why AI apps are expensive to run",
    ("💸", "Every AI answer", "costs real money", "a", "The <u>economics</u> of AI apps", ["GPUs", "tokens", "caching"]),
    "Every answer an AI app gives you costs the company real money. 💸\n\nModels run on expensive GPUs, and cost grows with the number of tokens read and written. That's why apps limit messages, use smaller models for easy questions, and cache repeated work.\n\nLong prompts aren't free — even when they're free for you.",
    "#ai #llm #startups #cloudcomputing #gpu #saas",
    S("💸", "Every time an AI app answers you, it costs the company real money. Here's where it goes.",
      B(0, 1, EMO("💸", 60, 220), H("every answer|*costs money*", 380, 140, at=.4))),
    S("🖥️", "The model runs on expensive GPUs, which are rented or bought and use a lot of electricity.",
      B(0, 1, TILES([("🖥️", "GPUs"), ("⚡", "electricity"), ("❄️", "cooling")], 60, step=.4), H("*hardware* bill", 440, 140, at=1.4))),
    S("🔢", "The cost grows with tokens. Every token it reads and every token it writes adds up.",
      B(0, 1, LAB("cost per request", 20), BARS([("Short question", 10, "g"), ("Long chat", 55, "a"), ("Huge document", 95, "r")], 100, show=False),
        H("more tokens = *more cost*", 520, 110, at=1.4))),
    S("🔀", "So apps route easy questions to smaller, cheaper models, and save the big model for hard ones.",
      B(0, 1, FLOW([("❓", "question"), ("🔀", "router"), ("🧠", "right-sized model")], 60, step=.6), H("*right-size* the model", 520, 120, at=2.0))),
    S("🗃️", "They also cache repeated work, and limit how many messages you can send. That's the business behind your free chat.",
      B(0, 1, CHK(["Caching repeated work", "Message limits", "Smaller models first"], 80, step=1.0))),
))

# ============================== GAMING APPS ==============================

# 11
T.append(topic(
    "how-a-game-draws-60-frames", "How a game draws 60 frames a second",
    ("🎮", "Your game rebuilds", "the world 60× a second", "g", "Inside the <u>game loop</u>", ["input", "update", "render"]),
    "At 60 FPS, your game has about 16.7 milliseconds to do everything for each frame. 🎮\n\nEvery frame runs the game loop: read your input, update the world (physics, AI, scores), then render the picture. Miss the deadline and you feel a stutter.\n\nThat's why settings like shadows and resolution change your FPS.",
    "#gamedev #gaming #fps #gameengine #unity #unrealengine",
    S("🎮", "At sixty frames per second, your game rebuilds its entire world sixty times every second.",
      B(0, 1, NUM(0, 60, 60, " FPS", size=240, dur=1.0), H("the whole world,|*every frame*", 420, 130, at=1.2))),
    S("⏱️", "That gives it about sixteen point seven milliseconds per frame to do everything.",
      B(0, 1, NUM(0, 16.7, 60, " ms", dec=1, label="per frame", size=240, dur=1.2, color="a"), H("to do *everything*", 420, 140, at=1.4))),
    S("🔁", "Each frame runs the game loop. Read your input, update the world, then draw the picture.",
      B(0, 1, FLOW([("🕹️", "input"), ("🌍", "update"), ("🖼️", "render")], 60, step=.6), H("the *game loop*", 520, 150, at=2.0))),
    S("🧮", "Update means physics, enemy AI, collisions and scores. Render means turning that world into pixels.",
      B(0, 1, TILES([("🏀", "physics"), ("👾", "enemy AI"), ("💥", "collisions")], 60, step=.4), H("then *pixels*", 440, 150, at=1.6))),
    S("🐢", "Miss the deadline and the frame comes late. That's the stutter you feel. Lowering shadows or resolution gives every frame more breathing room.",
      B(0, 1, LAB("frame time", 20), BARS([("Smooth", 60, "g"), ("Too slow", 100, "r")], 100, show=False), H("late frame = ~stutter~", 420, 120, at=1.4))),
))

# 12
T.append(topic(
    "how-gpus-draw-3d-worlds", "How your GPU draws a 3D world",
    ("🔺", "Every 3D game is", "made of triangles", "g", "How a <u>GPU</u> draws a frame", ["vertices", "pixels", "shaders"]),
    "Every character and building in a 3D game is made of triangles. 🔺\n\nThe GPU positions millions of triangle corners (vertices) for the camera, figures out which pixels each triangle covers, then runs small programs called shaders to colour every pixel with light, shadow and texture.\n\nThousands of GPU cores do this in parallel, every frame.",
    "#gpu #gaming #3dgraphics #gamedev #nvidia #rendering",
    S("🔺", "Every character, car and building in a 3D game is made of tiny triangles.",
      B(0, 1, SCATTER("🔺", [[200, 40], [360, 120], [520, 30], [680, 140], [840, 50], [280, 260], [600, 280], [760, 240]], 40, size=90),
        H("all *triangles*", 480, 150, at=1.4))),
    S("📐", "First, the GPU moves the corners of millions of triangles to where they should appear for the camera.",
      B(0, 1, FLOW([("🔺", "corners"), ("🎥", "camera view"), ("📐", "positioned")], 60, step=.6), H("*millions* of corners", 520, 120, at=2.0))),
    S("🟩", "Next, it works out which screen pixels each triangle covers.",
      B(0, 1, DOTS(16, 7, 60, color="g", cell=50, odd=(3, 8)), H("triangles → *pixels*", 480, 130, at=1.2))),
    S("🎨", "Then tiny programs called shaders colour every pixel, adding texture, light and shadow.",
      B(0, 1, TILES([("🧱", "texture"), ("💡", "light"), ("🌑", "shadow")], 60, step=.4), H("*shaders* paint it", 440, 140, at=1.4))),
    S("⚡", "Thousands of GPU cores do this at the same time, for millions of pixels, many times a second. A single 4K frame has over eight million pixels to paint.",
      B(0, 1, NUM(0, 8.3, 60, " million", dec=1, label="pixels in one 4K frame", size=170, dur=1.2), H("all *in parallel*", 420, 140, at=1.4))),
))

# 13
T.append(topic(
    "how-online-games-stay-in-sync", "How online games keep everyone in sync",
    ("🌐", "100 players. 1 match.", "How is it in sync?", "g", "The <u>game server</u> is the boss", ["server", "tick rate", "prediction"]),
    "In an online match, everyone sees (almost) the same world. How? 🌐\n\nMost competitive games use an authoritative server: your game sends your inputs, the server simulates the real match many times a second (its tick rate), and sends everyone the result. Your game predicts your own movement so it feels instant.\n\nThe server always has the final say.",
    "#gaming #multiplayer #gamedev #netcode #esports #systemdesign",
    S("🌐", "In an online match, dozens of players see the same world in real time. Here's how games pull that off.",
      B(0, 1, SCATTER("🎮", [[160, 60], [380, 20], [600, 90], [820, 30], [270, 230], [500, 260], [740, 210]], 40, size=90),
        H("one shared *world*", 480, 140, at=1.4))),
    S("👑", "Most competitive games use an authoritative server. It runs the real match, and it has the final say.",
      B(0, 1, EMO("👑", 40, 200), H("the server|is the *boss*", 330, 150, at=.4))),
    S("🕹️", "Your game doesn't send where you are. It sends your inputs, like move left or shoot.",
      B(0, 1, FLOW([("🕹️", "your inputs"), ("🌐", "internet"), ("🖥️", "server")], 60, step=.6), H("inputs, *not positions*", 520, 120, at=2.0))),
    S("⏱️", "The server updates the world many times a second, called the tick rate. Some shooters run a hundred and twenty eight ticks.",
      B(0, 1, NUM(0, 128, 40, "", label="ticks per second (some shooters)", size=240, dur=1.2), H("the *tick rate*", 420, 140, at=1.4))),
    S("🔮", "To feel instant, your game predicts your own movement, then quietly corrects if the server disagrees.",
      B(0, 1, VS(("your screen", "*predicts*", "feels instant", "g"), ("server", "^corrects^", "final answer", "a"), 60, size=120))),
))

# 14
T.append(topic(
    "what-ping-really-means", "What your ping actually means",
    ("📶", "Ping isn't your", "internet speed", "a", "What <u>lag</u> really is", ["round trip", "milliseconds", "distance"]),
    "Ping isn't your internet speed. It's how long a message takes to go to the game server and back. 📶\n\nIt's measured in milliseconds. Distance matters (light in fibre still takes time), so does Wi-Fi interference and busy networks. Fast download speed won't fix high ping.\n\nPick the closest server region and use a cable if you can.",
    "#gaming #ping #lag #esports #pcgaming #networking",
    S("📶", "Your ping isn't your internet speed. It's a time. How long a message takes to reach the game server and come back.",
      B(0, 1, FLOW([("🎮", "you"), ("🖥️", "server"), ("🎮", "back")], 60, step=.6), H("a *round trip*", 520, 150, at=2.0))),
    S("⏱️", "It's measured in milliseconds. Twenty is great. A hundred and fifty, and you start to feel it.",
      B(0, 1, LAB("ping", 20), BARS([("20 ms", 15, "g"), ("60 ms", 40, "a"), ("150 ms", 100, "r")], 100, show=False), H("lower is *better*", 420, 140, at=1.4))),
    S("🌍", "Distance matters. Even at the speed of light, crossing an ocean and back takes real time.",
      B(0, 1, EMO("🌍", 40, 200), H("distance = *delay*", 330, 140, at=.4), H("_even at light speed_", 560, 90, at=1.0))),
    S("📡", "Wi-Fi interference and busy home networks add delay too. A faster download plan won't fix that.",
      B(0, 1, TILES([("📡", "Wi-Fi noise"), ("📺", "busy network"), ("🗺️", "far server")], 60, step=.4), STAMP("not speed", 300, 330, at=1.6))),
    S("✅", "Fix it: choose the closest server region, and use a cable instead of Wi-Fi when you can.",
      B(0, 1, CHK(["Closest server region", "Ethernet cable", "Pause big downloads"], 80, step=1.0))),
))

# 15
T.append(topic(
    "how-matchmaking-works", "How games pick your teammates",
    ("⚖️", "Every match you play", "is a math problem", "g", "How <u>matchmaking</u> works", ["skill rating", "ping", "wait time"]),
    "Every time you hit \"Find match\", a system is solving a puzzle. ⚖️\n\nMatchmaking uses a hidden skill rating — many are based on ideas from the chess Elo system — that goes up when you win and down when you lose. It balances skill, ping and wait time to build fair-ish teams.\n\nThe longer you wait, the more it relaxes the rules.",
    "#gaming #matchmaking #elo #esports #gamedev #competitivegaming",
    S("⚖️", "When you press find match, the game is solving a puzzle. Who should play with whom?",
      B(0, 1, BUB("", "🔎 Finding match… 0:42", 60, typed=False), H("a *puzzle*", 420, 170, at=.8))),
    S("📈", "Most games give you a hidden skill rating. Many are based on ideas from the chess Elo system.",
      B(0, 1, NUM(1000, 1520, 60, "", label="your hidden rating", size=240, dur=1.4), H("inspired by *chess Elo*", 420, 120, at=1.4))),
    S("🏆", "Beat a stronger team and your rating jumps. Lose to a weaker team and it drops more.",
      B(0, 1, VS(("beat stronger", "*+25*", "big gain", "g"), ("lose to weaker", "~-25~", "big drop", "r"), 60, size=200))),
    S("🧩", "The matchmaker balances skill, ping and wait time, to build teams that are roughly even.",
      B(0, 1, TILES([("📊", "skill"), ("📶", "ping"), ("⏳", "wait time")], 60, step=.4), H("balance *all three*", 440, 140, at=1.4))),
    S("⏳", "The longer you wait, the more it relaxes the rules. That's why late night matches can feel unfair.",
      B(0, 1, LAB("allowed skill gap", 20), BARS([("0:30 wait", 20, "g"), ("2:00 wait", 55, "a"), ("5:00 wait", 90, "r")], 100, show=False),
        H("long wait = *looser* match", 520, 110, at=1.4))),
))

# 16
T.append(topic(
    "how-anti-cheat-works", "How games catch cheaters",
    ("🕵️", "How games catch", "cheaters", "r", "Inside <u>anti-cheat</u>", ["server checks", "client scans", "behaviour"]),
    "Aimbots and wallhacks are a constant fight. How do games catch them? 🕵️\n\nServers reject impossible actions (like moving too fast). Anti-cheat software on your PC looks for programs that tamper with the game — some, like Riot's Vanguard, run at the deepest kernel level. Behaviour analysis flags inhuman aim.\n\nAnd bans often come in delayed waves, so cheat makers can't tell what got caught.",
    "#anticheat #gaming #esports #valorant #cybersecurity #gamedev",
    S("🕵️", "Aimbots, wallhacks, speed hacks. Here's how games fight back.",
      B(0, 1, TILES([("🎯", "aimbot"), ("👻", "wallhack"), ("💨", "speed hack")], 60, step=.4), H("the *fight back*", 440, 140, at=1.4))),
    S("🖥️", "First, the server checks everything. Move faster than possible or shoot through a wall, and the action is rejected.",
      B(0, 1, TERM(["player moved 40 m in 0.1 s", "✗ impossible — rejected"], 60, title="server check"), STAMP("rejected", 300, 380, at=2.2))),
    S("🛡️", "Second, anti-cheat software on your PC scans for programs that tamper with the game. Some, like Riot's Vanguard, run at the deepest kernel level.",
      B(0, 1, EMO("🛡️", 40, 180), H("scans your *PC*", 290, 140, at=.4), H("_some at kernel level_", 500, 90, at=1.2))),
    S("📊", "Third, behaviour analysis. Aim that snaps perfectly to heads, again and again, doesn't look human.",
      B(0, 1, LAB("aim snap accuracy", 20), BARS([("Pro player", 60, "a"), ("Aimbot", 100, "r")], 100, show=False), H("too perfect = *flagged*", 420, 120, at=1.4))),
    S("🔨", "Bans often come in delayed waves, so cheat makers can't tell exactly what got them caught.",
      B(0, 1, EMO("🔨", 60, 200), H("delayed *ban waves*", 360, 140, at=.4))),
))

# 17
T.append(topic(
    "how-gacha-drop-rates-work", "How gacha and loot box odds work",
    ("🎰", "That 5-star pull", "is 0.6% luck", "a", "How <u>gacha odds</u> work", ["RNG", "drop rates", "pity"]),
    "Why is that rare character so hard to get? 🎰\n\nEach pull is a random number roll against listed drop rates. In Genshin Impact, for example, the listed base rate for a 5-star is 0.6%, with a \"pity\" system that guarantees one by 90 pulls. Pity exists so bad luck has a ceiling — and it keeps you pulling.\n\nAlways check the published rates before spending.",
    "#gacha #genshinimpact #lootbox #gaming #mobilegaming #gamedesign",
    S("🎰", "Why is that rare character so hard to get? Because every pull is a roll of a random number.",
      B(0, 1, EMO("🎲", 60, 220), H("every pull = a *dice roll*", 400, 120, at=.4))),
    S("📋", "Games publish drop rates. In Genshin Impact, the listed base rate for a five star is just zero point six percent.",
      B(0, 1, NUM(0, 0.6, 60, "%", dec=1, label="Genshin base 5★ rate (listed)", size=240, dur=1.2, color="a"), H("tiny *odds*", 420, 150, at=1.4))),
    S("🛟", "So many games add a pity system. In Genshin, you're guaranteed a five star by your ninetieth pull.",
      B(0, 1, NUM(0, 90, 60, "", label="pity: guaranteed by pull", size=240, dur=1.2), H("bad luck has a *ceiling*", 420, 120, at=1.4))),
    S("🧠", "Pity caps the worst case. But it also makes you think, I'm close now, so you keep pulling.",
      B(0, 1, LAB("pulls since last 5★", 20), BARS([("Pull 20", 22, "g"), ("Pull 70", 78, "a"), ("Pull 89", 99, "r")], 100, show=False),
        H("\"I'm so *close*…\"", 420, 130, at=1.4))),
    S("✅", "Before you spend, check the published rates and the pity rules, and set a budget.",
      B(0, 1, CHK(["Read the drop rates", "Know the pity rule", "Set a budget"], 80, step=1.0))),
))

# 18
T.append(topic(
    "how-cloud-gaming-works", "How cloud gaming works",
    ("☁️", "The game runs", "far away from you", "g", "How <u>cloud gaming</u> streams", ["server GPU", "video stream", "inputs"]),
    "Cloud gaming lets you play big games on a phone. The trick: the game isn't on your phone. ☁️\n\nIt runs on a powerful server. Every frame is encoded as video and streamed to you, while your button presses travel back. The whole round trip has to be fast, so distance and connection quality matter a lot.\n\nIt's video calling with a game.",
    "#cloudgaming #xboxcloudgaming #geforcenow #gaming #streaming #technology",
    S("☁️", "Cloud gaming lets you play big console games on a cheap phone. The trick? The game isn't on your phone.",
      B(0, 1, EMO("📱", 60, 220), STAMP("not here", 300, 330, at=.8), H("it runs *far away*", 600, 130, at=1.4))),
    S("🖥️", "It runs on a powerful server with a gaming GPU, in a data center.",
      B(0, 1, EMO("🖥️", 40, 200), H("a *server GPU*", 330, 150, at=.4), H("_does the heavy work_", 560, 90, at=1.0))),
    S("🎬", "Each frame is compressed into video and streamed to your screen, like a live video call.",
      B(0, 1, FLOW([("🖥️", "game frame"), ("🎬", "video"), ("📱", "your screen")], 60, step=.6), H("just a *video stream*", 520, 120, at=2.0))),
    S("🕹️", "Your button presses travel back to the server, which updates the game and sends the next frame.",
      B(0, 1, FLOW([("🕹️", "press"), ("🌐", "to server"), ("🎬", "new frame")], 60, step=.6), H("a constant *loop*", 520, 140, at=2.0))),
    S("📶", "That loop has to be fast. A stable, nearby connection matters more than a powerful device.",
      B(0, 1, CHK(["Nearby server", "Stable connection", "5 GHz Wi-Fi or cable"], 80, step=1.0))),
))

# 19
T.append(topic(
    "how-open-worlds-load", "How huge open-world games load",
    ("🗺️", "The whole map", "is never loaded at once", "g", "How <u>open worlds</u> stream", ["chunks", "streaming", "detail levels"]),
    "Open-world maps can be huge, yet you rarely see a loading screen. 🗺️\n\nThe game splits the world into chunks and only loads what's near you, streaming new areas from storage as you move. Far-away objects use simpler, low-detail versions. That's why fast SSDs made open worlds smoother.\n\nThe world is built around you, constantly.",
    "#openworld #gamedev #gaming #ssd #gtav #gameengine",
    S("🗺️", "Open world games have giant maps, but you rarely see a loading screen. That's because the whole map is never loaded at once.",
      B(0, 1, EMO("🗺️", 60, 220), H("never loaded|*all at once*", 380, 140, at=.4))),
    S("🧩", "The world is split into chunks. Only the chunks around you are kept in memory.",
      B(0, 1, DOTS(9, 6, 40, color="m", cell=80, odd=(2, 4)), H("only *near you*", 560, 140, at=1.2))),
    S("🏃", "As you move, new chunks stream in from storage, and the ones behind you are thrown out.",
      B(0, 1, FLOW([("💾", "storage"), ("🧠", "memory"), ("🗑️", "unload behind")], 60, step=.6), H("constantly *streaming*", 520, 120, at=2.0))),
    S("🔭", "Far away objects use simpler, low detail versions. You can't see the difference from that distance.",
      B(0, 1, LAB("detail level", 20), BARS([("Near", 100, "g"), ("Mid", 50, "a"), ("Far", 15, "r")], 100, show=False), H("far = *simpler*", 420, 140, at=1.4))),
    S("⚡", "That's why fast SSDs made open worlds smoother. The world is constantly being built around you.",
      B(0, 1, EMO("⚡", 40, 200), H("built *around you*", 330, 140, at=.4), H("_every second_", 560, 90, at=1.0))),
))

# 20
T.append(topic(
    "how-free-games-make-money", "How free-to-play games make money",
    ("💰", "Free games", "make billions", "a", "The <u>free-to-play</u> model", ["in-app purchases", "battle pass", "ads"]),
    "If the game is free, how does it make so much money? 💰\n\nFree-to-play games earn from in-app purchases — skins, battle passes, currency — and ads. Most players never pay; a small share of players spends, and they fund the game for everyone. Limited-time offers and daily rewards keep you coming back.\n\nKnow the design, then decide what you want to spend.",
    "#freetoplay #mobilegaming #gaming #gamedesign #monetization #battlepass",
    S("💰", "Some of the biggest games in the world are free to download. So how do they make billions?",
      B(0, 1, EMO("💰", 60, 220), H("free to play.|*billions earned*", 380, 130, at=.4))),
    S("🛍️", "They sell things inside the game: skins, battle passes, in-game currency. And some show ads.",
      B(0, 1, TILES([("👕", "skins"), ("🎟️", "battle pass"), ("💎", "currency"), ("📺", "ads")], 60, step=.4, size=210), H("*4* ways to earn", 420, 140, at=1.8))),
    S("👥", "Most players never pay anything. A small share of players spends, and they fund the game for everyone.",
      B(0, 1, LAB("players who pay", 20), BARS([("Never pay", 90, "m"), ("Pay sometimes", 10, "g")], 100, show=False), H("a *small share* pays", 420, 130, at=1.4))),
    S("⏳", "Limited time offers, daily rewards and streaks are designed to bring you back every day.",
      B(0, 1, TILES([("⏳", "limited offer"), ("🎁", "daily reward"), ("🔥", "streak")], 60, step=.4), H("designed to *bring you back*", 440, 110, at=1.4))),
    S("✅", "Nothing wrong with spending on a game you love. Just know the design, and set your own limit.",
      B(0, 1, CHK(["Know the tricks", "Set a monthly limit", "Turn off one-tap buy"], 80, step=1.0))),
))

# 21
T.append(topic(
    "how-game-servers-handle-millions", "How games handle millions of players",
    ("🌍", "Millions online.", "Nothing crashes.", "g", "How <u>game backends</u> scale", ["regions", "matches", "auto-scaling"]),
    "On launch day, millions of players log in at once. How does the game not explode? 🌍\n\nGame backends split the load: servers in many regions near players, separate services for login, matchmaking, stores and chat, and each match running on its own server instance. Cloud auto-scaling adds servers when queues grow.\n\nWhen it still breaks, it's usually the login queue first.",
    "#gamedev #cloudcomputing #systemdesign #gaming #backend #devops",
    S("🌍", "On launch day, millions of players log in at the same time. How does the game not explode?",
      B(0, 1, NUM(0, 1000000, 60, "+", label="players online", size=200, dur=1.4), H("all *at once*", 420, 150, at=1.4))),
    S("🗺️", "First, servers are placed in many regions, close to players, to keep ping low.",
      B(0, 1, SCATTER("🖥️", [[150, 60], [380, 140], [600, 40], [820, 160], [260, 280], [700, 300]], 40, size=90), H("servers *near you*", 480, 140, at=1.2))),
    S("🧱", "The game is split into separate services: login, matchmaking, store, chat. If one struggles, the rest keep running.",
      B(0, 1, TILES([("🔑", "login"), ("⚖️", "matching"), ("🛒", "store"), ("💬", "chat")], 60, step=.4, size=210),
        H("separate *services*", 440, 140, at=1.8))),
    S("🎮", "Each match runs on its own game server instance. A hundred thousand matches means a hundred thousand instances.",
      B(0, 1, DOTS(14, 6, 40, color="g", cell=60), H("one server *per match*", 480, 120, at=1.2))),
    S("📈", "Cloud auto scaling adds more servers when queues grow. When it still breaks, it's usually the login queue first.",
      B(0, 1, LAB("servers running", 20), BARS([("Quiet morning", 25, "g"), ("Launch night", 95, "a")], 100, show=False),
        H("login queue = ~first to break~", 420, 100, at=1.4))),
))

TOPICS = T
assert len(TOPICS) == 21
