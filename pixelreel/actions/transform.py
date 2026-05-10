"""Transform actions: MoveTo, MoveBy."""
from __future__ import annotations
from ..timeline import Action


class MoveTo(Action):
    """Animate a drawable's (x, y) from its init position to (tx, ty).

    Start position is captured from *target._init* at construction time.
    For relative movement use :class:`MoveBy` instead.
    """

    def __init__(self, target, x: float, y: float, duration: float, ease: str = "linear"):
        super().__init__(target=target, duration=duration, ease=ease)
        self.tx, self.ty = float(x), float(y)
        self._sx: float | None = None
        self._sy: float | None = None

    def apply(self, t: float) -> None:
        if self._sx is None:
            self._sx = self.target._init.get("x", self.target.x)
            self._sy = self.target._init.get("y", self.target.y)
        self.target.x = self._sx + (self.tx - self._sx) * t
        self.target.y = self._sy + (self.ty - self._sy) * t

    def reset(self) -> None:
        super().reset()
        self._sx = None
        self._sy = None


class MoveBy(Action):
    """Animate a drawable by a relative (dx, dy) offset from its current position.

    Start position is snapshotted on the first :meth:`apply` call so that
    chained ``MoveBy`` actions compose correctly.
    """

    def __init__(self, target, dx: float, dy: float, duration: float, ease: str = "linear"):
        super().__init__(target=target, duration=duration, ease=ease)
        self.dx, self.dy = float(dx), float(dy)
        self._sx: float | None = None
        self._sy: float | None = None

    def apply(self, t: float) -> None:
        if self._sx is None:
            self._sx = float(self.target.x)
            self._sy = float(self.target.y)
        self.target.x = self._sx + self.dx * t
        self.target.y = self._sy + self.dy * t

    def reset(self) -> None:
        super().reset()
        self._sx = None
        self._sy = None
