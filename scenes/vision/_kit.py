"""Shared style kit for the computer-vision explainer scenes.

Import from a sibling scene file with::

    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from _kit import *

Everything here is deliberately small: helpers that keep every clip visually
consistent (palette, centred pixel text, stat cards, section titles) so the 30
clips read as one video.

Font note: the pixel font is UPPERCASE ONLY and supports
``A-Z 0-9 . , ! ? : - + /`` and space. No % $ # x ( ). Spell those out.
"""
from __future__ import annotations

from handel import (
    Scene, Rect, Circle, Line, Arrow, DashedArrow,
    PixelText, Box, Connector, FlowDiagram, Sprite,
    FadeIn, FadeOut, MoveTo, MoveBy, Sequence, Parallel, Wait,
    Pulse, Shake, Flash, DEFAULT,
)
from handel.timeline import Action

W, H = 320, 180
ADV = 6  # pixel-font character advance at scale 1
GH = 7   # glyph height at scale 1


# ---------------------------------------------------------------- text helpers
def text_width(text: str, scale: int = 1) -> int:
    return len(text) * ADV * scale


def cx(text: str, scale: int = 1) -> int:
    """Left x so *text* is horizontally centred on the 320px canvas."""
    return (W - text_width(text, scale)) // 2


def ctext(text: str, y: int, scale: int = 1, color: str = "white") -> PixelText:
    """A horizontally-centred PixelText."""
    return PixelText(text, x=cx(text, scale), y=y, color=color, scale=scale)


def text(text_: str, x: int, y: int, scale: int = 1, color: str = "white") -> PixelText:
    return PixelText(text_, x=x, y=y, color=color, scale=scale)


# ------------------------------------------------------------- state helpers
def hide(d):
    """Start a drawable fully transparent (so a later FadeIn works from 0)."""
    d.alpha = 0.0
    init = dict(d._init)
    init["alpha"] = 0.0
    d._capture_init(**init)
    return d


# ------------------------------------------------------------- scene factory
def base_scene(name: str, duration: float, bg: str = "bg") -> Scene:
    return Scene(name=name, duration=duration, canvas_w=W, canvas_h=H, bg=bg, fps=24)


# ------------------------------------------------------------- custom actions
def make_bar(x, base_y, w, color, filled=True):
    """A vertical bar rooted at *base_y*, initially zero-height.

    Grows UPWARD when animated with GrowBar. h and y are captured into the
    init state so every frame resets cleanly (reset_state only restores
    captured keys)."""
    bar = Rect(x=x, y=base_y, w=w, h=0, color=color, filled=filled)
    bar._capture_init(x=float(x), y=float(base_y), alpha=1.0, visible=True,
                      h=0, base_y=float(base_y))
    bar.base_y = float(base_y)
    return bar


class GrowBar(Action):
    """Animate a bar (from make_bar) growing upward to *height* pixels."""

    def __init__(self, target, height, duration=0.8, ease="ease_out"):
        super().__init__(target=target, duration=duration, ease=ease)
        self.height = int(height)

    def apply(self, t: float) -> None:
        h = self.height * t
        self.target.h = int(round(h))
        self.target.y = self.target.base_y - h


class Reveal(Action):
    """Wipe a Rect open horizontally (left→right) to *full_w* by animating w.

    Use make_wipe() to build a target whose w/init are set up correctly."""

    def __init__(self, target, full_w, duration=0.7, ease="ease_out"):
        super().__init__(target=target, duration=duration, ease=ease)
        self.full_w = int(full_w)

    def apply(self, t: float) -> None:
        self.target.w = max(0, int(round(self.full_w * t)))


def make_wipe(x, y, full_w, h, color, filled=True):
    r = Rect(x=x, y=y, w=0, h=h, color=color, filled=filled)
    r._capture_init(x=float(x), y=float(y), alpha=1.0, visible=True, w=0)
    return r


# ------------------------------------------------------------- person sprite
_N = None
_PERSON = [
    [_N, _N, "h", "h", _N, _N],
    [_N, _N, "h", "h", _N, _N],
    [_N, "s", "s", "s", "s", _N],
    ["s", "s", "s", "s", "s", "s"],
    [_N, "s", "s", "s", "s", _N],
    [_N, "s", "s", "s", "s", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
]


def person(x, y, scale=3, skin="gold", shirt="teal", pants="steel"):
    """A single movable person Sprite (one drawable)."""
    cmap = {"h": skin, "s": shirt, "p": pants}
    return Sprite(x=x, y=y, grid=_PERSON, color_map=cmap, scale=scale)


# ------------------------------------------------------------- chip (small stat)
def chip(x, y, w, label, color="bg_alt", text_color="accent", h=18):
    """A small labelled pill: returns [box, centred label]. Caller adds + fades."""
    box = Box(x=x, y=y, w=w, h=h, label="", color=color)
    lx = x + (w - text_width(label, 1)) // 2
    ly = y + (h - GH) // 2
    lbl = PixelText(label, x=lx, y=ly, color=text_color, scale=1)
    return [box, lbl]


def chip_row(labels, y, w=None, gap=8, color="bg_alt", text_color="accent", h=18):
    """A horizontally-centred row of chips. Returns (drawables, [chip_parts...])."""
    if w is None:
        w = max(text_width(l, 1) for l in labels) + 14
    total = w * len(labels) + gap * (len(labels) - 1)
    x0 = (W - total) // 2
    all_parts = []
    for i, label in enumerate(labels):
        x = x0 + i * (w + gap)
        all_parts.append(chip(x, y, w, label, color=color, text_color=text_color, h=h))
    return all_parts


# ------------------------------------------------------------- stat card
def stat_card(x, y, w, h, big, small, color="teal", big_color="accent",
              small_color="muted", big_scale=3):
    """Return (list_of_drawables) for a stat card: a box with a big number and
    a small caption under it, all centred within the card. Caller adds + fades.
    """
    parts = []
    card = Box(x=x, y=y, w=w, h=h, label="", color=color)
    parts.append(card)
    big_x = x + (w - text_width(big, big_scale)) // 2
    big_y = y + h // 2 - (GH * big_scale) // 2 - 6
    parts.append(PixelText(big, x=big_x, y=big_y, color=big_color, scale=big_scale))
    small_x = x + (w - text_width(small, 1)) // 2
    small_y = y + h - 16
    parts.append(PixelText(small, x=small_x, y=small_y, color=small_color, scale=1))
    return parts
