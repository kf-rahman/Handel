"""CLIP 12 — Pick your battles (The "Take" cont.).

Beat: when you need this technology and when you don't — the PM roadmap call.
Visual: two columns. GO DEEP WHEN... (green checks) vs KEEP IT SIMPLE WHEN...
(red crosses). A clean decision frame.
"""
from handel import Scene, FadeIn, PixelText, Line, Box
from scenes.shared import img_kit as k

scene = Scene(name="12_when_to_use", duration=11.0)

title = k.hide(k.ctext("WHEN TO REACH FOR IT", 10, color="white", scale=1))

divider = k.hide(Line(x1=160, y1=40, x2=160, y2=168, color="#2a3550"))

h_go = k.hide(PixelText("GO DEEP WHEN", x=24, y=38, color="#5fb37a", scale=1))
h_no = k.hide(PixelText("KEEP IT SIMPLE WHEN", x=172, y=38, color="#e05a4a", scale=1))

go_items = ["HIGH VOLUME", "MESSY REAL PHOTOS", "CORE TO PRODUCT", "TEXT CANT DESCRIBE IT"]
no_items = ["ONLY A FEW IMAGES", "SIMPLE RULES WORK", "NICE TO HAVE", "CLEAN FIXED CATALOG"]

go_rows, no_rows = [], []
y0 = 62
for i, txt in enumerate(go_items):
    y = y0 + i * 24
    chk = k.hide(k.check(x=22, y=y - 2, scale=2))
    lbl = k.hide(PixelText(txt, x=40, y=y, color="white", scale=1))
    go_rows.append((chk, lbl))
for i, txt in enumerate(no_items):
    y = y0 + i * 24
    crs = k.hide(k.cross(x=172, y=y - 1, scale=2))
    lbl = k.hide(PixelText(txt, x=190, y=y, color="muted", scale=1))
    no_rows.append((crs, lbl))

cap = k.hide(k.ctext("THE BEST MODEL IS THE ONE YOU NEEDED", 172, color="muted", scale=1))

flat = [d for row in go_rows + no_rows for d in row]
scene.add(title, divider, h_go, h_no, *flat, cap)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.7, FadeIn(divider, duration=0.4))
scene.at(0.9, FadeIn(h_go, duration=0.4))
scene.at(0.9, FadeIn(h_no, duration=0.4))

for i, (icon, lbl) in enumerate(go_rows):
    t = 1.6 + i * 0.5
    scene.at(t, FadeIn(icon, duration=0.3, ease="ease_out"))
    scene.at(t + 0.1, FadeIn(lbl, duration=0.3))
for i, (icon, lbl) in enumerate(no_rows):
    t = 1.9 + i * 0.5
    scene.at(t, FadeIn(icon, duration=0.3, ease="ease_out"))
    scene.at(t + 0.1, FadeIn(lbl, duration=0.3))

scene.at(4.6, FadeIn(cap, duration=0.6))
