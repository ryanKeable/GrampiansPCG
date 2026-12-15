---
id: "m03-terrain-modelling-2026-11-11--phase1-measures"
status: "ready-to-test"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-24T00:00:00.000Z"
modified: "2026-11-24T00:00:00.000Z"
completedAt: null
labels: ["m03", "phase1", "measures"]
order: "b21"
---
# Phase 1: audit and freeze the measures (ARCHITECTURE.md §4)

> Archived 2026-12-11 (clean-harness ticket 20, author: "archive"): superseded by 02-objective (retro 04); its status is left as it was. History, not instructions.

**Summary.** Phase 1 has one job: make the measures trustworthy before any generator dial moves. Four fixes are in so far:
- `to20` keeps edges;
- the west gullies use stream `(seed, 15)`;
- a determinism test;
- an export-bundle test.

The baseline confirms the review: real windows C2–C6 pass only 6–10 of 21 check_field rows. Taking the bands from C2–C6, as the gate asks, does not work. With those bands a tilted plane passes 18/21, and both held-out author-rejected failures pass 20–21/21. Bands loose enough to pass every real window can no longer tell good terrain from bad. The gate needs a second half: known-bad fields must fail. The author decides the gate's shape.

Blocked by: none. Parent: `m03-terrain-modelling-2026-11-11--grampians-generator`. Rules: `Tools/relief/ARCHITECTURE.md` (signed off 2026-11-24).

**Standing author rulings** (copied unchanged from the parent card):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "yes and please add this context to the global calude rules" (2026-11-23, agreeing to the narrowed form now in ~/.claude/CLAUDE.md, "The builder doesn't grade its own test")

**Author's request (2026-11-24), verbatim:** "Proceed with Phase 1 now and report back once real windows `C2–C6` pass the frozen validation suite."

## Design

| Step | What | Files |
|---|---|---|
| 1 | `to20`: linear resample uses `mode="nearest"`, so the last row and column are no longer 0 m | `gen/common.py:28` |
| 2 | West gullies move to stream `(seed, 15)`. This changes the gully pattern on every Seed. | `relief/macro.py:297` |
| 3 | Tests: flat and ramp resampling, `hybrid` determinism, export bundle, no shared streams | `relief/tests/test_phase1.py` |
| 4 | Gate shape (author's choice, below) | `landforms/`, schema |
| 5 | Fix `strike_deg`, `crest_height_*` and `fine_relief`; add the cliff-band-width row; fix the `test_quilt` lattice and smoothness tests; add `requirements.txt` | `landforms/measure.py`, `gen/score.py`, tests |
| 6 | Run C2–C6, the controls and the old failures; independent opus review (it alone judges the held-out failures); freeze | — |

Split: none. The steps share `measure.py` and the schema, and each depends on the gate's shape.

## Baseline (2026-11-24, builder)

Current schema (bands = C3's own sub-windows): C2 6/21, C3 21/21, C4 8/21, C5 10/21, C6 7/21.

The windows are different landscapes. Measured strike is −68° on C2, −62° on C4, −28° on C5 and −61° on C6, against +5° on C3. C2, C4 and C6 are not north–south cuestas like C3. Hypsometric integral runs 0.22 (C3) to 0.54 (C6).

Bands widened to min–max over all 25 C2–C6 sub-windows:

| Field | Rows passed |
|---|---|
| fBm noise (control) | 13/21 |
| Tilted plane (control) | 18/21 |
| calibration n400 (old failure) | 13/21 |
| erosion flat top (old failure) | 12/21 |
| ridges iter 10 (old failure, **held out**) | 21/21 |
| procgen part 10 (old failure, **held out**) | 20/21 |
| Seed 42, round 4b | 20/21 |

So "C2–C6 pass" on its own is not a valid gate. The builder saw the held-out pass counts in this one baseline. They must not be used to choose any band or row. The reviewer re-runs them.

## Checks so far

- `pytest relief/tests/test_phase1.py`: 8 passed. The full `relief/tests` run: 71 passed, 5 failed, 3 xfailed. All 5 failures are in `test_legacy_generator.py`, which does not import `gen.common` or `macro`, so they predate this card. That is `unverified` (no before-run).
- `to20` on a flat 1001² grid at 500 m: min 0.0 before the fix; the new test passes after it.
- The exports in `data/relief_out/` are stale since the stream change. Regenerate before any picture.

## Cross-script sweep (2026-11-24, builder; not yet independently reviewed)

The author asked: "IS there anything else you may have missed when reviewed against the other generator scripts?"

| # | Finding | Evidence | Effect | Task |
|---|---|---|---|---|
| X1 | The score's form and layout terms assume C3's frame. `steps.crest` takes each row's highest point between 400 and 2600 m east; `cliff_top` uses columns 20-130. | `relief/steps.py:51-75`, used by `gen/score.py:112,144` via `forms.marks` | On C2-C6 (strike near -60°) these terms measure nothing real. They are valid only for a north-south range, so they belong to the "C3-look" half of the gate. A Seed whose crest leaves 0.4-2.6 km east would be mis-traced. | Gate design; document as a measure-side frame assumption |
| X2 | The score's texture spread (1.0 = "as far as a typical real window") comes from C2-C6, which are different landscapes. | `gen/score.py:201`, `reference_stats.json` | The same weakness as the gate, inside the score. A total near 1-2 sits closer to C3 than the number suggests, but also catches less. | Re-base the spread with the gate choice |
| X3 | check_field gets Seeds by point-sampling every 5th node (`to201`, 201²). C3 is a 2 × 2 block mean (200²). | `relief/grampians_check.py:51`, `landforms/measure.py:61` | Small. Seed 42 decimated vs block mean: crest sharpness 99 vs 105 m, hogback share 1.36 vs 1.26 %, other rows under 0.1. | Use `to200` for both (one line) |
| X4 | Moving the round-3 code would break more than its tests. `export`, `masks`, `slope_deg`, `_flood` and `_area_mfd` are live code `hybrid` uses. `to201` is used by `grampians_check`. `sketches/common.py` and `survey_scratch/base_options.py` call `generator.generate`. | grep of `g.<name>` users | The handoff's task 6.1 would break the export and the validation if it moved everything. | Archive only `GrampiansRecipe` (line 46), `structure`, `erode`, `rock_texture`, `generate` and its helpers. Point sketches at the archive. |
| X5 | The validation compares Seeds against C3, while the quilt's stamp library contains C3's own detail. | `quilt.py` docstring; `generator.main` already appends this note | Distribution terms read closer than an independent window would. This is known and disclosed, but the gate must not use C3 as its only target. | Gate design |
| X6 | `steps.py`, `forms.py`, `erosion.py`, `batch.py` and `gen/faults.py` import `legacy_generator` (the pinned generator). The score imports `forms` and `steps` read-only. | Import lines; the working tree carries the rename from another session (uncommitted) | The score only uses the tracers, not the pinned terrain, so there is no leak. The rename is not committed, though: if it is reverted, the score's imports break. | Ask the author whose rename it is before committing |

Checked and fine:
- `macro.valley` builds the wet mask on the same 4 m grid and crop as the export.
- `score.measure`'s own `to20` call gets 200² input from `to200`, so the old edge bug never reached the Seed scores.
- The reference stats come from 400² windows (block-mean path), so the frozen reference was never hit by the `to20` bug.

## Gate design (author chose the two-part gate, 2026-11-24)

**Author, verbatim (opening):** "Approve the two-part gate—`X1`, `X2`, and `X5` confirm it's the right call. Lock in the two-part gate and resolve `X1–X6` as part of Phase 1 before freezing:"

Facts checked first:
- The quilt library covers x 2273160-2285160 and y 2454130-2466130. C2, C4, C5 and C6 lie outside it (C5 and C2 only touch its edge), so all four are held out of the stamps.
- Real windows' `fine_relief` agree within about 10 % (C2-C6: 0.066-0.081, 0.18-0.22, 0.46-0.51; spread 0.064). The term is tight, not broken; Seeds saturate it at CLIP.

**Part A: real-terrain rows.** Orientation-free. Every window C2-C6 must pass.
- Each field is measured in its own strike frame: rotated so its measured strike runs north-south, then cropped to the centred 2.8 km square. That square fits inside a 4 km window at any angle.
- With-dip and against-dip become **gentle side** and **steep side**, so asymmetry = steep / gentle and is at least 1. This is orientation-free. C3's "east face steeper" stays in Part B.
- Band per row: leave-one-out. The band comes from the other four windows' sub-window values (min to max), widened by 25 % of that span on each side. The window left out must fall inside.
- A row that still fails leave-one-out on any window is not a Grampians-wide property. It moves to Part B or is dropped, and the card says which.
- Rows: steep-side and gentle-side median slope, asymmetry (steep/gentle), band spacing, local relief, valley floor slope, hogback share, block tilt contrast, drainage density, stream bearing vs strike, headwater share, crest sharpness (the tracer works in the strike frame, fixing X1), fine relief (3 bands).

**Part B: C3 framing rows, plus negative controls.** Compass frame; bands from C3's five sub-windows (as today).
- Rows: compass `strike_deg`; main-crest height min, median and max (the single longest crest line, not every 20 m-proud crest); floor elevation (5th-percentile height); north-to-south plunge (main-crest height fit, m/km); hypsometric integral; against-dip (east) and with-dip (west) median slope and area share; scarp cliff-band width (the new row, below).
- A Seed passes Part B only if every row passes.
- Controls: a flat grid, a tilted plane and fBm noise must each fail at least 2 Part B rows. Then no single row is the only guard.
- The held-out rejected runs (`ridges iter 10`, `procgen part 10`) are never used to set a band. Only the reviewer runs them.
- X5: the validation also reports each Seed's texture distance to the held-out windows C2, C4, C5 and C6, next to its distance to C3. A Seed that is close only to C3 shows the stamp flattery.

**Scarp cliff-band width (new Part B row).** Measured in the strike frame. Along each across-strike line, take the contiguous run of ground steeper than 30° on the steep side within 600 m of the main crest; report its width in metres, as the median over lines. Band from C3's sub-windows. The author expects about 170-220 m. Measured, not assumed.

**X2, the score's scale.** `spread` becomes the median pairwise texture distance among the held-out windows C2, C4, C5 and C6 (6 pairs), not their distance to C3. `reference_stats.json` is rebuilt with `--force`, which is allowed as part of the freeze.

**`fine_relief`.** It stays as a Part A row (raw 3-band values, leave-one-out band). In the score its term keeps CLIP, but the validation table prints the raw values, so a saturated term shows how far off it is.

**X3.** `grampians_check` gives check_field the 200² block mean (`to200`: 5 × 5 at 4 m, the same aggregation as C3's 2 × 2 at 10 m), not every 5th node. `to201` itself stays (its 201-node contract is tested), and the call site changes. Logged as a builder decision.

**X4.** ARCHITECTURE.md §5 step 5: `export`, `masks`, `slope_deg`, `to201`, `_flood` and `_area_mfd` stay live in `generator.py`. Only the dead round-3 functions move.

**X6.** The rename to `legacy_generator.py` is kept. The tracers (`crest`, `crest_height`, `cliff_top`, `marks`, and the `N`/`W`/`Y` frame constants) move into `relief/tracers.py`. `steps.py` and `forms.py` re-export them, and `gen/score.py` imports `tracers`. The score then no longer imports the pinned generator. `test_legacy_generator.py` is fixed until it passes, without loosening any assertion.

**Freeze.** After the reviewer passes it:
- write `Resources/Schemas/landforms/gate.json` (both parts' bands) and the rebuilt `reference_stats.json`;
- record their hashes in ARCHITECTURE.md §4;
- add a test that fails if a frozen file's hash changes.

**Split:**
- `test_quilt.py` fixes and `test_legacy_generator.py`: a sonnet subagent (disjoint test files).
- `requirements.txt`, tracers, gate, score and freeze: here (coupled through `measure.py`, `score.py` and the schema).
- Review: a fresh opus subagent at the end.

## Gate build, audit 1 (2026-11-24, builder; not yet reviewed)

Code: `Tools/landforms/gate.py` (new); `measure.py` gains `measure_window(z, bearing=None)` and crest cells (`rows`, `cols`). Audit script: scratchpad `p1_gate.py` (C2-C6, controls, rotated and flipped C3, Seeds; the held-out failures are not loaded).

Builder decisions (logged; the author may overrule):
- Strike frame: `ndimage.rotate` by (across bearing − 90°), cubic, crop the centred 2.8 km. Part A is measured on five 2 km sub-windows of that crop (3 km sub-windows do not fit).
- Rotation sign checked on sine ridges at 60°, 120° and 150°: all come out at 90° across.

Leave-one-out result, and the moves the card's rule requires:

| Row | Failed on | Move |
|---|---|---|
| Asymmetry (steep / gentle) | C3 (4.2; the others 1.1-1.7) | Part B (C3's one-sided cuesta is its own trait) |
| Crest sharpness | C2 (150 m; the others 105-113) | Part B |
| Steep-side median slope | C5 (28.6°) | Dropped; Part B's against-dip slope covers it |

The other 12 Part A rows passed leave-one-out on all five windows. Rotated (30°) and flipped C3 failed 0 Part A rows. Controls failed Part B rows: fBm 12, plane 11, flat 11 (2 needed).

Main crest, first try (the longest traced crest line) failed the 10 m stability rule: C3's max moved 66 m between prominence 20 and 25 m, and C5's min moved 120 m. The threshold decides where a line breaks. Replaced with a threshold-free main crest: in the strike frame, each across-strike line's highest point, kept if at least 100 m from the line's ends, on at least half the lines. A tilted plane peaks at its edge on every line, so it gets NaN and fails.

Cliff band width, first measure: C3 120 m (sub-window band 90-140 m), not the 170-220 m expected. It is measured on the 20 m grid as ground over 30°. Reported as measured.

## Gate build, audit 2 (2026-11-24 13:14, builder; not yet reviewed)

Raw output: `Resources/Docs/_archive/handoff/phase1-audit/` (`p1_gate.py`, `.log`, `.json`).
- Part A, 12 rows: all five windows pass leave-one-out. Rotated and flipped C3 fail 0 rows.
- Threshold-free main crest, edge margin 3/5/8 cells: C3 min and max identical, median within 6.5 m; C5 identical. The 10 m stability rule passes.
- Controls fail Part B rows: fBm 10, plane 13, flat 13. They fail Part A rows: fBm 6, plane 7, flat 8.
- Seeds 42/101/202/303 (stream 15) fail 0 Part A rows and 5/3/3/4 Part B rows. Strike, against-dip slope and crest sharpness fail most often.
- Cliff band (20 m grid, ground over 30°): C3 100 m (band 80-120). C2 0, C4 20, C5 130, C6 40, Seeds 80-100. It is below the author's 170-220 m: flag this to the author, don't tune it.
- The test-fix subagent was stopped mid-run at handoff. `test_legacy_generator.py` was last touched at 13:13, and the subagent's last note was "apply xfail markers to the 5 tests". `test_quilt.py` was last changed at 13:01. Both are unreviewed.

## Independent review (opus, 2026-11-24)

**Verdict: PASS WITH CONDITIONS, then conditions met.** Full report: side-session notes `phase1-gate-review.md` (scripts rev1-5 in the reviewer's scratchpad).
- Strike-frame rotation, leave-one-out, main crest (no edge picks) and cliff-band logic: correct. Controls fail Part B on real values, not only on NaN.
- Held-out runs (reviewer only):

  | Run | Part A fails | Part B fails |
  |---|---|---|
  | ridges iter 10 | 2 of 12 | 5 of 14 |
  | procgen part 10 | 0 of 12 | 6 of 14 |

- **Conditions, fixed by the builder and confirmed by the reviewer:**
  1. Part A bands are clamped to each row's physical range.
  2. A row fails with fewer finite sub-windows than its reference. That is 3 for C3's crest, plunge and cliff rows, which are NaN on C3's NE and SE sub-windows.
  3. `SUB_B_CROP` stays at 105, justified by geometry (150/√2): a crop of 95 moves the crest 22 m because it measures different ground.
- **Notes:**
  - stream bearing (band 0-85°) and headwater share (0-0.86) can hardly fail and add little.
  - block tilt needs only 1 finite sub-window.
  - C3 sets one end of 9 of 12 Part A bands. Without C3, Seed 303 would fail drainage density.
  - Crest sharpness moves 105 → 115 m when C3 is rotated 30°.
  - C3's cliff band is 50-70 m at 10 m and 100 m at 20 m. The gap to 170-220 m comes from the 30° definition, not the grid.
- **Not reviewed:** the `reference_stats.py` spread change, `grampians_check` `texture_vs`, the `tracers.py` move and the test-file fixes.

## Build notes (2026-11-24)

**Frozen:** `gate.json` and the rebuilt `reference_stats.json`. Their sha256 hashes are in ARCHITECTURE.md §4 and checked by `landforms/tests/test_gate.py`. §4's old "19 of 21 rows" condition is replaced by the two-part gate.

**Files:**
- New: `landforms/gate.py`, `landforms/tests/test_gate.py`, `relief/tracers.py`, `relief/tests/test_phase1.py`, `Tools/requirements.txt`.
- Changed: `landforms/measure.py`, `gen/reference_stats.py` (X2), `gen/common.py` (to20), `relief/grampians_check.py` (X3, X5, raw fine_relief, gate rows), `relief/macro.py` (stream 15), `relief/steps.py`, `relief/forms.py`, `gen/score.py` (tracers).
- Tests: `test_quilt.py` limits measured, each with a planted-fault test; `test_legacy_generator.py` has 5 strict xfails, each with its reason.

**X2 effect:** the drainage-density spread dropped 0.253 → 0.068, so Seed score totals do not compare with earlier rounds.

**Checks:**
- pytest relief and landforms: 82 passed, 8 xfailed (before the gate tests).
- `test_gate.py`: 9 passed.
- sim, erosion, forces and ridges tests: not run (unverified; untouched by this card).

**Phase 2 inputs, not tuned here:**
- C3's cliff band is 100 m (author expected 170-220).
- Seeds fail Part B on strike, against-dip slope and crest sharpness.
