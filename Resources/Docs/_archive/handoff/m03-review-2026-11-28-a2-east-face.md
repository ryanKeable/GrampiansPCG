# M03 review: A2 east face, run `a2_s35_lo30` (2026-11-28)

**Verdict: FAIL as a one-landform run.** The face change itself is real, but the run moves other landforms and breaks a frozen row.

- The middle third improved for real: the east drop at 300 m went from 131 m to 154 m (C3 159). This holds when the crest line is held fixed, so the crest picker moving did not cause it.
- The north third was already right and stays right (159 m, C3 164).
- The south third is still short (116 m, C3 136). About two thirds of its gain came from the crest picker moving one cell east. The south face is steep enough at the top; it is simply not tall enough, so it runs out after about 240 m.
- Gate Part A is 12/12. Part B is 11/14, the same count as 8ceab94, but the set changed: the frozen cliff-band row (ground over 30°) now fails at 140 m (band 80-120 m). The signed-off state `l1_try3` passes it (12/14). It fails on Seed 101 too (160 m).
- A second landform moved: the east outlier hills. A new hill chain rose 50-135 m over 1.2 km² of the east valley (3.3-3.8 km east, 0.7-2.2 km north). Visual-audit row 7a (outlier hill count) went from 1 (pass) to 3 (FAIL).
- The main crest got 9-20 m lower in every third. Crest rise-and-fall is 38.8 (guard "about 40+"); on the old crest line it is 41.3, so the peaks are kept, only lowered.
- What would turn this into a pass: decide on the outlier growth (author) and bring the cliff band back to 120 m or less.

## East drop at 300 m, per third (Seed 42, median, [quartiles])

| Third | C3 | before A2 (`l1_try3`) | candidate (`a2_s35_lo30`) | candidate, l1 crest held fixed | Seed 101: l1 → candidate |
|---|---|---|---|---|---|
| North | 164 [53-185] | 160 [89-187] | 159 [79-211] | 151 [118-205] | 151 → 171 |
| Middle | 159 [146-167] | 131 [103-161] | **154** [102-172] | 156 [116-176] | 151 → 170 |
| South | 136 [110-149] | 103 [82-118] | **116** [94-136] | 107 [87-123] | 116 → 124 |
| Crest minus lowest east ground, south | 200 | 198 | 183 | | |
| Crest rise-and-fall (m) | 55.4 | 40.0 | 38.8 | 41.3 | 44.3 → 45.3 |

The spread is wide. In the middle third the candidate's quartiles (102-172 m) still cover the old median, so one Seed cannot prove the gain is large. Seed 101 (run only to test that doubt) shows the same direction in all thirds, but there the middle overshoots C3 (170 vs 159).

## Issues, most serious first

1. **A second landform grew: the east outlier hills.** Method: height difference candidate minus `l1_try3` on the 20 m grid, and the contour pair. Evidence: 1.17 km² rose more than 25 m, up to +135 m; median height there went from 396 m to 449 m. Audit 7a: 1 pass → 3 FAIL (7b prominence: 29 FAIL → 51 pass). Cause, from the code: `macro._outliers` sizes each hill by the `room` between the main scarp toe and the east edge. A steeper face moves the toe west, so the hills get more room and grow to full size. Every A2 try does this (0.8-1.4 km², even `a2_s30_lo30`, which leaves the cliff angle alone). I reproduced `l1_try3` byte for byte with today's code (`review_a2_l1_repro_s42`), so the change comes from the dials, not from a code drift. The author should say whether the bigger hills are wanted; if not, the fix lives in the outlier code, which is a separate run.
2. **The frozen cliff-band row now fails.** Part B `cliff_band_width_m` is 140 m against a band of 80-120 m (measured in 20 m steps). It is caused by the 35° cliff, not the 30° talus: `a2_s35` (talus 26°) also fails, and `a2_s30_lo30` passes. ARCH §5 says the two-tier face must not fail this row. Part B count matches 8ceab94 (11/14) only because 8ceab94 failed a different row (hypsometry). Against the signed-off `l1_try3` it is one row worse. Only `a2_s40` and `a2_s30_lo30` keep 12/14, and neither hits the middle target.
3. **The south shortfall is mostly a height problem, not an angle problem.** The south face matches C3 for the first 200 m (85 m vs 93 m) and its steepest 60 m step matches (33°). After about 240 m it flattens (slope 15°, then 9°) while C3 keeps going at 20-26° to 300 m. The south crest sits 487 m (C3 525) and the crest-to-east-floor height is 183 m (C3 200). The A2 run made this worse: it lowered the south crest by about 9-15 m. Steepening further will not close the gap; a taller south face (crest height or south taper, the skeleton) would.
4. **The crest got lower everywhere.** Local crest top within ±200 m: north 778 → 764, middle 660 → 640, south 496 → 487. The macro layer alone shows the same (row maxima drop 8-12 m in two thirds), so it comes from the dials. The exact mechanism is `unverified`. The rise-and-fall drop from 40.0 to 38.8 is mostly the crest picker: on the old crest line it is 41.3.
5. **The west side changed too.** Half the ground west of the crest moved more than 5 m (largest 53 m), mostly by small amounts (thirds' medians -1 to -5 m). This is smaller than issues 1 and 4 but means "only the east face changed" is not true on the map.
6. **The 30° talus is part of the face, but watch it.** `scarp_lower_deg` sets the slope just below the bench, so it belongs to the A2 face profile. The note in `macro.py` says 30° once "shaded as a second cliff wall". The middle-third profile shows a small re-steepening at 240-300 m (25° then 29°), which C3 does not have. Audit row 1b (re-steepening) still passes (0).
7. **The builder's measure script is sound.** `a2_measure.py` measures due east along rows, not across strike; at the 7.8° strike that is under 1 % off. I re-ran it and got the same numbers. Its weakness is that it uses each run's own crest; the fixed-crest column above is the check for that. Moving 300 m by ±40 m changes the medians by 5-15 m, so differences under about 10 m are noise.

## Picture

![East-face profiles per third and height change map](../Visuals/m03-review-a2-east-face.png)

Left three panels: median height below the main crest, going east, for C3 (black), before A2 (blue) and the candidate (red). The candidate matches C3 to 300 m in the north and middle; in the south it falls short after about 240 m. Right panel: candidate minus before. Red is lower, blue is higher. The red band east of the crest is the steeper face. The blue block at 3.3-3.8 km east is the outlier hill chain that grew (issue 1). The speckle west of the crest is issue 5. I checked the render at 960 px.

## Checks run

- `a2_measure.py` on all eight folders (same output as the builder's).
- My scripts (scratchpad `rv/`): fixed-crest drops, offset sweep 260-340 m, per-third profiles, crest heights, difference maps, macro-only comparison.
- Gate and audit rows read from each folder's `validation.json` and `visual_audit_result.md`.
- New runs: `review_a2_l1_repro_s42` (reproduces `l1_try3` exactly), `review_a2_l1_s101` and `review_a2_cand_s101` (Seed 101, to test whether the gain is a Seed 42 fluke).
- Not checked: Seeds 202 and 303; the 5-panel sheet; pytest.
