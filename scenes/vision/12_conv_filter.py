"""[VISUAL] a 3x3 filter sliding across the top-left corner."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("12_conv_filter", duration=8.0)

title = hide(ctext("THE CONVOLUTION", 12, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Input pixel grid (left) 8x8 cells
gx, gy, cell, n = 26, 34, 14, 8
for r in range(n):
    for c in range(n):
        cellbox = hide(Rect(x=gx + c * cell, y=gy + r * cell, w=cell, h=cell,
                            color="teal" if (r + c) % 2 else "teal_lt", filled=True))
        scene.add(cellbox)
        scene.at(0.5, FadeIn(cellbox, duration=0.4))
# grid border
border = hide(Rect(x=gx, y=gy, w=cell * n, h=cell * n, color="muted", filled=False))
scene.add(border)
scene.at(0.5, FadeIn(border, duration=0.4))
inlabel = hide(text("224 X 224 X 3", gx, gy + cell * n + 6, scale=1, color="muted"))
scene.add(inlabel)
scene.at(0.9, FadeIn(inlabel, duration=0.4))

# 3x3 filter window that slides across the top-left
win = Rect(x=gx, y=gy, w=cell * 3, h=cell * 3, color="gold", filled=False)
win._capture_init(x=float(gx), y=float(gy), alpha=1.0, visible=True)
scene.add(win)
flabel = hide(text("3X3 FILTER", gx, gy - 12, scale=1, color="gold"))
scene.add(flabel)
scene.at(1.2, FadeIn(flabel, duration=0.4))
# slide: right along top row, then down a step, then right again
scene.at(1.6, Sequence([
    MoveTo(win, x=gx + cell * 5, y=gy, duration=1.4, ease="linear"),
    MoveTo(win, x=gx, y=gy + cell, duration=0.5, ease="ease_in_out"),
    MoveTo(win, x=gx + cell * 5, y=gy + cell, duration=1.4, ease="linear"),
]))

# Arrow to the output feature map (right)
arr = hide(Arrow(x1=gx + cell * n + 6, y1=gy + 40, x2=gx + cell * n + 34, y2=gy + 40,
                 color="muted", head_size=5))
scene.add(arr)
scene.at(2.0, FadeIn(arr, duration=0.3))
ox = gx + cell * n + 40
outmap = hide(Box(x=ox, y=gy, w=70, h=70, label="", color="purple"))
scene.add(outmap)
scene.at(2.2, FadeIn(outmap, duration=0.4))
# one output cell lighting up
hot = hide(Rect(x=ox + 6, y=gy + 6, w=10, h=10, color="accent", filled=True))
scene.add(hot)
scene.at(2.6, FadeIn(hot, duration=0.4))
outlabel = hide(text("64 FILTERS", ox, gy - 12, scale=1, color="gold"))
scene.add(outlabel)
scene.at(2.4, FadeIn(outlabel, duration=0.4))
outdim = hide(text("224 X 224 X 64", ox - 10, gy + 76, scale=1, color="muted"))
scene.add(outdim)
scene.at(2.8, FadeIn(outdim, duration=0.4))

foot = hide(ctext("LEARNED- NOT HAND-CODED. EDGE DETECTORS.", 158, scale=1, color="muted"))
scene.add(foot)
scene.at(4.4, FadeIn(foot, duration=0.6))
