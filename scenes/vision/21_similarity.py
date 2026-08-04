"""[VISUAL] similarity - turn it into a vector, find the closest vectors."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *
import math

scene = base_scene("21_similarity", duration=7.0)

title = hide(ctext("SIMILARITY : FIND THE NEIGHBOURS", 12, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Left: image -> vector (a row of small cells)
photo = hide(Box(x=20, y=54, w=48, h=48, label="", color="bg_alt"))
subj = hide(Circle(x=44, y=78, radius=12, color="orange"))
scene.add(photo, subj)
scene.at(0.5, FadeIn(photo, duration=0.4))
scene.at(0.7, FadeIn(subj, duration=0.4))
arr1 = hide(Arrow(x1=70, y1=78, x2=88, y2=78, color="muted", head_size=4))
scene.add(arr1)
scene.at(1.2, FadeIn(arr1, duration=0.3))
vec_cols = ["teal", "gold", "purple", "orange", "teal_lt", "steel"]
for i, c in enumerate(vec_cols):
    cellb = hide(Rect(x=92 + i * 11, y=70, w=10, h=16, color=c))
    scene.add(cellb)
    scene.at(1.4 + i * 0.08, FadeIn(cellb, duration=0.3))
veclbl = hide(text("A VECTOR", 92, 92, scale=1, color="muted"))
scene.add(veclbl)
scene.at(1.9, FadeIn(veclbl, duration=0.4))

# Right: scatter of dots with a query + nearest neighbours
arr2 = hide(Arrow(x1=162, y1=78, x2=180, y2=78, color="muted", head_size=4))
scene.add(arr2)
scene.at(2.2, FadeIn(arr2, duration=0.3))
qx, qy = 250, 82
# background dots
import random
random.seed(7)
dots = [(210, 55), (285, 60), (225, 110), (280, 112), (300, 90), (205, 95)]
for (dx, dy) in dots:
    d = hide(Circle(x=dx, y=dy, radius=3, color="steel"))
    scene.add(d)
    scene.at(2.4, FadeIn(d, duration=0.4))
# nearest neighbours (highlighted) + lines
nn = [(232, 70), (268, 74), (245, 104)]
for (nx, ny) in nn:
    ln = hide(Line(x1=qx, y1=qy, x2=nx, y2=ny, color="gold"))
    dd = hide(Circle(x=nx, y=ny, radius=4, color="gold"))
    scene.add(ln, dd)
    scene.at(3.2, FadeIn(ln, duration=0.4))
    scene.at(3.4, FadeIn(dd, duration=0.4))
# query dot
q = hide(Circle(x=qx, y=qy, radius=5, color="accent"))
scene.add(q)
scene.at(3.0, FadeIn(q, duration=0.4))
qlbl = hide(text("QUERY", qx + 10, qy - 3, scale=1, color="accent"))
scene.add(qlbl)
scene.at(3.6, FadeIn(qlbl, duration=0.4))

foot = hide(ctext("CLOSEST VECTORS- MOST SIMILAR IMAGES", 152, scale=1, color="muted"))
scene.add(foot)
scene.at(4.4, FadeIn(foot, duration=0.6))
