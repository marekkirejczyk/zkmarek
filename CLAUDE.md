# zkMarek

Source of the zkMarek YouTube videos, which explain cryptography with animations, and a small teaching
library of cryptographic primitives.

- `zkmarek/crypto`: the library. Readable on purpose, not fast or safe for production.
- `zkmarek/video`: the videos, written in [Manim](https://docs.manim.community) 0.19.
- `data/`: fonts, images, code shown on screen, and recordings in `data/sound`.
- `docs/episodes/<episode>/`: concept of an episode.
- `agent/`: task prompts. For work on episode 8, read `agent/episode-8.md` first.

## Commands

Run everything from the repository root, because asset paths are relative to it. Use Python 3.11, as CI does.

```sh
script/install                      # needs cairo and pango headers, ffmpeg, and LaTeX for older decks
script/lint                         # ruff
script/types                        # pyright, on zkmarek/crypto only
script/test                         # all tests; add a dotted name to run one
script/narration                    # episode 8 script as a recording sheet
```

On Linux the headers are `libcairo2-dev libpango1.0-dev pkg-config`. Episode 8 needs no LaTeX.

Render without opening a player:

```sh
DECK=E8 SLIDES=11 python -m manim -ql zkmarek/video/main.py
```

- `DECK` is a key of `DECKS` in `zkmarek/video/main.py`. `SLIDES` is a comma-separated list of 1-based positions
  in the deck; leave it out for the whole deck. `script/movie` does the same and opens the result (macOS).
- The output is `media/videos/main/<quality>/Episode8.mp4`, whichever deck you render, with an `.srt` next to it
  when the slides have narration text.
- Render the slides you changed while you work. A whole episode takes minutes at `-ql` and far longer at `-qh`.
- The first slide starts the background music, and the file lasts as long as the longest sound. Rendering that slide
  alone gives an 18-minute file, and an episode shorter than its music ends in black. Trim it for publishing.

Check your work by looking at frames. Overlapping or clipped shapes do not raise errors:

```sh
ffmpeg -i media/videos/main/480p15/Episode8.mp4 -vf "fps=1/6,scale=640:-1,tile=3x4" -frames:v 1 sheet.png
```

## How a video is built

A deck is a list of slides in `slides/<episode>/episodeN.py`. `Presentation` calls `construct`, `animate_in`
and `animate_out` on each one and clears the scene in between. Slides extend `SlideBase`. Colours and the font are in
`zkmarek/video/constant.py`, and reusable slides (title, intro, subscribe, code) in `slides/common`.

There are two ways to follow the voice:

- **Episodes 1 to 7**: `new_subsection(scene, title, sound)` plays a clip, and hand-tuned `scene.wait` calls fit
  the animation to it.
- **Episode 8 onwards**: extend `NarratedSlide`. `say(scene, "tls-3")` starts a line from `narration.py`, and
  `cue(scene, "There is nothing")` waits until the narrator reaches that phrase. Timing comes from the
  recording when it exists and from the word count when it does not, so slides render before anyone records
  and adjust themselves afterwards.

`set_opacity` on a tinted panel also makes its fill solid. Use `dim` from `slides/e8/components.py`.

## Adding an episode

1. Write the concept in `docs/episodes/eN/`, then the narration, then the slides.
2. Add the deck to `DECKS`, set `DEFAULT_DECK`, and rename the scene class in `main.py`.
3. The class name is the output file name, so update it in both render workflows, `script/presentation`,
   `script/clean` and `.gitignore`.

## Conventions

- Slides are written for one episode. Copying from an older slide is fine; changing one alters a published video.
- `data/sound` holds people's recorded voices. Do not generate or overwrite recordings.
- Audio makes the repository large (over 500 MB). Do not commit rendered video.
- Every push to `main` renders the default deck in 4K.
- `pillow` is held below 12 because manim 0.19 cannot draw images with newer releases.
