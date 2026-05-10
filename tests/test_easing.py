"""Tests for easing functions: boundary values and resolve()."""
import pytest
from pixelreel.easing import (
    linear, ease_in, ease_out, ease_in_out,
    ease_out_back, ease_out_bounce, resolve, EASINGS,
)


@pytest.mark.parametrize("fn", list(EASINGS.values()))
def test_easing_at_zero(fn):
    assert fn(0.0) == pytest.approx(0.0, abs=1e-9)


@pytest.mark.parametrize("fn", list(EASINGS.values()))
def test_easing_at_one(fn):
    assert fn(1.0) == pytest.approx(1.0, abs=1e-9)


def test_resolve_by_name():
    fn = resolve("ease_in")
    assert callable(fn)
    assert fn(0.5) == pytest.approx(ease_in(0.5))


def test_resolve_callable_passthrough():
    fn = resolve(linear)
    assert fn is linear


def test_resolve_unknown_raises():
    with pytest.raises(ValueError, match="unknown easing"):
        resolve("nonexistent")


def test_linear_midpoint():
    assert linear(0.5) == pytest.approx(0.5)


def test_ease_in_midpoint():
    assert ease_in(0.5) == pytest.approx(0.25)


def test_ease_out_midpoint():
    assert ease_out(0.5) == pytest.approx(0.75)


def test_ease_in_out_symmetry():
    # ease_in_out(0.5) should equal 0.5 exactly by the formula
    assert ease_in_out(0.5) == pytest.approx(0.5, abs=1e-9)
