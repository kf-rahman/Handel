"""[VISUAL] 2x2 pooling - four cells collapsing to one."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("14_pooling", duration=7.0)

title = hide(ctext("MAX POOLING", 12, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))
sub = hide(ctext("KEEP THE LARGEST- THROW AWAY THE REST", 40, scale=1, color="muted"))
scene.add(sub)
scene.at(0.6, FadeIn(sub, duration=0.5))

# Left 2x2 grid
grid = [[1, 3], [2, 8]]
cell = 40
gx, gy = 60, 60
mid_y = gy + cell            # vertical centre of the 2x2
for r in range(2):
    for c in range(2):
        v = grid[r][c]
        x, y = gx + c * cell, gy + r * cell
        is_max = (v == 8)
        box = hide(Box(x=x, y=y, w=cell, h=cell, label="",
                       color="accent" if is_max else "teal"))
        val = hide(text(str(v), x + (cell - text_width(str(v), 2)) // 2,
                        y + cell // 2 - 7, scale=2,
                        color="ink" if is_max else "white"))
        scene.add(box, val)
        scene.at(1.0 + (r * 2 + c) * 0.2, FadeIn(box, duration=0.4))
        scene.at(1.0 + (r * 2 + c) * 0.2, FadeIn(val, duration=0.4))

# Emphasis ring flashing on the max cell
ring = hide(Rect(x=gx + cell - 2, y=gy + cell - 2, w=cell + 4, h=cell + 4,
                 color="gold", filled=False))
scene.add(ring)
scene.at(3.0, Flash(ring, duration=0.7))

# Arrow -> single result cell (aligned to grid centre)
arr = hide(Arrow(x1=gx + 2 * cell + 8, y1=mid_y, x2=gx + 2 * cell + 44, y2=mid_y,
                 color="muted", head_size=5))
scene.add(arr)
scene.at(3.3, FadeIn(arr, duration=0.4))
rx = gx + 2 * cell + 50
ry = mid_y - cell // 2
res = hide(Box(x=rx, y=ry, w=cell, h=cell, label="", color="accent"))
resv = hide(text("8", rx + (cell - text_width("8", 2)) // 2, ry + cell // 2 - 7,
                 scale=2, color="ink"))
scene.add(res, resv)
scene.at(3.6, FadeIn(res, duration=0.5))
scene.at(3.7, FadeIn(resv, duration=0.5))

foot = hide(ctext("224 GOES TO 112. 3/4 OF SPACE- GONE.", 150, scale=1, color="gold"))
scene.add(foot)
scene.at(4.6, FadeIn(foot, duration=0.6))
