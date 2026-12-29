"""Offline checks for every reel series: no browser, voice or network needed.

Catches the mistakes that otherwise only show up 20+ minutes into a GitHub Actions render:
a series file that doesn't import, a reel missing its cover/caption, a slug reused across series
(PLAN_500.md: "no duplicates of earlier slugs"), captions over Instagram's limits, or a reel whose
HTML can't be built.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))

from reels import learnai_engine as E  # noqa: E402
from reels.spec import load_series  # noqa: E402

SERIES = sorted(p.stem.removeprefix("topics_") for p in (BACKEND / "reels").glob("topics_*.py") if p.stem != "topics_21")
SERIES.append("builtin21")
REQUIRED = ("slug", "title", "scenes", "cover", "caption", "tags")

# Instagram: captions up to 2,200 characters and at most 30 hashtags.
IG_CAPTION_MAX = 2200
IG_HASHTAG_MAX = 30


@pytest.fixture(scope="session")
def all_series():
    return {s: load_series(s) for s in SERIES}


@pytest.fixture(scope="session")
def stub_fonts(tmp_path_factory):
    """build_project copies the @fontsource files; empty stand-ins are enough to build the HTML."""
    root = tmp_path_factory.mktemp("fonts")
    for rel in E.FONTS.values():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(b"")
    return root


@pytest.mark.parametrize("series", SERIES)
def test_series_loads_with_complete_reels(series, all_series):
    reels = all_series[series]
    assert reels, f"{series} has no reels"
    for n, t in enumerate(reels, 1):
        missing = [k for k in REQUIRED if not t.get(k)]
        assert not missing, f"{series} reel {n} ({t.get('slug')}) is missing {missing}"
        assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", t["slug"]), f"{series} reel {n}: slug {t['slug']!r}"


def test_slugs_are_unique_across_all_series(all_series):
    seen: dict[str, str] = {}
    dupes = []
    for series, reels in all_series.items():
        for t in reels:
            if t["slug"] in seen:
                dupes.append(f"{t['slug']} ({seen[t['slug']]} and {series})")
            seen.setdefault(t["slug"], series)
    assert not dupes, "slugs used twice: " + ", ".join(dupes)


@pytest.mark.parametrize("series", SERIES)
def test_captions_fit_instagram_limits(series, all_series):
    for n, t in enumerate(all_series[series], 1):
        text = f"{t['caption']}\n\n{t['tags']}"
        assert len(text) <= IG_CAPTION_MAX, f"{series} reel {n}: caption is {len(text)} chars"
        tags = re.findall(r"#\w+", text)
        assert len(tags) <= IG_HASHTAG_MAX, f"{series} reel {n}: {len(tags)} hashtags"


@pytest.mark.parametrize("series", SERIES)
def test_every_reel_builds_html(series, all_series, stub_fonts, tmp_path):
    for n, t in enumerate(all_series[series], 1):
        work = tmp_path / f"{n:02d}"
        work.mkdir()
        total = E.build_project(t, work, stub_fonts, None, "+8%", "+0Hz")
        assert 5 < total < 180, f"{series} reel {n}: {total:.1f}s"
        assert (work / "index.html").stat().st_size > 1000


def test_topic_numbers_are_checked():
    sys.path.insert(0, str(BACKEND / "scripts"))
    from render_learnai_series import parse_topics

    assert parse_topics("all", 3) == [1, 2, 3]
    assert parse_topics("1,3", 3) == [1, 3]
    for bad in ("0", "4", "-1", "x", ""):
        with pytest.raises(SystemExit):
            parse_topics(bad, 3)


def test_unknown_series_gives_a_clear_error(tmp_path):
    sys.path.insert(0, str(BACKEND / "scripts"))
    from render_learnai_series import available_series, load_topics

    assert set(SERIES) == set(available_series())
    with pytest.raises(SystemExit, match="Unknown series 'howtek'.*howtech2"):
        load_topics("howtek")
    with pytest.raises(SystemExit, match="No reels found"):
        load_topics(str(tmp_path))  # empty spec folder
    assert len(load_topics("howtech2")) > 0
