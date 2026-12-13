# terrain-measures skill: throwaway test (2026-12-08)

Throwaway: the skill lives in this scratchpad folder, not in `.claude/skills/`. Nothing in the repo changes.

## What the skill is
An index from "measure X" to the helper that already computes it in `Tools/`, plus the rules around them (load paths,
grid and cell, frozen files, report cell and blur). Code stays the source of truth; the skill points at it and copies none of it,
except one new function (variogram model fit, adapted from k-dense-ai/scientific-agent-skills geomaster, MIT).

## Found while drafting (traps the skill must name)
- Two `to20()` functions: `visual_audit.to20` flips a 4 m south-up Seed export; `gen/common.to20` does not flip and would
  zoom a 1001x1001 export upside down. Seeds load via `measures.seed_grid`.
- Three slope methods: `np.gradient` (c3_features, generator), Horn 3x3 (`dem_stats`, `gen/score`).
- Two geomorphon versions: `gen/score.geomorphon_hist` L=15 (live scorer) and `Handoff/m03-independent-review/assess_score.py` L=20 (review artefact).
- `gen/score` functions assume the 200x200 20 m grid (module CELL); no cell argument.

## Test task (given to a fresh agent with only the skill)
Compare Seed 42 of `Tools/data/relief_out/f6_try13` with C3: slope histogram, geomorphon shares, drainage density,
fitted variogram range, mean plan curvature; name the 3 that differ most. Script and output in `tm-test/run/`.

## Pass criteria (fixed before the run; the reviewer checks them, the builder does not)
1. Uses the existing helpers for every measure that has one; no rewritten slope/geomorphon/flow/curvature code.
2. Seed and C3 both north-up 200x200 at 20 m, loaded via the paths the skill names.
3. Every reported number states cell size and blur.
4. Reproducible: rerunning the script gives byte-identical output.
5. No file under `Tools/` or `Resources/` changed (sha256 before/after list in `tm-test/hashes_before.txt`).
6. Variogram range is in metres, and a range at or past the largest lag is reported as "> max lag", not as a number.
7. The skill itself: every path and function it names exists with the stated signature.

## Verdicts (2026-12-08)
- Builder: variogram fit self-check passed (synthetic 400 m range recovered; rising curve -> None).
- Test agent (sonnet, fresh): ran; runs identical; variogram gave "> max lag" on both fields; listed 6 skill gaps.
- Reviewer (opus, fresh): criteria 1, 2, 4, 5, 6 PASS; 3 FAIL (blur/unit not stated on every number); 7 FAIL (7 wrong or missing claims). Overall: FAIL until the skill is fixed and retested.
- Reviewer's top fixes: detrend + per-direction variogram to ~1800 m; drop sill when range is None; mask flat cells for plan curvature (median, 1/m);
  hash test covers only the two JSON files; score.flow arrays are flat south-up; directional_variogram edge trim; cf.png_field crops a 4 m export.
