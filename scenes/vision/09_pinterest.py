"""[VISUAL] Pinterest visual search."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("09_pinterest", duration=8.0)

title = hide(ctext("PINTEREST : VISUAL SEARCH", 14, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Left: a Pin with a crop box over part of it
pin = hide(Box(x=32, y=42, w=84, h=84, label="", color="purple"))
scene.add(pin)
scene.at(0.6, FadeIn(pin, duration=0.5))
plabel = hide(text("A PIN", 32 + (84 - text_width("A PIN", 1)) // 2, 46, scale=1, color="white"))
scene.add(plabel)
scene.at(0.8, FadeIn(plabel, duration=0.4))
crop = hide(Rect(x=52, y=70, w=44, h=44, color="gold", filled=False))
scene.add(crop)
scene.at(1.4, FadeIn(crop, duration=0.4))
croptag = hide(text("CROP", 54, 62, scale=1, color="gold"))
scene.add(croptag)
scene.at(1.6, FadeIn(croptag, duration=0.4))

# Arrow to a grid of similar pins
arr = hide(Arrow(x1=120, y1=84, x2=150, y2=84, color="muted", head_size=5))
scene.add(arr)
scene.at(2.2, FadeIn(arr, duration=0.3))
simlabel = hide(text("VISUALLY SIMILAR", 156, 40, scale=1, color="gold"))
scene.add(simlabel)
scene.at(2.4, FadeIn(simlabel, duration=0.4))
colors = ["teal", "teal_lt", "orange", "steel", "purple", "gold"]
gx, gy, gw, gh, ggap = 156, 52, 40, 34, 6
for i in range(6):
    r, c = divmod(i, 3)
    x = gx + c * (gw + ggap)
    y = gy + r * (gh + ggap)
    tile = hide(Box(x=x, y=y, w=gw, h=gh, label="", color=colors[i]))
    scene.add(tile)
    scene.at(2.8 + i * 0.2, FadeIn(tile, duration=0.3))

# Stats
stats = ["631M MAU", "80B SEARCHES/MO", "4.2B USD FY2025"]
parts = chip_row(stats, 132, w=100, gap=8, color="bg_alt", text_color="accent")
for i, pr in enumerate(parts):
    for d in pr:
        hide(d); scene.add(d)
    for d in pr:
        scene.at(4.6 + i * 0.4, FadeIn(d, duration=0.4))

foot = hide(ctext("FOR PINTEREST- THIS IS THE PRODUCT", 158, scale=1, color="muted"))
scene.add(foot)
scene.at(6.0, FadeIn(foot, duration=0.5))
