import re
import unittest
from pathlib import Path
from types import SimpleNamespace

from zkmarek.video.slides.common.narrated_slide import PAUSE_AFTER_LINE, Line, NarratedSlide, Narration
from zkmarek.video.slides.e8 import narration as e8

SLIDES = Path(e8.__file__).parent


class FakeScene:
    def __init__(self):
        self.renderer = SimpleNamespace(time=0.0)
        self.camera = SimpleNamespace(frame_rate=60)

    def wait(self, duration):
        self.renderer.time += duration

    def next_section(self, name):
        pass

    def add_subcaption(self, text, duration):
        pass


class TestNarratedSlide(unittest.TestCase):
    def setUp(self):
        self.scene = FakeScene()
        self.slide = NarratedSlide("Test")
        self.slide.narration = Narration("no/such/directory", {
            "a": Line("one two three four"), "b": Line("five six"),
        })

    def test_cue_waits_until_phrase(self):
        self.slide.say(self.scene, "a")
        self.slide.cue(self.scene, "three")
        expected = self.slide.narration.duration("a") * len("one two ") / len("one two three four")
        self.assertAlmostEqual(self.scene.renderer.time, expected)

    def test_cue_in_the_past_does_not_wait(self):
        self.slide.say(self.scene, "a")
        self.scene.wait(100)
        self.slide.cue(self.scene, "two")
        self.assertEqual(self.scene.renderer.time, 100)

    def test_next_line_starts_after_the_previous_one(self):
        self.slide.say(self.scene, "a")
        self.slide.say(self.scene, "b")
        self.assertAlmostEqual(self.slide.line_start, self.slide.narration.duration("a") + PAUSE_AFTER_LINE)

    def test_unknown_phrase(self):
        self.slide.say(self.scene, "a")
        with self.assertRaises(ValueError):
            self.slide.cue(self.scene, "seven")


class TestEpisode8Narration(unittest.TestCase):
    def test_every_line_is_used_by_a_slide(self):
        code = "\n".join(path.read_text() for path in SLIDES.glob("*.py") if path.name != "narration.py")
        used = set(re.findall(r'"([a-z]+-\d+)"', code))
        self.assertEqual(used, set(e8.LINES))

    def test_sources_are_links(self):
        for line_id, line in e8.LINES.items():
            for source in line.sources:
                self.assertTrue(source.startswith("https://"), line_id)
