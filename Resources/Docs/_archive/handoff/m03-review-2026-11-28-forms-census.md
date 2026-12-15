# Review: 12-form census, a2_final Seed 42 vs C3 (2026-11-28)

**Summary.** An independent check of the builder's per-form labels in `Resources/Docs/Visuals/m03-forms-a2/builder_verdicts.md`. I read `forms_a2.py`, `relief/tracers.py`, `schema.drainage_rows`, all crops (downscaled), and re-measured from the 20 m heightfields.
- I agree on 9 of 12 labels and disagree on 3: tors (close -> partial), apron (wrong -> partial, its fault is really the floor's), gullies (partial -> wrong).
- The crest really does swing the wrong way. The sign of crest_swing is correct (north end minus south end, row 0 = north), and the tracer never pins to its 400/2600 m band edges.
- Most of the "wrong" east-side forms share one cause. The ground east of the apron is a tilted plain, not a floor: median slope east of the floor edge is 5.5 deg against C3's 2.9 deg.
- Four measurement artefacts:
  - floor_width counts flat cells west of the crest.
  - The floor-edge tracer overshoots the visible slope break on a2.
  - Cyan lines on planar slopes are grid-aligned flow lines, not valleys.
  - East-third relief can't see the remnant hill.
- Method: picture plus re-measurement by the reviewer. Not run: any check on other Seeds.

| # | Form | Builder | Mine | Agree? | Evidence |
|---|---|---|---|---|---|
| 1 | Crest line | wrong | wrong | yes | Crest x per 500 m, N to S. C3: 1300, 1380, 1340, 1240, 1100, 1120, 1020 (swings SSW). a2: 1160, 1060, 1200, 1340, 1400, 1520, 1440 (swings SSE). South 500 m height 455 against 551 m. The fall (110 against 102 m/km) and the wobble (33 against 38 m) are close. |
| 2 | East face width | close N, wrong S | partial | yes | N 1955 against 1736 m (+13 %), S 882 against 642 m (+37 %). With a 5 deg break in place of the 3 deg edge: 1853 against 1725, 765 against 594. The south is still wide. |
| 3 | Cliff band | close | close | yes | Cliff cells N/S 2.36 against 2.90. Rows with no cliff: 9 against C3's 19, so there is no gap like the old one. |
| 4 | Tors | close | partial | no | Plain hillshade (900-2300 E, 2200-3700 N): C3 has small, sharp knobs in a line; a2 has larger, softer lobes and a broad dark face. Numbers tie: 80 m high-pass std 18.2 against 18.1, 3 peaks each. Needs the author's eye. |
| 5 | Apron | wrong | partial | no | Cliff foot to 7 deg break: N 814 against 1017 m, S 510 against 431. Cliff foot to 3 deg edge: 1486 against 1157. The skirt's wide-N/thin-S shape holds. The extra "width" is a long 5-7 deg tail that never flattens, which is form 6's fault. |
| 6 | Flat floor | wrong | wrong | yes | Flat share 0.08 against 0.21. Flat width east of the crest: N 282 against 774 m, S 260 against 1021 m. It doesn't widen south. |
| 7 | Trunk and meanders | wrong | wrong | yes | The meanders crop shows a straight trunk with no wiggles. Angle to strike 44 against 34 deg. Trunk cells 175 against 231. |
| 8 | Apron gullies | partial | wrong | no | The a2 cyan lines run due E in grid-straight rows, not SE. Tributary bend 4.0 against 8.9 deg. The apron hillshade shows no SE grooves (high-pass std 5.1 against 3.1 m is roughness, not gullies). |
| 9 | Dip slope valleys | wrong | wrong | yes | The dip crop shows a2's cyan as parallel due-W rows over a knobbly texture, with no broad branching hollows. High-pass std 5.9 against 7.2 m. |
| 10 | Second spur line | wrong (not visible) | wrong | yes | Mean W profile from the crest, 2.2-3.7 km N, detrended: C3 has a rise from -40 to -24 m at 500-600 m west of the crest. a2 falls steadily (-31, -47, -61 ... -74). This is measured from the crest, not from the fixed 800 E line. |
| 11 | East upland, remnant hill | partial | partial | yes | The upland crop shows NW-SE incised valleys in the a2 south-east, but no knob near 3700 E, 2300 N. East-third p90-p10 (107 against 103 m) can't tell them apart because it includes the apron. |
| 12 | Outside the Patch | not judged | not judged | yes | No crop. |

**Shared causes and artefacts**
- One cause, the tilted east lowland (no floor belt), explains:
  - the narrow floor (6)
  - the over-wide apron (5) and south face (2)
  - the straight trunk with no room to meander (7)
  - grid-straight flow lines in place of bending gullies (8).
  Fix the floor first and re-measure 2, 5, 7 and 8 before treating them as faults of their own.
- Crest (1) is its own fault. The south crest also sits about 400 m east of C3's (1440-1520 against 1020-1120), which adds to the south face width (2).
- Artefact: `floor_width_*` sums flat cells over the whole row, including west of the crest. That inflates a2 from 282 to 376 m (N) and from 260 to 343 m (S); C3 is unaffected. The fix is to mask to east of the crest.
- Artefact: the floor-edge tracer picks the first cell under 3 deg. On a2 it lands about 100-120 m east of the 5 deg break and jumps in 3 rows (the box-shaped jogs in the face and apron crops). On C3 it lands 11-48 m from the break.
- Artefact: on planar slopes, cyan channel lines at 0.02 km2 are D8 grid lines (straight E-W rows). They show flow direction, not incised valleys, in the dip, gullies and upland crops. The crest tracer's 400-2600 m window is fine: no row pins to an edge.

Checks run: reviewer scripts in the session scratchpad. They re-measure from `va.windows20(("C3",))` and `va.to20(va.load_seed(a2_final, 42))` using `relief.tracers.marks`. Everything else is `unverified`.
