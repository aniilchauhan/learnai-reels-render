"""Covers (1080×1920 PNG) and the captions + hashtags PDF for a reel series, rendered with headless Chrome."""
from __future__ import annotations

import base64
import html
import io
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from reels.learnai_engine import FONTS, browser_path

CTA = "💾 Save this & follow @learnai.daily.in for daily tech, explained."
_COL = {"g": "#35d653", "r": "#ff4d4d", "a": "#f5b942"}
_RGB = {"g": "53,214,83", "r": "255,77,77", "a": "245,185,66"}


# Cover palettes per reel theme: bg, text, sub-text, chip colour, chip border, header colour, accent map.
COVER_THEMES = {
    "midnight-purple": dict(bg="#0e0b1a", text="#f3f0ff", sub="#d9d3f0", chip="#a98bff", chip_b="#4b3d86", hdr="#a98bff", hdr2="#9a93b8",
                            col={"g": ("#a98bff", "169,139,255"), "r": ("#ff5d6c", "255,93,108"), "a": ("#ffc35a", "255,195,90")},
                            extra="body{background:radial-gradient(120% 70% at 50% 0%,#1a1236 0%,#0e0b1a 60%)}"),
    "dark": dict(bg="#0d1117", text="#f2f5f8", sub="#d7dce4", chip="#35d653", chip_b="#2c6b3a", hdr="#35d653", hdr2="#8a94a3",
                 col={"g": ("#35d653", "53,214,83"), "r": ("#ff4d4d", "255,77,77"), "a": ("#f5b942", "245,185,66")}, extra=""),
    "notebook": dict(bg="#ffffff", text="#111111", sub="#3a3f47", chip="#ff5a1f", chip_b="#ffc9b3", hdr="#ff5a1f", hdr2="#7d828c",
                     col={"g": ("#ff5a1f", "255,90,31"), "r": ("#e0352b", "224,53,43"), "a": ("#e09a00", "224,154,0")},
                     extra="body{background-image:linear-gradient(#eef1f6 2px,transparent 2px),linear-gradient(90deg,#eef1f6 2px,transparent 2px);"
                           "background-size:54px 54px} .sub u{background:#ffd43b;text-decoration:none;padding:0 8px;border-radius:6px}"),
    "finance-blue": dict(bg="#f3f6fb", text="#0f1b2d", sub="#3b4a60", chip="#1f6feb", chip_b="#bcd3fa", hdr="#1f6feb", hdr2="#6b7a90",
                         col={"g": ("#1f6feb", "31,111,235"), "r": ("#e0352b", "224,53,43"), "a": ("#c98a00", "201,138,0")},
                         extra="body{background:linear-gradient(180deg,#f7f9fd,#e6eef9)}"),
    "paper-mint": dict(bg="#f6f3ea", text="#16181d", sub="#3a3f47", chip="#0f9d58", chip_b="#b9e2cb", hdr="#0f9d58", hdr2="#7b7f88",
                       col={"g": ("#0f9d58", "15,157,88"), "r": ("#e0352b", "224,53,43"), "a": ("#c98a00", "201,138,0")}, extra=""),
    "cream-gold": dict(bg="#fbf5e8", text="#1d2a22", sub="#3d4a40", chip="#b8821b", chip_b="#ead7a8", hdr="#1f6b46", hdr2="#8a7d64",
                       col={"g": ("#b8821b", "184,130,27"), "r": ("#e0352b", "224,53,43"), "a": ("#b8821b", "184,130,27")}, extra=""),
}


def cover_html(cover: tuple, theme: str = "dark", header: str = "LEARN AI DAILY · TECH EXPLAINED") -> str:
    e, l1, l2, col, sub, chips = cover
    th = COVER_THEMES.get(theme or "dark", COVER_THEMES["dark"])
    accent, rgb = th["col"][col]
    chip = "".join(f'<span class="chip">{html.escape(c)}</span>' for c in chips)
    l2s = 110 if len(l2) > 16 else 150
    l1s = 150 if len(l1) <= 14 else 122 if len(l1) <= 19 else 100
    return f"""<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Bebas;src:url(fonts/Bebas.woff2)}}@font-face{{font-family:J;font-weight:500;src:url(fonts/Jakarta.woff2)}}
@font-face{{font-family:J;font-weight:700;src:url(fonts/JakartaB.woff2)}}@font-face{{font-family:M;src:url(fonts/Mono.woff2)}}
body{{margin:0;width:1080px;height:1920px;background:{th['bg']};color:{th['text']};font-family:J;overflow:hidden;position:relative}}
.glow{{position:absolute;left:540px;top:640px;width:1100px;height:1100px;margin:-550px;border-radius:50%;
  background:radial-gradient(circle,rgba({rgb},.22),rgba({rgb},0) 60%)}}
.hdr{{position:absolute;left:56px;right:56px;top:300px;display:flex;justify-content:space-between;font:500 26px M;letter-spacing:2px;color:{th['hdr']}}}
.hdr span{{color:{th['hdr2']};letter-spacing:0}}
.emo{{position:absolute;left:0;right:0;top:420px;text-align:center;font-size:300px;line-height:1;filter:drop-shadow(0 20px 50px rgba({rgb},.40))}}
.chips{{position:absolute;left:0;right:0;top:800px;text-align:center}}
.chip{{display:inline-block;font:500 30px M;color:{th['chip']};border:3px solid {th['chip_b']};border-radius:14px;padding:8px 20px;margin:0 8px;text-transform:uppercase}}
.h{{position:absolute;left:40px;right:40px;top:900px;text-align:center;font-family:Bebas;text-transform:uppercase;line-height:.95}}
.l1{{font-size:{l1s}px}} .l2{{font-size:{l2s}px;color:{accent}}}
.sub{{position:absolute;left:0;right:0;top:1340px;text-align:center;font:500 46px J;color:{th['sub']}}}
.sub u{{text-decoration-color:{accent};text-decoration-thickness:5px;text-underline-offset:10px;font-weight:700;color:{th['text']}}}
{th['extra']}
</style></head><body><div class=glow></div><div class=hdr>{html.escape(header)}<span>@learnai.daily.in</span></div>
<div class=emo>{e}</div><div class=chips>{chip}</div>
<div class=h><div class=l1>{html.escape(l1)}</div><div class=l2>{html.escape(l2)}</div></div>
<div class=sub>{sub}</div></body></html>"""


def _chrome(*args: str) -> None:
    subprocess.run([browser_path(), "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--virtual-time-budget=4000", *args],
                   capture_output=True, timeout=120, check=False)


def render_covers(topics: list[dict], out_dir: Path, fonts: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    with tempfile.TemporaryDirectory(prefix="learnai-covers-") as td:
        work = Path(td)
        (work / "fonts").mkdir()
        for name, rel in FONTS.items():
            shutil.copy2(fonts / rel, work / "fonts" / f"{name}.woff2")
        for n, t in enumerate(topics, 1):
            name = f"{n:02d}-{t['slug']}"
            page = work / f"{name}.html"
            page.write_text(cover_html(t["cover"], t.get("theme") or "dark", t.get("header", "LEARN AI DAILY · TECH EXPLAINED")),
                            encoding="utf-8")
            png = out_dir / f"{name}.png"
            _chrome("--window-size=1080,1920", f"--screenshot={png}", f"file://{page}")
            if not png.exists():
                raise RuntimeError(f"Cover render failed for {name}")
            paths.append(png)
    return paths


def zip_files(files: list[Path], dest: Path) -> Path:
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.name)
    return dest


def captions_pdf(topics: list[dict], covers: list[Path], dest: Path, title: str = "Learn AI Daily — Captions & Hashtags") -> Path:
    from PIL import Image
    cards = []
    for n, (t, cov) in enumerate(zip(topics, covers), 1):
        im = Image.open(cov).convert("RGB").resize((180, 320))
        b = io.BytesIO()
        im.save(b, "JPEG", quality=85)
        cap = html.escape(t["caption"]).replace("\n", "<br>")
        review = (f'<div class="lab" style="color:#c0392b">Check before posting</div><p>{html.escape(t["review"])}</p>'
                  if t.get("review") else "")
        cards.append(f"""<div class=card><img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">
<div class=body><div class=num>REEL {n:02d} · {n:02d}-{t['slug']}.mp4</div><h2>{html.escape(t['title'])}</h2>
<div class=lab>Caption</div><p>{cap}<br><br>{html.escape(CTA)}</p>
<div class=lab>Hashtags</div><p class=tags>{html.escape(t['tags'])}</p>{review}</div></div>""")
    doc = f"""<!doctype html><html><head><meta charset=utf-8><style>
@page{{size:A4;margin:14mm}}
body{{font-family:Arial,sans-serif;color:#1a1f27;font-size:11pt;line-height:1.45}}
h1{{font-size:22pt;margin:0 0 4px}} .intro{{color:#5d6675;margin-bottom:16px}}
.card{{display:flex;gap:16px;border:1px solid #dde2e8;border-radius:12px;padding:14px;margin-bottom:12px;break-inside:avoid}}
.card img{{width:90px;height:160px;border-radius:8px;flex:none}}
.num{{font:600 8.5pt monospace;color:#1f9e3a}} h2{{font-size:14pt;margin:2px 0 8px}}
.lab{{font:700 8pt Arial;color:#8a94a3;text-transform:uppercase;letter-spacing:1px;margin-top:6px}}
p{{margin:3px 0}} .tags{{color:#1d6fd6}}
</style></head><body><h1>{html.escape(title)}</h1>
<div class=intro>Copy each caption + hashtags with the matching video and cover (same numbers in the covers ZIP).</div>
{''.join(cards)}</body></html>"""
    with tempfile.TemporaryDirectory() as td:
        page = Path(td) / "captions.html"
        page.write_text(doc, encoding="utf-8")
        _chrome("--no-pdf-header-footer", f"--print-to-pdf={dest}", f"file://{page}")
    if not dest.exists():
        raise RuntimeError("Captions PDF render failed")
    return dest
