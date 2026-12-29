from manim import DOWN, LEFT, UP, FadeIn, FadeOut, VGroup, Write

from zkmarek.video.constant import SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, YELLOW, Episode8Slide, bullet, dim, label


class Summary(Episode8Slide):
    def __init__(self):
        super().__init__("Summary")

    def animate_in(self, scene):
        self.say(scene, "summary-1")
        title = self.heading("So, how bad is it really?")
        scene.play(Write(title))
        points = VGroup(
            bullet(SECONDARY_COLOR, "one family of puzzles is in trouble"),
            bullet(GREEN, "replacements exist"),
            bullet(GREEN, "the web: well on its way"),
            bullet(YELLOW, "Bitcoin: one change, everyone has to agree"),
            bullet(YELLOW, "Ethereum: four changes, racing"),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(title, DOWN, buff=0.8)
        self.cue(scene, "One family")
        scene.play(FadeIn(points[0]))
        self.cue(scene, "We have replacements")
        scene.play(FadeIn(points[1]))
        self.say(scene, "summary-2")
        for point, phrase in zip(points[2:], ["The web", "Bitcoin has", "Ethereum has"]):
            self.cue(scene, phrase)
            scene.play(FadeIn(point), run_time=0.7)

        self.say(scene, "summary-3")
        scene.play(FadeOut(title, points), run_time=0.5)
        advice_title = self.heading("What can you do?")
        advice = VGroup(
            bullet(GREEN, "update your browser, phone and wallet"),
            bullet(GREEN, "no savings on an address you have spent from"),
            bullet(GREEN, "never share your seed phrase"),
        ).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        scene.play(FadeIn(advice_title))
        for line, phrase in zip(advice, ["Update", "Don't keep", "And never"]):
            self.cue(scene, phrase)
            scene.play(FadeIn(line), run_time=0.7)

        self.say(scene, "summary-4")
        scene.play(FadeOut(advice_title, advice), run_time=0.5)
        headline = label("“AI broke cryptography”", size=48, color=SECONDARY_COLOR).shift(0.4 * UP)
        nuance = label("less dramatic than it sounds", size=36).next_to(headline, DOWN, buff=0.5)
        scene.play(FadeIn(headline))
        self.cue(scene, "But the likely ending")
        scene.play(dim(headline), FadeIn(nuance))
        closing = label("Cryptography is not dead.", size=48).shift(0.4 * UP)
        faster = label("It is about to move faster than ever.", size=36, color=GREEN).next_to(closing, DOWN, buff=0.5)
        self.cue(scene, "Cryptography is not dead")
        scene.play(FadeOut(headline, nuance), run_time=0.4)
        scene.play(Write(closing))
        self.cue(scene, "It is about to")
        scene.play(FadeIn(faster, shift=0.2 * UP))
