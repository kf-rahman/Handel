"""CLIP 15 — It already shipped (grounding the value in real products).

Beat: circle back to business value with proof — real products built on this
lineage of image models, each with a hard number.
Visual: a list scans in row by row, coloured bullet + product + the number.
"""
from handel import Scene, FadeIn, Rect, PixelText
from scenes.shared import img_kit as k

scene = Scene(name="15_products", duration=12.0)

title = k.hide(k.ctext("IT ALREADY SHIPPED", 10, color="accent", scale=2))

rows = [
    ("PINTEREST LENS", "80B SEARCHES / MO", "gold"),
    ("GOOGLE LENS", "20B SEARCHES / MO", "teal_lt"),
    ("APPLE FACE ID", "ALL ON-DEVICE", "purple"),
    ("JOHN DEERE SEE+SPRAY", "31M GALLONS SAVED", "#5fb37a"),
    ("AMAZON STYLESNAP", "SHOP THE LOOK", "orange"),
]

built = []
y0 = 46
for i, (name, num, color) in enumerate(rows):
    y = y0 + i * 23
    bullet = k.hide(Rect(x=22, y=y, w=8, h=8, color=color))
    nm = k.hide(PixelText(name, x=38, y=y, color="white", scale=1))
    nb = k.hide(PixelText(num, x=196, y=y, color="muted", scale=1))
    built.append((bullet, nm, nb))

cap = k.hide(k.ctext("ONE PAPER . A DECADE OF FEATURES", 168, color="muted", scale=1))

flat = [d for r in built for d in r]
scene.add(title, *flat, cap)

scene.at(0.2, FadeIn(title, duration=0.6))
for i, (bullet, nm, nb) in enumerate(built):
    t = 1.0 + i * 0.8
    scene.at(t, FadeIn(bullet, duration=0.3, ease="ease_out"))
    scene.at(t + 0.1, FadeIn(nm, duration=0.4))
    scene.at(t + 0.35, FadeIn(nb, duration=0.4))

scene.at(5.6, FadeIn(cap, duration=0.6))
