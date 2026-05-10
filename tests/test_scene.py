"""Tests for Scene: add, render_frame, scheduled action boundaries."""
import pytest
from pixelreel.scene import Scene
from pixelreel.primitives.shape import Rect
from pixelreel.timeline import Action


class _SetAlpha(Action):
    """Test action: set target.alpha to a fixed value."""

    def __init__(self, target, value: float, duration: float = 1.0):
        super().__init__(target=target, duration=duration)
        self.value = value

    def apply(self, t: float) -> None:
        self.target.alpha = self.value


def _make_scene() -> tuple[Scene, Rect]:
    scene = Scene(name="test", duration=4.0)
    rect = Rect(x=10, y=10, w=20, h=20, color="#ffffff")
    scene.add(rect)
    return scene, rect


def test_render_frame_returns_pixel_buffer():
    scene, _ = _make_scene()
    frame = scene.render_frame(0.0)
    assert frame.w == 320
    assert frame.h == 180


def test_render_frame_bg_color():
    scene, _ = _make_scene()
    frame = scene.render_frame(0.0)
    # Background is "bg" = #0d0f1a = (13, 15, 26, 255)
    assert frame.data[0, 0].tolist() == [13, 15, 26, 255]


def test_action_not_applied_before_start():
    scene, rect = _make_scene()
    action = _SetAlpha(rect, 0.5, duration=1.0)
    scene.at(2.0, action)

    scene.render_frame(1.9)
    assert rect.alpha == pytest.approx(1.0)


def test_action_applied_after_start():
    scene, rect = _make_scene()
    action = _SetAlpha(rect, 0.5, duration=1.0)
    scene.at(2.0, action)

    scene.render_frame(2.5)  # midpoint → t=0.5 → alpha=0.5 (action sets fixed value)
    assert rect.alpha == pytest.approx(0.5)


def test_action_applied_at_end():
    scene, rect = _make_scene()
    action = _SetAlpha(rect, 0.5, duration=1.0)
    scene.at(2.0, action)

    scene.render_frame(3.5)  # past end → apply(1.0) → alpha=0.5
    assert rect.alpha == pytest.approx(0.5)


def test_reset_state_between_frames():
    scene, rect = _make_scene()
    # No actions — each render should reset alpha to 1.0
    rect.alpha = 0.0  # manually corrupt state
    scene.render_frame(0.0)
    assert rect.alpha == pytest.approx(1.0)


def test_total_frames():
    scene = Scene(name="x", duration=2.0, fps=24)
    assert scene.total_frames == 48


def test_add_multiple():
    scene = Scene(name="x", duration=1.0)
    a = Rect(x=0, y=0, w=10, h=10)
    b = Rect(x=10, y=0, w=10, h=10)
    scene.add(a, b)
    assert len(scene.drawables) == 2
