"""CLIP 10 — Prove it works (The "Find" cont.): A/B testing & metrics.

Beat: mention A/B testing, key metrics, and circle back to the value prop.
Visual: traffic splits into control (A, old) and treatment (B, with model);
their metric bars grow, B clearly higher; a lift callout names the win.
"""
from handel import Scene, FadeIn, Box, Rect, PixelText, Arrow, MoveTo, Pulse
from scenes.shared import img_kit as k

scene = Scene(name="10_ab_testing", duration=10.0)

title = k.hide(k.ctext("BUT DID IT ACTUALLY WORK", 8, color="white", scale=1))

split = k.hide(Box(x=126, y=26, w=68, h=18, label="TRAFFIC", color="teal", text_scale=1))
aA = k.hide(Arrow(x1=140, y1=46, x2=100, y2=64, color="muted", head_size=4))
aB = k.hide(Arrow(x1=180, y1=46, x2=222, y2=64, color="muted", head_size=4))

# Variant A (control) and B (with model)
va = k.hide(Box(x=52, y=66, w=76, h=20, label="A . OLD", color="steel", text_scale=1))
vb = k.hide(Box(x=196, y=66, w=76, h=20, label="B . MODEL", color="gold", text_color="ink", text_scale=1))

BASE = 158
a_h, b_h = 28, 56
bar_a = Rect(x=74, y=BASE, w=32, h=a_h, color="steel")
k.hide(bar_a)
bar_b = Rect(x=218, y=BASE, w=32, h=b_h, color="gold")
k.hide(bar_b)
mlbl = k.hide(k.ctext("ENGAGEMENT", BASE + 4, color="muted", scale=1))

# Lift callout — placed in clear space to the right of bar B
liftarrow = k.hide(Arrow(x1=236, y1=BASE - a_h, x2=236, y2=BASE - b_h + 2, color="accent", head_size=5))
lift = k.hide(PixelText("+18 PCT", x=256, y=BASE - b_h + 2, color="accent", scale=1))

scene.add(title, split, aA, aB, va, vb, bar_a, bar_b, mlbl, liftarrow, lift)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.8, FadeIn(split, duration=0.4))
scene.at(1.3, FadeIn(aA, duration=0.3))
scene.at(1.3, FadeIn(aB, duration=0.3))
scene.at(1.7, FadeIn(va, duration=0.4))
scene.at(1.7, FadeIn(vb, duration=0.4))

# Bars rise from the baseline
scene.at(2.4, FadeIn(bar_a, duration=0.3))
scene.at(2.4, MoveTo(bar_a, x=74, y=BASE - a_h, duration=0.8, ease="ease_out"))
scene.at(2.6, FadeIn(bar_b, duration=0.3))
scene.at(2.6, MoveTo(bar_b, x=218, y=BASE - b_h, duration=1.0, ease="ease_out"))
scene.at(2.5, FadeIn(mlbl, duration=0.4))

scene.at(4.0, FadeIn(liftarrow, duration=0.4))
scene.at(4.3, FadeIn(lift, duration=0.4))
scene.at(4.6, Pulse(vb, amplitude=0.35, frequency=1.2, duration=4.0))
