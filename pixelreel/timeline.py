"""Action base class and composite actions."""
from __future__ import annotations
from typing import Callable, Any
from .easing import resolve as resolve_easing, linear


class Action:
    """Atomic unit of animation. Subclasses override apply(t) to mutate a target."""

    duration: float = 0.0
    target: Any = None
    ease: Callable[[float], float] = linear

    def __init__(self, target=None, duration: float = 0.0, ease="linear"):
        self.target = target
        self.duration = float(duration)
        self.ease = resolve_easing(ease)
        self._started = False
        self._ended = False

    def apply(self, t: float) -> None:
        """Override. t is eased local time in [0, 1]."""
        pass

    def at_start(self) -> None:
        """Called once when action begins (local_t crosses 0)."""
        pass

    def at_end(self) -> None:
        """Called once when action completes (local_t crosses 1)."""
        pass

    def reset(self) -> None:
        self._started = False
        self._ended = False


class Wait(Action):
    """No-op delay; useful inside Sequence."""

    def __init__(self, duration: float):
        super().__init__(duration=duration)


class Sequence(Action):
    """Run actions one after another. Total duration = sum of children."""

    def __init__(self, actions: list[Action]):
        super().__init__(duration=sum(a.duration for a in actions))
        self.actions = actions

    def apply(self, t: float) -> None:
        absolute_t = t * self.duration
        cursor = 0.0
        for a in self.actions:
            if absolute_t < cursor:
                return
            if absolute_t < cursor + a.duration:
                local = (absolute_t - cursor) / max(a.duration, 1e-9)
                a.apply(a.ease(local))
                return
            a.apply(1.0)
            cursor += a.duration


class Parallel(Action):
    """Run actions simultaneously. Total duration = max of children."""

    def __init__(self, actions: list[Action]):
        super().__init__(duration=max((a.duration for a in actions), default=0.0))
        self.actions = actions

    def apply(self, t: float) -> None:
        absolute_t = t * self.duration
        for a in self.actions:
            if a.duration <= 0:
                a.apply(1.0)
                continue
            local = min(1.0, absolute_t / a.duration)
            a.apply(a.ease(local))
