"""Tests for transform and fade actions."""
import pytest
from pixelreel.primitives.shape import Rect
from pixelreel.actions.transform import MoveTo, MoveBy
from pixelreel.actions.fade import FadeIn, FadeOut
from pixelreel.timeline import Sequence
from pixelreel.scene import Scene


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _rect(**kwargs) -> Rect:
    defaults = dict(x=0.0, y=0.0, w=10, h=10, color="#ffffff")
    defaults.update(kwargs)
    return Rect(**defaults)


# ---------------------------------------------------------------------------
# MoveTo
# ---------------------------------------------------------------------------

def test_move_to_start():
    r = _rect(x=0.0, y=0.0)
    a = MoveTo(r, x=100.0, y=50.0, duration=1.0)
    a.apply(0.0)
    assert r.x == pytest.approx(0.0)
    assert r.y == pytest.approx(0.0)


def test_move_to_end():
    r = _rect(x=0.0, y=0.0)
    a = MoveTo(r, x=100.0, y=50.0, duration=1.0)
    a.apply(1.0)
    assert r.x == pytest.approx(100.0)
    assert r.y == pytest.approx(50.0)


def test_move_to_midpoint():
    r = _rect(x=0.0, y=0.0)
    a = MoveTo(r, x=100.0, y=0.0, duration=1.0)
    a.apply(0.5)
    assert r.x == pytest.approx(50.0)


def test_move_to_uses_init_x_not_current():
    """MoveTo must use _init["x"], not target.x at apply time."""
    r = _rect(x=10.0, y=0.0)
    r.x = 99.0  # corrupt current position
    a = MoveTo(r, x=20.0, y=0.0, duration=1.0)
    a.apply(0.5)
    # Should interpolate from _init["x"]=10, not current 99
    assert r.x == pytest.approx(15.0)


def test_move_to_reset_clears_snapshot():
    r = _rect(x=0.0, y=0.0)
    a = MoveTo(r, x=100.0, y=0.0, duration=1.0)
    a.apply(0.5)
    a.reset()
    assert a._sx is None
    assert a._sy is None


# ---------------------------------------------------------------------------
# MoveBy
# ---------------------------------------------------------------------------

def test_move_by_end():
    r = _rect(x=10.0, y=5.0)
    a = MoveBy(r, dx=50.0, dy=20.0, duration=1.0)
    a.apply(1.0)
    assert r.x == pytest.approx(60.0)
    assert r.y == pytest.approx(25.0)


def test_move_by_midpoint():
    r = _rect(x=0.0, y=0.0)
    a = MoveBy(r, dx=40.0, dy=0.0, duration=1.0)
    a.apply(0.5)
    assert r.x == pytest.approx(20.0)


# ---------------------------------------------------------------------------
# FadeIn / FadeOut
# ---------------------------------------------------------------------------

def test_fade_in_start():
    r = _rect()
    a = FadeIn(r, duration=1.0)
    a.apply(0.0)
    assert r.alpha == pytest.approx(0.0)


def test_fade_in_end():
    r = _rect()
    a = FadeIn(r, duration=1.0)
    a.apply(1.0)
    assert r.alpha == pytest.approx(1.0)


def test_fade_out_start():
    r = _rect()
    a = FadeOut(r, duration=1.0)
    a.apply(0.0)
    assert r.alpha == pytest.approx(1.0)


def test_fade_out_end():
    r = _rect()
    a = FadeOut(r, duration=1.0)
    a.apply(1.0)
    assert r.alpha == pytest.approx(0.0)


# ---------------------------------------------------------------------------
# Integration: actions inside a Scene
# ---------------------------------------------------------------------------

def test_scene_fade_in_mid():
    scene = Scene(name="t", duration=2.0)
    r = _rect(x=10.0, y=10.0)
    scene.add(r)
    scene.at(0.0, FadeIn(r, duration=1.0))

    scene.render_frame(0.5)
    assert r.alpha == pytest.approx(0.5)


def test_scene_move_to_completes():
    scene = Scene(name="t", duration=2.0)
    r = _rect(x=0.0, y=0.0)
    scene.add(r)
    scene.at(0.0, MoveTo(r, x=100.0, y=0.0, duration=1.0))

    scene.render_frame(1.5)  # past end → apply(1.0)
    assert r.x == pytest.approx(100.0)


def test_scene_sequence_actions():
    scene = Scene(name="t", duration=3.0)
    r = _rect(x=0.0, y=0.0)
    scene.add(r)

    seq = Sequence([
        FadeIn(r, duration=0.5),
        MoveTo(r, x=100.0, y=0.0, duration=1.0),
    ])
    scene.at(0.0, seq)

    # At t=0.25: inside FadeIn, alpha should be ~0.5
    scene.render_frame(0.25)
    assert r.alpha == pytest.approx(0.5)


def test_scene_reset_between_renders():
    """render_frame must reset drawables so consecutive calls are independent."""
    scene = Scene(name="t", duration=2.0)
    r = _rect(x=0.0, y=0.0)
    scene.add(r)
    scene.at(0.0, MoveTo(r, x=100.0, y=0.0, duration=1.0))

    scene.render_frame(1.0)   # x → 100
    scene.render_frame(0.0)   # should reset to x=0, no action applied yet
    assert r.x == pytest.approx(0.0)
