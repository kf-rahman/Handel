"""[VISUAL] the pipeline, built one box at a time (classify/segment/retrieve/similar)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("18_pipeline", duration=8.0)

title = hide(ctext("FOUR OPERATIONS", 16, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

stages = [
    ("IMAGE", "steel"),
    ("CLASSIFY", "teal"),
    ("SEGMENT", "teal"),
    ("RETRIEVE", "purple"),
    ("SIMILAR", "purple"),
]
bw, bh, gap = 54, 42, 8
total = bw * len(stages) + gap * (len(stages) - 1)
x0 = (W - total) // 2
by = 78
boxes = []
for i, (lbl, col) in enumerate(stages):
    x = x0 + i * (bw + gap)
    b = hide(Box(x=x, y=by, w=bw, h=bh, label=lbl, color=col, text_color="white"))
    scene.add(b)
    boxes.append(b)
    scene.at(1.0 + i * 0.7, FadeIn(b, duration=0.4))
    if i > 0:
        conn = hide(Connector(boxes[i - 1], b, color="muted", head_size=5))
        scene.add(conn)
        scene.at(1.3 + i * 0.7, FadeIn(conn, duration=0.3))

foot = hide(ctext("IMAGE TO NUMBERS- THEN ARRANGE THESE FOUR", 138, scale=1, color="muted"))
scene.add(foot)
foot2 = hide(ctext("WHAT . WHERE . LOOK IT UP . NEAREST", 154, scale=1, color="gold"))
scene.add(foot2)
scene.at(5.0, FadeIn(foot, duration=0.6))
scene.at(5.4, FadeIn(foot2, duration=0.6))
