"""Palette: named colour lookup with an optional size warning."""
from __future__ import annotations
import logging

logger = logging.getLogger(__name__)

_WARN_LIMIT = 16


class Palette:
    """Maps colour names to hex strings. Warns when the palette exceeds 16 entries."""

    def __init__(self, colors: dict[str, str]):
        self._colors: dict[str, str] = dict(colors)
        if len(self._colors) > _WARN_LIMIT:
            logger.warning("Palette has %d colors (> %d)", len(self._colors), _WARN_LIMIT)

    def __getitem__(self, name: str) -> str:
        try:
            return self._colors[name]
        except KeyError:
            raise KeyError(f"Color '{name}' not in palette. Available: {list(self._colors)}")

    def __contains__(self, name: str) -> bool:
        return name in self._colors

    def add(self, name: str, hex_color: str) -> None:
        """Add or update a colour entry."""
        self._colors[name] = hex_color
        if len(self._colors) > _WARN_LIMIT:
            logger.warning("Palette now has %d colors (> %d)", len(self._colors), _WARN_LIMIT)


DEFAULT = Palette({
    "bg":      "#0d0f1a",
    "bg_alt":  "#1a1f2e",
    "ink":     "#0d0f1a",
    "amber":   "#f4a261",
    "gold":    "#e9c46a",
    "orange":  "#e76f51",
    "teal":    "#264653",
    "teal_lt": "#3a6470",
    "purple":  "#3d2d52",
    "steel":   "#4a5568",
    "accent":  "#ffd166",
    "white":   "#f4f1de",
    "muted":   "#7a8089",
})
