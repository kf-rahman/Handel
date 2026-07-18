"""CLIP 13 — The final test (The "Return").

Beat: return to the original failing problem from CLIP 04 and solve it easily.
Visual: the SAME cat photo, now through the NEW MODEL, returns "CAT" with a
green check. Direct callback — the failure is resolved.
"""
from handel import Scene, FadeIn, Box, PixelText, Arrow, Pulse, Flash
from scenes.shared import img_kit as k

scene = Scene(name="13_the_return", duration=9.0)

title = k.hide(k.ctext("BACK TO THE PROBLEM . SOLVED", 10, color="white", scale=1))

frame = k.hide(Box(x=18, y=56, w=56, h=58, label="", color="#1a1f2e"))
catimg = k.hide(k.cat(x=26, y=64, scale=7))
catlbl = k.hide(PixelText("THE SAME CAT", x=14, y=120, color="muted", scale=1))

sys_box = k.hide(Box(x=108, y=74, w=94, h=24, label="NEW MODEL", color="gold", text_color="ink", text_scale=1))
a_in = k.hide(Arrow(x1=80, y1=86, x2=104, y2=86, color="white", head_size=5))
a_out = k.hide(Arrow(x1=206, y1=86, x2=232, y2=86, color="white", head_size=5))

ans = k.hide(Box(x=236, y=74, w=64, h=24, label="CAT", color="#2f6b4a", text_scale=2))
chk = k.hide(k.check(x=252, y=104, scale=5))

cap = k.hide(k.ctext("SAME PHOTO . NOW IT JUST KNOWS", 158, color="#5fb37a", scale=1))

scene.add(frame, catimg, catlbl, a_in, sys_box, a_out, ans, chk, cap)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.6, FadeIn(frame, duration=0.4))
scene.at(0.8, FadeIn(catimg, duration=0.5))
scene.at(1.3, FadeIn(catlbl, duration=0.4))
scene.at(1.8, FadeIn(a_in, duration=0.3))
scene.at(2.1, FadeIn(sys_box, duration=0.4))
scene.at(2.4, Pulse(sys_box, amplitude=0.35, frequency=2.0, duration=1.6))
scene.at(4.0, FadeIn(a_out, duration=0.3))
scene.at(4.3, FadeIn(ans, duration=0.5, ease="ease_out"))
scene.at(4.8, FadeIn(chk, duration=0.4))
scene.at(5.0, FadeIn(cap, duration=0.6))
scene.at(5.2, Pulse(ans, amplitude=0.25, frequency=1.0, duration=3.0))
