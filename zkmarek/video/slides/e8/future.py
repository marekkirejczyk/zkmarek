from manim import DOWN, LEFT, RIGHT, UP, Arrow, FadeIn, FadeOut, Indicate, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, label, panel


class Future(Episode8Slide):
    def __init__(self):
        super().__init__("What happens next")

    def animate_in(self, scene):
        self.two_paths(scene)
        self.speed(scene)

    def two_paths(self, scene):
        self.say(scene, "future-1")
        title = self.heading("The next half a year")
        scene.play(Write(title))
        self.cue(scene, "do the breakthroughs")
        question = panel("Do breakthroughs keep coming?", YELLOW, width=7.2, size=30).shift(1.6 * UP)
        scene.play(FadeIn(question))

        self.say(scene, "future-2")
        radical = panel("Yes: be more radical", SECONDARY_COLOR, width=5.4, size=30).move_to(3.4 * LEFT + 0.6 * DOWN)
        left_arrow = Arrow(question.get_bottom(), radical.get_top(), color=SECONDARY_COLOR, buff=0.1)
        scene.play(FadeIn(left_arrow, radical))
        options = VGroup(label("signatures made only of hashes", size=26), label("keys shared up front", size=26))
        options.arrange(DOWN, buff=0.3).next_to(radical, DOWN, buff=0.5)
        self.cue(scene, "Signatures made")
        scene.play(FadeIn(options[0]))
        self.cue(scene, "Or even")
        scene.play(FadeIn(options[1]))

        self.say(scene, "future-3")
        everything = VGroup(question, radical, left_arrow, options)
        scene.play(FadeOut(everything), run_time=0.5)
        fly = VGroup(panel("your phone", width=3), panel("fresh secret, by maths", YELLOW, width=4.4), panel("bank", width=3))
        fly.arrange(RIGHT, buff=0.5).shift(1.2 * UP)
        front = VGroup(panel("your card", width=3), panel("secret already inside", GREEN, width=4.4), panel("bank", width=3))
        front.arrange(RIGHT, buff=0.5).shift(1.2 * DOWN)
        scene.play(FadeIn(fly))
        self.cue(scene, "Instead")
        scene.play(FadeIn(front))
        self.cue(scene, "But there is no puzzle")
        scene.play(Indicate(front[1], color=GREEN))

        self.say(scene, "future-4")
        scene.play(FadeOut(fly, front), run_time=0.5)
        stable = panel("No: a stable foundation", GREEN, width=5.4, size=30).move_to(3.4 * RIGHT + 0.6 * DOWN)
        right_arrow = Arrow(question.get_bottom(), stable.get_top(), color=GREEN, buff=0.1)
        scene.play(FadeIn(question, radical, left_arrow, right_arrow, stable))
        done = label("new algorithms survive,\nwe finish the migration", size=26).next_to(stable, DOWN, buff=0.5)
        self.cue(scene, "The new algorithms")
        scene.play(FadeIn(done))
        self.finish_line(scene)
        scene.play(FadeOut(title, question, radical, left_arrow, right_arrow, stable, done), run_time=0.5)

    def speed(self, scene):
        self.say(scene, "future-5")
        title = self.heading("Cryptography speeds up")
        scene.play(Write(title))
        loop = VGroup(
            panel("find attacks", SECONDARY_COLOR, width=3.6), panel("design", PRIMARY_COLOR, width=3.6),
            panel("write the code", PRIMARY_COLOR, width=3.6), panel("prove it correct", GREEN, width=3.6),
        )
        loop[0].move_to(3 * LEFT + 1.2 * UP)
        loop[1].move_to(3 * RIGHT + 1.2 * UP)
        loop[2].move_to(3 * RIGHT + 1.4 * DOWN)
        loop[3].move_to(3 * LEFT + 1.4 * DOWN)
        arrows = VGroup(
            Arrow(loop[0].get_right(), loop[1].get_left(), color=MUTED, buff=0.15),
            Arrow(loop[1].get_bottom(), loop[2].get_top(), color=MUTED, buff=0.15),
            Arrow(loop[2].get_left(), loop[3].get_right(), color=MUTED, buff=0.15),
            Arrow(loop[3].get_top(), loop[0].get_bottom(), color=MUTED, buff=0.15),
        )
        self.cue(scene, "find attacks")
        scene.play(FadeIn(loop[0]))
        self.cue(scene, "design and test")
        scene.play(FadeIn(arrows[0], loop[1]))

        self.say(scene, "future-6")
        scene.play(FadeIn(arrows[1], loop[2]))
        self.cue(scene, "formal verification")
        scene.play(FadeIn(arrows[2], loop[3]))
        self.cue(scene, "If it becomes cheap")
        scene.play(FadeIn(arrows[3]))
        faster = label("faster, and still trusted", size=32, color=GREEN).shift(0.1 * DOWN)
        scene.play(Write(faster))
