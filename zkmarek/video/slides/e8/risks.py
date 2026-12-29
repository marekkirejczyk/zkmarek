from manim import DOWN, LEFT, RIGHT, UP, FadeIn, FadeOut, Line, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, label, light, panel


class Risks(Episode8Slide):
    def __init__(self):
        super().__init__("Two kinds of risk")

    def animate_in(self, scene):
        self.say(scene, "risks-1")
        theory = panel("Theoretical risk", YELLOW, width=5.6, height=1.9, size=32, detail="Do we know a safe algorithm?")
        operations = panel("Operational risk", PRIMARY_COLOR, width=5.6, height=1.9, size=32,
                           detail="How far are we from using it?")
        VGroup(theory, operations).arrange(RIGHT, buff=0.8).to_edge(UP, buff=1)
        questions = label("Two questions", size=56)
        scene.play(FadeIn(questions))
        self.cue(scene, "The first is")
        scene.play(FadeOut(questions), run_time=0.4)
        scene.play(FadeIn(theory, shift=0.3 * UP))
        self.cue(scene, "The second is")
        scene.play(FadeIn(operations, shift=0.3 * UP))

        self.say(scene, "risks-2")
        road = Line(6 * LEFT, 6 * RIGHT, color=PRIMARY_COLOR, stroke_width=8).shift(1.3 * DOWN)
        pillars = VGroup(*[
            Line(road.get_center() + x * RIGHT, road.get_center() + x * RIGHT + 1.4 * DOWN, color=MUTED, stroke_width=6)
            for x in (-4, 0, 4)
        ])
        scene.play(Write(road), Write(pillars))
        self.cue(scene, "Operational risk is: great")
        cars = VGroup(*[light(color, 0.14) for color in [GREEN, YELLOW, SECONDARY_COLOR, PRIMARY_COLOR] * 2])
        cars.arrange(RIGHT, buff=0.7).next_to(road, UP, buff=0.05).shift(2 * LEFT)
        scene.play(FadeIn(cars), run_time=0.5)
        scene.play(cars.animate.shift(4 * RIGHT), run_time=3)

        self.say(scene, "risks-3")
        scene.play(FadeOut(road, pillars, cars), run_time=0.5)
        plan = label("hard work, but we can plan it", size=28).next_to(operations, DOWN, buff=0.7)
        scene.play(FadeIn(plan))
        self.cue(scene, "Theoretical risk is nastier")
        months = VGroup(*[
            panel(text, color, width=1.6, height=1.1, size=30)
            for text, color in [("Dec", SECONDARY_COLOR), ("Jan", YELLOW), ("Feb", MUTED), ("?", MUTED)]
        ]).arrange(RIGHT, buff=0.25).scale(0.75).next_to(theory, DOWN, buff=0.7)
        for month in months:
            scene.play(FadeIn(month, shift=0.2 * RIGHT), run_time=0.6)
