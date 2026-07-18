"""CLIP 07 — The road of trials (The "Search"): how the model actually works.

Beat: tread lightly on architecture — show the shape of it. A photo goes in,
passes through stacked layers, and a label comes out. Ground it: the value is
the correct label, not the math.
Visual: input photo -> a stack of shrinking feature-map tiles -> a small net ->
label CAT with a check.
"""
from handel import Scene, FadeIn, Box, PixelText, Rect, Arrow, Circle, Line, Pulse
from scenes.shared import img_kit as k

scene = Scene(name="07_cnn_pipeline", duration=11.0)

title = k.hide(k.ctext("INSIDE THE MODEL . KEPT SIMPLE", 8, color="white", scale=1))

# Input photo
photo = [k.hide(p) for p in k.photo_tile(16, 74, cell=3)]
inlbl = k.hide(PixelText("INPUT", x=22, y=118, color="muted", scale=1))

# Stacked feature-map tiles that shrink (conv layers)
maps = []
xs = [86, 128, 166]
sizes = [40, 30, 22]
cols = ["teal", "teal_lt", "purple"]
for x, sz, c in zip(xs, sizes, cols):
    y = 90 - sz // 2
    maps.append(k.hide(Rect(x=x, y=y, w=sz, h=sz, color=c)))
maplbl = k.hide(PixelText("FEATURE LAYERS", x=88, y=132, color="muted", scale=1))

# tiny net + output
nodes, lines, _ = k.net_layers(212, 90, [3, 2], dx=22, r=3, spacing=16)
nodes = [k.hide(n) for n in nodes]

out = k.hide(Box(x=250, y=78, w=56, h=24, label="CAT", color="gold", text_color="ink", text_scale=2))
chk = k.hide(k.check(x=268, y=108, scale=4))

a1 = k.hide(Arrow(x1=62, y1=90, x2=82, y2=90, color="white", head_size=4))
a2 = k.hide(Arrow(x1=190, y1=90, x2=208, y2=90, color="white", head_size=4))
a3 = k.hide(Arrow(x1=236, y1=90, x2=248, y2=90, color="white", head_size=4))

cap = k.hide(k.ctext("PIXELS IN . A CONFIDENT LABEL OUT", 158, color="muted", scale=1))

scene.add(title, *photo, inlbl, *maps, maplbl, *nodes,
          a1, a2, a3, out, chk, cap)

scene.at(0.2, FadeIn(title, duration=0.5))
for p in photo:
    scene.at(0.7, FadeIn(p, duration=0.5))
scene.at(0.9, FadeIn(inlbl, duration=0.4))
scene.at(1.4, FadeIn(a1, duration=0.3))

for i, m in enumerate(maps):
    scene.at(1.8 + i * 0.5, FadeIn(m, duration=0.4, ease="ease_out"))
scene.at(3.4, FadeIn(maplbl, duration=0.4))
# feature layers "process" — subtle pulse
scene.at(3.6, Pulse(maps[1], amplitude=0.4, frequency=2.0, duration=3.0))

scene.at(4.0, FadeIn(a2, duration=0.3))
for i, n in enumerate(nodes):
    scene.at(4.3 + i * 0.12, FadeIn(n, duration=0.3))
scene.at(5.2, FadeIn(a3, duration=0.3))
scene.at(5.5, FadeIn(out, duration=0.5, ease="ease_out"))
scene.at(6.0, FadeIn(chk, duration=0.4))
scene.at(6.4, FadeIn(cap, duration=0.6))
