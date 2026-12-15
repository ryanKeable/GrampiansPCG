# f6_try13 Seed 42 vs C3 (both 200x200 at 20 m, north-up)

| Measure | Seed 42 | C3 |
|---|---|---|
| Slope share 0-5 / 5-10 / 10-15 / 15-20 / 20-30 / 30-45 / 45+ deg (Horn, 198x198) | .292 / .164 / .178 / .118 / .150 / .090 / .009 | .277 / .215 / .149 / .107 / .154 / .091 / .008 |
| Geomorphon FL PK RI SH SP SL HL FS VL PT (L=15, 1 deg) | .029 .007 .030 .017 .130 .599 .120 .037 .030 .002 | .0001 .004 .038 .0005 .142 .613 .125 .015 .062 .001 |
| Drainage density km/km2 (0.1 km2 channel) | 1.907 | 2.154 |
| Variogram range (spherical, direction-mean, lags to 1000 m) | > 1000 m (not fitted); sill 39954 | > 1000 m (not fitted); sill 7138 |
| Mean plan curvature (sigma 1.5 cells = 30 m) | 6.6e-5 | 1.24e-4 |

## 3 biggest differences
Judged by relative difference for scalars and total-variation distance (half the summed absolute share gaps) for histograms. The two kinds are not comparable, so the order is a judgement call.
1. Mean plan curvature: Seed is 47% lower than C3. Near zero and sign-mixed, so weak evidence.
2. Geomorphons: TV 7.1%. Seed has 2.9% flat (C3 0.01%) and 3.7% footslope (C3 1.5%); half the valley share (3.0% vs 6.2%).
3. Drainage density: Seed 11% lower. (Slope histogram is close behind: TV 5.5%, Seed lacks the 5-10 deg bin, 16% vs 21%.)
Not ranked: variogram sill is 5.6x C3's, but sill is not feature size and the fitted range is undefined for both.
