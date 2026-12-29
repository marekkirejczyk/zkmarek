# Episode 8: AI Broke Cryptography, How Bad Is It Really?

**Status date:** January 2027. Facts come from
[howbadisit](https://github.com/marekkirejczyk/howbadisit), last checked on 2026-12-28.

**In one sentence:** there are many breakthroughs but one real problem, elliptic curves. We have
replacements because people prepared for quantum computers, and what remains is mostly the work of moving.

**Viewer:** uses a bank and maybe owns some crypto. Has read the headlines. Needs no maths.

**Feeling at the end:** informed and calm, with an honest idea of what nobody knows yet.

## The chain of ideas

Each step raises the question that the next one answers.

| # | Section | What the viewer learns | Question it leaves |
| --- | --- | --- | --- |
| 1 | The news | Weaknesses are real but unnamed. Most papers attack cut-down versions. | Which problem is real? |
| 2 | The basics | Three jobs. Ciphers and hashes are "mess"; key exchange and signatures need a structured puzzle, and structure is where shortcuts hide. | How do we judge the danger? |
| 3 | Two kinds of risk | Theoretical: do we know a safe algorithm? Operational: how far are we from using it? | Do we know one? |
| 4 | Plan B | Post-quantum work, started in 2016, uses different maths, so it helps against AI too. | Are we using it? |
| 5 | TLS | Encryption is fine, key exchange is mostly migrated, certificates are at zero with a 2027 plan. A few companies can update most of the web. | What if nobody can push an update? |
| 6 | Bitcoin | One thing to change. The hash shield. The hard part is agreement, and old coins. | What if upgrades are easy, but there is more to change? |
| 7 | Ethereum | Four things to change: accounts, validators, blobs, ZK proofs. Used to upgrades, has a target, no dates. | So how do they compare? |
| 8 | Scoreboard | Both risks for all three systems on one board. No red. | What did I get wrong before? |
| 9 | Myths | Six short corrections. | What now? |
| 10 | What happens next | Watch whether breakthroughs keep coming for half a year. Two paths. AI also speeds up design, code and formal verification. | |
| 11 | Summary | The answer to the title, and what to do. | |

## Points that need care

- **Which algorithm is broken is not public.** The link to elliptic curves is an inference by experts.
  The script says so, and says it before it builds on it.
- **Never spent means safer, not safe.** The public key is hidden behind a hash until the first signature.
  Taproot and very old Bitcoin outputs never had that shield. On Ethereum, signing in to an app
  with a wallet can reveal the key as well as sending a transaction.
- **"Easier" has two meanings.** Bitcoin is easier technically and harder socially. Ethereum is the reverse.
- **Harvest now, decrypt later** applies to key exchange, not to signatures.
- **"Galactic"** describes the quantum attack on lattices. The AES and SHA-256 results are real
  attacks on reduced versions, which is a different reason not to panic.
- **The half-year outlook is opinion.** The script marks it with "I think".

## Left out on purpose

Names of the proposed schemes (SHRINCS, leanSPHINCS, PQ Orbit), security-bit counts, the BLS12-381 and
BN254 preprints that nobody has confirmed, and the conjectures behind hash-based proof systems. They are
on the site for viewers who want more.
