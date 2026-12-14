# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rsronihasan5/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rsronihasan5/u-jackxyz72-lock-the-character-lock-the-look-5384e976-entry/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for [Lock the Character, Lock the Look](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976) on make.fun.

## What it is

One reusable AI video formula (996 characters, six numbered steps) for
keeping the same animated character recognisable across scenes, shots,
expressions and poses, with one consistent voice and a polished finish:

1. **Sheet** — turnaround + 6 expressions + 4 poses; identity anchors
   (name, face, hair, outfit, palette hex, proportions, prop, style)
   locked verbatim.
2. **Every shot** — prompt template with slots for action/expression,
   place, camera, lighting, style, plus a negative prompt.
3. **Hold** — same seed, sheet as reference (LoRA/adapter if offered),
   fixed wardrobe/props/backgrounds, last-to-first frame matching.
4. **One voice** — fixed profile and clone/TTS settings, dialogue
   fitted to shot seconds, lip-sync, ambience/music/SFX rules.
5. **Finish** — deflicker, artifact fixes, 2x upscale, 24fps
   interpolation, one-palette grade, 1080p / -14 LUFS export.
6. **Fix** — troubleshooting checklist (drift, outfit change, flicker,
   voice shift, lip-sync) and a freeze-frame recognisability check.

## How it works

`main.py` (Python standard library only) validates the entry against
the 1000-character gate, then writes it atomically to
`/output/entry.txt`:

```sh
python3 main.py
# or: OUTPUT_DIR=/tmp/out python3 main.py
```

`CANDIDATES.md` records the seven drafted candidates and the
strict-judge comparison that picked the submitted formula.
