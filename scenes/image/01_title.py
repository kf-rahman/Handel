"""CLIP 01 — Title card.

Beat: opening. Establishes the whole video.
Visual: a brain-on-a-chip icon breathes at centre while the title and subtitle
fade up. This is the cold-open logo shot.
"""
from handel import Scene, FadeIn, Pulse, MoveTo
from scenes.shared import img_kit as k

scene = Scene(name="01_title", duration=8.0)

chip = k.hide(k.chip(x=140, y=40, scale=6))
title = k.hide(k.ctext("ALEXNET", 96, color="accent", scale=3))
sub = k.hide(k.ctext("TO REAL PRODUCTS", 128, color="white", scale=1))
sub2 = k.hide(k.ctext("HOW A MODEL BECAME A FEATURE", 146, color="muted", scale=1))

scene.add(chip, title, sub, sub2)

scene.at(0.2, FadeIn(chip, duration=0.8, ease="ease_out"))
scene.at(0.4, Pulse(chip, amplitude=0.3, frequency=0.6, duration=7.4))
scene.at(1.0, FadeIn(title, duration=0.8, ease="ease_out"))
scene.at(1.8, FadeIn(sub, duration=0.6))
scene.at(2.3, FadeIn(sub2, duration=0.6))
