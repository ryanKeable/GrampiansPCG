---
id: "m03-terrain-modelling-2026-11-11--python-sim--loop"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--python-sim"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "c3"
---
# Loop: rules L1 to L4

Wave 1. Blocked by: none. Parent: [python-sim](m03-terrain-modelling-2026-11-11--python-sim.md); read its section "Split into sub-cards" first (module contract, known pitfalls).

Extract the loop half of `_simulate` in the first draft `Tools/sim/sim.py` (flow routing, stream power with K per rock, creep, uplift with the rock layers rising) into `Tools/sim/loop.py` as `run_loop(state, dials, log) -> dict`. Test it on a small hand-built state in your own test file (a 60x60 grid with a 2-rock `LithoLayers`), so you do not wait on the stack task. Do not edit `sim.py`. The first draft stopped with a `rock_id` error and was never timed.

Owns: `Tools/sim/loop.py`, `Tools/sim/tests/test_loop.py`
May read, not edit: `Tools/sim/sim.py`, `Tools/sim/consts.py`, `Tools/sim/state.py`, `Tools/dem_stats.py` (for a working `FlowAccumulator` example)

## Test & pass requirements

1. **Runs.** Check: 5 steps on the small state. Expected: exit 0, heights finite, no NaN.
2. **Uplift.** Check: with erosion and creep set negligible, mean core height rises by upliftRate x timeStep x steps within 1%, and the rock layers rise with it (surface K pattern unchanged).
3. **Hard versus soft.** Check: on a two-rock test, the soft-rock cell lowers more than the hard-rock cell under the same flow. Expected: yes.
4. **Runoff.** Check: doubling `rainfall` roughly doubles the max `surface_water__discharge` in Landlab 2.11. Expected: result recorded in Build notes (answers the terrain-rules open question on the Landlab runoff input).
5. **Report.** Check: return dict has `loop_count`, `time_step_years`, `negative_area_cells` = 0.
6. **Repeatable.** Check: two runs from identical states give identical heights.
7. **Cost.** Check: seconds per step on a 500x500 grid, measured on 2 to 3 steps. Expected: reported; if over 10 s per step, stop and report back with the profile.

Run with: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_loop.py`

## Build notes

Made `Tools/sim/loop.py` (`run_loop(state, dials, log=print) -> dict`, L1 to L4 x loopCount) and `Tools/sim/tests/test_loop.py` (60x60 hand-built state, 2-rock LithoLayers). Run: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_loop.py`, exit 0, output "all ok".

| # | Result (real output) |
|---|---|
| 1 Runs | 5 steps, heights finite, no NaN: pass |
| 2 Uplift | erosion and creep ~0 (K = 0, diffusivity 1e-12): mean core rise 0.4958 vs expected 0.5 (0.8%, inside 1%); surface K pattern identical to start: pass |
| 3 Hard v soft | mean lowering soft 0.00770 m vs hard 0.00077 m: pass |
| 4 Runoff | max `surface_water__discharge` 51400 at rainfall 500 and 102800 at 1000: ratio 2.0, so Landlab 2.11 scales discharge linearly with `runoff_rate` (answers the terrain-rules open question) |
| 5 Report | `{'loop_count': 5, 'time_step_years': 100.0, 'negative_area_cells': 0}`: pass |
| 6 Repeatable | two runs from identical states, heights `array_equal`: pass |
| 7 Cost | 500x500, 3 steps: 2.30 s per step with Gaussian-smoothed start noise (sigma 10 cells, like the sim's). With unsmoothed white noise it was 20.9 s per step (profile: 39 of 40 s in `DepressionFinderAndRouter`, ~48,800 pits per step). So the first draft's stall is likely a pitty start surface; smoothing keeps it under 10 s. |

Two bugs fixed that the first draft had (carry into assemble, nothing else to do there since it calls `run_loop`):
- Boundary nodes are not uplifted but the draft advected the rock at all nodes, which eroded boundary layers. `run_loop` zeroes advection at non-core nodes.
- Float round-off left some cells a hair above last height plus advection. Landlab reads that as deposition and flips the surface to soft rock (rock 2), changing the K pattern. `run_loop` snaps changes under 1e-9 m to zero before `lith.run_one_step()`. Real creep deposits are untouched.

Gap for the stack task (not mine to fix): the draft's depth offset `f_all` is >= 0, and with a non-negative offset Landlab leaves the first layer at the surface everywhere (checked: all-hard K on a test grid; a negative offset gave a hard/soft mix). The stack must make the offset cross the surface, for example subtract its mean or max, and size the layer stack to cover the spread (a spread bigger than the stack raises "thickness of zero").

Unverified: only checked the 500x500 time on this machine, on a hand-built state (not the real stack); real per-step cost depends on pit count after setup. Test 4 used `loopCount=1`.

