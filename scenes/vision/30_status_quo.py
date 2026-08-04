"""[VISUAL] the numbers (the new status quo)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("30_status_quo", duration=8.0)

title = hide(ctext("THE NEW STATUS QUO", 16, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

cards = [
    ("2B", "EBAY IMGS", "teal"),
    ("4.2B", "PINTEREST", "purple"),
    ("20B", "LENS/MO", "teal_lt"),
    ("31M", "GALLONS", "orange"),
    ("1M+", "DESCRIBED", "steel"),
]
cw, ch, gap = 56, 66, 6
total = cw * 5 + gap * 4
x0 = (W - total) // 2
cy = 56
for i, (big, small, col) in enumerate(cards):
    x = x0 + i * (cw + gap)
    box = hide(Box(x=x, y=cy, w=cw, h=ch, label="", color=col))
    scene.add(box)
    bt = hide(text(big, x + (cw - text_width(big, 2)) // 2, cy + 16, scale=2, color="accent"))
    st = hide(text(small, x + (cw - text_width(small, 1)) // 2, cy + ch - 16, scale=1, color="white"))
    scene.add(bt, st)
    for d in (box, bt, st):
        scene.at(0.9 + i * 0.4, FadeIn(d, duration=0.45))

foot = hide(ctext("UNIMAGINABLE IN 2015", 138, scale=1, color="muted"))
scene.add(foot)
scene.at(3.4, FadeIn(foot, duration=0.6))
signoff = hide(ctext("TILL NEXT TIME !", 158, scale=2, color="gold"))
scene.add(signoff)
scene.at(4.4, FadeIn(signoff, duration=0.8))
