"""Scene: container for drawables and a list of scheduled actions."""
from __future__ import annotations
from dataclasses import dataclass
from .canvas import PixelBuffer, hex_to_rgba
from .palette import Palette, DEFAULT
from .timeline import Action


@dataclass
class _Scheduled:
    start: float
    action: Action


class Scene:
    """A named animation scene with a fixed duration and canvas size.

    Add drawables with add(), schedule actions with at(), then call
    render_frame(t) to get a PixelBuffer at any point in time.
    """

    def __init__(
        self,
        name: str,
        duration: float,
        palette: Palette = DEFAULT,
        canvas_w: int = 320,
        canvas_h: int = 180,
        bg: str = "bg",
        fps: int = 24,
    ):
        self.name = name
        self.duration = float(duration)
        self.palette = palette
        self.canvas_w = canvas_w
        self.canvas_h = canvas_h
        self.bg = bg
        self.fps = fps
        self.drawables: list = []
        self.scheduled: list[_Scheduled] = []

    def add(self, *drawables) -> None:
        """Add one or more drawables to the scene."""
        for d in drawables:
            self.drawables.append(d)

    def at(self, time: float, action) -> None:
        """Schedule action(s) to start at the given absolute scene time."""
        if isinstance(action, list):
            for a in action:
                self.scheduled.append(_Scheduled(start=float(time), action=a))
        else:
            self.scheduled.append(_Scheduled(start=float(time), action=action))

    @property
    def total_frames(self) -> int:
        return int(round(self.duration * self.fps))

    def _resolve_bg(self) -> tuple[int, int, int, int]:
        if self.bg.startswith("#"):
            return hex_to_rgba(self.bg)
        return hex_to_rgba(self.palette[self.bg])

    def render_frame(self, t: float) -> PixelBuffer:
        """Render the scene at absolute time t. Returns a fresh PixelBuffer."""
        # 1. Reset every drawable to its declared init state.
        for d in self.drawables:
            if hasattr(d, "reset_state"):
                d.reset_state()

        # 2. Apply actions in scheduled order.
        for s in sorted(self.scheduled, key=lambda x: x.start):
            if t < s.start:
                continue
            if s.action.duration <= 0:
                if t >= s.start:
                    s.action.apply(1.0)
                continue
            local = (t - s.start) / s.action.duration
            if local >= 1.0:
                s.action.apply(1.0)
            else:
                s.action.apply(s.action.ease(local))

        # 3. Composite drawables onto fresh canvas in z-order.
        canvas = PixelBuffer(self.canvas_w, self.canvas_h)
        canvas.clear(self._resolve_bg())
        for d in sorted(self.drawables, key=lambda x: getattr(x, "z", 0)):
            if getattr(d, "visible", True):
                d.draw(canvas)
        return canvas
