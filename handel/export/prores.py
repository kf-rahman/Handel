"""ProRes 4444 export (alpha channel preserved) for Premiere compositing."""
from __future__ import annotations
import logging
from pathlib import Path

import numpy as np

from ..scene import Scene

logger = logging.getLogger(__name__)


def _upscale(data: np.ndarray, scale: int) -> np.ndarray:
    if scale == 1:
        return data
    return np.repeat(np.repeat(data, scale, axis=0), scale, axis=1)


def export_prores(
    scene: Scene,
    out_path: str | None = None,
    scale: int = 4,
    fps: int | None = None,
) -> Path:
    """Render *scene* to a ProRes 4444 MOV with full alpha channel.

    Use this when you need to composite the animation over custom backgrounds
    in Premiere or After Effects. Requires system ``ffmpeg``.
    """
    try:
        import ffmpeg as ffmpeg_python
    except ImportError:
        raise RuntimeError("ffmpeg-python not installed: pip install ffmpeg-python")

    actual_fps = fps if fps is not None else scene.fps
    w_out = scene.canvas_w * scale
    h_out = scene.canvas_h * scale

    if out_path is None:
        out_dir = Path("clips")
        out_dir.mkdir(exist_ok=True)
        dest = out_dir / f"{scene.name}.mov"
    else:
        dest = Path(out_path)
        dest.parent.mkdir(parents=True, exist_ok=True)

    total = int(round(scene.duration * actual_fps))

    process = (
        ffmpeg_python
        .input(
            "pipe:0",
            format="rawvideo",
            pix_fmt="rgba",
            s=f"{w_out}x{h_out}",
            r=actual_fps,
        )
        .output(
            str(dest),
            vcodec="prores_ks",
            pix_fmt="yuva444p10le",
            profile="4",        # ProRes 4444
            vendor="apl0",
            r=actual_fps,
        )
        .overwrite_output()
        .run_async(pipe_stdin=True, quiet=True)
    )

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
