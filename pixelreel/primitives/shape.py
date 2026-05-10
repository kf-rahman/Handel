"""Primitive drawables: Drawable base, Rect, Circle, Line."""
from __future__ import annotations
from ..canvas import PixelBuffer, hex_to_rgba


class Drawable:
    """Base class for anything that renders onto a PixelBuffer."""

    x: float = 0
    y: float = 0
    alpha: float = 1.0
    visible: bool = True
    z: int = 0

    def __init__(self):
        self._init: dict = {}

    def _capture_init(self, **kwargs) -> None:
        self._init = kwargs

    def reset_state(self) -> None:
        for k, v in self._init.items():
            setattr(self, k, v)

    def draw(self, canvas: PixelBuffer) -> None:
        raise NotImplementedError


class Rect(Drawable):
    """Filled or outline rectangle."""

    def __init__(
        self,
        x: float,
        y: float,
        w: int,
        h: int,
        color: str = "white",
        filled: bool = True,
        palette=None,
    ):
        super().__init__()
        self.x, self.y = float(x), float(y)
        self.w, self.h = int(w), int(h)
        self.color = color
        self.filled = filled
        self.palette = palette
        self._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True)

    def _rgba(self) -> tuple[int, int, int, int]:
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
        x0, y0 = int(self.x), int(self.y)
        x1, y1 = int(self.x + self.w), int(self.y + self.h)
        if self.filled:
            tile = PixelBuffer(self.w, self.h)
            tile.clear(rgba)
            canvas.blit(tile, x0, y0)
        else:
            for x in range(x0, x1):
                canvas.set_pixel(x, y0, rgba)
                canvas.set_pixel(x, y1 - 1, rgba)
            for y in range(y0, y1):
                canvas.set_pixel(x0, y, rgba)
                canvas.set_pixel(x1 - 1, y, rgba)


class Circle(Drawable):
    """Filled or outline circle. (x, y) is the centre."""

    def __init__(
        self,
        x: float,
        y: float,
        radius: float,
        color: str = "white",
        filled: bool = True,
        palette=None,
    ):
        super().__init__()
        self.x, self.y = float(x), float(y)
        self.radius = float(radius)
        self.color = color
        self.filled = filled
        self.palette = palette
        self._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True)

    def _rgba(self) -> tuple[int, int, int, int]:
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
        cx, cy = int(self.x), int(self.y)
        r = int(self.radius)
        if self.filled:
            for dy in range(-r, r + 1):
                dx = int((r * r - dy * dy) ** 0.5)
                for px in range(cx - dx, cx + dx + 1):
                    canvas.set_pixel(px, cy + dy, rgba)
        else:
            # Midpoint circle algorithm
            xp, yp = r, 0
            while xp >= yp:
                for px, py in [
                    (cx + xp, cy + yp), (cx - xp, cy + yp),
                    (cx + xp, cy - yp), (cx - xp, cy - yp),
                    (cx + yp, cy + xp), (cx - yp, cy + xp),
                    (cx + yp, cy - xp), (cx - yp, cy - xp),
                ]:
                    canvas.set_pixel(px, py, rgba)
                yp += 1
                if xp * xp + yp * yp > r * r:
                    xp -= 1


class Line(Drawable):
    """A line from (x1, y1) to (x2, y2) using Bresenham's algorithm."""

    def __init__(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        color: str = "white",
        palette=None,
    ):
        super().__init__()
        self.x1, self.y1 = float(x1), float(y1)
        self.x2, self.y2 = float(x2), float(y2)
        self.x, self.y = self.x1, self.y1  # Drawable compat
        self.color = color
        self.palette = palette
        self._capture_init(x=float(x1), y=float(y1), alpha=1.0, visible=True)

    def _rgba(self) -> tuple[int, int, int, int]:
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
        x0, y0 = int(self.x1), int(self.y1)
        x1, y1 = int(self.x2), int(self.y2)
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            canvas.set_pixel(x0, y0, rgba)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy
