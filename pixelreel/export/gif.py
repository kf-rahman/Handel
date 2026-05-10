"""GIF export via ffmpeg with palette generation."""
from __future__ import annotations
import logging
import subprocess
from pathlib import Path

import numpy as np

from ..scene import Scene

logger = logging.getLogger(__name__)


def _upscale(data: np.ndarray, scale: int) -> np.ndarray:
    if scale == 1:
        return data
    return np.repeat(np.repeat(data, scale, axis=0), scale, axis=1)


def export_gif(
    scene: Scene,
    out_path: str | None = None,
    scale: int = 4,
    fps: int | None = None,
) -> Path:
    """Render *scene* to an animated GIF with palette-optimised colours.

    Uses ffmpeg's ``palettegen`` + ``paletteuse`` filter chain for best quality.
    Requires system ``ffmpeg``.
    """
    actual_fps = fps if fps is not None else scene.fps
    w_out = scene.canvas_w * scale
    h_out = scene.canvas_h * scale

    if out_path is None:
        out_dir = Path("clips")
        out_dir.mkdir(exist_ok=True)
        dest = out_dir / f"{scene.name}.gif"
    else:
        dest = Path(out_path)
        dest.parent.mkdir(parents=True, exist_ok=True)

    total = int(round(scene.duration * actual_fps))

    # ffmpeg filter: generate palette on the fly and apply it
    vf = (
        "split[s0][s1];"
        "[s0]palettegen=max_colors=256:reserve_transparent=0[p];"
        "[s1][p]paletteuse=dither=bayer:bayer_scale=3"
    )

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgba",
        "-s", f"{w_out}x{h_out}",
        "-r", str(actual_fps),
        "-i", "pipe:0",
        "-vf", vf,
        str(dest),
    ]

    process = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                               stderr=subprocess.DEVNULL)

    for i in range(total):
        t = i / actual_fps
        buf = scene.render_frame(t)
        process.stdin.write(_upscale(buf.data, scale).tobytes())

    process.stdin.close()
    ret = process.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited with code {ret} when writing {dest}")

    logger.info("Wrote %s", dest)
    return dest
