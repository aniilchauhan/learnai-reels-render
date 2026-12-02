"""Learn AI Daily — Moments That Changed Tech: 21 hand-written reels, cream-gold theme.

Turning points in the history of technology and science, with dates. Documented facts only.
"""
from reels.learnai_engine import (B, BARS, BUB, CARD, CHK, DOTS, EMO, FLOW, H, LAB, NUM, S, SCATTER, STAMP, TERM,
                                  TILES, TOKS, VS, WAVE)

SERIES = dict(theme="cream-gold", header="LEARN AI DAILY · TECH HISTORY", end_tag="HISTORY, EXPLAINED",
              end_line="Follow Learn AI Daily for the stories behind the tech you use.")
CTA_TAGS = "#learnai #techhistory #onthisday"


def topic(slug, title, cover, caption, tags, *scenes):
    return dict(slug=slug, title=title, cover=cover, caption=caption, tags=f"{tags} {CTA_TAGS}", scenes=list(scenes), **SERIES)


def year(y, line, what):
    """Opening beat: a big year that counts up."""
    return B(0, 1, LAB(line, 40), H(f"*{y}*", 100, 260), H(what, 420, 140, at=1.0))


T = []

# 1
T.append(topic(
    "first-internet-message-lo", "The first internet message was 'LO'",
    ("💻", "The internet's first", "message crashed", "g", "The first <u>ARPANET</u> message", ["29 Oct 1969", "\"LO\"", "crash"]),
    "The first message ever sent over the network that became the internet was just two letters: \"LO\". 💻\n\nOn 29 October 1969, student programmer Charley Kline at UCLA tried to log in to a computer at the Stanford Research Institute over ARPANET. He typed \"L\", then \"O\" — and the system crashed. They got it working about an hour later. That network grew into today's internet.",
    "#internethistory #arpanet #history #computing #techhistory",
    S("💻", "The very first message on the network that became the internet was just two letters. And then it crashed.",
      year(1969, "the year", "two letters, then *crash*")),
    S("🏫", "On twenty ninth October nineteen sixty nine, a student at UCLA tried to log in to a computer at Stanford Research Institute.",
      B(0, 1, FLOW([("🏫", "UCLA"), ("📡", "ARPANET"), ("🏢", "SRI, Stanford")], 60, step=.6), H("*29 Oct 1969*", 520, 140, at=2.0))),
    S("⌨️", "He typed L. Then O. Then the system crashed. So the first message ever was LO.",
      B(0, 1, TERM(["> L", "> O", "> ✗ system crash"], 60, title="ARPANET"), H("*\"LO\"*", 420, 200, at=2.0))),
    S("🔁", "They fixed it, and about an hour later, the full login went through.",
      B(0, 1, EMO("🔁", 40, 200), H("an hour *later*", 330, 150, at=.4))),
    S("🌍", "That tiny network grew into the internet you're using right now.",
      B(0, 1, CHK(["29 Oct 1969", "First message: \"LO\"", "Grew into the internet"], 80, step=1.0))),
))

# 2
T.append(topic(
    "first-website-ever", "The first website ever is still online",
    ("🌐", "The world's first", "website", "g", "The <u>first website</u>", ["CERN", "Tim Berners-Lee", "1991"]),
    "The first website ever is still online. 🌐\n\nTim Berners-Lee proposed the World Wide Web in 1989 while working at CERN in Switzerland. The first website, info.cern.ch, went live in 1991 and simply explained what the web was and how to use it. In 1993 CERN made the web's software free for anyone to use — which is a big reason the web grew so fast.",
    "#www #timbernerslee #cern #internethistory #techhistory",
    S("🌐", "The very first website ever made is still online. And it's just plain text.",
      year(1991, "first website went live", "*still* online")),
    S("🧑‍🔬", "In nineteen eighty nine, Tim Berners Lee, working at CERN in Switzerland, proposed a system of linked pages. The World Wide Web.",
      B(0, 1, H("*Tim Berners-Lee*", 60, 150), LAB("cern · 1989 proposal", 260, at=.6))),
    S("📄", "The first website, info dot cern dot ch, went live in nineteen ninety one. It explained what the web was, and how to use it.",
      B(0, 1, CARD('<div class="lab">info.cern.ch</div><div style="margin-top:10px">World Wide Web<br>The WorldWideWeb (W3) is a wide-area hypermedia information retrieval initiative…</div>', 60),
        H("plain *text* + links", 520, 130, at=1.4))),
    S("🎁", "In nineteen ninety three, CERN made the web's software free for anyone to use.",
      B(0, 1, EMO("🎁", 40, 200), H("given away *free*", 330, 150, at=.4))),
    S("🚀", "That's a big reason the web grew so fast. From one page, to billions.",
      B(0, 1, CHK(["1989: proposal", "1991: first site", "1993: free for all"], 80, step=1.0))),
))

# 3
T.append(topic(
    "first-sms-merry-christmas", "The first text message said 'Merry Christmas'",
    ("💬", "The first SMS", "ever sent", "g", "The <u>first text message</u>", ["3 Dec 1992", "Vodafone", "15 characters"]),
    "The first SMS ever sent said \"Merry Christmas\". 💬\n\nOn 3 December 1992, engineer Neil Papworth typed it on a computer and sent it to the Vodafone phone of Richard Jarvis in the UK. Phones couldn't type texts back then, so Jarvis couldn't reply. Within a few years, texting exploded worldwide.",
    "#sms #textmessage #mobilehistory #vodafone #techhistory",
    S("💬", "The very first text message ever sent was just two words.",
      year(1992, "the year", "*two* words")),
    S("🎄", "On third December nineteen ninety two, engineer Neil Papworth sent it. Merry Christmas.",
      B(0, 1, BUB("SMS · 3 Dec 1992", "MERRY CHRISTMAS", 60, typed=False), H("the *first* SMS", 420, 150, at=1.2))),
    S("💻", "He typed it on a computer, and sent it to the Vodafone phone of Richard Jarvis, in the UK.",
      B(0, 1, FLOW([("💻", "computer"), ("📡", "Vodafone"), ("📱", "phone")], 60, step=.6), H("computer *→* phone", 520, 140, at=2.0))),
    S("🤐", "Phones couldn't type messages back then. So Jarvis couldn't even reply.",
      B(0, 1, EMO("🤐", 40, 200), H("*no reply* possible", 330, 140, at=.4))),
    S("📈", "Within a few years, texting exploded around the world. It all started with Merry Christmas.",
      B(0, 1, CHK(["3 Dec 1992", "\"Merry Christmas\"", "No reply possible"], 80, step=1.0))),
))

# 4
T.append(topic(
    "first-email-and-the-at-sign", "Why every email address has an @",
    ("📧", "Why does every email", "have an @?", "g", "The <u>first email</u> and the @", ["1971", "Ray Tomlinson", "user @ host"]),
    "Why does every email address have an \"@\"? 📧\n\nIn 1971, engineer Ray Tomlinson sent the first email between two computers on ARPANET. He needed a symbol to separate the person's name from the computer's name — and chose @, because it meant \"at\" and wasn't used in names. He later said he didn't remember what the first message said; probably something like a test string of letters.",
    "#email #raytomlinson #history #internethistory #techhistory",
    S("📧", "Every email address in the world has an at sign. One engineer chose it, in nineteen seventy one.",
      year(1971, "the first networked email", "one engineer's *choice*")),
    S("👨‍💻", "Engineer Ray Tomlinson sent the first email between two different computers on ARPANET.",
      B(0, 1, FLOW([("💻", "computer A"), ("📡", "ARPANET"), ("💻", "computer B")], 60, step=.6), H("*Ray Tomlinson*", 520, 140, at=2.0))),
    S("@", "He needed a symbol to separate the person's name from the computer's name.",
      B(0, 1, H("user *@* host", 60, 180), LAB("person · at · computer", 300, at=.6))),
    S("✅", "He chose the at sign, because it meant at, and wasn't used in anyone's name.",
      B(0, 1, VS(("needed", "*separator*", "", "g"), ("picked", "*@*", "means 'at'", "g"), 60, size=112))),
    S("❓", "And the first message? He said he didn't remember. Probably a test string of random letters.",
      B(0, 1, CHK(["1971", "Ray Tomlinson", "@ = at"], 80, step=1.0))),
))

# 5
T.append(topic(
    "first-youtube-video", "The first YouTube video was 19 seconds at a zoo",
    ("🐘", "YouTube's first video:", "19 seconds at a zoo", "g", "The <u>first YouTube video</u>", ["23 Apr 2005", "Jawed Karim", "elephants"]),
    "The first video ever uploaded to YouTube is 19 seconds long, and it's about elephants. 🐘\n\n\"Me at the zoo\" was uploaded on 23 April 2005 by co-founder Jawed Karim, standing in front of the elephants at San Diego Zoo. It's still on YouTube today, with hundreds of millions of views. A year and a half later, Google bought YouTube.",
    "#youtube #youtubehistory #internethistory #history #techhistory",
    S("🐘", "The first video ever uploaded to YouTube is nineteen seconds long. And it's about elephants.",
      year(2005, "the year", "*19 seconds*")),
    S("🎥", "It's called Me at the zoo. Uploaded on twenty third April, twenty zero five.",
      B(0, 1, CARD('<div class="lab">youtube · 23 apr 2005</div><div style="margin-top:10px;font-size:58px;font-weight:700">Me at the zoo</div>', 60),
        H("the *first* upload", 440, 140, at=1.4))),
    S("👤", "It was uploaded by YouTube co founder Jawed Karim, standing in front of the elephants at San Diego Zoo.",
      B(0, 1, EMO("🐘", 40, 200), H("*Jawed Karim*", 330, 150, at=.4), H("_San Diego Zoo_", 520, 80, at=1.0))),
    S("👀", "It's still on YouTube today, with hundreds of millions of views.",
      B(0, 1, EMO("👀", 40, 200), H("*still* online", 330, 160, at=.4))),
    S("💰", "About a year and a half later, Google bought YouTube.",
      B(0, 1, CHK(["23 Apr 2005", "19 seconds", "Still on YouTube"], 80, step=1.0))),
))

# 6
T.append(topic(
    "iphone-unveiling-2007", "The day Steve Jobs unveiled the iPhone",
    ("📱", "\"An iPod, a phone,", "an internet communicator\"", "g", "The <u>iPhone</u> launch, 2007", ["9 Jan 2007", "touchscreen", "no keyboard"]),
    "On 9 January 2007, Steve Jobs unveiled the first iPhone. 📱\n\nHe teased \"three revolutionary products\" — an iPod, a phone and an internet communicator — then revealed they were one device. At a time of physical keyboards, it bet on a big multi-touch screen. It went on sale in the US on 29 June 2007, and the next year the App Store opened, changing phones forever.",
    "#iphone #apple #stevejobs #history #techhistory",
    S("📱", "On ninth January, twenty zero seven, Steve Jobs walked on stage and said he was launching three products.",
      year(2007, "9 January", "*three* products?")),
    S("🎵", "An iPod. A phone. And an internet communicator.",
      B(0, 1, TILES([("🎵", "iPod"), ("📞", "phone"), ("🌐", "internet")], 60, step=.4), H("three *products*…", 440, 140, at=1.4))),
    S("😮", "Then the twist. They weren't three devices. They were one. The iPhone.",
      B(0, 1, VS(("you thought", "^3 devices^", "", "a"), ("reveal", "*1 iPhone*", "", "g"), 60, size=150))),
    S("👆", "While most smartphones had physical keyboards, it bet on a big multi touch screen.",
      B(0, 1, VS(("2007 phones", "^⌨️ keys^", "", "a"), ("iPhone", "*👆 touch*", "", "g"), 60, size=150))),
    S("🛒", "It went on sale in June twenty zero seven. A year later, the App Store opened, and phones changed forever.",
      B(0, 1, CHK(["Unveiled 9 Jan 2007", "Multi-touch screen", "App Store in 2008"], 80, step=1.0))),
))

# 7
T.append(topic(
    "first-mobile-call-in-india", "India's first mobile phone call",
    ("📞", "India's first", "mobile call", "g", "India's <u>first mobile call</u>", ["31 July 1995", "Kolkata → Delhi", "Jyoti Basu"]),
    "India's first mobile phone call was made on 31 July 1995. 📞\n\nWest Bengal Chief Minister Jyoti Basu called Union Telecom Minister Sukh Ram, from Kolkata to Delhi, on the Modi Telstra network. Calls were very expensive back then — both making and receiving calls cost money. Today, India is one of the world's largest mobile markets.",
    "#india #mobilephone #telecom #indianhistory #techhistory",
    S("📞", "Today almost everyone in India has a mobile phone. The very first call was made in nineteen ninety five.",
      year(1995, "31 July", "India's *first* mobile call")),
    S("🏛️", "West Bengal Chief Minister Jyoti Basu called Union Telecom Minister Sukh Ram.",
      B(0, 1, VS(("caller", "*Jyoti Basu*", "West Bengal CM", "g"), ("receiver", "*Sukh Ram*", "Telecom Minister", "g"), 60, size=110))),
    S("📡", "The call went from Kolkata to Delhi, on the Modi Telstra network.",
      B(0, 1, FLOW([("🏙️", "Kolkata"), ("📡", "Modi Telstra"), ("🏛️", "Delhi")], 60, step=.6), H("*Kolkata → Delhi*", 520, 140, at=2.0))),
    S("💸", "Calls were very expensive back then. Even receiving a call cost money.",
      B(0, 1, VS(("1995", "^💸💸💸^", "outgoing + incoming", "a"), ("today", "*cheap*", "unlimited plans", "g"), 60, size=150))),
    S("🇮🇳", "Today, India is one of the largest mobile markets in the world.",
      B(0, 1, CHK(["31 July 1995", "Kolkata to Delhi", "Incoming calls cost money"], 80, step=1.0))),
))

# 8
T.append(topic(
    "public-internet-in-india-1995", "When India got public internet",
    ("🌐", "India's internet", "birthday", "g", "India's <u>public internet</u>, 1995", ["15 Aug 1995", "VSNL", "dial-up"]),
    "India's public internet arrived on Independence Day, 15 August 1995. 🌐\n\nThe government-owned VSNL (Videsh Sanchar Nigam Limited) launched internet access for the public, at first in a few big cities. Connections were slow dial-up through phone lines, and plans were expensive. Today India has hundreds of millions of internet users.",
    "#india #internethistory #vsnl #digitalindia #techhistory",
    S("🌐", "India got public internet on a very special date. Independence Day, nineteen ninety five.",
      year(1995, "15 August", "India goes *online*")),
    S("🏢", "The government owned company VSNL launched internet access for the public. At first, in a few big cities.",
      B(0, 1, H("*VSNL*", 60, 220), LAB("videsh sanchar nigam limited", 330, at=.6))),
    S("📞", "It was slow dial up, through phone lines. With that famous screeching modem sound.",
      B(0, 1, WAVE(60, "dial-up modem", amp=60), H("*dial-up*", 360, 160, at=1.0))),
    S("💸", "Plans were expensive, and speeds were tiny by today's standards.",
      B(0, 1, LAB("typical speed", 20), BARS([("Dial-up 1995", 2, "a"), ("4G / 5G today", 100, "g")], 100, show=False), H("*tiny* speeds", 420, 150, at=1.4))),
    S("🇮🇳", "Today, India has hundreds of millions of internet users. It started on fifteenth August, nineteen ninety five.",
      B(0, 1, CHK(["15 Aug 1995", "VSNL", "Dial-up start"], 80, step=1.0))),
))

# 9
T.append(topic(
    "sputnik-starts-space-race", "The beeping ball that started the space race",
    ("🛰️", "A beeping ball", "started the space race", "g", "<u>Sputnik 1</u>, 1957", ["4 Oct 1957", "radio beeps", "space race"]),
    "On 4 October 1957, a metal ball about the size of a beach ball changed history. 🛰️\n\nThe Soviet Union launched Sputnik 1, the first artificial satellite. It orbited Earth sending simple radio beeps that anyone with the right radio could hear. It shocked the world and kicked off the space race — leading to NASA's creation the following year, and eventually the Moon landing.",
    "#sputnik #space #spacerace #history #techhistory",
    S("🛰️", "A metal ball, about the size of a beach ball, beeping as it flew around the Earth. It changed history.",
      year(1957, "4 October", "a *beeping* ball")),
    S("🚀", "The Soviet Union launched Sputnik one. The first artificial satellite ever.",
      B(0, 1, H("*Sputnik 1*", 60, 200), LAB("first artificial satellite", 330, at=.6))),
    S("📻", "It sent simple radio beeps as it orbited. Anyone with the right radio could hear them.",
      B(0, 1, TOKS(["beep", "beep", "beep", "beep"], 60, step=.3), H("*beep*, beep, beep", 360, 140, at=1.6))),
    S("😮", "It shocked the world, and kicked off the space race between the Soviet Union and the United States.",
      B(0, 1, VS(("USSR", "*🛰️ first*", "", "g"), ("USA", "^🚀 race on^", "", "a"), 60, size=150))),
    S("🌕", "NASA was created the next year. And twelve years later, humans walked on the Moon.",
      B(0, 1, CHK(["4 Oct 1957", "First satellite", "Space race begins"], 80, step=1.0))),
))

# 10
T.append(topic(
    "gagarin-first-human-in-space", "The first human in space orbited Earth in 108 minutes",
    ("👨‍🚀", "First human", "in space", "g", "<u>Yuri Gagarin</u>, 1961", ["12 Apr 1961", "Vostok 1", "108 minutes"]),
    "On 12 April 1961, Yuri Gagarin became the first human in space. 👨‍🚀\n\nAboard the Soviet spacecraft Vostok 1, he made one orbit around the Earth in about 108 minutes. The flight was mostly automatic, because nobody knew how a human would cope in weightlessness. At liftoff he famously said \"Poyekhali!\" — \"Let's go!\"",
    "#gagarin #space #history #astronaut #techhistory",
    S("👨‍🚀", "On twelfth April, nineteen sixty one, a human left Earth for the first time.",
      year(1961, "12 April", "the *first* human in space")),
    S("🚀", "Yuri Gagarin flew aboard the Soviet spacecraft Vostok one.",
      B(0, 1, H("*Yuri Gagarin*", 60, 170), LAB("vostok 1", 300, at=.6))),
    S("🌍", "He made one full orbit around the Earth, in about a hundred and eight minutes.",
      B(0, 1, NUM(0, 108, 60, " min", label="one orbit of Earth", size=240, dur=1.0), H("around the *whole* Earth", 420, 120, at=1.4))),
    S("🤖", "The flight was mostly automatic. Nobody knew yet how a human would cope with weightlessness.",
      B(0, 1, EMO("🤖", 40, 200), H("mostly *automatic*", 330, 150, at=.4))),
    S("🗣️", "At liftoff, he famously said, Poyekhali. Let's go.",
      B(0, 1, BUB("Gagarin", "Поехали! — \"Let's go!\"", 60, typed=False), H("*\"Let's go!\"*", 420, 150, at=1.2))),
))

# 11
T.append(topic(
    "apollo-11-computer", "The Moon landing computer had about 4 KB of memory",
    ("🌕", "Moon landing", "with 4 KB of memory", "g", "The <u>Apollo 11</u> computer", ["20 July 1969", "AGC", "tiny memory"]),
    "Humans landed on the Moon with a computer that had about 4 KB of working memory. 🌕\n\nOn 20 July 1969, Apollo 11's lunar module landed and Neil Armstrong and Buzz Aldrin walked on the Moon. The Apollo Guidance Computer had roughly 2,048 words (about 4 KB) of erasable memory and its programs were stored in \"rope memory\" woven by hand. Your phone has millions of times more memory.",
    "#apollo11 #moonlanding #nasa #computing #techhistory",
    S("🌕", "Humans landed on the Moon with a computer that had about four kilobytes of working memory.",
      year(1969, "20 July", "the *Moon* landing")),
    S("👨‍🚀", "On twentieth July nineteen sixty nine, Neil Armstrong and Buzz Aldrin walked on the Moon.",
      B(0, 1, TILES([("👨‍🚀", "Armstrong"), ("👨‍🚀", "Aldrin")], 60, step=.5, size=270), H("*first* Moon walk", 440, 150, at=1.2))),
    S("🖥️", "Guiding them was the Apollo Guidance Computer, with roughly two thousand words, about four KB, of erasable memory.",
      B(0, 1, NUM(0, 4, 60, " KB", label="erasable memory", size=260, dur=1.0), H("that's *it*", 420, 160, at=1.4))),
    S("🧵", "Its programs were stored in rope memory. Wires woven by hand through tiny magnetic cores.",
      B(0, 1, EMO("🧵", 40, 200), H("memory *woven by hand*", 330, 130, at=.4))),
    S("📱", "Your phone has millions of times more memory. Apollo did it with brilliant engineering.",
      B(0, 1, VS(("Apollo computer", "^~4 KB^", "", "a"), ("your phone", "*~8 GB+*", "", "g"), 60, size=150))),
))

# 12
T.append(topic(
    "wright-brothers-first-flight", "The first powered flight lasted 12 seconds",
    ("✈️", "The first flight", "lasted 12 seconds", "g", "The <u>Wright brothers</u>, 1903", ["17 Dec 1903", "12 seconds", "37 metres"]),
    "The first powered airplane flight lasted just 12 seconds. ✈️\n\nOn 17 December 1903 at Kitty Hawk, North Carolina, Orville Wright flew the Wright Flyer about 37 metres (120 feet) — shorter than the wingspan of many modern jets. They made four flights that day; the longest lasted 59 seconds. Within decades, airplanes were crossing oceans.",
    "#wrightbrothers #aviation #history #airplane #techhistory",
    S("✈️", "The first powered airplane flight in history lasted just twelve seconds.",
      year(1903, "17 December", "only *12 seconds*")),
    S("👬", "At Kitty Hawk in North Carolina, Orville and Wilbur Wright tested their Wright Flyer.",
      B(0, 1, TILES([("👨", "Orville"), ("👨", "Wilbur")], 60, step=.5, size=270), H("the *Wright* brothers", 440, 140, at=1.2))),
    S("📏", "Orville flew about thirty seven metres. Shorter than the wingspan of many modern jets.",
      B(0, 1, LAB("distance", 20), BARS([("First flight ~37 m", 50, "g"), ("Big jet wingspan ~65 m", 90, "a")], 100, show=False), H("*shorter* than a wing", 500, 130, at=1.4))),
    S("🔁", "They made four flights that day. The longest lasted fifty nine seconds.",
      B(0, 1, NUM(0, 59, 60, " s", label="longest flight that day", size=240, dur=1.0), H("getting *better*", 420, 150, at=1.4))),
    S("🌍", "Within a few decades, airplanes were crossing oceans. It all started with twelve seconds.",
      B(0, 1, CHK(["17 Dec 1903", "12 seconds, ~37 m", "4 flights that day"], 80, step=1.0))),
))

# 13
T.append(topic(
    "deep-blue-beats-kasparov", "The day a computer beat the world chess champion",
    ("♟️", "Computer beats", "world champion", "g", "<u>Deep Blue</u> vs Kasparov", ["11 May 1997", "IBM", "3½–2½"]),
    "On 11 May 1997, a computer beat the reigning world chess champion in a match for the first time. ♟️\n\nIBM's Deep Blue defeated Garry Kasparov 3½–2½ in a six-game rematch in New York. Deep Blue could evaluate around 200 million chess positions per second using brute-force search and expert-tuned rules. It was a milestone for AI — though very different from today's learning-based AI.",
    "#chess #deepblue #ai #kasparov #techhistory",
    S("♟️", "On eleventh May, nineteen ninety seven, a computer beat the world chess champion in a match, for the first time.",
      year(1997, "11 May", "machine *beats* champion")),
    S("🤖", "IBM's Deep Blue faced Garry Kasparov in a six game rematch in New York.",
      B(0, 1, VS(("human", "*Kasparov*", "world champion", "g"), ("machine", "*Deep Blue*", "IBM", "g"), 60, size=130))),
    S("🏆", "Deep Blue won, three and a half to two and a half.",
      B(0, 1, H("*3½ – 2½*", 60, 220), LAB("deep blue wins the match", 330, at=.6))),
    S("⚡", "It could evaluate around two hundred million chess positions every second, using brute force search and expert rules.",
      B(0, 1, NUM(0, 200, 60, " million/s", label="positions evaluated", size=200, dur=1.0), H("*brute force*", 420, 150, at=1.4))),
    S("🧠", "A huge AI milestone. But very different from today's AI, which learns from data instead of hand written rules.",
      B(0, 1, VS(("Deep Blue", "^rules + speed^", "1997", "a"), ("modern AI", "*learns*", "from data", "g"), 60, size=120))),
))

# 14
T.append(topic(
    "penicillin-discovery-by-accident", "The messy lab that discovered penicillin",
    ("🧫", "A messy lab", "saved millions", "g", "How <u>penicillin</u> was found", ["1928", "mould", "Fleming"]),
    "One of medicine's greatest discoveries started with a messy lab. 🧫\n\nIn 1928, Alexander Fleming returned from a holiday and noticed mould growing on one of his bacteria dishes — and the bacteria around it had died. The mould made a substance he named penicillin. It took until the 1940s, with work by Howard Florey, Ernst Chain and others, to mass-produce it as the first widely used antibiotic.",
    "#penicillin #science #history #medicine #fleming",
    S("🧫", "One of the most important medical discoveries ever started with a messy lab, and a holiday.",
      year(1928, "the year", "a *lucky* accident")),
    S("🏖️", "In nineteen twenty eight, Alexander Fleming returned from holiday and checked his old bacteria dishes.",
      B(0, 1, EMO("🏖️", 40, 200), H("back from *holiday*", 330, 140, at=.4))),
    S("🍄", "On one dish, mould had grown. And the bacteria around the mould had died.",
      B(0, 1, VS(("near the mould", "*bacteria dead*", "", "g"), ("far away", "^bacteria fine^", "", "a"), 60, size=110))),
    S("💊", "The mould made a substance he named penicillin.",
      B(0, 1, H("*penicillin*", 60, 200), LAB("from penicillium mould", 330, at=.6))),
    S("🏭", "It took until the nineteen forties, with work by Florey, Chain and others, to mass produce it. It became the first widely used antibiotic.",
      B(0, 1, CHK(["1928 discovery", "1940s mass production", "First major antibiotic"], 80, step=1.0))),
))

# 15
T.append(topic(
    "gutenberg-printing-press", "The machine that spread knowledge",
    ("📜", "The machine that", "spread knowledge", "g", "<u>Gutenberg's press</u>", ["~1440s", "movable type", "books for many"]),
    "Before the printing press, books were copied by hand — slow and expensive. 📜\n\nAround the 1440s in Mainz, Germany, Johannes Gutenberg developed a printing press with reusable metal movable type. Letters could be arranged, inked and pressed onto paper again and again. His famous Bible was printed in the 1450s. Books became cheaper, ideas spread faster, and literacy grew.",
    "#printingpress #gutenberg #history #books #inventions",
    S("📜", "Before the fifteenth century in Europe, every book had to be copied by hand. Slow, and expensive.",
      B(0, 1, EMO("✍️", 60, 220), H("copied *by hand*", 400, 150, at=.6))),
    S("🔤", "Around the fourteen forties, in Mainz, Germany, Johannes Gutenberg developed a press with reusable metal letters.",
      B(0, 1, TOKS(["G", "U", "T", "E", "N"], 60, step=.3), H("*movable type*", 360, 150, at=1.6))),
    S("🔁", "Letters could be arranged into a page, inked, and pressed onto paper, again and again.",
      B(0, 1, FLOW([("🔤", "arrange letters"), ("🖋️", "ink"), ("📄", "press")], 60, step=.6), H("*repeat*", 520, 160, at=2.0))),
    S("📖", "His famous Gutenberg Bible was printed in the fourteen fifties.",
      B(0, 1, EMO("📖", 40, 200), H("the *Gutenberg Bible*", 330, 140, at=.4))),
    S("🌍", "Books became cheaper, ideas spread faster, and more people learned to read. A true turning point.",
      B(0, 1, CHK(["Cheaper books", "Faster ideas", "More readers"], 80, step=1.0))),
))

# 16
T.append(topic(
    "first-photograph-ever", "The first photo took hours to take",
    ("📷", "The first photo", "took hours", "g", "The <u>first photograph</u>", ["~1826–27", "Niépce", "long exposure"]),
    "The oldest surviving camera photograph took hours to capture. 📷\n\nAround 1826–27, Joseph Nicéphore Niépce pointed a camera out of a window at his estate in France and exposed a coated plate to light. The exposure is estimated to have taken many hours, possibly days. The result — \"View from the Window at Le Gras\" — shows blurry rooftops. Today your phone takes a photo in a fraction of a second.",
    "#photography #history #camera #inventions #techhistory",
    S("📷", "Your phone takes a photo in a fraction of a second. The first photograph took hours.",
      B(0, 1, VS(("first photo", "^hours^", "", "a"), ("your phone", "*<1 sec*", "", "g"), 60, size=170))),
    S("🪟", "Around eighteen twenty six, Joseph Nicéphore Niépce pointed a camera out of a window, at his estate in France.",
      B(0, 1, EMO("🪟", 40, 200), H("out of a *window*", 330, 150, at=.4), H("_Niépce, ~1826–27_", 520, 80, at=1.0))),
    S("⏳", "He exposed a coated plate to light. Estimates say it took many hours, possibly days.",
      B(0, 1, NUM(0, 8, 60, "+ hours", label="estimated exposure", size=230, dur=1.0), H("a *very* long exposure", 420, 130, at=1.4))),
    S("🏚️", "The result, View from the Window at Le Gras, shows blurry rooftops and buildings.",
      B(0, 1, CARD('<div class="lab">~1826–27</div><div style="margin-top:10px">View from the Window at Le Gras</div>', 60), H("blurry *rooftops*", 460, 140, at=1.4))),
    S("📱", "It's the oldest surviving camera photograph. Two centuries later, billions are taken every day.",
      B(0, 1, CHK(["~1826–27", "Hours of exposure", "Oldest surviving photo"], 80, step=1.0))),
))

# 17
T.append(topic(
    "bitcoin-genesis-block", "The hidden message in Bitcoin's first block",
    ("₿", "A secret message", "in Bitcoin's first block", "g", "Bitcoin's <u>genesis block</u>", ["3 Jan 2009", "Satoshi", "headline"]),
    "Bitcoin's very first block contains a hidden newspaper headline. ₿\n\nOn 3 January 2009, the pseudonymous Satoshi Nakamoto created the \"genesis block\". Embedded inside was a line from that day's The Times newspaper: \"Chancellor on brink of second bailout for banks\". It acted as a timestamp — and many read it as a comment on the banking crisis. Who Satoshi is remains unknown.",
    "#bitcoin #crypto #blockchain #history #techhistory",
    S("₿", "Bitcoin's very first block has a hidden message inside it. A newspaper headline.",
      year(2009, "3 January", "a *hidden* message")),
    S("👤", "It was created by Satoshi Nakamoto, a pseudonym. Nobody knows for sure who Satoshi is.",
      B(0, 1, EMO("👤", 40, 200), H("*Satoshi Nakamoto*", 330, 140, at=.4), H("_identity unknown_", 520, 80, at=1.0))),
    S("📰", "Embedded in the first block was a line from that day's The Times: Chancellor on brink of second bailout for banks.",
      B(0, 1, CARD('<div class="lab">the times · 3 jan 2009</div><div style="margin-top:10px;font-weight:700">Chancellor on brink of second bailout for banks</div>', 60),
        H("the *headline*", 460, 150, at=1.4))),
    S("🕒", "It proved the block wasn't made before that date. Like a timestamp.",
      B(0, 1, EMO("🕒", 40, 200), H("a *timestamp*", 330, 160, at=.4))),
    S("🏦", "Many also read it as a comment on the banking crisis that Bitcoin was meant to offer an alternative to.",
      B(0, 1, CHK(["3 Jan 2009", "Newspaper headline", "Creator still unknown"], 80, step=1.0))),
))

# 18
T.append(topic(
    "y2k-bug-explained", "The Y2K bug: the disaster that didn't happen",
    ("💥", "Y2K: why the world", "feared year 2000", "g", "The <u>Y2K bug</u> explained", ["2-digit years", "00 = 1900?", "fixed in time"]),
    "Why were people scared of 1 January 2000? 💥\n\nTo save precious memory, many old programs stored years with just two digits — \"99\" for 1999. So \"00\" might be read as 1900, breaking date calculations in banks, power grids and airlines. Governments and companies spent huge sums fixing code in advance. When midnight came, very few serious problems happened — largely because of all that work.",
    "#y2k #history #programming #computing #techhistory",
    S("💥", "Before the year two thousand, the world feared computers might fail at midnight. Here's why.",
      year(2000, "1 January", "the *Y2K* bug")),
    S("💾", "To save precious memory, many old programs stored years with just two digits. Ninety nine meant nineteen ninety nine.",
      B(0, 1, TERM(["year = 99   → 1999 ✓", "year = 00   → 1900 ?!"], 60, title="old code"), H("*two* digits", 380, 160, at=1.8))),
    S("🏦", "So double zero might be read as nineteen hundred. Breaking date calculations in banks, airlines and power grids.",
      B(0, 1, TILES([("🏦", "banks"), ("✈️", "airlines"), ("⚡", "power grids")], 60, step=.4), H("what could *break*", 440, 140, at=1.4))),
    S("🛠️", "Governments and companies spent huge sums fixing code, years in advance.",
      B(0, 1, EMO("🛠️", 40, 200), H("fixed *in advance*", 330, 150, at=.4))),
    S("🎆", "At midnight, very few serious problems happened. Largely because of all that work.",
      B(0, 1, CHK(["2-digit years", "00 → 1900 risk", "Fixed before midnight"], 80, step=1.0))),
))

# 19
T.append(topic(
    "hubble-blurry-mirror-fix", "Hubble's billion-dollar blurry mirror",
    ("🔭", "Hubble launched", "blurry", "a", "How <u>Hubble</u> was fixed", ["1990", "mirror flaw", "1993 repair"]),
    "When the Hubble Space Telescope launched in 1990, its first images were blurry. 🔭\n\nIts main mirror had been ground to a slightly wrong shape — off by about 2 micrometres, roughly 1/50th the thickness of a human hair. In December 1993, astronauts flew up and installed corrective optics, like glasses for the telescope. After that, Hubble delivered some of the most famous images in astronomy.",
    "#hubble #nasa #space #astronomy #techhistory",
    S("🔭", "The Hubble Space Telescope launched in nineteen ninety. And its first pictures were blurry.",
      year(1990, "launch year", "*blurry* pictures")),
    S("🪞", "Its main mirror had been ground to a slightly wrong shape.",
      B(0, 1, EMO("🪞", 40, 200), H("the *wrong* shape", 330, 150, at=.4))),
    S("📏", "Off by about two micrometres. Roughly one fiftieth the thickness of a human hair.",
      B(0, 1, NUM(0, 2, 60, " microns", label="the error", size=200, dur=1.0), H("*1/50th* of a hair", 420, 140, at=1.4))),
    S("👓", "In December nineteen ninety three, astronauts flew up and installed corrective optics. Like glasses for the telescope.",
      B(0, 1, FLOW([("🚀", "space shuttle"), ("👨‍🚀", "spacewalks"), ("👓", "corrective optics")], 60, step=.6), H("*glasses* for Hubble", 520, 130, at=2.0))),
    S("🌌", "After that, Hubble delivered some of the most famous images in the history of astronomy.",
      B(0, 1, CHK(["1990 launch", "Tiny mirror error", "1993 fix in space"], 80, step=1.0))),
))

# 20
T.append(topic(
    "first-computer-bug-moth", "The first computer 'bug' was a real moth",
    ("🦋", "The first computer", "bug was real", "g", "The <u>moth</u> in the machine", ["1947", "Harvard Mark II", "logbook"]),
    "In 1947, engineers found a real moth causing problems inside a computer. 🦋\n\nOperators of the Harvard Mark II found a moth stuck in one of its relays. They taped it into the logbook with the note \"First actual case of bug being found.\" Engineers already used \"bug\" for faults, but the story — popularised by computing pioneer Grace Hopper — made it famous. The logbook page is now at the Smithsonian.",
    "#computerbug #gracehopper #history #programming #techhistory",
    S("🦋", "In nineteen forty seven, engineers found a real bug inside a computer. An actual moth.",
      year(1947, "the year", "an actual *moth*")),
    S("🖥️", "Operators of the Harvard Mark Two found a moth stuck in one of the machine's relays.",
      B(0, 1, EMO("🖥️", 40, 200), H("*Harvard Mark II*", 330, 150, at=.4))),
    S("📒", "They taped it into the logbook, with the note: First actual case of bug being found.",
      B(0, 1, CARD('<div class="lab">logbook · 1947</div><div style="margin-top:10px">🦋 First actual case of bug being found.</div>', 60), H("*taped* into the log", 460, 140, at=1.4))),
    S("👩‍💻", "Engineers already used bug for faults. But this story, popularised by pioneer Grace Hopper, made it famous.",
      B(0, 1, H("*Grace Hopper*", 60, 170), LAB("computing pioneer", 300, at=.6))),
    S("🏛️", "That logbook page, moth included, is now kept at the Smithsonian museum.",
      B(0, 1, CHK(["1947", "A real moth", "Now in a museum"], 80, step=1.0))),
))

# 21
T.append(topic(
    "chatgpt-launch-one-million-users", "ChatGPT got 1 million users in 5 days",
    ("🤖", "1 million users", "in 5 days", "g", "The <u>ChatGPT</u> launch", ["30 Nov 2022", "5 days", "AI boom"]),
    "On 30 November 2022, OpenAI released ChatGPT as a free \"research preview\". 🤖\n\nWithin about five days, it passed one million users, OpenAI's CEO Sam Altman said. It was one of the fastest-growing consumer apps ever, and it kicked off a global race in AI chatbots and tools — the reason channels like this one exist.",
    "#chatgpt #openai #ai #history #techhistory",
    S("🤖", "On thirtieth November, twenty twenty two, a chatbot launched as a free research preview. It changed tech forever.",
      year(2022, "30 November", "a *research preview*")),
    S("💬", "It was ChatGPT, released by OpenAI. Anyone could just chat with it, for free.",
      B(0, 1, BUB("you", "Explain quantum computing simply", 60, color="m", typed=False), H("*ChatGPT*", 420, 170, at=1.0))),
    S("🚀", "Within about five days, it passed one million users, according to OpenAI's CEO, Sam Altman.",
      B(0, 1, NUM(0, 1000000, 60, "", label="users in ~5 days", size=190, dur=1.2), H("*5 days*", 420, 170, at=1.6))),
    S("📈", "It became one of the fastest growing consumer apps ever.",
      B(0, 1, EMO("📈", 40, 200), H("*record* growth", 330, 160, at=.4))),
    S("🌍", "And it kicked off a global race in AI chatbots and tools. The reason channels like this one exist.",
      B(0, 1, CHK(["30 Nov 2022", "1M users in ~5 days", "Started the AI boom"], 80, step=1.0))),
))

TOPICS = T
assert len(TOPICS) == 21
