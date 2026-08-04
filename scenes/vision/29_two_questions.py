"""[VISUAL] 1 and 2 (the two questions to set one of these up)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("29_two_questions", duration=7.0)

title = hide(ctext("IT COMES DOWN TO TWO", 14, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

qs = [
    ("1", "IS DEMAND REAL?", "INTENT THEY CANNOT EXPRESS TODAY", "teal"),
    ("2", "WHICH PROBLEM?", "CLASSIFY . SEGMENT . RETRIEVE . SIMILAR", "purple"),
]
for i, (num, q, sub, col) in enumerate(qs):
    y = 52 + i * 54
    numbox = hide(Box(x=24, y=y, w=40, h=40, label=num, color=col, text_color="white", text_scale=3))
    scene.add(numbox)
    qt = hide(text(q, 78, y + 4, scale=2, color="white"))
    st = hide(text(sub, 78, y + 26, scale=1, color="muted"))
    scene.add(qt, st)
    for d in (numbox, qt, st):
        scene.at(1.0 + i * 0.8, FadeIn(d, duration=0.5))

foot = hide(ctext("NOT DO YOU HAVE IMAGES - EVERYBODY HAS IMAGES", 168, scale=1, color="gold"))
scene.add(foot)
scene.at(3.6, FadeIn(foot, duration=0.6))
