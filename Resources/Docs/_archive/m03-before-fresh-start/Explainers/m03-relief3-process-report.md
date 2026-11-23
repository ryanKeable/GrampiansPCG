# M03 procgen relief, part 3: one bending ridge, edge inflow, and what erosion did

Written 2026-11-20. Handoff: `Resources/Docs/Handoff/m03-procgen-relief-3.md`. Cards: `--generator`, `--erosion` (both back to `ready-to-test`).

## Summary

- **What I built.** The generator now makes **one** ridge (option A, which you chose). It follows the one hard rock layer in `Tools/forces` along a bending line: bearing 15 deg at the north edge, 5 deg at the south edge. The rock bends with the ridge, and it now **plunges south** with the falling crest (your call today), so the crest stays on the hard edge. Erosion now gets **water from outside**: 10.3 km2 enters at the north edge and 13 km2 at the east edge, using C3's ring numbers.
- **What happened.** The base looks right in its steps (pictures 1 to 5). **Erosion barely changes it.** Inside the Patch the ground drops by about 1 m at the median and 37 m at most, almost all of it on the soft scarp face and in gullies. No flat valley floor forms: flat-floor share is 0.07 before and 0.09 after, against C3's 0.12 to 0.28.
- **Schema.** Rows passing out of 45 (before → after erosion): Seed 42 22 → 26, Seed 1337 20 → 24, Seed 2026 19 → 26. Direction rows out of 12: 6, 5 and 6 after erosion. The rejected two-ridge base passed 2.
- **The inflow:** the north water runs down the strike valley through the Patch as planned. **The east water mostly misses the Patch.** Because the floor falls south, the east edge's lowest cells sit in the southern margin, so that water leaves through the south edge almost at once.
- **So what for the Patch:** the ridge shape and rock now agree along the ridge, so that part is ready. The flat floor still needs much more erosion, and nothing in the dials yet says how much. That is a decision for you (see "Your call" at the end).

## How the process fits together

```mermaid
flowchart TB
  subgraph base [Base: generator.py]
    direction LR
    R[Rock: one hard layer] -->|"bent and plunged"| B1[1 ramp]
    B1 -->|"sweep along bend"| B2[2 bend]
    B2 -->|"crest falls south"| B3[3 fall]
    B3 -->|"smooth"| B4[4 rounded]
    B4 -->|"noise and warp"| B5[5 detail]
  end
  subgraph erosion [Erosion: erosion.py]
    direction LR
    E1[6-9 valleys and slumps] -->|"then once"| E2[10 gullies]
  end
  base -->|"height grid"| erosion
```

| # | Step | What it does | Source |
|---|---|---|---|
| R | Rock | `Tools/forces` slice with no thrust: one hard-to-soft edge at 1760 m east. Swept along the crest line, and lowered south at the crest-fall rate (the "fold plunge" of approved geometry Q3) | Cameron 2013 via the deformation research; plunge: Wartook Syncline "gentle south plunge" [T] |
| 1 | Ramp | Straight ridge, level crest: gentle dip slope west, steeper scarp east, gentle rise to the east upland | sketch A dials, placeholders |
| 2 | Bend | Crest line turns from 5 deg (south edge) to 15 deg (north edge), plus the Seed's wander | C3 ring, rough |
| 3 | Fall | Crest falls 120 m/km south, plus the Seed's height wobble | C3, rough |
| 4 | Rounded | Smoothing so the crest isn't a knife edge | placeholder |
| 5 | Detail | Ridged noise bent by a warp (saddles, knobs, spurs) | after FastNoiseLite (MIT) |
| 6-9 | Valleys and slumps | 8 rounds: water cuts by area and slope (soft rock 4 times faster), then steep ground slumps. Inflow added at the edge cells | Whipple and Tucker 1999, Freeman 1991, Braun and Willett 2013 (`unverified`, not opened) |
| 10 | Gullies | Short rain-and-runoff pass; inflow cells get the rain of their outside catchment | Mei 2007 via Jako and Toth 2011 |

## The pictures, in order

All are Seed 42 unless stated. Hillshade sun from the north-west, 4 x 4 km, north up. Each row also shows five stacked east-west sections and four north-south sections, with C3 at the top for comparison. The numbers in brackets are schema rows passing out of 45.

### 1. Base steps 1 to 5 (before erosion)

One ridge; you can see it bend, then fall south, then pick up detail. Rows: C3, then 1 ramp, 2 bend and wander, 3 crest fall and wobble, 4 rounded, 5 detail and warp.

![Base steps 1 to 5, Seed 42](../Visuals/m03-relief3-1-base-steps.jpg)

### 2. Erosion steps 6 to 10

Rows: C3, then 6 to 8 at 25, 50 and 75 % of the valley-and-slump rounds, 9 at 100 % of them, 10 after the gully pass. There is little visible change: some gullies on the scarp face, and no floor.

![Erosion steps 6 to 10, Seed 42](../Visuals/m03-relief3-2-erosion-steps.jpg)

### 3. Where erosion cut, and where the water went

This covers 6 x 6 km including the margin; the dashed box is the Patch. Left: how far the ground dropped, darkest on the soft scarp face and in the north where the ridge is highest. Right: drainage area, with the inflow cells marked. The north inflow runs south down the valley at about 3,000 to 3,400 m east. The east inflow enters at the south-east corner and leaves at once.

![Lowering and drainage area, Seed 42](../Visuals/m03-relief3-3-lowering.jpg)

### 4. Rock under the ground, east-west through the middle, before and after erosion

The two are nearly the same. The hard Mount Difficult cap covers the west slope and thins to nothing at the crest, so the whole scarp is soft Silverband.

![Rock section before erosion](../Visuals/m03-relief3-4a-section-before.jpg)

![Rock section after erosion](../Visuals/m03-relief3-4b-section-after.jpg)

### 5. Final fields: three Seeds beside C3

Every Seed has the same large shape (the rock sets the ridge); only the detail differs.

![Finals, Seeds 42, 1337, 2026 beside C3](../Visuals/m03-relief3-5-finals.jpg)

What I checked in the renders: the labels no longer overlap (fixed once), the colour-bar numbers are readable (fixed once), and the content matches the numbers above. Whether it looks right is your call.

Simplified or invented: the bend, fall and east-upland numbers are rough or placeholders. The 6 km grid edge acts as a fixed outlet. Erosion time is a compressed clock (10,000 model years), not geology.

## Structural faults I see (before any verifying)

1. **Erosion is too weak to make the floor.** Median lowering in the Patch is 1.2 m (top 1 %: 22.5 m). C3's floor needs hundreds of metres removed. The erosion strength (K and the 10,000-year clock) is an **unsourced placeholder**, so I did not raise it (no fudge dials).
2. **The scarp is all soft rock.** The existing rule puts the crest exactly where hard gives way to soft, so the cap thins to zero at the crest and no cliff band can stand. This predates this round, but it now shows clearly.
3. **The east inflow misses the Patch** (the agreed rule, followed as written: lowest cells of the east edge).
4. **The ridge sits about 500 to 700 m east of C3's**, so the strike valley inside the Patch is narrower (already noted in the base-options doc).
5. **The trunk angle gets worse after erosion on Seed 42** (28 deg passes before, 43 deg fails after). The new trunk is the north inflow running straight down the valley.

## What changed

| File | Change |
|---|---|
| `Tools/relief/generator.py` | One-ridge base (option A): `bend`, `crest_line`, `crest_wobble`, `profile`, and `section` (rock follows the bend, wander, plunge and wobble). `base` and `generate` take a `stages` dict for pictures. `crest_cells` follows the crest line. Removed `strike_deg` and `crest_east_drop_m`. New dials `bend_north_deg` 15 [C3], `bend_south_deg` 5 [C3], `dip_w_m` 1500 [PH], `east_up_m` 150 [PH], `east_up_len_m` 2000 [PH]. Forces `n_thrusts` 0 |
| `Tools/relief/erosion.py` | `inflow` (entry cells and amounts); `drainage_area`, `stream_step` and `gully` take it. New dials `inflow_n_km2` 10.29 [C3], `inflow_e_km2` 13.0 [C3] (ring_numbers.json, D8 on the 10 m DEM), `inflow_n_width_cells` 5 [PH], `inflow_e_low_share` 0.25 [PH]. Frames add "before gullies" |
| `Tools/relief/report.py` (new) | Makes these pictures and the table: `cd Tools; .venv/Scripts/python.exe -m relief.report`, about 1.5 min |
| tests | generator: one ridge, rock follows bend and plunge, stages end at the field. erosion: inflow position and conservation, frames |

Crest cells on hard rock: 69 % (Seed 42), 62 % (1337), 76 % (2026). The first build had the rock bend but not plunge: north 100 %, south 0 %. Adding the plunge and the wobble gave these numbers. What's left is the detail noise moving the crest cell either side of the edge.

## Checks run

- `.venv/Scripts/python.exe -m pytest relief -q` (from `Tools/`): **32 passed, 1 xfailed in 58.91s.** The xfail is crest height min (611 m against C3's 431 to 535): one ridge has no lower eastern crest.
- `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief`: **no output.**
- Report run: erosion 13 to 14 s per Seed; gully max lowering 2.3 to 2.8 m; inflow 23.29 km2 per run; JPEGs 14 to 57 KB.

## Unverified

- That the same Seed gives the same terrain on another machine.
- That the crest-fall rate is the right plunge rate. The plunge as a process is cited; its rate comes from C3's crest fall.
- The papers cited from memory in `erosion.py` (not opened).
- The inflow rule shortcut: C3's numbers are for the 4 km window's edge, but they enter here at the 1 km margin's outer edge, so the margin's own water is counted twice (rough).

## Full schema table (C3 range, then each Seed before and after erosion)

| row | C3 range | 42 before | 42 after | 1337 before | 1337 after | 2026 before | 2026 after |
|---|---|---|---|---|---|---|---|
| band_40_100_vs_200_1000_log10 | -5.165 to -4.474 | -5 ok | -4.745 ok | -5.144 ok | -4.774 ok | -5.084 ok | -4.736 ok |
| band_50_200_vs_200_1000_log10 | -3.571 to -3.044 | -3.71 FAIL | -3.509 ok | -3.759 FAIL | -3.552 ok | -3.704 FAIL | -3.495 ok |
| crest_notches_per_km | 0.7937 to 1.19 | 0 FAIL | 0 FAIL | 0.5618 FAIL | 0.3817 FAIL | 0 FAIL | 0.4762 FAIL |
| crest_knobs_per_km | 1.429 to 2.609 | 0 FAIL | 0 FAIL | 0.5618 FAIL | 0.4854 FAIL | 0.5102 FAIL | 0.4762 FAIL |
| crest_notch_depth_m | 18.39 to 46.98 | nan FAIL | nan FAIL | 15.13 FAIL | 15.7 FAIL | nan FAIL | 22.63 ok |
| channel_straight_share | 0.573 to 0.6282 | 0.65 FAIL | 0.5952 ok | 0.5957 ok | 0.5948 ok | 0.6649 FAIL | 0.5871 ok |
| channel_junctions_per_km | 2.795 to 3.216 | 3.188 ok | 3.125 ok | 3.216 FAIL | 3.242 FAIL | 3.171 ok | 3.243 FAIL |
| channel_order2plus_share | 0.3776 to 0.4565 | 0.3529 FAIL | 0.4019 ok | 0.3629 FAIL | 0.402 ok | 0.3664 FAIL | 0.4244 ok |
| steep_share_percent | 7.191 to 16.04 | 4.479 FAIL | 6.108 FAIL | 5.793 FAIL | 7.579 ok | 5.857 FAIL | 7.784 ok |
| lowland_slope_p90_deg | 9.257 to 13.9 | 15.22 FAIL | 17.82 FAIL | 13.92 FAIL | 17.39 FAIL | 14.56 FAIL | 18.1 FAIL |
| geomorphon_distance_r10 | 0 to 0.0708 | 0.1166 FAIL | 0.162 FAIL | 0.101 FAIL | 0.1509 FAIL | 0.122 FAIL | 0.1605 FAIL |
| geomorphon_distance_r15 | 0 to 0.0874 | 0.09311 FAIL | 0.137 FAIL | 0.08537 ok | 0.1375 FAIL | 0.09586 FAIL | 0.1378 FAIL |
| anisotropy_100m | 2.457 to 3.762 | 14.47 FAIL | 11.58 FAIL | 11.09 FAIL | 8.976 FAIL | 15.14 FAIL | 12.07 FAIL |
| anisotropy_500m | 2.757 to 14.47 | 40.99 FAIL | 43.4 FAIL | 16.19 FAIL | 16.95 FAIL | 28.75 FAIL | 27.81 FAIL |
| profile_repeat_2000m | 0.1821 to 0.7899 | 0.5372 ok | 0.5163 ok | 0.4372 ok | 0.4114 ok | 0.4171 ok | 0.3948 ok |
| profile_repeat_3000m | -0.072 to 0.2653 | 0.1758 ok | 0.1524 ok | 0.04082 ok | 0.03271 ok | -0.0007933 ok | -0.03723 ok |
| flat_floor_share | 0.1228 to 0.2769 | 0.06583 FAIL | 0.09469 FAIL | 0.06994 FAIL | 0.06949 FAIL | 0.07971 FAIL | 0.08396 FAIL |
| flat_width_middle_m | 209.4 to 926.1 | 189 FAIL | 288.2 ok | 205.7 FAIL | 212.7 ok | 206.1 FAIL | 249.4 ok |
| flat_width_south_m | 884.9 to 1118 | 231.8 FAIL | 301.2 FAIL | 237.6 FAIL | 228.2 FAIL | 249.8 FAIL | 280.4 FAIL |
| slope_east_deg | 2.563 to 9.142 | 6.268 ok | 7.104 ok | 6.219 ok | 7.242 ok | 6.582 ok | 7.351 ok |
| trunk_angle_deg | 18.76 to 32.74 | 28.39 ok | 42.74 FAIL | 44.95 FAIL | 41.85 FAIL | 40.03 FAIL | 41.72 FAIL |
| tributary_bend_deg | 9.252 to 15.31 | 1.202 FAIL | -1.589 FAIL | -6.772 FAIL | -7.437 FAIL | 0.5399 FAIL | -4.342 FAIL |
| crest_fall_m_per_km | 80.31 to 134.8 | 91.98 ok | 92.1 ok | 120 ok | 119.5 ok | 108.2 ok | 107.5 ok |
| crest_bend_deg | -24.07 to 5.918 | 3.031 ok | 2.557 ok | 6.357 FAIL | 5.921 FAIL | 3.03 ok | 2.439 ok |
| E1 strike_deg | -1.178 to 12.81 | 10.62 ok | 10.95 ok | 12.88 FAIL | 13.34 FAIL | 12.38 ok | 12.69 ok |
| E1 against_dip_median_slope_deg | 11.97 to 13.66 | 23.04 FAIL | 24.14 FAIL | 21.22 FAIL | 22.31 FAIL | 23.42 FAIL | 24.03 FAIL |
| E1 against_dip_area_percent | 30.11 to 41.06 | 27.22 FAIL | 26.21 FAIL | 26.21 FAIL | 25.98 FAIL | 27.2 FAIL | 27.58 FAIL |
| E1 with_dip_median_slope_deg | 3.728 to 15.66 | 11.73 ok | 12.6 ok | 10.16 ok | 11.14 ok | 11.5 ok | 12.46 ok |
| E1 with_dip_area_percent | 36.57 to 49.27 | 49.44 FAIL | 48.36 ok | 48.52 ok | 46.77 ok | 49.35 FAIL | 48.03 ok |
| E1 asymmetry | 0.7941 to 3.211 | 1.963 ok | 1.915 ok | 1.898 ok | 1.916 ok | 2.036 ok | 1.929 ok |
| E1 crest_height_min_m | 431.4 to 535.1 | 611.4 FAIL | 610.5 FAIL | 609.4 FAIL | 547.4 FAIL | 617.8 FAIL | 617.2 FAIL |
| E1 crest_height_median_m | 598.6 to 691.1 | 679.2 ok | 675.7 ok | 687.5 ok | 684.6 ok | 713.7 FAIL | 712.5 FAIL |
| E1 crest_height_max_m | 747.3 to 912.5 | 813.3 ok | 811.3 ok | 819.6 ok | 818.9 ok | 779 ok | 777.5 ok |
| E2 band_spacing_m | 1897 to 2000 | 1973 ok | 1973 ok | 1973 ok | 1973 ok | 1973 ok | 1973 ok |
| E2 local_relief_m | 263.5 to 417.9 | 298.7 ok | 293.9 ok | 306.1 ok | 302.9 ok | 305.2 ok | 300.9 ok |
| E2 valley_floor_slope_deg | 2.807 to 8.012 | 7.018 ok | 7.679 ok | 7.08 ok | 8.087 FAIL | 7.236 ok | 8.134 FAIL |
| E2 hypsometric_integral | 0.1987 to 0.2832 | 0.2594 ok | 0.2605 ok | 0.249 ok | 0.2506 ok | 0.2616 ok | 0.2728 ok |
| E3 hogback_share_percent | 0.205 to 1.488 | 0 FAIL | 0 FAIL | 0 FAIL | 0 FAIL | 0 FAIL | 0 FAIL |
| E3 block_tilt_contrast_deg | 4.518 to 12.41 | 5.052 ok | 4.553 ok | 4.986 ok | 4.547 ok | 6.73 ok | 10.05 ok |
| E3 crest_sharpness_m | 98 to 134 | 147.5 FAIL | 135 FAIL | 132.5 ok | 130 ok | 145 FAIL | 125 ok |
| E8 drainage_density_km_per_km2 | 1.851 to 2.354 | 1.704 FAIL | 1.814 FAIL | 1.795 FAIL | 1.864 ok | 1.693 FAIL | 1.735 FAIL |
| E8 stream_bearing_vs_strike_deg | 47.8 to 88.81 | 63.08 ok | 75.74 ok | 52.7 ok | 70.78 ok | 33.25 FAIL | 65.95 ok |
| E8 headwater_above_median_share | 0.2222 to 0.3571 | 0.2963 ok | 0.3333 ok | 0.2069 FAIL | 0.25 ok | 0.2593 ok | 0.2903 ok |
| E9 top_slope_deg | none | nan ok | nan ok | 5.958 FAIL | 6.077 FAIL | nan ok | nan ok |
| E9 high_ground_share_percent | 0 to 0 | 0 ok | 0 ok | 0 ok | 0 ok | 0 ok | 0 ok |
| rows passing | | 22 of 45 | 26 of 45 | 20 of 45 | 24 of 45 | 19 of 45 | 26 of 45 |


## Your call

1. **How much erosion?** The floor needs far more lowering, and the erosion strength has no source. One option is to tie the total lowering to a cited amount, such as the late-uplift research's roughly 100 to 300 m (`unverified`).
2. **East inflow placement:** keep the entry inside the Patch's stretch of the east edge (for example its lowest cells between 0 and 4 km north)?
3. **Cap rock at the crest:** move the crest a little west of the hard edge, so the scarp top cuts through the hard cap and a cliff band can form?
