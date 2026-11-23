---
id: "m03-terrain-modelling-2026-11-11--python-sim"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T03:51:30.049Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "a1"
---
# Python simulation (Landlab prototype)

Blocked by: [terrain-rules](m03-terrain-modelling-2026-11-11--terrain-rules.md), [schemas-extend](m03-terrain-modelling-2026-11-11--schemas-extend.md)

Brief bullet 2, first half: "build an offline simulation of those forces ... (Python prototype first)". Build the loop from the rules: flow routing, drainage area, stream-power cutting with per-rock erodibility, hillslope smoothing, uplift, then repeat (step order from `landscape-evolution-models`). Input is a recipe JSON (Seed plus dials) validated against the schemas. Output is a heightfield and the same statistics `dem-stats` measures, so the two can be compared. Landlab is MIT; it lives in `Tools/.venv`.

Rules: state the hypothesis before building (`~/.claude/PROTOTYPE-PROCESS.md`), treat undecided details (grid size, step count, time step) as placeholders, close with a short process/outcome autopsy. Terrain randomness comes only from the Seed. Do not tune against the DEM here; that is `calibration-run`.

Hypothesis to state (author edits): the rules in `terrain-rules` are enough to make parallel tilted ridges with steep scarps and gentler dip slopes from a Seed; wrong if the output is smooth noise or a single drainage tree with no ridge structure.

Owns: `Tools/sim/**`, `Tools/data/sim_out/**`.

## Test & pass requirements

1. **Hypothesis written first.** Check: it is in the Build notes before the first code. Expected: present, with what would make it wrong.
2. **Runs from a recipe.** Check: `Tools/.venv/Scripts/python.exe Tools/sim/run.py <recipe.json>` for Seeds 42, 1337, 2026. Expected: exit 0, one heightfield file each, recipe copied beside it.
3. **Seed only randomness.** Check: run Seed 42 twice on this machine and compare the files. Expected: identical, or the difference is reported. Cross-machine sameness stays `unverified`.
4. **Bad recipe rejected.** Check: a recipe that fails the schema is refused before any simulation step. Expected: clear error, exit non-zero.
5. **Stats comparable.** Check: the output carries the `dem-stats` statistics in the same JSON shape. Expected: a diff against `window_a_stats.json` runs.
6. **Stability.** Check: no NaN or negative-area cells; a report of grid size, step count and run time. Expected: present.
7. **Autopsy and verdict.** Check: the hypothesis verdict (right or wrong and why) and a short autopsy. Expected: present. Whether the result looks like the Grampians is the author's call.

## Split into sub-cards (orchestrated 2026-11-18, author asked)

The sim is cut into modules with disjoint files so the pieces build in parallel. A first single-file draft (`Tools/sim/sim.py`, `run.py`, `compare.py`, recipes) already exists: tasks extract from it and tidy; they do not start from nothing. `sim.py` is edited only by the assemble task in wave 2.

```mermaid
flowchart LR
  R["recipe: validate + resolve dials"] -->|"flat dials dict, Seed rng"| ST["stack: S1-S4 setup"]
  ST -->|"State: grid, lith, granite, uplift_shape"| LP["loop: L1-L4"]
  LP -->|"State with final heights"| FN["finish: F1 slope cap, crop ring"]
  FN -->|"400x400 north-up heights"| OUT["outputs: tif, stats, report, hillshade"]
  OUT -->|"modules composed by"| AS["assemble: sim.py + run.py + timing"]
```

Simplified: arrows show what is handed on, not every import. Assemble also calls recipe, stack, loop and finish directly.

| Wave | Card | Model | Owns |
|---|---|---|---|
| 1 (parallel) | [recipe](m03-terrain-modelling-2026-11-11--python-sim--recipe.md) | haiku | `Tools/sim/recipe.py`, `tests/test_recipe.py`, `recipes/seed*.json`, `recipes/bad.json` |
| 1 | [stack](m03-terrain-modelling-2026-11-11--python-sim--stack.md) | sonnet | `Tools/sim/stack.py`, `tests/test_stack.py` |
| 1 | [loop](m03-terrain-modelling-2026-11-11--python-sim--loop.md) | sonnet | `Tools/sim/loop.py`, `tests/test_loop.py` |
| 1 | [finish](m03-terrain-modelling-2026-11-11--python-sim--finish.md) | haiku | `Tools/sim/finish.py`, `tests/test_finish.py` |
| 1 | [outputs](m03-terrain-modelling-2026-11-11--python-sim--outputs.md) | haiku | `Tools/sim/outputs.py`, `compare.py`, `tests/test_outputs.py` |
| 2 | [assemble](m03-terrain-modelling-2026-11-11--python-sim--assemble.md) | sonnet | `Tools/sim/sim.py`, `run.py`, `recipes/timing.json`, `recipes/seed*.json` (loop count and step only), `Tools/data/sim_out/**` |
| 3 | orchestrator gate: this card's tests 2 to 7 | n/a | Build notes of this card |

### Module contract (all in `Tools/sim/`, top-level imports; tests insert `Tools/sim` and `Tools/` in `sys.path`)

- `consts.py`, `state.py`: written by the orchestrator, read-only for tasks.
- **Dials** = flat dict name to float, from `recipe.resolve`. Names: bearing, intensity, layerThickness, foldAmplitude, foldWavelength, graniteShare, count, noiseAmplitude, ringWidth, rainfall, kCap, kBase, diffusivity, upliftRate, alongRidgeNoise, criticalSlope, outwashGradientCap, screeAmount, loopCount, timeStep.
- `recipe.py`: `class RecipeError(Exception)`; `validate(recipe: dict) -> None` (raises RecipeError); `resolve(recipe: dict, rng) -> dict` (the dials; draws from `rng` only for range dials); `load(path) -> dict`.
- `stack.py`: `build_state(dials: dict, rng) -> State` (S1 to S4; draws from `rng` for start noise, granite centre, uplift-noise profile, in that order).
- `loop.py`: `run_loop(state: State, dials: dict, log=print) -> dict` (L1 to L4 x loopCount, mutates the grid heights; returns `{"loop_count", "time_step_years", "negative_area_cells"}`).
- `finish.py`: `finish(z: ndarray, dials: dict, ring: int) -> ndarray` (`z` = (n, n) heights, row 0 = south; slope cap F1, crop the ring, flip to north-up; returns (400, 400) float64).
- `outputs.py`: `write_outputs(out_dir: Path, recipe: dict, z: ndarray, report: dict, log=print) -> dict` (writes `heightfield.tif`, `recipe.json`, `stats.json`, `run_report.json`, `hillshade.png`; returns the stats dict from `dem_stats.measure`).
- Seed rule: one `numpy.random.default_rng(seed)` made in `sim.py`; it goes first to `resolve` then to `build_state`. No other random source anywhere.
- Plain-assert tests, run as `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_<name>.py` (no pytest installed; do not install it).

### Known pitfalls from the first draft
- `LithoLayers` wants `function=lambda x, y: <array>` with only two local names (it counts `co_varnames`).
- `lith.rock_id` must be set (to the soft id 2) before `lith.run_one_step()`, because creep deposits.
- Dome `count > 0` is not implemented: raise `NotImplementedError`.
- A 20-step run on the 500x500 grid did not finish in the time I watched (interrupted; cause unknown, per-step cost not measured). The loop and assemble tasks must measure seconds per step on 2 to 3 steps first and report back if a step costs over 10 s.
- Scree and outwash apron are validated and recorded but not applied (`shortcut:` comment in the draft). Keep that, stated in the finish card.
- Squeeze bearing placeholder is 63.4 (the dial says ridges run at right angles to it, window A's across-ridge bearing is 63.4), not the 153.4/333.4 in the schema note. Dip direction = bearing + 180.


## Build notes

### Hypothesis (written 2026-11-18, before any code)

**Right if:** the rules in `terrain-rules` (tilted hard and soft rock stack, stream-power cutting with K per rock, creep, even uplift) are enough to make parallel tilted ridges, with steep scarps on one side and gentler dip slopes on the other, from a Seed alone.
**Wrong if:** the output is smooth noise, or one drainage tree with no ridge structure (no dominant ridge wavelength in the FFT, no slope asymmetry across ridges).
Placeholders (not decided, revisited at the end): grid size, loop count, time step, every unmeasured dial.

### Split and build (2026-11-18, orchestrated)

Built as six sub-cards (recipe, stack, loop, finish, outputs, assemble); all `ready-to-test`. Module contract and pitfalls are in "Split into sub-cards" above. Wave 1 (5 agents in parallel) then wave 2 (assemble). I re-ran every child's narrow test myself; all pass.

**Draft bugs the agents found and fixed:** (stack) layer depth was never negative, so hard rock covered the whole grid and no stripes could form; (loop) rock layers advected at fixed boundary nodes, and float round-off flipped surface cells to soft rock; (recipe) dome `count` was never filled, and an unset dial whose default is itself unset raised KeyError; (loop) a raw white-noise start surface made about 48,800 pits per step, so pit filling took 39 of 40 s. That was the earlier hang.
**Landlab runoff question (terrain-rules open question):** doubling `rainfall` exactly doubles `surface_water__discharge` in Landlab 2.11 (loop card, req 4).

### Placeholders used (all "placeholder, not calibrated"; `calibration-run` replaces them)

| Dial / setting | Value | Status |
|---|---|---|
| bearing | range 53.4 to 73.4, centre 63.4 | placeholder. By the dial's own definition (ridges at right angles to it) window A's across-ridge 63.4 is the bearing; the schema note's 153.4/333.4 reads the other way. Author to settle |
| dip direction | bearing + 180 | my reading of "slabs tilt toward the side they moved to" |
| intensity to dip | dip = 10 + 35 x intensity degrees (0.5 gives 27.5) | mine, no source |
| layerThickness | 450 m | placeholder (gives stripe period 2T/tan(dip) = 1729 m) |
| foldAmplitude / foldWavelength | 0 / 2000 m | default off / placeholder |
| graniteShare | 0.1 (one disc, Seed-placed centre) | placeholder; granite K = kBase (placeholder, granite K is an open question) |
| noiseAmplitude, ringWidth | 50 m, 500 m | placeholders; noise smoothing sigma 10 cells is a code constant, not a dial |
| rainfall | 860 mm/yr | sourced [A] |
| kCap, kBase | 1e-8, 3e-7 | `unverified` placeholders (sandstone-erodibility-k) |
| diffusivity | 0.001 m2/yr | placeholder (compilation range 1e-7 to 1e-1) |
| upliftRate | 2e-5 m/yr | `unverified` placeholder |
| alongRidgeNoise | 0 | default off |
| criticalSlope | 1.0 (45 degrees) | placeholder; applied by the finish step |
| outwashGradientCap, screeAmount | 0.05, 0 | validated and recorded only; NOT applied (`shortcut:` in finish.py) |
| loopCount x timeStep | 20 x 100,000 yr (2 Myr) | placeholder, about 3.5 to 4.5 min per run. Creep deposits count as soft rock (id 2) |

### Test results (I ran these; 2026-11-18)

| # | Result |
|---|---|
| 1 Hypothesis first | Pass. Written above, before the first code. |
| 2 Runs from a recipe | Pass. Seeds 42, 1337, 2026: exit 0, each folder has heightfield.tif (float32, 400x400), recipe.json, stats.json, run_report.json, hillshade.png. 211 to 281 s each (500x500 grid cropped to 400x400, 20 steps). |
| 3 Seed only randomness | Pass on this machine. Seed 42 run twice: `cmp` says heightfield.tif and stats.json byte-identical. Cross-machine sameness `unverified`. |
| 4 Bad recipe rejected | Pass. `bad.json` (bearing 450): "RECIPE REFUSED ... dials/squeeze/bearing/value: 450 is greater than or equal to the maximum of 360", exit 2, no output folder created. |
| 5 Stats comparable | Pass. `stats.json` has window, method, stats with the same 30 scalar keys as `window_a_stats.json`; `compare.py` prints real, sim, gap for all of them (it is a diff, not a score). |
| 6 Stability | Pass. 0 NaN and 0 negative-area cells in all four runs. Grid 500x500 (400 Patch + 50-cell ring each side), cell 10 m, 20 steps, run time above. |
| 7 Verdict and autopsy | Below. |

### Pivot note (2026-11-18)

Author moved the tuning window from A to C3 after this card's runs. The runs above are untouched placeholders and were not tuned on either window. Comparisons above are vs A; the same compare against C3 is `compare.py Tools/data/window_c3_stats.json <run>/stats.json`. The squeeze-bearing placeholder (63.4) is A's and is pending a C3 value (measured: FFT 90, gradient tensor 88, coherence 0.33; on A the tensor gave 33 vs FFT 63.4, so the two methods disagree there).

### Hypothesis verdict: not confirmed

The rules did not make ridges at the card's placeholder run length, and only weakly at a much longer one.

Method: average the heights across strike to get one profile along the dip direction, fit a sine at the expected stripe period (1729 m), and compare its amplitude with the same fit along 12 other directions (the "null"). Also compare slope on dip-slope versus scarp sides. Helper scripts were in my scratchpad and are not saved in the repo.

| Run (Seed 42 unless noted) | model time | relief p95-p5 | amplitude at 1729 m | null median / max | dip slope / scarp slope | cells over 45 deg |
|---|---|---|---|---|---|---|
| 20 x 1e5 yr (placeholder) | 2 Myr | 139 m | 8.0 m | 6.8 / 16.5 | 0.94 | 0.01% |
| Seed 1337, same | 2 Myr | 131 m | 3.9 m | 6.2 / 10.2 | 1.01 | 0.02% |
| Seed 2026, same | 2 Myr | 131 m | 5.5 m | 3.7 / 6.9 | 1.07 | 0.00% |
| 20 x 1e6 yr | 20 Myr | 82 m | 2.9 m | 4.9 / 11.3 | 1.06 | 0.00% |
| 20 x 3e6 yr | 60 Myr | 283 m | 37.0 m | 13.3 / 34.5 | 0.91 | 11.3% |

- **At 2 and 20 Myr: wrong.** Amplitude at the stripe period is at the null level, the FFT ridge bearings (26.6, 14.0, 158.2 degrees) do not match the squeeze axis (about 69, 71, 57), and the 1789 m "ridge spacing" is the same in every run, so it is a Fourier-bin artefact, not a ridge. At 2 Myr uplift is 40 m against 50 m of start noise, so erosion has not had time to cut the rock stripes. (Why the 1e6 run has less relief than 1e5 is not investigated.)
- **At 60 Myr: weak signal.** Amplitude 37 m at the expected period, R2 0.42, best-fit period 1550 m, dip slopes gentler than scarps (0.91), 11% of cells over 45 degrees. But 37 m is only just above the null maximum (34.5 m), and the null directions share some of the same signal at oblique angles, so this does not clearly separate. I call it suggestive, not shown.
- **Not tested:** whether longer time, a higher K contrast, or a larger layer thickness fixes it; those are dial choices for `calibration-run`. Whether the Grampians look like it is the author's call. Hillshades for the author: `Tools/data/sim_out/hyp_3e6/hillshade.png` (60 Myr) and `Tools/data/sim_out/seed42/hillshade.png` (placeholder run).
- **DEM gaps, not scored here:** heights sit near 0 (the sim has no base height), relief 139 m against 480 m, median slope 28% against 41%, cells over 45 degrees 0.01% against 3.8%. Placeholder run only; no tuning was done.

### Autopsy (process and outcome)

- **What worked:** splitting by data hand-off with a written contract let five agents build and test in parallel with no file collisions. Having each agent test on its own small hand-built input, not on the others' output, kept wave 1 independent. Re-running every test myself caught nothing wrong, but it caught the finish failure sooner than reading reports would have.
- **What went wrong:** the first draft was a single file I never ran end to end. It held four real bugs that only per-module tests exposed. My own first analysis used the wrong search band (150 to 1000 m for a 1729 m stripe period); I caught it from the numbers. The first timing run was left to run in the foreground and was interrupted.
- **Placeholders that mattered:** run length decided the answer, so "time step is a placeholder" was the real hypothesis variable. Model time of 2 Myr was too short; 60 Myr is only borderline. Next time, pick the run length from the stripe-cutting rate (K, uplift) before building.
- **Finish step:** the slope cap converges slowly on steep ground (1500 sweeps, about 13 s). On the 60 Myr run 11% of cells are over 45 degrees, so the cap is worth re-checking in `calibration-run`.
- **Cost:** about 9 s per step at 500x500 here against 2.3 s in the loop agent's hand-built test; likely more pits after setup (unverified). 200 steps would take about 30 min.

Not verified: cross-machine determinism; the cap check covers only axis neighbours; stack stripe test used one dial set; bearing other than 90 untested until these runs, where stripes were not examined directly.
