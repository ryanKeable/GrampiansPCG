---
id: "m03-terrain-modelling-2026-11-11--grampians-generator--f6-summit-crest"
status: "in-progress"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--grampians-generator"
dueDate: null
created: "2026-12-06T00:00:00.000Z"
modified: "2026-12-06T00:00:00.000Z"
completedAt: null
labels: ["m03", "orchestration"]
order: "b30"
---
# Form 6: summit block and crest (census shapes 2, 1)

> Archived 2026-12-11 (clean-harness ticket 20, author: "archive"): no more form 6 tries (ruling 39); route C is now the old engine. History, not instructions.

**Standing author rulings** (copied unchanged from `_archive/handoff/m03-orchestration-handoff-2026-12-02.md`):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "We still need to make sure our crest is breaking up into multiple peaks like c3 and that that enforces the ranges, gullies and other features of the slopes" (2026-11-24; restored 2026-12-08, it was dropped when rulings moved here)
>
> "this is being way to fiddly trying to exactly match c3. the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" (2026-11-28)
>
> "there is one rounded hill, the other slopes are part of ranges in neighbouring cells. you need to visually inspect the neighbouring cells to build a picture of what these ranges are" (2026-11-30)
>
> "remember that c3 is by default blurred because of how it reads the data, we can only compare blurred vs blurred visually and with data, but the raw numbers preblur should be acceptable for export" (2026-11-30)
>
> "I should not be required to make granular judgements and changes." (2026-11-30)

**Author's last message (verbatim):** "break all remaining tasks for m03 into bite sized orchestration tasks, only review when each task is flagged ready for test - run both a data and visual review."

**Review rule (2026-12-06).** The builder finishes by writing Build notes and setting `status: ready-to-test`. Only then does the orchestrator run two fresh gates, in parallel: a haiku **data gate** and a fresh opus **visual gate** (Seed 303 held out from the builder, run only by the visual gate). Ruling goes in `_archive/handoff/m03-orchestration-plan-2026-11-30.md`. Pass: commit by path, card stays `ready-to-test` (look-and-feel; the author rules at the milestone end), Gate line set to passed. Fail: card back to `in-progress`, next try. Rules, budget and commands: the live handoff.

Blocked by: form 5 (passed, ruling 34).
**Gate:** method 1 failed (rulings 35, 36). Method 2 try 1 failed (ruling 37); try 2 FAILED (ruling 38, 2026-12-06): stamped ring-walled mesa beside the face, 4 m terrace ladder; everything else passes. Method 2 try 3 was built as `f6_try13` (12-06) and never gated. **Paused by the author, 2026-12-08:** "No more tries with the current process, too costly and inefficient". No gate on `f6_try13` and no new try until the process changes (see `Resources/Docs/Retro/m03-2026-12-08/05-audit.md`).

- **Faults (census):** highest point at the N edge on every Seed (C3: summit block ~913 m near (1330, 3450), crest ~750 m at the N edge); 101's crest climbs with no saddles; crest drifts east in the north on 202/303 and pinches the NE floor; ruling 17's south strip.
- **Design:** plan doc "Form 6 design draft" and "Form 6 design: final".
- **Owns:** `Tools/relief/macro.py` (crest), `Tools/relief/tests/test_crest.py`, `Tools/relief/tests/crest_row.py`.
- **Data gate:** crest row vs C3; D4 summit box `1000,3200,1700,3900` ±30 %; D1-D3, D6, D7; pits > 6 m.
- **Visual gate:** shapes 1 and 2 and the NE floor vs C3; forms 1-5 unchanged by eye.
- **Open on a pass:** ARCHITECTURE §2.1 row; add stream 18 (`_summit`) to the stream list; repin `PINNED_PNG`. `test_west_lowland.py`: try 2 passes 14/14. If `test_nothing_east_of_the_crest_moves[202]` flips again, the cause is the E2 hill prominence solver's 0.25 m bisection step (a finer step changes the hill output, so repin after). Note from orchestrator 4, 2026-12-06.
- **Known from the data gate:** crest x at the N edge 1735-2025 m (C3 1008); new pits up to 23.6 m (202).

## Build notes
- Try 1 (builder `a7f76a2ee8481187c`, budget spent): run `Tools/data/relief_out/f6_try3`, Seed 42 `fb519f73…`, `summit_crest=True`. Details in the data-gate doc.
- **Try 2 (ruling 35; builder's report, not a verdict).** Runs `f6_try4`, `f6_try5` (2 of 3; the third was not spent, see the fork below). **Recommended: `Tools/data/relief_out/f6_try5`**, `summit_crest=True`, Seed 42 `10109f75bff8…`. Dial default stays False.
  - **Cause check (step 1), Seed 202 export vs `f5_try7`, share of cells south of y 2500 moving < 0.5 m:** try 1's shift 3.0 %; shift forced to 0 south of y 2500 **47.4 %** (not > 99 %). So the per-row shift was only part of the cause. Split on the 10 m macro: with only the north shift, 73.5 % of cells stayed, down to y 390. Three things carried the change south: (1) the thalweg's 1200 m toe smoothing, plus the staircase that reads its slope, moved `dx` up to 70 m on every row; (2) the toe distance `er` (a distance transform) moved down to y 1590; (3) the dip-valley set was redrawn, because its placement, gap redraws and length ranking read the crest line. The summit alone left 98.3 % of macro cells in place (94.4 % on the export).
  - **Change (macro.py):** (a) `_structure` builds the base (dial off) first. It keeps the base's valley frame and floor (`er`, `W`, `dx`, `xt`, `thal`, `floor`, east range, hill), and only the strata (crest, face, dip slope) read a shifted x. (b) `_crest_shift(r, B)` is the pull. Per row it is the 400 m-smoothed base crest's pull into `CREST_N_BAND_M`, eased in (smoothstep) from y 2500 to the N edge. It only moves west. Per cell it is full west of the new toe and fades linearly to 0 at 200 m east of the base main toe, so the map stays monotonic. (c) The dip valleys are drawn on the base crest (the same draw), then each axis moves with the pull at its own y: south of y 2500 they are unchanged. (d) Gorges take their depth from the relief without the summit (`relief_g`); in `f6_try4` the summit had deepened one into a 4 m macro pit on 42. The base plinth runs west under the moved face, so a bench lies between the new and old toe (the NE floor). Dial off is bit for bit the old export (pinned hash test passes).
  - **Crest row** (`crest_row`, export; C3: top 910 m at (1350, 3430), N edge 734 m, 3 saddles, x 1035/1252/1008):
    - 42: top 985 m at (1230, 3370), N margin 630 m, N edge 752 m, 6 saddles ≥ 30 m, x 938/1348/1212;
    - 101: top 922 m at (1470, 3190), margin 810 m, N edge 742 m, 6 saddles, x 975/1568/1158;
    - 202: top 893 m at (1450, 3230), margin 770 m, N edge 662 m, 6 saddles, x 325/1490/1032.
    - Against `f5_try7` (N-edge x 1545/2012/2250, top at the N edge on 101 and 202), each crest now bends back NNW. Saddles include deep ones (113-134 m) next to the summit at y ~2700-2800 (in `f5_try7` too) and at y 3600-3900.
  - **Locality** (export vs `f5_try7`, share of cells < 0.5 m; 42 / 101 / 202):
    - south of y 2500: 93.4 / 90.8 / 89.0 %;
    - south of y 1750: 99.7 / 99.7 / 100.0 %;
    - north third, > 500 m east of the base toe: 89.4 / 91.2 / 88.9 % (max 5.8 m).
    - The macro itself stays within 0.2 m south of y 2250 (202); the 10 m-macro test asserts < 0.5 m south of y 2000. What is left comes from the quilt's local re-pick, which reaches ~750 m beyond the changed ground (y 1750-2500, up to 45 m on 202). So > 99 % south of y 2500 cannot be met while the crest and summit change north of y 2500. **Needs the orchestrator's call on the measure.**
  - **Pits > 6 m, new in the zone (4 m export, SW origin, 150 m match):**
    - 42: (1092, 3004) 15.1 m;
    - 101: (1104, 3548) 16.5 m and (1260, 3200) 6.3 m; its old gorge pit at (1476, 2820) deepened 8.3 → 22.5 m;
    - 202: (1632, 2740) 14.2 m, at the gorge notch.
    - **Fails the "no new pit" target.** The 10 m macro has no closed pit over 0.5 m in the north on 101, and on 202 only 0.6 and 2.0 m at the west edge. On 42 the 2.2 m one at (1040, 3760) is not at the 42 export pit. So these pits come from re-picked quilt detail on the moved ridge, and macro dials cannot reach them (`f6_try4` → `f6_try5` changed only 42's).
  - **By eye (my look, not the gate):** each crest bends NNW and has one summit block in the north third. C3's east face keeps running NNE to x ~2070 at y 3900 while its crest bends west; ours moves west with the crest (face x at y 3900: 1390/1290/1290; `f5_try7` 2150/2210/2870). So the NE floor is now wider than C3's. 202's north flank reads partly E-W.
  - **Fork, stopped on (method choice for the orchestrator):** in this model the crest is the lip of the face, so a pull that bends the crest NNW also bends the face. C3 needs a plateau whose high line sits ~450-1000 m west of the lip. Options: (1) keep `f6_try5`; (2) a weaker pull (band ~1400-1700): face nearer C3, crest heading N rather than NNW; (3) a new form: a summit plateau set back west of the lip, with the pull reduced, so the crest bends while the face holds. I did not spend run 3 on a guess between them.
  - **Tests:** `pytest relief -m fast -q` 68 passed; `tests/test_crest.py` 11 passed (`test_crest_line_in_band` and `test_summit_moves_heights_not_strata` replaced by `test_crest_bends_back_west` and `test_valley_frame_and_south_stay`); `tests/test_west_lowland.py` 14 passed (its dial-off test now passes `summit_crest=False`).
  - **Dials:**
    - `CREST_N_BAND_M` (850, 1200): fitted to C3's crest x of 1008 at the N edge (crest_row).
    - `CREST_SHIFT_Y0_M` 2500: from ruling 35.
    - `CREST_SHIFT_EAST_M` 200: my pick; it keeps the map monotonic and is narrow enough to leave the floor alone.
    - `CREST_SHIFT_SMOOTH_M` 400: kept from try 1, now smooths the base crest before the pull.
    - Summit dials: unchanged from try 1.
    - `CREST_X_BAND_M` removed.
  - Unverified: D4/D5 summit box, D1-D3/D6 rows, and Seed 303 (held out). Scratch scripts are in the session scratchpad, not the repo.
- **Method 2, try 1 (ruling 36; builder's report, not a verdict).** Runs `f6_try7`, `f6_try8`, `f6_try9` (budget spent). **Recommended: `Tools/data/relief_out/f6_try9`**, `summit_crest=True`, Seed 42 `6d26c96f00a4…`. Dial default stays False; dial off is still bit for bit the old export (pinned-hash test passes).
  - **Cause check (step 1): where try 2's faults came from.** I ran each stage at 4 m on the `f6_try5` code: macro only, plus quilt detail, plus rills, plus breach (the export). For each spot I also compared the quilt detail with the dial-off detail.
    - 42 bowl (1063, 3011): **quilt re-pick.** There is no pit in the macro; with the quilt it is 15.1 m (the dial-off quilt has none there). The detail there moved 46 m.
    - 42 E-W scratch (y ~3726): **quilt re-pick.** The macro is smooth there and the line first appears with the quilt (the detail moved 42 m). The macro had a 2.4 m closed dip close by.
    - 202 knife groove (x 2060-2200, y 3510-3650): **the generator's breach cut** (`_breach`, a straight 8-connected outlet up to 5.2 m deep). It drains a 4-6 m pit that came from re-picked quilt detail; rills had no part in it.
    - 101 straight-edged block at the N edge: **macro**, made by try 2's crest pull. Method 2 has no pull.
    - So method 2 drops the pull. The bowls, scratches and grooves come from re-picked quilt detail, plus breach cuts through re-pick pits; macro dials cannot reach them (see the fork below).
  - **Method 2 (macro.py; the try 2 pull, `_crest_shift`, its band constants and the moved dip valleys are removed):**
    - The base structure still supplies the valley frame and floor. The strata are not shifted, so the lip, face and NE floor are where `f5_try7` has them (a test checks the lip line is identical on every row).
    - `_summit`: only `SUMMIT_LIP_SHARE` 0.4 of the block stays on the lip. North of the summit, a per-row relief scale (`_no_climb`) holds the lip with no climb back up to the N edge (at most a 10 m knob).
    - `_plateau` raises ground west of the lip from 600 m south of the summit to the N edge. A high line bends back from the lip to x 1000 at the N edge, standing up to 40 m above the lip. The ground falls linearly from the high line to the lip; west of the high line it falls at `west_dip_deg`, and the lift fades out within 600 m. Dip valleys and gullies are not cut where the plateau is raised.
    - `_knobs` (stream 19, new): a summit knob set 350 m west of the lip, 100-140 m high, and 2-4 knobs of 20-45 m on the high line, each 300-500 m across. They are added after the macro blur.
  - **What each run changed** (my look and the macro checks, not the gate):
    - `f6_try7`: the face is back in place. But the plateau lift ended over 300 m, which left a ~150 m E-W slope across the whole west at y ~3000 on 101 and 202.
    - `f6_try8`: the plateau starts 600 m south of the summit, and knobs added. The E-W slope was still there (the west flank lift reached the W edge), and the summit was a smooth dome at the lip.
    - `f6_try9`: the west flank lift fades within 600 m; most of the summit block moves to a knob set back from the lip; knobs are added after the blur.
  - **Crest and face rows** (`f6_try9`, export; C3 in brackets):

    | | 42 | 101 | 202 | C3 |
    |---|---|---|---|---|
    | Patch top (m, at x, y) | 934 at (1170, 3450) | 867 at (1330, 3150) | 903 at (1530, 3210) | 913 at (1330, 3450) |
    | N edge height (m) | 760 | 678 | 685 | 734 |
    | High-line x at y 4000 | 1128 | 1182 | 1240 | 1008 |
    | Face x at y 3900 | 2030 | 2110 | 2350 | 2070 |
    | Face x at y 3500 | 1610 | 2010 | 2130 | 1790 |
    | `f5_try7` face x at y 3900 | 2150 | 2210 | 2870 | — |

    - Saddles ≥ 30 m: 5 each (C3 3); the one beside the summit is 81-95 m deep.
    - The N-edge profile falls with no climb back: a test checks the row maximum climbs < 25 m north of the summit (101's largest is a ~12 m knob).
  - **Locality** (export vs `f5_try7`, share of cells < 0.5 m; 42 / 101 / 202):
    - south of y 1750: **100.0 / 100.0 / 100.0 %** (max 0.2 m);
    - south of y 2500: 98.6 / 94.6 / 96.2 %;
    - north third, > 500 m east of the base toe: 89.2 / 91.0 / 88.3 % (max 5.8 m). This is quilt re-pick near the plateau; the macro there is unchanged.
  - **Pits > 6 m, new** (4 m export, SW origin, 150 m match):
    - 42: (1080, 3020) 8.4 m and (1692, 3688) 6.2 m;
    - 101: none (`f5_try7`'s 8.3 m gorge pit is gone too);
    - 202: (1380, 2720) 6.2 m.
    - The 10 m macro has no new closed pit over 0.5 m on any Seed. These pits are from quilt re-pick, as in the cause check. **Still fails the "no new pit" target on 42 and 202.**
  - **By eye** (`f6_try9`, north third vs C3): a broad massif. The face runs NNE where f5 had it, and the summit stands ~300-500 m west of the lip with a second top on the lip (42, 101). Knobs sit on the high line, which bends back NNW. Still short of C3: the plateau north of the summit reads smoother than C3's (the quilt adds little detail on low macro slope), and 202's summit is still rounder than C3's ragged block.
  - **Fork, stopped on (for the orchestrator):** re-picked quilt detail makes the remaining bowls, scratches and breach grooves, and macro dials cannot reach it. Form 3 already picks the dip slope's detail from the `dip_valleys=False` macro. Picking from the `summit_crest=False` macro too (`generator.hybrid_parts`, not mine to edit) would keep f5's detail on the plateau and end the re-pick inside the zone. The cost is that the plateau's detail is chosen for the old ground.
  - **Tests:**
    - `pytest relief -m fast -q`: 69 passed.
    - `tests/test_crest.py`: 12 passed. New: `test_lip_stays_and_high_line_bends_back` and `test_no_climb_keeps_knobs_not_climbs`. `test_summit_inside_the_north_third` now checks the macro falls to the N edge.
    - `tests/test_west_lowland.py`: 14 passed.
  - **Dials** (all new in method 2):
    - `PLATEAU_HIGH_X_M` 1000: fitted to C3's high line, ~1000-1020 m at y 3900.
    - `PLATEAU_SOUTH_M` 600: by eye from C3 (the summit sits beside the lip at y 3450; the plateau is ~1 km wide at y 3900).
    - `PLATEAU_RISE_M` 40: C3 row y 3900 (753 m high line, ~700 m lip).
    - `PLATEAU_WEST_M` 600: C3 row y 3900 (753 m at x 1000, falling to 396 m at the W edge).
    - `PLATEAU_SMOOTH_M` 400 and `PLATEAU_H_SMOOTH_M` 150: my picks (no jogs; saddles kept).
    - `NO_CLIMB_KNOB_M` 10: C3's profile falls 899 → 810 m with no climb. `NO_CLIMB_SMOOTH_M` 200: my pick.
    - `SUMMIT_LIP_SHARE` 0.4: my pick.
    - `KNOB_SUMMIT_BACK_M` 350: C3, summit at x 1330 against face x 1790.
    - `KNOB_SUMMIT_H_M` (100, 140): C3, the summit stands ~100 m over the lip beside it.
    - `KNOB_N` (3, 5), `KNOB_H_M` (20, 45), `KNOB_R_M` (150, 250): by eye from C3's 25 m contours.
    - The other summit dials are unchanged.
  - **Needs the orchestrator:** seed stream 19 (`_knobs`) and the plateau and knobs as a new form need an ARCHITECTURE line (§2.1 and the stream list), which I don't own. Not checked here: the D4 summit box, D1-D3/D6, and Seed 303. Scratch scripts are in the session scratchpad.
- **Method 2, try 2 (ruling 37; builder's report, not a verdict).** Runs `f6_try10`, `f6_try11`, `f6_try12` (budget spent). **Recommended: `Tools/data/relief_out/f6_try12`**, `summit_crest=True`, Seed 42 `41d2360e0c5b…`. Dial default stays False; dial off is still bit for bit the old export (pinned-hash test passes).
  - **Cause check (step 1), run stage by stage at 4 m on the `f6_try9` code** (macro only, plus quilt detail, plus rills, plus breach; and the detail with the dial on vs off):
    - 101 E-W bar (1650, 2945): **quilt re-pick, not a macro gate.** The macro change there is smooth (20-130 m, no step along y). The no-climb rule is not active there (the summit is at y 3140), and the plateau weight eases over 600 m. The detail moved 66 m between dial on and off.
    - 202 E-W line (2260, 3140): **quilt re-pick.** The line first appears with the quilt detail.
    - 42 pit (1069, 3021): **quilt re-pick.** No pit in the macro; 8.4 m with the quilt.
    - 42 scratch (1450, 3950) and 202 scratch (1800, 3770): **breach cuts** (4.7 m and 4.4 m, straight outlets) draining 4.6 m and 4.1 m pits that the re-picked detail made.
    - 303's 850 m wall: not checked (held out). Likely cause: the summit block sat on the lip and, through the scarp widths, widened the face where the block's along-strike ends cross it. The block is now off the lip.
    - The y-only gates (the no-climb row scale, the plateau's start weight) were not the cause on my Seeds. Both now follow strike anyway: a per-row profile read at the crest's along-strike coordinate and spread by each cell's own b (`_along_strike`).
  - **Changes:**
    - macro.py: `_along_strike` (above).
    - `SUMMIT_LIP_SHARE` 0: the lip keeps only the fall.
    - The summit and knobs are now `_knot`s. Each has a near-flat top (falls 25 % to its edge), a ragged outline (three Seed-drawn harmonics of order 2-4, 6-14 % each), a 90 m bluff, and 2-4 V gullies (walls `GORGE_WALL_DEG`, as the face's gorges). The gullies head at 0.5-0.8 of the radius and deepen to 0.8 H at the bluff foot. Each cut is capped by the knot's height, so gullies drain. Summit knot: 330 m radius, 100-140 m high, 350 m west of the lip; other knots 20-45 m high.
    - generator.py (change 3): the detail is picked from the `summit_crest=False` macro (as form 3 does), and its slope amplitude is re-scaled new over old using the quilt's own rule (`quilt.AMP_FLOOR`, `AMP_FULL_DEG`, `_maps`; quilt.py untouched). Where the summit moved the macro more than 20-60 m (`SUMMIT_REPICK_M`), it blends smoothly to detail picked from the new macro.
  - **What each run showed:**
    - `f6_try10` (old detail only): 3 / 3 / 5 new pits over 6 m (up to 18.5 m). The old steep-face detail now sits on ground the summit moved 120-200 m (the N face cut down so the ground falls to the N edge). Check: on the dial-off macro, the same detail has no pit at any of those spots. 42 also had 400 m straight gully scars.
    - `f6_try11` (amplitude re-scale, gullies only in the bluffs): 2 / 1 / 2 new pits (10-14 m).
    - `f6_try12` (blend to new detail where the macro moved > 20-60 m): 0 / 0 / 0.
  - **Crest (high line) row** (`crest_row`, export; C3 in brackets):
    - top: 42 942 m at (1330, 3390); 101 892 m at (1610, 3170); 202 887 m at (1670, 3190), with its Patch peak 895 m at (1450, 3310) [913 m at (1330, 3450)];
    - N edge height: 722 / 677 / 687 m [734];
    - high-line x at y 0 / 2000 / 4000: 938/1348/1212, 975/1568/1188, 325/1490/1208 [1035/1252/1008];
    - saddles ≥ 30 m: 5 each [3].
  - **Face row, named separately** (steepest east-facing slope east of the high line; C3 and `f5_try7` in brackets):
    - y 3900: 1870 / 2090 / 2330 [C3 2070; `f5_try7` 2150/2210/2870];
    - y 3500: 1570 / 1810 / 2130 [C3 1790].
  - **Locality** (export vs `f5_try7`, share of cells < 0.5 m; 42 / 101 / 202):
    - south of y 1750: 100 / 100 / 100 %;
    - south of y 2500: 100 / 100 / 100 %;
    - north third, > 500 m east of the base toe: 99.99 / 100 / 99.87 %.
    - The E2 hill and forms 1-5 are unchanged.
  - **Pits > 6 m, new:** none on any Seed. 101's old 8.3 m gorge pit is gone too.
  - **4 m spots from ruling 37** (`f6_try9` vs `f6_try12`, 4 m hillshade, my look):
    - 42 pit (1069, 3021) and the scratches at 42 (1450, 3950) and 202 (1800, 3770): gone.
    - 202 E-W line at y ~3140: gone.
    - 101 bar area (1650, 2945): no bar visible.
  - **E-W line check (20 m hillshade of the north third, by eye):** no straight E-W bar or wall on 42, 101 or 202. The numeric detector I tried did not single out try 9's 101 bar (summit curvature swamps it), so this check is by eye only.
  - **Open, by eye (stopped on):** each summit knot reads as a ragged flat-topped mesa, not C3's gullied knot.
    - Its 90 m bluff makes a steep ring: on 42, 110 m over 50-100 m on the west side, where the knot overhangs the plateau's west flank. At 4 m it shows as a dark curved band.
    - The gullies show only as small notches.
    - The plateau north of the summit is smooth (the old detail re-scaled down for flat ground).
    - Next levers: a lower or wider bluff (`KNOT_BLUFF_M`), a summit knot placed on the high line rather than over the west flank, and longer gullies with a bend.
  - **Tests:**
    - `pytest relief -m fast -q`: 69 passed.
    - `tests/test_crest.py` + `tests/test_west_lowland.py`: 26 passed (including the dial-off export hash).
  - **Dials (new in try 2):**
    - `KNOB_SUMMIT_R_M` 330: C3's summit block, ~700 m across above 750 m.
    - `KNOT_TOP_FALL` 0.25: my pick (near-flat top, no nested rings).
    - `KNOT_RAGGED` (0.06, 0.14), `KNOT_BLUFF_M` 90, `KNOT_GULLY_N` (2, 4): by eye from C3's summit.
    - `KNOT_GULLY_HEAD` (0.5, 0.8): from `f6_try10`'s scars.
    - `KNOT_GULLY_DEPTH` 0.8: my pick.
    - `SUMMIT_REPICK_M` (20, 60) in generator.py: from `f6_try11`'s pits.
    - `SUMMIT_LIP_SHARE` 0: ruling 37's 303 wall.
    - Earlier dials unchanged.
  - **Needs the orchestrator:**
    - ARCHITECTURE §2.1 and the stream list need stream 19 (knots) and the generator row (form 6 detail pick and blend). I don't own that file.
    - The blend re-picks some detail on strongly moved ground, about the north third's face top north of the summit. That differs from a pure "old detail" pick; the result is in the numbers above.
    - Not checked: D4, D1-D3/D6, and Seed 303.
