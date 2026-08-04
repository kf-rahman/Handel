"""[VISUAL] entities and API."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("23_entities_api", duration=8.0)

title = hide(ctext("ENTITIES AND API", 12, scale=2, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

# Left: entities as small stacked boxes
eh = hide(text("ENTITIES", 24, 42, scale=1, color="gold"))
scene.add(eh)
scene.at(0.6, FadeIn(eh, duration=0.4))
entities = ["IMAGE", "EMBEDDING", "LABEL", "USER", "SEARCHQUERY"]
for i, e in enumerate(entities):
    b = hide(Box(x=24, y=56 + i * 22, w=110, h=18, label=e, color="teal", text_color="white"))
    scene.add(b)
    scene.at(1.0 + i * 0.35, FadeIn(b, duration=0.4))

# Right: API endpoints as code-ish rows
ah = hide(text("API", 176, 42, scale=1, color="gold"))
scene.add(ah)
scene.at(0.6, FadeIn(ah, duration=0.4))
endpoints = [
    ("POST /IMAGES", "GIVES IMAGEID", "purple"),
    ("GET /SEARCH Q:TEXT", "IMAGEID, SCORE", "purple"),
    ("POST /SEARCH IMG+BOX", "IMAGEID, SCORE", "purple"),
]
for i, (ep, ret, col) in enumerate(endpoints):
    y = 58 + i * 30
    b = hide(Box(x=170, y=y, w=134, h=24, label="", color=col))
    scene.add(b)
    et = hide(text(ep, 175, y + 4, scale=1, color="white"))
    rt = hide(text("- " + ret, 175, y + 14, scale=1, color="muted"))
    scene.add(et, rt)
    for d in (b, et, rt):
        scene.at(2.8 + i * 0.5, FadeIn(d, duration=0.4))

foot = hide(ctext("THREE ENDPOINTS : UPLOAD- SEARCH- SEARCH BY IMAGE", 170, scale=1, color="muted"))
scene.add(foot)
scene.at(4.6, FadeIn(foot, duration=0.6))
