"""Shared character definitions for scenes."""
from __future__ import annotations
from pixelreel.characters.base import Character
from assets._example_hero import IDLE, WALK_FRAMES, WAVE_FRAMES, COLOR_MAP


class Hero(Character):
    """Example pixel-art hero with wave and walk animations.

    Usage in a scene file::

        from scenes.shared.characters import Hero
        hero = Hero(x=20, y=100, scale=3)
        scene.add(hero)
        scene.at(0.5, hero.wave(times=2))
        scene.at(3.0, hero.walk_to(x=200, y=100, duration=1.0))
    """

    def __init__(self, x: float = 0, y: float = 0, scale: int = 3):
        super().__init__(x=x, y=y, sprite=IDLE, color_map=COLOR_MAP, scale=scale)
        self.add_anim("wave", WAVE_FRAMES, fps=6, loop=False)
        self.add_anim("walk", WALK_FRAMES, fps=8, loop=True)
