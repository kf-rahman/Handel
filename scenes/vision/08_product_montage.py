"""[VISUAL] rapid montage: Google Photos, Apple Photos, eBay, StyleSnap, Snap Scan."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("08_product_montage", duration=7.0)

title = hide(ctext("PRODUCT IMPROVEMENTS", 18, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

products = [
    (("GOOGLE", "PHOTOS"), "teal"),
    (("APPLE", "PHOTOS"), "steel"),
    (("EBAY", ""), "purple"),
    (("STYLE", "SNAP"), "orange"),
    (("SNAP", "SCAN"), "teal_lt"),
]
bw, bh, gap = 56, 60, 8
total = bw * 5 + gap * 4
x0 = (W - total) // 2
cy = 66
for i, ((l1, l2), col) in enumerate(products):
    x = x0 + i * (bw + gap)
    box = hide(Box(x=x, y=cy, w=bw, h=bh, label="", color=col))
    scene.add(box)
    lines = [l for l in (l1, l2) if l]
    ty0 = cy + bh // 2 - (len(lines) * 9) // 2
    for j, ln in enumerate(lines):
        t = hide(text(ln, x + (bw - text_width(ln, 1)) // 2, ty0 + j * 10,
                      scale=1, color="white"))
        scene.add(t)
    # rapid staggered pop
    scene.at(1.0 + i * 0.4, FadeIn(box, duration=0.3))
    for d in scene.drawables[-len(lines):]:
        scene.at(1.15 + i * 0.4, FadeIn(d, duration=0.3))

foot = hide(ctext("SAME TECH- FIVE DIFFERENT BETS", 146, scale=1, color="muted"))
scene.add(foot)
scene.at(3.4, FadeIn(foot, duration=0.6))
