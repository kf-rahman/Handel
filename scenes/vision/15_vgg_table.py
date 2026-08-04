"""[VISUAL] animate the VGG table one row at a time - grid shrinking, depth growing."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("15_vgg_table", duration=8.0)

title = hide(ctext("VGG-16 : SMALLER AND DEEPER", 12, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# (spatial, channels, colour) — block size scales with spatial dims
blocks = [
    (224, 64, "teal_lt"),
    (112, 128, "teal"),
    (56, 256, "teal"),
    (28, 512, "purple"),
    (14, 512, "purple"),
    (7, 512, "purple"),
]
by = 128  # baseline (blocks are bottom-aligned so shrink reads clearly)
sizes = [max(10, round(sp / 224 * 62)) for sp, _, _ in blocks]
gap = 14
total = sum(sizes) + gap * (len(blocks) - 1)
x = (W - total) // 2
for i, (sp, ch, col) in enumerate(blocks):
    s = sizes[i]
    bx = x
    top = by - s
    block = hide(Rect(x=bx, y=top, w=s, h=s, color=col, filled=True))
    scene.add(block)
    # channels above
    cht = f"{ch}"
    ctxt = hide(text(cht, bx + (s - text_width(cht, 1)) // 2, top - 11, scale=1, color="accent"))
    # spatial below
    spt = f"{sp}"
    stxt = hide(text(spt, bx + (s - text_width(spt, 1)) // 2, by + 4, scale=1, color="muted"))
    scene.add(ctxt, stxt)
    for d in (block, ctxt, stxt):
        scene.at(1.0 + i * 0.6, FadeIn(d, duration=0.45))
    x += s + gap

# axis labels
chlbl = hide(text("CHANNELS", 6, 34, scale=1, color="accent"))
splbl = hide(text("SPATIAL", 6, 138, scale=1, color="muted"))
scene.add(chlbl, splbl)
scene.at(0.7, FadeIn(chlbl, duration=0.4))
scene.at(0.7, FadeIn(splbl, duration=0.4))

foot = hide(ctext("EARLY: WHERE. LATE: WHAT.", 158, scale=1, color="gold"))
scene.add(foot)
scene.at(5.2, FadeIn(foot, duration=0.6))
