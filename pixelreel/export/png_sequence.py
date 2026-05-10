"""PNG and PNG-sequence export."""
from __future__ import annotations
import logging
from pathlib import Path

from ..scene import Scene

logger = logging.getLogger(__name__)


def export_png(scene: Scene, out_path: str | None = None, scale: int = 4, t: float = 0.0) -> Path:
    """Render a single frame of *scene* at time *t* and write it as a PNG.

    Returns the path of the written file.
    """
    if out_path is None:
        out_dir = Path("clips")
        out_dir.mkdir(exist_ok=True)
        dest = out_dir / f"{scene.name}_frame0000.png"
    else:
        dest = Path(out_path)
        dest.parent.mkdir(parents=True, exist_ok=True)

    frame = scene.render_frame(t)
    dest.write_bytes(frame.to_upscaled_png_bytes(scale))
    logger.info("Wrote %s", dest)
    return dest


def export_png_sequence(
    scene: Scene,
    out_dir: str | None = None,
    scale: int = 4,
) -> list[Path]:
    """Render every frame of *scene* as a numbered PNG sequence.

    Files are written to *out_dir* (default: ``clips/<scene_name>/``).
    Returns list of written paths.
    """
    if out_dir is None:
        dest_dir = Path("clips") / scene.name
    else:
        dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)

    paths: list[Path] = []
    for i in range(scene.total_frames):
        t = i / scene.fps
        frame = scene.render_frame(t)
        dest = dest_dir / f"frame{i:04d}.png"
        dest.write_bytes(frame.to_upscaled_png_bytes(scale))
        paths.append(dest)

    logger.info("Wrote %d frames to %s", len(paths), dest_dir)
    return paths
