---
id: "m03-terrain-modelling-2026-11-11--python-sim--stack"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--python-sim"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "c2"
---
# Stack: setup rules S1 to S4

Wave 1. Blocked by: none. Parent: [python-sim](m03-terrain-modelling-2026-11-11--python-sim.md); read its section "Split into sub-cards" first (module contract, known pitfalls).

Extract the setup half of `_simulate` in the first draft `Tools/sim/sim.py` (rock stack with `LithoLayers`, folding, granite disc, start surface with ring, uplift-noise profile) into `Tools/sim/stack.py` as `build_state(dials, rng) -> State`, and check the geometry is right. Do not edit `sim.py`. Read the Landlab 2.11 source in `Tools/.venv/Lib/site-packages/landlab/components/lithology/` if needed.

Owns: `Tools/sim/stack.py`, `Tools/sim/tests/test_stack.py`
May read, not edit: `Tools/sim/sim.py`, `Tools/sim/consts.py`, `Tools/sim/state.py`, `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md`

## Test & pass requirements

1. **State shape.** Check: `build_state` with ring 500 m returns a `State` with grid 500x500, `ring` = 50, arrays of length 250000.
2. **Same Seed, same start.** Check: two calls with `default_rng(42)` give identical start heights and granite mask; Seed 43 differs.
3. **Rock stripes are right.** Check: read `lith["K_sp"]` at the start surface. Expected: alternating kCap and kBase bands whose repeat distance along the dip direction is 2*T/tan(dip) within 15%, and constant along strike. This is the main check that the ridges can form.
4. **Granite.** Check: mask area is graniteShare x 16 km2 within 5%; share 0 gives an empty mask.
5. **Fold.** Check: foldAmplitude above 0 changes the stripe pattern; 0 leaves it identical to the unfolded case.
6. **Dome.** Check: `count > 0` raises `NotImplementedError`.
7. **Cost.** Check: setup time for ring 500 m is printed. Expected: reported (placeholder budget under 30 s; report back if over).

Run with: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_stack.py`

## Build notes

Made `Tools/sim/stack.py` (`build_state(dials, rng) -> State`, S1 to S4; Seed draws in order: start noise, granite centre, uplift profile) and `Tools/sim/tests/test_stack.py`. `sim.py` untouched.

**Bug found in the first draft (fixed in stack.py, still present in sim.py).** LithoLayers puts layer i's bottom at depth `f + z0s[i]`, clipped at 0. The draft's offset `f` was always 0 or more, so layer 0 (hard rock) covered the whole grid and there were no stripes at all (first run: `lith["K_sp"]` was kCap everywhere). Fix: shift `f` so its maximum is 0 (`f - f.max()`) and size the layer count from the range of `f`. The assemble task must use `stack.build_state`, not the `sim.py` setup.

Run: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_stack.py`. Real output:
```
7. setup time ring 500 m: 11.74 s (budget 30 s)
1. shape ok
2. same Seed identical, Seed 43 differs ok
3. stripe repeat 384.5 m vs expected 384.2 m (+0.1%), constant along strike ok
4. granite area within 5%, share 0 empty ok
5. fold changes stripes, amplitude 0 identical ok
6. dome count>0 raises NotImplementedError ok
```
1. Shape: 500x500 grid, ring 50, arrays 250000. Pass.
2. Seed: run with noiseAmplitude 5 so heights depend on Seed; seeds 42/42 identical, 43 differs. Pass.
3. Stripes: bearing 90, intensity 0.5, T 100 m, noise 0: K is only kCap/kBase, repeat along a row 384.5 m vs 384.2 m expected, K identical on every row (constant along strike). Tested for one dial set only. Pass.
4. Granite: shares 0.1 and 0.3 within 5% of share x 16 km2; 0 gives empty mask. Pass.
5. Fold: amplitude 150 differs from 0; amplitude 0 equals the unfolded case. Pass.
6. Dome: count 1 raises NotImplementedError. Pass.
7. Cost: 11.7 s (under the 30 s placeholder; ~12 s, so the loop budget should allow for it). Pass.

Unverified: stripes with noiseAmplitude above 0 (noise shifts the exposed boundaries slightly; not tested), other bearings, and that the stripe orientation is physically what the author wants (dip direction = bearing + 180 per the contract). Tests set dials by hand, not through `recipe.resolve`.
