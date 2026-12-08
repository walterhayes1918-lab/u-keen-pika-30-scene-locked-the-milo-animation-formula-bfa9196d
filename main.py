#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the full formula text to entry.txt in the output directory.
Deterministic, standard library only, byte-identical across runs.
"""

import os

FORMULA = """\
THE LANTERN LOCK
A repeatable formula for a short Milo animation where the scene
stays locked from shot to shot — same cat, same room, same light,
every time.

THE ONE IDEA
AI video forgets. Shot two is never quite shot one: the cat gains a
stripe, the lamp moves, the room turns blue. The Lantern Lock fixes
that with two anchors that never change:
  1. One Milo description block, pasted word-for-word into every
     prompt of every scene. Never paraphrased, never shortened.
  2. A lantern-brightness scale that only rises — 0, 20, 55, 80,
     100 — so light continuity is a number you can check, not a
     feeling you have to guess at.
If the cat block is identical and the brightness step is right,
the scene reads as the same place at a later moment. That is the
whole trick. Everything below is how to enforce it.

LOCK 1 — THE CAT LOCK
This block is the character. Paste it verbatim at the front of
every image prompt and every video prompt, in every scene:

  "Milo, a small grey tabby kitten with a white sock on his
  front-left paw, amber eyes, a red collar with a small brass
  bell, and a nick in his right ear, 2D storybook animation,
  soft gouache shading, warm amber and slate-blue palette"

Rules:
  - Never edit the block mid-film. A "better" wording in scene 3
    is a different cat in scene 3.
  - Fixed seed on every still: --seed 4217. The seed plus the
    verbatim block is what keeps the stripes in the same places.
  - One action per shot. "Milo sits" or "Milo leaps" — never
    "Milo sits then leaps then turns". Two actions in one prompt
    is where the extra leg appears.

LOCK 2 — THE LIGHT LOCK
The lantern is the clock of the film. Its brightness is set per
scene from this scale, and it only ever goes up:
  Scene 1: brightness 0   — lantern unlit, cold blue-grey room
  Scene 2: brightness 20  — a pilot glow, first warm edge on fur
  Scene 3: brightness 55  — half-lit, amber pool around the cat
  Scene 4: brightness 80  — warm room, blue only at the window
  Scene 5: brightness 100 — full glow, rain outside, gold inside
Write the step into the prompt as a phrase, e.g. "paper lantern at
55 percent brightness, amber pool of light around the cat, slate
blue shadows at the edges". Same palette words every scene:
"warm amber and slate-blue palette" is already in the cat block —
that is deliberate, it holds the colour grade even when the
brightness step changes.

LOCK 3 — THE SOUND LOCK
Same voice, same music bed, same subtitle style, every scene:
  - Narration: one fixed ElevenLabs voice, stability 0.55,
    similarity 0.80, style 0.15, for all five lines. Record all
    five lines in one session so the room tone matches.
  - Music: one piano-and-rain loop, -18 dB under the voice,
    never swapped, never re-mixed between scenes.
  - Subtitles: CapCut, one saved style — rounded font, white
    text, soft dark outline, bottom-centre, max 6 words on
    screen, 0.4 s fade in. Save it as a preset and reuse it;
    hand-placing subtitles is how scene 4 ends up a different
    size from scene 3.

THE TOOLCHAIN (exact settings, do not improvise)
  Stills:  Midjourney v6, aspect --ar 16:9, --seed 4217,
           --style raw. One approved still per scene before any
           motion is generated. Motion from a bad still is just
           a bad still that moves.
  Motion:  Kling 1.6, image-to-video from the approved still,
           creativity 0.3, camera movement off (or one slow push
           in at speed 1). Creativity above 0.4 is where Milo
           grows a second bell. Five seconds per shot; trim to
           four in the edit, the last second is where morphing
           hides.
  Voice:   ElevenLabs, settings above, one session, all lines.
  Edit:    CapCut, 1080p, cuts on the narration beats, subtitle
           preset applied, music at -18 dB, export H.264.

THE PER-SCENE QC GATE (run it before moving on)
A shot is approved only if all four checks pass:
  [ ] Cat check — white sock on the front-LEFT paw, nick in the
      right ear, red collar, brass bell, amber eyes. Any detail
      missing or mirrored: reject.
  [ ] Light check — brightness matches the scene's scale step.
      Scene 3 must be visibly brighter than scene 2 and dimmer
      than scene 4. If you cannot tell which is which side by
      side: reject.
  [ ] Room check — no new objects. The lantern, the window, the
      cushion are the set. A surprise bookshelf in scene 4:
      reject.
  [ ] Motion check — no morphing in the first four seconds:
      paws stay paws, bell stays one bell. Reject.
Rejecting means re-rolling that one shot with the identical
prompt and seed, not "fixing" the prompt. Expect 2-4 rolls per
scene. Budget for it; it is the formula working, not failing.

THE 5-SCENE SCRIPT — "Milo and the Rain Lantern"
Total runtime about 25 seconds. One narration line per scene.
  Scene 1 (brightness 0): Rain on the window, dark room. Milo
    sits by the unlit paper lantern, watching it.
    Narration: "The rain came, and the lantern went out."
  Scene 2 (brightness 20): Milo nudges the lantern with his
    nose. A pilot glow answers from inside.
    Narration: "Milo asked it nicely."
  Scene 3 (brightness 55): Half-lit room. Milo circles the
    lantern once, tail high, bell catching the light.
    Narration: "It remembered how to be warm."
  Scene 4 (brightness 80): Milo curls on the cushion in the
    amber pool, rain still falling outside the blue window.
    Narration: "Outside, the storm. Inside, a small sun."
  Scene 5 (brightness 100): Full glow. Milo asleep, one paw
    over his eyes, lantern steady beside him.
    Narration: "Goodnight, Milo. The light stays."

COPY-PASTE SKELETON (reuse it for your own character)
Replace the bracketed parts once, then never touch them again.

  CHARACTER BLOCK (paste verbatim into every prompt):
  "[NAME], a [size] [colour/pattern] [species] with [one
  asymmetric marking], [eye colour] eyes, wearing [one fixed
  accessory], [art style], [shading style], [two-colour
  palette] palette"

  PER-SCENE PROMPT:
  [CHARACTER BLOCK], [one action only], [the one prop] at
  [0/20/55/80/100] percent brightness, [where the light pool
  falls], [what stays in shadow] --ar 16:9 --seed [your seed]
  --style raw

  WORKFLOW:
  1. Lock the character block and seed. Write them down.
  2. Set the brightness scale: five steps, rising only.
  3. Generate one still per scene; pass the cat/light/room
     checks before animating anything.
  4. Animate at creativity 0.3, camera locked, 5 s shots.
  5. Voice in one session, one voice, fixed settings.
  6. Assemble with one subtitle preset and one music level.
  7. Any shot that fails a check gets re-rolled with the same
     prompt — never edited into compliance.

WHEN A SHOT KEEPS FAILING (troubleshooting, in order)
  - The sock keeps landing on the wrong paw: you are describing
    the scene from the cat's point of view in one prompt and the
    camera's in another. Pick camera-left in the block and never
    flip the shot horizontally to "fix" it — flipping also moves
    the ear nick and the window.
  - Brightness steps blur together: your scene phrases are too
    close. Widen the words, not the numbers — scene 2 is "a pilot
    glow, mostly shadow", scene 4 is "warm room, blue only at
    the window". The number is for you; the phrase is for the
    model.
  - The bell multiplies during motion: creativity is too high or
    the shot is too long. Drop to 0.25 and trim to three
    seconds; a still bell at 0.3 beats a morphing bell at 0.5.
  - A new object keeps appearing: name the set once in every
    prompt — "only a paper lantern, a window, and a cushion in
    the room". Models fill empty rooms; a named set leaves them
    nothing to invent.
  - Five rolls, still wrong: the action is too hard for the
    shot. Simplify the action ("Milo sits" instead of "Milo
    leaps and twists") rather than loosening any lock.

WHY IT WORKS
Continuity is not a vibe, it is two numbers and a paragraph: the
verbatim block holds the character, the seed holds the rendering,
and the brightness scale holds the light. Hold those three still
and the audience believes the room. Change any one of them and
you are making five short films that happen to share a cat.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
