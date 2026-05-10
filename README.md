# pixelreel

Python library for creating pixel-art animations for YouTube tech tutorials.
Write scene files in Python → live browser preview with hot reload → MP4/GIF export.

## Install

```bash
# 1. Clone and install
git clone <repo>
cd pixelreel
pip install -e .

# 2. System ffmpeg (required for MP4/GIF export)
brew install ffmpeg        # macOS
# apt install ffmpeg       # Ubuntu/Debian
```

**Requirements**: Python 3.11+, ffmpeg on PATH.

---

## Quickstart

```bash
# Create a blank scene
pixelreel new scenes/my_scene.py

# Live preview with hot reload
pixelreel preview scenes/my_scene.py

# Export to MP4
pixelreel export scenes/my_scene.py

# Export to GIF
pixelreel export scenes/my_scene.py --format gif

# List all scenes
pixelreel list
```

---

## Example 1 — Three coloured rectangles (static)

```python
# scenes/three_rects.py
from pixelreel import Scene, Rect

scene = Scene(name="three_rects", duration=2.0)

scene.add(
    Rect(x=20,  y=70, w=40, h=40, color="amber"),
    Rect(x=140, y=70, w=40, h=40, color="teal"),
    Rect(x=260, y=70, w=40, h=40, color="purple"),
)
```

```bash
pixelreel export scenes/three_rects.py --format png
```

Produces `clips/three_rects_frame0000.png` — a 1280×720 pixel-art image with
three coloured squares on the dark background.

---

## Example 2 — Animated rectangle with fade and movement

```python
# scenes/anim_rect.py
from pixelreel import Scene, Rect, FadeIn, MoveTo

scene = Scene(name="anim_rect", duration=3.0)

rect = Rect(x=20, y=70, w=40, h=40, color="accent")
scene.add(rect)

scene.at(0.0, FadeIn(rect, duration=0.5))
scene.at(0.5, MoveTo(rect, x=260, y=70, duration=2.0, ease="ease_out"))
```

```bash
pixelreel export scenes/anim_rect.py
# → clips/anim_rect.mp4
```

The rectangle fades in over 0.5 s then slides right with ease-out easing.

---

## Example 3 — RAG pipeline diagram with Hero character

```python
# scenes/rag_demo.py
from pixelreel import Scene, FadeIn, Pulse
from pixelreel.primitives.diagram import Box, Connector
from pixelreel.primitives.text import PixelText
from scenes.shared.characters import Hero

scene = Scene(name="rag_demo", duration=6.0)

title       = PixelText("RAG PIPELINE", x=70, y=8, color="accent")
b_query     = Box(x=10,  y=60, w=58, h=22, label="QUERY",     color="steel")
b_retriever = Box(x=100, y=60, w=70, h=22, label="RETRIEVER", color="teal")
b_llm       = Box(x=210, y=88, w=45, h=22, label="LLM",       color="purple")
c1 = Connector(b_query, b_retriever)
c2 = Connector(b_retriever, b_llm)
hero = Hero(x=260, y=20, scale=2)

scene.add(title, b_query, b_retriever, b_llm, c1, c2, hero)

scene.at(0.0, FadeIn(b_query,     duration=0.4))
scene.at(0.5, FadeIn(b_retriever, duration=0.4))
scene.at(1.0, FadeIn(b_llm,       duration=0.4))
scene.at(1.5, Pulse(b_llm, amplitude=0.4, frequency=2.0, duration=3.0))
scene.at(4.5, hero.wave(times=1))
```

```bash
pixelreel export scenes/rag_demo.py
# → clips/rag_demo.mp4
```

---

## Canvas & export settings

| Flag | Default | Options |
|------|---------|---------|
| `--fps` | 24 | 24, 30, 60 |
| `--scale` | 4 | 1, 2, 4, 6 |
| `--format` | mp4 | mp4, gif, prores, png, png-sequence |
| `--crf` | 18 | 0–51 (lower = better quality) |
| `--out` | clips/<name>.<ext> | any path |

Canvas is always 320×180 internally. At `--scale 4` → 1280×720 output (nearest-neighbour, no blur).
Use `--scale 6` for 1920×1080.

---

## Built-in palette

| Name | Hex | | Name | Hex |
|------|-----|-|------|-----|
| `bg` | `#0d0f1a` | | `amber` | `#f4a261` |
| `bg_alt` | `#1a1f2e` | | `gold` | `#e9c46a` |
| `teal` | `#264653` | | `orange` | `#e76f51` |
| `purple` | `#3d2d52` | | `accent` | `#ffd166` |
| `steel` | `#4a5568` | | `white` | `#f4f1de` |
| `muted` | `#7a8089` | | `ink` | `#0d0f1a` |

Use palette names or hex strings interchangeably: `color="amber"` or `color="#f4a261"`.

---

## Preview server hotkeys

| Key | Action |
|-----|--------|
| `Space` | Play / Pause |
| `←` / `→` | Step one frame |
| `E` | Export MP4 |

---

## Project layout

```
pixelreel/          # library source
scenes/             # your scene files (one .py per visual)
assets/             # sprite/character definitions
clips/              # exported video output (git-ignored)
tests/              # pytest suite
```
