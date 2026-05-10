"""MP4 export via ffmpeg raw-video pipe."""
from __future__ import annotations
import logging
import subprocess
from pathlib import Path

import numpy as np

from ..scene import Scene

logger = logging.getLogger(__name__)


def _upscale(data: np.ndarray, scale: int) -> np.ndarray:
    """Nearest-neighbor upscale via numpy repeat (fast, no PIL overhead)."""
    if scale == 1:
        return data
    return np.repeat(np.repeat(data, scale, axis=0), scale, axis=1)


def export_mp4(
    scene: Scene,
    out_path: str | None = None,
    scale: int = 4,
    crf: int = 18,
    fps: int | None = None,
) -> Path:
    """Render *scene* to an H.264 MP4 file.

    Pipes raw RGBA frames into ffmpeg's stdin. Requires system ``ffmpeg``.
    """
    try:
        import ffmpeg as ffmpeg_python
    except ImportError:
        raise RuntimeError("ffmpeg-python not installed: pip install ffmpeg-python")

    actual_fps = fps if fps is not None else scene.fps
    w_out = scene.canvas_w * scale
    h_out = scene.canvas_h * scale

    # yuv420p requires even dimensions
    if w_out % 2 != 0 or h_out % 2 != 0:
        raise ValueError(
            f"Output dimensions {w_out}×{h_out} must be even for yuv420p. "
            f"Adjust canvas size or scale factor."
        )

    if out_path is None:
        out_dir = Path("clips")
        out_dir.mkdir(exist_ok=True)
        dest = out_dir / f"{scene.name}.mp4"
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
            pix_fmt="yuv420p",
            vcodec="libx264",
            crf=crf,
            movflags="faststart",
        )
        .overwrite_output()
        .run_async(pipe_stdin=True, quiet=True)
    )

    for i in range(total):
        t = i / actual_fps
        buf = scene.render_frame(t)
        frame_data = _upscale(buf.data, scale)
        process.stdin.write(frame_data.tobytes())
        if i % max(1, total // 10) == 0:
            logger.debug("Encoding frame %d/%d", i + 1, total)

    process.stdin.close()
    ret = process.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited with code {ret}")

    logger.info("Wrote %s", dest)
    return dest
