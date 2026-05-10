"""Sprite drawable — pixel-grid or shape-primitive composition."""
from __future__ import annotations
from ..canvas import PixelBuffer, hex_to_rgba
from .shape import Drawable


class Sprite(Drawable):
    """A drawable backed by a 2-D colour grid (nearest-neighbour scaled).

    Grid cells may be:
    - ``None``  — transparent (skip)
    - A key in *color_map* — resolved to a hex string first
    - A palette key — looked up in *palette* or :data:`~pixelreel.palette.DEFAULT`
    - A hex string ``"#rrggbb"`` — used directly

    Args:
        x, y: Top-left position in canvas pixels.
        grid: 2-D list ``[rows][cols]`` of cell values.
        color_map: Short-key → hex/palette mapping (e.g. ``{"h": "#f4a261"}``).
        palette: Optional palette for named-colour lookup.
        scale: Each grid cell is drawn as a *scale* × *scale* block.
    """

    def __init__(
        self,
        x: float,
        y: float,
        grid: list[list],
        color_map: dict | None = None,
        palette=None,
        scale: int = 1,
    ):
        super().__init__()
        self.x, self.y = float(x), float(y)
        self.grid = grid
        self.color_map: dict = color_map or {}
        self.palette = palette
        self.scale = int(scale)
        self._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True)

    @property
    def grid_w(self) -> int:
        return max((len(row) for row in self.grid), default=0)

    @property
    def grid_h(self) -> int:
        return len(self.grid)

    def _resolve(self, cell) -> tuple[int, int, int, int] | None:
        if cell is None:
            return None
        c: str = self.color_map.get(cell, cell)
        if not c.startswith("#"):
            if self.palette is not None and c in self.palette:
                c = self.palette[c]
            else:
                from ..palette import DEFAULT
                c = DEFAULT[c]
        r, g, b, a = hex_to_rgba(c)
        return (r, g, b, int(a * self.alpha))

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return
        ox, oy = int(self.x), int(self.y)
        s = self.scale
        for row_idx, row in enumerate(self.grid):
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
