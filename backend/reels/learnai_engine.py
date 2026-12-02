"""Learn AI Daily reel engine — the "sand becomes a chip" look, reusable for any topic.

A topic is a list of scenes; each scene has a chapter icon, one voiceover line and
visual beats. Beats are timed as fractions of their scene, so they follow the voice.

    S("🔮", "Voiceover line…",
      B(0, .5, H("It *predicts*", top=300), STAMP("nope", 380, 560, at=.9)),
      B(.5, 1, BARS([("Canberra", 62, "g")], top=200)))

Components register sound-effect events (pop, whoosh, thud, ding, tick, type, rise),
which are synthesised here and mixed under the voice.
"""
from __future__ import annotations

import asyncio
import html as _html
import json
import re
import shutil
import subprocess
import wave
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

import numpy as np

SR = 48000

# --------------------------------------------------------------------------- components


@dataclass
class C:
    html: str
    events: list = field(default_factory=list)  # (seconds after beat start, kind)


@dataclass
class Beat:
    frm: float
    to: float
    comps: tuple


@dataclass
class Scene:
    icon: str
    line: str
    beats: tuple


def B(frm: float, to: float, *comps: C) -> Beat:
    return Beat(frm, to, comps)


def S(icon: str, line: str, *beats: Beat) -> Scene:
    return Scene(icon, line, beats)


def _rec(fn):
    """Remember the call's arguments on the returned component (used to export JSON specs)."""
    import functools
    import inspect
    sig = inspect.signature(fn)

    @functools.wraps(fn)
    def wrap(*a, **k):
        c = fn(*a, **k)
        bound = sig.bind(*a, **k)
        c.spec = {"type": fn.__name__, **{n: (list(v) if isinstance(v, tuple) else v) for n, v in bound.arguments.items()}}
        return c
    wrap.raw = fn
    return wrap


def mk(text: str) -> str:
    """*green*  ~red~  ^amber^  _muted_  |  = line break."""
    t = _html.escape(text, quote=False)
    t = re.sub(r"\*(.+?)\*", r'<span class="g">\1</span>', t)
    t = re.sub(r"~(.+?)~", r'<span class="r">\1</span>', t)
    t = re.sub(r"\^(.+?)\^", r'<span class="a">\1</span>', t)
    t = re.sub(r"_(.+?)_", r'<span class="m">\1</span>', t)
    return t.replace("|", "<br>")


def _a(s: str) -> str:
    return _html.escape(s, quote=True)


COL = {"g": "var(--green)", "r": "var(--red)", "a": "var(--amber)", "v": "var(--violet)", "b": "var(--blue)",
       "w": "var(--text)", "m": "var(--muted)"}


@_rec
def LAB(text: str, top: int, at: float = 0, color: str = "m") -> C:
    return C(f'<div class="c lab" style="top:{top}px;color:{COL[color]}" data-in="{at}">{mk(text)}</div>')


@_rec
def H(text: str, top: int, size: int = 150, at: float = 0, color: str = "w") -> C:
    return C(f'<div class="c h" style="top:{top}px;font-size:{size}px;color:{COL[color]}" data-in="{at}">{mk(text)}</div>',
             [(at, "pop")])


@_rec
def EMO(e: str, top: int, size: int = 220, at: float = 0, left: int | None = None) -> C:
    pos = f"left:{left}px;right:auto;width:{size + 40}px" if left is not None else ""
    return C(f'<div class="c" style="top:{top}px;font-size:{size}px;line-height:1;{pos}" data-in="{at}" data-bounce="1">{e}</div>',
             [(at, "pop")])


@_rec
def BUB(label: str, text: str, top: int, color: str = "g", at: float = 0, typed: bool = True, strike: bool = False,
        size: int = 48, left: int = 130, right: int = 130) -> C:
    st = ";text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:6px" if strike else ""
    border = "var(--red)" if strike else "var(--line)"
    body = (f'<div style="margin-top:14px{st}" data-type="{at + 0.25}" data-text="{_a(text)}"></div>' if typed
            else f'<div style="margin-top:14px{st}">{mk(text)}</div>')
    lab = f'<div class="lab" style="color:{COL[color]}">{_a(label)}</div>' if label else ""
    ev = [(at, "pop")] + ([(at + 0.25 + i * 0.09, "type") for i in range(int(len(text) / 28 / 0.09))] if typed else [])
    return C(f'<div class="bubble" style="top:{top}px;left:{left}px;right:{right}px;font-size:{size}px;border-color:{border}" '
             f'data-in="{at}">{lab}{body}</div>', ev)


@_rec
def STAMP(text: str, left: int, top: int, at: float = 0.3, rot: float = -8, color: str = "r", size: int = 110) -> C:
    return C(f'<div class="stamp" style="left:{left}px;top:{top}px;rotate:{rot}deg;color:{COL[color]};border-color:{COL[color]};'
             f'font-size:{size}px" data-stamp="{at}">{mk(text)}</div>', [(at + 0.22, "thud")])


@_rec
def NUM(frm: float, to: float, top: int, suffix: str = "", dec: int = 0, color: str = "g", size: int = 240,
        label: str | None = None, under: str | None = None, at: float = 0, dur: float = 1.2, prefix: str = "") -> C:
    lab = f'<div class="lab">{mk(label)}</div>' if label else ""
    und = f'<div class="h2" style="margin-top:6px">{mk(under)}</div>' if under else ""
    start = f"{prefix}{frm:.{dec}f}{suffix}"
    ticks = [(at + 0.1 + i * 0.08, "tick") for i in range(int(dur / 0.08))]
    return C(f'<div class="c" style="top:{top}px" data-in="{at}">{lab}<div class="h" style="font-size:{size}px;color:{COL[color]}" '
             f'data-count="{frm},{to},{dec},{_a(suffix)},{dur}" data-delay="{at + 0.1}" data-prefix="{_a(prefix)}">{start}</div>{und}</div>',
             ticks)


@_rec
def TILES(items: Iterable[tuple], top: int, step: float = 0.5, at: float = 0, size: int = 250) -> C:
    items = list(items)
    out, ev = [], []
    for i, it in enumerate(items):
        e, label = it[0], it[1]
        col = COL[it[2]] if len(it) > 2 else "var(--line)"
        t = at + i * step
        out.append(f'<div class="tile" style="width:{size}px;height:{size}px;border-color:{col}" data-in="{t}">'
                   f'<span class="e" style="font-size:{int(size * .44)}px">{e}</span>{mk(label)}</div>')
        ev.append((t, "pop"))
    return C(f'<div class="tiles" style="top:{top}px">{"".join(out)}</div>', ev)


@_rec
def FLOW(items: Iterable[tuple], top: int, step: float = 0.6, at: float = 0, size: int = 200) -> C:
    """Horizontal chain of steps joined by arrows; each lights up in turn."""
    items = list(items)
    out, ev = [], []
    for i, (e, label) in enumerate(items):
        t = at + i * step
        if i:
            out.append(f'<div class="arrow" data-on="{t - 0.1}">→</div>')
        out.append(f'<div class="node" style="width:{size}px" data-on="{t}"><div class="nb" style="width:{size}px;height:{size}px;'
                   f'font-size:{int(size * .45)}px">{e}</div><div class="nl">{mk(label)}</div></div>')
        ev.append((t, "pop"))
    return C(f'<div class="flow" style="top:{top}px">{"".join(out)}</div>', ev)


@_rec
def BARS(rows: Iterable[tuple], top: int, at: float = 0.2, step: float = 0.25, unit: str = "%", show: bool = True) -> C:
    out, ev = [], []
    for i, (label, pct, col) in enumerate(rows):
        t = at + i * step
        pc = (f'<span class="pc" style="color:{COL[col]}" data-count="0,{pct},0,{unit},0.8" data-delay="{t}">0{unit}</span>'
              if show else "")
        out.append(f'<div class="row"><span class="lbl">{mk(label)}</span><span class="bar"><i style="background:{COL[col]}" '
                   f'data-bar="{min(pct, 100)},{t}"></i></span>{pc}</div>')
        ev.append((t, "rise"))
    return C(f'<div style="position:absolute;left:0;right:0;top:{top}px">{"".join(out)}</div>', ev)


@_rec
def TOKS(words: Iterable[str], top: int, at: float = 0, step: float = 0.15, last: str | None = None) -> C:
    out, ev = [], []
    words = list(words)
    for i, w in enumerate(words):
        t = at + i * step
        out.append(f'<span class="tok" data-in="{t}">{mk(w)}</span>')
        ev.append((t, "tick"))
    if last:
        t = at + len(words) * step + 0.3
        out.append(f'<span class="tok" style="border-color:var(--green);color:var(--green)" data-in="{t}">{mk(last)}</span>')
        ev.append((t, "pop"))
    return C(f'<div class="c" style="top:{top}px;left:60px;right:60px">{"".join(out)}</div>', ev)


@_rec
def VS(left: tuple, right: tuple, top: int = 80, at: float = 0, gap: float = 0.8, size: int = 240) -> C:
    """Two score cards: (label, big text, small text, colour)."""
    def card(x, d, t):
        lab, big, small, col = d
        return (f'<div class="score" style="left:{x}px;top:{top}px" data-in="{t}"><div class="lab" style="margin-top:40px">{mk(lab)}</div>'
                f'<div class="n" style="color:{COL[col]};font-size:{size}px">{mk(big)}</div><div class="lab">{mk(small)}</div></div>')
    return C(card(80, left, at) + card(600, right, at + gap), [(at, "pop"), (at + gap, "pop")])


@_rec
def CHK(items: Iterable[str], top: int, at: float = 0.2, step: float = 1.0) -> C:
    out, ev = [], []
    for i, it in enumerate(items):
        t = at + i * step
        out.append(f'<div class="chk" data-on="{t}"><span class="box">✓</span>{mk(it)}</div>')
        ev.append((t, "ding"))
    return C(f'<div style="position:absolute;left:0;right:0;top:{top}px">{"".join(out)}</div>', ev)


@_rec
def TERM(lines: Iterable[str], top: int, at: float = 0.2, title: str = "terminal") -> C:
    out, ev, t = [], [(at, "pop")], at + 0.2
    for ln in lines:
        out.append(f'<div data-type="{t}" data-text="{_a(ln)}"></div>')
        n = max(1, int(len(ln) / 28 / 0.09))
        ev += [(t + i * 0.09, "type") for i in range(n)]
        t += len(ln) / 28 + 0.25
    return C(f'<div class="term" style="top:{top}px" data-in="{at}"><div class="lab" style="margin-bottom:14px">● ● ●  {_a(title)}</div>'
             f'{"".join(out)}</div>', ev)


@_rec
def DOTS(cols: int, rows: int, top: int, color: str = "g", odd: tuple | None = None, at: float = 0.1, cell: int = 30,
         note: str | None = None) -> C:
    cells = []
    for r in range(rows):
        for c in range(cols):
            is_odd = odd and (r, c) == tuple(odd)
            col = "var(--red)" if is_odd else COL[color]
            d = at + (r * cols + c) * (0.9 / (rows * cols))
            cells.append(f'<i style="background:{col}" data-in="{d:.3f}"></i>')
    w = cols * cell
    nt = f'<div class="lab" style="margin-top:20px;color:var(--red)">{mk(note)}</div>' if note else ""
    return C(f'<div class="c" style="top:{top}px"><div class="dots" style="width:{w}px;grid-template-columns:repeat({cols},{cell}px);'
             f'grid-auto-rows:{cell}px">{"".join(cells)}</div>{nt}</div>', [(at, "rise")])


@_rec
def CARD(inner: str, top: int, at: float = 0, left: int = 130, right: int = 130, rot: float = 0) -> C:
    return C(f'<div class="bubble" style="top:{top}px;left:{left}px;right:{right}px;rotate:{rot}deg" data-in="{at}">{inner}</div>',
             [(at, "pop")])


@_rec
def SCATTER(emoji: str, points: list, top: int, step: float = 0.15, size: int = 56, at: float = 0) -> C:
    """Emoji scattered at [x, y] points (px inside a 1080-wide band), popping in one by one."""
    spans = "".join(f'<span style="position:absolute;left:{int(x)}px;top:{int(y)}px;font-size:{size}px" data-in="{at + i * step:.2f}">{emoji}</span>'
                    for i, (x, y) in enumerate(points))
    h = max(int(y) for _, y in points) + size + 10
    return C(f'<div class="c" style="top:{top}px;height:{h}px">{spans}</div>', [(at + i * step, "tick") for i in range(len(points))])


@_rec
def WAVE(top: int, label: str, amp: float = 55, phase: float = 0.0, color: str = "g", at: float = 0, height: int = 170) -> C:
    """Animated sine wave (amp 0 = flat line). phase 3.14 = flipped."""
    return C(f'<div class="c" style="top:{top}px" data-in="{at}"><div class="lab" style="color:{COL[color]}">{mk(label)}</div>'
             f'<svg width="860" height="{height}" data-wave="{amp},{phase}" style="margin-top:6px"><path fill="none" stroke="{COL[color]}" '
             f'stroke-width="9" stroke-linecap="round"/></svg></div>', [(at, "pop")])


def RAW(html_: str, events: list | None = None) -> C:
    return C(html_, events or [])


# --------------------------------------------------------------------------- page

CSS = r"""
@font-face{font-family:Bebas;src:url(fonts/Bebas.woff2)}
@font-face{font-family:Jakarta;font-weight:500;src:url(fonts/Jakarta.woff2)}
@font-face{font-family:Jakarta;font-weight:700;src:url(fonts/JakartaB.woff2)}
@font-face{font-family:Mono;src:url(fonts/Mono.woff2)}
:root{--bg:#0d1117;--card:#151b24;--line:#27303d;--text:#f2f5f8;--muted:#8a94a3;--green:#35d653;--red:#ff4d4d;--amber:#f5b942;--violet:#9b7bff;--blue:#4aa8ff}
html,body{margin:0;background:#000}
#reel{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--bg);font-family:Jakarta,sans-serif;color:var(--text)}
#glow{position:absolute;left:540px;top:760px;width:1200px;height:1200px;margin:-600px 0 0 -600px;border-radius:50%;
  background:radial-gradient(circle,rgba(53,214,83,.16),rgba(53,214,83,0) 60%)}
#prog{position:absolute;left:0;top:0;height:8px;background:var(--green);box-shadow:0 0 18px var(--green)}
#hdr{position:absolute;left:56px;right:56px;top:44px;display:flex;justify-content:space-between;font:500 26px Mono;letter-spacing:2px}
#hdr b{color:var(--green);font-weight:500} #hdr span{color:var(--muted);letter-spacing:0}
#track{position:absolute;left:56px;right:56px;top:112px;display:flex;align-items:center}
.ic{width:84px;height:84px;border-radius:22px;display:flex;align-items:center;justify-content:center;font-size:42px;
  border:3px solid transparent;filter:grayscale(1);opacity:.35}
.ic.done{filter:none;opacity:1;border-color:#2c6b3a}
.ic.on{filter:none;opacity:1;border-color:var(--green);box-shadow:0 0 22px rgba(53,214,83,.55);background:rgba(53,214,83,.08)}
.ln{flex:1;height:3px;background:#222a35} .ln.done{background:#2c6b3a}
#cap{position:absolute;left:30px;right:30px;top:1300px;text-align:center;font-family:Bebas;font-size:104px;line-height:1.1;letter-spacing:1px}
#cap .w{display:inline-block;margin:0 12px;padding:0 10px;border-radius:12px;border:5px solid transparent}
#cap .w.on{background:var(--green);color:#0d1117;border-color:var(--green);box-shadow:0 0 30px rgba(53,214,83,.45)}
.scene{position:absolute;left:0;right:0;top:260px;height:980px;opacity:0}
#disc{position:absolute;left:0;right:0;top:1500px;text-align:center;font:500 26px Mono;letter-spacing:1px;color:var(--muted);opacity:.85}
.beat{position:absolute;inset:0;opacity:0}
.c{position:absolute;left:0;right:0;text-align:center}
.h{font-family:Bebas;font-size:150px;line-height:.95;text-transform:uppercase}
.h2{font-family:Bebas;font-size:90px;line-height:1;text-transform:uppercase}
.g{color:var(--green)} .r{color:var(--red)} .a{color:var(--amber)} .m{color:var(--muted)}
.lab{font:500 30px Mono;letter-spacing:3px;color:var(--muted);text-transform:uppercase}
.bubble{position:absolute;background:var(--card);border:3px solid var(--line);border-radius:40px;padding:40px 50px;
  font:500 48px/1.35 Jakarta;box-shadow:0 30px 80px rgba(0,0,0,.5)}
.stamp{position:absolute;font-family:Bebas;color:var(--red);border:9px solid var(--red);border-radius:20px;padding:4px 36px;
  letter-spacing:3px;background:rgba(13,17,23,.78);white-space:nowrap;text-transform:uppercase}
.tok{display:inline-block;font:700 50px Jakarta;padding:14px 26px;margin:8px;border-radius:18px;background:var(--card);border:3px solid var(--line)}
.row{display:flex;align-items:center;gap:26px;margin:26px 150px;font:700 50px Jakarta}
.row .lbl{width:300px;text-align:left} .bar{flex:1;height:34px;border-radius:18px;background:#1d2531;overflow:hidden}
.bar i{display:block;height:100%;width:0;border-radius:18px}
.row .pc{width:150px;text-align:right;font:500 44px Mono}
.tiles{position:absolute;left:40px;right:40px;display:flex;justify-content:center;gap:34px}
.tile{border-radius:40px;background:var(--card);border:3px solid var(--line);display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:12px;font:700 34px Jakarta;text-align:center;padding:0 10px;box-sizing:border-box}
.tile .e{line-height:1}
.flow{position:absolute;left:20px;right:20px;display:flex;justify-content:center;align-items:flex-start;gap:6px}
.node{text-align:center;opacity:.28;filter:grayscale(1)} .node.on{opacity:1;filter:none}
.node .nb{border-radius:36px;background:var(--card);border:4px solid var(--line);display:flex;align-items:center;justify-content:center;margin:0 auto}
.node.on .nb{border-color:var(--green);box-shadow:0 0 30px rgba(53,214,83,.35)}
.node .nl{font:700 32px Jakarta;margin-top:16px}
.arrow{font:700 70px Jakarta;color:var(--line);margin-top:50px} .arrow.on{color:var(--green)}
.score{position:absolute;width:400px;height:500px;border-radius:44px;background:var(--card);border:3px solid var(--line);text-align:center}
.score .n{font-family:Bebas;font-size:240px;line-height:1.15}
.chk{display:flex;align-items:center;gap:34px;margin:34px 120px;font:700 60px Jakarta;opacity:.22}
.chk .box{width:80px;height:80px;flex:none;border-radius:20px;border:5px solid var(--line);display:flex;align-items:center;justify-content:center;
  font-size:54px;color:#0d1117}
.chk.on{opacity:1} .chk.on .box{background:var(--green);border-color:var(--green)}
.term{position:absolute;left:100px;right:100px;background:#0a0e14;border:3px solid var(--line);border-radius:30px;padding:36px 44px;
  font:500 38px/1.55 Mono;color:var(--green);min-height:120px}
.dots{display:grid;gap:0;margin:0 auto} .dots i{display:block;width:70%;height:70%;border-radius:50%;margin:15%}
.prof{position:absolute;left:230px;right:230px;top:560px;background:var(--card);border:3px solid var(--line);border-radius:36px;
  padding:34px;display:flex;align-items:center;gap:30px}
.av{width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#5ff27a,#169a32);display:flex;align-items:center;
  justify-content:center;font:400 64px Bebas;color:#0d1117}
.fbtn{position:absolute;left:390px;width:300px;top:800px;height:110px;border-radius:24px;background:#0095f6;color:#fff;font:700 50px/110px Jakarta;text-align:center}
"""

# Light themes: each overrides the palette and the few hard-coded dark tones. "*green*" markup = theme accent.
def _light(bg, card, line, text, muted, accent, acc_rgb, on_accent="#ffffff", extra=""):
    return f"""
:root{{--bg:{bg};--card:{card};--line:{line};--text:{text};--muted:{muted};--green:{accent}}}
#glow{{background:radial-gradient(circle,rgba({acc_rgb},.13),rgba({acc_rgb},0) 60%)}}
.ic{{filter:grayscale(1);opacity:.45}} .ic.done{{border-color:rgba({acc_rgb},.45)}}
.ic.on{{box-shadow:0 6px 18px rgba({acc_rgb},.35);background:rgba({acc_rgb},.10)}}
.ln{{background:{line}}} .ln.done{{background:rgba({acc_rgb},.55)}}
#cap{{color:{text}}} #cap .w.on{{color:{on_accent};box-shadow:0 8px 24px rgba({acc_rgb},.35)}}
.bubble,.score,.tile,.node .nb,.tok{{box-shadow:0 18px 40px rgba(20,25,35,.10)}}
.stamp{{background:rgba(255,255,255,.88)}}
.bar{{background:{line}}}
.chk .box{{color:{on_accent}}}
.term{{background:#14171c;color:#7CF29A}}
.node.on .nb{{box-shadow:0 10px 26px rgba({acc_rgb},.30)}}
.av{{color:{on_accent}}}
#prog{{box-shadow:none}}
{extra}"""


THEMES = {
    "dark": "",
    "midnight-purple": """
:root{--bg:#0e0b1a;--card:#181331;--line:#2d2652;--text:#f3f0ff;--muted:#9a93b8;--green:#a98bff;--violet:#ff7ad9}
#reel{background:radial-gradient(120% 70% at 50% 0%,#1a1236 0%,#0e0b1a 60%)}
#glow{background:radial-gradient(circle,rgba(169,139,255,.16),rgba(169,139,255,0) 60%)}
#prog{box-shadow:0 0 18px rgba(169,139,255,.8)}
.ic.on{box-shadow:0 0 22px rgba(169,139,255,.55);background:rgba(169,139,255,.10)} .ic.done{border-color:#4b3d86}
.ln{background:#2d2652} .ln.done{background:rgba(169,139,255,.55)}
#cap .w.on{color:#0e0b1a;box-shadow:0 0 30px rgba(169,139,255,.5)}
.node.on .nb{box-shadow:0 0 30px rgba(169,139,255,.35)}
.term{color:#c7b6ff}
""",
    "paper-mint": _light("#f6f3ea", "#ffffff", "#e2ddd0", "#16181d", "#7b7f88", "#0f9d58", "15,157,88",
                         extra=".h{color:#16181d}"),
    "finance-blue": _light("#f3f6fb", "#ffffff", "#dde4ef", "#0f1b2d", "#6b7a90", "#1f6feb", "31,111,235",
                           extra="#reel{background:linear-gradient(180deg,#f7f9fd,#eaf0f9)}"),
    "cream-gold": _light("#fbf5e8", "#fffdf7", "#eadfc6", "#1d2a22", "#8a7d64", "#b8821b", "184,130,27",
                         extra=".h{color:#1d2a22} #hdr b{color:#1f6b46}"),
    "notebook": _light("#ffffff", "#ffffff", "#e7e9ee", "#111111", "#7d828c", "#ff5a1f", "255,90,31", on_accent="#111111",
                       extra="#reel{background-color:#fff;background-image:linear-gradient(#eef1f6 2px,transparent 2px),"
                             "linear-gradient(90deg,#eef1f6 2px,transparent 2px);background-size:54px 54px}"
                             " #cap .w.on{background:#ffd43b;border-color:#ffd43b}"),
}


JS = r"""
var CUES=__CUES__,TOTAL=__TOTAL__,WORDS=__WORDS__,ICONS=__ICONS__;
var scenes=[].slice.call(document.querySelectorAll('.scene'));
function cl(x){return x<0?0:x>1?1:x} function ez(x){x=cl(x);return 1-Math.pow(1-x,3)}
function bk(x){x=cl(x);var c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}
var tr=document.getElementById('track'),ics=[],lns=[];
ICONS.forEach(function(e,k){if(k){var l=document.createElement('div');l.className='ln';tr.appendChild(l);lns.push(l)}
  var d=document.createElement('div');d.className='ic';d.textContent=e;tr.appendChild(d);ics.push(d)});
var chunks=[],cur=[];
WORDS.forEach(function(w,k){cur.push(k);var nx=WORDS[k+1];
  if(cur.length==3||/[.,?!:;]$/.test(w.w)||!nx||nx.s-w.e>0.35){chunks.push(cur);cur=[]}});
function clean(w){return w.replace(/[.,?!:;"“”]/g,'').toUpperCase()}
function renderAt(t){
  var si=0;while(si<CUES.length-1&&t>=CUES[si+1])si++;
  scenes.forEach(function(s,k){
    var st=CUES[k],en=k<CUES.length-1?CUES[k+1]:TOTAL,len=en-st,lt=t-st,on=t>=st&&t<en;
    s.style.opacity=on?Math.min(k==0?1:ez(lt/0.25),k<CUES.length-1?cl((en-t)/0.2):1):0;
    if(!on)return;
    s.querySelectorAll('.beat').forEach(function(b){
      var r=b.dataset.b.split(',').map(parseFloat),bs=st+r[0]*len,be=st+r[1]*len,
          bt=t-bs+(k==0&&r[0]==0?0.9:0),bon=t>=bs&&t<be;
      b.style.opacity=bon?Math.min(k==0&&r[0]==0?1:ez(bt/0.22),r[1]<1?cl((be-t)/0.15):1):0;
      b.style.transform=bon?'scale('+(1.06-0.06*ez(bt/0.4))+')':'';
      if(!bon)return;
      b.querySelectorAll('[data-in]').forEach(function(e){var p=ez((bt-parseFloat(e.dataset.in))/0.35);
        e.style.opacity=p;e.style.translate='0 '+(50*(1-p))+'px';
        if(e.dataset.bounce){var q=bt-parseFloat(e.dataset.in);e.style.scale=q<0?0.6:1+0.08*Math.sin(q*9)*Math.exp(-q*3)}});
      b.querySelectorAll('[data-type]').forEach(function(e){var x=e.dataset.text,
        n=Math.floor(cl((bt-parseFloat(e.dataset.type))*28/x.length)*x.length);e.textContent=x.slice(0,n)});
      b.querySelectorAll('[data-bar]').forEach(function(e){var v=e.dataset.bar.split(',');
        e.style.width=(ez((bt-parseFloat(v[1]))/0.7)*parseFloat(v[0]))+'%'});
      b.querySelectorAll('[data-count]').forEach(function(e){var v=e.dataset.count.split(','),
        d=parseFloat(e.dataset.delay||0),p=ez((bt-d)/parseFloat(v[4])),x=parseFloat(v[0])+(parseFloat(v[1])-parseFloat(v[0]))*p;
        var s=x.toFixed(parseInt(v[2]));if(parseInt(v[2])==0&&Math.abs(x)>=10000)s=Math.round(x).toLocaleString('en-US');
        e.textContent=(e.dataset.prefix||'')+s+v[3]});
      b.querySelectorAll('[data-stamp]').forEach(function(e){var p=(bt-parseFloat(e.dataset.stamp))/0.3;
        e.style.opacity=cl(p*2);e.style.scale=p<=0?2.4:(2.4-1.4*bk(p))});
      b.querySelectorAll('[data-on]').forEach(function(e){e.classList.toggle('on',bt>=parseFloat(e.dataset.on))});
      b.querySelectorAll('[data-pulse]').forEach(function(e){var p=bt-parseFloat(e.dataset.pulse);
        e.style.scale=p>0?1+0.06*Math.sin(p*7)*Math.exp(-p*1.5):1});
      b.querySelectorAll('[data-spin]').forEach(function(e){e.style.rotate=(bt*parseFloat(e.dataset.spin))+'deg'});
      b.querySelectorAll('[data-wave]').forEach(function(e){var v=e.dataset.wave.split(','),amp=parseFloat(v[0]),ph=parseFloat(v[1]),
        w=parseFloat(e.getAttribute('width')),h=parseFloat(e.getAttribute('height')),d='';
        for(var x=0;x<=w;x+=8){var y=h/2+amp*Math.sin(x/60+bt*5+ph);d+=(x?'L':'M')+x+' '+y.toFixed(1)}
        e.querySelector('path').setAttribute('d',d)});
    });
  });
  ics.forEach(function(e,k){e.className='ic'+(k<si?' done':k==si?' on':'')});
  lns.forEach(function(e,k){e.className='ln'+(k<si?' done':'')});
  document.getElementById('prog').style.width=(100*t/TOTAL)+'%';
  document.getElementById('glow').style.opacity=0.7+0.3*Math.sin(t*1.4);
  var ci=-1;for(var k=0;k<chunks.length;k++){if(WORDS[chunks[k][0]].s<=t+0.05)ci=k;else break}
  var cap=document.getElementById('cap');
  if(ci<0){cap.innerHTML='';return}
  var ch=chunks[ci],lastEnd=WORDS[ch[ch.length-1]].e;
  if(t>lastEnd+0.6){cap.innerHTML='';return}
  var act=ch[0];ch.forEach(function(k){if(WORDS[k].s<=t+0.03)act=k});
  var html='';ch.forEach(function(k){html+='<span class="w'+(k==act?' on':'')+'">'+clean(WORDS[k].w)+'</span>'});
  cap.innerHTML=html;
  var p=ez((t-WORDS[ch[0]].s)/0.12);cap.style.transform='scale('+(0.9+0.1*p)+')';
}
window.__hf=window.__hf||{};window.__hf.buildReady=window.__hf.buildReady||{};
window.__hf.buildReady.fonts=Promise.race([document.fonts.ready,new Promise(function(r){setTimeout(r,4000)})]).then(function(){renderAt(0)});
window.addEventListener('hf-seek',function(e){renderAt(e.detail.time)});
renderAt(0);

// ---- layout audit: open index.html?audit; results land in the #audit element (used by the quality gate)
function auditLayout(){
  var issues=[];
  function box(el){
    if(/bubble|score|term|stamp/.test(el.className))return el.getBoundingClientRect();
    var L=1e9,T=1e9,R=-1e9,B=-1e9;
    function add(q,sh){if(!q.width||!q.height)return;var d=sh?q.height*0.12:0;L=Math.min(L,q.left);R=Math.max(R,q.right);T=Math.min(T,q.top+d);B=Math.max(B,q.bottom-d)}
    var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n;
    while((n=w.nextNode())){if(!n.textContent.trim())continue;var r=document.createRange();r.selectNodeContents(n);[].forEach.call(r.getClientRects(),function(q){add(q,true)})}
    el.querySelectorAll('svg,.tile,.node,.tok,.bar,.dots,.box,.bubble').forEach(function(x){add(x.getBoundingClientRect(),false)});
    if(L>R)return el.getBoundingClientRect();
    return {left:L,right:R,top:T,bottom:B};
  }
  scenes.forEach(function(s,k){
    var st=CUES[k],en=k<CUES.length-1?CUES[k+1]:TOTAL,len=en-st;
    s.querySelectorAll('.beat').forEach(function(b,bi){
      var r=b.dataset.b.split(',').map(parseFloat);renderAt(st+(r[0]+0.97*(r[1]-r[0]))*len-0.01);
      var kids=[].slice.call(b.children),boxes=kids.map(box);
      kids.forEach(function(e,i){var q=boxes[i],stamp=e.classList.contains('stamp');
        if(q.left<4||q.right>1076)issues.push('scene '+(k+1)+' beat '+(bi+1)+': item '+(i+1)+' is cut off at the side');
        if(q.top<250||q.bottom>(stamp?1290:1275))issues.push('scene '+(k+1)+' beat '+(bi+1)+': item '+(i+1)+' goes outside the visual area (top '+Math.round(q.top-260)+', bottom '+Math.round(q.bottom-260)+' of 1015)');
        e.querySelectorAll('.tile,.bubble,.term,.score,.tok,.nl').forEach(function(x){if(x.scrollWidth>x.clientWidth+4)issues.push('scene '+(k+1)+' beat '+(bi+1)+': text overflows its box in item '+(i+1))});
      });
      for(var i=0;i<kids.length;i++)for(var j=i+1;j<kids.length;j++){
        if(kids[i].classList.contains('stamp')||kids[j].classList.contains('stamp'))continue;
        var a=boxes[i],c=boxes[j],w=Math.min(a.right,c.right)-Math.max(a.left,c.left),h=Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top);
        if(w>20&&h>12)issues.push('scene '+(k+1)+' beat '+(bi+1)+': items '+(i+1)+' and '+(j+1)+' overlap by '+Math.round(h)+'px');
      }
    });
  });
  var pre=document.createElement('pre');pre.id='audit';pre.textContent=JSON.stringify(issues);document.body.appendChild(pre);
}
window.__hf.buildReady.fonts.then(function(){if(location.search.indexOf('audit')>=0)auditLayout()});
"""

END_ICON = "➕"
END_LINE = "Follow Learn AI Daily for more tech, explained."


def end_scene(topic: dict | None = None) -> Scene:
    """Follow card. A series can set topic["end_line"] (voice) and topic["end_tag"] (e.g. "MONEY, EXPLAINED")."""
    topic = topic or {}
    tag = _html.escape(topic.get("end_tag", "TECH, EXPLAINED"))
    return S(END_ICON, topic.get("end_line", END_LINE), B(0, 1,
        RAW('<div class="c h" style="top:60px" data-in="0">FOLLOW<br>FOR MORE</div>', [(0, "pop")]),
        RAW(f'<div class="c h g" style="top:350px;font-size:120px" data-in="0.3">{tag}</div>', [(0.3, "pop")]),
        RAW('<div class="prof" data-in="0.6"><div class="av">AI</div><div><div style="font:700 44px Jakarta">learnai.daily.in</div>'
            '<div class="m" style="font:500 30px Jakarta">Learn AI Daily</div></div></div>', [(0.6, "pop")]),
        RAW('<div class="fbtn" data-in="1.0" data-pulse="1.4">Follow</div>', [(1.4, "ding")])))


def scenes_of(topic: dict) -> list[Scene]:
    return list(topic["scenes"]) + [end_scene(topic)]


def build_html(topic: dict, cues: list[float], total: float, words: list[dict], audio_name: str | None) -> str:
    theme_css = THEMES[topic.get("theme") or "dark"]
    disclaimer = (f'<div id="disc">{_html.escape(topic["disclaimer"])}</div>' if topic.get("disclaimer") else "")
    parts = []
    for sc in scenes_of(topic):
        beats = "".join(f'<div class="beat" data-b="{b.frm},{b.to}">{"".join(c.html for c in b.comps)}</div>' for b in sc.beats)
        parts.append(f'<div class="scene">{beats}</div>')
    audio = (f'<audio id="voice" class="clip" src="{audio_name}" data-start="0" data-duration="{total}" '
             f'data-track-index="2" data-volume="1"></audio>') if audio_name else ""
    js = (JS.replace("__CUES__", json.dumps(cues)).replace("__TOTAL__", str(total))
          .replace("__WORDS__", json.dumps(words)).replace("__ICONS__", json.dumps([s.icon for s in scenes_of(topic)])))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{theme_css}</style></head><body>
<div id="reel" data-composition-id="reel" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
<div id="glow"></div>{"".join(parts)}
<div id="prog"></div><div id="hdr"><b>{_html.escape(topic.get("header", "LEARN AI DAILY · TECH EXPLAINED"))}</b><span>@learnai.daily.in</span></div>
<div id="track"></div><div id="cap"></div>{disclaimer}{audio}
</div><script>{js}</script></body></html>"""


# --------------------------------------------------------------------------- timing + voice

GAP = 0.15


def probe(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def estimate_words(line: str, start: float, dur: float) -> list[dict]:
    words = line.split()
    weights = [len(w) + 2 + (4 if re.search(r"[.?!]$", w) else 0) for w in words]
    total, t, out = sum(weights), start, []
    for w, k in zip(words, weights):
        d = dur * k / total
        out.append({"w": w, "s": round(t, 3), "e": round(t + d * 0.9, 3)})
        t += d
    return out


async def _speak(line: str, voice: str, rate: str, pitch: str, mp3: Path) -> list[dict]:
    import edge_tts
    for attempt in range(4):
        try:
            comm = edge_tts.Communicate(line, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
            words = []
            with open(mp3, "wb") as fh:
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        fh.write(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        s = chunk["offset"] / 1e7
                        words.append({"w": chunk["text"], "s": s, "e": s + chunk["duration"] / 1e7})
            return words
        except Exception:
            if attempt == 3:
                raise
            await asyncio.sleep(3 * (attempt + 1))
    return []


def attach_punctuation(line: str, words: list[dict]) -> list[dict]:
    """edge-tts word boundaries drop punctuation; put it back so captions break on sentences."""
    toks = [t for t in line.split() if re.sub(r"\W", "", t)]
    out, i = [], 0
    for w in words:
        core = re.sub(r"\W", "", w["w"]).lower()
        j = i
        while j < len(toks) and not re.sub(r"\W", "", toks[j]).lower().startswith(core[:3] or "\0"):
            j += 1
        if j < len(toks):
            out.append({**w, "w": toks[j]})
            i = j + 1
        else:
            out.append(w)
    return out


def voiceover(topic: dict, voice: str, rate: str, pitch: str, work: Path):
    parts, cues, words, t = [], [], [], 0.0
    for i, sc in enumerate(scenes_of(topic)):
        mp3 = work / f"line{i}.mp3"
        wb = asyncio.run(_speak(sc.line, voice, rate, pitch, mp3))
        wav = work / f"line{i}.wav"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", f"apad=pad_dur={GAP}",
                        "-ar", str(SR), "-ac", "2", str(wav)], check=True)
        dur = probe(wav)
        cues.append(round(t, 3))
        if wb:
            words += [{"w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)} for w in attach_punctuation(sc.line, wb)]
        else:
            words += estimate_words(sc.line, t, dur - GAP)
        t += dur
        parts.append(wav)
    (work / "lines.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "lines.txt", "voice_raw.wav"],
                   check=True, cwd=work)
    return work / "voice_raw.wav", cues, words


def preview_timing(topic: dict):
    cues, words, t = [], [], 0.0
    for sc in scenes_of(topic):
        dur = len(sc.line.split()) / 2.9 + 0.3
        cues.append(round(t, 3))
        words += estimate_words(sc.line, t, dur - 0.3)
        t += dur + GAP
    return cues, words, round(t, 3)


# --------------------------------------------------------------------------- sound effects

def _env(n, a=0.004, d=None):
    t = np.arange(n) / SR
    att = np.clip(t / a, 0, 1)
    return att * (np.exp(-t / d) if d else 1)


def _sfx_bank() -> dict:
    rng = np.random.default_rng(7)
    b = {}
    n = int(0.42 * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    # whoosh: noise through a sweeping one-pole low-pass, sine envelope
    y, out = 0.0, np.zeros(n)
    cut = 0.02 + 0.25 * np.sin(np.pi * t / t[-1])
    for i in range(n):
        y += cut[i] * (noise[i] - y); out[i] = y
    b["whoosh"] = out / np.abs(out).max() * np.sin(np.pi * t / t[-1]) ** 2 * 0.55
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = 950 * np.exp(-t * 18) + 320
    b["pop"] = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.03) * 0.7
    n = int(0.35 * SR); t = np.arange(n) / SR
    b["thud"] = (np.sin(2 * np.pi * 62 * t) * _env(n, 0.002, 0.12) + 0.5 * rng.standard_normal(n) * _env(n, 0.001, 0.02)) * 0.9
    n = int(0.7 * SR); t = np.arange(n) / SR
    b["ding"] = (np.sin(2 * np.pi * 1318 * t) + 0.4 * np.sin(2 * np.pi * 2637 * t)) * _env(n, 0.002, 0.18) * 0.32
    n = int(0.018 * SR)
    b["tick"] = rng.standard_normal(n) * _env(n, 0.0005, 0.004) * 0.35
    b["type"] = rng.standard_normal(n) * _env(n, 0.0005, 0.003) * 0.22
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 280 + 700 * t / t[-1]
    b["rise"] = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / t[-1]) * 0.18
    return b


def sfx_events(topic: dict, cues: list[float], total: float) -> list[tuple]:
    ev = []
    scs = scenes_of(topic)
    for k, sc in enumerate(scs):
        st = cues[k]
        en = cues[k + 1] if k + 1 < len(cues) else total
        ln = en - st
        for b in sc.beats:
            bs, be = st + b.frm * ln, st + b.to * ln
            shift = 0.9 if (k == 0 and b.frm == 0) else 0.0
            if not (k == 0 and b.frm == 0):
                ev.append((max(0.0, bs - 0.12), "whoosh"))
            seen_tick = set()
            for c in b.comps:
                for rel, kind in c.events:
                    at = bs + rel - shift
                    if bs <= at < be - 0.05:
                        if kind == "tick":  # cap tick density
                            key = round(at * 12)
                            if key in seen_tick:
                                continue
                            seen_tick.add(key)
                        ev.append((at, kind))
    return sorted(ev)


def write_sfx(events: list[tuple], total: float, path: Path) -> None:
    bank = _sfx_bank()
    n = int((total + 1) * SR)
    track = np.zeros(n)
    gain = {"whoosh": 0.6, "pop": 0.45, "thud": 0.8, "ding": 0.55, "tick": 0.35, "type": 0.3, "rise": 0.5}
    for at, kind in events:
        s = bank[kind] * gain.get(kind, 0.5)
        i = int(at * SR)
        j = min(n, i + len(s))
        if i < n:
            track[i:j] += s[: j - i]
    peak = np.abs(track).max() or 1
    track = track / max(peak, 1.0)
    pcm = (np.clip(track, -1, 1) * 32767 * 0.9).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def mix(voice: Path, sfx: Path, out: Path, sfx_db: float = -9.0) -> None:
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(voice), "-i", str(sfx), "-filter_complex",
                    f"[1:a]volume={sfx_db}dB,aformat=channel_layouts=stereo[s];[0:a][s]amix=inputs=2:normalize=0:duration=longest,"
                    "loudnorm=I=-14:TP=-1.5:LRA=11[a]", "-map", "[a]", "-ar", str(SR), str(out)], check=True)


# --------------------------------------------------------------------------- build

FONTS = {
    "Bebas": "bebas-neue/files/bebas-neue-latin-400-normal.woff2",
    "Jakarta": "plus-jakarta-sans/files/plus-jakarta-sans-latin-500-normal.woff2",
    "JakartaB": "plus-jakarta-sans/files/plus-jakarta-sans-latin-700-normal.woff2",
    "Mono": "jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2",
}


def browser_path() -> str:
    """A browser that can open file:// pages. Prefer a real Chrome: snap Chromium (GitHub runners) can't read /tmp."""
    import os
    candidates = [os.environ.get("REEL_BROWSER_PATH"), shutil.which("google-chrome"), shutil.which("google-chrome-stable"),
                  os.environ.get("HYPERFRAMES_BROWSER_PATH"), shutil.which("chromium"), shutil.which("chromium-browser")]
    for c in candidates:
        if c and not c.startswith("/snap/"):
            return c
    for c in candidates:
        if c:
            return c
    raise RuntimeError("No Chrome/Chromium found for the layout audit")


def audit_layout(project_dir: Path) -> list[str]:
    """Loads the composition in headless Chrome and returns layout problems (overflow, overlap)."""
    out = subprocess.run([browser_path(), "--headless=new", "--no-sandbox", "--disable-gpu", "--window-size=1080,1920",
                          "--virtual-time-budget=8000", "--dump-dom", f"file://{project_dir.resolve()}/index.html?audit"],
                         capture_output=True, text=True, timeout=120).stdout
    m = re.search(r'<pre id="audit">(.*?)</pre>', out, re.S)
    if not m:
        raise RuntimeError(f"Layout audit could not load the page with {browser_path()} — check the browser can read {project_dir}")
    return sorted(set(json.loads(_html.unescape(m.group(1)))))


def build_project(topic: dict, work: Path, fonts: Path, voice: str | None, rate: str, pitch: str) -> float:
    (work / "fonts").mkdir(exist_ok=True)
    for name, rel in FONTS.items():
        shutil.copy2(fonts / rel, work / "fonts" / f"{name}.woff2")
    audio_name = None
    if voice:
        raw, cues, words = voiceover(topic, voice, rate, pitch, work)
        total = round(probe(raw) + 0.4, 3)
        write_sfx(sfx_events(topic, cues, total), total, work / "sfx.wav")
        mix(raw, work / "sfx.wav", work / "audio.wav")
        audio_name = "audio.wav"
    else:
        cues, words, total = preview_timing(topic)
    (work / "index.html").write_text(build_html(topic, cues, total, words, audio_name), encoding="utf-8")
    (work / "timing.json").write_text(json.dumps({"cues": cues, "words": words}, indent=1))
    return total
