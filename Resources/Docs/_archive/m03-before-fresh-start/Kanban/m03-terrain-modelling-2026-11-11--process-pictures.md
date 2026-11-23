---
id: "m03-terrain-modelling-2026-11-11--process-pictures"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b10e"
---
# Process pictures in the calibration report

Author request 2026-11-19: "more images of the process in the report: I want to see the outcome of the tectonic shift sim before the drainage and erosion looping occurs". Agreed set (author, same day): west-east cross-section of the layer stack, rock at the surface at the start, start surface, loop snapshots at 25, 50 and 75%, final next to real C3. Made by `Tools/calibrate/plot.py` for each round's best variant. Left out: an animation of every step, 3D views.

Blocked by: [nonlinear-creep](m03-terrain-modelling-2026-11-11--nonlinear-creep.md) (same file, `loop.py`).

Owns: `Tools/sim/loop.py` (snapshot hook only), `Tools/sim/sim.py`, `Tools/sim/outputs.py`, `Tools/sim/tests/test_loop.py`, `Tools/sim/tests/test_outputs.py`, `Tools/calibrate/plot.py`, this card.

## Test & pass requirements

1. **Results unchanged.** Check: `heightfield.tif` and `stats.json` hashes for one recipe before and after. Expected: identical.
2. **Process file.** Check: each run writes `process.npz` with the start surface, rock at the start surface, three snapshots and the cross-section, cropped and north-up like `heightfield.tif`. Expected: present.
3. **Picture.** Check: `plot.py` writes `process.png` with 8 labelled panels (cross-section with legend and west/east marked; every hillshade titled with its relief). Rendered and looked at for readable labels; look and feel is the author's call. Expected: present.
4. **Tests pass.** Check: `Tools/.venv/Scripts/python.exe -m pytest Tools/sim/tests -q`. Expected: all pass.

## Build notes

Built 2026-11-19. Changes: `loop.py` (`run_loop(..., snapshot_fractions=())`, copies after step max(1, round(f * loopCount)) returned in `rep["snapshots"]` only when asked), `sim.py` (`_setup_picture` before the loop, fractions 0.25/0.5/0.75, snapshots cropped with `finish`), `outputs.py` (`process=None` argument, writes `process.npz`), `plot.py` (`plot_process`, called by the CLI when `process.npz` exists), tests in `test_loop.py` and `test_outputs.py`.

Checks run:
- Results unchanged: `best_so_far_recipe.json` run before (`sim_out/process_check_before`) and after (`process_check_after`). sha256 heightfield.tif e5d8053e...87cf63 both; stats.json aa29bd4c...c5214ba both. Identical (also re-checked after fixing a layer-order bug in my first draft).
- Process file: `process.npz` has start (200x200 float32), rock_start (200x200 int8: 1 hard, 2 soft, 3 granite), snap_25/50/75 (float32), xsec (100 depths x 200 columns int8, 10 m steps, 0-990 m), xsec_depth_step_m=10, xsec_row_north_up=99. Cross-section top row equals rock_start on that row (100% match).
- Picture: `plot.py` wrote `process.png` (1600x840) with 8 panels; read a 480 px JPEG copy (`process_480.jpg`): panel titles, legend and axis labels readable. Look and feel is the author's call.
- Tests: pytest is not installed in the venv, so each file was run as a script with `Tools/.venv/Scripts/python.exe`: test_finish, test_loop (new check 9: snapshot at 50% equals a 2-step run), test_outputs (new extra check: process.npz only when asked), test_recipe, test_stack. All exit 0.

Choices to confirm:
- Granite in the cross-section fills its whole column down to 1 km (the sim treats granite as a disc with no depth, K applied at the surface only).
- Hillshades use `vert_exag=2, dx=10, dy=10` exactly like compare.png, although cells are 20 m (so the real exaggeration is about x4; compare.png's "vert x2" label is off). Not changed, to match compare.png.
- Cross-section row is grid row ring+100 (south of the exact centre line by half a cell); stored north-up index 99.
- Reads Lithology private `_layers` and `_rock_id_name`; Landlab 2.11 has no public per-layer id accessor. Layers are stored oldest first, so the arrays are flipped to top first.
- `plot.py` panel 8 is real C3; the middle row of this run's cross-section had no granite (unverified for other seeds).

## Frozen 2026-11-19

Reference only; not to be tested to `verified`. The Landlab sim is frozen by the M03 reshape grill (author, 2026-11-19; decisions in the M03 card). The geometric Python tool gets its own cards.
