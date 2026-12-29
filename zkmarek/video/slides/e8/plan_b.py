from manim import DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Line, Transform, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, label, light, panel


class PlanB(Episode8Slide):
    def __init__(self):
        super().__init__("Plan B")

    def animate_in(self, scene):
        self.say(scene, "planb-1")
        title = self.heading("Plan B: post-quantum cryptography")
        scene.play(Write(title))
        self.timeline(scene)
        self.families(scene, title)

    def timeline(self, scene):
        self.say(scene, "planb-2")
        axis = Line(5 * LEFT, 5 * RIGHT, color=MUTED, stroke_width=5).shift(0.5 * UP)
        events = [
            (-4, "2016", "NIST asks for\nreplacements", GREEN, "So in 2016"),
            (0.5, "2024", "first\nstandards", GREEN, "The first standards"),
        ]
        scene.play(Create(axis))
        marks = VGroup()
        for x, year, text, color, phrase in events:
            self.cue(scene, phrase)
            mark = self.event(axis, x, year, text, color)
            marks.add(mark)
            scene.play(FadeIn(mark))
        self.say(scene, "planb-3")
        quantum = self.event(axis, 4.5, "20??", "big quantum\ncomputer", MUTED)
        scene.play(FadeIn(quantum))
        self.cue(scene, "AI came first")
        ai = self.event(axis, 2.5, "2026", "AI", SECONDARY_COLOR)
        scene.play(FadeIn(ai, scale=1.5))
        self.cue(scene, "So the umbrella")
        umbrella = label("built for one storm, works in another", size=34, color=GREEN).shift(2.4 * DOWN)
        scene.play(Write(umbrella))
        self.finish_line(scene)
        scene.play(FadeOut(axis, marks, quantum, ai, umbrella), run_time=0.5)

    @staticmethod
    def event(axis, x, year, text, color):
        dot = light(color, 0.16).move_to(axis.get_center() + x * RIGHT)
        return VGroup(dot, label(year, size=34, color=color).next_to(dot, UP, buff=0.25),
                      label(text, size=24, color=color).next_to(dot, DOWN, buff=0.25))

    def families(self, scene, title):
        self.say(scene, "planb-4")
        curves = panel("Elliptic curves", MUTED, width=3.8, height=1, detail="64-byte signature")
        lattices = panel("Lattices", YELLOW, width=5.6, height=1.6, size=34, detail="compact, but younger maths")
        hashes = panel("Hash-based", GREEN, width=5.6, height=1.6, size=34, detail="big, but no fancy maths")
        row = VGroup(lattices, hashes).arrange(RIGHT, buff=0.8).shift(0.7 * UP)
        self.cue(scene, "Lattices")
        scene.play(FadeIn(lattices))
        self.cue(scene, "Hash-based")
        scene.play(FadeIn(hashes))

        self.say(scene, "planb-5")
        curves.move_to(2 * DOWN)
        scene.play(FadeIn(curves))
        self.cue(scene, "do not affect")
        scene.play(curves.animate.set_color(SECONDARY_COLOR), run_time=0.6)
        curves[0].set_fill(opacity=0.15)
        self.cue(scene, "Imagine")
        scene.play(FadeOut(row))
        empty = label("Plan B: none", size=40, color=PRIMARY_COLOR).to_edge(UP)
        scene.play(Transform(title, empty))
