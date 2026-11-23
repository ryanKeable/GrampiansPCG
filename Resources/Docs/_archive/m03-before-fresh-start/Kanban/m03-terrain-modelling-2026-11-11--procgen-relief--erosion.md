---
id: "m03-terrain-modelling-2026-11-11--procgen-relief--erosion"
status: "ready-to-test"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-20T12:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12d"
---
# Erosion: a tested erosion pass that reads rock hardness

Parent: `m03-terrain-modelling-2026-11-11--procgen-relief`. Brief: `Resources/Docs/Handoff/m03-procgen-relief.md`.

Family 2, per the research. Candidates: particle (droplet) hydraulic erosion, grid or pipe-model hydraulic erosion, thermal erosion, or an erosion filter. Hardness from the generator's rock bands. Implement in numpy (or reuse an open, non-GPL implementation after a licence check). Not Landlab.

Method (author, 2026-11-19): the full research pipeline, closest to how the Grampians formed (`Resources/Docs/Explainers/m03-grampians-erosion-processes.md`): stream-power valley cutting with split-flow routing and hardness from `Tools/forces`, then hardness-aware slumping, then a short pipe-model gully pass. No wind. Build stream power first and test it on the comb rows; if it combs again, stop and report.

## Test & pass requirements
1. Runs on the generator's output in under 2 minutes at 201 x 201 (announce longer runs).
2. Same Seed gives the same field twice.
3. Pictures at 25, 50, 75 and 100 % of the run, beside C3.
4. The side-by-side shows erosion moving the field toward C3; schema rows are diagnostics (autopsy fixes, 2026-11-21).

## Build notes

**2026-11-20, edge inflow (handoff `m03-procgen-relief-3`).** Report: `Resources/Docs/Explainers/m03-relief3-process-report.md`.
- **What it does.** Water from outside the grid enters during erosion. North: 10.29 km2 over 5 cells at the lowest point of the strike-valley foot (between the crest line and 2 scarp widths east of it). East: 13.0 km2 spread over the lowest quarter of the east column. South (0.46) left out. It is added as extra drainage area in step 1 and as matching extra rain in the gully pass. Entry cells are picked once from the starting ground.
- **Dials:** `inflow_n_km2` 10.29 and `inflow_e_km2` 13.0 [C3: `ring_numbers.json`, D8 routing on the 10 m DEM]; `inflow_n_width_cells` 5 and `inflow_e_low_share` 0.25 [PH]. Shortcut, flagged in the code: C3's numbers enter at the margin's outer edge, so the margin's own water is counted twice.
- **Result on the new one-ridge base:** rows passing out of 45, before → after erosion: 22 → 26 (Seed 42), 20 → 24 (1337), 19 → 26 (2026). Lowering in the Patch, Seed 42: median 1.2 m, max 37 m. **No flat floor** (flat share 0.09 against C3's 0.12 to 0.28). **The east inflow mostly misses the Patch:** the edge's lowest cells are in the south margin, so it leaves through the south edge at once. No dials were tuned (author: stop after erosion).
- **Check:** `pytest relief -q` gave 32 passed, 1 xfailed. The erosion file gave 11 passed: a new inflow test (entry rows and columns, totals, area conserved to the outlets), and the frames test now includes "before gullies". Run time is 13 to 14 s per Seed at 20 m. The held-out grep found nothing.

**Earlier build (2026-11-19):**

Test (orchestrator, 2026-11-19): `pytest Tools/relief/tests/test_erosion.py -q` 10 passed in 9.93s; held-out grep empty; 1_progress.jpg 56 KB with PNG. Requirements 1-3 pass; 4 only partly (channels and stream bearing move toward C3, detail-by-size and geomorphon rows move away). Stays `ready-to-test`; the tune card owns the fix.

**Summary (plain words).** Built the three-step erosion pass in `Tools/relief/erosion.py`: rivers cut valleys, steep rock slumps, then a short water pass scours small gullies. Rock hardness is read again at the current ground height every step. It does **not** comb: after step 1 the straight-channel share is 0.67 (iteration 10: 0.77, round 2's Landlab comb: 0.77, C3: 0.57 to 0.63). It runs in 13 s (step 1 alone) and 19 s (full pass) at 301 x 301 with the 1 km margin. Same Seed, same field (test). Schema result is mixed: channel rows and stream bearing move toward C3; detail-by-size and geomorphon rows move away; the crest rows do not move at all.

**Picture:** `Tools/data/relief_out/erosion/1_progress.jpg` (PNG beside it): C3, then the Patch at 25, 50, 75 and 100 % of the run, same scale and sun, plus an east-west section. Look and feel is yours to judge.

**What the three steps are** (all numpy, no Landlab, no GPL code):
1. **Valley cutting (stream power).** Each cell sends its water to every lower neighbour in proportion to slope (Freeman 1991 split flow; Quinn 1991 is the same idea). Cutting rate = K x (water area)^0.5 x slope. Solved implicitly (receivers first, Braun and Willett 2013 idea), so any time step is stable. Pits are filled once per round (Barnes 2014). Soft rock cuts 4 times faster (1 / soft_ratio).
2. **Slumping (thermal).** Material above the talus angle moves to lower neighbours, shared by excess. Soft rock rests at 32 degrees, hard at 50 (Jako and Toth 2011 idea: hardness changes the angle). Rounds alternate 1 then 2, 8 rounds.
3. **Gullies (pipe model).** Mei 2007 via Jako and Toth 2011: uniform rain, water flows through four virtual pipes, sediment is picked up and dropped. Slopes are read from the ground smoothed to 3 cells (Houdini smallest feature). Cuts at most 2.6 m on Seed 42.

**Check I ran.** `Tools/.venv/Scripts/python.exe -m pytest Tools/relief/tests/test_erosion.py -q` gave 10 passed (determinism, flow area conserved, split flow, stream power only lowers, soft cuts faster, stable at a huge step, slumping keeps volume and respects the angle, hard holds steeper, gully small and finite, frames at 25/50/75/100). `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` found nothing. Full table: `Tools/data/relief_out/erosion/table.md` and `table.json` (schema ranges as they stood at run time, 2026-11-19).

**Seed 42, schema rows that moved** (value, then pass or FAIL against C3's range):

| row | C3 range | before | step 1 alone | full pass |
|---|---|---|---|---|
| channel_straight_share | 0.573 to 0.628 | 0.712 FAIL | 0.667 FAIL | 0.640 FAIL |
| channel_junctions_per_km | 2.795 to 3.216 | 3.03 ok | 3.15 ok | 3.23 FAIL (just over) |
| channel_order2plus_share | 0.378 to 0.457 | 0.355 FAIL | 0.346 FAIL | 0.351 FAIL |
| band_40_100 (detail) | -5.165 to -4.474 | -4.52 ok | -4.38 FAIL | -4.38 FAIL |
| band_50_200 (detail) | -3.571 to -3.044 | -3.18 ok | -2.99 FAIL | -2.99 FAIL |
| geomorphon_distance_r10 | 0 to 0.071 | 0.069 ok | 0.101 FAIL | 0.098 FAIL |
| geomorphon_distance_r15 | 0 to 0.087 | 0.049 ok | 0.099 FAIL | 0.099 FAIL |
| E8 stream_bearing_vs_strike_deg | 47.8 to 88.8 | 6.2 FAIL | 79.3 ok | 86.4 ok |
| E8 drainage_density | 1.85 to 2.35 | 1.56 FAIL | 1.48 FAIL | 1.53 FAIL |
| E3 hogback_share_percent | 0.205 to 1.488 | 0.90 ok | 1.64 FAIL | 1.02 ok |
| crest_notches / knobs per km | 0.79 to 1.19 / 1.43 to 2.61 | 0 / 0 FAIL | 0 / 0.37 FAIL | 0 / 0.37 FAIL |
| E1 crest_height_min_m | 431 to 535 | 570.6 FAIL | 569.8 FAIL | 569.8 FAIL |
| rows passing | | 19 of 33 | 15 of 33 | 15 of 33 |

Seeds 1337 and 2026 (same dials, untouched): rows passing before / step 1 alone / full pass = 19 / 17 / 19 and 19 / 18 / 20.

**Crest-min row:** does not move (571 to 570 m, C3 max 535 m). Crests are hard cap rock that this erosion barely touches; the lowering sits in the valleys.

**Test 4 (erosion-sensitive rows move toward C3): partly met.** Toward C3: straight share (0.71 to 0.64), stream bearing (into range), hogback share (back in range). Away from C3: both detail-by-size rows (too much fine detail now) and both geomorphon distances (ground now has more small relief than C3's). Not moved: crest notches, order-2 share, valley-floor slope, lowland slope. Fixing the away-moving rows is the tune card's job; I did not fit dials.

**Dials** (in `Dials`, tagged in the file): 
- cited: m = 0.5 (Whipple and Tucker 1999, `unverified`, paper not opened); flow exponent 1.1 (Freeman 1991); talus soft 32 degrees (World Machine says 30 to 40); smallest gully feature 3 cells (Houdini).
- placeholder, no source: duration 10,000 model years (compressed clock, not geology); K hard 1e-5 per year; 8 rounds, 5 sub-steps; fill slope 1 mm per cell; 20 slump passes per round, rate 0.5; talus hard 50 degrees; gully steps 200, rain, evaporation, dissolve 0.05, deposit 0.05, speed cap 3 m/s, depth floor 1 cm; capacity Kc 0.2 (raised once from 0.02 because 0.02 cut under 0.3 m; set so gullies are metres deep, not fitted to the schema).
- Gully pass first tried with Kc = 1 and no speed cap: it blew up (448 m lowering). The speed cap and depth floor are the fix; Kc was then set once as above. Two changes, one problem.

**Gaps and choices to flag**
- Generator wording clash: `soft_ratio` is described as "soft erodes this fraction as fast as hard", but `hardness()` returns 1.0 hard and 0.25 soft. I used erodibility = K / hardness (soft 4 times faster, as the brief says). Worth fixing the generator's comment.
- No uplift term, so relief only decays; the base level is the grid edge (edge cells fixed, margin cropped).
- Pit filling is permanent (lakes silt up): about 12 to 14 million m3 over a run on the 301 x 301 grid. Cheap but not physical.
- 100 % picture is after the gully pass; 25/50/75 % are after rounds 2, 4, 6 of the slump and valley rounds.
- Step order (1 and 2 alternating, then 3) is the research doc's hypothesis (gap A); not tested against another order.
- Not checked: cross-machine float identity (project rule: `unverified`); the Mei pipe constants and stable-step derivation; Whipple and Tucker, Braun and Willett, Barnes, Freeman and Quinn were not opened (cited from memory of the methods, `unverified`).
- Run time for all three Seeds together is about 2 minutes (each single run under 20 s).

### Part 4: C3 gaps (2026-11-20)

- `erosion.py`: `floor_belt` after each round: soft ground within half of 0.164 x area^0.5 of a river (at least 1 km2) is planed to the river's level.
- `meander` at the end: a sine channel along the trunk, sinuosity 1.41 [C3], 2 m deep [PH].
- North inflow is searched from the crest to 500 m past the apron toe, and kept inside the grid. East inflow uses the Patch's own rows only.
- Tests: new floor-belt and meander tests.
- Result: `floor_widening_m` and the flat rows pass 3/3. `trunk_sinuosity` fails 3/3 after two tries (stopped).
- Report: `Resources/Docs/Explainers/m03-relief4-process-report.md`. Trace table rows 5 to 18 updated in `Resources/Schemas/landforms/relief/c3-features.md`.
- Checks: `pytest relief` gives `38 passed, 2 xfailed` (strike is a new xfail, crest minimum as before). The held-out grep prints nothing.
- Not checked: the pictures. The session hit its image limit, so zone presence and faults in the picture are `unverified` and need your look. Status stays `ready-to-test`.
