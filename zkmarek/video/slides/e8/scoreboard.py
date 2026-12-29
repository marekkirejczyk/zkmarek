"""Ratings copied from howbadisit. Refresh them together with narration.py."""
from manim import DOWN, LEFT, RIGHT, UP, FadeIn, Indicate, LaggedStart, VGroup, Write

from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, label, light

RATINGS_AS_OF = "2026-12-28"

# system: [(name, operational, theoretical)]
RATINGS = {
    "TLS": [
        ("Key exchange", GREEN, YELLOW),
        ("Certificates", YELLOW, GREEN),
        ("Encryption", GREEN, GREEN),
        ("Hashing", GREEN, GREEN),
    ],
    "Bitcoin": [
        ("Signatures", YELLOW, GREEN),
        ("Mining", GREEN, GREEN),
        ("Hashing", GREEN, GREEN),
    ],
    "Ethereum": [
        ("Accounts", YELLOW, GREEN),
        ("Validators", YELLOW, YELLOW),
        ("Blobs", YELLOW, YELLOW),
        ("ZK proofs", YELLOW, YELLOW),
        ("Hashing", GREEN, GREEN),
    ],
}


class Scoreboard(Episode8Slide):
    def __init__(self):
        super().__init__("Scoreboard")

    def animate_in(self, scene):
        self.say(scene, "score-1")
        title = self.heading("How bad is it? January 2027")
        columns = VGroup(*[self.column(system, rows) for system, rows in RATINGS.items()])
        columns.arrange(RIGHT, buff=0.9, aligned_edge=UP).next_to(title, DOWN, buff=0.6)
        legend = VGroup(
            label("left: operational    right: theoretical", size=24, color=MUTED),
            VGroup(
                light(GREEN), label("migrated / solid", size=24), light(YELLOW), label("never done / not sure", size=24),
            ).arrange(RIGHT, buff=0.25),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.5)
        scene.play(Write(title))
        scene.play(FadeIn(VGroup(*[column[0] for column in columns])))
        self.cue(scene, "The left light")
        scene.play(FadeIn(legend))
        rows = [row for column in columns for row in column[1:]]
        scene.play(LaggedStart(*[FadeIn(row, shift=0.2 * RIGHT) for row in rows], lag_ratio=0.2), run_time=3)

        self.say(scene, "score-2")
        for column, phrase in zip(columns, ["TLS is", "Bitcoin has", "Ethereum has"]):
            self.cue(scene, phrase)
            scene.play(Indicate(column, scale_factor=1.06, color=None))

        self.say(scene, "score-3")
        self.cue(scene, "There is no red")
        no_red = label("no red", size=44, color=GREEN).move_to(legend[0])
        scene.play(FadeIn(no_red, scale=1.3), legend[0].animate.set_opacity(0))

    @staticmethod
    def column(system, rows):
        result = VGroup(label(system, size=34))
        for name, operational, theoretical in rows:
            lights = VGroup(light(operational), light(theoretical)).arrange(RIGHT, buff=0.12)
            caption = label(name, size=26)
            lights.next_to(result[0], DOWN).align_to(result[0], LEFT)
            caption.next_to(lights, RIGHT, buff=0.3)
            row = VGroup(lights, caption)
            row.next_to(result[-1], DOWN, buff=0.35).align_to(result[0], LEFT)
            result.add(row)
        return result
