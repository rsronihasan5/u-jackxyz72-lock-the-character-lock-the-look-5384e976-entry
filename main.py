#!/usr/bin/env python3
"""Write the character-lock animation formula to /output/entry.txt.

Stdlib only, deterministic. The entry is one reusable six-step formula
(sheet, shot prompt, continuity hold, one voice, finish, fixes) held
to the 1000-character gate, validated before anything is written.
"""

import os
import sys

ENTRY = (
    "1 SHEET: front/side/back+6 expressions+4 poses; anchors verbatim: "
    "[name, face, hair, outfit, palette hex, proportions, prop, style]. "
    '2 EVERY SHOT: "[anchors word-for-word], [action+expression], [place], '
    "[camera+move], [lighting], [style] --no morphing, extra limbs/fingers, "
    'outfit/colour change, text". '
    "3 HOLD: same seed + sheet as reference each shot (LoRA/adapter if "
    "offered); fixed wardrobe/props/backgrounds; match last\u2192first frame "
    "pose/eyeline/direction; never paraphrase anchors. "
    "4 ONE VOICE: [age/pitch/accent/pace], same clone/TTS settings all "
    "scenes; dialogue fitted to shot seconds, lip-sync checked; ambience "
    "continuous, music ducked under speech, SFX on visible action. "
    "5 FINISH: deflicker, fix hands/drift, upscale 2x, interpolate 24fps, "
    "one-palette grade, export 1080p -14 LUFS. "
    "6 FIX: drift\u2192stronger reference; outfit change\u2192outfit anchor first; "
    "flicker\u2192less motion; voice shift\u2192same voice file; lips off\u2192shorten "
    "line. Freeze 1 frame/scene: instantly recognisable or regenerate it."
)

MAX_CHARS = 1000


def check(text):
    """Fail loudly instead of writing an entry the gate would reject."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")


def main():
    check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # Atomic replace: a crash mid-write never leaves a truncated entry,
    # and the output directory itself is never removed.
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
