# Handoff: sim fixes, then re-tune (cards b10a-b10e, then calibration-run)

You are a fresh session in D:\Unreal\Projects\PGenAusLandscape. Read CLAUDE.md first (project and user), then ~/.claude/ORCHESTRATION.md before spawning agents.

## Plain summary (for the author)

The old calibration run made terrain with smooth parallel stripes on the ridges. We found the cause (a slope cap run after the sim) and removed it, and replaced the simple slope-smoothing (linear creep) with nonlinear creep, which limits slopes while the sim runs. Nonlinear creep was too slow on 10 m cells (8-15 min per run) because one steep link at the grid edge set its step size for the whole grid. The sim now runs on 20 m cells instead: a run takes about 20 s. The real DEM is averaged to 20 m for comparison, and the 20-50 m texture band is dropped. Still to do, in order: process pictures, step-size convergence check, a flat start surface, then re-tuning.

## Read before you start (in full)

- `Resources/Docs/Explainers/m03-sim-diagnosis.md`: what was wrong and why (7 findings).
- `Resources/Docs/Explainers/m03-sim-fixes-plan.md`: the step order (mermaid).
- `Resources/Docs/Explainers/m03-creep-cost.md`: why nonlinear creep was slow, and what was tried.
- `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--start-surface.md`: start-surface research.
- Cards in `Resources/Docs/Kanban/`, prefix `m03-terrain-modelling-2026-11-11--`: `calibration-run` (the dated Build notes at the end), `nonlinear-creep`, `texture-statistic`, `step-convergence`, `start-surface` (its "Author decisions" section), `process-pictures`, `calibration-method`.
- `Resources/Docs/Handoff/calibration-run-session.md`: the original run's rules (stop rule, tolerances, C3-only tuning, check.json isolation).

## Author decisions (already answered; do not re-ask)

- **Texture statistic:** used for tuning on C3 only. It uses the 50-200 m and 200-1000 m bands and passes when sim/real is between 0.5 and 2. The 20-50 m band was dropped with the move to 20 m.
- **Order:** steps 1-4 of the plan, with the start surface researched first (done).
- **Start surface (Q9-Q11):**
  - Flat start. The tuner may raise uplift x run length to at least about 610 m, because a flat start can't reach C3's 609 m max-min otherwise.
  - 0-1 m uniform per-cell roughness, with no smoothing and no tilt, pinned.
  - Sensitivity test of 0.1, 1 and 10 m roughness x 3 Seeds, after steps 1-2.
- **Process pictures:** the full set (8 panels), in the calibration report, made by plot.py for each round's best variant.
- **Creep speed:** `courant_factor` 0.5 was tested and is unstable, so it was dropped. The uplift ramp in the ring was tried and reverted. **Nonlinear creep is kept, on 20 m cells.**
- **20 m details:** the real C3 is averaged to 20 m before measuring, the 20-50 m band is dropped, and the sim tunes and bakes at 20 m (200 x 200 heightfield).
- `test_recipe` now expects `loopCount` 20, matching the seed42.json placeholder.
- Carried over: rainfall 860, bearing 90 (range 80-100), m 0.5, n 1, Seed 42, tune on C3 only, 12-round cap. Round 1 of the re-tune pauses for the author to look.

## Current state (2026-11-19)

| Card | Status | Note |
|---|---|---|
| nonlinear-creep (b10a) | ready-to-test | Test the run time and the tests. The schema validator is not installed, so that check is `unverified` |
| texture-statistic (b10b) | ready-to-test | Built at 10 m, then cut to 2 bands for 20 m. The tune.py `main()` table print is `unverified` |
| step-convergence (b10c) | backlog | Brief is on the card. Write `Tools/calibrate/converge.py` |
| start-surface (b10d) | backlog | Owns S4 in stack.py, NOISE_SIGMA_CELLS, startsurface.schema.json, test_stack.py |
| process-pictures (b10e) | backlog, unblocked | Brief below |

Code as it stands:
- `Tools/sim/consts.py`: CELL is 20.0 and NOISE_SIGMA_CELLS is 5.
- `Tools/sim/loop.py`: uses `TaylorNonLinearDiffuser(..., dynamic_dt=True)`.
- `Tools/sim/finish.py`: crop and flip only, no cap.
- `Tools/dem_stats.py`: has `SIM_CELL_M=20` and `coarsen()`. `tuning.json` is measured at 20 m.
- `Tools/calibrate/tune.py`: asserts the sim cell is 20 m.
- `Tools/calibrate/plot.py`: shows the real window at 20 m.
- All 5 `Tools/sim/tests/test_*.py` pass when run as scripts. pytest is not installed in `Tools/.venv`.

First score at 20 m (best_so_far_recipe, creep rate 0.005): 6/13 in tolerance, loss 2.488. Texture is 0.0017 of real for 50-200 m and 0.52 for 200-1000 m.

## Next steps, in order

1. **Process pictures.** Spawn one sonnet agent with the brief below. When it reports, run the tests and the hash check yourself.
2. **Step convergence.** Follow the card. Runs are cheap now (about 20 s each at 20 steps).
3. **Start surface.** Follow the card and the author decisions, then run the sensitivity table (0.1/1/10 m x 3 Seeds).
4. **Re-tune**, round 1. Include process.png for the best variant, then **pause for the author's look**. Then continue the rounds within the 12-round budget.

Open, not yet asked:
- `check.json` is still measured at 10 m and must be re-measured at 20 m before the single scoring run. Ask the author, and never read its numbers before scoring.
- Cards expecting a 400 x 400 heightfield, such as heightfield-to-meshterrain, need checking against 200 x 200.
- Still open from before: score.py, schema defaults and ranges citing the report, and the autopsy.

## Working rules learned this session

- **Tell the author before any run longer than about 1 minute**: what it is and how long it should take. Twice this session a silent 8-11 min run looked like a hang. Stop and ask if a fix attempt fails twice.
- Never tune unsourced placeholder dials to fit statistics; flag them (memory: no fudge dials).
- Agents never commit and never set `verified`. No git commits unless the author asks.
- Images: read only JPEGs 480 px wide or smaller (a hook blocks larger reads).
- Scratch run outputs in `Tools/data/sim_out/` from this session (`timing_*`, `courant_*`, `ramp_*`, `cell20_K0.005`) are disposable.

## Brief: process pictures (spawn as sonnet)

```text
Goal: save process snapshots during each sim run and draw a process picture for the calibration report.
Owns: Tools/sim/loop.py (snapshot hook only), Tools/sim/sim.py, Tools/sim/outputs.py, Tools/sim/tests/test_loop.py, Tools/sim/tests/test_outputs.py, Tools/calibrate/plot.py, Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--process-pictures.md (Build notes and status only).
May read, not edit: the rest of Tools/sim (stack.py builds the rock stack with Landlab LithoLayers; state.py), Tools/calibrate/tune.py, installed Landlab 2.11 under Tools/.venv/Lib/site-packages/landlab (Lithology/LithoLayers: how to read layer thickness and rock id per node), Tools/calibrate/best_so_far_recipe.json, Tools/data/tuning.json (C3 bounds; plot.py's real_window() already reads them).
Why: the author is a visual learner and wants to see what the tectonic setup produced before the drainage and erosion loop runs, then how the loop changes it. In this sim the setup does not shape the ground: it builds a hidden stack of tilted hard and soft layers plus a granite body, and uplift is added during the loop.
Spec:
- loop.py: run_loop gets an optional argument, e.g. snapshot_fractions=(), returning copies of the height field after step round(f * loopCount) for each fraction. Default: none, so behaviour is unchanged. Touch nothing else in loop.py (it uses nonlinear creep; the sim is on 20 m cells, so the Patch is 200 x 200).
- sim.py: before the loop, keep the start heights, the rock at the start surface (hard, soft, granite) and a west-east cross-section through the middle row of the Patch: rock id against depth below the start surface, down to 1000 m, 10 m vertical steps, read from the Lithology layers (granite shown as its own class). Ask the loop for fractions 0.25, 0.5, 0.75.
- outputs.py: write process.npz (float32 or small ints), cropped to the Patch and flipped north-up exactly like heightfield.tif: start, rock_start, snap_25, snap_50, snap_75, xsec, plus xsec depth step and the row it was cut on. heightfield.tif, stats.json and the other outputs must not change.
- plot.py: a function (and CLI use) that writes process.png into a variant dir: 8 panels in order: 1 cross-section (west on the left, east on the right, depth downward, colours for hard, soft, granite, with a legend); 2 rock at the surface at the start (same colours); 3 start surface; 4-6 snapshots at 25, 50, 75%; 7 final (heightfield.tif); 8 real C3. Panels 3-8 are hillshades with the same light (azimuth 315, altitude 45) and vertical exaggeration as compare.png, each titled with its relief (max minus min, m) because a hillshade hides height. Titles in plain words. Keep the figure readable at 1600 px wide.
Proxy that must pass: every Tools/sim/tests/test_*.py run as a script with Tools/.venv/Scripts/python.exe (pytest is not installed in the venv). Results check: run Tools/calibrate/best_so_far_recipe.json once before your change and once after (read Tools/sim/run.py for the CLI; outputs under Tools/data/sim_out/process_check_before and _after); heightfield.tif and stats.json hashes must match. Then run plot.py on the _after dir and make a <=480 px wide JPEG copy of process.png in the same dir to check labels are readable (reading a larger image is blocked by a hook).
Do not: commit, create worktrees, take screenshots, edit files outside Owns, change any dial default or range, touch Unreal files, run Tools/calibrate/tune.py rounds.
Card rule: when done, write Build notes on your card (checks run with their output; anything not verified marked `unverified`), then set its frontmatter status to "ready-to-test". Never "verified".
If the spec has a gap or a design choice it does not settle, stop and report it; do not guess.
Report back: files changed, test/check output, any choice you stopped on.
```
