# Plan: close every C3 gap in the relief generator (part 4)

Written 2026-11-20. The author asked for every gap in the C3 trace table (`Resources/Schemas/landforms/relief/c3-features.md`) to be closed, with the plan and its execution left to me.

## Summary

- The current base only draws the ridge line. C3 has five zones west to east: dip slope, cliff, apron (rubble skirt), flat floor, east upland. Twelve findings had no rule.
- New C3 measurements (2026-11-20, 5 bands north to south):
  - The cliff (slope over 30 deg) keeps a near-constant angle of about **32 deg**, but its height falls from about **280 m north to 50 m south**. That is roughly 0.4 of the crest's height above the floor.
  - The apron below it runs at **9 to 17 deg**.
- So each zone gets a rule tied to the process that makes it (all readings `unverified`, not researched):
  - the hard cap breaks off as a cliff;
  - the rubble rests below it as an apron;
  - the river planes a floor that grows with its catchment;
  - joints in the cap weather into tors;
  - thin beds make small ledges;
  - an older east block makes the upland and its remnant hill.
- Every gap also gets a **schema row**, so the checker flags it in the output and you don't have to.
- **Hypothesis:** process-tied zone rules give all five C3 zones on Seeds 42, 1337 and 2026, and each new zone row passes on at least two of the three Seeds. **Wrong if** a zone is missing in the side-by-side picture, or a new row fails on all three Seeds.
- **So what for the Patch:** the generator stops being "a ridge plus erosion" and becomes "a ridge plus the zones C3 shows, each from a process".

## Pipeline after this plan

```mermaid
flowchart LR
  B[Ridge line: bend, fall, plunge] -->|"crest height sets"| C[Cliff in the hard cap, 32 deg]
  C -->|"rubble below rests at 12 deg"| A[Apron with lobed toe]
  B -->|"cap thickness sets"| T[Broad top and tors north]
  B -->|"thin beds west of the crest"| L[Ledges and spur on the dip slope]
  U[East block] -->|"edge retreats, leaves"| H[Remnant hill]
  A -->|"erosion: rivers cut, rock slumps"| E[Valleys and gullies]
  E -->|"trunk river planes, width from catchment"| F[Flat floor widening south]
  F -->|"river wanders on the floor"| M[Meanders]
```

Simplified: the order inside the generator is one pass; erosion runs after the whole base.

## Gap to rule to row

[C3] = number read off C3 (2026-11-20 measurements or the survey). [PH] = placeholder, never tuned. Row = the schema row that catches it.

| Gap | Process (`unverified`) | Rule | Dials | Row |
|---|---|---|---|---|
| 5, 17 apron width follows height; scarp slope | rubble rests at a near-constant angle | east face = cliff at a fixed angle down to a share of the relief, then apron at a fixed angle to the floor; the width follows from the height | `cliff_deg` 32, `cliff_share` 0.4, `apron_deg` 12 [C3]; replaces the fixed `scarp_w_m` | `face_zone_width_ns_ratio`, `face_zone_slope_deg` (new) |
| 6 apron toe curved and lobed | rubble fans spread from the gully mouths and merge | apron toe pushed out in fan-shaped lobes along the ridge, lobe size a share of apron width; Seed sets phase | `lobe_spacing_m` 400, `lobe_share` 0.15 [PH] | picture only (no row: lobes are hard to measure) |
| 7 cliff and tors north, smooth face south | cliff cuts the hard cap; a thicker cap gives a broad, jointed top | the hard/soft contact sits at the cliff foot (crest moves into the cap); top width and tor height scale with cliff height; tors are joint blocks (cell noise) | `top_k` 1.0, `tor_spacing_m` 150, `tor_share` 0.2 [PH] | `crest_knobs_per_km` (exists), `cliff_drop_ns_ratio` (new) |
| 8 floor widens south | the trunk river planes soft ground to its level across a belt that grows with its catchment | after each erosion round, soft cells within half the belt of the trunk are set to the trunk's height; belt = c x area^0.5 | `floor_w_coef` 0.164 [C3: 970 m where 35 km2 leaves], `floor_w_exp` 0.5 [cite, Leopold and Maddock 1953 width with discharge, `unverified`] | `floor_widening_m` (new), flat rows (exist) |
| 9 trunk along the apron toe | follows from 5, 8 and the north inflow | none new | | `trunk_angle_deg` (exists) |
| 10 east inflow misses the Patch | C3's number is water crossing its east edge | east inflow enters only along the Patch's own rows | | picture plus inflow test |
| 11 apron gullies straight, bending near the trunk | water runs straight down a planar skirt, then turns downstream on the sloping floor | follows from 5, 6, 8 | | `channel_straight_share`, `tributary_bend_deg` (exist) |
| 12 meanders, tight in the south | a river on a flat floor swings side to side | a sine-shaped channel carved along the trunk inside the floor belt | `meander_len_m` 300 [PH], `meander_sinuosity` 1.12 [C3 ring], `channel_depth_m` 2 [PH] | `trunk_sinuosity` (new) |
| 13 dip slope stepped ledges, branching valleys | thin hard beds in the dip slope stand out as small east-facing steps | sawtooth steps along strike on the dip slope; soft interbeds in hardness | `ledge_spacing_m` 250 [C3: 4 steep peaks per km], `ledge_m` 15 [PH] | `west_ledges_per_km` (new) |
| 14 second spur about 550 m west of the crest | one thicker bed | one bigger ledge at that offset | `spur_offset_m` 550 [C3], `spur_m` 40 [PH] | picture only |
| 15 west side drains to a north-flowing river | the plain beyond the dip slope falls north | the plain's height falls north | `plain_fall_north_m_per_km` 10 [C3 ring: 328 to 227 m] | picture only (outside the Patch) |
| 16 dissected east upland, remnant hill | an older block east of the floor, cut by NW-SE valleys; its retreating edge leaves a hill | upland block east of an edge line, valleys on a 150 deg grain; one Seed-placed hill | `up_edge_x_m` 3500, `up_edge_bearing_deg` 18, `up_h_m` 115, `up_grain_deg` 150, `hill_h_m` 120, `hill_r_m` 340 [C3]; `up_valley_m` 400 [PH] | `slope_east_deg` (exists), `east_relief_m` (new) |

## How it is built

| Wave | Task | Who | Owns |
|---|---|---|---|
| 1 (parallel) | New schema rows, C3 ranges, separation test | sonnet agent | `Tools/relief/schema.py`, `tests/test_schema.py`, `ranges.json`, `rows.md` |
| 1 (parallel) | Generator zones (5-7, 13-16) | me | `Tools/relief/generator.py`, `tests/test_generator.py` |
| 2 | Erosion: floor belt, meanders, east inflow (8, 10, 12) | me | `Tools/relief/erosion.py`, `tests/test_erosion.py` |
| 3 | Run Seeds 42, 1337, 2026; report with pictures; trace table and cards | me | `report.py`, docs, cards |

Stop rules: two failed fixes on one problem, or three rounds with no visible change, and I stop and report. No dial is tuned to pass a row.
