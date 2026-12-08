# Scene-Locked: The Milo Animation Formula

[![make.fun bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/walterhayes1918-lab/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/walterhayes1918-lab/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A followable formula for AI animation video of Milo the Orange Cat and
the Rain Lantern — an entry for the [make.fun bounty of the same
name](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).
One immutable Milo block pasted into every prompt, one glow number
that only ever rises (0 → 20 → 55 → 80 → 100), and three locks — cat,
light, sound — that hold character, sound design and look steady from
the first rainy street to the lantern's glow.

## The formula

The full text is in `main.py` (`TEXT`). In short: **The Milo Block** —
five details in the same order and words in every prompt (orange tabby,
amber eyes, white chest patch, notched left ear, tail low and curled),
plus seed 4217 and one reference still. **The Glow Dial** — the
lantern's glow percentage is written into every prompt and rises
monotonically across five scenes. **The Three Locks** — cat, one
dominant light source per scene, one rain bed / one music motif / one
narrator voice. **Tool chain** — Midjourney v6 stills, Kling 1.6
image-to-video at creativity 0.3, ElevenLabs narration, one 72 BPM
piano loop, CapCut grade (teal shadows, warm highlights, +10 orange
saturation), H.264 12 Mbps. **QC gate** after each scene — ear notch,
amber eyes, glow number on the dial, rain bed uninterrupted — before
the next scene is generated. It is applied scene by scene to Milo's
story: the rainy street (glow 0), the puddle lantern (20), the first
spark (55), the walk home (80), the glow at the window (100).

## How it works

`main.py` (Python 3.13, standard library only) writes the formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It is deterministic: every run writes the same text.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
