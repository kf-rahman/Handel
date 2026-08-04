"""[VISUAL] the photo, 224x224 grid overlaid."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("11_image_grid", duration=7.0)

title = hide(ctext("AN IMAGE IS JUST NUMBERS", 12, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# The photo (left)
px, py, ps = 34, 32, 120
photo = hide(Box(x=px, y=py, w=ps, h=ps, label="", color="bg_alt"))
scene.add(photo)
scene.at(0.5, FadeIn(photo, duration=0.5))
# a tiny scene inside: sun, ground, a figure
sun = hide(Circle(x=px + 96, y=py + 28, radius=12, color="gold"))
grnd = hide(Rect(x=px + 4, y=py + 92, w=ps - 8, h=24, color="teal"))
fig = hide(person(px + 30, py + 60, scale=3, skin="gold", shirt="orange"))
scene.add(sun, grnd, fig)
for d in (sun, grnd, fig):
    scene.at(0.8, FadeIn(d, duration=0.5))

# Grid overlay
step = 12
gridlines = []
for gx in range(px, px + ps + 1, step):
    gridlines.append(Line(x1=gx, y1=py, x2=gx, y2=py + ps, color="muted"))
for gy in range(py, py + ps + 1, step):
    gridlines.append(Line(x1=px, y1=gy, x2=px + ps, y2=gy, color="muted"))
for gl in gridlines:
    hide(gl); scene.add(gl)
for gl in gridlines:
    scene.at(1.6, FadeIn(gl, duration=0.6))

# Right-side numbers
tx = 176
lines = [
    ("224 X 224", "white", 2, 44),
    ("X 3 CHANNELS", "muted", 1, 66),
    ("EQUALS", "muted", 1, 84),
    ("150,528", "accent", 3, 96),
    ("NUMBERS", "gold", 1, 122),
]
for txt, col, sc, yy in lines:
    t = hide(text(txt, tx, yy, scale=sc, color=col))
    scene.add(t)
    scene.at(2.6, FadeIn(t, duration=0.6))

foot = hide(ctext("NO CONCEPT OF A LAMP IN HERE YET", 160, scale=1, color="muted"))
scene.add(foot)
scene.at(4.0, FadeIn(foot, duration=0.6))
