"""Diagram primitives: Box, Connector, FlowDiagram."""
from __future__ import annotations
from ..canvas import PixelBuffer, hex_to_rgba
from .shape import Drawable
from .arrow import Arrow, DashedArrow


class Box(Drawable):
    """A labeled rectangle for flowchart/diagram use.

    Exposes ``center_x`` / ``center_y`` so Connectors can attach to it.

    Args:
        x, y: Top-left corner.
        w, h: Width and height in canvas pixels.
        label: Text displayed centred in the box.
        color: Fill colour (palette key or hex).
        text_color: Label colour.
        text_scale: Integer scale for the pixel-font label.
    """

    def __init__(
        self,
        x: float,
        y: float,
        w: int,
        h: int,
        label: str = "",
        color: str = "teal",
        text_color: str = "white",
        palette=None,
        text_scale: int = 1,
    ):
        super().__init__()
        self.x, self.y = float(x), float(y)
        self.w, self.h = int(w), int(h)
        self.label = label
        self.color = color
        self.text_color = text_color
        self.palette = palette
        self.text_scale = int(text_scale)
        self._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True)

    @property
    def center_x(self) -> float:
        return self.x + self.w / 2

    @property
    def center_y(self) -> float:
        return self.y + self.h / 2

    def _resolve(self, color: str) -> tuple[int, int, int, int]:
        c = color
        if not c.startswith("#") and self.palette is not None:
            c = self.palette[c]
        elif not c.startswith("#"):
            from ..palette import DEFAULT
            c = DEFAULT[c]
        return hex_to_rgba(c)

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return

        r, g, b, a = self._resolve(self.color)
        bg = (r, g, b, int(a * self.alpha))
        x0, y0 = int(self.x), int(self.y)

        # Fill
        tile = PixelBuffer(self.w, self.h)
        tile.clear(bg)
        canvas.blit(tile, x0, y0)

        # Border (slightly lighter)
        br = (min(r + 40, 255), min(g + 40, 255), min(b + 40, 255), int(a * self.alpha))
        for x in range(x0, x0 + self.w):
            canvas.set_pixel(x, y0, br)
            canvas.set_pixel(x, y0 + self.h - 1, br)
        for y in range(y0, y0 + self.h):
            canvas.set_pixel(x0, y, br)
            canvas.set_pixel(x0 + self.w - 1, y, br)

        # Label centred
        if self.label:
            from ..primitives.text import PixelText
            from ..pixelfont import CHAR_ADVANCE, GLYPH_H
            ts = self.text_scale
            text_w = len(self.label) * CHAR_ADVANCE * ts
            text_h = GLYPH_H * ts
            tx = x0 + (self.w - text_w) // 2
            ty = y0 + (self.h - text_h) // 2
            lbl = PixelText(self.label, x=tx, y=ty, color=self.text_color,
                            scale=ts, palette=self.palette)
            lbl.alpha = self.alpha
            lbl.draw(canvas)


class Connector(Drawable):
    """An arrow from the edge of *src* to the edge of *dst*.

    Args:
        src: Source :class:`Box`.
        dst: Destination :class:`Box`.
        color: Arrow colour.
        dashed: Use a dashed line body if True.
        head_size: Arrowhead size in pixels.
    """

    def __init__(
        self,
        src: Box,
        dst: Box,
        color: str = "white",
        dashed: bool = False,
        head_size: int = 5,
        palette=None,
    ):
        super().__init__()
        self.src = src
        self.dst = dst
        self.color = color
        self.dashed = dashed
        self.head_size = head_size
        self.palette = palette
        self.x = self.y = 0.0
        self._capture_init(x=0.0, y=0.0, alpha=1.0, visible=True)

    def _edge(self, box: Box, toward_x: float, toward_y: float) -> tuple[float, float]:
        """Return the point on the box's border facing (toward_x, toward_y)."""
        cx, cy = box.center_x, box.center_y
        dx, dy = toward_x - cx, toward_y - cy
        hw, hh = box.w / 2, box.h / 2
        if abs(dx) < 1e-9 and abs(dy) < 1e-9:
            return cx, cy
        scale_x = hw / abs(dx) if abs(dx) > 1e-9 else float("inf")
        scale_y = hh / abs(dy) if abs(dy) > 1e-9 else float("inf")
        s = min(scale_x, scale_y)
        return cx + dx * s, cy + dy * s

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return
        sx, sy = self._edge(self.src, self.dst.center_x, self.dst.center_y)
        dx, dy = self._edge(self.dst, self.src.center_x, self.src.center_y)

        cls = DashedArrow if self.dashed else Arrow
        arr = cls(sx, sy, dx, dy, color=self.color, head_size=self.head_size,
                  palette=self.palette)
        arr.alpha = self.alpha
        arr.draw(canvas)


class FlowDiagram(Drawable):
    """Container for a set of Boxes and Connectors drawn together.

    Add children with :meth:`add`; they will be drawn in insertion order.
    """

    def __init__(self, x: float = 0, y: float = 0):
        super().__init__()
        self.x, self.y = float(x), float(y)
        self._children: list[Drawable] = []
        self._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True)

    def add(self, *items: Drawable) -> "FlowDiagram":
        for item in items:
            self._children.append(item)
        return self

    def draw(self, canvas: PixelBuffer) -> None:
        if not self.visible or self.alpha <= 0:
            return
        for child in self._children:
            child.draw(canvas)
