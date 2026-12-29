from manim import DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Line, VGroup, Write

from zkmarek.video.constant import SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, Episode8Slide, label

# narration line: (myth, phrase that starts the answer, answer)
MYTHS = {
    "myths-2": ("AI broke all cryptography", "No.", "One family of puzzles is suspected"),
    "myths-3": ("We are safe until quantum computers arrive", "We can't count", "Better maths may be enough"),
    "myths-4": ("Post-quantum needs a quantum computer", "It runs", "It runs on your phone"),
    "myths-5": ("Quantum computers will take over mining", "No.", "Hundreds of times too slow"),
    "myths-6": ("I never spent, so I am safe forever", "You are safer", "Safer, until you spend"),
    "myths-7": ("I have to act tonight", "Please don't", "Panic is what scammers wait for"),
}


class Myths(Episode8Slide):
    def __init__(self):
        super().__init__("Myths")

    def animate_in(self, scene):
        self.say(scene, "myths-1")
        title = self.heading("Myth check")
        scene.play(Write(title))
        for number, (line_id, (myth, phrase, answer)) in enumerate(MYTHS.items(), start=1):
            self.say(scene, line_id)
            counter = label(f"{number}/{len(MYTHS)}", size=26, color=SECONDARY_COLOR).shift(1.7 * UP)
            claim = label(myth, size=42).shift(0.6 * UP)
            strike = Line(claim.get_left() + 0.2 * LEFT, claim.get_right() + 0.2 * RIGHT, color=SECONDARY_COLOR, stroke_width=8)
            truth = label(answer, size=38, color=GREEN).next_to(claim, DOWN, buff=1)
            scene.play(FadeIn(counter, claim), run_time=0.6)
            self.cue(scene, phrase)
            scene.play(Create(strike), run_time=0.4)
            scene.play(FadeIn(truth, shift=0.2 * UP), run_time=0.6)
            self.finish_line(scene)
            scene.play(FadeOut(VGroup(counter, claim, strike, truth)), run_time=0.4)
