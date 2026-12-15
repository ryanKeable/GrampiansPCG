---
id: "m03-terrain-modelling-2026-11-11--calibration-windows"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "a0W"
---
# Calibration windows

> Archived 2026-12-11 (clean-harness ticket 20, author: "archive"): superseded by 02-objective (retro 04); its status is left as it was. History, not instructions.

Blocked by: [calibration-method](m03-terrain-modelling-2026-11-11--calibration-method.md), [dem-stats](m03-terrain-modelling-2026-11-11--dem-stats.md)

Measure candidate 4 x 4 km windows and split the statistics into `tuning.json` and `check.json`. The author picks window B from the table.

## Test & pass requirements

1. **Window A unchanged.** Check: re-run `Tools/dem_stats.py`; `window_a_stats.json` is byte-identical to before. Expected: identical.
2. **Deterministic.** Check: two runs; all four JSON files identical. Expected: identical.
3. **Rule-based candidates.** Check: the doc states the rule and the 5 windows follow it. Expected: present.
4. **Split enforced.** Check: `tuning.json` holds no ridge, drainage or share-over-45 key; `check.json` holds no ridge bearing. Expected: true.
5. **Author picks B.** Check: the author names B from the table. Expected: C5, recorded below.

## Build notes

Doc: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--calibration-windows.md`. `dem_stats.py` now has `measure()` (used for A and the candidates alike), `tuning_stats()`, `check_stats()`. Eligible tiles: 53; floor 240.2 m relief (half of A's, my choice).

Finding for the author: A's share over 45 degrees (3.78%) is above every candidate (0.11 to 1.90%), so the card's pass rule would fail a perfect match to A on that statistic. Ridge spacing only takes two values (1,789 m, 2,000 m) so it cannot discriminate. Both need the author's call.

### Author decisions (2026-11-18)

| Question | Answer |
|---|---|
| A is the steep end of the Grampians | Yes (author's call) |
| Pass band per check statistic | Min to max across A and C1 to C5 (six real windows) |
| Window B | C5 |
| Ridge spacing | First chose "drop from scoring", then, when shown that this conflicts with 2 of 3, chose **keep scored**. Known limit: it takes only 1,789 m or 2,000 m, so it is nearly uninformative |
| Pass rule | Stays 2 of 3 check statistics in band, as approved in Plan.md |

Follow-up (same day): author asked for ridge country, not low ground. Dropped C1 (median slope 4.1% < 10% floor), added C6 (steepest unused eligible tile, 35.3% median slope, 100% Greater Grampians bioregion). Band is now A + C2 to C6. B stays C5.

Applied 2026-11-18: Plan.md and `calibration-method` updated with the window choices.

### Author decision (2026-11-18, later): tuning window is C3, not A

"C3 includes a valley floor as well as cliffs - a larger range of heights and potentially biomes." `dem_stats.py` has `TUNING_WINDOW = "C3"`: `tuning.json` is C3's tuning numbers, new `window_c3_stats.json` holds every C3 statistic, and `check.json` holds A, C2, C4, C5, C6 (C3 leaves the band, A joins). Checked: re-run leaves `window_a_stats.json` and `windows_candidates.json` byte-identical; `tuning.json` window name is C3; `check.json` windows are A, C2, C4, C5, C6. Not done: Req 1/2 text above still describes the old arrangement.

## Checks run

- Req 1: before/after text of `window_a_stats.json` compared in the same script: identical.
- Req 2: two consecutive runs, all four JSON files compared: identical.
- Req 3: see doc "How the candidates were chosen".
- Req 4: by construction in `tuning_stats()` / `check_stats()`; I read the output of `check.json`. I did not separately grep `tuning.json`.
- Req 5: B = C5, recorded in Author decisions.

Grampians check done: all six windows are 100% inside the Greater Grampians bioregion (EVC gpkg); see doc. Limit: bioregion is wider than the range; C1 is low ground (median 220 m). Not verified: same numbers on another machine.
