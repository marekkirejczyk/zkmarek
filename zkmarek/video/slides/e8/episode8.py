from zkmarek.video.slides.common.intro import Intro
from zkmarek.video.slides.common.subscribe import Subscribe
from zkmarek.video.slides.common.title import TitleSlide
from zkmarek.video.slides.e8.basics import Basics
from zkmarek.video.slides.e8.bitcoin import Bitcoin
from zkmarek.video.slides.e8.credits import Credits
from zkmarek.video.slides.e8.ethereum import Ethereum
from zkmarek.video.slides.e8.future import Future
from zkmarek.video.slides.e8.myths import Myths
from zkmarek.video.slides.e8.news import News
from zkmarek.video.slides.e8.plan_b import PlanB
from zkmarek.video.slides.e8.risks import Risks
from zkmarek.video.slides.e8.scoreboard import Scoreboard
from zkmarek.video.slides.e8.summary import Summary
from zkmarek.video.slides.e8.tls import Tls

EPISODE8 = [
    Intro(sound="data/sound/episode3/slide0-0.mp3", background_sound="data/sound/e7/background.mp3"),
    TitleSlide("AI Broke Cryptography,", subtitle="How Bad Is It Really?", wait_time=1),
    News(),
    TitleSlide("The basics", wait_time=1),
    Basics(),
    TitleSlide("Two kinds of risk", wait_time=1),
    Risks(),
    TitleSlide("Plan B", wait_time=1),
    PlanB(),
    TitleSlide("TLS", subtitle="talking to your bank", wait_time=1),
    Tls(),
    TitleSlide("Bitcoin", subtitle="one thing to change", wait_time=1),
    Bitcoin(),
    TitleSlide("Ethereum", subtitle="four things to change", wait_time=1),
    Ethereum(),
    TitleSlide("The scoreboard", wait_time=1),
    Scoreboard(),
    TitleSlide("Myths", wait_time=1),
    Myths(),
    TitleSlide("What happens next?", wait_time=1),
    Future(),
    Summary(),
    Subscribe("data/sound/episode1/s28.wav"),
    Credits(),
]
