---
id: "m03-terrain-modelling-2026-11-11--landform-checker"
status: "verified"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-22T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b11w"
---
# Landform checker, first slice (E1, E2, E3, E8, E9)

Source: erosion and checker grill 2026-11-19, rounds 1 and 2 (M03 card). Elements and methods: `Resources/Schemas/landforms/elements.md` ([landform-list](m03-terrain-modelling-2026-11-11--landform-list.md), verified).

Blocked by: none.

Owns: `Tools/landforms/` (new), `Tools/data/landforms_out/`, `Resources/Schemas/landforms/c3-ranges.schema.json` (new), the `check-jsonschema` install in `Tools/.venv`, this card. Reads, never edits: `Tools/dem_stats.py` (import its functions), `elements.md`, `Tools/data/tuning.json` (C3 bounds), the DEM.

## What it builds

- **Measure:** a script that takes any heightfield (GeoTIFF, cell size from the file) and writes a JSON of the first-slice attributes: E1 cuesta ridge (strike, scarp slope, dip-slope angle, asymmetry, crest height range), E2 bands (spacing, local relief, valley-floor slope, height distribution), E3 hogback (share, crest sharpness, block tilt contrast), E8 dip-slope streams (drainage density, stream bearing vs strike, headwater position), E9 broad high ground (top slope, area share). Methods as in `elements.md`; the **new** ones (crest tracing, face finding, high-ground mask) are built here. Everything at 20 m (round 1 Q3): the real DEM averaged with `dem_stats.coarsen`.
- **Ranges from C3 only** (round 1 Q6): attributes with many instances (for example one scarp slope per crest) use p10-p90 of the values inside C3. Whole-window attributes use min to max over five overlapping 3 x 3 km sub-windows of C3 (four corners plus centre); because these depend on window size, any heightfield is measured on the same five sub-windows and its median is compared with the range.
- **Pass/fail:** ranges written as a JSON Schema (`c3-ranges.schema.json`); the measurement JSON is validated with `check-jsonschema` (reshape grill round 1). Per-attribute pass/fail only; no overall rule yet (round 1 Q7).
- **Held out:** no script takes a path to `check.json` or any window but C3 (round 2 Q8). The held-out windows are scored once at the end, in a later card.
- **Not in this slice:** E4 granite basin, E5 notch, E6 apron, E7 scree (second checker card).

## Test & pass requirements

**Role after the M03 autopsy (2026-11-21, P1 and P5):** the C3 ranges and pass/fail are diagnostics for the AI. The only stop rule for the relief is the author's sign-off of Seed 42 against C3. A failing attribute is reported, not a blocker. Tests 1 to 7 check that the tool works and still apply; test 5 stays because held-out windows run once, at milestone end.

1. **Licence recorded:** `check-jsonschema` installed in `Tools/.venv`, licence read from its package metadata and recorded here. Expected: present, and free or open source.
2. **Every first-slice attribute measured** with its method named; any that cannot be built as written is reported, not swapped silently. Expected: none missing.
3. **Passes on C3:** the checker on C3 itself passes every attribute. Expected: true.
4. **Fails on bad input:** a flat field and a smoothed-noise field each fail at least the E1 and E2 attributes. Expected: true.
5. **Held out:** `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/landforms` finds nothing. Expected: no match.
6. **Tests pass:** `Tools/.venv/Scripts/python.exe -m pytest Tools/landforms/tests -q`.
7. **Summary for the author:** Build notes open with a plain list of the C3 ranges per attribute, and the open question on the hogback proxy (`elements.md` question 2) answered or raised.

## Build notes

### Summary for the author (revised 2026-11-19 after author rulings, round 3)

Changes this round: E1 strike now comes from the gradient structure tensor; E2 band spacing from a zero-padded spectrum peak (both per sub-window); E1 scarp, dip-slope and asymmetry are replaced by slope and area share by facing direction on each sub-window; E9 kept as is (a plateau fails). `elements.md` is amended with a dated note. The crest-band scarp and dip numbers are gone; crest tracing remains only for crest height, crest sharpness and block tilt contrast (tilt contrast still uses each crest's 40 to 80 m west-side slope: not covered by the ruling, flagging it).

Facing method: dip direction = the across-strike direction pointing west. A cell faces with the dip if its downslope direction is within 45 degrees of it, against the dip if within 45 degrees of the opposite (45 is a rough placeholder). Shares are of all window cells, so they sum to under 100.

New C3 ranges (whole-window: min to max over the five 3 x 3 km sub-windows; crest sharpness: p10 to p90 of 13 crests):

| Element | Attribute | C3 range | Basis |
|---|---|---|---|
| E1 | strike_deg | -1.1776 to 12.8129 | min to max of 5 sub-windows of C3 |
| E1 | against_dip_median_slope_deg | 11.9689 to 13.6592 | min to max of 5 sub-windows of C3 |
| E1 | against_dip_area_percent | 30.1087 to 41.061 | min to max of 5 sub-windows of C3 |
| E1 | with_dip_median_slope_deg | 3.7278 to 15.6591 | min to max of 5 sub-windows of C3 |
| E1 | with_dip_area_percent | 36.5732 to 49.2695 | min to max of 5 sub-windows of C3 |
| E1 | asymmetry | 0.7941 to 3.2107 | min to max of 5 sub-windows of C3 |
| E1 | crest_height_min_m | 431.4009 to 535.0508 | min to max of 5 sub-windows of C3 |
| E1 | crest_height_median_m | 598.5612 to 691.1464 | min to max of 5 sub-windows of C3 |
| E1 | crest_height_max_m | 747.3337 to 912.5254 | min to max of 5 sub-windows of C3 |
| E2 | band_spacing_m | 1897.3666 to 2000.0 | min to max of 5 sub-windows of C3 |
| E2 | local_relief_m | 263.452 to 417.87 | min to max of 5 sub-windows of C3 |
| E2 | valley_floor_slope_deg | 2.8072 to 8.0118 | min to max of 5 sub-windows of C3 |
| E2 | hypsometric_integral | 0.1987 to 0.2832 | min to max of 5 sub-windows of C3 |
| E3 | hogback_share_percent | 0.205 to 1.488 | min to max of 5 sub-windows of C3 |
| E3 | block_tilt_contrast_deg | 4.5182 to 12.4121 | min to max of 5 sub-windows of C3 |
| E3 | crest_sharpness_m | 98.0 to 134.0 | p10 to p90 of 13 crests in C3 |
| E8 | drainage_density_km_per_km2 | 1.8506 to 2.3544 | min to max of 5 sub-windows of C3 |
| E8 | stream_bearing_vs_strike_deg | 47.7968 to 88.8056 | min to max of 5 sub-windows of C3 |
| E8 | headwater_above_median_share | 0.2222 to 0.3571 | min to max of 5 sub-windows of C3 |
| E9 | top_slope_deg | null | C3 has no value: not defined in any sub-window |
| E9 | high_ground_share_percent | 0.0 to 0.0 | min to max of 5 sub-windows of C3 |

Beside the orchestrator's rough check (whole C3, np.gradient): mine on whole C3 at 20 m with the Horn kernel: east-facing (against dip) 25.0% of area, median 13.2 deg; west-facing (with dip) 51.7%, median 7.7 deg; asymmetry 1.72. They agree. The per-sub-window ranges are wider than the whole-window figures: against-dip 30 to 41% of area and 12.0 to 13.7 deg; with-dip 37 to 49% and 3.7 to 15.7 deg; asymmetry 0.79 to 3.21 (one sub-window is not lopsided in this sense). Whole-C3 across-ridge bearing 88.9 deg (strike -1.1); sub-window strikes -1.2 to 12.8.

Plainly:
- **Band spacing is still pinned at the top of its allowed range.** Zero-padding gave 1897 to 2000 m, where 2000 m is the cap in `dem_stats.RIDGE_WAVELENGTH_RANGE_M`. The spectrum peak in a 3 km window is the longest wavelength allowed, so this is a window-size and cap limit, not a resolved ridge spacing. Reported, not changed.
- **E9 unchanged:** C3 has no broad high ground (placeholders as before); top slope accepts only null, share is 0 to 0; any plateau fails.
- **Hogback proxy (elements.md question 2):** still raised, not answered. Over-45-degree share is 0.2 to 1.5% in C3 and counts scarps too; crest sharpness is 98 to 134 m.

### Requirements

1. **Licence:** check-jsonschema 0.39.0 in `Tools/.venv`; metadata classifier "License :: OSI Approved :: Apache Software License", LICENSE is Apache 2.0. Pass.
2. **Every attribute measured, method named:** all 21 (E1 9, E2 4, E3 3, E8 3, E9 2). Methods: strike and across-ridge bearing from the structure tensor of the Horn east/north gradient; facing slopes and shares as above; asymmetry = against-dip median / with-dip median; crest tracing (highest cell within +-5 cells across the ridge, 20 m prominence, lines of 5 or more cells) for crest heights, sharpness (width within 20 m of crest height) and tilt contrast (p90 minus p10 of per-crest west-side slope, null under 3 crests); band spacing zero-padded 4 times; E2 relief, hypsometric integral and E3 share from `dem_stats.measure`; valley-floor slope = median Horn slope below the window's median height; E8 from Landlab D8 (density, mean stream axis vs strike, sources above window median); E9 mask (above p75 height, slope 15% or less, patch of 100 cells or more). None missing. Two simplifications, unchanged: height distribution is the hypsometric integral only; a per-crest attribute on another field is its median against C3's p10 to p90.
3. **Passes on C3:** all 21 attributes pass (E9 top slope as null). Weak by construction.
4. **Bad input:** flat fails 20 of 21 (not strike, which is 0 and inside the range). Smoothed noise (Gaussian blur 8 cells, rescaled to C3's mean and spread) fails 14: E1 strike, four facing measures, crest max height; E2 spacing, valley-floor slope, hypsometric integral; E3 share and sharpness; E8 all three. Both fail at least one E1 and one E2 attribute (author confirmed this reading, round 3 Q5). Pass.
5. **Held out:** `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/landforms` printed nothing. (The pattern's `.` also matches the JSON Schema CLI's name, so `check.py` builds that name from parts.)
6. **Tests:** `Tools/.venv/Scripts/python.exe -m pytest Tools/landforms/tests -q` gave `9 passed, 3 warnings in 19.65s` (warnings: divide-by-zero in dem_stats on the flat field). Added: structure-tensor bearing and facing on a lopsided synthetic, zero-padded spacing on a 1 km sine.
7. **Summary and hogback question:** above.

### Run times

`c3.py` about 10 s; pytest 19 to 27 s. No run over 1 minute.

### Files

`Tools/landforms/measure.py`, `c3.py`, `check.py`, `tests/`; `Resources/Schemas/landforms/c3-ranges.schema.json` (regenerated); `Tools/data/landforms_out/`; `Resources/Schemas/landforms/elements.md` (amended: E1 strike, E1 facing rows and asymmetry, E2 spacing, dated note).

### Choices still open

1. E9 plateau rule stays as ruled (a plateau fails); placeholders not loosened.
2. Pinned band spacing (above): acceptable, or change the cap or window size.
3. Block tilt contrast still uses the old crest-side dip slope; say if it should move to the facing measure.
4. Facing cone half-angle 45 deg and all other `PLACEHOLDER` constants are rough and untuned.

**Decided (AI, 2026-11-22):** choices 2 to 4 are measures, which the autopsy (task 1.4) leaves to the AI. All three stay as they are: no sign-off depends on these numbers now. The author may overrule.

### Test (2026-11-22, at the author's request, against the post-autopsy role above)

1. Licence: `pip show check-jsonschema` gives 0.39.0; classifier "License :: OSI Approved :: Apache Software License". Pass.
2. to 4. Covered by named tests in the run below: `test_schema_has_every_first_slice_attribute`, `test_c3_passes_every_attribute`, `test_bad_input_fails_e1_and_e2` (flat and noise). Pass.
5. Held out: `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/landforms` printed nothing. Pass.
6. `Tools/.venv/Scripts/python.exe -m pytest Tools/landforms/tests -q` gave `9 passed, 3 warnings in 19.29s`. Pass.
7. Summary and hogback question (raised, not answered): present. Pass.

Status set to `verified`.
