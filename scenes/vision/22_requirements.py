"""[VISUAL] requirements list building up (functional + non-functional)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("22_requirements", duration=8.0)

title = hide(ctext("DESIGNING ONE : REQUIREMENTS", 12, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

def bullet(x, y, txt, col="white", tcol="white"):
    dot = hide(Rect(x=x, y=y + 1, w=5, h=5, color=col))
    t = hide(text(txt, x + 10, y, scale=1, color=tcol))
    scene.add(dot, t)
    return (dot, t)

# Left column: functional
fh = hide(text("FUNCTIONAL", 20, 36, scale=1, color="gold"))
scene.add(fh)
scene.at(0.6, FadeIn(fh, duration=0.4))
func = ["UPLOAD + AUTO-INDEX", "SEARCH BY TEXT", "SEARCH BY IMAGE", "CROP + SEARCH INSIDE"]
for i, txt in enumerate(func):
    parts = bullet(20, 56 + i * 20, txt, col="teal", tcol="white")
    for d in parts:
        scene.at(1.2 + i * 0.5, FadeIn(d, duration=0.4))

# divider
div = hide(Line(x1=160, y1=34, x2=160, y2=150, color="muted"))
scene.add(div)
scene.at(0.8, FadeIn(div, duration=0.4))

# Right column: non-functional
nh = hide(text("NON-FUNCTIONAL", 172, 36, scale=1, color="gold"))
scene.add(nh)
scene.at(0.6, FadeIn(nh, duration=0.4))
nonf = ["P99 UNDER 0.5S", "FRESH IN MINUTES", "BILLIONS OF IMAGES", "10K PLUS QUERIES/S", "BOUNDED COST/IMAGE"]
for i, txt in enumerate(nonf):
    parts = bullet(172, 56 + i * 18, txt, col="purple", tcol="white")
    for d in parts:
        scene.at(3.4 + i * 0.4, FadeIn(d, duration=0.4))
