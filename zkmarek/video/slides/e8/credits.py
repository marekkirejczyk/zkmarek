from manim import DOWN, UP, MoveToTarget, rate_functions

from zkmarek.video.slides.common.credits import Credits as CommonCredits


class Credits(CommonCredits):
    def animate_in(self, scene):
        self.add_title("Idea and voice")
        self.add_credit("Marek Kirejczyk @zkmarek")
        self.add_title("Facts and sources")
        self.add_credit("How bad is it? github.com/marekkirejczyk/howbadisit")
        self.add_credit("Status as of 28 December 2026")
        self.add_title("Music from Udio AI music")
        self.group.generate_target()
        self.group.shift(5 * DOWN)
        self.group.target.shift(12 * UP)
        scene.play(MoveToTarget(self.group, run_time=8, rate_func=rate_functions.linear))
