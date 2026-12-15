# Handoff: direct ridges, run until it looks like C3 (2026-11-19)

## What the author wants
A hillshade of the Patch that looks like C3: **ridge lines, valley floors, and drainage cut into them**. That's all. Show pictures at every step. Keep running and adjusting until it looks right, judged against the validation schema below. Don't stop to ask between iterations.

## Why this replaces the old plan
The geology simulator (rock stack, thrusts, tilt, erosion by rock hardness) produced a flat table-top, not ridges. See the last section of `Resources/Docs/Explainers/m03-erosion-grill.md`. The author has set it aside. **Rule changes the author approved (2026-11-19):**
- Ridge shape and spacing come from **measuring C3**, not from geology citations. This overrides the CLAUDE.md rule that every generation rule cites a source, **for this card only**.
- **Tuning dials to make the result match C3 is allowed here.** This overrides memory `feedback_no-fudge-dials` for this card only. Log every change.
- Still in force:
  - Terrain randomness comes only from the Seed. Use Seed 42 only.
  - Don't open the held-out windows (`check.json`, A, C2, C4, C5, C6).
  - Don't commit.
  - Leave other sessions' uncommitted files alone.

## The method (3 steps)
1. **Ridges.** Draw parallel ridges directly on a 200 x 200 grid of 20 m cells (4 x 4 km). Each ridge has a steep east face and a gentle west slope (a cuesta). Strike, spacing, height and asymmetry come from C3. Add Seed noise.
2. **Drainage erosion.** Cut drainage into the ridges using the Landlab pieces already in `Tools/erosion/model.py`: FlowAccumulator D8 with depression routing, FastscapeEroder, TaylorNonLinearDiffuser. Use **one K everywhere**, with no rock lookup. Watch out for the old trap: holding all four edges at 0 made cliff rims. Hold the edges at the starting surface, or use another boundary that gives no rim.
3. **Compare.** Put the hillshade beside C3's hillshade, at the same scale, sun angle and colour stretch.

## Where things are
- **DEM:** `Tools/data/grampians_clip_dem10m.tif`. C3 bounds: `Tools/data/tuning.json` → `window.bounds_xmin_ymin_xmax_ymax`.
- **Averaging to 20 m:** `dem_stats.coarsen(z, 2)` (`Tools/dem_stats.py`).
- **Checker:** `Tools/.venv/Scripts/python.exe Tools/landforms/check.py <heightfield.tif>`. It prints each attribute with pass or FAIL. Ranges: `Resources/Schemas/landforms/c3-ranges.schema.json`.
- **Output format:** the same as `Tools/data/erosion_out/final_seed42/` (GeoTIFF, 16-bit PNG and JSON in the card 11 format). Reuse the writer in `Tools/erosion/`.
- **Python:** `Tools/.venv/Scripts/python.exe`.

## Validation schema (the agent's own stop rule)
An iteration **passes** when both parts pass.

**A. Numbers.** Run `check.py` on the result. These attributes must pass (C3 range in brackets):

| Element | Attribute | C3 range |
|---|---|---|
| Ridge line | strike_deg | -1.2 to 12.8 |
| Ridge line | asymmetry (against-dip / with-dip median slope) | 0.79 to 3.21, aim near C3's whole-window 1.72 |
| Ridge line | against_dip_median_slope_deg | 12.0 to 13.7 |
| Ridge line | with_dip_median_slope_deg | 3.7 to 15.7 |
| Ridge line | crest_height_median_m | 599 to 691 |
| Ridge line | crest_height_max_m | 747 to 913 |
| Valley floor | local_relief_m | 263 to 418 |
| Valley floor | valley_floor_slope_deg | 2.8 to 8.0 |
| Valley floor | hypsometric_integral | 0.20 to 0.28 |
| Drainage | drainage_density_km_per_km2 | 1.85 to 2.35 |
| Drainage | stream_bearing_vs_strike_deg | 48 to 89 |
| No plateau | high_ground_share_percent | 0 |

Not gating, because the measurements are known to be unreliable: band_spacing_m (pinned at its 2000 m cap), hogback share, crest sharpness, block tilt contrast, crest_height_min. Set **ridge spacing** by counting crests on three E-W profiles across C3 and dividing the width by the count.

**B. Eye check.** Look at the side-by-side 480 px JPEG and answer each question with yes or no, giving a one-line reason:
1. Continuous ridge lines run the length of the Patch in C3's direction, broken only by gaps (water gaps), not by noise.
2. The valley floors between ridges are broad and fairly flat, not V-slots and not a plateau.
3. Branching drainage runs down both faces, with short steep gullies on the scarp and longer channels on the dip slope.
4. There's no cliff rim at the Patch edges, no grid or stripe artefacts, and no flat table-top.
5. Placed side by side, the two hillshades read as the same kind of country.

**Stop rule:** stop when A and B pass on Seed 42. Also stop after **20 iterations** and report the best one. For any run over 1 minute, say what it is and how long it should take. You don't need to ask between iterations.

## Pictures at every step (the author's explicit ask)
For each iteration *i*, write these to `Tools/data/ridges_out/iter_<i>/`:
- `1_ridges.jpg`: the drawn ridges before erosion, as a hillshade plus one E-W cross-section.
- `2_erosion.jpg`: 4 frames at 25, 50, 75 and 100% of erosion, as hillshades.
- `3_compare.jpg`: the result next to C3, hillshade plus cross-section.

Each picture is 480 px wide or less and under 60 KB. Put the PNG originals next to them. Keep `Tools/data/ridges_out/log.md` up to date. It has one row per iteration: the dials changed, the A result (how many of 12 pass and which fail), the B answers, and the next change with its reason. At the end, copy the best iteration's pictures to `Tools/data/ridges_out/best/`.

## Card and files
- Create the card `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--direct-ridges.md` in the format of its sibling cards. Its Build notes open with a 10-line plain summary for the author, then the log.
- When it passes, set the card to `ready-to-test`. The author makes the final call on look and feel.
- Owns: `Tools/ridges/` (new), `Tools/data/ridges_out/`, that card.
- Reads only: `Tools/erosion/`, `Tools/landforms/`, `Tools/dem_stats.py`.
- Add one row to the M03 card's cards table.
- Leave cards 18 (erosion-stage) and 19 (landform-checker) as they are. The author parked them.
- Test: `Tools/.venv/Scripts/python.exe -m pytest Tools/ridges/tests -q`. Write one small test: the Seed gives the same field twice, and the drawn ridges have the requested strike.

## Report to the author
Give the path to `best/3_compare.jpg`, the A table, the B answers, the iteration count, and the dials that ended up tuned. Write in plain language, and use no jargon without defining it.
