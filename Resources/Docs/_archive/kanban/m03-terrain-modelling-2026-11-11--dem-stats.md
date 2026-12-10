---
id: "m03-terrain-modelling-2026-11-11--dem-stats"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-17T23:12:04.906Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "a1"
---
# DEM statistics script for window A

> Archived 2026-12-11 (clean-harness ticket 20, author: "archive"): superseded by 02-objective (retro 04); its status is left as it was. History, not instructions.

Blocked by: none

Write and save the script that measures the real terrain the simulation must reproduce. The M02 journal records that the window-A measuring script and output "were not saved"; this closes that gap. This card only measures. Which statistics tune the simulation and which check it is decided in `calibration-method`.

Input: `Tools/data/grampians_clip_dem10m.tif` (Vicmap Elevation 10 m, CC BY 4.0), window A (Mount William ridge, chosen 2026-11-17; bounds in Plan.md or the M02 data-sources doc). Python from `Tools/.venv` (rasterio, numpy).

Candidate statistics (the author trims the list in `calibration-method`): height range and percentiles, slope distribution (share of cells over 45 degrees, median slope; M02 measured 4.0% and 41% for window A), relief, hypsometry (share of the area at each height), ridge spacing, drainage density.

Output: `Tools/dem_stats.py`, `Tools/data/window_a_stats.json`, and `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--dem-stats.md`. Raw DEM files stay out of git.

## Test & pass requirements

1. **Script saved and re-runnable.** Check: run `Tools/.venv/Scripts/python.exe Tools/dem_stats.py` twice. Expected: both runs exit 0 and the JSON files are identical.
2. **Reproduces M02.** Check: slope over 45 degrees and median slope for window A. Expected: about 4.0% and 41%, or the difference is explained (the M02 method was never saved, so a mismatch is reported, not forced).
3. **Each statistic defined.** Check: the doc defines every statistic in one clause and gives its unit and the cell size used. Expected: present.
4. **Licence line.** Check: the doc and JSON carry the CC BY 4.0 attribution for Vicmap. Expected: present.
5. **Summary.** Check: the doc opens with a ~10-line plain summary, with a hypsometry or slope picture that has been rendered and looked at. Expected: present. Look and feel is the author's call.
6. **Not verified list.** Expected: states anything not checked (for example window bounds copied, not re-derived).

## Build notes

Decisions with the author, 2026-11-18: window is a 4 x 4 km square around the M02 centre point; all six statistics; stats JSON tracked in git via a `.gitignore` exception (`Tools/data/*` plus `!Tools/data/window_a_stats.json`); slope by Horn 3x3 like QGIS.

Made: `Tools/dem_stats.py`, `Tools/data/window_a_stats.json`, `Resources/Docs/Visuals/window-a-hypsometry-slope.svg`, `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--dem-stats.md`.

Checks run:
1. Two runs exit 0; `cmp` on JSON and SVG: identical.
2. Median slope 41.0% (M02 41%); over 45 degrees 3.8% (M02 4.0%): within 3.7 to 4.0 across method and one-cell window shift; reported, not forced.
3. Doc defines each statistic with unit and 10 m cell size.
4. CC BY 4.0 line in doc and JSON (wording `unverified`).
5. Doc opens with a summary and chart; I rendered the chart and read it. Look and feel is the author's call.
6. Not-verified list is in the doc (window derived from centre, ridge and stream methods are placeholders).
Git: `git check-ignore` shows the JSON is tracked and the DEM is still ignored.