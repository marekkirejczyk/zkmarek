from manim import DOWN, LEFT, ORIGIN, RIGHT, UP, Create, FadeIn, FadeOut, GrowFromEdge, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, dim, label, panel, progress_bar


class News(Episode8Slide):
    def __init__(self):
        super().__init__("The news")

    def animate_in(self, scene):
        self.headlines(scene)
        self.what_we_know(scene)
        self.noise(scene)
        self.one_problem(scene)

    def headlines(self, scene):
        self.say(scene, "news-1")
        headline = label("“AI broke cryptography”", size=56, color=SECONDARY_COLOR)
        scene.play(FadeIn(headline, scale=1.4), run_time=0.8)
        self.cue(scene, "So is your bank")
        questions = VGroup(
            panel("Your bank?"), panel("Your bitcoins?"), panel("Your ETH?")
        ).arrange(RIGHT, buff=0.6).shift(DOWN)
        scene.play(headline.animate.shift(1.5 * UP))
        for question in questions:
            scene.play(FadeIn(question, shift=0.3 * UP), run_time=0.7)
        self.finish_line(scene)
        scene.play(FadeOut(headline, questions), run_time=0.5)

    def what_we_know(self, scene):
        self.say(scene, "news-2")
        title = self.heading("December 2026: what we know")
        known = panel("Weaknesses found", GREEN, width=5, detail="“in some of the cryptography”")
        told = panel("Reported to the US government", GREEN, width=5)
        which = panel("Which algorithms?", MUTED, width=5, detail="not published")
        how = panel("Which methods?", MUTED, width=5, detail="not published")
        grid = VGroup(known, told, which, how).arrange_in_grid(2, 2, buff=0.5).next_to(title, DOWN, buff=1)
        scene.play(Write(title), run_time=1)
        self.cue(scene, "weaknesses")
        scene.play(FadeIn(known))
        self.cue(scene, "They told")
        scene.play(FadeIn(told))
        self.cue(scene, "They did not say")
        scene.play(FadeIn(which))
        self.cue(scene, "they did not publish")
        scene.play(FadeIn(how))
        self.finish_line(scene)
        scene.play(FadeOut(title, grid), run_time=0.5)

    def noise(self, scene):
        rows = [
            ("AES-128", 7 / 10, "7 of 10 rounds", "A faster attack"),
            ("SHA-256", 45 / 64, "45 of 64 steps", "A kind of collision"),
            ("Lattices", 0.02, "billions of perfect qubits needed", "A quantum attack"),
        ]
        self.say(scene, "news-3")
        title = self.heading("The noise")
        scene.play(Write(title), run_time=0.7)
        names, bars, details = VGroup(), VGroup(), VGroup()
        for index, (name, fraction, detail, phrase) in enumerate(rows):
            bar = progress_bar(fraction, YELLOW).move_to((1.3 - 1.7 * index) * UP + 1.2 * RIGHT)
            caption = label(name, size=34).next_to(bar, LEFT, buff=0.5)
            names.add(caption)
            bars.add(bar)
            details.add(label(detail, size=24, color=PRIMARY_COLOR).next_to(bar, DOWN, buff=0.15))
            self.cue(scene, phrase)
            scene.play(FadeIn(caption), GrowFromEdge(bar[1], LEFT), run_time=1)
        self.say(scene, "news-4")
        for bar, detail, phrase in zip(bars, details, ["Real AES", "Real SHA-256", "And that quantum"]):
            self.cue(scene, phrase)
            scene.play(Create(bar[0]), FadeIn(detail), run_time=0.8)
        self.cue(scene, "Cryptographers call")
        stamp = label("galactic", size=64, color=SECONDARY_COLOR).rotate(0.1).move_to(bars[2]).shift(0.3 * UP)
        scene.play(FadeIn(stamp, scale=1.8), *[dim(row) for row in (*names[:2], *bars[:2], *details[:2])], run_time=0.6)
        self.finish_line(scene)
        scene.play(FadeOut(title, names, bars, details, stamp), run_time=0.5)

    def one_problem(self, scene):
        self.say(scene, "news-5")
        many = label("many breakthroughs", size=44, color=MUTED).shift(0.7 * UP)
        one = label("one real problem", size=60, color=SECONDARY_COLOR).next_to(many, DOWN, buff=0.5)
        VGroup(many, one).move_to(ORIGIN)
        scene.play(FadeIn(many))
        self.cue(scene, "but one")
        scene.play(Write(one))
