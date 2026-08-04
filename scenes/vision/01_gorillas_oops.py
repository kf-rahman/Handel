"""[VISUAL] the image and a big oops (Jacky Alcine / Google Photos, 2015).

Abstract reconstruction: an auto-album tile with two (non-literal) figures,
the wrong label revealed, then an error alert. No real photo is reproduced.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("01_gorillas_oops", duration=8.0)

top = hide(ctext("GOOGLE PHOTOS - MAY 2015", 14, scale=1, color="muted"))
scene.add(top)
scene.at(0.2, FadeIn(top, duration=0.5))

# Photo tile / frame
frame = hide(Box(x=100, y=34, w=120, h=92, label="", color="bg_alt"))
scene.add(frame)
scene.at(0.5, FadeIn(frame, duration=0.5))

# Two abstract figures inside (neutral colours - not literal)
p1 = hide(person(126, 66, scale=3, skin="muted", shirt="teal_lt", pants="steel"))
p2 = hide(person(160, 66, scale=3, skin="muted", shirt="purple", pants="steel"))
scene.add(p1, p2)
scene.at(1.0, FadeIn(p1, duration=0.5))
scene.at(1.2, FadeIn(p2, duration=0.5))

# Auto-album label bar (centred under the frame)
bar = hide(Box(x=90, y=130, w=140, h=18, label="", color="teal"))
scene.add(bar)
scene.at(2.0, FadeIn(bar, duration=0.4))
albl = hide(text("AUTO-ALBUM:", 98, 136, scale=1, color="white"))
scene.add(albl)
scene.at(2.2, FadeIn(albl, duration=0.4))

# The wrong label
wrong = hide(text("GORILLAS", 170, 136, scale=1, color="orange"))
scene.add(wrong)
scene.at(3.0, FadeIn(wrong, duration=0.5))

# Alert: red ring flash + error caption
ring = hide(Rect(x=98, y=32, w=124, h=96, color="orange", filled=False))
scene.add(ring)
scene.at(3.6, Flash(ring, duration=0.6))
scene.at(4.4, Flash(ring, duration=0.6))

err = hide(ctext("MISLABELLED. A CATASTROPHIC ERROR.", 160, scale=1, color="orange"))
scene.add(err)
scene.at(4.0, FadeIn(err, duration=0.6))
