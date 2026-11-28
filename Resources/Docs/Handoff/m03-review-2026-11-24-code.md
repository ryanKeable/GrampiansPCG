# M03 code review, 2026-11-24 (independent reviewer)

**Summary.**
- **Verdict for the live pipeline: PASS WITH CONDITIONS.** No blocker found. Seed 42 gives the same terrain on a re-run in a fresh process. Row 0 is south in every live layer. No frozen file has changed. `macro.py` reads no elevation data.
- **Condition 1.** One test fails: `test_macro_never_reads_a_dem_and_is_smooth` (0.0595 > 0.05). The committed macro gives 0.0427. The rise comes from the uncommitted `macro.py` edits. Turning off `SADDLE_LIFT` or `FLANK_EASE_MIN` does not bring it down (0.074 and 0.062).
- **Condition 2.** The visual audit checks the cliff mask at 10 m, but the 4 m mask is the one exported to Unreal. On Seed 42 the exported mask has 4.42 % cliff cover, above the band's 4.23 %. The audited 10 m copy shows 3.93 % and passes.
- **Condition 3.** The uncommitted `macro.py` holds two forms at once: the scarp try 3 face dials and Form 2. That breaks the one-landform-per-run rule (ARCHITECTURE §3.6), and a revert of Form 2 alone needs care.
- **Cause check.** No single dial among the three suspects fixes "range too wide, face too short":
  - `dip_slope_power` is the biggest lever for width (−250 m at 2.5). It barely moves the east drop (+3 m).
  - `SADDLE_LIFT` 0 gives the most east drop (+12 m) and −150 m of width, but the crest drops 53 m.
  - `FLANK_EASE_MIN` 1.0 moves both only a little (+5 m, −70 m).
  - The short face sits in the macro scarp itself. Its median face slope is about 24°, against about 31° on C3.
- **Frozen score.** `gen.score_test` fails: a known-bad heightmap scores better than four real windows (margin −1.48). The score printed on the validation sheet does not separate good terrain from bad.

## Findings (ranked)

| Severity | file:line | What is wrong | Concrete failure (input → wrong output) | How confirmed |
|---|---|---|---|---|
| important | `relief/tests/test_quilt.py:37` vs uncommitted `relief/macro.py` | The smoothness guard on the macro fails | Default recipe, size 4 km, post forms off → hp ratio 0.0595 > 0.05. The committed macro (HEAD) gives 0.0427 | pytest run (verbatim below); my script `hp_head.py` on the HEAD and live `macro.py` |
| important | `relief/visual_audit.py:325` (`to10`) and `audit_masks`; `relief/generator.py:592` (`export`) | Check 6a audits a 10 m resampled mask, not the 4 m mask that ships | Seed 42 live: exported 4 m splat R > 0.5 = 4.42 % (outside band 1.74–4.23); the audited 10 m copy = 3.93 % (passes) | Ran `generator.masks` on my Seed 42 output at 4 m and on `va.to10` of it |
| important | working tree `relief/macro.py` (whole diff) | Two forms are batched: scarp try 3 (`scarp_steepness_deg` 52→30, bench off, `bench_height_share` 0.70→0.50, `GORGE_DEPTH_SHARE`) plus Form 2 (saddles, `SADDLE_LIFT`, `FLANK_EASE_MIN`, gullies) | A HEAD-vs-live comparison mixes both forms. The smoothness test failure cannot be pinned on either form without splitting them | `git diff HEAD -- Tools/relief/macro.py` |
| important | `gen/score.py` (used by `grampians_check.validate`, sheet titles) | The frozen score fails its own test | `python -m gen.score_test`: "worst real 3.91, best failure 2.43, margin -1.48 -> FAIL". The card records −1.21; why it moved is unconfirmed | Ran it. It overwrote tracked `Tools/gen/out/score_test.json`; I restored that file from HEAD (content identical now) |
| minor | `relief/macro.py:323` | The "second mid-gap gully" branch never runs: gaps are drawn in 280–920 m, the branch needs > 1100 m (2 × 550). If it ever ran, the extra gully would head at the peak (mid-gap is the envelope maximum) | Seed 42: share of cells with n = 2 is 0.0 | `gully_seam.py` |
| minor | `relief/macro.py:325-326` | The west-gully shape factor jumps across each saddle seam: the warp is divided by a different gap length on each side | Seed 42: v jumps by median 0.11, up to 0.51, between 10 m neighbours on a seam. After the 10 m post blur, the height step is ≤ 13 m, the same size as steps the warped field already has elsewhere (≤ 12 m) | `gully_seam.py` |
| minor | `relief/macro.py:100` comment | `SADDLE_LIFT` is described as "the saddle term's mean". The mean is about 0.4 (depth mean 0.8 × cos² mean 0.5), not 0.25, so the median crest does not stay where it was | My measure: crest median rises 677 m (HEAD) → 694 m (live), against 622 m on C3 | `measure.py` (per-row maximum, my definition, not the gate's crest row) |
| minor | `relief/macro.py:131-132` (pre-existing, author round 4) | The gully and apron-step warp is Seeded Perlin noise at 150 m (second octave 75 m). That is random noise under 250 m, which ARCHITECTURE §3.3 bars, though §2.1's gully form is approved | Not a terrain failure. It is a rule conflict the author should rule on | Code read |
| minor | `relief/visual_audit.py:518-525`, `.gitignore:88` | The frozen audit JSON depends on `Tools/data/relief_out/run2_negative/` (gitignored). On a fresh clone `controls()` drops the run2 controls without a warning, so `test_json_matches_code` fails | Unconfirmed by running; inferred from `.gitignore` and the `exists()` guard | Code read + `git check-ignore` |
| minor | `relief/tests/test_visual_audit.py:41` | `test_real_windows_pass` is nearly self-proving. Only C3 and C5 are judged; the bands are built from C3 and widened to C5 | It cannot fail unless `build()` and the JSON drift apart (another test already covers that) | Code read |
| minor | `relief/grampians_check.py:2` | The docstring says check_field runs on 201 × 201; the code passes 200 × 200 (`to200`) | Doc only | Code read |
| minor | `relief/macro.py:166-167` | The saddle positions and depths are anchored to `max|bb|` of the padded grid. Any dial that changes the grid extent or the warp shifts every saddle and reshuffles every depth | Same Seed, different `size_m` → different saddles. No live effect at fixed size | Code read |
| minor, unconfirmed | `relief/generator.py:603` | `texture_patch_coverage_cm` = samples × cell = 4004 m, but the Patch spans 4000 m node to node | Possible 0.1 % stretch in Unreal. Its own note says it is unverified at this size | Code read |

No finding on: orientation (row 0 = south through macro, quilt, generator and export; the north-up flips in `grampians_check` and `visual_audit` are consistent), 1001/401 grids (`zoom` maps corner to corner), NaN handling in the live path, Seed streams (macro 1–3, 6–10, 13, 14; quilt 11, 12; `(seed, 15)` is now unused, as the docstring says), no global or time-based randomness, `_breach` lowers only (the test covers it), and no coordinate pins (the south taper and SE spurs are rules in the Patch's own frame, approved in round 4, not map positions). Frozen sha256 values match: gate.json `0cedc486…`, reference_stats.json `9e8f211f…`, visual_audit.json `00583c1a…`. `quilt.py` is unchanged since c41975e.

## Cause check (Seed 42, one dial each)

My measure (`scratchpad/review_code/measure.py`) reads each west-east line at 10 m in the compass frame. Distances run about 1 % long because the strike is 8° off north. The crest is tracked line to line within 60 m. The east drop is crest minus height 300 m east. The high-ground width is the run around the crest above (crest + east line minimum) / 2. On C3 it gives 159 m and 635 m, close to the plan's 154 m and 660 m.

| Dial | Value | East drop 300 m | High-ground width (west + east) | Crest median |
|---|---|---|---|---|
| C3 (real) | — | **159 m** | **635 m** (350 + 280) | 622 m |
| live (uncommitted) | defaults | 116 m | 1450 m (960 + 450) | 694 m |
| HEAD c41975e (before scarp try 3 and Form 2) | — | 128 m | 1380 m (880 + 400) | 677 m |
| `dip_slope_power` | 2.5 (was 1.3) | 119 m (+3) | 1200 m (−250; west −250) | 677 m |
| `SADDLE_LIFT` | 0 (was 0.25) | 128 m (+12) | 1300 m (−150) | 641 m (−53) |
| `FLANK_EASE_MIN` | 1.0, easing off (was 0.75) | 121 m (+5) | 1380 m (−70) | 669 m |
| Macro only (no quilt), live | defaults | 122 m | 1490 m | 682 m |
| macro only | `dip_slope_power` 4.0 | 120 m | 1090 m | 666 m |
| macro only | `ridge_spacing_m` 1500 | 121 m | 1230 m | 672 m |
| macro only | `scarp_steepness_deg` 35 / 40 | 133 / 141 m | 1370 / 1330 m | 656 / 653 m |
| macro only | `bench_height_share` 0.3 / 0.7 | 123 / 117 m | 1410 / 1545 m | 661 / 694 m |

What moves the result:
- **Width.** `dip_slope_power` moves it most: 2.5 gives −250 m, and 4.0 (macro only) gives −400 m. Even at 4.0 the width is 1.7 × C3. The excess is almost all on the west side (960 m against 350 m).
- **SADDLE_LIFT.** It moves both measures (+12 m drop, −150 m width), but costs 53 m of crest height.
- **FLANK_EASE_MIN.** It is a small cause (+5 m, −70 m).
- **East drop.** None of the three suspects closes the 43 m gap. Median drop below the crest at 50 m steps (0–300 m):
  - C3: 0 / 17 / 44 / 74 / 106 / 131 / 159.
  - Macro: 0 / 10 / 32 / 55 / 77 / 99 / 118.

  So the macro face runs about 24° where C3's runs about 31°, and the lip is rounder. Only a steeper face dial moves it much (40° → +19 m). Why the 30° dial builds a 24° face is unconfirmed. Suspects are the 25 m lip blur and lines that cross the warped face at an angle.

## Test suite (verbatim)

`.venv/Scripts/python.exe -m pytest relief/tests -q`:
```
FAILED relief/tests/test_quilt.py::test_macro_never_reads_a_dem_and_is_smooth
E       assert np.float64(0.05948248859770285) < 0.05
1 failed, 94 passed, 6 skipped, 8 xfailed, 8 warnings in 456.31s (0:07:36)
```
- The skips are info-only audit checks.
- The xfails are legacy_generator and erosion tests.
- `gen/score_test.py` is a script (`python -m gen.score_test`), not a pytest file. As `python gen/score_test.py` it fails to import `gen`. With `-m` it prints FAIL (margin −1.48).
- Determinism: two Seed 42 `hybrid_parts` runs in separate processes (one with `PYTHONHASHSEED=123`) gave identical arrays (max diff 0.0).

## Modules

| Status | Modules |
|---|---|
| Live pipeline | `relief/macro.py`, `relief/quilt.py`, `relief/noise.py`, `relief/generator.py` (only `hybrid_parts`, `_rills`, `_breach*`, `_pits`, `_flood`, `_area_mfd`, `masks`, `slope_deg`, `export`, `nodes`, `main`), `relief/grampians_check.py`, `gen/common.py`, `gen/score.py` → `relief/schema.py`, `relief/tracers.py`, `relief/c3_features.py` (scoring chain), `landforms/gate.py`, `landforms/check.py` |
| Live guard | `relief/visual_audit.py` (+ `test_visual_audit.py`) |
| One-off builders and checks | `gen/reference_stats.py` (built the frozen JSON), `gen/score_test.py` (fails), `relief/measure_round.py` (stand-alone CLI, nothing imports it) |
| Test-only (round 3 and legacy) | generator.py round-3 half (`GrampiansRecipe`, `structure`, `lobes`, `joints`, `profile`, `hardness`, `erode`, `rock_texture`, `generate`, `to201`), `relief/legacy_generator.py`, `relief/erosion.py`, `relief/batch.py`, `relief/steps.py`, `relief/forms.py` |
| Dead (nothing in the live path or tests imports them; only old scratch scripts do) | `relief/tune.py`, `relief/report.py`, `relief/review.py`, `gen/faults.py`, `gen/vision.py`, `gen/stages.py`, `gen/render.py` |

Not reviewed in depth: dead modules (import check only), `landforms/measure.py` internals, the gate's row maths. Scripts and outputs: `C:/Users/minion/AppData/Local/Temp/claude/1276eb9ca2902a20/f5218e52-dde6-4990-9f97-e6f2782c7e9a/scratchpad/review_code/`.
