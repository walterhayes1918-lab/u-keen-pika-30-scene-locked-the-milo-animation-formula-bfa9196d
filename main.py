"""Scene-Locked: The Milo Animation Formula.

Writes the winning formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): the formula that makes AI animation video of Milo
the Orange Cat and the Rain Lantern hold character, sound and visual
quality scene after scene.

The formula is THE LANTERN LOCK: one immutable Milo block pasted word
for word into every prompt in every tool, and one number -- the
lantern's glow, 0 to 100 -- that only ever rises across scenes. Rain is
the constant; the glow is the change. The entry gives the prompt
template, the workflow, the tool chain with exact settings, and the
formula applied scene by scene, from the first rainy street to the
lantern's glow.
"""

import os

TEXT = """THE LANTERN LOCK -- the formula that holds Milo steady scene after scene.

Core idea: one immutable Milo block, pasted word for word into every
prompt in every tool, and one number -- the lantern's glow, 0 to 100 --
that only ever rises across scenes. Rain is the constant; the glow is
the change. A studio could hand this formula to a model and get the
same cat, the same rain, the same light, five scenes in a row.

THE MILO BLOCK (paste verbatim into every image and video prompt):
"Milo, a small orange tabby cat, short dense fur, amber eyes, white
chest patch, a small notch in his left ear, wet fur clinging in spikes,
tail low and curled. Warm storybook 3D animation, soft rim light, deep
teal-blue rainy night, cinematic depth of field."
Five details, same order, same words, every time. Short enough to
remember, exact enough to hold. Never rewrite the block to fix a scene
-- if a scene looks wrong, the scene's prompt is wrong, not the cat.

THE GLOW DIAL: scene 1 glow 0, scene 2 glow 20, scene 3 glow 55,
scene 4 glow 80, scene 5 glow 100. The number goes in the prompt every
time ("lantern glow 55%"), so no scene can drift brighter or darker
than its place in the story. The dial only rises. If two scenes share
a glow number, one of them is wrong.

THE THREE LOCKS:
1. Cat Lock -- the Milo block, verbatim, plus one reference still
   reused for every image-to-video pass and one seed (4217) for every
   still. The cat is born once, in scene 1, and photocopied after.
2. Light Lock -- one dominant light source per scene. Scene 1: the
   streetlamp. Scenes 2 to 5: the lantern. Everything else in frame is
   reflected light. One light source always reads as intentional, and
   it is the single rule that does the most for visual quality.
3. Sound Lock -- one rain bed, one music motif, one narrator voice,
   all fixed before scene 1 is generated and never swapped mid-film.

TOOL CHAIN (exact settings): Stills -- Midjourney v6, --ar 16:9
--style raw --seed 4217. Motion -- Kling 1.6 image-to-video, 5 s
clips, creativity 0.3, camera static or slow push-in only, never a
pan. Voice -- ElevenLabs, one narrator voice, stability 0.5, speed
1.0, -14 LUFS. Music -- one 60 s piano loop, 72 BPM, ducked 8 dB under
narration. SFX -- one rain loop, -18 LUFS, low-passed at 8 kHz;
thunder exactly once, in scene 3; a soft chime each time the glow
number jumps. Edit -- CapCut, 24 fps, 1920x1080, grade teal shadows
and warm highlights, +10 saturation on orange only, export H.264
12 Mbps.

WORKFLOW (per scene, in order, no skipping): 1. Write the scene card
-- shot, action, glow number, camera, sound. 2. Generate the still
from the Milo block plus the scene card, seed 4217. 3. Run the QC gate
below. 4. Animate with image-to-video at creativity 0.3. 5. Grade with
the same settings as every other scene. A scene ships only when its
gate passes; the next scene is not generated until then.

QC GATE (after each scene, before the next): ear notch visible, eyes
amber, glow number matches the dial, rain bed uninterrupted. Any fail
means regenerate that scene only -- never edit the Milo block, never
touch the seed, never change the grade to fix a scene.

SCENE BY SCENE -- Milo the Orange Cat and the Rain Lantern (5 scenes,
~8 s each, 40 s total):
1. The Rainy Street, glow 0 -- Milo alone under the streetlamp, rain
   hammering the cobbles, tail low. The lamp is the only warm thing in
   frame. Camera static. Sound: rain loud, no music yet.
2. The Puddle Lantern, glow 20 -- Milo finds a paper lantern floating
   unlit in a puddle and noses it. Slow push-in. The lantern is dark;
   the streetlamp still owns the light. Sound: rain steady, piano
   motif enters.
3. The First Spark, glow 55 -- Milo touches the lantern with one paw
   and it flickers alive. One distant thunder roll. The lantern now
   owns the light; the streetlamp dims in the grade. Sound: thunder
   once, then the chime.
4. The Walk Home, glow 80 -- Milo carries the lantern by its handle
   in his mouth, and the street warms as he passes, window by window.
   Camera slow push-in, same speed as scene 2. Sound: rain easing,
   piano full.
5. The Glow, glow 100 -- Milo home at the window, lantern hung, the
   whole street golden. Rain still falls, but the light wins. Hold the
   last frame 2 s. Sound: rain a whisper, piano resolves, chime once.

WHY IT HOLDS: the cat cannot drift because the block never changes.
The light cannot drift because the dial only rises. The sound cannot
drift because the bed is one loop. The story cannot drift because the
glow number is the story -- 0 to 100, rain giving way to light -- and
any frame that breaks the slope is a reshoot with a one-sentence fix:
move the number back onto the line.

COPY-PASTE SKELETON: "MILO BLOCK + [scene action] + lantern glow [N]%
+ camera [static / slow push-in] + sound [rain bed, chime if glow
jumps] --ar 16:9 --seed 4217."
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(path)


if __name__ == "__main__":
    main()
