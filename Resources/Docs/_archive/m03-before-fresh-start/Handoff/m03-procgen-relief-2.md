# Handoff: M03 procgen relief, part 2 (C3 features, directional schema, faster loops)

Written 2026-11-19 by the session that ran the first build waves. The author has gone to bed. Work through the steps below without them, and stop where a step needs their decision.

## Read first
- `Resources/Docs/Handoff/m03-procgen-relief.md` (the original brief: goal, constraints, the held-out windows rule).
- `Resources/Schemas/landforms/relief/c3-features.md` (the first-pass C3 feature survey, with the proposed directional rows and their numbers).
- Cards: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief*.md` (parent and `--research` `--schema` `--generator` `--erosion` `--tune`).
- `Tools/data/relief_out/log.md` (tune iterations 1 to 13; the tune was stopped).
- Memory: `feedback_look-before-verifying-terrain.md`, `feedback_no-fudge-dials.md`, `feedback_dont-drift-into-dial-loops.md`.

## Where things stand
- The generator (`Tools/relief/generator.py`) gives **two identical straight parallel ridges**. The author rejected it. The cause: `Tools/forces` is a 2D section stretched north, and a thrust repeats the hard layer. The schema passed anyway, because it had no row that sees direction or change along the ridge.
- Tune: stopped. Generator and erosion cards: ready-to-test (not verified).
- **New author instructions (2026-11-19):**
  1. Make directional differentials part of the feature schema.
  2. Examine C3 thoroughly, including the curvature of drainage at the floor and the neighbours' influence (the 12 x 12 km ring around C3, with held-out window A plus a 500 m buffer masked).
  3. Always compare images before presenting.
  4. Make all three cycles faster: generate-check (40 m preview, cached base, batched variants with one picture per batch), the round trip to the author (side-by-side within minutes), and tests (a fast subset for iterating, the full run at the end).
  5. Compare **stacked** cross-sections (several E-W and N-S rows), not only the middle one.

## Done in part 1 of this step
- `Tools/relief/c3_features.py` (run `cd Tools && .venv/Scripts/python.exe -m relief.c3_features`, about 16 s). It writes figures 1 to 8, `c3_numbers.json` and `ring_numbers.json` to `Tools/data/relief_out/c3_features/`; 480 px views are in `view/`.
- Measure scripts saved in `Tools/relief/survey_scratch/` (`nums.py`, `ring_nums.py`, `bend.py`, `views.py`); their outputs are quoted in the survey doc.
- Looked at, before the image limit: the C3 hillshades (315 and 45), the cliff contours, channels, plan curvature, slope, and the C3 stacked E-W and N-S sections.
- **Not looked at:** `ring_hs`, `ring_contours`, `ring_streams`, `sec_gen`, `secns_gen`, `c3_hs_135`, `c3_hs_225`, `c3_prof_curv`. The image-read hook (`guard-images.cjs`) blocks after 15 images per session, and subagents count toward the same limit. A fresh session resets it, so **budget about 15 image reads**: use combined side-by-sides.

## Next steps, in order
1. **Look at the unviewed images** (at most about 6 reads) and correct the ring section of `c3-features.md`. It is marked `unverified` until then. Add a short "neighbour influences" picture (Mermaid cause and effect: N/E inflow, then trunk river, then flat floor and apron toe; ridge, then divide, then the north-flowing west river).
2. **Fold the directional rows into `Tools/relief/schema.py`**:
   - across/along strike semivariance ratio;
   - E-W profile repeat at 2 and 3 km;
   - flat-floor share and flat width per N/middle/S third;
   - trunk river angle to strike;
   - tributary angle near the trunk versus far from it;
   - slope median by W/middle/E third;
   - a traced crest's height and position change along strike.
   
   Each row gets a range from the five 3 x 3 km C3 sub-windows (some rows need the whole 4 km window; say which). Show that each row passes C3 and fails the smooth, noise and comb fields, generator Seed 42 and iteration 10 (the separation test in `schema.py`). Write rows that don't separate in the survey doc; don't keep them as rows. **No new dials are tuned here.**
3. **Faster cycles:**
   - the 40 m preview path and a cached base in the generator/check loop;
   - a batch runner that scores N variants in one process and writes one contact-sheet JPEG (at most 480 px, under 60 KB, PNG beside it), with stacked sections;
   - pytest markers: `fast` (under about 20 s) versus full.
   
   Stacked E-W and N-S sections go in every compare picture (`sections_compare` in `c3_features.py` already does this).
4. **Stop and ask the author** before rebuilding the generator base. It needs a base that changes along strike: one main ridge whose strike bends (about 15 deg in the north, turning SSW) and that plunges south about 300 m over 11 km, with no thrust copy. That design choice is theirs (CLAUDE.md "never guess"). Prepare 2 or 3 concrete options as a short picture and table in `Resources/Docs/Explainers/`, each scored on the new directional rows, and put them to the author with AskUserQuestion (recommended option first).
5. Update the cards:
   - add a Build/Test note on `--schema` (new rows; it returns to `ready-to-test` because its requirements changed);
   - add a note on the parent card.
   
   Don't set anything to `verified`.

## Constraints (unchanged)
- Never open held-out data: `check.json` and windows A, C2, C4, C5 and C6. `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` must print nothing (it was clean at handoff).
- Seed is the only terrain randomness. No GPL code reuse. No commits. Leave other sessions' files alone (the git status shows many files modified by earlier sessions).
- Announce runs over 1 minute. Stop after 2 failed fixes. If 3 iterations show no visible improvement, stop and recommend a new approach.
- Compare images before presenting anything. Look and feel is the author's call.
- Python: `Tools/.venv/Scripts/python.exe`. DEM: `Tools/data/grampians_clip_dem10m.tif` (EPSG:3111, 10 m).
- Docs are for the author: a plain summary of about 10 lines first, pictures where the visual rules apply, and `unverified` on any claim you didn't check.
