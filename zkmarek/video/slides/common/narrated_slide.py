"""Slides timed from their narration text, so they render before the voice is recorded."""
import re
from dataclasses import dataclass
from os import path
from typing import Dict, Optional, Tuple

from manim import FadeOut, Group

from zkmarek.video.slides.common.slide_base import SlideBase, get_sound_length

WORDS_PER_MINUTE = 150
PAUSE_AFTER_LINE = 0.3


@dataclass(frozen=True)
class Line:
    """One recorded clip. `sources` are the URLs that back any factual claim in `text`."""

    text: str
    sources: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Narration:
    sound_directory: str
    lines: Dict[str, Line]

    def recording(self, line_id: str) -> Optional[str]:
        """Path of the recorded clip, or None while it has not been recorded."""
        for extension in ("mp3", "wav", "m4a"):
            file_path = path.join(self.sound_directory, f"{line_id}.{extension}")
            if path.isfile(file_path):
                return file_path
        return None

    def duration(self, line_id: str) -> float:
        recording = self.recording(line_id)
        if recording is not None:
            return get_sound_length(recording)
        return estimate_duration(self.lines[line_id].text)


def estimate_duration(text: str) -> float:
    pauses = len(re.findall(r"[.?!:](\s|$)", text)) * 0.25
    return len(text.split()) / WORDS_PER_MINUTE * 60 + pauses


class NarratedSlide(SlideBase):
    """`say` starts a line, `cue` waits until the narrator reaches a phrase of that line."""

    narration: Narration

    def __init__(self, title: str) -> None:
        super().__init__(title)
        self.line_id: Optional[str] = None
        self.line_start = 0.0

    def say(self, scene, line_id: str) -> None:
        line = self.narration.lines[line_id]
        self.finish_line(scene)
        scene.next_section(f"{self.title}: {line_id}")
        self.line_id = line_id
        self.line_start = scene.renderer.time
        recording = self.narration.recording(line_id)
        if recording is not None:
            scene.add_sound(recording)
        scene.add_subcaption(line.text, duration=self.narration.duration(line_id))

    def cue(self, scene, phrase: str) -> None:
        if self.line_id is None:
            raise ValueError(f"cue({phrase!r}) needs a line started with say()")
        text = self.narration.lines[self.line_id].text
        position = text.find(phrase)
        if position < 0:
            raise ValueError(f"{phrase!r} is not in narration line {self.line_id!r}")
        offset = self.narration.duration(self.line_id) * position / len(text)
        self._wait_until(scene, self.line_start + offset)

    def finish_line(self, scene) -> None:
        if self.line_id is not None:
            end = self.line_start + self.narration.duration(self.line_id) + PAUSE_AFTER_LINE
            self._wait_until(scene, end)
            self.line_id = None

    def animate_out(self, scene) -> None:
        self.finish_line(scene)
        if scene.mobjects:
            scene.play(FadeOut(Group(*scene.mobjects)), run_time=0.6)

    @staticmethod
    def _wait_until(scene, time: float) -> None:
        remaining = time - scene.renderer.time
        if remaining > 1 / scene.camera.frame_rate:
            scene.wait(remaining)
