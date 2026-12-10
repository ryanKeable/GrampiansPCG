# check_field + distribution terms, 4 Seeds (run 2026-11-23 22:31)

From `python -m relief.generator` (GrampiansRecipe defaults, cell_m 4, 1001 x 1001; check_field on the 201 x 201 view at 20 m).
Full per-row values: `validation.json` beside this file. Not yet checked by the independent reviewer (its run stopped before finishing).

| row | Seed 42 | Seed 101 | Seed 202 | Seed 303 |
|---|---|---|---|---|
| strike_deg | 8.8 ok | 6.8 ok | 18.7 FAIL | 23.4 FAIL |
| asymmetry | 2.2 ok | 1.9 ok | 1.4 ok | 0.9 ok |
| against_dip_median_slope_deg | 13.1 ok | 26.5 FAIL | 11.8 FAIL | 5.0 FAIL |
| with_dip_median_slope_deg | 4.1 ok | 13.2 ok | 8.2 ok | 8.9 ok |
| crest_height_min_m | 603.7 FAIL | 430.5 FAIL | 534.0 ok | 397.0 FAIL |
| crest_height_median_m | 688.5 ok | 584.1 FAIL | 712.1 FAIL | 593.0 FAIL |
| crest_height_max_m | 792.4 ok | 806.4 ok | 844.8 ok | 799.7 ok |
| check_field rows passing (all 21) | 10/21 | 9/21 | 10/21 | 8/21 |
| tex.hypsometry (vs C3 / real spread) | 1.77 | 1.78 | 1.77 | 1.77 |
| tex.slope_hist | 0.87 | 1.02 | 0.93 | 0.93 |
| tex.psd | 1.30 | 2.62 | 1.79 | 1.80 |
| score total (lower = closer to C3) | 2.66 | 2.51 | 2.80 | 2.09 |

Distribution terms: 1.0 = as far from C3 as a typical real window (C2-C6).
Open: hypsometry reads 1.77 for every Seed even when floor share changes (0.44 to 0.37), so it may not be measuring what it should — unverified.
