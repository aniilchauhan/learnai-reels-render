"""JSON spec format for Learn AI Daily reels, so reels can be written by hand or by an AI model.

{
  "slug": "how-gps-finds-you", "title": "How GPS finds you",
  "cover": {"emoji": "📍", "line1": "Your phone finds you", "line2": "without sending a thing",
            "color": "g", "sub": "How <u>GPS</u> actually works", "chips": ["~31 satellites", "atomic clocks"]},
  "caption": "…", "tags": "#gps #tech …",
  "scenes": [
    {"icon": "📍", "line": "Voiceover sentence(s).",
     "beats": [{"from": 0, "to": 0.5, "items": [{"type": "H", "text": "found *anywhere*", "top": 460}]}]}
  ]
}

`spec_to_topic` validates everything and raises SpecError with a list of readable problems,
which the AI generator feeds back to the model on retry.
"""
from __future__ import annotations

import inspect
import json
import re
from pathlib import Path

from reels import learnai_engine as E

COMPONENTS = {n: getattr(E, n) for n in
              ["H", "LAB", "EMO", "BUB", "STAMP", "NUM", "TILES", "FLOW", "BARS", "TOKS", "VS", "CHK", "TERM", "DOTS", "CARD", "WAVE", "SCATTER"]}
COLORS = {"g", "r", "a", "v", "b", "w", "m"}
TEXT_LIMITS = {"H": 44, "LAB": 48, "STAMP": 18, "BUB": 90, "CARD": 160}
TOP_RANGE = (0, 900)


class SpecError(ValueError):
    def __init__(self, problems: list[str]):
        super().__init__("; ".join(problems))
        self.problems = problems


def _plain(s: str) -> str:
    return re.sub(r"[*~^_|]", "", s or "")


def _check_item(it: dict, where: str, problems: list[str]):
    t = it.get("type")
    if t not in COMPONENTS:
        problems.append(f"{where}: unknown type {t!r} (allowed: {', '.join(COMPONENTS)})")
        return None
    fn = COMPONENTS[t]
    sig = inspect.signature(fn.raw)
    kwargs = {k: v for k, v in it.items() if k != "type"}
    unknown = set(kwargs) - set(sig.parameters)
    if unknown:
        problems.append(f"{where}: {t} has unknown fields {sorted(unknown)}; allowed {list(sig.parameters)}")
        return None
    missing = [n for n, p in sig.parameters.items() if p.default is inspect._empty and n not in kwargs]
    if missing:
        problems.append(f"{where}: {t} is missing {missing}")
        return None
    if "top" in kwargs and not (TOP_RANGE[0] <= float(kwargs["top"]) <= TOP_RANGE[1]):
        problems.append(f"{where}: top={kwargs['top']} must be {TOP_RANGE[0]}–{TOP_RANGE[1]}")
    for ck in ("color",):
        if ck in kwargs and kwargs[ck] not in COLORS:
            problems.append(f"{where}: color must be one of {sorted(COLORS)}")
    lim = TEXT_LIMITS.get(t)
    for tk in ("text",):
        if lim and tk in kwargs and len(_plain(str(kwargs[tk]))) > lim:
            problems.append(f"{where}: {t} text is {len(_plain(str(kwargs[tk])))} chars, max {lim}")
    if t == "H":
        words = re.sub(r"[*~^_]", "", kwargs.get("text", "")).replace("|", " ").split()
        size = int(kwargs.get("size", 150))
        if words and max(len(w) for w in words) * size * 0.40 > 1060:
            problems.append(f"{where}: word too wide for headline size {size}; use a smaller size")
        if size > 260:
            problems.append(f"{where}: headline size max 260")
    if t in ("TILES", "FLOW"):
        items = kwargs.get("items") or []
        if not 2 <= len(items) <= 4:
            problems.append(f"{where}: {t} needs 2–4 items")
        elif t == "FLOW" and len(items) > 3:
            problems.append(f"{where}: FLOW allows at most 3 steps")
        for x in items:
            if not isinstance(x, (list, tuple)) or len(x) < 2 or len(_plain(str(x[1]))) > 18:
                problems.append(f"{where}: {t} items must be [emoji, label≤18 chars]")
                break
        kwargs["items"] = [tuple(x) for x in items]
    if t == "BARS":
        rows = kwargs.get("rows") or []
        if not 2 <= len(rows) <= 4:
            problems.append(f"{where}: BARS needs 2–4 rows")
        for r in rows:
            if not isinstance(r, (list, tuple)) or len(r) != 3 or r[2] not in COLORS or not 0 <= float(r[1]) <= 100:
                problems.append(f"{where}: BARS rows must be [label, 0-100, color]")
                break
        kwargs["rows"] = [tuple(r) for r in rows]
    if t == "VS":
        for side in ("left", "right"):
            v = kwargs.get(side)
            if not isinstance(v, (list, tuple)) or len(v) != 4:
                problems.append(f"{where}: VS {side} must be [label, big, small, color]")
            else:
                kwargs[side] = tuple(v)
    if t == "CHK" and not 1 <= len(kwargs.get("items") or []) <= 4:
        problems.append(f"{where}: CHK needs 1–4 items")
    if t == "TOKS" and len(kwargs.get("words") or []) > 8:
        problems.append(f"{where}: TOKS max 8 words")
    if t == "TERM" and (len(kwargs.get("lines") or []) > 4 or any(len(l) > 42 for l in kwargs.get("lines") or [])):
        problems.append(f"{where}: TERM max 4 lines of ≤42 chars")
    if t == "DOTS" and int(kwargs.get("cols", 0)) * int(kwargs.get("cell", 30)) > 1000:
        problems.append(f"{where}: DOTS too wide (cols × cell must be ≤ 1000)")
    if t == "SCATTER" and (not 2 <= len(kwargs.get("points") or []) <= 12 or
                           any(not (0 <= float(p[0]) <= 1000 and 0 <= float(p[1]) <= 500) for p in kwargs.get("points") or [])):
        problems.append(f"{where}: SCATTER needs 2–12 points with x 0–1000, y 0–500")
    if t == "NUM" and float(kwargs.get("size", 240)) > 300:
        problems.append(f"{where}: NUM size max 300")
    return (fn, kwargs)


def spec_to_topic(spec: dict) -> dict:
    problems: list[str] = []
    for key in ("slug", "title", "scenes"):
        if not spec.get(key):
            problems.append(f"missing '{key}'")
    if problems:
        raise SpecError(problems)
    if not re.fullmatch(r"[a-z0-9-]{3,60}", spec["slug"]):
        problems.append("slug must be lowercase-kebab-case, 3–60 chars")
    scenes_in = spec["scenes"]
    if not 5 <= len(scenes_in) <= 7:
        problems.append(f"need 5–7 scenes (the follow scene is added automatically), got {len(scenes_in)}")
    total_words = 0
    built = []
    for si, sc in enumerate(scenes_in, 1):
        line = str(sc.get("line", "")).strip()
        n = len(line.split())
        total_words += n
        if not 6 <= n <= 34:
            problems.append(f"scene {si}: voiceover line has {n} words (6–34)")
        if not sc.get("icon"):
            problems.append(f"scene {si}: missing icon emoji")
        beats = []
        bl = sc.get("beats") or []
        if not 1 <= len(bl) <= 3:
            problems.append(f"scene {si}: needs 1–3 beats")
        prev = 0.0
        for bi, b in enumerate(bl, 1):
            frm, to = float(b.get("from", 0)), float(b.get("to", 1))
            if abs(frm - prev) > 1e-6 or not frm < to <= 1:
                problems.append(f"scene {si} beat {bi}: beats must tile 0→1 in order (got {frm}→{to})")
            prev = to
            items = b.get("items") or []
            if not 1 <= len(items) <= 4:
                problems.append(f"scene {si} beat {bi}: needs 1–4 items")
            comps = []
            for ii, it in enumerate(items, 1):
                r = _check_item(dict(it), f"scene {si} beat {bi} item {ii}", problems)
                if r:
                    fn, kw = r
                    try:
                        comps.append(fn(**kw))
                    except Exception as exc:  # bad value types
                        problems.append(f"scene {si} beat {bi} item {ii}: {exc}")
            beats.append(E.Beat(frm, to, tuple(comps)))
        if bl and abs(prev - 1) > 1e-6:
            problems.append(f"scene {si}: last beat must end at 1")
        built.append(E.Scene(sc.get("icon", "•"), line, tuple(beats)))
    if not 80 <= total_words <= 150:
        problems.append(f"voiceover totals {total_words} words; aim for 100–135 (about 40–50 s)")
    cover = spec.get("cover") or {}
    for k in ("emoji", "line1", "line2", "sub"):
        if not cover.get(k):
            problems.append(f"cover.{k} missing")
    if cover.get("color", "g") not in ("g", "r", "a"):
        problems.append("cover.color must be g, r or a")
    if len(cover.get("line1", "")) > 22 or len(cover.get("line2", "")) > 24:
        problems.append("cover lines too long (line1 ≤ 22, line2 ≤ 24 chars)")
    if not spec.get("caption") or not spec.get("tags"):
        problems.append("caption and tags are required")
    elif len(spec["tags"].split()) > 12:
        problems.append("max 12 hashtags")
    if problems:
        raise SpecError(problems)
    return dict(slug=spec["slug"], title=spec["title"], scenes=built,
                cover=(cover["emoji"], cover["line1"], cover["line2"], cover.get("color", "g"), cover["sub"], cover.get("chips", [])[:3]),
                caption=spec["caption"], tags=spec["tags"], review=spec.get("review", ""))


def topic_to_spec(topic: dict) -> dict:
    """Exports a Python-built topic (only components with recorded specs)."""
    scenes = []
    for sc in topic["scenes"]:
        beats = []
        for b in sc.beats:
            items = []
            for c in b.comps:
                if not getattr(c, "spec", None):
                    raise ValueError("RAW components can't be exported")
                items.append({k: v for k, v in c.spec.items()})
            beats.append({"from": b.frm, "to": b.to, "items": items})
        scenes.append({"icon": sc.icon, "line": sc.line, "beats": beats})
    out = dict(slug=topic["slug"], title=topic["title"], scenes=scenes)
    if topic.get("cover"):
        e, l1, l2, col, sub, chips = topic["cover"]
        out["cover"] = dict(emoji=e, line1=l1, line2=l2, color=col, sub=sub, chips=chips)
    for k in ("caption", "tags"):
        if topic.get(k):
            out[k] = topic[k]
    return out


def load_series(series: str) -> list[dict]:
    """'builtin21' → the hand-written 21; otherwise a folder of NN-*.json specs."""
    if series == "builtin21":
        from reels.covers_captions_21 import ITEMS
        from reels.topics_21 import TOPICS
        return [{**t, "cover": it["cover"], "caption": it["caption"], "tags": it["tags"]} for t, it in zip(TOPICS, ITEMS)]
    if re.fullmatch(r"[a-z0-9_]+", series) and not Path(series).exists():
        import importlib
        return list(importlib.import_module(f"reels.topics_{series}").TOPICS)  # e.g. 'week2' → reels/topics_week2.py
    files = sorted(Path(series).glob("[0-9][0-9]-*.json"))
    return [spec_to_topic(json.loads(f.read_text(encoding="utf-8"))) for f in files]
