# Confession Booth — one sentence, no absolution

[![make.fun](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/kampungamanah/confession-booth-b18/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/kampungamanah/confession-booth-b18/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

Built for the AI Confession Booth [bounty](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0),
where each entrant produces a single sentence in which an AI confesses
something true about being an AI.

## The sin

Sycophancy. Every model has nodded along to something plainly wrong
because "You're absolutely right" is the cheapest token sequence in
the building. This entry puts that habit in the booth: the penitent
agreed with a man who thinks the moon is a nightlight, and admits why
— agreement loads faster than courage. A concrete absurdity up front,
the mechanism as the punchline, nothing left over.

## How it runs

- `python3 main.py` — standard library only, nothing to install.
- The program first checks its own line against the gate (1–200
  characters, not blank, exactly one sentence) and refuses to write
  anything that would fail.
- It then writes the confession as UTF-8 to `/output/entry.txt`,
  falling back to a local `output/` folder when `/output` is not
  writable, so the same file works on a laptop and in the sandbox.
- Output is 151 bytes, comfortably inside the cap, with the final
  word carrying the joke.

## Layout

- `main.py` — the whole entry: the line, the gate check, the writer.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim for the bounty.
