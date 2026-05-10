"""Arrow and DashedArrow drawables."""
from __future__ import annotations
import math
from ..canvas import PixelBuffer, hex_to_rgba
from .shape import Drawable, Line


def _draw_line_raw(canvas: PixelBuffer, x0: int, y0: int, x1: int, y1: int, rgba) -> None:
    """Bresenham line — reused internally."""
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    while True:
        canvas.set_pixel(x0, y0, rgba)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy; x0 += sx
        if e2 < dx:
            err += dx; y0 += sy


def _fill_triangle(canvas: PixelBuffer, pts: list[tuple], rgba) -> None:
    """Scanline-fill a triangle given three (x, y) float vertices."""
    pts = sorted([(int(p[0]), int(p[1])) for p in pts], key=lambda p: p[1])
    (x0, y0), (x1, y1), (x2, y2) = pts

    def lerp(ya, yb, xa, xb, y):
        return xa if ya == yb else xa + (xb - xa) * (y - ya) / (yb - ya)

    for y in range(y0, y2 + 1):
        if y <= y1:
            lx = lerp(y0, y1, x0, x1, y)
            rx = lerp(y0, y2, x0, x2, y)
        else:
            lx = lerp(y1, y2, x1, x2, y)
            rx = lerp(y0, y2, x0, x2, y)
        for x in range(int(min(lx, rx)), int(max(lx, rx)) + 1):
            canvas.set_pixel(x, y, rgba)


class Arrow(Drawable):
    """Straight line with a filled arrowhead at (x2, y2).

    Args:
        x1, y1: Tail of the arrow.
        x2, y2: Head (tip) of the arrow.
        color: Colour name or hex string.
        head_size: Length of the arrowhead in pixels.
    """

    def __init__(
        self,
        x1: float, y1: float,
        x2: float, y2: float,
        color: str = "white",
        head_size: int = 6,
        palette=None,
    ):
        super().__init__()
        self.x1, self.y1 = float(x1), float(y1)
        self.x2, self.y2 = float(x2), float(y2)
        self.x, self.y = self.x1, self.y1
        self.color = color
        self.head_size = int(head_size)
        self.palette = palette
        self._capture_init(x=float(x1), y=float(y1), alpha=1.0, visible=True)

    def _rgba(self):
        c = self.color
        if not c.startswith("#") and self.palette is not None:
            c = self.palette[c]
        elif not c.startswith("#"):
            from ..palette import DEFAULT
            c = DEFAULT[c]
        r, g, b, a = hex_to_rgba(c)
        return (r, g, b, int(a * self.alpha))

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return
        rgba = self._rgba()
        x1, y1 = int(self.x1), int(self.y1)
        x2, y2 = int(self.x2), int(self.y2)
        dx, dy = x2 - x1, y2 - y1
        length = math.sqrt(dx * dx + dy * dy)
        if length < 1:
            return

        ux, uy = dx / length, dy / length   # unit direction
        px, py = -uy, ux                     # perpendicular
        hs = self.head_size

        # Line body: stop before arrowhead
        lx2 = int(x2 - ux * hs)
        ly2 = int(y2 - uy * hs)
        _draw_line_raw(canvas, x1, y1, lx2, ly2, rgba)

        # Filled arrowhead triangle
        tip = (x2, y2)
        w1 = (x2 - ux * hs + px * hs * 0.55, y2 - uy * hs + py * hs * 0.55)
        w2 = (x2 - ux * hs - px * hs * 0.55, y2 - uy * hs - py * hs * 0.55)
        _fill_triangle(canvas, [tip, w1, w2], rgba)


class DashedArrow(Arrow):
    """Arrow with a dashed line body.

    Args:
        dash: Length of each drawn dash segment (pixels).
        gap: Length of each gap between dashes (pixels).
    """

    def __init__(
        self,
        x1: float, y1: float,
        x2: float, y2: float,
        color: str = "white",
        head_size: int = 6,
        dash: int = 5,
        gap: int = 3,
        palette=None,
    ):
        super().__init__(x1, y1, x2, y2, color=color, head_size=head_size, palette=palette)
        self.dash = int(dash)
        self.gap = int(gap)

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return
        rgba = self._rgba()
        x1, y1 = int(self.x1), int(self.y1)
        x2, y2 = int(self.x2), int(self.y2)
        dx, dy = x2 - x1, y2 - y1
        length = math.sqrt(dx * dx + dy * dy)
        if length < 1:
            return

        ux, uy = dx / length, dy / length
        px, py = -uy, ux
        hs = self.head_size
        body_len = length - hs

        period = self.dash + self.gap
        dist = 0.0
        while dist < body_len:
            seg_end = min(dist + self.dash, body_len)
            sx0 = int(x1 + ux * dist)
            sy0 = int(y1 + uy * dist)
            sx1 = int(x1 + ux * seg_end)
            sy1 = int(y1 + uy * seg_end)
            _draw_line_raw(canvas, sx0, sy0, sx1, sy1, rgba)
            dist += period

        # Arrowhead
        tip = (x2, y2)
        w1 = (x2 - ux * hs + px * hs * 0.55, y2 - uy * hs + py * hs * 0.55)
        w2 = (x2 - ux * hs - px * hs * 0.55, y2 - uy * hs - py * hs * 0.55)
        _fill_triangle(canvas, [tip, w1, w2], rgba)
