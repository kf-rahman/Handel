"""CLIP 04 — The old way fails (The Inciting Incident / "The Need").

Beat: "Until one day, the problem happened. The old way didn't work."
Visual: a real photo (a cat) hits the old system and it confidently answers
"DOG" — a red cross, a shake, failure. This is the callback we resolve in
CLIP 13.
"""
from handel import Scene, FadeIn, Box, PixelText, Shake, Arrow, Flash
from scenes.shared import img_kit as k

scene = Scene(name="04_old_way_fails", duration=9.0)

catimg = k.hide(k.cat(x=26, y=64, scale=7))
frame = k.hide(Box(x=18, y=56, w=56, h=58, label="", color="#1a1f2e"))
catlbl = k.hide(PixelText("A CAT", x=26, y=120, color="white", scale=1))

sys_box = k.hide(Box(x=112, y=74, w=86, h=24, label="OLD SYSTEM", color="steel", text_scale=1))
a_in = k.hide(Arrow(x1=80, y1=86, x2=108, y2=86, color="white", head_size=5))
a_out = k.hide(Arrow(x1=202, y1=86, x2=232, y2=86, color="white", head_size=5))

ans = k.hide(Box(x=236, y=74, w=64, h=24, label="DOG", color="orange", text_color="ink", text_scale=2))
xmark = k.hide(k.cross(x=252, y=104, scale=5))

cap = k.hide(k.ctext("THE OLD WAY BROKE ON THE REAL WORLD", 158, color="orange", scale=1))

scene.add(frame, catimg, catlbl, a_in, sys_box, a_out, ans, xmark, cap)

scene.at(0.2, FadeIn(frame, duration=0.4))
scene.at(0.4, FadeIn(catimg, duration=0.5))
scene.at(0.9, FadeIn(catlbl, duration=0.4))
scene.at(1.4, FadeIn(a_in, duration=0.3))
scene.at(1.7, FadeIn(sys_box, duration=0.4))
scene.at(2.3, Shake(sys_box, intensity=2, duration=1.0))   # straining
scene.at(3.3, FadeIn(a_out, duration=0.3))
scene.at(3.6, FadeIn(ans, duration=0.4))
scene.at(4.0, FadeIn(xmark, duration=0.3))
scene.at(4.2, Shake(ans, intensity=4, duration=0.6))
scene.at(5.2, Shake(ans, intensity=3, duration=0.5))
scene.at(5.0, FadeIn(cap, duration=0.6))
