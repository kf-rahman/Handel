"""[VISUAL] the three numbers (Pinterest / Google Lens / John Deere)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("25_three_numbers", duration=7.0)

title = hide(ctext("WHAT IT WAS WORTH", 18, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

cards = [
    ("80B", "PINTEREST/MO", "purple"),
    ("20B", "GOOGLE LENS/MO", "teal"),
    ("31M", "GALLONS SAVED", "orange"),
]
cw, ch, gap = 92, 80, 12
total = cw * 3 + gap * 2
x0 = (W - total) // 2
cy = 58
for i, (big, small, col) in enumerate(cards):
    x = x0 + i * (cw + gap)
    parts = stat_card(x, cy, cw, ch, big, small, color=col,
                      big_color="white" if col == "orange" else "accent",
                      big_scale=3)
    for p in parts:
        hide(p); scene.add(p)
    for p in parts:
        scene.at(1.0 + i * 0.6, FadeIn(p, duration=0.5))

foot = hide(ctext("NOBODY PUBLISHED THE COSTS. THIS IS THE VALUE.", 150, scale=1, color="muted"))
scene.add(foot)
scene.at(3.4, FadeIn(foot, duration=0.6))
