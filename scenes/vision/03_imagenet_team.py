"""[VISUAL] the three of them walking in (Krizhevsky, Sutskever, Hinton, 2012)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("03_imagenet_team", duration=8.0)

title = hide(ctext("2012", 20, scale=4, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.6))

sub = hide(ctext("A CONVOLUTIONAL NET ENTERS ILSVRC", 62, scale=1, color="white"))
scene.add(sub)
scene.at(0.8, FadeIn(sub, duration=0.6))

# Three figures walk in from off-screen left to their spots.
spots = [
    (86, "teal", "KRIZHEVSKY"),
    (146, "purple", "SUTSKEVER"),
    (206, "orange", "HINTON"),
]
py = 92
for i, (x, shirt, name) in enumerate(spots):
    p = person(-40, py, scale=3, skin="gold", shirt=shirt, pants="steel")
    scene.add(p)
    scene.at(1.2 + i * 0.5,
             MoveTo(p, x=x, y=py, duration=1.6, ease="ease_out"))

    nx = x + (18 - text_width(name, 1)) // 2  # person is 6*3=18 wide
    nlabel = hide(text(name, nx, py + 30, scale=1, color="muted"))
    scene.add(nlabel)
    scene.at(3.0 + i * 0.3, FadeIn(nlabel, duration=0.5))

foot = hide(ctext("ALEXNET", 152, scale=2, color="gold"))
scene.add(foot)
scene.at(4.2, FadeIn(foot, duration=0.6))
