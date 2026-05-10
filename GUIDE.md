# pixelreel — User Guide

Everything you need to go from a blank scene file to exported MP4.

---

## Table of contents

1. [Core concepts](#1-core-concepts)
2. [Scene file contract](#2-scene-file-contract)
3. [Canvas and palette](#3-canvas-and-palette)
4. [Primitives](#4-primitives)
5. [Actions and the timeline](#5-actions-and-the-timeline)
6. [Easing functions](#6-easing-functions)
7. [Sequence and Parallel](#7-sequence-and-parallel)
8. [Characters and sprites](#8-characters-and-sprites)
9. [Diagram primitives](#9-diagram-primitives)
10. [Effect actions](#10-effect-actions)
11. [Pixel text](#11-pixel-text)
12. [Export formats](#12-export-formats)
13. [Preview server](#13-preview-server)
14. [CLI reference](#14-cli-reference)
15. [Recipes](#15-recipes)

---

## 1. Core concepts

pixelreel is built on four ideas:

| Concept | What it is |
|---------|-----------|
| **Scene** | A named animation with a fixed duration, canvas size, and background colour |
| **Drawable** | Anything that renders onto the canvas: Rect, Circle, Sprite, PixelText, Box… |
| **Action** | A mutation of a drawable over time (fade, move, colour change…) |
| **Timeline** | The list of `(start_time, action)` pairs attached to a Scene |

`render_frame(t)` is the core operation. It:
1. Resets every drawable to its construction-time state.
2. Applies every action whose time window covers `t`.
3. Composites all drawables in z-order onto a fresh canvas.
4. Returns a `PixelBuffer` (1 call → 1 frame, completely stateless).

Because `render_frame` is stateless you can scrub to any time in any order — that is what makes the preview server and hot reload possible.

---

## 2. Scene file contract

A scene file is a plain Python module. The only requirement is that it defines a module-level variable named `scene`:

```python
# scenes/my_scene.py
from pixelreel import Scene, Rect, FadeIn

scene = Scene(name="my_scene", duration=3.0)

box = Rect(x=50, y=60, w=80, h=60, color="amber")
scene.add(box)
scene.at(0.0, FadeIn(box, duration=1.0))
```

The CLI (`pixelreel export` / `pixelreel preview`) imports this file and reads `scene`. No registration step, no class hierarchy.

### Scene constructor

```python
Scene(
    name     = "my_scene",   # used for output file names
    duration = 3.0,           # seconds
    palette  = DEFAULT,       # Palette instance (optional)
    canvas_w = 320,           # internal width in pixels
    canvas_h = 180,           # internal height in pixels
    bg       = "bg",          # palette key or hex string
    fps      = 24,            # frames per second
)
```

---

## 3. Canvas and palette

### Canvas

The internal canvas is always 320×180 (16:9). Export upscales with nearest-neighbour:

| `--scale` | Output resolution |
|-----------|-------------------|
| 1 | 320×180 |
| 2 | 640×360 |
| 4 (default) | 1280×720 |
| 6 | 1920×1080 |

Origin is top-left. x increases right, y increases down.

### Palette

```python
from pixelreel import DEFAULT   # the built-in palette

# Access a colour by name → returns hex string
DEFAULT["amber"]   # "#f4a261"

# Use names or hex strings anywhere a colour is expected:
Rect(x=10, y=10, w=20, h=20, color="amber")
Rect(x=10, y=10, w=20, h=20, color="#f4a261")   # identical result
```

**Built-in colours:**

| Name | Hex | Visual use |
|------|-----|-----------|
| `bg` | `#0d0f1a` | Default background (near-black) |
| `bg_alt` | `#1a1f2e` | Panel / card backgrounds |
| `white` | `#f4f1de` | Body text, outlines |
| `muted` | `#7a8089` | Secondary text, labels |
| `ink` | `#0d0f1a` | Dark text on light backgrounds |
| `amber` | `#f4a261` | Highlights, user actions |
| `gold` | `#e9c46a` | Accents |
| `orange` | `#e76f51` | Warnings, errors |
| `accent` | `#ffd166` | Titles, call-outs |
| `teal` | `#264653` | System / data boxes |
| `teal_lt` | `#3a6470` | Lighter teal |
| `purple` | `#3d2d52` | AI / model boxes |
| `steel` | `#4a5568` | Input / neutral boxes |

**Custom palette:**

```python
from pixelreel import Palette, Scene

palette = Palette({
    "bg":    "#0d0f1a",
    "query": "#2a4a6b",
    "node":  "#1e3a2f",
})
scene = Scene(name="custom", duration=2.0, palette=palette)
```

---

## 4. Primitives

All primitives extend `Drawable` and share these attributes:

| Attribute | Default | Effect |
|-----------|---------|--------|
| `x`, `y` | (set at construction) | Position (top-left or centre) |
| `alpha` | `1.0` | Opacity 0–1 |
| `visible` | `True` | Skip drawing when False |
| `z` | `0` | Draw order (higher = on top) |

Every primitive captures its initial state at construction time. `render_frame` resets drawables back to that state before applying actions — so the same drawable can appear differently at t=1 and t=2 without interference.

### Rect

```python
from pixelreel import Rect

Rect(
    x=20, y=40,           # top-left corner
    w=80, h=50,           # width, height in pixels
    color="teal",         # palette key or hex
    filled=True,          # False = outline only
)
```

### Circle

```python
from pixelreel import Circle

Circle(
    x=160, y=90,          # centre point
    radius=30,
    color="amber",
    filled=True,
)
```

### Line

```python
from pixelreel import Line

Line(x1=10, y1=10, x2=200, y2=150, color="white")
```

Uses Bresenham's algorithm. Width is always 1 pixel.

### Arrow

```python
from pixelreel import Arrow, DashedArrow

Arrow(
    x1=10, y1=90,
    x2=100, y2=90,
    color="white",
    head_size=6,          # arrowhead length in pixels
)

DashedArrow(
    x1=10, y1=90,
    x2=100, y2=90,
    color="muted",
    dash=5,               # pixels drawn per dash
    gap=3,                # pixels skipped between dashes
)
```

### Sprite

A drawable backed by a 2D colour grid. Each cell is drawn as a `scale × scale` block.

```python
from pixelreel import Sprite

COLOR_MAP = {"r": "#ff0000", "g": "#00ff00"}

grid = [
    ["r", "r", "g"],
    ["r", None, "g"],   # None = transparent
    ["g", "g", "g"],
]

sprite = Sprite(x=10, y=10, grid=grid, color_map=COLOR_MAP, scale=4)
scene.add(sprite)
```

Cell values are resolved in order:
1. `color_map` key → resolves to a hex string or palette name
2. Palette key (if palette was passed)
3. `DEFAULT` palette key
4. Hex string directly

---

## 5. Actions and the timeline

### Scheduling actions

```python
scene.at(start_time, action)
scene.at(start_time, [action1, action2])   # multiple actions at once
```

`start_time` is absolute scene time in seconds. Actions are applied in chronological order. Later actions on the same drawable override earlier ones for overlapping properties.

### FadeIn / FadeOut

```python
from pixelreel import FadeIn, FadeOut

scene.at(0.0, FadeIn(rect, duration=0.5))
scene.at(2.0, FadeOut(rect, duration=0.5))

# With easing:
scene.at(0.0, FadeIn(rect, duration=0.5, ease="ease_in_out"))
```

`FadeIn` animates `alpha` from 0 → 1. `FadeOut` from 1 → 0.

To start a drawable invisible (so FadeIn works from zero), set `alpha=0` after constructing it and re-capture init state:

```python
rect = Rect(x=10, y=10, w=40, h=40, color="amber")
rect.alpha = 0.0
rect._capture_init(x=10.0, y=10.0, alpha=0.0, visible=True)
scene.add(rect)
scene.at(0.5, FadeIn(rect, duration=0.4))
```

### MoveTo

```python
from pixelreel import MoveTo

# Move from construction-time position to (x=260, y=70)
scene.at(1.0, MoveTo(rect, x=260, y=70, duration=1.5, ease="ease_out"))
```

Start position is captured from the drawable's `_init` dict at **construction time**, not when the action runs. This keeps renders deterministic.

### MoveBy

```python
from pixelreel import MoveBy

# Move 100px to the right from wherever it currently is
scene.at(1.0, MoveBy(rect, dx=100, dy=0, duration=1.0))
```

`MoveBy` snapshots the current position on first `apply()`, so it works correctly when chained inside a `Sequence`.

---

## 6. Easing functions

All actions accept an `ease` parameter — a name or a callable `f(t) → t` where both are in [0, 1].

| Name | Shape | Best for |
|------|-------|---------|
| `"linear"` | Constant speed | Mechanical / robotic motion |
| `"ease_in"` | Starts slow | Objects launching |
| `"ease_out"` | Ends slow | Objects landing, settling |
| `"ease_in_out"` | Slow start and end | Polished, natural motion |
| `"ease_out_back"` | Overshoots then settles | Bouncy arrival |
| `"ease_out_bounce"` | Bounces at the end | Playful drops |

```python
MoveTo(rect, x=200, y=70, duration=1.0, ease="ease_out_back")
MoveTo(rect, x=200, y=70, duration=1.0, ease=lambda t: t ** 3)  # custom
```

---

## 7. Sequence and Parallel

Composite actions let you chain and synchronise without manually computing start times.

### Sequence

Runs actions one after another. Total duration = sum of children.

```python
from pixelreel import Sequence, FadeIn, MoveTo, Wait

seq = Sequence([
    FadeIn(rect, duration=0.5),
    Wait(0.2),                                          # pause
    MoveTo(rect, x=260, y=70, duration=1.5, ease="ease_out"),
])
scene.at(0.0, seq)
```

### Parallel

Runs actions simultaneously. Total duration = max of children.

```python
from pixelreel import Parallel, MoveTo, FadeOut

par = Parallel([
    MoveTo(rect, x=260, y=70, duration=1.5),
    FadeOut(rect, duration=1.5),
])
scene.at(1.0, par)
```

### Nesting

```python
scene.at(0.0, Sequence([
    FadeIn(rect, duration=0.5),
    Parallel([
        MoveTo(rect, x=200, y=70, duration=1.0),
        FadeOut(rect, duration=1.0),
    ]),
]))
```

---

## 8. Characters and sprites

### Using the built-in Hero

```python
from scenes.shared.characters import Hero

hero = Hero(x=20, y=110, scale=3)
scene.add(hero)

scene.at(0.5, hero.wave(times=2))
scene.at(3.0, hero.walk_to(x=220, y=110, duration=2.0))
```

`wave()` and `walk_to()` return `Action` objects — they don't execute immediately. Schedule them with `scene.at()`.

### Defining a custom character

```python
# assets/my_hero.py
COLOR_MAP = {"h": "#f4a261", "b": "#264653", "p": "#3d2d52"}
_N = None

IDLE = [
    [_N, "h", "h", "h", "h", _N],
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", "b"],
    [_N, "b", "b", "b", "b", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
]

WAVE_FRAME_1 = [
    [_N, "h", "h", "h", "h", "h"],   # arm raised
    [_N, "h", "h", "h", "h", _N],
    ["b", "b", "b", "b", "b", _N],
    [_N, "b", "b", "b", "b", _N],
    [_N, "p", _N, _N, "p", _N],
    [_N, "p", _N, _N, "p", _N],
]

WAVE_FRAMES = [IDLE, WAVE_FRAME_1, IDLE]
WALK_FRAMES = [IDLE]   # add more frames for a real walk cycle
```

```python
# scenes/shared/characters.py
from pixelreel.characters.base import Character
from assets.my_hero import IDLE, WAVE_FRAMES, WALK_FRAMES, COLOR_MAP

class MyHero(Character):
    def __init__(self, x=0, y=0, scale=3):
        super().__init__(x=x, y=y, sprite=IDLE, color_map=COLOR_MAP, scale=scale)
        self.add_anim("wave", WAVE_FRAMES, fps=6, loop=False)
        self.add_anim("walk", WALK_FRAMES, fps=8, loop=True)
```

### Animation actions directly

```python
from pixelreel import PlayAnim, SetAnim

# Plays the "wave" clip for its natural duration
scene.at(1.0, PlayAnim(hero, "wave"))

# Plays "walk" for exactly 2.0 s (loop=True in the clip definition)
scene.at(2.0, PlayAnim(hero, "walk", duration=2.0))

# Instantly switch to a different frame (zero-duration)
scene.at(0.0, SetAnim(hero, "idle"))
```

---

## 9. Diagram primitives

### Box

A labelled rectangle with a slightly lighter border.

```python
from pixelreel import Box

box = Box(
    x=20, y=40,
    w=80, h=24,
    label="QUERY",
    color="steel",        # fill colour
    text_color="white",   # label colour
    text_scale=1,         # 1 = 5×7 font, 2 = 10×14 font
)
scene.add(box)
```

`box.center_x` / `box.center_y` give the centre point — used by `Connector`.

### Connector

Draws an arrow from one `Box`'s edge to another's, computing the correct exit/entry point automatically.

```python
from pixelreel import Connector

c = Connector(
    src=box_a,
    dst=box_b,
    color="white",
    dashed=False,
    head_size=5,
)
scene.add(c)
```

### FlowDiagram

A container that draws its children together. Useful for grouping a diagram so you can fade the whole thing at once.

```python
from pixelreel import FlowDiagram, Box, Connector, FadeIn

diagram = FlowDiagram(x=0, y=0)
b1 = Box(x=10, y=60, w=60, h=22, label="A", color="teal")
b2 = Box(x=120, y=60, w=60, h=22, label="B", color="purple")
c  = Connector(b1, b2)
diagram.add(b1, b2, c)

scene.add(diagram)
scene.at(0.0, FadeIn(diagram, duration=0.5))
```

### Building a pipeline step by step

```python
# Fade each node in sequentially, then show connectors
scene.at(0.0, FadeIn(b_input,  duration=0.3))
scene.at(0.4, FadeIn(b_model,  duration=0.3))
scene.at(0.7, FadeIn(c_arrow,  duration=0.2))   # arrow appears last
scene.at(1.0, FadeIn(b_output, duration=0.3))
```

---

## 10. Effect actions

### Pulse

Oscillates `alpha` between `1 - amplitude` and `1.0`. Good for "thinking" or "active" nodes.

```python
from pixelreel import Pulse

scene.at(2.0, Pulse(llm_box, amplitude=0.4, frequency=2.0, duration=3.0))
```

### Shake

Jitters position deterministically (same `t` always gives the same offset). Good for error states.

```python
from pixelreel import Shake

scene.at(1.5, Shake(error_box, intensity=4, duration=0.5))
```

### Flash

Alpha spikes from 0 → 1 → 0 in a sine arch. Good for highlighting a moment.

```python
from pixelreel import Flash

scene.at(3.0, Flash(highlight_box, duration=0.3))
```

---

## 11. Pixel text

```python
from pixelreel.primitives.text import PixelText

label = PixelText(
    "HELLO WORLD",
    x=60, y=20,
    color="accent",
    scale=2,        # 1 = 5×7px, 2 = 10×14px, etc.
)
scene.add(label)
```

Supported characters: `A–Z`, `0–9`, `. , ! ? : - + /` and space. Lowercase is automatically mapped to uppercase.

`PixelText` is a `Drawable` so all action types work on it:

```python
scene.at(0.0, FadeIn(label, duration=0.5))
scene.at(1.0, MoveTo(label, x=10, y=20, duration=0.8, ease="ease_out"))
```

---

## 12. Export formats

```bash
pixelreel export scenes/foo.py                        # MP4 (default)
pixelreel export scenes/foo.py --format gif           # animated GIF
pixelreel export scenes/foo.py --format prores        # ProRes 4444 MOV with alpha
pixelreel export scenes/foo.py --format png           # single frame (t=0)
pixelreel export scenes/foo.py --format png-sequence  # all frames as PNGs
```

| Flag | Default | Notes |
|------|---------|-------|
| `--fps 24` | 24 | Also 30, 60 |
| `--scale 4` | 4 | 1, 2, 4, 6 |
| `--crf 18` | 18 | MP4 quality; lower = larger file |
| `--out PATH` | `clips/<name>.<ext>` | Override output path |

**ProRes with alpha** — for Premiere compositing over a custom background:

```bash
pixelreel export scenes/foo.py --format prores
# → clips/foo.mov  (ProRes 4444, yuva444p10le, full alpha channel)
```

**GIF tips:**
- Use `--fps 12` or `--fps 15` to keep file size manageable
- Scale 2 (`--scale 2`) is usually enough for web GIFs
- The exporter uses ffmpeg's `palettegen` for best colour quality

---

## 13. Preview server

```bash
pixelreel preview scenes/foo.py
# Opens http://localhost:5173 in your browser
```

| Keyboard | Action |
|----------|--------|
| `Space` | Play / Pause |
| `← →` | Step one frame |
| `E` | Export MP4 |

**Hot reload**: edit and save any `.py` file the scene imports → the current frame updates in the browser within ~150ms. The playhead stays where it is.

Options:

```bash
pixelreel preview scenes/foo.py --port 8080 --scale 2 --no-browser
```

---

## 14. CLI reference

```
pixelreel new     scenes/foo.py          Scaffold a blank scene file
pixelreel preview scenes/foo.py          Live preview server
pixelreel export  scenes/foo.py          Export to clips/
pixelreel list    [scenes/]             List all .py scene files
```

---

## 15. Recipes

### Staggered fade-in of multiple boxes

```python
boxes = [Box(x=10 + i*80, y=70, w=70, h=24, label=name, color="teal")
         for i, name in enumerate(["INPUT", "MODEL", "OUTPUT"])]
scene.add(*boxes)

for i, box in enumerate(boxes):
    scene.at(i * 0.3, FadeIn(box, duration=0.4))
```

### Make a connector appear after both its boxes are visible

```python
scene.at(0.0, FadeIn(box_a, duration=0.4))
scene.at(0.4, FadeIn(box_b, duration=0.4))
# Connector starts invisible, fades in after boxes are done
conn = Connector(box_a, box_b, color="white")
conn.alpha = 0.0
conn._capture_init(x=0.0, y=0.0, alpha=0.0, visible=True)
scene.add(conn)
scene.at(0.8, FadeIn(conn, duration=0.3))
```

### Hero walks on screen and waves

```python
hero = Hero(x=-20, y=110, scale=3)   # start off-screen left
scene.add(hero)

scene.at(0.0, Sequence([
    hero.walk_to(x=80, y=110, duration=1.5),
    Wait(0.2),
    hero.wave(times=2),
]))
```

### Looping pulse for the duration of a scene

```python
scene.at(0.0, Pulse(node, amplitude=0.3, frequency=1.5, duration=scene.duration))
```

### Shake on an error state, then fade out

```python
scene.at(2.0, Sequence([
    Shake(error_box, intensity=5, duration=0.4),
    FadeOut(error_box, duration=0.5),
]))
```

### Custom easing lambda

```python
import math
# Elastic easing
elastic = lambda t: math.sin(13 * math.pi / 2 * t) * (2 ** (-10 * t)) + 1
scene.at(0.0, MoveTo(rect, x=200, y=90, duration=1.0, ease=elastic))
```

### Export a scene at 60 fps for slow-motion review

```bash
pixelreel export scenes/foo.py --fps 60 --format mp4
```

### Batch export all scenes

```bash
pixelreel export 'scenes/*.py'
```
