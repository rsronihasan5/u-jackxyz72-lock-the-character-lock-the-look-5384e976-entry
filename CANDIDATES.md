# Candidates — Lock the Character, Lock the Look

## Candidate 1 (1027 chars, 142 words)

1) REFERENCE SHEET first: front/side/back/¾ + 6 expressions + 4 poses of [NAME]; lock anchors verbatim: [face shape, hair style+colour, outfit, palette hex, proportions e.g. 3 heads tall, signature prop]. 2) SHOT TEMPLATE every scene: "[anchors verbatim], [action+expression], [place], [camera:35mm eye-level, slow push-in], [lighting], [style:flat 2D, bold outline], --no extra limbs, outfit change, new colours, text". 3) CONTINUITY: same seed, sheet as reference image (LoRA/adapter if supported), never re-describe from memory; wardrobe/props/background palette fixed; match last frame→next first frame. 4) VOICE/SOUND: one voice profile [age, pitch, accent, pace], same TTS/clone every line, dialogue timed to mouth, lip-sync pass; ambience bed -24dB, music ducked under speech, SFX on action beats only. 5) FINISH: upscale 2x, interpolate to 24fps, fix flicker/extra fingers/drift, export 1080p H.264, loudness -14 LUFS. 6) CHECK: pause any frame—is it unmistakably [NAME]? If not, regenerate that shot, never ship drift.

## Candidate 2 (1021 chars, 138 words)

LOCK BLOCK (paste verbatim in every prompt): "[NAME], [age], [face], [hair], [outfit+colours hex], [proportions], [signature item], flat 2D animation, bold outlines". 1) Build a reference sheet: front/side/back, smile/frown/surprise, walk/wave/sit; feed it as character reference (seed fixed, LoRA/adapter if available) for every shot. 2) Shot prompt: LOCK BLOCK + [action/expression] + [setting] + [camera move] + [lighting] + negative: "different face, outfit change, extra fingers, morphing, text". 3) Continuity: same wardrobe/props/palette/background style; end each shot on a pose the next begins from; check first/last frames side by side. 4) Sound: one recorded/cloned voice, fixed pitch+pace+accent; write dialogue to shot length, lip-sync, ambience+music under dialogue (-18dB), SFX synced to visible action. 5) Polish: denoise, deflicker, upscale 2x, interpolate 24fps, colour-match shots, export 1080p/-14 LUFS. Fix drift by re-rolling the shot with stronger reference weight, never by editing the lock block.

## Candidate 3 (1028 chars, 151 words)

FOR FIRST-TIMERS: 1) Invent [NAME] once: write 8 anchors—face, hair, skin, outfit, 3 palette colours (hex), height in heads, signature prop, art style—and draw/generate a reference sheet (front, side, back, 6 expressions). 2) Every shot prompt = anchors word-for-word + [action] + [place] + [camera: wide/medium/close, move] + [light] + "--no outfit change, extra limbs, face morph, text". Attach the sheet as reference, lock the seed, use character LoRA/adapter if your tool has one. 3) Keep wardrobe, props and backgrounds from a fixed list; cut on matching poses. 4) Voice: pick ONE voice (record or clone: age/pitch/accent/pace noted), use it for all lines; time lines to shots, lip-sync, keep music/ambience low under speech, add SFX only where action is seen. 5) Finish: upscale, smooth to 24fps, remove flicker/artifacts, export 1080p, -14 LUFS. 6) Troubleshoot: face drifts→raise reference strength; outfit changes→repeat outfit anchor first; voice shifts→reuse same voice file/settings; flicker→lower motion, deflicker.

## Candidate 4 (1002 chars, 123 words)

THE LOCK: character bible before scene 1—reference sheet (turnaround + expressions + poses) and anchors: [face/hair/outfit/palette-hex/proportions/prop], pasted verbatim into every prompt; seed fixed; sheet attached as reference (LoRA/adapter where supported). SHOT FORMULA: anchors + [expression/action] + [location] + [shot size/camera move] + [lighting/mood] + [style] + negative [morphing, extra fingers, wardrobe change, new character, text]. CONTINUITY: fixed wardrobe/props/backgrounds, palette swatches reused, transitions match pose/eyeline/screen direction. SOUND: single voice profile [age/pitch/accent/pace/energy] from one TTS/clone; dialogue written per shot, lip-sync checked frame by frame; ambience continuous across cuts, music ducked -18dB under lines, SFX tied to visible hits/steps/doors. FINISH: artifact/flicker cleanup, 2x upscale, 24fps interpolation, colour grade, 1080p H.264, -14 LUFS. QC: freeze 1 frame/scene—same face, outfit, voice? Any 'no' = regenerate that shot only.

## Candidate 5 (916 chars, 115 words)

1 SHEET: turnaround+6 expressions+4 poses; anchors locked verbatim: [name, face, hair, outfit, palette hex, proportions, prop, style]. 2 PROMPT/SHOT: "[anchors], [action+expression], [place], [camera+move], [lighting], [style] --no morph, extra limbs/fingers, outfit/colour change, text". 3 HOLD: same seed + sheet as reference image every shot (LoRA/adapter if offered); fixed wardrobe/props/backgrounds; last-frame→first-frame pose match; never paraphrase anchors. 4 VOICE: one profile [age/pitch/accent/pace], same clone/TTS settings all scenes; dialogue fitted to shot seconds, lip-sync pass; ambience bed continuous, music ducked under speech, SFX on visible action. 5 FINISH: deflicker, fix hands/drift, upscale 2x, interpolate 24fps, grade to one palette, export 1080p H.264 -14 LUFS. 6 FIX: drift→stronger reference; flicker→less motion; voice shift→same voice file; lip mismatch→re-time line, shorten words.

## Candidate 6 (856 chars, 121 words)

Start with the character, not the story: 1) Reference sheet—front/side/back, expressions, poses—plus written anchors [face, hair, outfit, colours, proportions, signature prop] copied word-for-word into every prompt. 2) Shot template: anchors + [action] + [setting] + [camera] + [lighting] + [style] + negative prompt [changed face/outfit, extra limbs, text]. Same seed, sheet as reference, LoRA/adapter if supported; wardrobe, props, backgrounds and palette never improvised; match poses across cuts. 3) One voice for the whole film: note age, pitch, accent, pace; same clone/TTS; dialogue timed and lip-synced; ambience and music under speech, SFX matched to action. 4) Polish: upscale, interpolate, deflicker, fix artifacts, export 1080p. 5) Final check every shot against the sheet; regenerate any shot where the character is not instantly recognisable.

## Candidate 7 (996 chars, 121 words)

1 SHEET: front/side/back+6 expressions+4 poses; anchors verbatim: [name, face, hair, outfit, palette hex, proportions, prop, style]. 2 EVERY SHOT: "[anchors word-for-word], [action+expression], [place], [camera+move], [lighting], [style] --no morphing, extra limbs/fingers, outfit/colour change, text". 3 HOLD: same seed + sheet as reference each shot (LoRA/adapter if offered); fixed wardrobe/props/backgrounds; match last→first frame pose/eyeline/direction; never paraphrase anchors. 4 ONE VOICE: [age/pitch/accent/pace], same clone/TTS settings all scenes; dialogue fitted to shot seconds, lip-sync checked; ambience continuous, music ducked under speech, SFX on visible action. 5 FINISH: deflicker, fix hands/drift, upscale 2x, interpolate 24fps, one-palette grade, export 1080p -14 LUFS. 6 FIX: drift→stronger reference; outfit change→outfit anchor first; flicker→less motion; voice shift→same voice file; lips off→shorten line. Freeze 1 frame/scene: instantly recognisable or regenerate it.

## Strict-judge verdict (criteria in published order)

1. On-subject, character + sound + finish all present: B6 is thinnest
   (856 chars, no export/loudness numbers, weak troubleshooting).
   B1/B2/B3 as drafted exceed the 1000-char gate (1027/1021/1028).
2. Character consistency (sheet, anchors, seed/reference/LoRA,
   wardrobe/props/backgrounds, transitions): B7/B5/B4 cover all;
   B7 adds eyeline/screen-direction matching.
3. Sound (voice profile, timing, lip-sync, ambience/music/SFX):
   B7/B4 strongest — one profile, dialogue fitted to shot seconds,
   music ducked, SFX on visible action; B5 close.
4. Visual quality (upscale, interpolation, artifact/flicker, export):
   B7/B5 name deflicker, hand/drift fixes, 2x, 24fps, 1080p, -14 LUFS.
5. Reusability/clarity (shot template slots, negative, checklist):
   B7's numbered steps + FIX checklist (drift/outfit/flicker/voice/
   lips) + freeze-frame test beats B4's QC-only ending and B5's
   shorter fix list; B3's checklist is good but over the gate.

WINNER: candidate 7 (996 chars) — densest complete coverage under
the gate, every criterion answered with a checkable rule.
