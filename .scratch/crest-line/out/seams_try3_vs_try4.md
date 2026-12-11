# Seam scores and counts: try 3 against try 4

Score = how strongly the shading changes in step across that side of the slope, per row (`seams.py`). A row is marked when it is in the side's top 1.5 % and over 2.5x the side's median, so some rows are always marked; the score is what to compare.

| Seed | Side | Strongest row, try 3 | Strongest row, try 4 | Median, try 3 / try 4 |
|---|---|---|---|---|
| 42 | west | y 2950: 0.0062 | y 2950: 0.0033 | 0.0005 / 0.0005 |
| 42 | east | y 2950: 0.0027 | y 1710: 0.0021 | 0.0008 / 0.0006 |
| 101 | west | y 3390: 0.0104 | y 2770: 0.0043 | 0.0015 / 0.0016 |
| 101 | east | y 2790: 0.0013 | y 590: 0.0010 | 0.0004 / 0.0002 |
| 202 | west | y 3270: 0.0043 | y 3270: 0.0023 | 0.0006 / 0.0006 |
| 202 | east | y 1890: 0.0029 | y 1890: 0.0029 | 0.0005 / 0.0004 |
| 303 | west | y 3350: 0.0094 | y 3350: 0.0062 | 0.0012 / 0.0012 |
| 303 | east | y 2090: 0.0035 | y 2090: 0.0034 | 0.0005 / 0.0005 |

## Scores at each marked row

| Seed | Side | Row y (m) | Try 3 | Try 4 |
|---|---|---|---|---|
| 42 | west | 2950 | 0.0062 | 0.0033 |
| 42 | east | 2950 | 0.0027 | 0.0009 |
| 42 | east | 1710 | 0.0022 | 0.0021 |
| 101 | west | 3390 | 0.0104 | 0.0042 |
| 101 | west | 2770 | 0.0089 | 0.0043 |
| 101 | east | 2790 | 0.0013 | 0.0003 |
| 101 | east | 590 | 0.0010 | 0.0010 |
| 202 | west | 3270 | 0.0043 | 0.0023 |
| 202 | east | 1890 | 0.0029 | 0.0029 |
| 303 | west | 3350 | 0.0094 | 0.0062 |
| 303 | east | 2090 | 0.0035 | 0.0034 |

## Detector counts (04 step 4c) and placed peaks

| Seed | Peaks / saddles, try 3 | Peaks / saddles, try 4 | Summit try 3 | Summit try 4 | Placed peaks (y, m) |
|---|---|---|---|---|---|
| 42 | 5 / 6 | 5 / 6 | 2910 m, 984 m | 2910 m, 984 m | 179, 1008, 1287, 2073, 2918, 3581, 3819 |
| 101 | 3 / 4 | 3 / 4 | 2750 m, 936 m | 2750 m, 936 m | 810, 1520, 2272, 2758, 3297 |
| 202 | 8 / 4 | 8 / 4 | 3230 m, 889 m | 3230 m, 889 m | 457, 841, 2083, 2515, 3237, 3581, 3893 |
| 303 | 4 / 3 | 4 / 3 | 3310 m, 908 m | 3310 m, 908 m | 488, 1004, 2156, 3322 |
