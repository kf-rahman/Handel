"""[VISUAL] the metric groups (adoption / quality / downstream)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("26_metrics", duration=8.0)

title = hide(ctext("WHAT TO MEASURE", 12, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

cols = [
    (12, "ADOPTION", "teal", ["SESSION SHARE", "REPEAT RATE"]),
    (128, "QUALITY", "gold", ["ZERO-RESULT RATE", "ABANDONMENT", "CLICK POSITION", "REFORMULATION"]),
    (236, "DOWNSTREAM", "purple", ["CONVERSION", "TIME-TO-FIND"]),
]
for ci, (x, head, col, items) in enumerate(cols):
    h = hide(text(head, x, 44, scale=1, color=col))
    scene.add(h)
    scene.at(0.8 + ci * 0.3, FadeIn(h, duration=0.4))
    for i, it in enumerate(items):
        dot = hide(Rect(x=x, y=62 + i * 18 + 1, w=5, h=5, color=col))
        t = hide(text(it, x + 10, 62 + i * 18, scale=1, color="white"))
        scene.add(dot, t)
        for d in (dot, t):
            scene.at(1.6 + ci * 0.4 + i * 0.25, FadeIn(d, duration=0.35))

foot = hide(ctext("TIME-TO-FIND : THE WIN IS THE NUMBER GOING DOWN", 156, scale=1, color="muted"))
scene.add(foot)
scene.at(5.4, FadeIn(foot, duration=0.6))
