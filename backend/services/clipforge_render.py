"""Slim HyperFrames runner for the Learn AI Daily reel pipeline.

Only what render_learnai_series.py needs: run `hyperframes render` on a project folder and report progress.
"""
import json
import os
import re
import shutil
import subprocess
import time
from typing import Optional

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENDER_TOOLS_DIR = os.getenv("CLIPFORGE_RENDER_TOOLS", os.path.join(BACKEND_DIR, "render_tools"))
FPS = 30
RENDER_TIMEOUT_SEC = 20 * 60
_PROGRESS = re.compile(r"@hf-progress\s+(\{.*\})")


def _bin(name: str) -> str:
    base = os.path.join(RENDER_TOOLS_DIR, "node_modules", ".bin", name)
    if os.name == "nt" and os.path.exists(base + ".cmd"):
        return base + ".cmd"
    return base


def _which(name: str, env_var: str) -> Optional[str]:
    env_path = os.getenv(env_var)
    if env_path and os.path.exists(env_path):
        return env_path
    return shutil.which(name)


def run_hyperframes(project_dir: str, out_path: str, on_progress) -> None:
    """Runs `hyperframes render`; raises RuntimeError with the tail of the log on failure."""
    ffmpeg_path = _which("ffmpeg", "HYPERFRAMES_FFMPEG_PATH")
    ffprobe_path = _which("ffprobe", "HYPERFRAMES_FFPROBE_PATH")
    env = {
        **os.environ,
        "HYPERFRAMES_NO_TELEMETRY": "1",
        "DO_NOT_TRACK": "1",
        "HYPERFRAMES_NO_UPDATE_CHECK": "1",
        "HYPERFRAMES_NO_CAPTURE_DOTENV": "1",
        **({"HYPERFRAMES_FFMPEG_PATH": ffmpeg_path} if ffmpeg_path else {}),
        **({"HYPERFRAMES_FFPROBE_PATH": ffprobe_path} if ffprobe_path else {}),
    }
    cmd = [_bin("hyperframes"), "render", project_dir, "-o", out_path, "--fps", str(FPS),
           "--quality", "delivery", "--format", "mp4"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                            encoding="utf-8", errors="replace", env=env, cwd=project_dir)
    tail = []
    deadline = time.time() + RENDER_TIMEOUT_SEC
    assert proc.stdout is not None
    for line in proc.stdout:
        tail = (tail + [line.rstrip()])[-25:]
        m = _PROGRESS.search(line)
        if m:
            try:
                info = json.loads(m.group(1))
                on_progress(int(info.get("pct", 0)), str(info.get("code", "")))
            except (ValueError, TypeError):
                pass
        if time.time() > deadline:
            proc.kill()
            raise RuntimeError("Render took too long and was stopped.")
    code = proc.wait()
    if code != 0 or not os.path.exists(out_path):
        print("\n".join(tail))
        raise RuntimeError(f"Render failed (exit {code})")
