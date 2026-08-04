"""[VISUAL] segment - where, not what. Draw the boundary around the object."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("19_segment", duration=7.0)

title = hide(ctext("SEGMENT : WHERE, NOT WHAT", 14, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Scene photo
photo = hide(Box(x=90, y=36, w=140, h=100, label="", color="bg_alt"))
scene.add(photo)
scene.at(0.5, FadeIn(photo, duration=0.5))
grnd = hide(Rect(x=94, y=112, w=132, h=20, color="teal"))
scene.add(grnd)
scene.at(0.7, FadeIn(grnd, duration=0.4))
# subject
subj = hide(person(150, 74, scale=4, skin="gold", shirt="orange"))
scene.add(subj)
scene.at(0.9, FadeIn(subj, duration=0.5))

# Bounding box drawn around the subject (wipe in on grow)
bb = make_wipe(146, 68, 60, 0, "gold", filled=False)
# for an outline we animate w; keep h fixed via init
bb.h = 60
bb._capture_init(x=146.0, y=68.0, alpha=1.0, visible=True, w=0, h=60)
scene.add(bb)
scene.at(2.0, Reveal(bb, 60, duration=0.7, ease="ease_out"))
bblabel = hide(text("OBJECT", 148, 58, scale=1, color="gold"))
scene.add(bblabel)
scene.at(2.7, FadeIn(bblabel, duration=0.4))

foot = hide(ctext("A BOX- OR PIXEL BY PIXEL", 152, scale=1, color="muted"))
scene.add(foot)
scene.at(3.4, FadeIn(foot, duration=0.6))
