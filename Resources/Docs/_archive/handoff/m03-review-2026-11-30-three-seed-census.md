# M03 three-Seed census against C3 (2026-11-30)

**Summary.** The current generator (working tree, 2026-11-30) was compared with C3, the real 10 m DEM, on C3's 12 landforms, for Seeds 42, 101 and 202, by eye, with a fresh reviewer checking each verdict.
- Seed 42, the Seed every fix was tuned on, is best: 2 close, 5 partial, 4 wrong. Seeds 101 and 202: 0 close, 5 partial, 6 wrong.
- The crest line is the biggest spread: 42 roughly follows C3, 101 and 202 run as a straight diagonal across the Patch (strike 15° and 25° vs C3's 5°).
- Wrong on all three: tors, the trunk river, the west dip-slope valleys and spur line, and the south-east.
- The south-east (the author's focus) is wrong on every Seed for one main reason: the outlier hills are being skipped in code because their room comes out negative, so C3's lone knob and broad block never form. The upland ramp also stops 75 m short, and the SE spurs are striped and stuck to the south edge.
- Three levers are named; nothing was built.

**Standing author rulings** (copied unchanged from the parent card):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "this is being way to fiddly trying to exactly match c3. the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" (2026-11-28)

**Author's request (verbatim, 2026-11-30):** "visually analyze the matching parameters of each seed against c3 as they relate to our metrics and objectives for m03 and table the results" / "I am particulary interested in the comparison for the ranges in the south east. They look like the area requiring the most improvement across all 3 seeds"

## Design (settled in the grilling, 2026-11-30)

- **Input:** run `Tools/data/relief_out/current_2026-11-30` (working tree at 2026-11-30, uncommitted macro.py / generator.py edits included), Seeds 42, 101, 202. C3 = the real Vicmap 10 m DEM window (`grampians_clip_dem10m.tif`), averaged to 20 m, same grid as the Seeds. No pixel-by-pixel RMS: Seeds are compared form by form.
- **Rows:** the 12 C3 forms (`Resources/Schemas/landforms/relief/c3-features.md`), with the matching automated number beside each where one exists (validation / visual audit / census numbers).
- **Grade:** close / partial / wrong / not visible, by eye. Wrong = the author would see the difference at a glance (ruling 2026-11-28: by eye, C3 numbers are a guide).
- **Pictures:** large shape (crest, apron, floor, dip valleys, spur line) judged on the 40 m smoothed contour sheet; surface detail (cliff band, tors, gullies, creek) on the raw hillshade crops.
- **Spread column:** holds on all 3 / Seed 42 only / fails on all. Seed 42 is the tuning Seed (e.g. `east_turn_deg` 13 fitted on it), so 101 and 202 show whether a fix is the generator's or Seed 42's.
- **South-east deep dive** (box 2500-4000 E, 0-2500 N, south-west corner origin): by eye, then on C3 and each Seed: hill share of the box (not floor), highest peak and its prominence, number of separate hills, main valley bearing (C3 NW-SE), two E-W sections with C3 over each Seed. Then the cause in the generator (the outlier-hill code, decoupled 2026-11-28) and the likely lever. Diagnosis only; no build.
- **Form 12** (outside the Patch): not judged.
- **Check:** a fresh opus reviewer gets the crops, numbers and form text and tries to disprove each verdict; both verdicts recorded, the reviewer's evidence decides a disagreement.
- **Split:** the SE deep dive runs as a background opus subagent (reads macro.py / measures only, writes its pictures under `Visuals/m03-census-3seed/se/`); the builder does the 12-form crops and verdicts. The reviewer runs after both.
- **Output pictures:** `Resources/Docs/Visuals/m03-census-3seed/`.

## Result


Pictures: `Resources/Docs/Visuals/m03-census-3seed/` (each crop is C3 | 42 | 101 | 202; `numbers.json`; `census_3seed.py`, copied from the 2026-11-28 `forms_a2.py`). SE: `.../m03-census-3seed/se/`. Whole sheets: `Tools/data/relief_out/current_2026-11-30/relief_sheet.png`, `contours_sheet.png`. Reviewer (fresh opus): [m03-review-2026-11-30-reviewer.md](m03-review-2026-11-30-reviewer.md).

![whole](../Visuals/m03-census-3seed/whole.jpg)

### The 12 forms (recorded = reviewer's label where the two differed; its evidence was stronger each time)

| # | Form | Numbers C3 / 42 / 101 / 202 | 42 | 101 | 202 | Spread | What you'd see |
|---|---|---|---|---|---|---|---|
| 1 | Crest line | swing 353 / 259 / 693 / 1227 m; strike 4.8 ok / 14.7 FAIL / 24.7 FAIL | **partial** (builder close) | **wrong** (builder partial) | wrong | fails all | 101 and 202: one straight diagonal; C3 runs N-S then bends SSW. 42: north 800 m bends east where C3 bends west (720 m apart at 3950 N); south end 452 m vs 553 m |
| 2 | East face width | N 1736 / 1690 / 1386 / 1449 m; S 642 / 774 / 765 / 911 m | close | partial | partial | 42 only | 101 narrow in the north; 202 wide in the south |
| 3 | Cliff band | cover 2.3 / 3.9 / 4.5 / 3.5 %; rim 0.54 / 0.79 / 0.84 / 0.64 | close | partial | partial | 42 only | every Seed has more cliff than C3; 101 and 202 as a few large smooth blocks, C3 a chain of small patches |
| 4 | Tors | – | partial | wrong | wrong | fails all | C3's north cliff is knobbly and notched; 101 and 202 smooth slabs |
| 5 | Apron | N 1157 / 1278 / 1032 / 947 m; S 512 / 613 / 633 / 765 m | partial | **partial** (builder close) | partial | holds (partial) | outer edge a straight diagonal in all, missing C3's bend; 42's top juts; 202 wide south |
| 6 | Flat floor | flat share 0.21 / 0.25 / 0.33 / 0.26 | partial | partial | partial | holds (partial) | a flat band in all; its east side breaks into rough knobs where C3 rises into smooth hills |
| 7 | Trunk and meanders | 34 / 25 / 21 / 28° to strike | wrong | wrong | wrong | fails all | straight cut grooves; 42 has two parallel channels, 101 and 202 a Y join at 0.6-0.9 km N; C3 one faint wandering line |
| 8 | Apron gullies | – | partial | partial | partial | holds (partial) | SE grooves exist but run longer than C3's and out onto the floor (low confidence, both) |
| 9 | Dip-slope valleys | – | wrong | wrong | wrong | fails all | the Seeds' west side is a comb of parallel due-west lines; C3 has broad branching hollows |
| 10 | Second spur line | – | wrong | wrong | wrong | fails all | C3's west contours bend round side spurs; the Seeds' are near-straight bands |
| 11 | East upland and hill | see SE table | wrong | wrong | wrong | fails all | see below |
| 12 | Outside the Patch | – | – | – | – | – | not judged |

**Tally (close / partial / wrong):** Seed 42 2 / 5 / 4; Seed 101 0 / 5 / 6; Seed 202 0 / 5 / 6. The only "close" forms (face width, cliff band) are on Seed 42, the tuning Seed.

### South-east deep dive (box 2500-4000 E, 0-2500 N)

![se box](../Visuals/m03-census-3seed/se/se_box_4panel.jpg)
![se sections](../Visuals/m03-census-3seed/se/se_sections.jpg)

| measure | C3 | 42 | 101 | 202 |
|---|---|---|---|---|
| height range in box (m) | 336-590 | 325-480 | 324-474 | 330-475 |
| relief, p90 - p10 (m) | **126** | 80 | 87 | 79 |
| hill share (>15 m above a 1 km floor) | 0.40 | 0.36 | 0.25 | 0.29 |
| most prominent hill: height / prominence (m) | 498 / **53** (knob at 3650 E, 2010 N) | 465 / 27 | 465 / 21 | 427 / 21 |
| hills with prominence >= 15 m | 2 | 6 | 3 | 2 |
| grain bearing / strength (0 none - 1 all one way) | 141° / **0.09** | 135° / 0.31 | 134° / 0.50 | 139° / 0.60 |

**By eye:** C3 is one broad block climbing east to 590 m, with a steep lone knob (~115 m tall in the 1750 N section) cut off by a SW-NE valley. Every Seed is a smooth ramp that stops ~95 m up, with a cluster of small jagged NW-SE stripes hugging the south edge and nothing north of ~1200 N.

**Cause (traced in `Tools/relief/macro.py`; builder checked the skip in the code):**
1. **The outlier hills never appear.** `_outliers` (macro.py:374-399) fits each hill in the room between the thalweg and the east edge (`er_edge - 150 - p90(thalweg) - OUTLIER_GAP_M` 300). That room is negative in every Seed (about -13 / -403 m on 42, -260 on 101, -630 on 202), so the scale goes to 0 and the hill is skipped. They would have been 88-110 m tall. Why the room went negative since 2026-11-28 (47.8 m then, on 42) is `unverified`; likely the T1 turn / valley-frame changes.
2. **The upland ramp flattens at 95 m** (`east_upland_rise_m` 95 over `east_upland_len_m` 1200, macro.py:356). C3 keeps climbing ~170 m to the edge.
3. **The SE spurs are masked to the far south** (`se_ridge_relief_m` 65, `SE_SPUR_LEN_M` 500, stretched 3x NW-SE; mask `smoothstep(-b/1500 + 0.2)`, macro.py:435). Hence the south-edge stripes. Their grain is 3-7x stronger than C3's: over-textured, not missing.
4. The quilt adds no hills here (high-passed at 120 m, x0.55 on flat ground).

**Levers, most likely first (diagnosis only, nothing built):**
1. Give the outlier hills room again, or place them independently of the thalweg-to-edge gap (macro.py:387-393). Restores the missing knob.
2. `east_upland_rise_m` 95 → ~150-170, so the ramp keeps climbing to the edge.
3. Soften the SE spurs (lower `se_ridge_relief_m`, longer `SE_SPUR_LEN_M`, or widen the mask north): broad smooth block relief instead of stripes.

**Forks for the author:** (a) one broad SE block like C3, or the current 1-2 guaranteed outlier cuestas (author 2026-11-24)? (b) keep or soften the NW-SE spur texture?

## Checks
- Builder: crops and numbers from `census_3seed.py` on the `current_2026-11-30` run; each crop read at 900 px. The SE skip (`if s <= 0: continue`) checked in the code; SE sections read.
- Reviewer (fresh opus): 30 of 33 verdicts agreed, 3 changed (above), numbers matched `numbers.json` and the audit files; it re-measured the crest at 3950 N. Gullies (8) and meanders not checked at full resolution: low confidence.
- SE agent's measures checked against its own crops; bearing method self-test (artificial NW-SE stripes read 135°). Off-Patch block of C3 can't be counted.
