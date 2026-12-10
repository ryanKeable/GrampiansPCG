# Independent review of the reconciled M03 plan (2026-11-24)

**Summary.**
- **Verdict: PASS WITH CONDITIONS.** The author's two claims hold. The plan's fix list needs changes before Form A starts.
- "Not sheer enough" is **confirmed** with my own code (own loaders, own crest finder, profiles cut square to the true strike). C3 drops 159 m in the first 300 m east of the crest. The live Seeds drop 112–140 m. Scaled by each field's relief, the gap stays (C3 0.54, Seeds 0.32–0.46).
- "Flows on too much" is **confirmed** for Seeds 42, 202 and 303, mostly on the west (back) side. Seed 101 is close to C3.
- "C3 is a near-symmetric ridge, not a cuesta" is **confirmed**, and holds beyond the window: in the wider DEM, C3's ridge has low ground on both sides, at 260 m to the west and 350 m to the east.
- **The ridge-width numbers are fragile.** With each side's own low point as the floor (not the whole-map 5th percentile), C3 is 620 m wide and Seeds 101 and 303 are 620 and 660 m, inside the band. Only 42 (820 m) and 202 (920 m) stay too wide.
- **The width fault is old, not Form 2's.** The c41975e baseline was already 1,300 m wide on Seed 42 and 1,360 m on 202. Form 2 changed width by about 100 m at most.
- **The ±25 % band on the face cannot see the fault.** Three of four live Seeds (136/124/133 m) are already inside the plan's 116–192 m band. Only Seed 42 fails.
- **Form A's dial list misses the dials that set face height** (`bench_height_share`, `scarp_lower_deg`) and the main width dial (`DIP_SLOPE_SHARE`).
- Form A also changes two landforms at once (scarp and dip slope). That breaks ARCHITECTURE.md §3 rule 6.
- Discrepancy #9 is wrong: `grampians/` holds Form 2 try 3 (the reverted try), not scarp try 3.

## Claims checked

| Claim | My check (what I ran) | My number | Verdict |
|---|---|---|---|
| Reference read correctly (orientation, units, window) | Read the C3 transform; flipped Seeds from row-0-south | C3 transform e = −10 (row 0 = north), 10 m, 304–913 m, no nodata. Seeds flipped to north-up. Scarps face east in both. | confirmed |
| Plan's numbers reproduce | Re-ran `spine.py`, `side.py`, `runout2.py`, `dropplot.py x numbers`, `sheer.py` | All plan numbers reproduce exactly | confirmed |
| Scarp not sheer enough: east drop in first 300 m | Own code `review_plan/indep.py`: 20 m block mean, own crest (40 m smooth, fitted line ±140 m), profiles square to the fitted strike, median and mean | C3 159 (mean 148); try 2: 112 / 140 / 125 / 131 (means 111–134) | confirmed |
| Same, scaled by relief (bias from different heights?) | Drop at 300 m ÷ (crest − 5th percentile) | C3 0.54; try 2: 0.32 / 0.46 / 0.41 / 0.43 | confirmed |
| "Seeds match C3 for 200 m, then ease" | `dropplot` drop at 200 m | C3 102; try 2: 76 / 93 / 89 / 93; try 3: 93 / 115 / 88 / 97 | **disproved for live Seeds.** All 4 are already 9–26 m short at 200 m. True only for try 3. |
| Try 3 ">30° face height at or above C3" | `sheer.py` | C3 56; try 3 Seed 42 50 m | partly wrong (Seed 42 is below) |
| Form 2 made the face worse | try 3 vs try 2, both scripts | Seed 42: 128 → 110; Seed 101: 150 → 136; 202 and 303 about unchanged (±4, own code −11 on 303) | confirmed for 42 and 101 only |
| High ground 1.2–2.1× wider than C3 | `spine.py` (5th-percentile floor) vs own code (each side's own minimum within 1 km) | Whole-map floor: C3 680, Seeds 820–1320. Own floor: C3 620, Seeds 820 / 620 / 920 / 660 | **definition-sensitive.** Holds for 42 and 202. 101 and 303 pass with the alternative floor. |
| Form 2 widened the block | Baseline c41975e vs try 3 vs try 2 (`spine` and own code) | Whole-map-floor width, Seed 42: baseline 1300, try 3 1240, try 2 1320; Seed 202: 1360 / 1320 / 1320 | **mostly disproved.** The width was already there at c41975e. Form 2 changed it by ±100 m. |
| West side is the main excess | Own code: west drop at 300 m and west half-width | C3 117 m, 360 m; try 2: 58 / 98 / 34 / 74 m, 460 / 320 / 600 / 360 m | confirmed for 42 and 202; 303 partly; 101 matches C3 |
| C3 is near-symmetric along the whole window, not just in the median | Own code, west and east half-width per 500 m band, north to south | West 280–700 m, east 220–480 m in every band. West is always a little wider. The north end is widest (700/480). | confirmed |
| …and beyond the window | Read the DEM 4 km either side of C3 (`review_plan/wide.py`) | The ridge (median 590 m) falls to 262 m about 2.5 km west and 347 m about 1.2 km east. The next big range rises from 3 km east. | confirmed: a narrow ridge between valleys |
| Across-strike direction (rows E-W, strike ~8°) | Fitted the crest line on each field | C3 +6°, Seeds −8 to +11°. The cos error is about 1 %. | not a problem |
| Plan pictures show what they claim | Cropped the C3 and Seed 42 panels, and the Seed 42 profile panel | C3 is a wedge narrowing south. Seed 42 is a broad pale block. Seed 42's red line sits above C3 on both sides. | confirmed for Seed 42 |
| Discrepancy #4: cliff band fails 101 at try 3 and 303 at try 2 | Frozen gate `_gate` on both folders | 135 (fail) and 180 (fail) | confirmed |
| Discrepancy #5: stream bearing on Seed 202 at 88.7 | Frozen gate | 88.4 (fail) | confirmed (small difference in the value) |
| Discrepancy #7: 1b sees 0–400 m only; 5a accepts NNW | `visual_audit.py` PROFILE_CELLS = 20; `visual_audit.json` 5a band −17.7 to +7.5° | as stated | confirmed |
| Discrepancy #8: smoothness test fails | `pytest -k test_macro_never_reads_a_dem_and_is_smooth` | 0.0595 > 0.05, failed | confirmed |
| Discrepancy #9: `grampians/` holds try 3 | Compared pixels with `form1_try3`, `form2_try2`, `form2_try3` | Max difference vs `form2_try3` is 0. Vs try 3 it is 192 m. | **disproved**: it holds Form 2 try 3 (reverted) |
| Discrepancy #1: C3 understates cliffs | Read the explainer that cites the Vicmap spec | The source is cited, but the mechanism is off: a cliff of a few tens of metres spans 1–3 contours, not "between two". The 10 m grid and interpolation soften it. C3 still has 2.3 % over 40° and a 59° maximum. | unsure (the direction is right, the reason is shaky) |

## Plan issues, ranked by severity

1. **High. The bands can't see the fault.** By the plan's own band for Form A (154 m, 116–192), live Seeds 101, 202 and 303 already pass. Form A could "pass" without any visible change. Use a tighter band, or judge against the try-3 → C3 gap, or the relief-scaled share (C3 0.54). (plan lines 107, 114)
2. **High. Form A's dials don't reach the face height.**
   - The face is set by `bench_height_share` (face = top 50 %) and `scarp_lower_deg` (`macro.py:51-55, 179-193`). The plan lists neither.
   - The width of the dip slope is `DIP_SLOPE_SHARE` × `ridge_spacing_m` × the lobe amplitude (`macro.py:92, 363-364`). The plan lists only `dip_slope_power`. (plan line 107)
3. **High. Form A bundles two landforms.** It narrows the west dip slope and makes the east face taller. ARCHITECTURE.md §3 rule 6 says one landform per run. The old route's §6 gives the dip slope and the scarp to different forms. Split Form A into A1 (west back slope, width) and A2 (face height and knee), or get the author's OK for the merge. (plan line 91, 107)
4. **High. Model premise not put to the author.** C3 is a narrow symmetric ridge with valleys on both sides. `macro.py` is built as a cuesta with a dip slope about 1.5 km long. Narrowing it by dials may stall. A fork should ask whether the main range stays a cuesta or becomes C3's spine. The ruling "looks like C3; geology is a source of ideas" points to the spine. (plan line 76)
5. **Medium. The width measure is fragile.** Swapping the floor flips Seeds 101 and 303 from fail to pass. Under Fork 3(a) the builder would tune to a measure it wrote and nobody reviewed. Have the reviewer fix the width definition before Form A, whichever fork is taken. (plan lines 50, 160-163)
6. **Medium. The width is blamed on Form 2.** The ridge was already 1,300 m wide (Seed 42) at c41975e, before Forms 1 and 2. The summary's "Form 2 widened the block" overstates a change of about 100 m. Look for the cause in the dip-slope design, not only in `SADDLE_LIFT`. (plan lines 10, 50)
7. **Medium. "Seeds match C3 for 200 m, then ease" is true only for try 3.** Live Seeds are already 9–26 m short at 200 m. "Taller, not steeper" is only half right for the live state. (plan line 75)
8. **Medium. Re-baselining the smoothness test needs the author.** That test guards ARCHITECTURE.md §3 rule 3 (no noise under 250 m in `macro.py`). A taller, crisper face will push it further over 0.05. The plan says "fix or re-baseline with the reviewer". A guardrail change needs the author ("stops and asks first"). (plan line 136)
9. **Medium. Fork 1 ignores an earlier author ruling.** ARCHITECTURE.md §5 item 2 already has the author's two-tier target: about 90–120 m of > 30° cliff plus 90–110 m of talus. Fork 1 should start from it, not reopen "how sheer" from scratch. (plan lines 152-155)
10. **Medium. Form 2's damage to strike is missed.** On the frozen gate, Form 2 moved `strike_deg` from −4.4° to −18.0° on Seed 42 and from 16.4° to 30.4° on Seed 303 (C3 band −1.2 to 12.8). That is a large rotation. Discrepancy #14 mentions the bend but not that Form 2 made it worse. Form B must guard strike.
11. **Medium. An existing frozen row already backs the author and is unused.** Part B `against_dip_median_slope_deg` (scarp-side median slope, band 12.0–13.7°) fails on every Seed at baseline, try 3 and try 2 (10.6–12.2°). Use it as supporting evidence and as a Form A guide.
12. **Low. Guard baseline is ambiguous.** "No judged audit check that passes now fails": "now" could mean try 2, which already broke checks that passed on try 3. Name the baseline: try 3 or c41975e. (plan line 114)
13. **Low. Discrepancy #9 is wrong.** `data/relief_out/grampians/` is pixel-identical to `form2_try3` (the reverted try), not scarp try 3. The effect (not the live state) and the fix (re-run) stand. (plan line 137)
14. **Low. Discrepancy #6 uses try-3 pit counts** (88–108) and C3 = 1. The explainer says real windows have 0–6. Neither was re-measured on try 2. (plan line 134)
15. **Low. Discrepancy #5 is incomplete.** Try 2 also newly fails gate `crest_sharpness_m` on Seed 303 and `with_dip_area_percent` on Seed 42 against c41975e. The card lists the dip areas; the plan does not. (plan line 133)
16. **Low. Card status disagrees with the work.** The card's frontmatter says `ready-to-test`, but its notes say the author sent it back to in-progress and nothing new is built. CLAUDE.md says `status:` is the only truth. (card line 2)
17. **Low. Commit rule is unclear.** "Commit on a pass only" vs ARCHITECTURE.md §3 rule 7: "No commit until the author rules on the picture". Say which pass. (plan line 121)

Things I did not find wrong:
- The form order A → B, then floor, west slope, crest line and masks. The plan notes that B re-fits after A; the lobe envelope scales dip width in code, so A and B are coupled.
- No split.
- The heightmap-with-contours picture format.
- North/south flips, 401 vs 400 cropping, edge-row exclusion and the 4 m → 10 m averaging. None of them changes a verdict.

## What I ran
- Scripts are in the session scratchpad `review_plan/` (`indep.py`, `wide.py`), run from `Tools/` with `.venv/Scripts/python.exe`.
- I re-ran the builder's scripts read-only. I restored `sheer_curves.npy` after `sheer.py` overwrote it.
- I ran the frozen gate on `baseline_c41975e`, `form1_try3` and `form2_try2`, and the one pytest.
- I did not run the generator, the visual audit, or the full test suite.
- `unverified`:
  - What the author means by "flow on from the peaks" (across vs along the crest).
  - Whether C3's contour source hides a real cliff.
