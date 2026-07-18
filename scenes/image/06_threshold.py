"""CLIP 06 — Crossing the threshold (The "Go").

Beat: bridge the tech and the business value. To make this matter we have to
cross from raw pixels to real dollars.
Visual: two islands — PIXELS on the left, BUSINESS VALUE on the right — with a
bridge building across the gap in three planks: PIXELS -> MEANING -> VALUE.
"""
from handel import Scene, FadeIn, Box, PixelText, Rect, Arrow, Pulse
from scenes.shared import img_kit as k

scene = Scene(name="06_threshold", duration=10.0)

title = k.hide(k.ctext("FROM PIXELS TO BUSINESS VALUE", 10, color="white", scale=1))

# Left island (tech) and right island (value)
left = k.hide(Box(x=14, y=78, w=74, h=34, label="PIXELS", color="teal", text_scale=1))
right = k.hide(Box(x=232, y=78, w=74, h=34, label="VALUE", color="amber", text_color="ink", text_scale=1))
leftcap = k.hide(PixelText("THE TECH", x=24, y=120, color="muted", scale=1))
rightcap = k.hide(PixelText("THE BUSINESS", x=234, y=120, color="muted", scale=1))

# Bridge planks across the gap (x 88 -> 232)
plank1 = k.hide(Box(x=96, y=86, w=44, h=18, label="SEE", color="teal_lt", text_scale=1))
plank2 = k.hide(Box(x=140, y=86, w=44, h=18, label="MEAN", color="purple", text_scale=1))
plank3 = k.hide(Box(x=184, y=86, w=44, h=18, label="ACT", color="gold", text_color="ink", text_scale=1))

cap = k.hide(k.ctext("RECOGNITION IS ONLY WORTH THE OUTCOME", 150, color="muted", scale=1))

scene.add(title, left, right, leftcap, rightcap, plank1, plank2, plank3, cap)

scene.at(0.2, FadeIn(title, duration=0.5))
scene.at(0.8, FadeIn(left, duration=0.5))
scene.at(1.0, FadeIn(leftcap, duration=0.4))
scene.at(1.5, FadeIn(right, duration=0.5))
scene.at(1.7, FadeIn(rightcap, duration=0.4))

# Planks drop in one by one, building the bridge
scene.at(2.6, FadeIn(plank1, duration=0.4, ease="ease_out"))
scene.at(3.2, FadeIn(plank2, duration=0.4, ease="ease_out"))
scene.at(3.8, FadeIn(plank3, duration=0.4, ease="ease_out"))
scene.at(4.6, Pulse(right, amplitude=0.35, frequency=1.2, duration=4.0))
scene.at(4.8, FadeIn(cap, duration=0.6))
