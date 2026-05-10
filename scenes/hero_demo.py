"""Session 4 verification scene: Hero sprite + wave + walk + pixel text."""
from pixelreel import Scene
from pixelreel.primitives.text import PixelText
from scenes.shared.characters import Hero

scene = Scene(name="hero_demo", duration=5.0)

hero = Hero(x=20, y=110, scale=3)

title  = PixelText("PIXELREEL", x=60,  y=20,  color="accent", scale=2)
label  = PixelText("WAVE",      x=20,  y=90,  color="muted",  scale=1)
label2 = PixelText("WALK TO",   x=190, y=90,  color="muted",  scale=1)

scene.add(title, label, label2, hero)

# t=0.0 → 1.5s: wave twice
scene.at(0.0, hero.wave(times=2))
# t=2.0 → 4.0s: walk to the right
scene.at(2.0, hero.walk_to(x=220, y=110, duration=2.0))
