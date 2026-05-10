"""Tests for PixelBuffer: blit, alpha compositing, out-of-bounds clipping."""
import numpy as np
import pytest
from pixelreel.canvas import PixelBuffer, hex_to_rgba


def test_hex_to_rgba_6():
    assert hex_to_rgba("#ff8800") == (255, 136, 0, 255)


def test_hex_to_rgba_8():
    assert hex_to_rgba("#ff880080") == (255, 136, 0, 128)


def test_clear():
    buf = PixelBuffer(4, 4)
    buf.clear((10, 20, 30, 255))
    assert buf.data[0, 0].tolist() == [10, 20, 30, 255]
    assert buf.data[3, 3].tolist() == [10, 20, 30, 255]


def test_set_pixel():
    buf = PixelBuffer(8, 8)
    buf.set_pixel(3, 5, (255, 0, 0, 255))
    assert buf.data[5, 3].tolist() == [255, 0, 0, 255]


def test_set_pixel_out_of_bounds_no_raise():
    buf = PixelBuffer(4, 4)
    buf.set_pixel(-1, 0, (255, 0, 0, 255))
    buf.set_pixel(0, -1, (255, 0, 0, 255))
    buf.set_pixel(4, 0, (255, 0, 0, 255))
    buf.set_pixel(0, 4, (255, 0, 0, 255))
    # No exception, buffer unchanged
    assert buf.data.sum() == 0


def test_blit_simple():
    dst = PixelBuffer(6, 6)
    dst.clear((0, 0, 0, 255))

    src = PixelBuffer(2, 2)
    src.clear((255, 0, 0, 255))

    dst.blit(src, 2, 2)
    assert dst.data[2, 2].tolist() == [255, 0, 0, 255]
    assert dst.data[3, 3].tolist() == [255, 0, 0, 255]
    # Untouched pixel
    assert dst.data[0, 0].tolist() == [0, 0, 0, 255]


def test_blit_partial_clip():
    dst = PixelBuffer(4, 4)
    dst.clear((0, 0, 0, 255))

    src = PixelBuffer(4, 4)
    src.clear((255, 0, 0, 255))

    # Blit so source extends 2px outside dst on each side
    dst.blit(src, -2, -2)
    # Only the 2×2 overlap at (0,0) should be painted
    assert dst.data[0, 0].tolist() == [255, 0, 0, 255]
    assert dst.data[1, 1].tolist() == [255, 0, 0, 255]
    assert dst.data[2, 2].tolist() == [0, 0, 0, 255]


def test_blit_alpha_compositing():
    dst = PixelBuffer(2, 2)
    dst.clear((0, 0, 255, 255))  # fully opaque blue

    src = PixelBuffer(2, 2)
    src.clear((255, 0, 0, 128))  # 50% transparent red

    dst.blit(src, 0, 0)
    # Result should be roughly 50/50 blend; red channel > 100, blue channel > 100
    r, g, b, a = dst.data[0, 0].tolist()
    assert r > 100
    assert b > 100
    assert a == 255


def test_blit_fully_transparent_src():
    dst = PixelBuffer(2, 2)
    dst.clear((0, 255, 0, 255))  # green

    src = PixelBuffer(2, 2)
    src.clear((255, 0, 0, 0))  # fully transparent red — should have no effect

    dst.blit(src, 0, 0)
    assert dst.data[0, 0].tolist() == [0, 255, 0, 255]


def test_to_png_bytes():
    buf = PixelBuffer(8, 8)
    buf.clear((200, 100, 50, 255))
    png = buf.to_png_bytes()
    assert png[:4] == b"\x89PNG"


def test_to_upscaled_png_bytes():
    buf = PixelBuffer(4, 4)
    buf.clear((255, 255, 255, 255))
    png = buf.to_upscaled_png_bytes(scale=2)
    # Quick sanity: it's a valid PNG
    assert png[:4] == b"\x89PNG"
