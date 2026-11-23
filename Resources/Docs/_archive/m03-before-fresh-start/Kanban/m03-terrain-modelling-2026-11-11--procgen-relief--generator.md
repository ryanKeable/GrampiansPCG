---
id: "m03-terrain-modelling-2026-11-11--procgen-relief--generator"
status: "in-progress"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-22T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12c"
---
# Generator: base shape, rock layers and pre-erosion detail

Parent: `m03-terrain-modelling-2026-11-11--procgen-relief`. Brief: `Resources/Docs/Handoff/m03-procgen-relief.md`.

**Unpaused (author approved the methods plan, 2026-11-22):** build from `Resources/Docs/Explainers/m03-relief-methods-plan.md`. Handoff: `Resources/Docs/Handoff/m03a-build-methods.md`.

Family 1, per the research's recommended pipeline. A recipe (Seed plus dials) gives a 4 x 4 km field at 20 m with a 1 km margin.

Expected parts (final list from the research):
- base: north-south cuesta ridge(s), steep face east, dip slope west, strike and spacing from the schema;
- rock layers: hard and soft bands that later erosion reads as hardness (cliff, bench);
- pre-erosion detail: layered and ridged noise with domain warp, so crests get saddles and knobs and faces get spurs and hollows for erosion to follow.

Hardness source (author, 2026-11-19): reuse `Tools/forces` `lookup` at each cell's current height; its limits (2D section extruded north, placeholder thicknesses) are accepted for now.

Seed is the only randomness. Dials are named, with units, and each is cited or flagged a placeholder.

Author decision (2026-11-19, reopened): crests follow rock. Ridge crests sit where the hard layer reaches the surface in `Tools/forces`; the Seed only adds wander and detail. Works on every Seed without hand alignment.

## Test & pass requirements
1. Same Seed gives the same field twice; another Seed differs.
2. Pictures: hillshade beside C3 at the same scale and sun, plus a cross-section with rock bands coloured.
3. The author signs off the Seed 42 hillshade beside C3. Schema rows are diagnostics, not the gate (autopsy fixes, 2026-11-21).
4. **Base-step gate (author, 2026-11-20):** steps 1 to 4 (ramp, bend and wander, fall and wobble, rounded) are each signed off by the author on Seed 42's picture, in order. The step rules in `Resources/Docs/Explainers/m03-relief9-step-gates.md` and their tests in `tests/test_generator.py` are diagnostics; the plausible-draw band is retired (autopsy fixes, 2026-11-21).
5. Steps 5, 6 and erosion are not touched until steps 1 to 4 are signed off. Fixes go from the lowest failing step upward; build the author's described fix first, then show it.

## Build notes

**2026-11-20 rebuild (handoff `m03-procgen-relief-3`), option A, one ridge.** Report: `Resources/Docs/Explainers/m03-relief3-process-report.md`.
- **What it is now.** One ridge on the one hard-layer edge of `Tools/forces` (no thrust; edge at 1760 m east), swept along a bending line: bearing 5 deg at the Patch's south edge to 15 deg at its north edge [C3 ring]. The Seed adds wander and crest-height wobble, then the detail. The rock follows the crest: `section()` moves each cell into the forces slice by its distance from the crest line, and lowers the layers south at the crest-fall rate plus the wobble. That is the **fold plunge** (approved geometry Q3; author chose the crest-fall rate, 2026-11-20). `generate(r, stages)` returns the steps ramp, bend, fall, round and detail for pictures.
- **Dials.** New: `bend_north_deg` 15 and `bend_south_deg` 5 [C3]; `dip_w_m` 1500, `east_up_m` 150, `east_up_len_m` 2000 [PH]. Removed: `strike_deg` and `crest_east_drop_m`. Forces `n_thrusts` 0.
- **Crest cells on hard rock:** 69 / 62 / 76 % (Seeds 42 / 1337 / 2026). Without the plunge it was north 100 % and south 0 %.
- **Shape rows, Seed 42:** strike 10.6, asymmetry 1.96, crest median 679 and max 813 m pass. Crest min 611 m fails (C3 431 to 535; one ridge has no lower east crest; still an xfail, dials not fitted). On 1337, strike is 12.88 (C3 max 12.8). On 2026, crest median is 714 (C3 max 691).
- **Check:** `pytest relief -q` gave 32 passed, 1 xfailed (58.9 s). Generator file: 12 passed, 1 xfailed. The held-out grep found nothing.
- **Gaps:** the scarp is all soft rock (the crest sits exactly at the hard-to-soft edge, so the cap thins to zero there); the ridge sits 500 to 700 m east of C3's; same large shape on every Seed (by design). `unverified`: plunge rate, cross-machine identity.

**Earlier build (2026-11-19, two-ridge base, superseded):**

**What this is, in plain words.** A recipe (Seed plus named dials) makes a 4 x 4 km height grid with a 1 km margin, before any erosion. Step 1 draws broad north-south ridges: gentle slope down to the west, steeper face to the east. No cliff band, no bench. **Crests now follow the rock (author ruling, 2026-11-19):** each crest sits where, in `Tools/forces`, the hard layer ends going east at crest height (the cuesta edge), so the same rock gives the same crest places for every Seed; the Seed only adds wander, height wobble and detail on top. Step 2 adds ridged noise bent by a domain warp (saddles, knobs). `hardness(recipe, height)` asks `Tools/forces` which rock sits under each cell at the height you give it, so erosion can call it again as the ground lowers.

Pictures: `Tools/data/relief_out/generator/3_compare.jpg` (hillshade beside C3, same scale and sun) and `1_section.jpg` (east-west section, rock coloured). Looks are your call; I only checked the files render.

**Files.** `Tools/relief/generator.py` (run `cd Tools; .venv/Scripts/python.exe -m relief.generator`, about 25 s), `noise.py`, `tests/test_generator.py`. Outputs in `Tools/data/relief_out/generator/`: `seed_42|1337|2026/heightfield.png` (16-bit, 201 x 201, row 0 south, h/1000 m x 65535, as `ridges_out/best`) plus json, `shape_rows.json`, `crest_hard_share.json`.

**What changed in this round.** Removed the hand-scanned `datum_m` alignment and the `spacing_m` and `first_crest_m` dials. `crest_positions(recipe)` reads crest places from the forces stack. `datum_m` stays only as the placeholder that maps ground height to the forces section (2000 m, the Silverband top at crest height); it was not scanned against hardness share or shape rows. Crest places inside the Patch come from the rock (two: about 1065 m and 3350 m east). The margin beyond the section repeats the mean spacing (shortcut, flagged in code).

**Check run.** `Tools/.venv/Scripts/python.exe -m pytest Tools/relief/tests/test_generator.py -q -s` gave `9 passed, 1 xfailed in 12.50s`. Tests: same Seed identical and other Seed differs; sizes; hardness changes with height; PNG round trip; crest places do not depend on Seed; crest-line cells mostly hard rock for Seeds 42, 1337, 2026; Seed 42 strike, asymmetry, crest median and max pass; crest min on 42 is the xfail (below). `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` finds nothing.

**Crest cells on hard rock** (highest cell near each rock crest, per row; hardness read at the cell's own height; test needs over 50%): Seed 42 **76.9%**, Seed 1337 **72.6%**, Seed 2026 **76.9%**. Not 100% because the crest at lower ground (south) sits east of the hard layer's edge at that lower height.

**Shape rows (before erosion; I did not change dials this round).**

| Row (C3 range) | Seed 42 | Seed 1337 | Seed 2026 |
|---|---|---|---|
| strike_deg (-1.2 to 12.8) | 5.60 pass | 4.86 pass | 4.41 pass |
| asymmetry (0.79 to 3.21) | 1.63 pass | 1.61 pass | 1.62 pass |
| crest height min (431 to 535 m) | 571 FAIL | 591 FAIL | 511 pass |
| crest height median (599 to 691 m) | 689 pass | 683 pass | 701 FAIL |
| crest height max (747 to 913 m) | 875 pass | 892 pass | 850 pass |
| against-dip slope (12.0 to 13.7 deg), not required | 25.0 FAIL | 24.3 FAIL | 25.2 FAIL |
| with-dip slope (3.7 to 15.7 deg), not required | 14.8 pass | 15.2 pass | 15.4 pass |

Tying crests to rock broke one required row on Seed 42: **crest height min is 571 m, C3 allows up to 535**. Per your instruction I did not fit dials to rescue it. Likely cause: the two rock crests are 2285 m apart and the east ridge drop (100 m, tuned last round for the old crest places) no longer lowers the lowest crest enough. The tune card can decide. Crest median on 2026 misses by 10 m. The east face is still about twice as steep as C3's.

**Dials** ([C3] = rough value from C3 or its schema, not tuned to a result; [PH] = placeholder). Metres unless stated.
- Base: `strike_deg` 4.7 [C3]; `scarp_w_m` 700 [PH]; `dip_shape` 2 [PH]; `round_m` 40 [PH]; `crest_m` 650, `floor_m` 340, `crest_fall_m_per_km` 120, `floor_fall_m_per_km` 15, `crest_east_drop_m` 100 per ridge [C3 rough; fall and drop were raised while fitting Seed 42 last round, so treat as placeholders]; `wander_m` 120 / `wander_len_m` 1500, `wobble_m` 90 / `wobble_len_m` 700 [PH].
- Detail: `detail_m` 60, `detail_len_m` 600, `detail_octaves` 4 (smallest wavelength 75 m, above the 3-cell floor), `warp_m` 150, `warp_len_m` 900 [PH]. Noise: Perlin, ridged fractal and progressive warp after FastNoiseLite (MIT, Jordan Peck), rewritten in numpy, no code copied.
- Hardness: `soft_ratio` 0.25 [PH, no cited number, research gap F]; `datum_m` 2000 [PH]; forces `n_thrusts` 1 [PH]; other forces dials at model.py defaults (Cameron 2013, placeholders).

**Gaps.**
1. Forces limits: 2D section extruded north (crest lines are straight north-south, wander is the only variation along strike); cells outside the rock stack count as soft; only two crests fall inside the Patch because the stack is thick compared with the window.
2. Crest heights vary along strike but rock does not, so low crests drift off the hard edge (the 73 to 77% above).
3. `soft_ratio` has no source; whether a cliff forms at 20 m is untested until erosion.
4. `unverified`: cross-machine identical output; that my noise matches FastNoiseLite's output; detail amplitude for erosion.

### Part 4: C3 gaps (2026-11-20)

- `generator.py`: the east face is now cliff (32 deg, 0.4 of the relief) plus apron (12 deg, lobed toe), and its width follows the crest height. `scarp_w_m` is removed.
- The rock is moved east by `cap_shift`, so the hard/soft contact meets the cliff foot.
- New stage "zones": ledges, spur, tors cut on the crest edge, east upland, remnant hill. These draw from a second Seed stream `(seed, 7)`, so the old draws are unchanged.
- Hardness: soft interbeds on the dip slope; the upland and the hill are hard.
- The cliff band skips rounding. Apron and floor detail is 0.2 of the bedrock detail [PH].
- Tests: the rock-follows test now expects the shift. New: cliff hard / apron soft; face width grows with crest height; upland is hard. Strike is moved to an xfail with the reason (trace row 18).
- Report: `Resources/Docs/Explainers/m03-relief4-process-report.md`. Trace table rows 5 to 18 updated in `Resources/Schemas/landforms/relief/c3-features.md`.
- Checks: `pytest relief` gives `38 passed, 2 xfailed` (strike is a new xfail, crest minimum as before). The held-out grep prints nothing.
- Not checked: the pictures. The session hit its image limit, so zone presence and faults in the picture are `unverified` and need your look. Status stays `ready-to-test`.

### Part 5: weak zones, crest re-read (2026-11-20, Seed 42 only)

- `generator.py`: row wobble and ledge beds removed (author). New `joints()`: snaking weak zones in crest directions, own Seed stream `(seed, 8)`, soft in `hardness()`, `joint_low_m` 20 [PH] low in `zone_detail`. Crest moved: `crest_x_m` 1240 [C3], bend 2 to 7 deg [C3]. The spent second draw keeps warp and detail on their old draws.
- Bug fixed in `profile()`: south of about v = -2.8 km the apron climbed east to about 5 km (crest below floor). Margin only, but it blocked drainage south. Was there in part 4.
- `SEEDS = (42,)` (report, erosion main). Tests: other-Seed checks removed; strike xfail removed (passes); new weak-zone test; cliff test leaves weak-zone cells out; new xfails for crest median (706 m) and the north-river meander (enters at the toe, steps off the north edge).
- Checks: `pytest relief` gives `36 passed, 3 xfailed`. Held-out grep prints nothing. Pictures looked at: weak zones are narrow grooves, not C3's hollows; fan-lobe stripes on the face.
- Report: `Resources/Docs/Explainers/m03-relief5-process-report.md`. Trace rows 1, 6, 9, 13, 18 updated; 19, 20 added. Status stays `ready-to-test`.

### Part 8: east-face fix (2026-11-20, Seed 42 only)

- Grilling rounds 4 and 5 and the result: `Resources/Docs/Explainers/m03-relief6-review-map.md`.
- `generator.py`: lobes removed (`lobe_spacing_m`, `lobe_share`); `zones()` no longer draws from `(seed, 7)`, and the other zone rules still spend that draw, so their draws are unchanged. `cliff_share` replaced by a drift between `cliff_share_lo` 0.27 and `cliff_share_hi` 0.61 (its 5th to 95th percentile), bumps `cliff_share_len_m` 1300 [C3], stream `(seed, 9)`. Crest-height drift `crest_drift_m` 23 m std, `crest_drift_len_m` 1500 [C3], stream `(seed, 10)`, put into the cliff: apron top and floor stay. Bays `bay_m` 45 [C3, partly unverified], `bay_cut` 0.5 [PH], `bay_len_m` 600 [C3], stream `(seed, 11)`: `profile()` starts the cliff `bay` m west and takes the lower of dip slope and face, and the apron widens by `bay` (toe stays). Tors, the cliff's no-rounding band and the debris weight follow the moved cliff top. `joint_low_m` 20 [PH] to 30 [C3 median saddle]. `wander_m` 120 [PH] to 36 [C3].
- New `_wobble()`: the 1-D noise minus its straight-line fit over the Patch, divided by `_window_std()` (its spread over 0.2 to 3.2 km after a line fit, mean of 200 draws: 0.21 at 600 m, 0.14 at 1500 m). That is how C3 was measured, and the straight part is already in the [C3] trend dials.
- Not changed: `cap_shift` (bays are cut into rock that stays put; the cliff-share and crest drifts move the contact through `Z["cliff"]`); `upland_edge` wander (120 m [PH]); `erosion.inflow` reads `wc + wa` as its search window past the toe, now `bay` m too far in a bay (north river is broken anyway, Q9).
- Test: the cliff/apron hardness test samples from the cliff top (`cl - bay`), not the crest; intent unchanged.
- Checks: `pytest relief` 35 passed, 3 xfailed, 1 failed (`test_seed_42_shape_rows_pass`: strike 14.0 deg, C3 -1.2 to 12.8; author to decide). Held-out grep prints nothing. Report: 20 → 25 rows of 50. Pictures looked at: teeth gone; faint E-W bands on the west dip slope in step 3 (dip slope follows the crest drift, correlation 0.99 at 600 m west); no rubble tongues after erosion. Trace rows 1, 5, 6, 18, 19 updated; 21 to 23 added. Status stays `ready-to-test`.

### Part 9: base-step gate planned (2026-11-20, Seed 42 only)

- Grilled per-step pass rules for steps 1 to 4 with the author (three rounds): `Resources/Docs/Explainers/m03-relief9-step-gates.md`. Written into Test & pass requirements 4 and 5.
- Found while drafting: the 0.02 against 0.68 crest-link conflict came from round 4 measuring the whole 4 km, including the tracer jump at the north end, not from two methods. One noise draw over C3's window spans 0.5 to 2 times its dial (Seed 42: wander 0.47x, crest drift 1.9x). Step 1's crest was 726 m, not 650, because its picture used the centre row's drifts.
- Nothing built, no test added, no rule run yet. Status stays `ready-to-test`.

### Part 10: base-step gate built and run (2026-11-20, Seed 42 only)

**In plain words.** The gate from part 9 is now code: one test per approved rule for steps 1 to 4, plus the measures and the plausible-draw band. **Step 1 passes** once you ruled on the cliff range. Step 2's first rules (crest place per third) asked us to copy C3's one crest line. You read C3's crest as a bearing plus a slow wave whose swings differ in size, with small bumps on top, and the numbers bear that out. **Step 2 now tests those parts and the gate stops there:** our crest leans less than C3's (4.4 against 7.8 deg), its biggest swing is too small (22 m; C3 63 m) and it has almost no bumps (5 m; C3 8 m). The wiggle and the wave's repeat length (1.5 km, same as C3) pass. Steps 3 and 4 were not judged. Nothing was fixed; fixes get grilled first. The generated field is unchanged.

![C3's crest: bearing + slow wave + bumps](../Visuals/m03-relief10-crest-parts.jpg)

**Step 2 rules (author, 2026-11-20).** These replace "crest place per third" and "bearing per third". All are measured over the 0.2 to 3.2 km window on the step-2 field, and each band is the plausible-draw band from 400 wander draws moved onto C3's number.

| Rule | Value | Range | C3 | Result |
|---|---|---|---|---|
| master bearing (straight-line fit) | 4.4 deg | 5.7 to 10.0 | 7.8 | **FAIL** |
| crest wiggle (std off the line) | 17.1 m | 12.9 to 63.2 | 36 | pass |
| wave repeat length (strongest period) | 1490 m | 874 to 1748 | 1490 | pass |
| biggest swing (slow wave, most off the line) | 21.8 m | 23.5 to 105.6 | 63 | **FAIL** |
| bumps (std after the slow wave) | 5.3 m | 6.6 to 9.0 | 7.8 | **FAIL** |

The slow wave is the line-off crest smoothed with a 100 m Gaussian (`WAVE_SPLIT`, [PH], my pick, not from C3). The repeat length can only read 3000, 1500, 1000 m and so on, because the window holds 150 rows.

Earlier run, kept for the record (old per-third rules): north third 1300 (1276 to 1392) pass; middle 1220 (1076 to 1192) FAIL; south 1160 (1036 to 1152) FAIL; per-third bearings pass. Likely cause: `crest_x_m` and the bend were read from C3 over the whole 4 km.

**Step 1 numbers** (middle row of the step-1 section; every row is the same): crest 1240 m E (1220 to 1260) pass; crest height 650.0 m (649 to 651) pass; cliff 31.9 deg (31.7 to 34.3) pass; apron 12.0 deg (8.0 to 13.1) pass; dip-slope median 13.8 deg (schema 3.7 to 15.7) pass.

**Cliff and apron range (author, 2026-11-20).** The part 4 numbers (29 to 34, 9 to 17) could not be reproduced (script gone). My first build used the min to max of five band medians (33.0 to 33.4), which failed step 1 and even C3's own middle row. The author chose per-row values over C3's window, narrowed from p10-p90 to the **middle 50 % (p25 to p75)**: cliff 31.7 to 34.3, apron 8.0 to 13.1. Step 4's cliff-band rule uses the same range. Explainer: `Resources/Docs/Explainers/m03-relief10-cliff-range.md`.

![Which C3 range for the cliff, narrowed](../Visuals/m03-relief10-cliff-range-narrow.jpg)

**What changed.**
- `generator.py`: `_trend()`. `stages["ramp"]` is now drawn from the trend dials only (approved Q3): `crest_m` at `crest_x_m`, cliff share 0.44, no bay, no drift, no fall. Picture only.
- New `relief/steps.py`: part 6 to 8 tracers moved in unchanged (crest, cliff top, row descriptors, face-slope period, slow drift with round 4's 400 m Gaussian, link at 600 m west, bays). Also per-step measures, C3's numbers measured live, the 400-draw band (Seeds 1000 to 1399, never judged), and `gate(step)` / `report(step)`. Run with `python -m relief.steps 1 2` from `Tools/`.
- `tests/test_generator.py`: 20 `test_step1_*` to `test_step4_*` (no xfail), and `test_step_fields_match_generate` (the cheap step 2 and 3 rebuild equals `generate()`'s stages).
- Step-1 section measure: cliff = the band from the first to the last segment east of the crest steeper than 30 deg, drop over width; apron = the segments below it to 1 m above the floor, median; dip slope = the segments west of the crest above the plain, median.

**Before step 3 is judged** (found while building, not judged). These C3 numbers in the gate doc were measured over the whole 4 km, not the 0.2 to 3.2 km window the rules name:
- face-width change: window 11 %, doc 42 %;
- crest-height change: window 14 %, doc 18 %;
- face-slope repeat: window 497 / 1490 / 993 / 2980 m at 150 / 300 / 500 / 800 m east. C3 itself fails the "1000 m or longer" limit at 150 and 500 m, against the doc's 1000 to 1333 m.

Slow drift reads 21.8 m against the doc's 23 m. Part 7 counted the window's two edge rows; this is a small difference. The other C3 numbers match the doc: thirds 1340 / 1140 / 1100, wiggle 36 (-64 to +52), bearings 2.6 / 12.1 / 9.9 and 7.8, cliff top 48 to 117 (median 80), cliff-top wiggle 80.7, bays 2, link 0.53.

**Draw cost.** 0.05 s per draw: 400 draws take about 20 s per step, under the 5-minute stop, so no cache. `pytest -m fast` now includes the gate tests: the whole file is marked fast, and steps 2 and 3 add about 40 s when they run.

**Checks.**
- Field unchanged: `np.array_equal` of `generate()` against a copy of the old generator gives True. All stages except ramp are equal; ramp changed.
- `pytest relief -q -k "not test_step2 and not test_step3 and not test_step4"` (before the range ruling): 37 passed, 3 xfailed, 2 failed in 95.6 s. The failures were `test_seed_42_shape_rows_pass` (strike, known since part 8) and `test_step1_band_slopes`.
- After the ruling: `pytest relief/tests/test_generator.py -k test_step1` gives 2 passed. `python -m relief.steps 1 2` gives the tables above. After the step-2 rule change: `pytest -k "test_step1 or test_step2 or fields_match"` gives 5 passed, 3 failed (master bearing, biggest swing, bumps), the expected red.
- Pictures rendered and read; the step-2 picture was fixed once (text running off the edge, legend cut off).
- Held-out grep `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` prints nothing.
- `unverified`: how part 4 measured 29 to 34 and 9 to 17.

Status stays `ready-to-test`. Step 1's picture needs your sign-off, and step 2's fix gets grilled before any change.

#### Part 10, continued: step 2 fixed, gate stops at step 3 (2026-11-20)

**In plain words.** Two of your rulings fixed step 2. **One straight bearing** (`crest_bearing_deg` 7.8 [C3], replacing `bend_south/north_deg`, which had been read over the whole 4 km) fixed the lean. It also fixed the swing, because the old curved bend had been cancelling part of the wave. **The bumps rule moved to the final field**: step 2's 5.4 m is only the tracer snapping to 20 m cells. In a trial, adding C3-sized bumps (5.6 m, 140 m) at step 2 moved every step-3 number by under 1.5 % and flipped no pass or fail. Step 2 now passes. **The gate stops at step 3**: 5 of 14 rules fail. **The terrain changed** (new bearing), so the field-unchanged check above no longer applies.

![Bumps per step](../Visuals/m03-relief10-bumps.jpg)

![Lean options](../Visuals/m03-relief10-lean.jpg)

**Step 2 (passes):** bearing 8.0 deg (5.6 to 10.0); wiggle 17.1 m (13.5 to 61.9); wave repeat 1490 m (864 to 1728); biggest swing 40.8 m (24.3 to 107.7).

**Step 3:**

| Rule | Value | Range | Result |
|---|---|---|---|
| strike | 16.0 deg | -1.2 to 12.8 | **FAIL** (known since part 8) |
| crest median | 697 m | 599 to 691 | **FAIL** |
| crest max | 794 m | 747 to 913 | pass |
| face width change (row to row) | 0.26 | 0.06 to 0.17 | **FAIL** |
| crest height change | 0.16 | 0.06 to 0.24 | pass |
| slow crest-height drift | 31.6 m | 7.1 to 42.7 | pass |
| face-slope repeat, 150 / 300 / 500 / 800 m east | 2980 m each | at least 1000 | pass |
| cliff top median | 60 m east of the crest | 48 to 117 | pass |
| cliff-top wiggle | 35.8 m | 34.1 to 130.9 | pass |
| bays deeper than 40 m | 1 | 1.2 to 3.2 | **FAIL** |
| link 600 m west | 0.93 | at most 0.67 | **FAIL** |

![Gate stops at step 3](../Visuals/m03-relief10-step3-gate.jpg)

Seen in the picture, not yet judged: sharp east-west streaks on step 3's west side, which fit the face-width fail. The crest tracer jumps east at the south end, near 0.25 km. The cliff-top line sits under the crest line at this scale.

Still open before step 3 can be judged: the face-width and crest-height change bands are now measured over the window (C3 11 % and 14 %), where the doc had whole-4-km values (42 % and 18 %).

**Changes:**
- `generator.py`: `crest_bearing_deg` replaces `bend_south_deg` / `bend_north_deg`, and `bend()` is now one straight bearing.
- `steps.py`: `step2()` measures bearing, wiggle, wave repeat length, biggest swing and bumps (`WAVE_SPLIT` 100 m, [PH]). `THIRDS` is removed.
- Tests: the step-2 tests are now `master_bearing`, `crest_wiggle`, `wave_repeat_length` and `biggest_swing`.

**Checks:**
- `pytest relief` (with the step-2 bumps test still in): 49 passed, 8 failed, 3 xfailed in 92.9 s. The failures are `test_seed_42_shape_rows_pass` (strike, known), step-2 bumps (since moved out), five step-3 rules and step-4 crest sharpness (not judged). No non-gate test newly fails.
- After the bumps move: `pytest -k test_step2` gives 4 passed.
- Held-out grep prints nothing.

#### Part 10, continued: crest too straight (author's eye, 2026-11-20). Open, nothing changed

![Step 2 after the fix](../Visuals/m03-relief10-step2-pass.jpg)

- **The dial is fine.** Over 400 wander draws the wiggle averages 41.7 m and the swing 75.6 m (C3: 36 and 63).
- **Seed 42 drew a small wave.** Its wiggle (17.1 m) sits at the draws' 6th percentile and its swing (40.8 m) at the 15th. The plausible-draw band (p5 to p95) accepts both, which is why the rules pass while the crest looks straight.
- **Step 3's measures don't show it.** Step 3 reads 47 m wiggle and 230 m swing, and the final field 98 and 307, but that is the crest tracer jumping (south end), not a real wave.
- **Question for the author:** narrow the band (a size rule like the cliff's middle 50 %?) or treat Seed 42's draw as acceptable.
- **Picture fault, not fixed:** the right panel is taller than the hillshades, and its legend (blue C3, red step 2, dashed orange step 3) is cut off.

#### Part 10, continued: crest wave fitted to C3 (2026-11-20)

**In plain words.** You saw C3's swings grow and shrink and its swing tips kinked, and asked for iteration until the crest fits C3 within 10 %. Five rounds of 300 to 400 draws each found a recipe whose typical draw is within 7 % of C3 on every crest measure. Seed 42 itself is further off (not fitted, by the no-fudge rule). Two new parts: a slow **envelope** on the wander (own stream (seed, 12)) and **bumps** on the crest line (own stream (seed, 13)). No existing Seed draw moved. **The terrain changed.** New side effect: the bumps scramble the weak zones (joints), because joints turn with the crest's row-by-row bearing. Not fixed; question for you.

![Crest wave fitted to C3](../Visuals/m03-relief10-crest-fit.jpg)

![Swing sizes and shapes](../Visuals/m03-relief10-wave-shape.jpg)

| Dial | Was | Now | Tag |
|---|---|---|---|
| wander_len_m | 1500 | 1000 | [C3] calibrated (gives C3's 1490 m period; 1500 gave 2980 m) |
| wander_env_depth | (new) | 0.45 | [C3] calibrated |
| wander_env_len_m | (new) | 3000 | [PH] (barely matters) |
| crest_bump_m | (new) | 30 m | [C3] calibrated through the tracer |
| crest_bump_len_m | (new) | 300 m | [C3] calibrated (140 m bumps did not survive the tracer's 300 m median at any size) |

| Crest measure | C3 | Draws' median | Off | Seed 42 | Off |
|---|---|---|---|---|---|
| bearing | 7.82 deg | 7.81 | -0.1 % | 8.69 | +11 % |
| wiggle | 36.0 m | 35.1 | -2.5 % | 32.8 | -9 % |
| wave repeat | 1490 m | 1490 | 0 % | 2980 | +100 % |
| biggest swing | 63.4 m | 67.8 | +7 % | 61.2 | -3 % |
| swing size variation | 0.424 | 0.409 | -3.6 % | 0.543 | +28 % |
| bumps | 7.84 m | 7.32 | -6.5 % | 6.63 | -15 % |

**Measure change.** "Swing size spread" (biggest over smallest swing) read 4.2 or 1.9 depending on smoothing, from only 2 to 4 swings. It was replaced by **swing size variation**: std over mean of the slow wave's amplitude along the whole crest (Hilbert envelope, 10 rows trimmed at each end). Test: `test_step2_swing_size_variation`.

**Gate now:**
- Step 1 passes.
- Step 2 fails one rule, wave repeat length: Seed 42 reads 2980 m (band 696 to 2089). The measure can only read 2980, 1490, 993 m and so on.
- Step 3 (not judged) reads: bays now pass (1 in 0.26 to 3.26) and cliff-top wiggle 70 m passes. Strike 18.1, crest median 700, face width 0.27 and link 0.90 fail.

**Checks:**
- `pytest relief`: 49 passed, 8 failed, 3 xfailed in 99 s.
- New non-gate failure: `test_weak_zones_are_soft_low_snaking_and_about_500_m_apart`. Median joint spacing 240 m against 400 to 700. Cause: `joints()` turns with `np.gradient(cl)`, and 30 m / 300 m bumps swing that bearing by up to about +-30 deg from row to row.
- Other failures: the known strike test, step-2 wave repeat, four step-3 rules and step-4 crest sharpness (not judged).
- Held-out grep: see the final reply.
- Picture layout checked in code and by one read.
- Seen, not judged: faint east-west streaks on step 2's west side.

#### Part 10, continued: crest as a sine wave, Seed 42 within 10 % (2026-11-20)

**In plain words.** The fitted Perlin wander above matched C3 only on average over 400 draws. Seed 42 still had one long 3 km wave, so its shape barely changed. You asked for your own model, iterated until Seed 42's line fits C3. The crest now swings as a sine along the bearing, with half-waves 800 m long, alternating east and west. Each swing has its own height, drawn between 33 and 63 m, and C3's 30 m / 300 m bumps sit on top. Every dial is read from C3 or kept from before; none was fitted to Seed 42. Seed 42 now passes every step-2 rule, and all six crest measures are within 10 % of C3. The weak zones (joints) pass again too: their bearing is now smoothed over 200 m, so the bumps no longer turn them. **The terrain changed.**

![Crest as a sine wave](../Visuals/m03-relief10-crest-sine.jpg)

| Dial | Now | Tag |
|---|---|---|
| swing_half_m | 800 m | [C3] (C3 half-waves 940 / 800 / 660 m) |
| swing_lo_m / swing_hi_m | 33 / 63 m | [C3] (C3 swing tips 33 / 51 / 63 m) |
| crest_bump_m / crest_bump_len_m | 30 m / 300 m | [C3], calibrated earlier on draws (unchanged) |
| wander_m, wander_len_m, wander_env_* | removed | the Perlin wander and its envelope are gone |

- **Stream.** The swings use their own stream, (seed, 12): the phase, then one height per half-wave. The old main-rng wander draw is still spent, so warp and detail keep their draws.
- **Line fit.** Swings plus bumps have their own straight-line fit over 0.2 to 3.2 km N taken off (`_wave`). So `crest_x_m` and `crest_bearing_deg` stay the line's place and bearing whatever the Seed draws. That took bearing from +11 % to −1.5 %.

| Crest measure (Seed 42, step 2) | C3 | Seed 42 | Off |
|---|---|---|---|
| bearing | 7.82 deg | 7.70 | −1.5 % |
| wiggle | 36.0 m | 33.0 | −8.3 % |
| wave repeat | 1490 m | 1490 | 0 % |
| biggest swing | 63.4 m | 62.1 | −2.0 % |
| swing size variation | 0.424 | 0.433 | +2.3 % |
| bumps | 7.84 m | 7.42 | −5.4 % |

**Fragile, flagged.**
- 780 or 820 m half-waves put Seed 42 off by 30 to 39 %. A shorter or longer swing slides a swing tip into or out of the window, so the 10 % fit holds only near 800.
- Seed 42's swings also fall in different places from C3's: its tips are at about 1.1 and 2.6 km N, C3's at 0.7, 1.5 and 2.2. The fit is on the six measures, not point by point.

**Checks:**
- `python -m relief.steps 1 2`: every rule passes.
- `pytest relief`: 51 passed, 6 failed, 3 xfailed in 97 s. The failures are the known strike test, four step-3 rules (strike, crest median, face width, link) and step-4 crest sharpness. Weak zones pass again.
- Picture layout checked in code: header, row gap, and legend clear of the title.
- Not checked: `Tools/relief/survey_scratch/base_options.py` still reads the removed `wander_m` (old scratch, not run).

### Part 11: crest swings placed at C3's tips (2026-11-21, Seed 42 only)

Author asked "Does it fit the shape of C3 effectively?" Measured: no. The six crest measures were within 10 %, but the line itself did not follow C3's: point-by-point match (correlation of the two line-off crests) 0.08, average gap 47.5 m, worse than a straight line (36 m). Summary numbers cannot see where a bend sits. Author chose "place swings at C3's tips".

![Before and after](../Visuals/m03-relief11-crest-tips.jpg)

- **Built:** dial `swing_tips` [fit], C3's slow-wave tips over 0.2 to 3.2 km N (33 m E at 0.82 km, 63 m W at 1.56 km, 51 m E at 2.26 km, plus the window ends and a small shoulder). `_swings` runs a half-cosine tip to tip; empty `swing_tips` = the Seed-drawn sine. Seed's 30 m / 300 m bumps stay on top.
- **Gate bands** still come from 400 Seed-drawn crests (`draws` sets `swing_tips=()`), so they keep their meaning.
- **New gate rule** `follows C3's crest`: point-by-point match at least 0.7 ([PH], my pick); test `test_step2_follows_c3`.
- **Seed 42 after:** match 0.75 (was 0.08), gap 25.4 m. Bearing 7.78 deg (C3 7.82), wiggle 35.9 m (36.0), biggest swing 68.1 m (63.4, +7 %), swing size variation 0.466 (0.424, +10 %). The 0.8 km bow is weaker than C3's; the 2.2 km tip overshoots about 15 m (bumps add on top).
- **For later Seeds:** every Seed now uses C3's tips. The final build sets `swing_tips=()` or draws tips per Seed (not decided).
- **Checks:** `python -m relief.steps 1 2` every rule passes. `pytest relief`: 55 passed, 5 failed, 2 xfailed, 1 xpassed (309 s). Before: 51 / 6 / 3. Now passing: step 3 crest median and saddle-valley link. New fail: step 3 `bays deeper than 40 m`, count 1 against a band starting at 1.0075 (the crest move shifted the bays; left for step 3). Still failing: strike (two tests), face width change, step 4 crest sharpness. `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief`: nothing.
- **Still open from part 10:** east-west streaks on step 2's west side (visible in both pictures); `survey_scratch/base_options.py` reads the removed `wander_m`.
- **Waiting on:** the author's sign-off of step 2 from the picture above.
- **Step 2 signed off by the author, 2026-11-21** ("Go", after the M03a status sheet `Resources/Docs/Visuals/m03a-status-2026-11-21.jpg`). Next: step 3, the east-face lobes first.

### Part 12: step 3, east-face lobes removed (2026-11-21, Seed 42 only)

Seen on the M03a status sheet: step 3's apron toe bulged east in rounded lobes about 1.3 km apart. Cause: the apron took all of (1 - cliff share), and the share drifts 0.27 to 0.61, so the toe swung about 500 m. Fix, same rule as bays ("a bay widens the apron, its toe stays"): the toe sits on the smooth line the middle share gives; the share and crest-height drifts move only the cliff-apron break (`zones()`).

![Toe before and after](../Visuals/m03-relief12-toe-lobes.jpg)

| Step 3, Seed 42 | Before | After | C3 band |
|---|---|---|---|
| toe wobble off its line (std) | 173 m | 40 m | not measured |
| face width change, row to row | 0.251 | 0.170 | 0.066 to 0.154 (fails, narrowly) |
| bays deeper than 40 m | 1 (fail) | 1 (pass, band now 0.98 to 3.03) | |
| strike | 15.9 deg | 15.6 deg | -1.2 to 12.8 (fails, unchanged) |

Other step 3 rules pass, before and after. Bands move a little because the 400 draws use the same zones code.
Still visibly off: the apron is now an even strip; C3's is wide north and thin south (trace row 5).
- **Checks:** `python -m relief.steps 3` as in the table. `pytest relief`: 56 passed, 4 failed, 2 xfailed, 1 xpassed (315 s; part 11: 55 / 5). Failing: strike (two tests), face width change, step 4 crest sharpness (82.5 m, C3 98 to 134). Picture checked by eye.
- **Review page (2026-11-21):** "Relief steps review" artifact, https://claude.ai/artifact/MRjtRbnQoiPaR7ukbhmWst (private). Each step 1 to 5-6 beside C3, its gate rules and a verdict box; rebuilt by `python -m relief.review` (writes `Tools/data/relief_out/review/`, `index.html` there is hand-written). Gate at build: step 1 5/5, step 2 6/6, step 3 12/14, step 4 3/4.

### Part 13: M03a, steps 1-2 methods built (2026-11-22, Seed 42 only)

Plan: `Resources/Docs/Explainers/m03-relief-methods-plan.md`. Handoff: `Resources/Docs/Handoff/m03a-build-methods.md`. Built forms 1 and 3 only; step 5 waits for your sign-off of steps 1-4 on both pictures.

![Steps 1-4, C3 preset: C3 | before | after](../Visuals/m03-methods/build-steps1-4-preset.jpg)

![Steps 1-4, moved layout (30 deg): C3 | before | after](../Visuals/m03-methods/build-steps1-4-moved.jpg)

**What changed in `generator.py`:**
- **C3 preset.** `C3_PRESET = Recipe(swing_tips=C3_SWING_TIPS)`, a module constant. `Recipe()` now draws its swings from the Seed (`swing_tips=()`). Decided by the AI: the preset is one `Recipe` constant, not a file, so it is one line to pass and diff. Step 5 adds the upland, hill and spur dials to it. The gate (`steps.fields`) judges `C3_PRESET`.
- **Form 1, crest ease.** `min_relief_m` 220 [C3, rough] and `relief_ease_m` 80 [PH]. `zones()` keeps the crest's relief over the floor at or above 220 m, so the ridge carries on south instead of fading out. New `soft_floor()` is exact above 300 m relief (the sketch's softplus added 22 m at the Patch centre), so the north half is unchanged.
- **Form 1, bumps.** `crest_bump_m` 30 → 10 [PH], as in the sketch (30 m bumps made a kink bigger than C3's).
- **Form 3, cap floor.** `cap_min_share` 0.25 [C3, rough], `cap_ease_m` 15 [PH]. The cliff never thins below a quarter of the relief; the crest stays, the apron top drops, and the toe stays.
- **Form 3, face.** `cliff_deg` 32 → 38 [PH].
- **Not built yet:** Q5/Q6 (the Seed draws the bearing within 45 deg and places the crest). `crest_x_m` and `crest_bearing_deg` are still set dials. Planned with step 5, when the positions become Seed-drawn.

**Diagnostics, step 6 field** (`f.numbers`; C3 / before / after preset / after moved):

| Measure | C3 | Before | After, preset | After, moved |
|---|---|---|---|---|
| rows 0.8-3.8 km with no cliff cell | 12 | 48 | **12** | 5 |
| south crest, 0-0.5 km (m) | 555 | 433 | **500** | 428 |
| crest swing, 200 to 3200 N (m) | 353 | 713 | **369** | -227 |
| face width S / N (m) | 642 / 1736 | 645 / 1629 | 678 / 1532 | 751 / 1875 |
| cliff cells north over south | 2.90 | 1.18 | 1.31 (open) | 1.49 |
| crest fall (m/km) | 102 | 115 | 90 | 114 |

The plan's worry (south face 894 m after the ease) did not happen: 678 m, because `soft_floor` leaves the relief alone above 300 m and the 38 deg face is narrower.

**Gate, C3 preset** (`python -m relief.steps 1 2 3 4`, 4.5 min). Step 1 4/5, step 2 6/6, step 3 12/14, step 4 2/4. Strike now **passes** (12.4 deg; was 15.6, failing since part 8).

| Rule | Before | After | Range | Cause (one change switched on at a time) |
|---|---|---|---|---|
| step 1 cliff slope | 31.9 | 37.4 FAIL | 31.7-34.3 | the 38 deg face, by design |
| step 3 face width change | 0.170 FAIL | 0.204 FAIL | 0.064-0.149 | 38 deg face 0.217, ease 0.196; cap floor alone **0.115 (passes)** |
| step 3 bays deeper than 40 m | 1 | 0 FAIL | 1.4-3.4 | bumps 30 → 10: the old "bay" was partly a 30 m bump |
| step 4 crest sharpness | 82.5 FAIL | 70 FAIL | 98-134 | 38 deg face 72; ease alone 100 |
| step 4 cliff band slope | (pass) | 38.2 FAIL | 31.7-34.3 | the 38 deg face, by design |

Like for like: C3's per-row cliff measure on our *final* field reads p25-p75 25.8 to 35.7 deg (C3 31.7 to 34.3). The middle overlaps C3's, but the spread is wider. So the 38 deg rule failures are partly drawn-section against eroded-field.

**Seen in the pictures (read at reduced size):** the crest tracer no longer hooks east along the south edge (preset); the cliff band (orange) now runs unbroken from about 0.3 km N to the north edge on both layouts; the step 1 cliff strip is narrower. Still there: E-W streaks on the west dip slope (open since part 10); on the moved layout the ridge leaves the Patch's SW corner (Q6, known), and the tracer hooks there.

**Checks:** gate as above; per-change switch test (scratch); pictures rendered and read in two halves. `pytest relief`: 52 passed, 5 failed, 3 xfailed (312 s). Part 12 had 56 / 4 / 2 xfailed / 1 xpassed, which is 63 tests against 60 now; `unverified` why the total differs. The 5 failures are the gate rules in the table above. Both strike tests now pass. No non-gate test fails. `Tools/` is not in git; backups of the four edited files are in the session scratchpad (not durable).
