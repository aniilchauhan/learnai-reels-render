# Learn AI Daily — reel renderer

Hand-written explainer reels for [@learnai.daily.in](https://instagram.com/learnai.daily.in), rendered with
HyperFrames (headless Chrome + FFmpeg), an edge-tts male voice, word-synced captions and synthesized sound effects.

This repo is public so GitHub Actions standard runners are free.

## What's here

| path | what it is |
|---|---|
| `backend/reels/topics_<series>.py` | one series each (41 series, 879 reels); `topics_21.py` + `covers_captions_21.py` are the original 21 (`builtin21`) |
| `backend/reels/learnai_engine.py`, `spec.py`, `assets.py` | build each reel's HTML and audio, load series, make covers and the captions PDF |
| `backend/scripts/render_learnai_series.py` | the command-line pipeline (below) |
| `backend/services/clipforge_render.py` | runs HyperFrames to turn a built reel into an MP4 |
| `backend/render_tools/` | Node packages for HyperFrames (`npm ci` here) |
| `backend/tests/` | offline checks for every series |
| `PLAN_500.md` | which series exist, their themes and delivery status |

## Render a series on GitHub

Actions → **Render Learn AI Daily series** → Run workflow → series name (e.g. `howtech2`), optionally a voice and speed.
The run audits the layout, renders the reels 3 per job (up to 10 jobs at once), then publishes the GitHub release
`series-<series>`: every mp4, an all-videos zip, `covers.zip` and `captions-hashtags.pdf`.

If some reels fail and a release already exists, the complete release is kept: use **Re-run failed jobs** and the
release is rebuilt.

## Run locally

Needs Python 3.12, Node 22, `ffmpeg`, Google Chrome or Chromium (set `HYPERFRAMES_BROWSER_PATH` to it if it isn't
found) and the fonts below. `edge-tts` needs internet access for the voice.

```bash
pip install -r backend/requirements.txt
npm ci --prefix backend/render_tools
mkdir -p ~/fonts && npm install --prefix ~/fonts @fontsource/bebas-neue @fontsource/plus-jakarta-sans @fontsource/jetbrains-mono

S=backend/scripts/render_learnai_series.py
python $S list                                       # every series and its reel count
python $S plan    --series howtech2                  # reel numbers (the CI matrix)
python $S audit   --series howtech2                  # build every reel silently, check the layout in headless Chrome
python $S render  --series howtech2 --topic 1 --voice en-US-GuyNeural --out-dir out/videos
python $S render  --series howtech2 --topic 1 --html-only --out-dir out/html   # built HTML only, no browser or ffmpeg
python $S package --series howtech2 --out-dir out/bundle                      # covers.zip + captions-hashtags.pdf
```

`--topic` takes `all` (default), one number or a list like `1,4,7`; numbers outside the series are refused.
Without `--voice` the reel is silent. `--out-dir` defaults to `renders/learnai`, `--fonts` to `~/fonts/node_modules/@fontsource`.
`--series` also accepts a folder of `NN-*.json` reel specs.

## Add a series

1. Copy an existing `backend/reels/topics_<name>.py` and write the new reels (slugs must be unique across all series).
2. Run the checks below, then the **Render** workflow with the new name.
3. Add it to `PLAN_500.md`.

## Check before rendering

```bash
pip install -r backend/requirements-dev.txt
python -m pytest -q backend/tests   # every series loads, slugs unique, captions fit Instagram limits, every reel's HTML builds
```

No browser, voice or network is needed. The same check runs on pull requests that change `backend/`
(**Check series** workflow).

## Shared code

`backend/reels/` and `backend/services/clipforge_render.py` are copies of files kept in another (private) project and
some have since drifted, so an engine fix may be needed in both places.
