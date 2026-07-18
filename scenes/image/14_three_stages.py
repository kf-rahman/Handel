"""CLIP 14 — The new status quo, part 1 (The "Changed"): the 3-stage roadmap.

Beat: what it takes to set up a system like this in three stages, and what to
expect in each. V0 -> V1 -> V3.
Visual: three stage columns light up left to right, each a header box plus two
expectation lines, connected by arrows.
"""
from handel import Scene, FadeIn, Box, PixelText, Arrow
from scenes.shared import img_kit as k

scene = Scene(name="14_three_stages", duration=12.0)

title = k.hide(k.ctext("SHIPPING IT . THREE STAGES", 10, color="white", scale=1))

cols = [
    ("V0", "OFF THE SHELF", ["USE AN API", "FAST . ROUGH"], "teal", 14),
    ("V1", "FINE-TUNE", ["ON YOUR DATA", "BETTER . PRICEY"], "purple", 116),
    ("V3", "SCALE + WATCH", ["MONITOR DRIFT", "A REAL MOAT"], "gold", 218),
]

groups = []
arrows = []
for i, (tag, head, bullets, color, x) in enumerate(cols):
    tint = "ink" if color == "gold" else "white"
    hdr = k.hide(Box(x=x, y=44, w=88, h=26, label=tag, color=color, text_color=tint, text_scale=2))
    sub = k.hide(PixelText(head, x=x + 4, y=78, color=color if color != "gold" else "accent", scale=1))
    b1 = k.hide(PixelText(bullets[0], x=x + 4, y=98, color="white", scale=1))
    b2 = k.hide(PixelText(bullets[1], x=x + 4, y=114, color="muted", scale=1))
    groups.append((hdr, sub, b1, b2))
    if i < 2:
        nx = cols[i + 1][4]
        arrows.append(k.hide(Arrow(x1=x + 90, y1=57, x2=nx - 2, y2=57, color="white", head_size=5)))

cap = k.hide(k.ctext("CRAWL . WALK . RUN", 150, color="muted", scale=1))
cap2 = k.hide(k.ctext("START SMALL . EARN THE NEXT STAGE", 166, color="muted", scale=1))

flat = [d for g in groups for d in g]
scene.add(title, *flat, *arrows, cap, cap2)

scene.at(0.2, FadeIn(title, duration=0.5))
for i, (hdr, sub, b1, b2) in enumerate(groups):
    t = 0.9 + i * 1.8
    scene.at(t, FadeIn(hdr, duration=0.5, ease="ease_out"))
    scene.at(t + 0.4, FadeIn(sub, duration=0.4))
    scene.at(t + 0.7, FadeIn(b1, duration=0.4))
    scene.at(t + 1.0, FadeIn(b2, duration=0.4))
    if i < len(arrows):
        scene.at(t + 1.4, FadeIn(arrows[i], duration=0.3))

scene.at(6.6, FadeIn(cap, duration=0.6))
scene.at(7.2, FadeIn(cap2, duration=0.6))
