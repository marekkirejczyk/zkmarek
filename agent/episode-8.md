# Episode 8: AI Broke Cryptography, How Bad Is It Really?

## Goal

Bring this episode to a state where Marek can record the voice and publish: a script that explains in
plain words how exposed TLS, Bitcoin and Ethereum are after the AI breakthroughs of late 2026, and
animations that follow it.

A first full version exists. Your run improves it: refresh the facts, act on Marek's feedback, or fit
the animation to new recordings, whichever the request asks for. With no specific request, refresh the facts.

## Why

People read that AI broke cryptography and cannot tell a real danger from a paper about a cut-down
cipher. The episode cuts through that noise for someone who has a bank account and maybe some crypto,
and no maths. It earns trust by saying clearly what is known, what is suspected and what nobody knows.

Marek reads the script aloud under his own name. A wrong number becomes his public mistake and cannot be
patched after publishing, so accuracy matters more than drama or completeness.

The situation changes weekly. A video cannot, so every status claim is tied to a date.

## Where things are

- `docs/episodes/e8/concept.md`: the chain of ideas, the points that need care, what was left out and why.
- `zkmarek/video/slides/e8/narration.py`: the whole voice script, line by line, with sources.
- `zkmarek/video/slides/e8/`: one file per section; `episode8.py` sets the order, `components.py` holds
  the shared shapes and colours, `scoreboard.py` holds a copy of the ratings.
- `data/sound/e8/<line id>.mp3`: recordings. Lines without one use an estimated duration.
- Facts: `data/state.json` and `rubric.json` in https://github.com/marekkirejczyk/howbadisit.
  The site is updated daily, and every bullet links its source.
- `CLAUDE.md`: how the video framework works and how to render.

## Rules

**Facts**

- Take status figures from `state.json`, and give the line its source URL. If you need a fact that the
  site does not have, open a primary source and cite that.
- Say what is uncertain. A bullet marked `"unverified": true` is left out, or introduced as unconfirmed.
  No affected algorithm has been named officially; elliptic curves are an expert inference until that changes.
- When a figure changes, change it everywhere: narration, on-screen text, `RATINGS` with `RATINGS_AS_OF`,
  the credits and the concept.
- State opinions about the future as Marek's opinion.

**Story**

- Start from the basics and let each step raise the question the next one answers. If a line needs an idea
  that has not been introduced, introduce it or cut the line.
- Keep these messages, because they are the reason for the episode:
  - many breakthroughs, one real problem;
  - theoretical risk and operational risk are different, and the theoretical one is what we cannot plan for;
  - post-quantum cryptography is the plan B that people had been building for years;
  - TLS is in a fairly good place because its migration started early;
  - Bitcoin has one thing to change but little practice at changing; Ethereum has four, and more practice;
  - an address that never signed anything is safer than one that did, and why;
  - in half a year we will know more: if breakthroughs keep coming, move to places where maths is not the
    issue, such as keys shared with your bank up front; if they slow down, the new algorithms should hold;
  - AI also speeds up research, implementation and formal verification;
  - the likely outcome is less dramatic than the news.
- Write for the ear: short sentences, everyday words, one idea per line, numbers a listener can hold.
  Explain a technical term when it first appears, or do without it.
- Tell viewers nothing that amounts to investment advice.

**Animation**

- Show what the voice says, when it says it: use `cue` with a phrase from the line, not a fixed wait.
- Keep on-screen text to a few words, at font size 24 or larger. The voice carries the detail.
- Look at rendered frames before you call a slide finished. Overlaps and clipped text do not raise errors.

**Working in the repository**

- Recordings are Marek's. Do not generate, replace or edit them. If you change the text of a line that
  has a recording, list its id so that he can record it again.
- Leave earlier episodes as they are.

## Done

- Every status claim matches `state.json` as of the date the episode states, and has a source.
- Someone who has not seen the earlier episodes can follow each step.
- `script/lint`, `script/types` and `script/test` pass, and the full `E8` deck renders.
- You have looked at frames from every slide you changed.
- Your final message says what changed, which lines need recording, and which decisions are Marek's.
