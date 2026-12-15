# C3 feature schema: the rows, in plain words

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

These rows are diagnostics for the AI. The check the author judges is the form-by-form side-by-side in `c3-features.md`, section "Forms" (autopsy wave 3, 2026-11-21).

Ranges are in `ranges.json` (rebuilt from C3 with `python -m relief.schema build`, run from `Tools/`). A field is scored as the **median over five 3 x 3 km sub-windows**, like the existing checker. C3's range for a row is the **lowest to highest of its own five sub-windows**. Method settings are rough placeholders, not tuned to any result.

| Group | Row | What it measures | Why the old checker missed it |
|---|---|---|---|
| Overall shape mix | `geomorphon_distance_r10`, `_r15` | Label every cell as peak, ridge, spur, slope, hollow, valley and so on by looking 10 (or 15) cells out in 8 directions, then measure how far the field's mix of labels is from C3's (0 same, 1 completely different). Idea: Jasiewicz and Stepinski 2013; own code, not GRASS. | Iteration 10 had too many ridges and spurs and too few plain slopes. |
| Detail by feature size | `band_40_100_vs_200_1000_log10`, `band_50_200_vs_200_1000_log10` | How much small-scale bumpiness there is compared with big-scale shape. 20-50 m can't be seen on 20 m cells, so the finest band is 40-100 m. | Iteration 10 is slightly too smooth at small sizes. A smooth field is thousands of times too smooth. |
| Crest notches and knobs (E5) | `crest_notches_per_km`, `crest_knobs_per_km`, `crest_notch_depth_m` | Dips and bumps of at least 10 m along the ridge crest line. | Iteration 10's crests are nearly straight. |
| Branching or comb | `channel_straight_share`, `channel_junctions_per_km`, `channel_order2plus_share` | Do channels wander and join (branching) or run straight and parallel (comb)? | Straightness is the clear one. The other two are weak (see Build notes). |
| Cliff band | `steep_share_percent` | Share of cells at 30 degrees or steeper. | Iteration 10 is steeper than C3. |
| Lowland cut | `lowland_slope_p90_deg` | Steepness of the steepest tenth of the low ground. | Iteration 10's low ground is too steep and too cut. |
| Direction (added 2026-11-19) | `anisotropy_100m`, `_500m` | How much more the height changes across the ridge line than along it, 100 m (or 500 m) apart. 1 = no direction; very large = the same ridge copied north to south. | The generator's two straight ridges score 21 and 42; C3 scores 3 and 8. |
| Direction | `profile_repeat_2000m`, `_3000m` | Do east-west sections 2 km (or 3 km) apart look the same? 1 = copies, 0 = unrelated. The 3 km row uses the whole 4 km window. | Iteration 10 repeats at 0.91 and 0.81; C3 is 0.48 and 0.12. |
| Valley floor | `flat_floor_share`, `flat_width_middle_m`, `flat_width_south_m` | How much ground is flatter than 3 degrees, and how wide that flat ground is in the middle and south thirds. | C3's floor is a quarter of the window and widens south; the generator's is 2%. |
| Zones west to east | `slope_east_deg` | Median slope of the east third, which is the flat floor in C3. | The generator's east third is a ridge face (17 deg); C3's is 4 deg. |
| Drainage at the floor | `trunk_angle_deg`, `tributary_bend_deg` | Does the biggest river run along the ridge line (C3: 25 deg off it), and do side channels bend toward it as they near the trunk? | The generator's and iteration 10's trunks cut across at 53-56 deg; iteration 10's side channels bend the wrong way. |
| Crest along strike | `crest_fall_m_per_km`, `crest_bend_deg` | The main crest, traced north and south from its highest point: how fast it falls to the south, and how much it bends. | Weak rows: iteration 10 fails, the generator passes. |
| Zones (added 2026-11-20) | `face_zone_slope_deg` | Average steepness of the face from the crest down to where the ground flattens, measured band by band. | C3 14.5842 to 16.6877 deg; iteration 10 and the generator are steeper or flatter than that. |
| Zones | `cliff_drop_ns_ratio` | How much more height is lost on cliff-steep ground (over 30 deg) in the north than the south. | C3 2.609 to 4.2646; both rejected fields miss it. |
| Zones | `floor_widening_m` | How much wider the flat floor is in the south third than the north third. | C3 107.9184 to 881.298 m; iteration 10 is about 0 and the generator about 34. |
| Zones | `trunk_sinuosity` | How windy the main river is: its length over the straight distance. | C3 1.3881 to 1.4429; the rejected fields run nearly straight (about 1.04 to 1.08). |
| Zones | `east_relief_m` | Height spread (p90 minus p10) across the east third. | C3 55.0803 to 137.4625 m; the generator is far bumpier (about 219 m). |
| Existing checker (21 numbers) | `E1` to `E9` rows | Reused unchanged from `c3-ranges.schema.json`. | - |

**Plateau:** C3 has no broad high ground (the existing E9 rows say "none"), so the plateau row passes only when a field has none. A field with a plateau fails it.

**Geomorphon range** is leave-one-out: each C3 sub-window is scored against the C3 cells outside it. **Round 2 comb check:** it fails the notch, knob, straight-share, order-2 and geomorphon rows and passes the detail-band rows, so detail alone does not catch it.

**Directional rows:** kept only if C3 passes and the two-ridge generator (Seed 42, frozen copy) or iteration 10 fails. Four were measured and dropped: `anisotropy_1000m`, `flat_width_north_m`, `slope_west_deg`, `slope_middle_deg` (reasons in `c3-features.md`).

**Dropped (zone rows, 2026-11-20):** `face_zone_width_ns_ratio` (face width north over south; generator Seed 42 scores 1.0 and iteration 10 0.99, both inside C3's wide range) and `west_ledges_per_km` (ledges per km on the west third; iteration 10 scores 2 and the generator 5, both inside C3's 2 to 6).

**Dropped:** `lowland_local_relief_m` (relief in 300 m windows over low ground). C3's own range is wide because one sub-window holds the cliff, and both iteration 10 and a smooth field pass it.
