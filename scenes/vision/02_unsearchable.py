"""[VISUAL] 4 trillion stored, 28 billion/week incoming, 0 searchable."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("02_unsearchable", duration=7.0)

title = hide(ctext("A MOUNTAIN OF PHOTOS", 18, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

# Three stat cards (compact numerals so nothing overflows the card)
cards = [
    ("4T", "PHOTOS STORED", "teal", "accent"),
    ("28B", "ADDED PER WEEK", "teal", "accent"),
    ("0", "SEARCHABLE", "orange", "white"),
]
cw, ch, gap = 92, 82, 12
total = cw * 3 + gap * 2
x0 = (W - total) // 2
cy = 56
third_x = x0 + 2 * (cw + gap)
for i, (big, small, col, big_col) in enumerate(cards):
    x = x0 + i * (cw + gap)
    parts = stat_card(x, cy, cw, ch, big, small, color=col,
                      big_color=big_col, big_scale=3)
    for p in parts:
        hide(p)
        scene.add(p)
    for p in parts:
        scene.at(1.0 + i * 0.7, FadeIn(p, duration=0.5))

# Emphasis: a throwaway outline ring that flashes around the zero card
# (never flash the card itself — Flash ends at alpha 0).
ring = hide(Rect(x=third_x - 2, y=cy - 2, w=cw + 4, h=ch + 4, color="orange", filled=False))
scene.add(ring)
scene.at(3.3, Flash(ring, duration=0.7))

foot = hide(ctext("STORED. UNREACHABLE.", 150, scale=1, color="muted"))
scene.add(foot)
scene.at(3.8, FadeIn(foot, duration=0.6))
