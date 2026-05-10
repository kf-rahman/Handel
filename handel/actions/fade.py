"""Fade actions: FadeIn, FadeOut."""
from __future__ import annotations
from ..timeline import Action


class FadeIn(Action):
    """Animate *target.alpha* from 0 → 1 over *duration* seconds."""

    def __init__(self, target, duration: float, ease: str = "linear"):
        super().__init__(target=target, duration=duration, ease=ease)

    def apply(self, t: float) -> None:
        self.target.alpha = t


class FadeOut(Action):
    """Animate *target.alpha* from 1 → 0 over *duration* seconds."""

    def __init__(self, target, duration: float, ease: str = "linear"):
        super().__init__(target=target, duration=duration, ease=ease)

    def apply(self, t: float) -> None:
        self.target.alpha = 1.0 - t
