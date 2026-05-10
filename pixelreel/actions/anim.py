"""Animation actions: PlayAnim, SetAnim."""
from __future__ import annotations
from ..timeline import Action


class PlayAnim(Action):
    """Play a named animation clip on a :class:`~pixelreel.characters.base.Character`.

    The action duration defaults to the clip's natural length
    (``n_frames / clip_fps * times``). Pass *duration* to override
    (useful for looping walk cycles whose length must match a MoveTo).

    Args:
        target: A Character instance.
        anim_name: Registered clip name (e.g. ``"wave"``).
        duration: Override duration in seconds.
        times: Number of full playbacks (for non-looping clips).
    """

    def __init__(
        self,
        target,
        anim_name: str,
        duration: float | None = None,
        times: int = 1,
    ):
        clip = target._anims.get(anim_name)
        if duration is None:
            if clip:
                duration = len(clip.frames) / clip.fps * times
            else:
                duration = 0.0
        super().__init__(target=target, duration=float(duration))
        self._anim_name = anim_name
        self._times = times

    def apply(self, t: float) -> None:
        clip = self.target._anims.get(self._anim_name)
        if not clip:
            return
        n = len(clip.frames)
        absolute_t = t * self.duration
        frame_idx = int(absolute_t * clip.fps)
        if clip.loop or self._times > 1:
            frame_idx = frame_idx % n
        else:
            frame_idx = min(frame_idx, n - 1)
        self.target._current_anim = self._anim_name
        self.target._anim_frame = frame_idx


class SetAnim(Action):
    """Instantly switch a character to a named animation (zero-duration action)."""

    def __init__(self, target, anim_name: str):
        super().__init__(target=target, duration=0.0)
        self._anim_name = anim_name

    def apply(self, t: float) -> None:
        self.target._current_anim = self._anim_name
        self.target._anim_frame = 0
