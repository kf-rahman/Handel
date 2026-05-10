"""Session 2 verification scene: fading-in rectangle that slides across the canvas."""
from pixelreel import Scene, Rect
from pixelreel.actions.fade import FadeIn
from pixelreel.actions.transform import MoveTo
from pixelreel.timeline import Sequence

scene = Scene(name="test", duration=2.0)

rect = Rect(x=20, y=70, w=40, h=40, color="amber")
scene.add(rect)

# Fade in over the first 0.5s, then slide to the right over 1.5s
scene.at(0.0, FadeIn(rect, duration=0.5))
scene.at(0.5, MoveTo(rect, x=260, y=70, duration=1.5, ease="ease_out"))
