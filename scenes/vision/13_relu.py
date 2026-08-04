"""[VISUAL] ReLU - negative values flipping to zero."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("13_relu", duration=7.0)

title = hide(ctext("RELU", 16, scale=3, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))
sub = hide(ctext("ANYTHING NEGATIVE BECOMES ZERO", 48, scale=1, color="muted"))
scene.add(sub)
scene.at(0.6, FadeIn(sub, duration=0.5))

values = [-3, 2, -1, 5, -4, 6]
cw, ch, gap = 40, 50, 6
total = cw * len(values) + gap * (len(values) - 1)
x0 = (W - total) // 2
cy = 74
flip_t = 3.0
for i, v in enumerate(values):
    x = x0 + i * (cw + gap)
    neg = v < 0
    col = "orange" if neg else "teal"
    box = hide(Box(x=x, y=cy, w=cw, h=ch, label="", color=col))
    vs = str(v)
    val = hide(text(vs, x + (cw - text_width(vs, 2)) // 2, cy + ch // 2 - 7, scale=2, color="white"))
    scene.add(box, val)
    scene.at(1.2 + i * 0.12, FadeIn(box, duration=0.4))
    scene.at(1.2 + i * 0.12, FadeIn(val, duration=0.4))
    if neg:
        # overlay: dim box + "0" that appear as the value flips
        dim = hide(Box(x=x, y=cy, w=cw, h=ch, label="", color="bg_alt"))
        zero = hide(text("0", x + (cw - text_width("0", 2)) // 2, cy + ch // 2 - 7, scale=2, color="muted"))
        scene.add(dim, zero)
        scene.at(flip_t + i * 0.05, FadeOut(box, duration=0.4))
        scene.at(flip_t + i * 0.05, FadeOut(val, duration=0.4))
        scene.at(flip_t + 0.2 + i * 0.05, FadeIn(dim, duration=0.4))
        scene.at(flip_t + 0.2 + i * 0.05, FadeIn(zero, duration=0.4))

foot = hide(ctext("STOPS THE STACK COLLAPSING TO ONE LINE", 150, scale=1, color="gold"))
scene.add(foot)
scene.at(4.6, FadeIn(foot, duration=0.6))
