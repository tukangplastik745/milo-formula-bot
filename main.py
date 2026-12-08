#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the production formula for AI animation video of "Milo the Orange
Cat and the Rain Lantern" to /output/entry.txt. The formula is built to
hold character, sound and visual quality steady scene after scene:

- a verbatim MILO LOCK string repeated in every scene prompt, so the
  cat's design and proportions cannot drift between shots;
- a SOUND LOCK with named levels (rain -18dB, lantern hum 120Hz -24dB,
  one music-box waltz cue at 72bpm) carried under every scene;
- a seed-locked tool chain with concrete settings (Midjourney v6 stills,
  seed 4417, --ar 16:9 --style raw -> Runway Gen-4 video, 24fps, 5s per
  scene, motion 4, camera lock on -> Topaz 1080p -> DaVinci teal-orange
  grade, grain 12);
- five scenes, each with its camera move, light state and sound cue;
- a QC rule: frame 1 of every scene is checked against the seed and the
  reference sheet, and only a drifted scene is re-rendered.
"""

import os
import tempfile

ENTRY = (
    "MILO LOCK (repeat verbatim in every scene prompt): Milo, a small orange "
    "tabby with green eyes, a red scarf, and a brass lantern; same proportions, "
    "same scarf, same lantern, every shot. SOUND LOCK: steady rain -18dB, "
    "lantern hum 120Hz -24dB, one cue - soft music-box waltz, 72bpm - under "
    "every scene; no other voices. CHAIN: Midjourney v6 stills (seed 4417 "
    "locked, --ar 16:9 --style raw) > Runway Gen-4 video, 24fps, 5s per scene, "
    "motion 4, camera lock on > Topaz 1080p > DaVinci teal-orange grade, grain "
    "12. SCENES: 1 Rainy street, slow dolly-in, Milo under awning, lantern "
    "unlit, rain loud. 2 Alley, low tracking shot, Milo pads past puddles, "
    "lantern flickers on. 3 Market stall, static wide, Milo trades a fish for "
    "oil, hum rises. 4 Bridge, crane-up, lantern glow spreads over the river, "
    "waltz swells. 5 Lantern glow, slow push-in, Milo lifts the lantern, whole "
    "street gold, rain softens. QC: seed + reference sheet checked frame 1 of "
    "every scene; any drift re-renders that scene only."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts UTF-8 text of 1 to 1000
    # characters that is not only white space. Refuse to write anything
    # else, so a bad edit fails loudly here instead of scoring 0 there.
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-1000 character gate")
    ENTRY.encode("utf-8")  # raises if the text is not encodable as UTF-8

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: temp file in the same directory, made world-readable
    # (0644) before the rename so the grader, running as another user, can
    # read the result; the rename then swaps it in with no partial state.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
