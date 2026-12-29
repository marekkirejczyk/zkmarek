import random

from manim import DOWN, LEFT, RIGHT, UP, Arrow, Axes, Create, FadeIn, FadeOut, Indicate, Square, Transform, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, dim, label, panel


class Basics(Episode8Slide):
    def __init__(self):
        super().__init__("The basics")

    def animate_in(self, scene):
        self.three_jobs(scene)
        self.mess(scene)
        self.puzzle(scene)

    def three_jobs(self, scene):
        self.say(scene, "basics-1")
        self.title_text = self.heading("Three jobs of cryptography")
        self.jobs = VGroup(
            panel("Agree on a key", height=1.8, detail="key exchange"),
            panel("Prove who you are", height=1.8, detail="signatures"),
            panel("Scramble and fingerprint", height=1.8, detail="ciphers and hashes"),
        ).arrange(RIGHT, buff=0.6)
        scene.play(Write(self.title_text), run_time=0.8)
        for job, phrase in zip(self.jobs, ["First", "Second", "Third"]):
            self.cue(scene, phrase)
            scene.play(FadeIn(job, shift=0.3 * UP))

    def mess(self, scene):
        self.say(scene, "basics-2")
        scene.play(self.jobs.animate.scale(0.75).next_to(self.title_text, DOWN, buff=0.4),
                   self.title_text.animate.set_opacity(0.6))
        bright = self.jobs.copy()
        scene.play(*[dim(job) for job in self.jobs[:2]])
        generator = random.Random(8)
        size = 8
        grid = VGroup(*[
            Square(0.32, stroke_width=1, color=PRIMARY_COLOR, fill_opacity=0.8 if index % size < size // 2 else 0.05)
            for index in range(size * size)
        ]).arrange_in_grid(size, size, buff=0.06).next_to(self.jobs, DOWN, buff=0.5)
        scene.play(FadeIn(grid))
        self.cue(scene, "stir the bits")
        for _ in range(4):
            scene.play(*[cell.animate.set_fill(opacity=generator.choice([0.05, 0.8])) for cell in grid], run_time=0.6)
        self.cue(scene, "very little structure")
        caption = label("no pattern, nothing to grab", size=28, color=GREEN).next_to(grid, RIGHT, buff=0.6)
        scene.play(FadeIn(caption))
        self.finish_line(scene)
        scene.play(FadeOut(grid, caption), *[Transform(job, copy) for job, copy in zip(self.jobs[:2], bright)],
                   run_time=0.5)

    def puzzle(self, scene):
        self.say(scene, "basics-3")
        scene.play(dim(self.jobs[2]))
        curve = self.elliptic_curve().next_to(self.jobs, DOWN, buff=0.4).shift(4.2 * LEFT)
        self.cue(scene, "elliptic curves")
        scene.play(Create(curve), run_time=2)

        self.say(scene, "basics-4")
        private = panel("private key", GREEN, width=2.6, height=0.9).move_to(0.2 * LEFT + 1.7 * DOWN)
        public = panel("public key", PRIMARY_COLOR, width=2.6, height=0.9).move_to(5.2 * RIGHT + 1.7 * DOWN)
        easy = Arrow(private.get_corner(UP + RIGHT), public.get_corner(UP + LEFT), color=GREEN, buff=0.15)
        hard = Arrow(public.get_corner(DOWN + LEFT), private.get_corner(DOWN + RIGHT), color=SECONDARY_COLOR, buff=0.15)
        easy_text = label("easy", size=26, color=GREEN).next_to(easy, UP, buff=0.1)
        hard_text = label("longer than the age\nof the universe", size=24, color=SECONDARY_COLOR)
        hard_text.next_to(hard, DOWN, buff=0.1)
        scene.play(Indicate(curve, color=YELLOW, scale_factor=1.05))
        self.cue(scene, "Going from the private")
        scene.play(FadeIn(private, public), Create(easy), FadeIn(easy_text))
        self.cue(scene, "Going back")
        scene.play(Create(hard), FadeIn(hard_text))
        self.cue(scene, "But nobody")
        doubt = label("…unless there is a shortcut", size=26, color=YELLOW).next_to(hard, DOWN, buff=0.1)
        scene.play(FadeOut(hard_text), FadeIn(doubt))

        self.say(scene, "basics-5")
        scene.play(Indicate(doubt, color=SECONDARY_COLOR))
        self.cue(scene, "educated guess")
        note = label("status: suspected, not published", size=24, color=MUTED).next_to(doubt, DOWN, buff=0.3)
        scene.play(FadeIn(note))

    @staticmethod
    def elliptic_curve():
        axes = Axes(x_range=[-2, 3], y_range=[-5, 5], x_length=3.8, y_length=3.8)
        curve = VGroup(*[
            axes.plot(lambda x, sign=sign: sign * max(x**3 - 2 * x + 2, 0) ** 0.5, x_range=[-1.7692, 2.8, 0.01],
                      color=PRIMARY_COLOR)
            for sign in (1, -1)
        ])
        return curve
