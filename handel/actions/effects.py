"""Visual effect actions: Pulse, Shake, Flash."""
from __future__ import annotations
import math
from ..timeline import Action


class Pulse(Action):
    """Oscillate a drawable's alpha (breathing / heartbeat effect).

    Alpha varies between ``1 - amplitude`` and ``1.0`` at the given frequency.

    Args:
        target: Any Drawable.
        amplitude: Maximum alpha reduction (0–1). Default 0.35.
        frequency: Oscillations per second. Default 2.
        duration: Total action duration in seconds.
    """

    def __init__(
        self,
        target,
        amplitude: float = 0.35,
        frequency: float = 2.0,
        duration: float = 2.0,
        ease: str = "linear",
    ):
        super().__init__(target=target, duration=duration, ease=ease)
        self.amplitude = float(amplitude)
        self.frequency = float(frequency)

    def apply(self, t: float) -> None:
        phase = t * self.duration * self.frequency * 2 * math.pi
        self.target.alpha = 1.0 - self.amplitude * (1 - math.cos(phase)) / 2


class Shake(Action):
    """Jitter a drawable's position deterministically (no random seed needed).

    Uses overlapping sine waves so x and y shake independently.

    Args:
        target: Any Drawable.
        intensity: Peak displacement in pixels. Default 3.
        duration: Total action duration in seconds.
    """

    def __init__(
        self,
        target,
        intensity: float = 3.0,
        duration: float = 0.4,
        ease: str = "linear",
    ):
        super().__init__(target=target, duration=duration, ease=ease)
        self.intensity = float(intensity)
        self._ix: float | None = None
        self._iy: float | None = None

    def apply(self, t: float) -> None:
        if self._ix is None:
            self._ix = float(self.target._init.get("x", self.target.x))
            self._iy = float(self.target._init.get("y", self.target.y))
        # Decay: full shake at start, quiets at end
        decay = 1.0 - t
        abs_t = t * self.duration
        ox = self.intensity * decay * math.sin(abs_t * 47.3)
        oy = self.intensity * decay * math.sin(abs_t * 31.7 + 1.0)
        self.target.x = self._ix + ox
        self.target.y = self._iy + oy

    def reset(self) -> None:
        super().reset()
        self._ix = None
        self._iy = None


class Flash(Action):
    """Single alpha spike: invisible → fully visible → invisible.

    Useful for a "pop-in" or highlight moment.

    Args:
        target: Any Drawable.
        duration: Total action duration in seconds.
    """

    def __init__(self, target, duration: float = 0.25, ease: str = "linear"):
        super().__init__(target=target, duration=duration, ease=ease)

    def apply(self, t: float) -> None:
        # Sine arch: 0 at t=0, peak 1 at t=0.5, 0 at t=1
        self.target.alpha = math.sin(t * math.pi)
