"""CLIP 08 — What the layers learn (still The "Search").

Beat: a look deeper — the model builds understanding in layers: edges, then
parts, then the whole object. This is the "look deeper into the detail" beat,
kept concrete and visual.
Visual: three panels light up left to right — EDGES -> PARTS -> THE CAT.
"""
from handel import Scene, FadeIn, Rect, Line, Circle, PixelText, Arrow
from scenes.shared import img_kit as k

scene = Scene(name="08_feature_hierarchy", duration=10.0)

title = k.hide(k.ctext("IT LEARNS IN LAYERS", 10, color="white", scale=1))

PY, PH, PW = 46, 74, 84
xs = [16, 118, 220]

# Panels (frames)
p1 = k.hide(Rect(x=xs[0], y=PY, w=PW, h=PH, color="#1a1f2e"))
p2 = k.hide(Rect(x=xs[1], y=PY, w=PW, h=PH, color="#1a1f2e"))
p3 = k.hide(Rect(x=xs[2], y=PY, w=PW, h=PH, color="#1a1f2e"))

# Panel 1 content — raw edges (line segments)
e1 = k.hide(Line(x1=26, y1=60, x2=70, y2=95, color="teal_lt"))
e2 = k.hide(Line(x1=70, y1=60, x2=26, y2=95, color="teal_lt"))
e3 = k.hide(Line(x1=26, y1=108, x2=90, y2=108, color="teal_lt"))
edges = [e1, e2, e3]

# Panel 2 content — parts (two eyes + a nose + ear)
eye1 = k.hide(Circle(x=140, y=72, radius=5, color="gold", filled=False))
eye2 = k.hide(Circle(x=166, y=72, radius=5, color="gold", filled=False))
nose = k.hide(Rect(x=150, y=88, w=12, h=8, color="#e07a8a"))
ear = k.hide(Line(x1=134, y1=60, x2=148, y2=52, color="purple"))
parts = [eye1, eye2, nose, ear]

# Panel 3 content — the whole cat
whole = k.hide(k.cat(x=238, y=58, scale=8))

l1 = k.hide(PixelText("EDGES", x=32, y=126, color="muted", scale=1))
l2 = k.hide(PixelText("PARTS", x=134, y=126, color="muted", scale=1))
l3 = k.hide(PixelText("THE CAT", x=232, y=126, color="accent", scale=1))

a1 = k.hide(Arrow(x1=102, y1=83, x2=116, y2=83, color="white", head_size=4))
a2 = k.hide(Arrow(x1=204, y1=83, x2=218, y2=83, color="white", head_size=4))

cap = k.hide(k.ctext("SIMPLE PARTS STACK INTO MEANING", 150, color="muted", scale=1))

scene.add(title, p1, p2, p3, *edges, *parts, whole, l1, l2, l3, a1, a2, cap)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.8, FadeIn(p1, duration=0.4))
for i, e in enumerate(edges):
    scene.at(1.1 + i * 0.25, FadeIn(e, duration=0.3))
scene.at(1.9, FadeIn(l1, duration=0.4))
scene.at(2.3, FadeIn(a1, duration=0.3))

scene.at(2.6, FadeIn(p2, duration=0.4))
for i, pt in enumerate(parts):
    scene.at(2.9 + i * 0.2, FadeIn(pt, duration=0.3))
scene.at(3.9, FadeIn(l2, duration=0.4))
scene.at(4.3, FadeIn(a2, duration=0.3))

scene.at(4.6, FadeIn(p3, duration=0.4))
scene.at(4.9, FadeIn(whole, duration=0.5, ease="ease_out"))
scene.at(5.4, FadeIn(l3, duration=0.4))
scene.at(5.9, FadeIn(cap, duration=0.6))
