from manim import DOWN, LEFT, RIGHT, UP, Arrow, FadeIn, FadeOut, Indicate, VGroup, Write

from zkmarek.video.constant import PRIMARY_COLOR, SECONDARY_COLOR
from zkmarek.video.slides.e8.components import GREEN, MUTED, YELLOW, Episode8Slide, label, light, panel


class Ethereum(Episode8Slide):
    def __init__(self):
        super().__init__("Ethereum")

    def animate_in(self, scene):
        self.say(scene, "ethereum-1")
        title = self.heading("Ethereum, January 2027")
        self.parts = VGroup(
            panel("Accounts", width=2.9, detail="ECDSA"), panel("Validators", width=2.9, detail="BLS"),
            panel("Blobs", width=2.9, detail="KZG"), panel("ZK proofs", width=2.9, detail="BN254"),
        ).arrange(RIGHT, buff=0.35).next_to(title, DOWN, buff=0.5)
        scene.play(Write(title))
        self.cue(scene, "It has four")
        for part in self.parts:
            scene.play(FadeIn(part, shift=0.2 * UP), run_time=0.4)
        self.accounts(scene)
        self.validators(scene)
        self.blobs(scene)
        self.proofs(scene)
        self.direction(scene)

    def focus(self, scene, index, *old):
        animations = [part.animate.set_color(YELLOW if i == index else PRIMARY_COLOR) for i, part in enumerate(self.parts)]
        if old:
            animations.append(FadeOut(*old))
        scene.play(*animations, run_time=0.7)

    def accounts(self, scene):
        self.say(scene, "ethereum-2")
        self.focus(scene, 0)
        fresh = panel("Only received", GREEN, width=5, height=1.6, size=30, detail="the world sees a hash")
        used = panel("Sent once", SECONDARY_COLOR, width=5, height=1.6, size=30, detail="the key is public forever")
        pair = VGroup(fresh, used).arrange(RIGHT, buff=0.8).shift(0.9 * DOWN)
        self.cue(scene, "If an account")
        scene.play(FadeIn(fresh))
        self.say(scene, "ethereum-3")
        self.cue(scene, "One transaction")
        scene.play(FadeIn(used))
        self.cue(scene, "Even signing in")
        login = label("signing in with your wallet counts too", size=28, color=YELLOW).next_to(pair, DOWN, buff=0.5)
        scene.play(FadeIn(login))
        self.finish_line(scene)
        self.old = [pair, login]

    def validators(self, scene):
        self.say(scene, "ethereum-4")
        self.focus(scene, 1, *self.old)
        votes = VGroup(*[light(PRIMARY_COLOR, 0.1) for _ in range(60)]).arrange_in_grid(6, 10, buff=0.18)
        votes.move_to(3.6 * LEFT + 1.2 * DOWN)
        arrow = Arrow(LEFT, RIGHT, color=MUTED).move_to(0.2 * LEFT + 1.2 * DOWN)
        one = panel("one signature", GREEN, width=3.2).move_to(3.6 * RIGHT + 1.2 * DOWN)
        scene.play(FadeIn(votes))
        self.cue(scene, "squeezed into one")
        scene.play(FadeIn(arrow, one))
        self.cue(scene, "The hash-based")
        scene.play(FadeOut(one), FadeOut(arrow))
        self.cue(scene, "fewer validators")
        scene.play(*[vote.animate.set_opacity(0.12) for i, vote in enumerate(votes) if i % 4])
        plan = label("interim plan:\na rotating sample votes", size=30, color=YELLOW).move_to(3 * RIGHT + 1.2 * DOWN)
        scene.play(FadeIn(plan))
        self.finish_line(scene)
        self.old = [votes, plan]

    def blobs(self, scene):
        self.say(scene, "ethereum-5")
        self.focus(scene, 2, *self.old)
        steps = VGroup(
            panel("break the curve once", SECONDARY_COLOR, width=3.9), panel("get the toxic waste", SECONDARY_COLOR, width=3.9),
            panel("cheat forever", SECONDARY_COLOR, width=3.9),
        ).arrange(RIGHT, buff=0.5).shift(0.9 * DOWN)
        for step, phrase in zip(steps, ["Whoever", "gets it back", "can cheat"]):
            self.cue(scene, phrase)
            scene.play(FadeIn(step), run_time=0.7)
        self.cue(scene, "The replacement")
        draft = label("replacement: early draft", size=30, color=YELLOW).next_to(steps, DOWN, buff=0.6)
        scene.play(FadeIn(draft))
        self.finish_line(scene)
        self.old = [steps, draft]

    def proofs(self, scene):
        self.say(scene, "ethereum-6")
        self.focus(scene, 3, *self.old)
        self.cue(scene, "The Ethereum Foundation says")
        quote = label("“BN254 should now be treated as insecure,\nincluding against classical,\nnon-quantum attackers.”",
                      size=34, color=SECONDARY_COLOR).shift(0.8 * DOWN)
        source = label("Ethereum Foundation, 6 December 2026", size=24, color=MUTED).next_to(quote, DOWN, buff=0.4)
        scene.play(Write(quote), FadeIn(source), run_time=2)
        self.finish_line(scene)
        self.old = [quote, source]

    def direction(self, scene):
        self.say(scene, "ethereum-7")
        scene.play(FadeOut(*self.old), self.parts.animate.set_color(PRIMARY_COLOR), run_time=0.7)
        target = panel("Hashes", GREEN, width=5, size=36).shift(1.2 * DOWN)
        arrows = VGroup(*[
            Arrow(part.get_bottom(), target.get_top() + offset * RIGHT, color=GREEN, buff=0.15)
            for part, offset in zip(self.parts, (-1.8, -0.6, 0.6, 1.8))
        ])
        scene.play(FadeIn(arrows, target))
        self.cue(scene, "Keccak")
        scene.play(Indicate(target, color=GREEN))
        self.say(scene, "ethereum-8")
        aim = label("target: first half of 2027", size=32, color=GREEN).next_to(target, DOWN, buff=0.4)
        caveat = label("no upgrade has a date yet", size=28, color=YELLOW).next_to(aim, DOWN, buff=0.25)
        self.cue(scene, "the target is")
        scene.play(FadeIn(aim))
        self.cue(scene, "But it is a target")
        scene.play(FadeIn(caveat))
