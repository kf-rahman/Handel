"""PixelText drawable — renders text using the built-in 5×7 bitmap font."""
from __future__ import annotations
from ..canvas import PixelBuffer, hex_to_rgba
from ..pixelfont import GLYPHS, GLYPH_H, CHAR_ADVANCE
from .shape import Drawable


class PixelText(Drawable):
    """Render a string at pixel coordinates using the 5×7 pixel font.

    Args:
        text: String to render. Lowercase is mapped to uppercase automatically.
        x, y: Top-left origin in canvas pixels (before *scale* is applied).
        color: Colour name (palette key) or hex string.
        scale: Integer upscale for chunky text (1 = 5px tall, 2 = 10px tall, …).
        palette: Optional palette for named-colour lookup.
    """

    def __init__(
        self,
        text: str,
        x: float,
        y: float,
        color: str = "white",
        scale: int = 1,
        palette=None,
    ):
        super().__init__()
        self.text = text
        self.x, self.y = float(x), float(y)
        self.color = color
        self.scale = int(scale)
        self.palette = palette
        self._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True)

    @property
    def pixel_width(self) -> int:
        """Width of the rendered text in output pixels."""
        return len(self.text) * CHAR_ADVANCE * self.scale

    @property
    def pixel_height(self) -> int:
        """Height of the rendered text in output pixels."""
        return GLYPH_H * self.scale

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
        s = self.scale
        ox, oy = int(self.x), int(self.y)
        _blank = [0] * GLYPH_H

        for i, ch in enumerate(self.text.upper()):
            glyph = GLYPHS.get(ch, _blank)
            char_x = ox + i * CHAR_ADVANCE * s
            for row_idx, row_bits in enumerate(glyph):
                if row_bits == 0:
                    continue
                for col_idx in range(5):
                    if row_bits & (1 << (4 - col_idx)):
                        px = char_x + col_idx * s
                        py = oy + row_idx * s
                        for dy in range(s):
                            for dx in range(s):
                                canvas.set_pixel(px + dx, py + dy, rgba)
