# Handoff: relief generator part 11, finish step 2 (Seed 42)

The author said "continue with step 2 in another session". Step 2 (the crest's bend, read north-up over the window 0.2 to 3.2 km N) now passes every gate rule. It still needs the **author's sign-off on its look**: the gate requires sign-off on relief steps 1 to 4 before anything later (memory `feedback_gate-base-steps.md`). This session closes step 2 and, only after sign-off, opens step 3.

## Ground rules from the last session (the author is frustrated; read these first)
- Memory `feedback_build-the-described-model.md`:
  - When the author describes a shape, build exactly that and fit Seed 42 to the reference.
  - Don't patch old noise, and don't fit the average of many draws.
  - Show Seed 42 before and after.
  - Don't ask about granular tuning details; ask only real design forks.
- Seed 42 only (`feedback_one-seed-until-it-works.md`). No fudge dials: dials are read from C3 or marked [PH] (`feedback_no-fudge-dials.md`).
- Look at the picture before you claim anything (`feedback_look-before-verifying-terrain.md`). Map each phrase of the author's picture review to a feature (`feedback_map-review-to-picture.md`).
- If two attempts stall, say so and propose a different approach (`feedback_dont-drift-into-dial-loops.md`).
- Never open `check.json` or windows A, C2, C4, C5, C6. At the end, `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` must print nothing.
- Image reads: at most 15 per session, keep 5 for the end. JPEGs at most 480 px wide and under 60 KB (`ridges.pictures.jpeg480`). Check picture layout in code before reading it.
- No commits. Card `status:` stays `ready-to-test`. Announce runs over about a minute. End with the checks you ran and their output.

## Read first
- The card `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--generator.md`. Read the part 10 Build notes in full, to the end. Its last section is "Part 10, continued: crest as a sine wave, Seed 42 within 10 %".
- `Resources/Docs/Explainers/m03-relief9-step-gates.md` (approved rules) and `m03-relief10-cliff-range.md`.
- The code:
  - `Tools/relief/generator.py`: `bend`, `crest_line`, `_wave`, `_swings` and `joints`; dials `crest_bearing_deg`, `swing_half_m`, `swing_lo_m`, `swing_hi_m`, `crest_bump_m` and `crest_bump_len_m`.
  - `Tools/relief/steps.py`: `step2`, `swing_var`, `WAVE_SPLIT` and gate step 2.
  - `Tools/relief/tests/test_generator.py`.

## State now (2026-11-20)
- **The crest model:**
  - straight bearing 7.8 deg;
  - a sine along it with 800 m half-waves alternating east and west, each swing its own height drawn between 33 and 63 m (stream (seed, 12));
  - 30 m / 300 m bumps on top (stream (seed, 13));
  - swings plus bumps have their own line fit over the window taken off.
  - All dials are read from C3; none is fitted to Seed 42.
- **Seed 42 against C3:**

  | Measure | Off C3 |
  |---|---|
  | bearing | −1.5 % |
  | wiggle | −8.3 % |
  | wave repeat | 0 % |
  | biggest swing | −2.0 % |
  | swing size variation | +2.3 % |
  | bumps | −5.4 % |

- **Gate:** `python -m relief.steps 1 2` passes every rule.
- **pytest:** 51 passed, 6 failed, 3 xfailed. The 6 are the known strike test, four step-3 rules and step-4 crest sharpness.
- **Joints:** their bearing is now smoothed over 200 m, so the bumps don't turn them (the weak-zones test passes).
- **Picture:** `Resources/Docs/Visuals/m03-relief10-crest-sine.jpg` shows step 2 and step 3 hillshades beside C3, plus both crest lines with the line taken off. Its last layout fixes were checked in code only, not by eye.
- **Flagged, not resolved:**
  1. The fit holds only near 800 m. At 780 or 820 m Seed 42 is off by 30 to 39 %.
  2. Seed 42's swing tips fall at different places from C3's (about 1.1 and 2.6 km N against 0.7, 1.5 and 2.2).
  3. There are faint east-west streaks on step 2's west side.
  4. `Tools/relief/survey_scratch/base_options.py` still reads the removed `wander_m`.

## Do
1. Re-run `python -m relief.steps 1 2` and confirm the numbers above.
2. Show the author the step-2 picture, its path and a one-line summary, with the four flagged items. Ask for one ruling: is step 2's crest signed off, or what still looks wrong? Use one AskUserQuestion, recommended option first.
3. If they name something that looks wrong, map each phrase to a feature, build what they describe, then show Seed 42 before and after.
4. Once step 2 is signed off, write it into the card (Build notes part 11). Then open step 3: show its fails (strike, crest median, face width, link) with one picture beside C3. Take the still-open question first: step 3's face-width and crest-height values, window or the whole 4 km? Then go through the fails one at a time.
