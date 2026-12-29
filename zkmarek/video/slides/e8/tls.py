from manim import DOWN, LEFT, RIGHT, UP, Arrow, FadeIn, FadeOut, GrowFromEdge, Group, ImageMobject, Indicate, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, label, panel, progress_bar


class Tls(Episode8Slide):
    def __init__(self):
        super().__init__("TLS")

    def animate_in(self, scene):
        self.connection(scene)
        self.key_exchange(scene)
        self.certificates(scene)
        self.verdict(scene)

    def connection(self, scene):
        self.say(scene, "tls-1")
        self.title_text = self.heading("Your bank: TLS, January 2027")
        you = Group(ImageMobject("data/images/Laptop2x.png").scale_to_fit_height(1.3), label("you", size=26))
        lock = ImageMobject("data/images/Locked@2x.png").scale_to_fit_height(1.0)
        bank = panel("your bank", width=2.6, height=1.3)
        you.arrange(DOWN, buff=0.15)
        actors = Group(you, lock, bank).arrange(RIGHT, buff=2.6).shift(1.1 * UP)
        scene.play(FadeIn(you), Write(self.title_text))
        self.cue(scene, "your bank's website")
        scene.play(FadeIn(bank))
        self.cue(scene, "padlock")
        scene.play(FadeIn(lock, scale=1.4))

        self.say(scene, "tls-2")
        self.steps = VGroup(
            panel("Agree on a key", width=3.8), panel("Check the bank", width=3.8), panel("Encrypt", width=3.8)
        ).arrange(RIGHT, buff=0.5).shift(1.6 * DOWN)
        for step, phrase in zip(self.steps, ["It agrees", "It checks", "And then"]):
            self.cue(scene, phrase)
            scene.play(FadeIn(step, shift=0.3 * UP), run_time=0.8)

        self.say(scene, "tls-3")
        scene.play(FadeOut(actors), self.steps.animate.next_to(self.title_text, DOWN, buff=0.5))
        self.cue(scene, "There is nothing")
        self.settle(scene, 2, GREEN)

    def settle(self, scene, index, color):
        step = self.steps[index]
        scene.play(step[0].animate.set_stroke(color).set_fill(color, 0.35), step[1].animate.set_color(color))

    def key_exchange(self, scene):
        self.say(scene, "tls-4")
        scene.play(Indicate(self.steps[0], color=YELLOW))
        self.cue(scene, "somebody can record")
        story = VGroup(
            panel("2027: record", MUTED, width=3.6), panel("maths breaks", SECONDARY_COLOR, width=3.6),
            panel("read it all", SECONDARY_COLOR, width=3.6),
        ).arrange(RIGHT, buff=0.9).shift(1.2 * DOWN)
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), color=MUTED, buff=0.1) for a, b in zip(story, story[1:])])
        scene.play(FadeIn(story[0]))
        self.cue(scene, "decrypt it")
        scene.play(FadeIn(arrows, story[1:]))
        self.cue(scene, "harvest now")
        name = label("harvest now, decrypt later", size=32, color=SECONDARY_COLOR).next_to(story, DOWN, buff=0.5)
        scene.play(Write(name))

        self.say(scene, "tls-5")
        scene.play(FadeOut(story, arrows, name), run_time=0.5)
        self.cue(scene, "At Cloudflare")
        bar = progress_bar(0.73, GREEN, width=9).shift(0.2 * DOWN)
        number = label("73%", size=48, color=GREEN).next_to(bar, UP, buff=0.2)
        source = label("of human connections to Cloudflare, late 2026", size=24, color=MUTED).next_to(bar, DOWN, buff=0.2)
        scene.play(FadeIn(bar[0], source))
        self.cue(scene, "73 percent")
        scene.play(GrowFromEdge(bar[1], LEFT), FadeIn(number), run_time=1.5)
        self.settle(scene, 0, GREEN)

        self.say(scene, "tls-6")
        locks = VGroup(panel("old lock", MUTED, width=2.8, height=0.9, detail="elliptic curve"),
                       label("+", size=40), panel("new lock", GREEN, width=2.8, height=0.9, detail="lattice"))
        locks.arrange(RIGHT, buff=0.3).shift(2.6 * DOWN)
        scene.play(FadeIn(locks))
        self.cue(scene, "In a British study")
        study = label("British web services: 44%", size=30, color=YELLOW).move_to(locks)
        scene.play(FadeOut(locks), FadeIn(study))
        self.finish_line(scene)
        scene.play(FadeOut(bar, number, source, study), run_time=0.5)

    def certificates(self, scene):
        self.say(scene, "tls-7")
        scene.play(Indicate(self.steps[1], color=YELLOW))
        self.cue(scene, "at zero")
        zero = label("0%", size=90, color=YELLOW).shift(0.7 * DOWN)
        note = label("post-quantum certificates trusted by browsers", size=26, color=MUTED).next_to(zero, DOWN)
        scene.play(FadeIn(zero, note))
        self.settle(scene, 1, YELLOW)

        self.say(scene, "tls-8")
        scene.play(FadeOut(zero, note), run_time=0.5)
        width = 10
        now = progress_bar(0, PRIMARY_COLOR, width=width)
        now[1].stretch_to_fit_width(width * 64 / 2420)
        now[1].align_to(now[0], LEFT)
        later = progress_bar(1, YELLOW, width=width)
        VGroup(now, later).arrange(DOWN, buff=1.1).shift(0.9 * DOWN)
        now_text = label("today: 64 bytes", size=26).next_to(now, UP, buff=0.15).align_to(now, LEFT)
        later_text = label("post-quantum: 2,420 bytes", size=26, color=YELLOW)
        later_text.next_to(later, UP, buff=0.15).align_to(later, LEFT)
        self.cue(scene, "Today's signature")
        scene.play(FadeIn(now[1], now_text))
        self.cue(scene, "The post-quantum one")
        scene.play(GrowFromEdge(later[1], LEFT), FadeIn(later_text), run_time=1.5)
        self.cue(scene, "So the web is changing")
        fix = label("new certificate format: early 2027", size=30, color=GREEN).next_to(later, DOWN, buff=0.4)
        scene.play(Write(fix))
        self.finish_line(scene)
        scene.play(FadeOut(now[1], now_text, later[1], later_text, fix), run_time=0.5)

    def verdict(self, scene):
        self.say(scene, "tls-9")
        past = label("yesterday’s logins stay safe", size=32).shift(0.3 * DOWN)
        scene.play(FadeIn(past))
        self.cue(scene, "And it has a superpower")
        power = label("a few companies can update most of the world", size=32, color=GREEN).next_to(past, DOWN, buff=0.6)
        scene.play(Write(power))
