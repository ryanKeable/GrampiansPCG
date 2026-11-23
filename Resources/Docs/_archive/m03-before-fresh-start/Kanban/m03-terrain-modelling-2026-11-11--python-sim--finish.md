---
id: "m03-terrain-modelling-2026-11-11--python-sim--finish"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--python-sim"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "c4"
---
# Finish: slope cap and crop

Wave 1. Blocked by: none. Parent: [python-sim](m03-terrain-modelling-2026-11-11--python-sim.md); read its section "Split into sub-cards" first (module contract, known pitfalls).

Extract `_relax_slopes` and the crop at the end of `_simulate` in the first draft `Tools/sim/sim.py` into `Tools/sim/finish.py` as `finish(z, dials, ring) -> ndarray`. Pure numpy, no Landlab. Scree and outwash apron stay unapplied: leave the `shortcut:` comment saying so and why. Do not edit `sim.py`.

Owns: `Tools/sim/finish.py`, `Tools/sim/tests/test_finish.py`
May read, not edit: `Tools/sim/sim.py`, `Tools/sim/consts.py`

## Test & pass requirements

1. **Cap holds (revised by author, 2026-11-18).** (a) Check: a single steep scarp (ledge 300 m between two flat areas, 0.5 m noise), criticalSlope 1. Expected: after `finish` no axis-neighbouring pair exceeds the cap by more than 0.1%. (b) Check: the 500x500 noisy steep surface. Expected: the count and share of axis pairs still over the cap are reported, not asserted. The slope-3 cone is a known limit (comment in the test), not a requirement.
2. **Mass kept.** Check: sum of the full array before the crop equals the sum after relaxation within 1e-9 relative (test the relax step directly).
3. **Gentle ground untouched.** Check: a surface already under the cap is unchanged before the crop.
4. **Crop and flip.** Check: input (n, n) with n = 400 + 2*ring returns (400, 400) float64, equal to the centre of the input flipped so row 0 is the north row.
5. **Cost.** Check: time on a 500x500 noisy steep surface printed. Expected: reported.

Run with: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_finish.py`

## Build notes

**Made:** `Tools/sim/finish.py`: `_relax_slopes(z, cap, max_sweeps=1500)` (copied from the draft; sweep default raised from 300 to 1500, stops early when no pair moves), `count_over_cap(z, cap) -> (count, share)` (axis pairs over cap by more than 0.1%), and `finish(z, dials, ring)` (copy, relax with `criticalSlope`, crop the ring, flip north-up, contiguous float64, shape assert, `shortcut:` comment for scree and outwash). `Tools/sim/tests/test_finish.py`: six checks; the runner reports each and exits non-zero on any failure. `sim.py` not edited.

**Results** (narrow test, Tools/.venv python, last run, exit 0, "test_finish: all checks passed"):
1a. **Scarp cap: PASS.** Ledge 300 m (30x cap*cell, kept as written, not shrunk), 500x500 with ring 50, 0.5 m noise: worst axis-pair slope after finish = 1.000254 (limit 1.001). Time 14.71 s.
1b. **Noisy steep 500x500 (reported, not asserted):** axis pairs still over cap by more than 0.1% after finish = 252361 (79.0605% of pairs), worst slope 2.300. Time 12.54 s. Cone slope 2 plus 40 m noise. This is a finding: on this ground the cap does not hold even at 1500 sweeps.
2. **Mass kept: PASS.** Before and after 291010152.383209, relative diff 0.000e+00 (limit 1e-9).
3. **Gentle ground untouched: PASS.** Relax leaves the surface bit-identical; finish equals the flipped centre.
4. **Crop and flip: PASS.** (440, 440) input gives (400, 400) float64 equal to the flipped centre; row 0 is north; input unchanged.
5. **Cost: PASS (reported).** 12.912 s on the 500x500 noisy steep surface (1500 sweeps).

**Known limit (comment in test, not asserted):** a cone of slope 3 under cap 1 stays near 3.0 at 300 sweeps and 2.86 at 3000 (measured before the default change).

**Unverified:** the cap check covers only axis neighbours, as the draft does; diagonals are not checked. Cross-machine timing is not measured.
