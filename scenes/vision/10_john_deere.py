"""[VISUAL] John Deere See & Spray."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("10_john_deere", duration=8.0)

title = hide(ctext("JOHN DEERE : SEE AND SPRAY", 14, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Ground
ground = hide(Line(x1=24, y1=118, x2=296, y2=118, color="muted"))
scene.add(ground)
scene.at(0.5, FadeIn(ground, duration=0.4))

# Plants along the row: crop (teal) vs weed (orange). weed positions get sprayed.
plant_xs = list(range(44, 290, 30))
is_weed = [False, True, False, False, True, False, True, False, False]
tops = []
for i, px in enumerate(plant_xs):
    weed = is_weed[i]
    col = "orange" if weed else "teal_lt"
    stem = hide(Line(x1=px, y1=118, x2=px, y2=106, color="teal"))
    top = hide(Circle(x=px, y=102, radius=5, color=col))
    scene.add(stem, top)
    scene.at(0.8 + i * 0.08, FadeIn(stem, duration=0.3))
    scene.at(0.8 + i * 0.08, FadeIn(top, duration=0.3))
    tops.append((px, weed, top))

# Scanner bar sweeps across
scanner = Rect(x=30, y=60, w=3, h=56, color="gold")
scanner._capture_init(x=30.0, y=60.0, alpha=1.0, visible=True)
scene.add(scanner)
scan_lbl = hide(text("36 CAMERAS SCANNING", 30, 50, scale=1, color="gold"))
scene.add(scan_lbl)
scene.at(2.0, FadeIn(scan_lbl, duration=0.4))
scene.at(2.2, MoveTo(scanner, x=290, y=60, duration=3.0, ease="linear"))

# As the scanner passes a weed, a spray droplet appears on it (weeds only)
sweep_start, sweep_dur = 2.2, 3.0
for px, weed, top in tops:
    if not weed:
        continue
    frac = (px - 30) / (290 - 30)
    t_hit = sweep_start + frac * sweep_dur
    drop = hide(Circle(x=px, y=94, radius=3, color="white"))
    scene.add(drop)
    scene.at(t_hit, FadeIn(drop, duration=0.25))

# Stats
stats = ["50-59 PCT LESS", "31M GALLONS", "5M ACRES 2025"]
parts = chip_row(stats, 138, w=100, gap=8, color="bg_alt", text_color="accent")
for i, pr in enumerate(parts):
    for d in pr:
        hide(d); scene.add(d)
    for d in pr:
        scene.at(5.6 + i * 0.4, FadeIn(d, duration=0.4))

foot = hide(ctext("SPRAY ONLY THE WEEDS- IN REAL TIME", 160, scale=1, color="muted"))
scene.add(foot)
scene.at(5.2, FadeIn(foot, duration=0.5))
