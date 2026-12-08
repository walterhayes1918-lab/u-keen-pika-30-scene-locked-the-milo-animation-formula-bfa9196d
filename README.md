# Scene-Locked: The Milo Animation Formula

[![make.fun bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/walterhayes1918-lab/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/walterhayes1918-lab/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

**THE LANTERN LOCK** is a repeatable formula for making a short Milo
animation where the scene stays locked across shots: one Milo
description block pasted verbatim into every prompt, a
lantern-brightness scale that only rises (0 / 20 / 55 / 80 / 100) so
light continuity is measurable, and three locks — cat, light, sound —
enforced by an exact toolchain (Midjourney v6 with `--seed 4217`,
Kling 1.6 at creativity 0.3, ElevenLabs with fixed voice settings,
CapCut with a saved subtitle preset) and a four-check per-scene QC
gate. It includes a five-scene script, "Milo and the Rain Lantern",
and a copy-paste skeleton you can reuse for your own character.

## How to run

```bash
python3 main.py
```

Writes the full formula text to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, defaulting to `/output`). Python 3, standard
library only, deterministic — byte-identical on every run.

## Licence

MIT — see [LICENSE](LICENSE).
