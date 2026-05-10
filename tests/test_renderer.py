"""Tests for renderer — known scene at known t produces consistent output."""
import hashlib
import pytest
from pixelreel.scene import Scene
from pixelreel.primitives.shape import Rect
from pixelreel.renderer import render_frame


def _make_deterministic_scene() -> Scene:
    scene = Scene(name="det", duration=1.0, canvas_w=32, canvas_h=18)
    scene.add(Rect(x=5, y=5, w=10, h=8, color="#ff0000"))
    return scene


def test_render_frame_deterministic():
    scene = _make_deterministic_scene()
    frame1 = render_frame(scene, 0.0)
    frame2 = render_frame(scene, 0.0)
    assert (frame1.data == frame2.data).all()


def test_render_frame_png_hash_stable():
    scene = _make_deterministic_scene()
    frame = render_frame(scene, 0.0)
    png = frame.to_png_bytes()
    h = hashlib.sha256(png).hexdigest()
    # Run twice; hash must match.
    frame2 = render_frame(scene, 0.0)
    png2 = frame2.to_png_bytes()
    assert hashlib.sha256(png2).hexdigest() == h
