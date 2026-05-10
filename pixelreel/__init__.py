"""pixelreel — pixel art animation library."""
from .scene import Scene
from .palette import Palette, DEFAULT
from .canvas import PixelBuffer, hex_to_rgba
from .primitives.shape import Drawable, Rect, Circle, Line
from .timeline import Action, Sequence, Parallel, Wait
from .actions.transform import MoveTo, MoveBy
from .actions.fade import FadeIn, FadeOut
from .actions.anim import PlayAnim, SetAnim
from .primitives.text import PixelText
from .primitives.sprite import Sprite
from .primitives.arrow import Arrow, DashedArrow
from .primitives.diagram import Box, Connector, FlowDiagram
from .characters.base import Character
from .actions.effects import Pulse, Shake, Flash

__all__ = [
    "Scene",
    "Palette",
    "DEFAULT",
    "PixelBuffer",
    "hex_to_rgba",
    "Drawable",
    "Rect",
    "Circle",
    "Line",
    "Action",
    "Sequence",
    "Parallel",
    "Wait",
    "MoveTo",
    "MoveBy",
    "FadeIn",
    "FadeOut",
    "PlayAnim",
    "SetAnim",
    "PixelText",
    "Sprite",
    "Character",
    "Arrow",
    "DashedArrow",
    "Box",
    "Connector",
    "FlowDiagram",
    "Pulse",
    "Shake",
    "Flash",
]
