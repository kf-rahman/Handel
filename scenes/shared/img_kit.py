"""Shared visual kit for the AlexNet -> Products video.

Reusable pixel icons (camera, cat, car, robot, phone/face, checkmark, cross,
crop/weed, magnifier, brain-chip) plus layout helpers (centered text, neural
net columns, bar charts). Every scene in this series imports from here so the
look stays consistent clip to clip.

Canvas is 320x180. Origin top-left.
"""
from __future__ import annotations

from handel import Circle, Line, PixelText, Rect, Sprite

# ── Palette shorthands ───────────────────────────────────────────────────────
# (names resolve against the DEFAULT palette)
SKIN = "#f4a261"
CATC = "#e9c46a"
DARK = "#0d0f1a"
STEEL = "#4a5568"
TEAL = "#264653"
TEALL = "#3a6470"
PURPLE = "#3d2d52"
AMBER = "#f4a261"
GOLD = "#e9c46a"
ORANGE = "#e76f51"
ACCENT = "#ffd166"
WHITE = "#f4f1de"
GREEN = "#5fb37a"
RED = "#e05a4a"
SKY = "#4a7ba6"

_N = None


# ── Text helpers ─────────────────────────────────────────────────────────────
def ctext(text: str, y: float, color: str = "white", scale: int = 1) -> PixelText:
    """A PixelText centred horizontally on the 320px canvas."""
    w = len(text) * 6 * scale
    return PixelText(text, x=(320 - w) // 2, y=y, color=color, scale=scale)


def text_width(text: str, scale: int = 1) -> int:
    return len(text) * 6 * scale


def hide(d):
    """Set a drawable invisible and re-capture init so FadeIn starts from 0
    while preserving its position. Returns the drawable for chaining."""
    x = float(getattr(d, "x", 0.0))
    y = float(getattr(d, "y", 0.0))
    d.alpha = 0.0
    d._capture_init(x=x, y=y, alpha=0.0, visible=True)
    return d


# ── Icon sprites ─────────────────────────────────────────────────────────────
# Each factory returns a Sprite. Grids are compact so `scale` controls size.

_CAT_CM = {"o": CATC, "d": DARK, "p": "#e07a8a"}
_CAT = [
    ["o", _N, _N, _N, _N, "o"],
    ["o", "o", _N, _N, "o", "o"],
    ["o", "o", "o", "o", "o", "o"],
    ["o", "d", "o", "o", "d", "o"],
    ["o", "o", "p", "p", "o", "o"],
    ["o", "o", "o", "o", "o", "o"],
    [_N, "o", "o", "o", "o", _N],
]


def cat(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_CAT, color_map=_CAT_CM, scale=scale)


_CAM_CM = {"b": STEEL, "l": SKY, "g": "#233042", "f": ACCENT}
_CAMERA = [
    [_N, _N, "b", "b", _N, _N, _N, _N],
    ["b", "b", "b", "b", "b", "b", "b", "f"],
    ["b", "g", "g", "g", "g", "g", "b", "b"],
    ["b", "g", "l", "l", "l", "g", "g", "b"],
    ["b", "g", "l", "l", "l", "g", "g", "b"],
    ["b", "g", "l", "l", "l", "g", "g", "b"],
    ["b", "g", "g", "g", "g", "g", "b", "b"],
    ["b", "b", "b", "b", "b", "b", "b", "b"],
]


def camera(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_CAMERA, color_map=_CAM_CM, scale=scale)


_CAR_CM = {"b": SKY, "w": "#1a1f2e", "g": "#cfe6f5"}
_CAR = [
    [_N, _N, "b", "b", "b", "b", _N, _N],
    [_N, "b", "g", "g", "g", "g", "b", _N],
    ["b", "b", "b", "b", "b", "b", "b", "b"],
    ["b", "b", "b", "b", "b", "b", "b", "b"],
    [_N, "w", "b", _N, _N, "b", "w", _N],
]


def car(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_CAR, color_map=_CAR_CM, scale=scale)


_BOT_CM = {"m": STEEL, "e": ACCENT, "a": TEALL, "d": DARK}
_ROBOT = [
    [_N, _N, "a", _N, "a", _N, _N],
    [_N, _N, _N, "m", _N, _N, _N],
    [_N, "m", "m", "m", "m", "m", _N],
    [_N, "m", "e", "m", "e", "m", _N],
    [_N, "m", "m", "d", "m", "m", _N],
    ["m", "m", "m", "m", "m", "m", "m"],
    [_N, "m", _N, "m", _N, "m", _N],
]


def robot(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_ROBOT, color_map=_BOT_CM, scale=scale)


_PHONE_CM = {"b": "#1a1f2e", "s": SKY, "f": SKIN, "d": DARK}
_PHONE = [
    ["b", "b", "b", "b", "b"],
    ["b", "s", "s", "s", "b"],
    ["b", "s", "f", "s", "b"],
    ["b", "s", "f", "s", "b"],
    ["b", "s", "s", "s", "b"],
    ["b", "b", "d", "b", "b"],
]


def phone(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_PHONE, color_map=_PHONE_CM, scale=scale)


_CHECK_CM = {"g": GREEN}
_CHECK = [
    [_N, _N, _N, _N, _N, "g"],
    [_N, _N, _N, _N, "g", "g"],
    ["g", _N, _N, "g", "g", _N],
    ["g", "g", "g", "g", _N, _N],
    [_N, "g", "g", "g", _N, _N],
    [_N, _N, "g", _N, _N, _N],
]


def check(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_CHECK, color_map=_CHECK_CM, scale=scale)


_CROSS_CM = {"r": RED}
_CROSS = [
    ["r", "r", _N, _N, "r", "r"],
    [_N, "r", "r", "r", "r", _N],
    [_N, _N, "r", "r", _N, _N],
    [_N, "r", "r", "r", "r", _N],
    ["r", "r", _N, _N, "r", "r"],
]


def cross(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_CROSS, color_map=_CROSS_CM, scale=scale)


_CROP_CM = {"g": GREEN, "w": ORANGE, "s": "#6b4f2a"}
_CROP = [
    [_N, "g", _N],
    ["g", "g", "g"],
    [_N, "g", _N],
    ["s", "s", "s"],
]
_WEED = [
    ["w", _N, "w"],
    [_N, "w", _N],
    ["w", "w", "w"],
    [_N, "w", _N],
]


def crop(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_CROP, color_map=_CROP_CM, scale=scale)


def weed(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_WEED, color_map=_CROP_CM, scale=scale)


_MAG_CM = {"f": ACCENT, "g": SKY}
_MAG = [
    [_N, "f", "f", "f", _N, _N],
    ["f", "g", "g", "g", "f", _N],
    ["f", "g", "g", "g", "f", _N],
    ["f", "g", "g", "g", "f", _N],
    [_N, "f", "f", "f", "f", _N],
    [_N, _N, _N, "f", "f", "f"],
]


def magnifier(x, y, scale=4):
    return Sprite(x=x, y=y, grid=_MAG, color_map=_MAG_CM, scale=scale)


_CHIP_CM = {"c": PURPLE, "e": ACCENT, "p": TEALL}
_CHIP = [
    [_N, "p", _N, "p", _N, "p", _N],
    ["p", "c", "c", "c", "c", "c", "p"],
    [_N, "c", "e", "e", "e", "c", _N],
    ["p", "c", "e", "c", "e", "c", "p"],
    [_N, "c", "e", "e", "e", "c", _N],
    ["p", "c", "c", "c", "c", "c", "p"],
    [_N, "p", _N, "p", _N, "p", _N],
]


def chip(x, y, scale=4):
    """A brain-on-a-chip icon for 'the model'."""
    return Sprite(x=x, y=y, grid=_CHIP, color_map=_CHIP_CM, scale=scale)


# ── A framed 'photo' tile with a tiny scene inside ───────────────────────────
def photo_tile(x, y, cell=4, frame=WHITE):
    """Return (list-of-drawables) making a small framed landscape photo:
    sky, sun, hill. Good as a generic 'an image' object."""
    w, h = 10, 8
    parts: list = []
    # frame
    parts.append(Rect(x=x - 2, y=y - 2, w=w * cell + 4, h=h * cell + 4, color=frame))
    grid_cm = {"s": SKY, "u": ACCENT, "h": GREEN}
    S, U, H = "s", "u", "h"
    grid = [
        [S, S, S, S, S, U, U, S, S, S],
        [S, S, S, S, U, U, U, U, S, S],
        [S, S, S, S, S, U, U, S, S, S],
        [S, S, S, S, S, S, S, S, S, S],
        [S, S, H, S, S, S, S, H, S, S],
        [H, H, H, H, S, S, H, H, H, H],
        [H, H, H, H, H, H, H, H, H, H],
        [H, H, H, H, H, H, H, H, H, H],
    ]
    parts.append(Sprite(x=x, y=y, grid=grid, color_map=grid_cm, scale=cell))
    return parts


# ── Neural-net column helper ─────────────────────────────────────────────────
def net_layers(x0, y_center, layer_sizes, dx=44, r=4, color=TEALL,
               spacing=14):
    """Return (nodes, lines) for a simple feed-forward net drawing.

    nodes: list[Circle]; lines: list[Line] connecting consecutive layers.
    layer_sizes: e.g. [4, 6, 6, 3].
    """
    cols = []
    for li, n in enumerate(layer_sizes):
        cx = x0 + li * dx
        col_h = (n - 1) * spacing
        ys = [y_center - col_h / 2 + i * spacing for i in range(n)]
        cols.append([(cx, cy) for cy in ys])

    nodes = []
    for col in cols:
        for (cx, cy) in col:
            nodes.append(Circle(x=cx, y=cy, radius=r, color=color, filled=True))

    lines = []
    for li in range(len(cols) - 1):
        for (ax, ay) in cols[li]:
            for (bx, by) in cols[li + 1]:
                lines.append(Line(x1=ax, y1=ay, x2=bx, y2=by, color="#2a3550"))
    return nodes, lines, cols


# ── Horizontal bar helper ────────────────────────────────────────────────────
def hbar(x, y, w, h, color):
    return Rect(x=x, y=y, w=w, h=h, color=color)
