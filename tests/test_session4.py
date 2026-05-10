"""Tests for Session 4: pixelfont, PixelText, Sprite, Character, anim actions."""
import pytest
from pixelreel.canvas import PixelBuffer
from pixelreel.pixelfont import GLYPHS, GLYPH_W, GLYPH_H, CHAR_ADVANCE
from pixelreel.primitives.text import PixelText
from pixelreel.primitives.sprite import Sprite
from pixelreel.characters.base import Character
from pixelreel.actions.anim import PlayAnim, SetAnim
from pixelreel.scene import Scene


# ---------------------------------------------------------------------------
# Pixel font
# ---------------------------------------------------------------------------

def test_glyphs_all_have_7_rows():
    for ch, rows in GLYPHS.items():
        assert len(rows) == GLYPH_H, f"Glyph {ch!r} has {len(rows)} rows, expected {GLYPH_H}"


def test_glyphs_rows_fit_in_5_bits():
    for ch, rows in GLYPHS.items():
        for row in rows:
            assert 0 <= row <= 31, f"Glyph {ch!r} has out-of-range row value {row}"


def test_space_glyph_is_blank():
    assert all(r == 0 for r in GLYPHS[" "])


def test_char_advance():
    assert CHAR_ADVANCE == GLYPH_W + 1


# ---------------------------------------------------------------------------
# PixelText
# ---------------------------------------------------------------------------

def test_pixel_text_draws_without_error():
    buf = PixelBuffer(200, 30)
    buf.clear((0, 0, 0, 255))
    t = PixelText("HELLO", x=5, y=5, color="#ffffff")
    t.draw(buf)


def test_pixel_text_paints_pixels():
    buf = PixelBuffer(200, 20)
    buf.clear((0, 0, 0, 255))
    t = PixelText("A", x=0, y=0, color="#ffffff")
    t.draw(buf)
    # At least some pixels should be white
    white_pixels = (buf.data[:, :, :3] == 255).all(axis=2).sum()
    assert white_pixels > 0


def test_pixel_text_scale():
    buf1 = PixelBuffer(200, 20)
    buf2 = PixelBuffer(200, 40)
    buf1.clear((0, 0, 0, 255))
    buf2.clear((0, 0, 0, 255))
    PixelText("A", x=0, y=0, color="#ffffff", scale=1).draw(buf1)
    PixelText("A", x=0, y=0, color="#ffffff", scale=2).draw(buf2)
    white1 = (buf1.data[:, :, :3] == 255).all(axis=2).sum()
    white2 = (buf2.data[:, :, :3] == 255).all(axis=2).sum()
    # scale=2 should paint 4× as many pixels as scale=1
    assert white2 == white1 * 4


def test_pixel_text_lowercase_fallback():
    buf = PixelBuffer(200, 20)
    buf.clear((0, 0, 0, 255))
    PixelText("hello", x=0, y=0, color="#ffffff").draw(buf)
    # Should not raise; lowercase maps to uppercase


def test_pixel_text_unknown_char_skipped():
    buf = PixelBuffer(200, 20)
    buf.clear((0, 0, 0, 255))
    PixelText("A@Z", x=0, y=0, color="#ffffff").draw(buf)


def test_pixel_text_pixel_width():
    t = PixelText("AB", x=0, y=0, scale=1)
    assert t.pixel_width == 2 * CHAR_ADVANCE


# ---------------------------------------------------------------------------
# Sprite
# ---------------------------------------------------------------------------

_GRID = [
    ["r", "g"],
    ["b", None],
]
_CMAP = {"r": "#ff0000", "g": "#00ff00", "b": "#0000ff"}


def test_sprite_draws_grid():
    buf = PixelBuffer(10, 10)
    buf.clear((0, 0, 0, 255))
    s = Sprite(x=0, y=0, grid=_GRID, color_map=_CMAP, scale=2)
    s.draw(buf)
    # Top-left 2×2 block should be red
    assert buf.data[0, 0].tolist() == [255, 0, 0, 255]
    assert buf.data[1, 1].tolist() == [255, 0, 0, 255]
    # Transparent cell (bottom-right) should stay black
    assert buf.data[2, 2].tolist() == [0, 0, 0, 255]


def test_sprite_transparent_cell_skipped():
    buf = PixelBuffer(4, 4)
    buf.clear((99, 99, 99, 255))
    s = Sprite(x=0, y=0, grid=[[None, "r"]], color_map={"r": "#ff0000"}, scale=1)
    s.draw(buf)
    assert buf.data[0, 0].tolist() == [99, 99, 99, 255]
    assert buf.data[0, 1].tolist() == [255, 0, 0, 255]


# ---------------------------------------------------------------------------
# Character + anim actions
# ---------------------------------------------------------------------------

_FRAME_A = [["r", "r"], ["r", "r"]]
_FRAME_B = [["g", "g"], ["g", "g"]]


def _make_char() -> Character:
    ch = Character(x=0, y=0, sprite=_FRAME_A, color_map={"r": "#ff0000", "g": "#00ff00"}, scale=1)
    ch.add_anim("test", [_FRAME_A, _FRAME_B], fps=2, loop=False)
    return ch


def test_character_draws_idle():
    buf = PixelBuffer(10, 10)
    buf.clear((0, 0, 0, 255))
    ch = _make_char()
    ch.draw(buf)
    assert buf.data[0, 0].tolist() == [255, 0, 0, 255]


def test_set_anim_switches_immediately():
    ch = _make_char()
    SetAnim(ch, "test").apply(1.0)
    buf = PixelBuffer(10, 10)
    buf.clear((0, 0, 0, 255))
    ch.draw(buf)
    # frame 0 of "test" = _FRAME_A → red
    assert buf.data[0, 0].tolist() == [255, 0, 0, 255]


def test_play_anim_advances_frame():
    ch = _make_char()
    action = PlayAnim(ch, "test")
    # t=1.0 → end of clip → last frame (_FRAME_B)
    action.apply(1.0)
    buf = PixelBuffer(10, 10)
    buf.clear((0, 0, 0, 255))
    ch.draw(buf)
    assert buf.data[0, 0].tolist() == [0, 255, 0, 255]


def test_play_anim_duration_matches_clip():
    ch = _make_char()
    # 2 frames at 2fps → 1.0s
    action = PlayAnim(ch, "test")
    assert action.duration == pytest.approx(1.0)


def test_character_reset_clears_anim_state():
    scene = Scene(name="t", duration=2.0)
    ch = _make_char()
    scene.add(ch)
    scene.at(1.0, PlayAnim(ch, "test"))  # action starts at t=1.0

    scene.render_frame(1.5)   # mid-animation → "test" anim active
    assert ch._current_anim == "test"

    scene.render_frame(0.5)   # before action start → reset_state restores None
    assert ch._current_anim is None


def test_wave_returns_action():
    ch = _make_char()
    ch.add_anim("wave", [_FRAME_A, _FRAME_B], fps=4, loop=False)
    a = ch.wave()
    assert hasattr(a, "apply")
    assert a.duration > 0


def test_walk_to_returns_parallel_action():
    from pixelreel.timeline import Parallel
    ch = _make_char()
    ch.add_anim("walk", [_FRAME_A, _FRAME_B], fps=4, loop=True)
    a = ch.walk_to(100, 0, duration=2.0)
    assert isinstance(a, Parallel)
    assert a.duration == pytest.approx(2.0)
