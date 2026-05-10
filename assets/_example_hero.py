"""Pixel-grid sprite data for the example Hero character.

Grid is 6 wide × 12 tall. Color map:
  h → skin  (#f4a261  amber)
  b → shirt (#264653  teal)
  p → pants (#3d2d52  purple)
  None → transparent
"""

COLOR_MAP = {
    "h": "#f4a261",
    "b": "#264653",
    "p": "#3d2d52",
}

_N = None  # shorthand for transparent

# ── Idle (arms at sides) ─────────────────────────────────────────────────────

IDLE = [
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", "b"],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
]

# ── Wave frames (right arm raises and waves) ─────────────────────────────────

_WAVE_1 = [                          # arm swinging up
    [_N, "h", "h", "h", "h", "h"],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
]

_WAVE_2 = [                          # arm at top
    ["h", "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
]

WAVE_FRAMES = [IDLE, _WAVE_1, _WAVE_2, _WAVE_1, IDLE]

# ── Walk frames (legs alternate) ─────────────────────────────────────────────

_WALK_L = [                          # left leg forward
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", "b"],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    ["p", _N, _N, _N, "p", _N],
    ["p", _N, _N, _N, "p", _N],
    [_N, "p", _N, "p", _N, _N],
    [_N, "p", _N, "p", _N, _N],
]

_WALK_R = [                          # right leg forward
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", "b"],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "p", _N, _N, _N, "p"],
    [_N, "p", _N, _N, _N, "p"],
    [_N, _N, "p", _N, "p", _N],
    [_N, _N, "p", _N, "p", _N],
]

WALK_FRAMES = [IDLE, _WALK_L, IDLE, _WALK_R]
