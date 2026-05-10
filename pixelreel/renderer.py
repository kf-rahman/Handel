"""Renderer stub — composite rendering lives in Scene.render_frame().

This module will be expanded in later sessions (e.g. caching, batch rendering).
"""
from __future__ import annotations
from .scene import Scene
from .canvas import PixelBuffer


def render_frame(scene: Scene, t: float) -> PixelBuffer:
    """Thin wrapper around Scene.render_frame for external callers."""
    return scene.render_frame(t)
