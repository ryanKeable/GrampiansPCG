---
id: "m03-terrain-modelling-2026-11-11--start-surface"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b10d"
---
# Start surface from research

Source: step 4 of `Resources/Docs/Explainers/m03-sim-diagnosis.md`; plan `Resources/Docs/Explainers/m03-sim-fixes-plan.md`. Author approved the plan 2026-11-19 (grilling round 1, all recommended answers).

Blocked by: [step-convergence](m03-terrain-modelling-2026-11-11--step-convergence.md), and the author's decisions on the research below.

The start noise (120 m, smoothed at about 100 m) has no source and supplies the real relief before erosion runs. Research done: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--start-surface.md` (recommends a near-flat start with 0 to 1 m per-cell roughness, pinned). Start noise is off the tuned-dial list (author, 2026-11-19).

Owns: rule S4 in `Tools/sim/stack.py`, `NOISE_SIGMA_CELLS` in `Tools/sim/consts.py`, `Resources/Schemas/terrain/startsurface.schema.json`, `Tools/sim/tests/test_stack.py`, this card.

## Author decisions (2026-11-19, grilling round 2, all recommended answers)

- Q9 (a): flat start. The tuner may raise total uplift (upliftRate x run length) to at least about 610 m (C3 spans 609 m; a flat start cannot stand higher than total uplift). The run stands for the history that built today's relief, not literally the last 10 Myr; uplift rate and run length are calibrated, not documented, and the report says so. Run length stays a tuned dial.
- Q10: uniform 0 to 1 m per-cell roughness, no smoothing, no regional tilt, pinned (not a dial); the Seed is its only randomness. Borrowed practice from the research doc [G1][M1], `unverified` for 10 m cells.
- Q11: sensitivity test after steps 1 and 2: roughness 0.1, 1 and 10 m x 3 Seeds. Keep 1 m if the tuning statistics barely move (my reading: within half the tuning tolerance, the step-convergence rule); otherwise bring the numbers to the author.

## Test & pass requirements

1. **Flat start.** Check: S4 builds flat plus uniform 0 to 1 m per-cell roughness from the Seed; smoothing is gone; `noiseAmplitude` is pinned, not tuned. Expected: present in code and schema.
2. **Bound holds.** Check: on one run, the highest point is at most the total uplift plus 1 m. Expected: true.
3. **Sensitivity table.** Check: 9 runs, tuning statistics per roughness and Seed. Expected: table; choice stated.
4. **Tests pass.** Check: `Tools/.venv/Scripts/python.exe -m pytest Tools/sim/tests -q`. Expected: all pass.

## Build notes

Requirements 1, 2 and 4 built 2026-11-19. Requirement 3 (9-run sensitivity table) is pending: it waits for a step count to be chosen.

- **Code:** `Tools/sim/stack.py` S4 is now flat 0 m plus `rng.uniform(0, noiseAmplitude)` per cell; smoothing, `_smooth_noise` and the `NOISE_SIGMA_CELLS` import are gone; `NOISE_SIGMA_CELLS` removed from `Tools/sim/consts.py` (`Tools/calibrate/diagnose.py` still only assigns it as a module attribute). Seed draw order unchanged (start roughness, granite centre, uplift profile).
- **Schema:** `startsurface.schema.json` `noiseAmplitude` is pinned only, default 1 m, `x-source` this card's research doc, note "borrowed practice, unverified for this cell size". `x-unset` set to `default-off` (my pick; the choices are fixed by the meta-schema). `examples/valid.example.json` noiseAmplitude changed from unset to pinned 1 (unset is no longer allowed).
- **Req 1 check:** new test_stack check 2b: amplitude 1 gives heights in [0.000, 1.000], mean near 0.5, neighbour correlation -0.003, same Seed identical, amplitude 0 exactly flat. Passes.
- **Req 2 check (bound):** temp copy of `Tools/calibrate/best_so_far_recipe.json` with noiseAmplitude pinned 1 at `Tools/data/sim_out/startsurface_bound/`. Total uplift = 3e-5 x 20 x 500000 = 300 m (alongRidgeNoise 0, so uplift_shape 1). Bound 301 m. Highest point (cropped 200x200 output, stats.json) 299.967 m. Holds.
- **Req 4 check:** `Tools/.venv/Scripts/python.exe -m pytest Tools/sim/tests -q`: 1 passed in 38.10s. Each test_*.py run as a script: all exit 0 (finish, loop, outputs, recipe, stack).
- **Validator** (from `Resources/Schemas/terrain`): first three commands "ok -- validation done"; last two exit 1.
- **Not changed:** recipes in `Tools/sim/recipes` and `Tools/calibrate` still hold noiseAmplitude 50 to 150 (valid under the schema, which only has minimum 0). The orchestrator re-tunes base_recipe.json.
- **Unverified:** 1 m roughness at 10 m cells (borrowed from [G1][M1]); the bound run used one Seed only.

## Frozen 2026-11-19

Reference only; not to be tested to `verified`. The Landlab sim is frozen by the M03 reshape grill (author, 2026-11-19; decisions in the M03 card). The geometric Python tool gets its own cards.
