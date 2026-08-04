"""[VISUAL] the three buckets (accessibility / product improvements / new products)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("05_three_buckets", duration=7.0)

title = hide(ctext("WHAT CAME OUT OF IT", 20, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

buckets = [
    ("1", "ACCESSIBILITY", "teal"),
    ("2", "PRODUCT GAINS", "purple"),
    ("3", "NEW PRODUCTS", "orange"),
]
cw, ch, gap = 92, 70, 12
total = cw * 3 + gap * 2
x0 = (W - total) // 2
cy = 66
for i, (num, label, col) in enumerate(buckets):
    x = x0 + i * (cw + gap)
    box = hide(Box(x=x, y=cy, w=cw, h=ch, label="", color=col))
    scene.add(box)
    numt = hide(text(num, x + cw // 2 - 6, cy + 10, scale=3, color="white"))
    lbl = hide(text(label, x + (cw - text_width(label, 1)) // 2, cy + ch - 18,
                    scale=1, color="white"))
    scene.add(numt, lbl)
    for d in (box, numt, lbl):
        scene.at(1.0 + i * 0.6, FadeIn(d, duration=0.5))

foot = hide(ctext("THREE WAYS VISION CHANGED PRODUCTS", 150, scale=1, color="muted"))
scene.add(foot)
scene.at(3.4, FadeIn(foot, duration=0.6))
