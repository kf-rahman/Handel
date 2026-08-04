"""[VISUAL] the three conditions (when visual search is clearly worth it)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("27_three_conditions", duration=8.0)

title = hide(ctext("WHEN IT IS WORTH IT", 14, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

rows = [
    ("INTENT YOU CANT TYPE", "PINTEREST", "teal"),
    ("CATALOGUE OUTPACES TAGGING", "EBAY", "purple"),
    ("REAL-TIME IN THE PHYSICAL WORLD", "SEE AND SPRAY", "orange"),
]
rw, rh = 280, 34
x = (W - rw) // 2
for i, (cond, ex, col) in enumerate(rows):
    y = 48 + i * 40
    box = hide(Box(x=x, y=y, w=rw, h=rh, label="", color=col))
    scene.add(box)
    num = hide(text(str(i + 1), x + 8, y + 10, scale=2, color="white"))
    ct = hide(text(cond, x + 30, y + 6, scale=1, color="white"))
    et = hide(text(ex, x + 30, y + 20, scale=1, color="ink"))
    scene.add(num, ct, et)
    for d in (box, num, ct, et):
        scene.at(1.0 + i * 0.7, FadeIn(d, duration=0.5))

foot = hide(ctext("IF AN IMAGE LOWERS THE FRICTION- DO IT", 172, scale=1, color="muted"))
scene.add(foot)
scene.at(3.6, FadeIn(foot, duration=0.6))
