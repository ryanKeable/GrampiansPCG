---
id: "m03-terrain-modelling-2026-11-11--direct-ridges"
status: "in-progress"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "b11x"
---
# Direct ridges: draw cuesta ridges, cut drainage, compare with C3

Source: reset to direct ridges (author, 2026-11-19, M03 card). Brief: `Resources/Docs/Handoff/m03-direct-ridges.md`.

Blocked by: none.

Owns: `Tools/ridges/` (new), `Tools/data/ridges_out/`, this card. Reads only: `Tools/erosion/` (the file writer), `Tools/landforms/` (C3 loader and checker), `Tools/dem_stats.py`.

**Rule changes for this card only (author, 2026-11-19):** ridge shape and spacing come from measuring C3, not from geology citations; tuning dials to match C3 is allowed, with every change logged. Still in force: Seed-only terrain randomness (Seed 42 only), held-out windows unopened, no commit.

## What it builds

1. **Ridges:** parallel cuesta ridges (a cuesta is a ridge with one steep face and one gentle face) drawn directly on a 200 x 200 grid of 20 m cells. Steep face east, gentle dip slope west. Strike, spacing, height and asymmetry from C3, plus Seed noise.
2. **Drainage erosion:** Landlab flow routing (D8 with depression routing), FastscapeEroder with one K everywhere, TaylorNonLinearDiffuser. No cliff rim at the edges.
3. **Compare:** hillshade beside C3's at the same scale, sun angle and grey stretch.

## Test & pass requirements

1. **A. Numbers:** `check.py`'s checker passes the 12 gating attributes listed in the brief on Seed 42.
2. **B. Eye check:** the five yes/no questions in the brief, answered from `best/3_compare.jpg` and `best/2_erosion.jpg`.
3. **Pictures:** every iteration has `1_ridges`, `2_erosion` and `3_compare` (JPEG at most 480 px wide and under 60 KB, PNG beside it); `log.md` has one row per iteration.
4. **Tests:** `Tools/.venv/Scripts/python.exe -m pytest Tools/ridges/tests -q` (same Seed gives the same field; drawn ridges have the requested strike).
5. **Held out:** `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/ridges` finds nothing.

## Author rulings after iteration 10 (2026-11-19)

- The pictures don't match even though the numbers do. Causes: `Resources/Docs/Explainers/m03-direct-ridges-relief-gap.md`.
- **One K everywhere is withdrawn** (inaccurate). Erosion will use K by rock; the rock map's source is not decided yet.
- **Round 2:** trace C3's crest lines (all crests over 20 m prominence), smooth them to their big bends, add Seed wobble, and tune until the crest comparison matches C3, **before** erosion. Numbers first, then the author's look. Runs in a fresh session. Brief: `Resources/Docs/Handoff/m03-traced-ridges.md`.

## Build notes

### Summary for the author

- I drew the ridges as a repeating cross-section copied from C3's shape: a steep east face (cliff over a concave foot), a short apron falling away from the cliff foot, then a long dip slope rising, gentle at its foot and steeper near the crest. The Seed makes the crest line wander, its height wobble, adds one water gap per ridge, and roughens the ground.
- Then I cut drainage into it with the old Landlab pieces, one K everywhere. To stop the edges forming a cliff rim, the model draws and erodes a 1 km margin round the Patch and crops it off, so the held edges sit outside the picture.
- **Numbers (A): pass, 12 of 12, at iteration 10 of 20.** The pass is knife-edge: drainage density is 1.8516 against a floor of 1.8506, and none of 11 nearby settings kept all 12. More erosion gives more streams but rougher valley floors, and the two pull against each other.
- **Eye check (B): not done.** A hook limits image reads to 15 per session and also blocked the helper agent, so iterations 7 to 10 were not looked at. The card stays `in-progress` until B is answered, by a fresh session or by you.
- Weakest match: asymmetry is 0.90 (range 0.79 to 3.21, aim 1.72). The west faces stay steeper than C3's (13.7 against 5.7 degrees).
- Look: `Tools/data/ridges_out/best/3_compare.jpg`. Log: `Tools/data/ridges_out/log.md`.

### A table, iteration 10 (Seed 42)

| Element | Attribute | Patch | C3 range | Result |
|---|---|---|---|---|
| Ridge line | strike (deg) | 3.6687 | -1.2 to 12.8 | pass |
| Ridge line | asymmetry | 0.9026 | 0.79 to 3.21 (C3 1.72) | pass |
| Ridge line | against-dip median slope (deg) | 13.0923 | 12.0 to 13.7 | pass |
| Ridge line | with-dip median slope (deg) | 13.6984 | 3.7 to 15.7 | pass |
| Ridge line | crest height median (m) | 633.4894 | 599 to 691 | pass |
| Ridge line | crest height max (m) | 761.6111 | 747 to 913 | pass |
| Valley floor | local relief (m) | 334.952 | 263 to 418 | pass |
| Valley floor | valley-floor slope (deg) | 7.7365 | 2.8 to 8.0 | pass |
| Valley floor | hypsometric integral | 0.2389 | 0.20 to 0.28 | pass |
| Drainage | drainage density (km/km2) | 1.8516 | 1.85 to 2.35 | pass |
| Drainage | stream bearing vs strike (deg) | 87.3872 | 48 to 89 | pass |
| No plateau | high-ground share (%) | 0 | 0 | pass |

The checker was called through `check.check_field`, the same function `check.py`'s command line uses. Its JSON is moved into each iteration folder as `landform_check.json`, so card 19's `Tools/data/landforms_out/heightfield.json` is not overwritten.

### Dials tuned (iteration 10, from `Params` defaults to the values in `best/result.json`)

Measured from C3: strike 4.7 deg, spacing 3000 m (4 crests on three E-W profiles: 4000 / 1.33), first crest 1300 m east of the west edge. Tuned: crest 790 m at the centre, falling 130 m/km south; floor 340 m, falling 18 m/km south; scarp 550 m wide (shape 1.5); apron 40 m over a 700 m floor; dip-slope shape 2.2 (concave); crest wander 200 m over 1200 m; crest wobble 60 m; ground noise 12 m at 150 m, scaled by slope; K 3.5e-6, m 0.5, n 1; creep 0.0025 m2/yr, critical slope 1.0; 0.7 Myr in 100 steps. Erosion time and K are tuning numbers, not real ages.

### Files

- `Tools/ridges/model.py`: `Params`, `draw_ridges`, `erode`, `crop`. `run.py`: one iteration (files, pictures, check). `pictures.py`: the three sheets. `sweep.py`: a diagnostic that prints the 12 numbers for one dial set and writes no files. `c3ref.py`: C3 loader. `tests/test_ridges.py`.
- `Tools/data/ridges_out/iter_1` to `iter_10`, `best/` (iteration 10), `log.md`. The heightfield files use the card 11 format, written by `erosion.outputs.write_outputs`.

### Checks run (2026-11-19)

- Tests: `2 passed`.
- Held-out grep on `Tools/ridges`: no match.
- Iteration 10 re-run: same 12 values (deterministic on this machine).
- JPEG sizes in `best/`: 17 KB, 38 KB, 33 KB, all 480 px wide.
- `unverified`: the eye check (B), and the same result on another machine.

### Round 2: traced ridges (2026-11-19)

- **Summary for the author:** C3 has 3 ridge lines, not 13 crests. The traced pieces are parts of a full-length main ridge, a bench that leaves and rejoins it in the north, and an east ridge at or past the east edge. A traced crest "ends" where it stops passing the 20 m prominence test, but the ridge carries on, so lines end only where they merge or leave the window. Each line's position and height are smoothed at 1 km. Its cross-section is measured from C3 row by row: foot distance and height on each side, and how bulging each face is. The Seed wiggles the crest zone (45 m at 80 m) and its height (15 m at 400 m), and iteration 10's roughness stays.
- **Match test: 4 of 5 at iteration 6 of 20.** Crests per east-west line match on 4 of 6, and 5 are needed. Row 110's C3 crest is under 20 m prominence, so it's never traced. Row 80's is a 120 m crest, below the 1 km smoothing. I stopped after two fixes on the counts.
- Pictures: `Tools/data/ridges_out/traced_6/1_crests.jpg`, `2_heights.jpg`, `3_compare.jpg`. Log: `Tools/data/ridges_out/log.md`, "Round 2".
- **Visible, not fixed:** short lines end in straight cuts, from the 200 m end taper (placeholder).
- Placeholders added (method settings, not sourced): axis grouping (60 m, 90 %), gap bridge (200 m), piece joining (10 cells), foot rule (40 m rise, 60 m profile smoothing), foot decay (300 m), wiggle reach (200 m), end taper (200 m).
- Checks: `pytest Tools/ridges/tests -q` gave `4 passed`, including the new tests that C3's lines and the Seed 42 field each come out the same twice. The held-out grep matches only the output name `landform_check.json`: the pattern `check.json` is a substring of it, as in round 1's `run.py`. No held-out window is read. The JPEGs in `traced_6` are 480 px wide, 14 to 30 KB.
- `unverified`: the same result on another machine. The look is the author's call.
- **Iterations 7 to 9 (after the author's review of iteration 6):** one line on C3's cliff top, control points every 500 m, the ground from C3's measured across-ridge profile smoothed along the ridge, and a Seed 2-D warp. Iteration 7 matches the big shape best but scores 3 of 5. Its stripes running along the ridge come from the profile method. Two fixes (smoothing across the profile) cost crests and scored 2 of 5. Stopped and shown to the author. Code: `TracedParams.profile`, `cliff_top`, `profile_line`, `draw_profile` in `Tools/ridges/traced.py`.
- **Erosion and spacing checks (2026-11-19, author's requests):** eroding iteration 7 (hard band along the cliff, placeholder) cut a comb of straight channels. Research on network-first methods: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--network-first-terrain.md`. Spacing check (`Tools/ridges/spacing_check.py`): valley spacing, branch counts and channel density are already close to C3's; the difference is channel straightness (grid-direction runs). Landlab's eroders can't take multi-direction routing; a per-cell start roughness (placeholder) brings straightness from 76 % to 45 to 51 % (C3 62 %). Details in `Tools/data/ridges_out/log.md`.

## Parked 2026-11-19 (author)
Round 2 stalled. The work moves to `m03-terrain-modelling-2026-11-11--procgen-relief` (tested proc-gen techniques, validated against a C3 feature schema). Results here stay as evidence; status left for the author to set.
