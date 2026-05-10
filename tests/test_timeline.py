"""Tests for timeline: Action, Sequence, Parallel, Wait."""
import pytest
from pixelreel.timeline import Action, Wait, Sequence, Parallel


class _Recorder(Action):
    """Action that records the t values it receives."""

    def __init__(self, duration: float):
        super().__init__(duration=duration)
        self.calls: list[float] = []

    def apply(self, t: float) -> None:
        self.calls.append(t)


def test_wait_duration():
    w = Wait(1.5)
    assert w.duration == 1.5


def test_sequence_duration():
    s = Sequence([Wait(1.0), Wait(2.0), Wait(0.5)])
    assert s.duration == pytest.approx(3.5)


def test_parallel_duration():
    p = Parallel([Wait(1.0), Wait(3.0), Wait(2.0)])
    assert p.duration == pytest.approx(3.0)


def test_sequence_applies_in_order():
    a = _Recorder(1.0)
    b = _Recorder(1.0)
    seq = Sequence([a, b])

    seq.apply(0.25)  # absolute_t = 0.5 → inside a
    assert len(a.calls) == 1
    assert len(b.calls) == 0

    seq.apply(0.75)  # absolute_t = 1.5 → inside b
    assert len(b.calls) == 1


def test_parallel_applies_all():
    a = _Recorder(1.0)
    b = _Recorder(2.0)
    par = Parallel([a, b])

    par.apply(0.5)  # absolute_t = 1.0 (duration=2.0)
    assert len(a.calls) == 1
    assert len(b.calls) == 1


def test_action_reset():
    a = Action()
    a._started = True
    a._ended = True
    a.reset()
    assert not a._started
    assert not a._ended
