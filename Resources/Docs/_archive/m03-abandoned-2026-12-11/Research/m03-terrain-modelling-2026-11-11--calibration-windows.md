# Calibration windows: candidates for window B

## Summary

- Window A (Mount William) is one 4 x 4 km square. To say what "Grampians-like" means for ridge spacing, stream density and cliff share, we need other real squares to compare against. This doc measures five.
- Rule, not eyeballing: cut the 50 x 50 km height map into 4 x 4 km tiles, drop any that touch no-data or overlap A, drop flat ones (relief below half of A's), then take five at evenly spaced steepness ranks (least steep to steepest). 53 tiles were eligible.
- All six squares are measured with the same script and methods (cell size 10 m everywhere). A's numbers did not change.
- **You pick window B from the table. I have not picked.** The other squares form the "natural variation band" from the calibration-method card.
- **A problem to look at before you pick:** A is steeper than every candidate. Its share of ground over 45 degrees is 3.8%; the candidates run 0.1% to 1.9%. Under the card's rule (pass = inside the spread of the other windows), a simulation that perfectly matches A would fail that statistic. Options are for you: widen the band to include A, or accept A as a steep end-member.
- Ridge spacing is weak: it only ever comes out as 1,789 m or 2,000 m (the top of the search range) because a 4 km square gives only a few distinct wavelengths. It cannot tell windows apart.
- So what for the Patch: B and the band decide whether a simulated Patch counts as "Grampians-like". The numbers here are the targets the check step scores against.

## Candidate table

Every window is 4 x 4 km, 400 x 400 cells of 10 m. Slope is Horn 3x3 on 398 x 398 cells. Centres are latitude / longitude (EPSG:4326, GDA94 ~ WGS84 at this precision, `unverified`).

| Window | Centre (lat, lon) | Relief p95 minus p5 (m) | Median slope (% / degrees) | Over 45 degrees (% of cells) | Ridge spacing (m) | Drainage density (km per km²) |
|---|---|---|---|---|---|---|
| A (Mount William) | -37.30000, 142.58000 | 480.4 | 41.0 / 22.3 | 3.78 | 1,788.9 | 1.93 |
| C2 | -37.15116, 142.42330 | 346.2 | 13.0 / 7.4 | 0.11 | 1,788.9 | 1.60 |
| C3 | -37.33325, 142.50744 | 381.6 | 18.2 / 10.3 | 1.08 | 2,000.0 | 2.20 |
| C4 | -37.39934, 142.23408 | 329.3 | 23.7 / 13.3 | 0.60 | 1,788.9 | 1.79 |
| C5 (window B) | -37.26118, 142.50980 | 545.7 | 36.3 / 19.9 | 1.90 | 2,000.0 | 1.80 |
| C6 | -37.36331, 142.23539 | 501.6 | 35.3 / 19.4 | 2.02 | 1,788.9 | 1.68 |

Bounds (EPSG:3111 metres) and every other statistic are in `Tools/data/windows_candidates.json`.

**Pass band (author, 2026-11-18: A and C2 to C6):** over 45 degrees 0.11 to 3.78%; ridge spacing 1,789 to 2,000 m; drainage density 1.60 to 2.20 km/km².

## How the candidates were chosen

1. Tiles: the clip's top-left corner is the origin; 4 km steps, so tiles do not overlap each other.
2. Excluded: tiles with any no-data cell, and tiles overlapping A.
3. Floor: relief (p95 minus p5) at least 240.2 m, which is half of A's 480.4 m. This keeps out the flat farmland that fills much of the clip. The half is my choice, not a source value.
4. Pick: sort eligible tiles by median slope, take ranks 0, 25, 50, 75, 100% (rounded to a whole tile). Ties are broken by tile position, so the pick repeats.
5. Ridge-country floor (author's call, 2026-11-18, "we want to build dramatic landscapes"): picks with median slope below 10% are dropped. That removed C1 (4.1%, median height 220 m, low apron). Its place is taken by the steepest eligible tile not already picked, named C6. C2 to C5 are unchanged, so B stays C5. The 10% figure is my example, accepted by the author, not a source value.

## Files written (all by `Tools/dem_stats.py`)

| File | Contents | Who may read it |
|---|---|---|
| `Tools/data/tuning.json` | Window C3 only (was A until 2026-11-18): height percentiles and relief, slope median and percentiles, hypsometry (15 bins of 50 m) | Tuning code |
| `Tools/data/check.json` | Ridge spacing, drainage density, share over 45 degrees for A, C2, C4, C5, C6 (C3 is the tuning window and is left out). No ridge bearing | Scoring script only |
| `Tools/data/windows_candidates.json` | Every statistic for C1 to C5, plus the selection rule | You, and this doc |
| `Tools/data/window_a_stats.json` | Window A, every statistic (unchanged) | Reference. Tuning code must read `tuning.json` instead |
| `Tools/data/window_c3_stats.json` | Window C3, every statistic (the tuning window) | Reference, `compare.py` target |

`tuning.json` has no check statistic in it, so tuning code that reads only that file cannot see the check set. The `share_over_45_deg_percent` key is absent from its slope block (checked).

## Grampians check

Test: intersect each 4 x 4 km window with the `bioregion` field of `Tools/data/evc_grampians_clip.gpkg` (Victorian EVC map, 31,659 polygons, EPSG:3111) and sum the area by bioregion.

| Window | Share inside "Greater Grampians" bioregion |
|---|---|
| A, C1, C2, C3, C4, C5 | 100.0% each (C6 not checked; run after the swap, see below) (no other bioregion touches any of them) |

Other bioregions exist elsewhere in the clip (Dundas Tablelands, Wimmera, Victorian Volcanic Plain, Goldfields, Central Victorian Uplands), so the test can fail; it did not.

Limits: the bioregion is a regional label, not the park boundary or the sandstone ridges. C1 (now dropped) had a median height of 220 m, which is low ground (the apron the topography doc puts at 165 to 634 m), so it may be foothills or farmland rather than ridge; I did not check land cover. The gpkg's source licence and the bioregion boundary's accuracy are `unverified`.

## Not verified

- Grampians membership: checked against the bioregion label only (see below). Bioregion is wider than the sandstone range, so "inside" does not mean "on the ridges".
- Ridge spacing: window of 4 km, search range 100 to 2,000 m, so only a few distinct wavelengths exist (2,000 m and 1,789 m here). Treat it as a placeholder statistic.
- Drainage density uses the 0.1 km² placeholder cut-off (carried over from A).
- Same numbers on another machine or library version.
- Licence: Vicmap Elevation 10 m, State of Victoria, CC BY 4.0. Attribution wording `unverified`.
