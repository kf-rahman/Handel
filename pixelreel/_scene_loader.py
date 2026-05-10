"""Load a scene module from a file path and return its `scene` variable."""
from __future__ import annotations
import importlib.util
import sys
from pathlib import Path

from .scene import Scene


def load_scene(scene_file: str) -> Scene:
    """Import *scene_file* as a module and return its ``scene`` attribute.

    Raises ValueError if the module does not define a ``scene`` variable.
    """
    path = Path(scene_file).resolve()
    module_name = f"_pixelreel_scene_{path.stem}"

    # Remove stale cache entry so re-loads work correctly.
    sys.modules.pop(module_name, None)

    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ValueError(f"Cannot load scene from {scene_file!r}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)  # type: ignore[union-attr]

    if not hasattr(module, "scene"):
        raise ValueError(
            f"{scene_file!r} must define a module-level variable named 'scene'"
        )
    return module.scene
