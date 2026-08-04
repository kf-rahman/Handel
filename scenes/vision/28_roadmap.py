"""[VISUAL] roadmap: now / soon / later / much later."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("28_roadmap", duration=8.0)

title = hide(ctext("HOW TO ROLL IT OUT", 12, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

phases = [
    ("NOW", "ONE STAGE, THIN SLICE", "teal"),
    ("SOON", "WIDEN THE SCOPE", "teal_lt"),
    ("LATER", "ADD THE NEXT STAGE", "purple"),
    ("MUCH LATER", "SPECIALISE + ON-DEVICE", "orange"),
]
chip_w, rh = 76, 26
x = 20
for i, (name, action, col) in enumerate(phases):
    y = 42 + i * 30
    ch = hide(Box(x=x, y=y, w=chip_w, h=rh, label=name, color=col, text_color="white"))
    scene.add(ch)
    arr = hide(Arrow(x1=x + chip_w + 2, y1=y + rh // 2, x2=x + chip_w + 18, y2=y + rh // 2,
                     color="muted", head_size=4))
    scene.add(arr)
    act = hide(text(action, x + chip_w + 24, y + rh // 2 - 3, scale=1, color="white"))
    scene.add(act)
    for d in (ch, arr, act):
        scene.at(1.0 + i * 0.6, FadeIn(d, duration=0.45))

foot = hide(ctext("MOVE ONE AXIS AT A TIME:", 158, scale=1, color="gold"))
scene.add(foot)
foot2 = hide(ctext("SCOPE . DEPTH . QUALITY . LATENCY", 170, scale=1, color="muted"))
scene.add(foot2)
scene.at(3.8, FadeIn(foot, duration=0.5))
scene.at(4.2, FadeIn(foot2, duration=0.5))
