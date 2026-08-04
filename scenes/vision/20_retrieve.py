"""[VISUAL] retrieve - match an isolated region against a catalogue."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("20_retrieve", duration=7.0)

title = hide(ctext("RETRIEVE : LOOK IT UP", 14, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Isolated region (left)
region = hide(Box(x=26, y=54, w=72, h=72, label="", color="bg_alt"))
scene.add(region)
scene.at(0.5, FadeIn(region, duration=0.5))
# a "lamp"-ish item
shade = hide(Rect(x=48, y=64, w=28, h=14, color="gold"))
pole = hide(Rect(x=60, y=78, w=4, h=32, color="muted"))
basep = hide(Rect(x=52, y=110, w=20, h=4, color="muted"))
scene.add(shade, pole, basep)
for d in (shade, pole, basep):
    scene.at(0.8, FadeIn(d, duration=0.4))
rlabel = hide(text("A REGION", 26, 130, scale=1, color="muted"))
scene.add(rlabel)
scene.at(1.0, FadeIn(rlabel, duration=0.4))

# Arrow -> catalogue
arr = hide(Arrow(x1=102, y1=90, x2=126, y2=90, color="muted", head_size=5))
scene.add(arr)
scene.at(1.6, FadeIn(arr, duration=0.3))

clabel = hide(text("MATCH IN CATALOGUE", 134, 40, scale=1, color="gold"))
scene.add(clabel)
scene.at(1.8, FadeIn(clabel, duration=0.4))
rows = [
    ("DESK LAMP - 42 USD", "teal", "white"),
    ("TABLE LAMP - 55 USD", "bg_alt", "muted"),
    ("FLOOR LAMP - 80 USD", "bg_alt", "muted"),
]
for i, (txt, col, tc) in enumerate(rows):
    parts = chip(134, 54 + i * 26, 160, txt, color=col, text_color=tc, h=20)
    for d in parts:
        hide(d); scene.add(d)
    for d in parts:
        scene.at(2.2 + i * 0.4, FadeIn(d, duration=0.4))

foot = hide(ctext("GOOGLE LENS : A 45 BILLION PRODUCT GRAPH", 150, scale=1, color="muted"))
scene.add(foot)
scene.at(4.0, FadeIn(foot, duration=0.6))
