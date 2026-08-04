"""[VISUAL] flatten - the 7x7x512 block unrolling into a single bar, then FC layers."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("16_flatten", duration=8.0)

title = hide(ctext("FLATTEN, THEN DECIDE", 12, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Row A: block -> unrolled bar
block = hide(Rect(x=20, y=40, w=40, h=40, color="purple", filled=True))
scene.add(block)
blabel = hide(text("7X7X512", 12, 84, scale=1, color="muted"))
scene.add(blabel)
scene.at(0.6, FadeIn(block, duration=0.5))
scene.at(0.8, FadeIn(blabel, duration=0.4))

arr1 = hide(Arrow(x1=64, y1=60, x2=88, y2=60, color="muted", head_size=5))
scene.add(arr1)
scene.at(1.4, FadeIn(arr1, duration=0.3))

# the unroll
bar = make_wipe(94, 54, 196, 14, "accent")
scene.add(bar)
scene.at(1.8, Reveal(bar, 196, duration=1.0, ease="ease_out"))
barlabel = hide(text("25,088 NUMBERS IN A ROW", 94, 40, scale=1, color="gold"))
scene.add(barlabel)
scene.at(2.6, FadeIn(barlabel, duration=0.5))

# Row B: fully-connected layers 4096 -> 4096 -> 1000
fc = [("4096", "teal"), ("4096", "teal"), ("1000", "purple")]
fw, fh, fgap = 62, 34, 24
total = fw * 3 + fgap * 2
fx0 = (W - total) // 2
fy = 104
prev = None
boxes = []
for i, (lbl, col) in enumerate(fc):
    fx = fx0 + i * (fw + fgap)
    b = hide(Box(x=fx, y=fy, w=fw, h=fh, label=lbl, color=col, text_color="white"))
    scene.add(b)
    boxes.append(b)
    scene.at(3.2 + i * 0.6, FadeIn(b, duration=0.4))
    if prev is not None:
        conn = hide(Connector(prev, b, color="muted", head_size=5))
        scene.add(conn)
        scene.at(3.5 + i * 0.6, FadeIn(conn, duration=0.3))
    prev = b

fclbl = hide(text("FULLY CONNECTED", fx0, fy - 12, scale=1, color="muted"))
scene.add(fclbl)
scene.at(3.2, FadeIn(fclbl, duration=0.4))

# result
res = hide(ctext("HIGHEST OF 1000 WINS - THAT IS THE ANSWER", 150, scale=1, color="gold"))
scene.add(res)
scene.at(5.4, FadeIn(res, duration=0.6))
