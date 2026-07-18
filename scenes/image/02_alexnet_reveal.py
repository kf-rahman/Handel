"""CLIP 02 — The dramatic AlexNet reveal (The Comfort Zone / setup).

Beat: "dramatic introduction of AlexNet."
Visual: the 2012 ImageNet moment. Two error bars rise from the baseline — the
prior best (26.2, tall) and AlexNet (15.3, dramatically shorter). A downward
arrow + "THE BIG DROP" hammers the discontinuity. Then the scale numbers.
"""
from handel import Scene, FadeIn, Rect, PixelText, MoveTo, Flash, Arrow
from scenes.shared import img_kit as k

scene = Scene(name="02_alexnet_reveal", duration=11.0)

year = k.hide(k.ctext("2012", 12, color="accent", scale=2))
imagenet = k.hide(k.ctext("THE IMAGENET MOMENT", 36, color="white", scale=1))

BASE_Y = 150
prior_h = int(26.2 * 3)   # ~78 tall
alex_h = int(15.3 * 3)    # ~45 short

# Bars start as flat slivers at the baseline (y=BASE_Y) then rise up into place.
prior = Rect(x=92, y=BASE_Y, w=46, h=prior_h, color="steel")
k.hide(prior)
prior_lbl = k.hide(PixelText("26.2", x=98, y=BASE_Y - prior_h - 10, color="muted", scale=1))
prior_cap = k.hide(PixelText("OLD WAY", x=92, y=BASE_Y + 5, color="muted", scale=1))

alex = Rect(x=182, y=BASE_Y, w=46, h=alex_h, color="accent")
k.hide(alex)
alex_lbl = k.hide(PixelText("15.3", x=188, y=BASE_Y - alex_h - 10, color="accent", scale=1))
alex_cap = k.hide(PixelText("ALEXNET", x=182, y=BASE_Y + 5, color="accent", scale=1))

# Downward arrow marking the drop between the two bar tops.
drop_arrow = k.hide(Arrow(x1=160, y1=BASE_Y - prior_h + 4, x2=160, y2=BASE_Y - alex_h - 2,
                          color="orange", head_size=6))
drop_txt = k.hide(PixelText("THE BIG DROP", x=178, y=58, color="orange", scale=1))

scale_note = k.hide(k.ctext("1.2 MILLION IMAGES . 1000 CLASSES", 168, color="muted", scale=1))

scene.add(year, imagenet, prior, prior_lbl, prior_cap,
          alex, alex_lbl, alex_cap, drop_arrow, drop_txt, scale_note)

scene.at(0.2, FadeIn(year, duration=0.6))
scene.at(0.9, FadeIn(imagenet, duration=0.6))

# Prior bar rises
scene.at(1.8, FadeIn(prior, duration=0.4))
scene.at(1.8, MoveTo(prior, x=92, y=BASE_Y - prior_h, duration=0.9, ease="ease_out"))
scene.at(2.6, FadeIn(prior_lbl, duration=0.4))
scene.at(2.6, FadeIn(prior_cap, duration=0.4))

# AlexNet bar rises — shorter, the reveal
scene.at(3.6, FadeIn(alex, duration=0.4))
scene.at(3.6, MoveTo(alex, x=182, y=BASE_Y - alex_h, duration=0.9, ease="ease_out_back"))
scene.at(4.4, FadeIn(alex_lbl, duration=0.4))
scene.at(4.4, FadeIn(alex_cap, duration=0.4))

# Emphasise the drop
scene.at(5.2, FadeIn(drop_arrow, duration=0.4))
scene.at(5.4, FadeIn(drop_txt, duration=0.4))

scene.at(6.8, FadeIn(scale_note, duration=0.8))
