"""Character — Drawable with a named-animation state machine."""
from __future__ import annotations
from dataclasses import dataclass, field
from ..canvas import PixelBuffer, hex_to_rgba
from ..primitives.shape import Drawable
from ..timeline import Action


@dataclass
class AnimClip:
    """One named animation: a list of pixel-grid frames, playback fps, and loop flag."""
    frames: list          # list[list[list]] — sequence of 2-D colour grids
    fps: float
    loop: bool = False


class Character(Drawable):
    """A sprite-based drawable with multiple named animation clips.

    Animation methods (``wave``, ``walk_to``) return :class:`~pixelreel.timeline.Action`
    objects to be scheduled with :meth:`~pixelreel.scene.Scene.at`. They do not
    execute immediately.

    Args:
        x, y: Canvas position (top-left of sprite).
        sprite: Default (idle) pixel-grid frame.
        color_map: Short-key → hex/palette mapping used when drawing grids.
        palette: Optional palette for colour resolution.
        scale: Each grid cell is drawn as a *scale* × *scale* block.
    """

    def __init__(
        self,
        x: float = 0,
        y: float = 0,
        sprite: list | None = None,
        color_map: dict | None = None,
        palette=None,
        scale: int = 1,
    ):
        super().__init__()
        self.x, self.y = float(x), float(y)
        self.sprite = sprite or []
        self.color_map: dict = color_map or {}
        self.palette = palette
        self.scale = int(scale)

        self._anims: dict[str, AnimClip] = {}
        self._current_anim: str | None = None
        self._anim_frame: int = 0

        self._capture_init(
            x=float(x),
            y=float(y),
            alpha=1.0,
            visible=True,
            _current_anim=None,
            _anim_frame=0,
        )

    # ------------------------------------------------------------------
    # Animation registration
    # ------------------------------------------------------------------

    def add_anim(self, name: str, frames: list, fps: float, loop: bool = False) -> None:
        """Register a named animation clip."""
        self._anims[name] = AnimClip(frames=frames, fps=fps, loop=loop)

    def set_anim(self, name: str) -> None:
        """Switch to *name* immediately (mutates state; use inside apply() only)."""
        self._current_anim = name
        self._anim_frame = 0

    # ------------------------------------------------------------------
    # High-level animation methods — return Actions, don't execute
    # ------------------------------------------------------------------

    def wave(self, times: int = 1) -> Action:
        """Return an Action that plays the 'wave' animation *times* times."""
        from pixelreel.actions.anim import PlayAnim
        return PlayAnim(self, "wave", times=times)

    def walk_to(self, x: float, y: float, duration: float | None = None) -> Action:
        """Return a Parallel[MoveTo, PlayAnim('walk')] action."""
        from pixelreel.actions.transform import MoveTo
        from pixelreel.actions.anim import PlayAnim
        from pixelreel.timeline import Parallel
        d = duration if duration is not None else max(0.1, abs(x - self.x) / 50.0)
        return Parallel([
            MoveTo(self, x, y, duration=d),
            PlayAnim(self, "walk", duration=d),
        ])

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------

    def _current_grid(self) -> list:
        if self._current_anim and self._current_anim in self._anims:
            anim = self._anims[self._current_anim]
            idx = min(self._anim_frame, len(anim.frames) - 1)
            return anim.frames[idx]
        return self.sprite

    def _resolve(self, cell) -> tuple[int, int, int, int] | None:
        if cell is None:
            return None
        c: str = self.color_map.get(cell, cell)
        if not c.startswith("#"):
            if self.palette is not None and c in self.palette:
                c = self.palette[c]
            else:
                from pixelreel.palette import DEFAULT
                c = DEFAULT[c]
        r, g, b, a = hex_to_rgba(c)
        return (r, g, b, int(a * self.alpha))

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return
        grid = self._current_grid()
        if not grid:
            return
        ox, oy = int(self.x), int(self.y)
        s = self.scale
        for row_idx, row in enumerate(grid):
            for col_idx, cell in enumerate(row):
                if cell is None:
                    continue
                rgba = self._resolve(cell)
                if rgba is None:
                    continue
                px = ox + col_idx * s
                py = oy + row_idx * s
                for dy in range(s):
                    for dx in range(s):
                        canvas.set_pixel(px + dx, py + dy, rgba)
