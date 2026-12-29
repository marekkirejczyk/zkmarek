from manim import DOWN, LEFT, RIGHT, UP, Arrow, FadeIn, FadeOut, GrowFromEdge, Indicate, Transform, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, dim, label, panel, progress_bar


class Bitcoin(Episode8Slide):
    def __init__(self):
        super().__init__("Bitcoin")

    def animate_in(self, scene):
        self.one_thing(scene)
        self.shield(scene)
        self.exposed(scene)
        self.people(scene)

    def one_thing(self, scene):
        self.say(scene, "bitcoin-1")
        self.title_text = self.heading("Bitcoin, January 2027")
        scene.play(Write(self.title_text))
        parts = VGroup(
            panel("Mining", width=3.6, detail="hash"), panel("Linking blocks", width=3.6, detail="hash"),
            panel("Spending", width=3.6, detail="signature"),
        ).arrange(RIGHT, buff=0.6)
        self.say(scene, "bitcoin-2")
        scene.play(FadeIn(parts))
        self.cue(scene, "Those are fine")
        scene.play(*[part.animate.set_color(GREEN) for part in parts[:2]])
        self.cue(scene, "Only one thing")
        scene.play(parts[2].animate.set_color(YELLOW).scale(1.15))
        self.finish_line(scene)
        scene.play(FadeOut(parts), run_time=0.5)

    def shield(self, scene):
        self.say(scene, "bitcoin-3")
        private = panel("private key", GREEN, width=2.8)
        public = panel("public key", SECONDARY_COLOR, width=2.8)
        address = panel("address", PRIMARY_COLOR, width=2.8, detail="a hash")
        chain = VGroup(private, public, address).arrange(RIGHT, buff=1.6).shift(1.2 * UP)
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), color=MUTED, buff=0.1) for a, b in zip(chain, chain[1:])])
        self.cue(scene, "an attacker needs")
        scene.play(FadeIn(private, public, arrows[0]))
        self.cue(scene, "It is a hash of it")
        scene.play(FadeIn(address, arrows[1]))

        self.say(scene, "bitcoin-4")
        shield = label("hidden behind the hash", size=30, color=GREEN).next_to(chain, DOWN, buff=0.8)
        exposed = public.copy()
        exposed[0].set_fill(opacity=0.4)
        scene.play(dim(public), Indicate(address), FadeIn(shield))
        self.cue(scene, "But when you spend")
        gone = label("you spend → the key is public", size=30, color=SECONDARY_COLOR).move_to(shield)
        scene.play(Transform(public, exposed), FadeOut(shield), FadeIn(gone))

        self.say(scene, "bitcoin-5")
        warnings = VGroup(
            label("never had the shield: very old coins and Taproot", size=28, color=YELLOW),
            label("shield is down while the payment waits for a block", size=28, color=YELLOW),
        ).arrange(DOWN, buff=0.4).next_to(gone, DOWN, buff=0.6)
        scene.play(FadeIn(warnings[0]))
        self.cue(scene, "And the shield always")
        scene.play(FadeIn(warnings[1]))
        self.finish_line(scene)
        scene.play(FadeOut(chain, arrows, gone, warnings), run_time=0.5)

    def exposed(self, scene):
        self.say(scene, "bitcoin-6")
        width, supply = 11.0, 20.1
        total = progress_bar(1, MUTED, width=width).shift(0.3 * UP)
        total[1].set_fill(opacity=0.25)
        exposed = progress_bar(5.45 / supply, YELLOW, width=width)[1].align_to(total, LEFT).align_to(total, UP)
        old = progress_bar(1.7 / supply, SECONDARY_COLOR, width=width)[1].align_to(total, LEFT).align_to(total, UP)
        all_text = label("all bitcoins", size=26, color=MUTED).next_to(total, UP).align_to(total, RIGHT)
        exposed_text = label("≈ 5.5 million: key is public", size=28, color=YELLOW).next_to(total, UP).align_to(total, LEFT)
        old_text = label("≈ 1.7 million: very old, owners probably gone", size=28, color=SECONDARY_COLOR)
        old_text.next_to(total, DOWN).align_to(total, LEFT)
        date = label("late December 2026", size=24, color=MUTED).next_to(total, DOWN, buff=1.4)
        scene.play(FadeIn(total, all_text, date))
        self.cue(scene, "five and a half")
        scene.play(GrowFromEdge(exposed, LEFT), FadeIn(exposed_text), run_time=1.3)
        self.cue(scene, "But about 1.7")
        scene.play(GrowFromEdge(old, LEFT), FadeIn(old_text))
        self.finish_line(scene)
        scene.play(FadeOut(total, exposed, old, all_text, exposed_text, old_text, date), run_time=0.5)

    def people(self, scene):
        self.say(scene, "bitcoin-7")
        easy = panel("Technology: one change", GREEN, width=5.4)
        hard = panel("People: nobody in charge", YELLOW, width=5.4)
        VGroup(easy, hard).arrange(RIGHT, buff=0.7).next_to(self.title_text, DOWN, buff=0.6)
        scene.play(FadeIn(easy))
        self.cue(scene, "The hard part")
        scene.play(FadeIn(hard))
        self.cue(scene, "Its last big")
        rows = VGroup()
        for name, years, note in [("SegWit", 6, "≈ 6 years to wide use"), ("Taproot", 7.5, "≈ 7.5 years to activation")]:
            bar = progress_bar(1, PRIMARY_COLOR, width=years * 0.8, height=0.6)[1]
            rows.add(VGroup(label(name, size=28), bar, label(note, size=24, color=MUTED)))
        for index, row in enumerate(rows):
            row[0].move_to(5.3 * LEFT + (0.6 + index) * DOWN)
            row[1].move_to(row[0]).align_to(4.2 * LEFT, LEFT)
            row[2].next_to(row[1], RIGHT, buff=0.3)
            scene.play(FadeIn(row[0], row[2]), GrowFromEdge(row[1], LEFT))

        self.say(scene, "bitcoin-8")
        scene.play(FadeOut(rows))
        status = VGroup(
            label("active post-quantum signatures: none", size=30),
            label("draft proposals: promised for the end of January 2027", size=30, color=GREEN),
            label("coins that never move: no answer yet", size=30, color=SECONDARY_COLOR),
        ).arrange(DOWN, buff=0.5).shift(1.2 * DOWN)
        for line, phrase in zip(status, ["In January", "But nine", "The hottest"]):
            self.cue(scene, phrase)
            scene.play(FadeIn(line))
        self.cue(scene, "what to do")
        question = label("freeze them, or let them be stolen?", size=30, color=SECONDARY_COLOR).move_to(status[2])
        scene.play(Transform(status[2], question))
