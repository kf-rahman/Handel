"""[VISUAL] Microsoft Seeing AI (active, on-device)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _kit import *

scene = base_scene("07_seeing_ai", duration=8.0)

title = hide(ctext("MICROSOFT : SEEING AI", 14, scale=1, color="accent"))
scene.add(title)
scene.at(0.2, FadeIn(title, duration=0.5))

sub = hide(ctext("POINT THE CAMERA - IT TELLS YOU", 30, scale=1, color="muted"))
scene.add(sub)
scene.at(0.6, FadeIn(sub, duration=0.5))

# Phone (left)
phone = hide(Box(x=36, y=52, w=54, h=90, label="", color="bg_alt"))
scene.add(phone)
lens = hide(Circle(x=63, y=97, radius=12, color="teal_lt"))
scene.add(lens)
scene.at(0.9, FadeIn(phone, duration=0.4))
scene.at(1.1, FadeIn(lens, duration=0.4))
badge_parts = chip(34, 126, 58, "ON DEVICE", color="purple", text_color="white", h=14)
for d in badge_parts:
    hide(d); scene.add(d)
for d in badge_parts:
    scene.at(1.4, FadeIn(d, duration=0.4))

# Targets it identifies (right), each with an arrow from the lens
targets = ["A DOCUMENT", "BUS STOP - ROUTE 12", "A 20 DOLLAR NOTE"]
for i, label in enumerate(targets):
    y = 58 + i * 30
    a = hide(Arrow(x1=92, y1=97, x2=150, y2=y + 7, color="gold", head_size=5))
    scene.add(a)
    parts = chip(154, y, 140, label, color="teal", text_color="white", h=20)
    for d in parts:
        hide(d); scene.add(d)
    scene.at(1.8 + i * 0.7, FadeIn(a, duration=0.3))
    for d in parts:
        scene.at(2.0 + i * 0.7, FadeIn(d, duration=0.4))

stats = ["100K PLUS DOWNLOADS", "10M PLUS TASKS ASSISTED"]
parts = chip_row(stats, 158, w=140, gap=12, color="bg_alt", text_color="accent")
for i, pr in enumerate(parts):
    for d in pr:
        hide(d); scene.add(d)
    for d in pr:
        scene.at(4.4 + i * 0.4, FadeIn(d, duration=0.4))
