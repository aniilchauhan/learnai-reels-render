"""Learn AI Daily series pipeline: audit → render reels → covers ZIP + captions PDF.

  --series builtin21               the 21 hand-written reels (backend/reels/topics_21.py)
  --series path/to/specs           a folder of NN-*.json reel specs (e.g. written by generate_reel_specs.py)

Commands
  plan     print the reel numbers as JSON (GitHub Actions matrix)
  audit    build every reel silently and check the layout in headless Chrome
  render   render one reel (--topic N) or all, with voice + sound effects when --voice is given
  package  covers ZIP + captions/hashtags PDF (+ copies any rendered MP4s into the bundle)

  python backend/scripts/render_learnai_series.py render --series builtin21 --topic 5 --voice en-US-GuyNeural
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))
from reels.assets import captions_pdf, render_covers, zip_files  # noqa: E402
from reels.learnai_engine import audit_layout, build_project  # noqa: E402
from reels.spec import load_series  # noqa: E402

DEFAULT_FONTS = Path.home() / "fonts" / "node_modules" / "@fontsource"


def parse_topics(spec: str, count: int) -> list[int]:
    """'all' or '1,2,5' → reel numbers. Rejects 0, negatives and numbers past the end, which would
    otherwise render the wrong reel (topics[-1]) or crash halfway through a CI run."""
    if str(spec).strip() == "all":
        return list(range(1, count + 1))
    try:
        nums = [int(x) for x in str(spec).split(",") if x.strip()]
    except ValueError:
        raise SystemExit(f"--topic must be 'all' or reel numbers like 1,2,3 (got {spec!r})")
    bad = [n for n in nums if not 1 <= n <= count]
    if not nums or bad:
        raise SystemExit(f"--topic {spec!r}: this series has reels 1–{count}")
    return nums


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["plan", "audit", "render", "package"])
    ap.add_argument("--series", default="builtin21")
    ap.add_argument("--topic", default="all", help="1-based number, comma list (1,2,3) or 'all'")
    ap.add_argument("--chunk", type=int, default=1, help="plan: reels per CI job (fewer jobs = less setup time)")
    ap.add_argument("--voice", help="edge-tts voice, e.g. en-US-GuyNeural (omit for silent)")
    ap.add_argument("--rate", default="+8%")
    ap.add_argument("--pitch", default="+0Hz")
    ap.add_argument("--fonts", type=Path, default=DEFAULT_FONTS)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "renders" / "learnai")
    ap.add_argument("--html-only", action="store_true")
    a = ap.parse_args()

    topics = load_series(a.series)
    out = a.out_dir.resolve()
    nums = parse_topics(a.topic, len(topics))

    if a.command == "plan":
        groups = [nums[i:i + a.chunk] for i in range(0, len(nums), a.chunk)]
        print(json.dumps([",".join(map(str, g)) for g in groups] if a.chunk > 1 else nums))
        return

    if a.command == "audit":
        failed = 0
        for n in nums:
            with tempfile.TemporaryDirectory() as td:
                build_project(topics[n - 1], Path(td), a.fonts, None, a.rate, a.pitch)
                problems = audit_layout(Path(td))
            print(f"{n:02d} {topics[n - 1]['slug']}: {'OK' if not problems else problems}")
            failed += bool(problems)
        sys.exit(1 if failed else 0)

    if a.command == "render":
        from services import clipforge_render
        out.mkdir(parents=True, exist_ok=True)
        for n in nums:
            t = topics[n - 1]
            name = f"{n:02d}-{t['slug']}"
            with tempfile.TemporaryDirectory(prefix=f"learnai-{n:02d}-") as td:
                work = Path(td)
                total = build_project(t, work, a.fonts, a.voice, a.rate, a.pitch)
                if a.html_only:
                    shutil.copytree(work, out / name, dirs_exist_ok=True)
                    print(f"{name}: {total:.1f}s (html)")
                    continue
                dest = out / f"{name}.mp4"
                clipforge_render.run_hyperframes(str(work), str(dest), lambda p, s: print(f"[{n:02d}] {p}% {s}", flush=True))
                print(f"RENDERED {dest} ({total:.1f}s)")
        return

    if a.command == "package":
        out.mkdir(parents=True, exist_ok=True)
        covers = render_covers(topics, out / "covers", a.fonts)
        zip_files(covers, out / "covers.zip")
        captions_pdf(topics, covers, out / "captions-hashtags.pdf")
        print(f"Packaged {len(covers)} covers + captions PDF in {out}")


if __name__ == "__main__":
    main()
