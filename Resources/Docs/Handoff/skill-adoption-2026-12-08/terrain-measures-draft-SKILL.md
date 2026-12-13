---
name: terrain-measures
description: Use when measuring or comparing Patch heightfields in Python (a Seed export, the C2-C6 real windows, a failed heightmap): slope, aspect, curvature, flow and drainage, geomorphons, power spectrum, variogram, crest and skeleton. Points to the helpers already in Tools/; do not rewrite them.
---

# Terrain measures

The code in `Tools/` is the source of truth. This skill says which helper to call, on which grid, and what not to touch.
Python: `Tools/.venv/Scripts/python.exe`. Put `Tools/` on `sys.path`, then:

```python
import sys; sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
from relief import measures, visual_audit as VA, c3_features as cf
from gen import score, common as cm
import dem_stats as ds
```

## 1. Load: always north-up, row 0 = north, column 0 = west

| Field | Call | Gives |
|---|---|---|
| A Seed export (folder with `seed_<n>/heightfield_16bit.png`) | `measures.seed_grid(folder, seed)` | 200 x 200 at 20 m |
| Real windows C2-C6 | `VA.windows20(("C3",))["C3"]` | 200 x 200 at 20 m |
| Real windows at 10 m | `cm.load_windows(("C3",))["C3"]` | 400 x 400 at 10 m |
| Old failed heightmaps | `cm.load_failures()` | as stored; `cm.to20()` them |

Trap: there are two `to20()`. `VA.to20` flips a 4 m south-up Seed export; `cm.to20` does not flip and would zoom a
1001 x 1001 export upside down. Load Seeds only through `measures.seed_grid`.

## 2. Measure: use the helper, state its grid

| Measure | Helper | Grid / notes |
|---|---|---|
| Slope (degrees), for scores | `score.slope_deg(z)` | Horn 3x3; 20 m only (module CELL); drops the edge ring (198 x 198) |
| Slope (%), any cell | `ds.horn_slope_percent(z, cell)` | Horn 3x3; edge ring dropped |
| Slope + aspect, for pictures | `cf.slope_aspect(z, cell)` | `np.gradient`; aspect = downslope direction, 0 = north, 90 = east |
| Hillshade | `cf.hillshade(z, cell, az=315, alt=45)` | for pictures only, never an input to a measure |
| Profile and plan curvature | `cf.curvatures(z, cell, sigma=1.5)` -> `(prof, plan)` | Gaussian blur of `sigma` cells first; report it |
| Flow (fill + D8) | `cf.flow(z, cell)` -> `filled, area_m2, receiver, bearing` | priority-flood fill; NaN cells drain out |
| Flow for scoring | `score.flow(z)` -> `area_m2, steepest_slope` | Landlab D8; 20 m only |
| Drainage density (km/km2) | `ds.drainage_density(z, cell)` | Landlab D8; channel = 0.1 km2 drains through |
| Geomorphons (share of 10 landform classes) | `score.geomorphon_hist(z)`; labels `score.GEO` | L = 15 cells (300 m), flat below 1 deg; 20 m only. `Handoff/m03-independent-review/assess_score.py` has an older L = 20 copy: do not use it |
| Radial power spectrum | `ds.psd_radial(z, cell)` -> `wavelength_m, power` | plane removed, Hann window; square field |
| Detail power by feature size | `ds.texture_bands(z, cell)` | compare as a ratio |
| Ridge spacing | `ds.ridge_spacing(z, cell)` | |
| Variogram by direction | `cf.directional_variogram(z, cell, lags_m, dirs)` -> `dirs, lags, gamma[dir, lag]` | plane removed; average over dirs for one curve |
| Typical feature size | `fit_range_m` below, on the direction-averaged variogram | the only code in this skill |
| All brief texture stats at once | `score.texture(z)` | 20 m only |
| Main crest line | `measures.crest(z20)` | tracks the line; do not use `cf.crest_along_strike` (jumps between ridges) |
| Crest height, lowest ground W/E per third | `measures.skeleton(z20)` | |

No helper fits? Write it in your own script. Never edit the files above: `dem_stats.py`, `gen/`, `landforms/` and
`relief/visual_audit.py` are frozen measure code, and `landforms/tests/test_gate.py` hash-checks the frozen files.

## 3. Rules

- Report the cell size and blur (sigma, in cells or m) with every number. Slope and curvature fall as cells grow or blur rises,
  so a 20 m number against a 10 m one shows a difference that is not there. Compare blurred against blurred.
- Aspect is an angle: average it as vectors (mean of sin and cos), never arithmetically. Flat cells have no aspect.
- Reading a GeoTIFF yourself: check the transform is north-up (`b == d == 0`, `e < 0`), the CRS is in metres, and set
  nodata to NaN before any measure. Most helpers do not mask NaN; `np.gradient` spreads it one cell.
- Resampling heights: block mean or bilinear, and change `cell` to match. Nearest is for class maps only.
- Numbers are diagnostics. The author judges plain hillshade side by side with C3.

## 4. Typical feature size: variogram range

Adapted from k-dense-ai/scientific-agent-skills `geomaster` (MIT). Range = the distance at which height differences stop growing.

```python
import numpy as np
from scipy.optimize import curve_fit

def fit_range_m(lags_m, gamma, model="spherical"):
    """Fit nugget, partial sill and range (m). range_m is None when the fit reaches the largest lag: report '> max lag'."""
    h, g = np.asarray(lags_m, float), np.asarray(gamma, float)
    sph = lambda h, n, s, r: np.where(h < r, n + s * (1.5 * h / r - 0.5 * (h / r) ** 3), n + s)
    expo = lambda h, n, s, r: n + s * (1 - np.exp(-3 * h / r))
    (n, s, r), _ = curve_fit({"spherical": sph, "exponential": expo}[model], h, g,
                             p0=[g.min(), g.max(), h.max() / 2], bounds=([0, 0, 1e-9], [np.inf, np.inf, np.inf]))
    return {"nugget": float(n), "sill": float(s), "range_m": None if r >= h.max() else float(r)}

dirs, lags, G = cf.directional_variogram(z, 20.0, lags_m=(20, 40, 60, 100, 150, 200, 300, 500, 700, 1000))
fit_range_m(lags, G.mean(axis=0))
```
