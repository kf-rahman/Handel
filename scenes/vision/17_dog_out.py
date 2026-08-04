"""[VISUAL] the photo going in, "dog" coming out."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("17_dog_out", duration=7.0)

title = hide(ctext("THAT IS A CNN", 14, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Photo tile (left) with a simple dog subject
photo = hide(Box(x=24, y=58, w=76, h=64, label="", color="bg_alt"))
scene.add(photo)
scene.at(0.6, FadeIn(photo, duration=0.5))
_d = "gold"
DOG = [
    [None, _d, None, None, None, None, _d, _d, None, None],
    [None, _d, _d, _d, _d, _d, _d, _d, _d, None],
    [_d, _d, _d, _d, _d, _d, _d, _d, _d, _d],
    [None, _d, None, _d, None, None, _d, None, _d, None],
]
dog = hide(Sprite(x=32, y=80, grid=DOG, color_map={"gold": DEFAULT["gold"]}, scale=4))
scene.add(dog)
scene.at(0.9, FadeIn(dog, duration=0.5))
plabel = hide(text("PIXELS IN", 24, 126, scale=1, color="muted"))
scene.add(plabel)
scene.at(1.1, FadeIn(plabel, duration=0.4))

# Arrow -> CNN box
arr1 = hide(Arrow(x1=104, y1=90, x2=128, y2=90, color="muted", head_size=5))
scene.add(arr1)
scene.at(1.6, FadeIn(arr1, duration=0.3))
cnn = hide(Box(x=132, y=66, w=64, h=48, label="CNN", color="purple", text_color="white", text_scale=2))
scene.add(cnn)
scene.at(1.9, FadeIn(cnn, duration=0.5))
scene.at(2.4, Pulse(cnn, amplitude=0.3, frequency=1.5, duration=scene.duration - 2.4))

# Arrow -> DOG
arr2 = hide(Arrow(x1=200, y1=90, x2=224, y2=90, color="muted", head_size=5))
scene.add(arr2)
scene.at(2.6, FadeIn(arr2, duration=0.3))
out = hide(Box(x=228, y=70, w=68, h=40, label="DOG", color="accent", text_color="ink", text_scale=2))
scene.add(out)
scene.at(2.9, FadeIn(out, duration=0.5))
olabel = hide(text("ANSWER OUT", 228, 116, scale=1, color="muted"))
scene.add(olabel)
scene.at(3.1, FadeIn(olabel, duration=0.4))

foot = hide(ctext("PIXELS IN- A CATEGORY OUT", 152, scale=1, color="gold"))
scene.add(foot)
scene.at(4.0, FadeIn(foot, duration=0.6))
