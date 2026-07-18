"""CLIP 09 — The revelation (The "Aha!" / The "Find").

Beat: state the concept clearly and simply. The old way had humans writing the
rules; the breakthrough is that the model learns the features itself.
Visual: the old "HUMANS WRITE RULES" box gets crossed out; below, a glowing
"THE MODEL LEARNS THEM" box lights up with a check and a pulsing chip.
"""
from handel import Scene, FadeIn, Box, PixelText, Pulse
from scenes.shared import img_kit as k

scene = Scene(name="09_aha_moment", duration=9.0)

title = k.hide(k.ctext("THE AHA MOMENT", 10, color="accent", scale=2))

old = k.hide(Box(x=54, y=54, w=212, h=26, label="HUMANS WRITE THE RULES", color="steel", text_scale=1))
oldx = k.hide(k.cross(x=150, y=52, scale=5))

chip = k.hide(k.chip(x=142, y=88, scale=4))

new = k.hide(Box(x=54, y=120, w=212, h=28, label="THE MODEL LEARNS THEM", color="gold", text_color="ink", text_scale=1))
newchk = k.hide(k.check(x=270, y=124, scale=4))

cap = k.hide(k.ctext("NO HAND-WRITTEN RULES . IT FIGURES THEM OUT", 160, color="muted", scale=1))

scene.add(title, old, oldx, chip, new, newchk, cap)

scene.at(0.2, FadeIn(title, duration=0.6))
scene.at(1.0, FadeIn(old, duration=0.5))
scene.at(1.8, FadeIn(oldx, duration=0.4))   # old way crossed out
scene.at(2.6, FadeIn(chip, duration=0.4))
scene.at(2.8, Pulse(chip, amplitude=0.4, frequency=1.5, duration=6.0))
scene.at(3.2, FadeIn(new, duration=0.6, ease="ease_out"))
scene.at(3.9, FadeIn(newchk, duration=0.4))
scene.at(4.0, Pulse(new, amplitude=0.3, frequency=1.0, duration=4.5))
scene.at(4.4, FadeIn(cap, duration=0.6))
