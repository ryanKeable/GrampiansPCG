# Window A terrain statistics (Vicmap 10 m)

## Summary

- We cut a 4 x 4 km square out of the real Grampians height map, centred on Mount William, and measured it. Window A is the square we chose in M02.
- The ground runs from 498 m to 1,164 m, so it is 666 m from lowest to highest. The typical point sits at 773 m.
- The typical slope is 41% (22 degrees, about 1 m up for every 2.5 m along). That matches M02's 41%.
- 3.8% of the ground is steeper than 45 degrees (cliffs). M02 said 4.0%. The gap is explained below; it is not forced to match.
- There is no flat valley floor: the square is mostly mid-slope ground, with a thin high summit and a thin low skirt (chart, left).
- Streams run about 1.9 km for every km² of ground. Ridges repeat roughly every 1.8 km, running across a 63 degree bearing (ENE).
- Ridge spacing and stream density depend on choices I made as starting values; they are `unverified` and you can change them in the calibration-method grill.
- So what for the Patch: these are the numbers the simulated terrain has to land near. Which ones the simulation is tuned on, and which are held back to check it, is decided in `calibration-method`, not here.

![Hypsometry and slope](../Visuals/window-a-hypsometry-slope.svg)

Left: height on the up axis, the share of the square at or above that height along the bottom. Right: how many cells have each slope, with the 45 degree line in red. I rendered it and checked the labels do not overlap; whether it looks right is your call.

## What each statistic means

Cell size is 10 m for every statistic. The window is 400 x 400 cells. Slope uses 398 x 398 (the outer ring has no neighbours).

| Statistic | Meaning (one clause) | Unit | Value |
|---|---|---|---|
| Height min / max / mean | Lowest, highest and average cell height | m | 497.7 / 1,163.9 / 783.1 |
| Height percentiles p5, p25, p50, p75, p95 | Height below which that share of cells lies | m | 566.2, 670.6, 772.6, 884.1, 1,046.6 |
| Relief (max minus min) | Total height difference in the square | m | 666.2 |
| Relief (p95 minus p5) | Same, ignoring the top and bottom 5% of cells | m | 480.4 |
| Hypsometry | Share of the area in each 50 m height band (full table in the JSON) | share of area | JSON |
| Hypsometric integral | (mean minus min) / (max minus min); high means mostly high ground | 0 to 1 | 0.428 |
| Slope, median | Typical steepness by the Horn 3x3 method (the same as QGIS); rise over run | % and degrees | 41.0% / 22.3 degrees |
| Share over 45 degrees | Share of cells steeper than 45 degrees (a 100% slope) | % of cells | 3.8 |
| Slope percentiles | Slope below which 10/50/90/99% of cells lie | degrees | 8.7, 22.3, 38.6, 52.6 |
| Ridge spacing | Peak wavelength of the height pattern (plane removed, 2D Fourier transform, searched between 100 m and 2,000 m) | m | 1,789 |
| Across-ridge bearing | Direction the ridges repeat along, from north clockwise | degrees (0 to 180) | 63.4 |
| Drainage density | Km of stream per km² of ground; a cell is stream if 0.1 km² or more drains through it (Landlab D8 flow routing, pits filled) | km/km² | 1.93 |

## Compared with M02

| | M02 (script not saved) | This script |
|---|---|---|
| Median slope | 41% | 41.0% (41.0 to 41.3 by method or one-cell shift) |
| Share over 45 degrees | 4.0% | 3.8% (3.7 to 4.0 across Horn or plain gradient and a one-cell shift of the window) |

The 4.0% is inside the range I get by changing slope method or moving the window one cell. Most likely cause is a slightly different window or method in M02. That is a guess: M02's method and exact window were never saved, so I cannot confirm it.

## Re-running

`Tools/.venv/Scripts/python.exe Tools/dem_stats.py` writes `Tools/data/window_a_stats.json` and the chart. Two runs gave byte-identical files (checked). The JSON is tracked in git (`.gitignore` exception); the DEM stays out.

## Licence

Vicmap Elevation 10 m DEM, State of Victoria, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The same line is in the JSON. The exact wording the licence asks for is `unverified`. Only numbers and a chart are kept, not the DEM.

## Not verified

- **Window bounds were derived, not copied.** Only M02's centre point (37.300 S, 142.580 E) and "4 x 4 km" were on file. Window is x 2,283,490 to 2,287,490, y 2,461,990 to 2,465,990 (EPSG:3111). M02's exact window is unknown.
- Ridge spacing (1,789 m) is close to the top of the 2,000 m search range and a 4 km square holds only about two repeats, so treat it as rough. It is a peak of one method, not a measured ridge-to-ridge distance.
- Drainage density (1.93) is higher than the roughly 1.1 km/km² the topography doc cites for the wider range (`unverified` either way). The 0.1 km² cut-off is a placeholder.
- The slope method was chosen to match QGIS, but I did not run QGIS to compare numbers.
- Same numbers on another machine or library version are not verified.
