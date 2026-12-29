# Learn AI Daily — reel renderer

Hand-written explainer reels for [@learnai.daily.in](https://instagram.com/learnai.daily.in), rendered with
HyperFrames (headless Chrome + FFmpeg), an edge-tts male voice, word-synced captions and synthesized sound effects.

This repo is public so GitHub Actions standard runners are free.

## Render a series

Actions → **Render Learn AI Daily series** → Run workflow → series name (e.g. `howtech2`).
Each series lives in `backend/reels/topics_<series>.py`. Output is published as the GitHub release `series-<series>`:
every mp4, an all-videos zip, `covers.zip` and `captions-hashtags.pdf`.

## Local

```bash
pip install -r backend/requirements.txt
npm install --prefix backend/render_tools
python backend/scripts/render_learnai_series.py audit  --series howtech2
python backend/scripts/render_learnai_series.py render --series howtech2 --topic 1 --out-dir out/videos
```

## Check before rendering

```bash
pip install -r backend/requirements-dev.txt
python -m pytest -q backend/tests   # every series loads, slugs unique, every reel's HTML builds (no browser needed)
```

The same check runs on pull requests that change `backend/` (**Check series** workflow).
