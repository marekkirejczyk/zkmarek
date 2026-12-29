"""Visual vocabulary shared by the slides of episode 8."""
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    RoundedRectangle,
    Text,
    Transform,
    VGroup,
    VMobject,
)

from zkmarek.video.constant import (
    HIGHLIGHT_COLOR,
    PRIMARY_COLOR,
    PRIMARY_FONT,
    SECONDARY_COLOR,
)
from zkmarek.video.slides.common.narrated_slide import NarratedSlide
from zkmarek.video.slides.e8.narration import NARRATION

GREEN = HIGHLIGHT_COLOR
YELLOW = "#FFC53D"
RED = SECONDARY_COLOR
MUTED = "#7C8DB5"


class Episode8Slide(NarratedSlide):
    narration = NARRATION

    def heading(self, text: str) -> Text:
        return label(text, size=40).to_edge(UP)


def label(text: str, size: float = 28, color: str = PRIMARY_COLOR) -> Text:
    return Text(text, font=PRIMARY_FONT, font_size=size, color=color, line_spacing=0.8)


def panel(
    text: str,
    color: str = PRIMARY_COLOR,
    width: float = 3.6,
    height: float = 1.2,
    size: float = 26,
    detail: str = "",
) -> VGroup:
    """A tinted rounded box with a caption and an optional smaller second line."""
    box = RoundedRectangle(
        width=width, height=height, corner_radius=0.2, color=color, fill_opacity=0.15, stroke_width=2
    )
    content = VGroup(label(text, size=size, color=color))
    if detail:
        content.add(label(detail, size=size * 0.75, color=MUTED))
    content.arrange(DOWN, buff=0.15)
    if content.width > width - 0.3:
        content.scale_to_fit_width(width - 0.3)
    return VGroup(box, content.move_to(box))


def dim(mobject: VMobject, opacity: float = 0.3):
    """Animation that fades a shape towards the background. `set_opacity` would fill tinted panels solid."""
    target = mobject.copy()
    for part in target.family_members_with_points():
        part.set_fill(opacity=part.get_fill_opacity() * opacity)
        part.set_stroke(opacity=part.get_stroke_opacity() * opacity)
    return Transform(mobject, target)


def light(color: str, radius: float = 0.17) -> Circle:
    return Circle(radius=radius, color=color, fill_opacity=1, stroke_width=0)


def progress_bar(fraction: float, color: str, width: float = 8.0, height: float = 0.55) -> VGroup:
    track = RoundedRectangle(
        width=width, height=height, corner_radius=height / 2, color=MUTED, fill_opacity=0.15, stroke_width=1.5
    )
    filled = RoundedRectangle(
        width=max(width * fraction, height), height=height, corner_radius=height / 2,
        color=color, fill_opacity=0.8, stroke_width=0,
    ).align_to(track, LEFT)
    return VGroup(track, filled)


def bullet(color: str, text: str, size: float = 28) -> VGroup:
    return VGroup(light(color), label(text, size=size)).arrange(RIGHT, buff=0.3)
