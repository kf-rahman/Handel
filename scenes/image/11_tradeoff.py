"""CLIP 11 — The sacrifice (The "Take"): the accuracy-vs-cost curve.

Beat: the PM view — when is more accuracy worth it, and when is "good enough"
actually good enough? You have to give up the urge to chase perfection.
Visual: an accuracy-vs-effort curve with sharp early gains that flatten; a
"GOOD ENOUGH" marker sits at the knee, and the expensive tail is greyed.
"""
from handel import Scene, FadeIn, Line, Circle, PixelText, Arrow, Pulse
from scenes.shared import img_kit as k

scene = Scene(name="11_tradeoff", duration=10.0)

title = k.hide(k.ctext("KNOWING WHEN TO STOP", 10, color="white", scale=1))

# Axes
ox, oy = 56, 142           # origin
xaxis = k.hide(Arrow(x1=ox, y1=oy, x2=280, y2=oy, color="muted", head_size=4))
yaxis = k.hide(Arrow(x1=ox, y1=oy, x2=ox, y2=44, color="muted", head_size=4))
xlbl = k.hide(PixelText("EFFORT + COST", x=150, y=150, color="muted", scale=1))
ylbl = k.hide(PixelText("ACCURACY", x=8, y=40, color="muted", scale=1))

# Curve: steep rise then flat plateau (diminishing returns)
pts = [(56, 140), (78, 104), (100, 80), (128, 68), (162, 62), (210, 59), (268, 57)]
seg_colors = ["gold", "gold", "gold", "accent", "steel", "steel"]  # tail greys out
segs = []
for i in range(len(pts) - 1):
    (x1, y1), (x2, y2) = pts[i], pts[i + 1]
    segs.append(k.hide(Line(x1=x1, y1=y1, x2=x2, y2=y2, color=seg_colors[i])))

# "Good enough" marker at the knee
knee = k.hide(Circle(x=128, y=68, radius=5, color="accent", filled=True))
knee_lbl = k.hide(PixelText("GOOD ENOUGH", x=96, y=44, color="accent", scale=1))

tail_lbl = k.hide(PixelText("COSTLY . TINY GAINS", x=176, y=76, color="muted", scale=1))

scene.add(title, xaxis, yaxis, xlbl, ylbl, *segs, knee, knee_lbl, tail_lbl)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.8, FadeIn(xaxis, duration=0.4))
scene.at(0.8, FadeIn(yaxis, duration=0.4))
scene.at(1.2, FadeIn(xlbl, duration=0.4))
scene.at(1.2, FadeIn(ylbl, duration=0.4))

# Draw the curve segment by segment
for i, s in enumerate(segs):
    scene.at(1.8 + i * 0.35, FadeIn(s, duration=0.3))

scene.at(4.0, FadeIn(knee, duration=0.4, ease="ease_out"))
scene.at(4.2, Pulse(knee, amplitude=0.5, frequency=1.5, duration=5.0))
scene.at(4.4, FadeIn(knee_lbl, duration=0.4))
scene.at(5.2, FadeIn(tail_lbl, duration=0.5))
