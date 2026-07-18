"""CLIP 05 — Why we suddenly need this (The Inciting Incident / "The Need").

Beat: "robotics, EV, Face ID, photo search" — the world filled with problems
that only image understanding can solve.
Visual: a central 'seeing' chip with four use-case icons popping in around it,
each labelled. The screen fills up = the pressure of the need.
"""
from handel import Scene, FadeIn, PixelText, Pulse, MoveTo
from scenes.shared import img_kit as k

scene = Scene(name="05_need_usecases", duration=10.0)

title = k.hide(k.ctext("SUDDENLY . EVERYTHING NEEDS TO SEE", 10, color="white", scale=1))

hub = k.hide(k.chip(x=140, y=74, scale=5))
hublbl = k.hide(k.ctext("MACHINES THAT SEE", 120, color="accent", scale=1))

# Four use-cases in the corners
bot = k.hide(k.robot(x=40, y=40, scale=5))
botlbl = k.hide(PixelText("ROBOTICS", x=24, y=78, color="muted", scale=1))

carr = k.hide(k.car(x=232, y=44, scale=5))
carlbl = k.hide(PixelText("SELF-DRIVING", x=224, y=80, color="muted", scale=1))

fon = k.hide(k.phone(x=52, y=128, scale=5))
fonlbl = k.hide(PixelText("FACE ID", x=30, y=160, color="muted", scale=1))

mag = k.hide(k.magnifier(x=238, y=126, scale=5))
maglbl = k.hide(PixelText("PHOTO SEARCH", x=224, y=160, color="muted", scale=1))

scene.add(title, hub, hublbl, bot, botlbl, carr, carlbl, fon, fonlbl, mag, maglbl)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.8, FadeIn(hub, duration=0.5, ease="ease_out"))
scene.at(0.9, Pulse(hub, amplitude=0.3, frequency=0.8, duration=8.8))
scene.at(1.2, FadeIn(hublbl, duration=0.4))

pairs = [(bot, botlbl, 2.0), (carr, carlbl, 2.7),
         (fon, fonlbl, 3.4), (mag, maglbl, 4.1)]
for icon, lbl, t in pairs:
    scene.at(t, FadeIn(icon, duration=0.4, ease="ease_out"))
    scene.at(t + 0.2, FadeIn(lbl, duration=0.4))
