"""RGBA pixel buffer backed by numpy."""
from __future__ import annotations
import io
import numpy as np
from PIL import Image

RGBA = tuple[int, int, int, int]


def hex_to_rgba(hex_str: str, alpha: int = 255) -> RGBA:
    h = hex_str.lstrip("#")
    if len(h) == 6:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)
    if len(h) == 8:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16))
    raise ValueError(f"bad hex color: {hex_str}")


class PixelBuffer:
    """RGBA pixel buffer. Origin top-left, x right, y down. Out-of-bounds writes are silently clipped."""

    def __init__(self, width: int, height: int):
        self.w = width
        self.h = height
        self.data = np.zeros((height, width, 4), dtype=np.uint8)

    def clear(self, rgba: RGBA) -> None:
        self.data[:, :] = rgba

    def set_pixel(self, x: int, y: int, rgba: RGBA) -> None:
        if 0 <= x < self.w and 0 <= y < self.h:
            self.data[y, x] = rgba

    def blit(self, other: "PixelBuffer", x: int, y: int, alpha: float = 1.0) -> None:
        """Alpha-composite `other` onto self at (x, y)."""
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + other.w)
        y1 = min(self.h, y + other.h)
        if x1 <= x0 or y1 <= y0:
            return
        sx0, sy0 = x0 - x, y0 - y
        sx1, sy1 = sx0 + (x1 - x0), sy0 + (y1 - y0)

        src = other.data[sy0:sy1, sx0:sx1].astype(np.float32)
        dst = self.data[y0:y1, x0:x1].astype(np.float32)

        src_a = (src[..., 3:4] / 255.0) * alpha
        dst_a = dst[..., 3:4] / 255.0
        out_a = src_a + dst_a * (1 - src_a)
        out_rgb = np.where(
            out_a > 0,
            (src[..., :3] * src_a + dst[..., :3] * dst_a * (1 - src_a)) / np.maximum(out_a, 1e-8),
            0,
        )
        self.data[y0:y1, x0:x1, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
        self.data[y0:y1, x0:x1, 3:4] = np.clip(out_a * 255, 0, 255).astype(np.uint8)

    def to_png_bytes(self) -> bytes:
        buf = io.BytesIO()
        Image.fromarray(self.data, "RGBA").save(buf, format="PNG")
        return buf.getvalue()

    def to_upscaled_png_bytes(self, scale: int) -> bytes:
        if scale == 1:
            return self.to_png_bytes()
        img = Image.fromarray(self.data, "RGBA")
        big = img.resize((self.w * scale, self.h * scale), Image.NEAREST)
        buf = io.BytesIO()
        big.save(buf, format="PNG")
        return buf.getvalue()
