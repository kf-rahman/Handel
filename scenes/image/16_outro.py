"""CLIP 16 — The moral (The "Changed"): closing value + takeaways.

Beat: "once you know the concept, you can't go back." Land the value and leave
three takeaways for building a system like this.
Visual: the chip glows at centre; the closing line lands; three takeaway lines
stagger up.
"""
from handel import Scene, FadeIn, PixelText, Pulse
from scenes.shared import img_kit as k

scene = Scene(name="16_outro", duration=10.0)

chip = k.hide(k.chip(x=142, y=26, scale=5))
line1 = k.hide(k.ctext("ONCE YOU SEE IT", 80, color="accent", scale=2))
line2 = k.hide(k.ctext("YOU CANT GO BACK", 104, color="accent", scale=2))

t1 = k.hide(k.ctext("START SMALL", 138, color="white", scale=1))
t2 = k.hide(k.ctext("MEASURE THE VALUE . NOT THE ACCURACY", 152, color="white", scale=1))
t3 = k.hide(k.ctext("SCALE ONLY WHAT WORKS", 166, color="white", scale=1))

scene.add(chip, line1, line2, t1, t2, t3)

scene.at(0.2, FadeIn(chip, duration=0.6, ease="ease_out"))
scene.at(0.4, Pulse(chip, amplitude=0.35, frequency=0.7, duration=9.4))
scene.at(1.0, FadeIn(line1, duration=0.6))
scene.at(1.6, FadeIn(line2, duration=0.6))
scene.at(2.8, FadeIn(t1, duration=0.5))
scene.at(3.3, FadeIn(t2, duration=0.5))
scene.at(3.8, FadeIn(t3, duration=0.5))
