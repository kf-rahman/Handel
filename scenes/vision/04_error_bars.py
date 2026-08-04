"""[VISUAL] Two bars: 26.2 and 15.3 (ImageNet 2012 top-5 error)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("04_error_bars", duration=7.0)

title = hide(ctext("IMAGENET 2012 : TOP-5 ERROR", 16, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

base_y = 148
max_h = 96          # pixels for the largest error value
scale_px = max_h / 26.2

# axis baseline
axis = hide(Line(x1=48, y1=base_y, x2=272, y2=base_y, color="muted"))
scene.add(axis)
scene.at(0.5, FadeIn(axis, duration=0.4))

bars = [
    # (value, x, width, color, name, value_color)
    (26.2, 90, 56, "steel", "2ND PLACE", "muted"),
    (15.3, 176, 56, "accent", "ALEXNET", "accent"),
]
for i, (val, x, w, col, name, vcol) in enumerate(bars):
    h = int(val * scale_px)
    bar = make_bar(x, base_y, w, col)
    scene.add(bar)
    scene.at(1.0 + i * 0.9, GrowBar(bar, h, duration=0.9, ease="ease_out"))

    vlabel = hide(text(f"{val}", x + (w - text_width(f'{val}', 2)) // 2, base_y - h - 18,
                       scale=2, color=vcol))
    scene.add(vlabel)
    scene.at(1.9 + i * 0.9, FadeIn(vlabel, duration=0.4))

    nlabel = hide(text(name, x + (w - text_width(name, 1)) // 2, base_y + 8,
                       scale=1, color="white"))
    scene.add(nlabel)
    scene.at(1.2 + i * 0.9, FadeIn(nlabel, duration=0.4))

punch = hide(ctext("NOT AN IMPROVEMENT- A DIFFERENT CATEGORY", 172, scale=1, color="gold"))
scene.add(punch)
scene.at(4.2, FadeIn(punch, duration=0.6))
