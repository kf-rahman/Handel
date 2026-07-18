"""CLIP 03 — The old way (Comfort Zone / "the old way of thinking").

Beat: before deep learning, engineers hand-crafted features — find edges, build
colour histograms, write if-then rules. Brittle and slow.
Visual: a photo feeds a stack of hand-written rule boxes, which strain and emit
a wobbling "?". The caption names the old paradigm.
"""
from handel import Scene, FadeIn, Box, Connector, PixelText, Shake, Arrow
from scenes.shared import img_kit as k

scene = Scene(name="03_old_way", duration=9.0)

title = k.hide(k.ctext("BEFORE 2012 . THE OLD WAY", 10, color="muted", scale=1))

photo = [k.hide(p) for p in k.photo_tile(20, 66, cell=4)]

r1 = k.hide(Box(x=118, y=44, w=92, h=20, label="FIND EDGES", color="steel", text_scale=1))
r2 = k.hide(Box(x=118, y=76, w=92, h=20, label="COLOR HIST", color="steel", text_scale=1))
r3 = k.hide(Box(x=118, y=108, w=92, h=20, label="HAND RULES", color="steel", text_scale=1))

a_in = k.hide(Arrow(x1=66, y1=86, x2=114, y2=86, color="white", head_size=5))
q = k.hide(PixelText("?", x=250, y=70, color="orange", scale=4))
a_out = k.hide(Arrow(x1=214, y1=86, x2=244, y2=86, color="muted", head_size=5))

cap = k.hide(k.ctext("HUMANS WROTE EVERY RULE BY HAND", 166, color="muted", scale=1))

scene.add(title, *photo, r1, r2, r3, a_in, q, a_out, cap)

scene.at(0.2, FadeIn(title, duration=0.5))
for i, p in enumerate(photo):
    scene.at(0.6, FadeIn(p, duration=0.5))
scene.at(1.2, FadeIn(a_in, duration=0.3))
scene.at(1.5, FadeIn(r1, duration=0.4))
scene.at(1.9, FadeIn(r2, duration=0.4))
scene.at(2.3, FadeIn(r3, duration=0.4))
scene.at(2.9, FadeIn(a_out, duration=0.3))
scene.at(3.2, FadeIn(q, duration=0.4))
# the rules strain: shake the rule stack + the uncertain output
scene.at(4.0, Shake(r3, intensity=2, duration=1.2))
scene.at(4.0, Shake(q, intensity=3, duration=1.4))
scene.at(5.8, Shake(q, intensity=3, duration=1.2))
scene.at(3.6, FadeIn(cap, duration=0.6))
