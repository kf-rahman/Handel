"""[VISUAL] Meta Automatic Alt Text."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("06_meta_alt_text", duration=8.0)

title = hide(ctext("META : AUTOMATIC ALT TEXT", 14, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Photo tile (left)
photo = hide(Box(x=32, y=40, w=90, h=70, label="", color="bg_alt"))
scene.add(photo)
scene.at(0.6, FadeIn(photo, duration=0.5))
p1 = hide(person(52, 66, scale=3, skin="gold", shirt="teal_lt"))
p2 = hide(person(84, 66, scale=3, skin="gold", shirt="orange"))
scene.add(p1, p2)
scene.at(0.9, FadeIn(p1, duration=0.4))
scene.at(1.1, FadeIn(p2, duration=0.4))

# Arrow -> screen reader caption (right)
arr = hide(Arrow(x1=126, y1=75, x2=150, y2=75, color="muted", head_size=5))
scene.add(arr)
scene.at(1.6, FadeIn(arr, duration=0.3))

cap = hide(Box(x=154, y=48, w=134, h=54, label="", color="teal"))
scene.add(cap)
scene.at(1.8, FadeIn(cap, duration=0.4))
srlabel = hide(text("SCREEN READER SAYS:", 160, 54, scale=1, color="gold"))
scene.add(srlabel)
scene.at(2.0, FadeIn(srlabel, duration=0.4))
for i, line in enumerate(["MAY CONTAIN 2 PEOPLE,", "SMILING, OUTDOORS"]):
    t = hide(text(line, 160, 68 + i * 12, scale=1, color="white"))
    scene.add(t)
    scene.at(2.4 + i * 0.5, FadeIn(t, duration=0.4))

# Stats row
stats = ["SUB 100 TAGS", "0.8 PRECISION", "1200 TAGS 2021"]
parts = chip_row(stats, 132, w=100, gap=8, color="bg_alt", text_color="accent")
for i, pr in enumerate(parts):
    for d in pr:
        hide(d)
        scene.add(d)
    for d in pr:
        scene.at(3.6 + i * 0.4, FadeIn(d, duration=0.4))

foot = hide(ctext("DESCRIBE LESS- BE RIGHT", 158, scale=1, color="muted"))
scene.add(foot)
scene.at(5.0, FadeIn(foot, duration=0.5))
