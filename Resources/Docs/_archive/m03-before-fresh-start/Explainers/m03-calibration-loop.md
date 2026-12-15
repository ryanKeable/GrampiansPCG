# How calibration will run (draft for the grill)

Card `m03-...--calibration-method`. Written 2026-11-18. Everything below is a **proposal**, not decided, except the split marked "settled".

## Summary

- **Calibration** = adjusting the dials (uplift rate, rock hardness K, creep D and so on) until the simulated terrain has the same statistics as the real Grampians window.
- One **run** = one recipe (Seed + dial values) goes through the simulation and produces a heightfield (a grid of heights).
- We then measure that heightfield with the same script that measured the real DEM, so the two lists of numbers can be compared line by line.
- **Tuning set** (settled): height percentiles and relief, slope percentiles, hypsometry (share of area per height band). These are compared at every run and drive the dial changes.
- **Check set** (settled): ridge spacing, drainage density, share over 45 degrees. They are scored on A, C2, C4, C5 (window B) and C6, only after tuning (tuning window is C3 since 2026-11-18), and the tuner never sees them.
- Settled in the grill: the author approves each round, tuning uses one Seed (42), and every batch shows a table and four pictures (real vs simulated height map, histograms, dial sweep, shaded relief).

## The loop

```mermaid
flowchart TD
  R["Recipe: Seed + dials"] -->|"input"| SIM["Simulation run (python-sim)"]
  SIM -->|"heightfield"| MEAS["Measure with the dem_stats method"]
  MEAS -->|"simulated tuning numbers"| CMP["Compare table: simulated vs window C3"]
  TUNE[("tuning.json: real window C3 tuning numbers")] -->|"target"| CMP
  CMP -->|"gap per statistic"| CHG{"Who changes the dials?"}
  CHG -->|"new dial values"| R
  CMP -->|"gaps small enough: stop, save the tuned recipe"| DONE["Tuned recipe"]
  DONE -->|"one scoring run"| SCORE["Score check set on A and B"]
  CHK[("check.json: real A and B check numbers, never opened by the tuner")] -->|"target and band"| SCORE
  SCORE -->|"pass or fail per statistic"| REP["Report"]
```

Simplified: the Seed is fixed (42) while tuning; whether other Seeds are also scored is not decided. The "who changes the dials" box is the open choice.

## What you could see after every run (proposal)

| Output | What it shows |
|---|---|
| Comparison table | One row per tuning statistic: real value, simulated value, gap, and which dials most plausibly move it |
| Picture: real window C3 vs simulated heightfield, same scale and colours | Whether the shapes are similar by eye (your call, not mine) |
| Picture: height and slope histograms overlaid | The same curves as the dem-stats chart, real vs simulated |
| Dial log | Every run's dial values, so any result can be reproduced |

Invented here: the exact layout. Check-set numbers are not shown during tuning.
