# C3 feature survey: what C3 has that our fields don't (2026-11-19, second pass)

> **Superseded reading (2026-12-11, clean-harness ticket 20).** Ticket 02 checked the C3 reading on the DEM and found errors in kind (the "flat floor" is a valley pitching south whose sides meet at an S-shaped creek; also the "rounded hill" and the "west lowland"). Use the corrected keeps list in `.scratch/clean-harness/assets/02-objective.md`. This doc is history, not a checklist.

## Forms: C3 next to Seed 42 (autopsy wave 3, 2026-11-21)

**Summary.** One entry per form C3 has. Each gives (a) the form in plain words, (b) the model that builds it, in words, (c) the check: C3 (left, marked up) next to Seed 42 (right, same crop, same markup), with numbers read along the whole form, not as sub-window medians. A form stays because C3 has it, not because it once caught a failure. "Built" means the crop looks right, not that a dial exists. Seed 42 is the relief at **step 5, before erosion**, so the floor, trunk river and gullies (erosion's job, gated behind steps 1-4) are shown but not judged yet. Rebuild: `python -m relief.forms` from `Tools/` (about 10 s); numbers in `Resources/Docs/Visuals/m03-forms/numbers.json`.

![Each form drawn on C3 and Seed 42](../../../Docs/Visuals/m03-forms/overview.jpg)

The picture above: each number is a form below. Left, C3 (green: what to look for); right, Seed 42 (red: what is wrong; green: close; grey: not judged).

![The 12 forms on C3, each in its sector, with descriptions](../../../Docs/Visuals/m03-forms/schema_map.jpg)

The schema map (added 2026-11-22): C3 alone, each form outlined where it sits, badge coloured by its verdict on Seed 42, the form's description beside it. Built by `schema_map` in `Tools/relief/forms.py`; its text is a short copy of the entries below, so edit both together.

**Still visibly wrong on Seed 42 (for the author to agree or correct):** crest kink (1), cliff gap and weak north cliff (3), no tors (4), dip-slope grooves (9), spur line (10), east upland (11). Erosion forms not judged yet: floor (6), trunk (7), gullies (8). Close: face width north to south (2), apron (5), crest fall.

**Cause check (task 2.7):** where a model rests on a cause (hard cap makes the cliff; joints make tors and dip valleys), compare the share of the form on that cause with the share across the Patch before building on it; equal shares mean no effect. Not run for any form yet: `unverified`.

### 1. Crest line
![Crest line](../../../Docs/Visuals/m03-forms/crest.jpg)
![Crest height, north to south](../../../Docs/Visuals/m03-forms/crest_profile.jpg)
- (a) One ridge crest that swings gently SSW and falls south, with 40 m bumps and saddles at the heads of west valleys. Covers survey: crest bends, crest falls, crest position (18), saddles (19), slow height drift (22).
- (b) A bearing plus a slow swing fitted to C3's ends, falling south; small bumps; weak zones notch the saddles.
- (c) 200-3200 m north: swing C3 353 m, Seed 42 713 m; fall 102 against 115 m/km; height wobble 38 against 47 m.
- **Wrong:** Seed 42's crest kinks east at about 1.8 km north, so it swings twice as far; its south 500 m drops to about 430 m (C3 about 560 m) and the ridge fades out.

### 2. East face width, north to south (re-added, task 3.2)
![East face](../../../Docs/Visuals/m03-forms/face.jpg)
- (a) The east face, from the crest down to flat ground, is about 1.7 km wide in the north and 0.65 km in the south. Covers survey: face shape changes along the ridge (21).
- (b) Cliff, then apron; the apron's width follows the crest height.
- (c) North third C3 1736 m, Seed 42 1629 m; south third 642 against 645 m.
- **Close.**

### 3. Cliff band
Picture: the orange cells in [face](../../../Docs/Visuals/m03-forms/face.jpg) above.
- (a) Cliff steeper than 30 deg along nearly the whole crest, strongest in the north, with bays cut back toward the crest. Covers survey: cliff band, cliff bays (23).
- (b) A cliff at 32 deg whose share of the face drifts along the ridge; a hard cap over soft rock at the cliff foot; bays cut by noise.
- (c) Cliff cells north half over south half: C3 2.9, Seed 42 1.2.
- **Wrong:** Seed 42's cliff stops between about 2.2 and 2.8 km north, and its north cliff is not stronger than its south.

### 4. Tors on the north cliff
![North cliff close-up](../../../Docs/Visuals/m03-forms/tors.jpg)
- (a) The north cliff is a cluster of blocky knobs, 100-300 m across; the south is a single smooth face.
- (b) Joint blocks cut down at the cliff (`tor_spacing_m`, `tor_share`).
- (c) Picture only.
- **Wrong:** Seed 42's north cliff is a thin, smooth band with no knobs.

### 5. Apron
![Apron](../../../Docs/Visuals/m03-forms/apron.jpg)
- (a) A smooth debris skirt from the cliff foot to the flat floor, wide in the north, thin in the south; its outer edge curves. Covers survey: apron wide north, thin south (5), smooth skirt (6).
- (b) A 12 deg skirt whose width follows the crest height; smooth; rubble tongues left to erosion.
- (c) North third C3 1157 m, Seed 42 1362 m; south third 512 against 586 m.
- **Close:** Seed 42's north apron is about 200 m wider, and its outer edge is a straighter diagonal (C3's jogs west at about 1.6 km north).

### 6. Flat floor
![Floor](../../../Docs/Visuals/m03-forms/floor.jpg)
- (a) Flat ground (under 3 deg) east of the apron, a fifth of C3, widening south. Covers survey: floor widens south (8).
- (b) Erosion lays a floor belt along the trunk, its width set by the area draining to it.
- (c) Share C3 0.21, Seed 42 0.05; width north third 776 against 180 m, south third 1027 against 286 m.
- **Not judged (erosion):** step 5 has a tilted plain here, not a floor.

### 7. Trunk river and its meanders
![South trunk close-up](../../../Docs/Visuals/m03-forms/meanders.jpg)
- (a) A river that enters from the north, hugs the apron toe, meanders tightly in the south and leaves at about 1800 E. It carries water from outside C3. Covers survey: trunk (9), east inflow (10), meanders (12).
- (b) Water let in through the north and east edges; erosion's floor belt and meander.
- (c) Trunk angle to strike C3 34 deg, Seed 42 39 deg (see also the floor picture).
- **Not judged (erosion):** step 5's trunk is a straight diagonal across the plain from the north-east corner.

### 8. Apron gullies
![Apron gullies](../../../Docs/Visuals/m03-forms/gullies.jpg)
- (a) Short, straight, parallel gullies running SE down the apron, bending downstream as they near the trunk. Covers survey: drainage curvature (11).
- (b) None of its own yet.
- (c) Bend toward strike near the trunk: C3 8.9 deg, Seed 42 0.4 deg.
- **Not judged (erosion):** Seed 42's flow lines run straight across the plain on both sides of the trunk.

### 9. Dip slope valleys
![Dip slope](../../../Docs/Visuals/m03-forms/dip.jpg)
- (a) The west slope: broad hollows and spurs roughly at right angles to the crest, about 500 m apart near it, snaking and merging westward. Covers survey: dip slope (4, 13), snaking valleys (20).
- (b) Soft weak zones that snake, 500 m apart, fading west.
- (c) Picture only.
- **Wrong:** Seed 42's valleys are narrow grooves at an even spacing; C3's are broad, uneven hollows.

### 10. Second spur line
Picture: the dotted line in [dip](../../../Docs/Visuals/m03-forms/dip.jpg) above.
- (a) A second spur line running NNW at about 800 E, west of the crest (14).
- (b) A 40 m spur, 550 m west of the crest.
- (c) Picture only.
- **Wrong (not visible):** I can't see it on Seed 42.

### 11. East upland and remnant hill
![East upland](../../../Docs/Visuals/m03-forms/upland.jpg)
- (a) Hills in the south-east cut by NW-SE valleys, and an isolated knob near 3700 E, 2300 N (16).
- (b) An upland edge with valleys on a 150 deg grain; a placed hill of hard rock.
- (c) East-third height spread (p90 minus p10): C3 103 m, Seed 42 87 m.
- **Wrong:** Seed 42's east is a smooth plain in this crop; its hill falls outside the Patch. The author agrees it is wrong (2026-11-21).
- **Judged at:** step 5 (zones), where `generator.zones` builds the upland block and the hill; steps 1-4 make only the main ridge. The valley texture is judged again after erosion.

### 12. Outside the Patch
Water entering from the north and east, the ridge as a water divide, the west plain and its north-flowing river (15). No crop: they sit outside C3's 4 km (see the ring picture `Tools/data/relief_out/c3_features/view/ring_streams.jpg`). Built as inflow rules and a north-falling plain; not judged here.

## Survey summary (2026-11-19)
- C3 is not "a ridge and a valley". Moving west to east it has five zones: a rugged west **dip slope** (the gentle side, following the tilt of the rock layers); a **crest and scarp** (the steep east face); a smooth **apron** (the sloping skirt of debris below the cliff); a wide **flat floor**; and the flank of the **next range east**.
- **Everything changes north to south:**
  - The crest swings from about 2500 m east (6-8 km north of C3) to about 1000 m east at C3's south edge. The ridge line is a bending arc, not a straight line.
  - The crest falls southward, from about 880 m north of C3 to about 500-600 m south of it.
  - The cliff is a cluster of blocky knobs (tors) in the north and a smooth single face in the south.
  - The apron is wide in the north and thin in the south, and the flat floor widens to the south.
- **The floor belongs to a river that is not born in C3.** About 23 km2 of water enters C3 from the north and east. A trunk river runs along the foot of the apron, along strike (about 20 deg off the ridge line), and leaves through the south edge carrying about 35 km2 of catchment. It reaches 62 km2 by 4 km further south.
- **Drainage curvature at the floor:** the apron gullies run straight down from the scarp, across the strike, in a short parallel set. Near the trunk they bend downstream toward the strike, from about 70 deg off strike more than 200 m out to about 57 deg within 200 m of the trunk. They then join at acute angles pointing downstream. On the west dip slope the valleys branch (Y shapes) instead.
- **The ridge is a water divide.** The west side drains into a north-flowing river about 1-3 km west of C3. The east side drains south. So two rivers run along strike, in opposite directions, on either side of one ridge.
- **Our fields fail on direction:**
  - The generator's height changes about 40 times more across strike than along it at 500 m; C3's changes about 4 times more.
  - East-west sections 2 km apart still correlate 0.76 (iteration 10: 0.89, C3: 0.37).
  - The flat floor is 3 % of the area against C3's 22 %.
  - The trunk river runs 53-58 deg off strike instead of 20 deg.

## Pictures (all north-up, 4 x 4 km unless noted)
- `Tools/data/relief_out/c3_features/1_hillshade_4sun.png`: C3 lit from 4 directions (directional detail).
- `2_slope_aspect_cliff.png`, `3_curvature.png` (plan curvature: red spurs, blue hollows, the trunk river's wiggles), `4_drainage.png` (channels coloured by angle to strike).
- `5_directional.png`: height change by direction and lag, C3 against the generator and iteration 10; profile-repeat curve.
- `6_crest_sections.png` and `8_sections_compare.png`: **stacked** east-west sections (north at top) and north-south sections, C3 beside generator Seed 42.
- `7_ring.png`: the 12 x 12 km ring around C3 (window A masked out, plus a 500 m buffer), with streams.
- 480 px single-panel versions are in `view/`. All of them have now been looked at (the ring views, `sec_gen`, `secns_gen`, `c3_hs_135`, `c3_hs_225` and `c3_prof_curv` on 2026-11-19).

## Zones, west to east (C3 coordinates, metres from the south-west corner)
| Zone | Where | Shape | Slope (median) | Drainage |
|---|---|---|---|---|
| Dip slope | 0 to ~1000 E | Rugged, stepped ledges (many small cliffs aligned N-S); spurs and branching valleys | 16.6 deg (west third) | Valleys run W-WSW, across strike, branching; join a north-flowing river west of C3 |
| Crest and scarp | ~1000-1500 E (south) to ~1500-2000 E (north) | North: a broad, multi-knob top with blocky tors (dark blobs at 1300-1900 E, 2200-3700 N). South: a single sharp peak. A second spur line runs NNW at ~800 E | cliffs > 30 deg in a continuous band, strongest in the north | Divide |
| Apron | scarp foot to 2500-3000 E (north), to ~1700 E (south) | Smooth planar skirt; evenly spaced contours parallel to the scarp; its outer edge is a curved, lobed slope break | ~10-15 deg | Short, straight, parallel gullies running SE, bending SSW near the trunk |
| Floor | east of the apron to the eastern hills; widens southward (flat-cell width ~700-750 m N and middle, ~970 m S) | Flat; trunk river meanders, with tight wiggles in the south (1900-2500 E, 0-1500 N) | 5.4 deg (east third, includes hills); 22 % of C3 is < 3 deg | Axial trunk river, about 20 deg off strike, flowing SSW at ~10 m/km |
| Next range east | SE corner (3500-4000 E, 0-1500 N) and an isolated hill (~3700 E, 2300 N) | Ridges with NW-SE valleys; the isolated hill is a remnant knob | steep locally | Drains to the trunk river |

## Neighbours: the 12 x 12 km ring (pictures looked at 2026-11-19)

Looked at: the ring hillshade, 50 m contours and streams (`view/ring_hs`, `ring_contours`, `ring_streams`). Heights and positions come from `ring_numbers.json` and `survey_scratch/ring_nums.py`. Widths read off the pictures by eye are marked `unverified`.

- **Main ridge: one continuous arc.** It is highest 6-8 km north of C3 (735-880 m, at 2480-2640 E). It swings SSW through C3 (about 1980 E at C3's north edge, 1380 E at 3000 N, 1040 E at the south edge) and carries on south of C3 as a narrower, lower ridge (460-900 E, 480-590 m). So the ridge bends (about 15 deg strike in the north, turning SSW) and falls about 300 m from north to south over 11 km. The contours show both the bend and the fall.
- **West of the ridge: a flat plain, not a range.** West of about 0 E the ground is almost free of contours below about 300 m. The "low ridge at about -2600 E" in the first pass is wrong: it is two isolated, rounded hill clusters, at about (-3000, 2000) and (-2500, 500), standing on the plain. The west river crosses this plain flowing north.
- **East of the ridge: a long strike valley.** The smooth floor follows the scarp foot for the whole 12 km. North of C3 it is a narrow strip (roughly 0.5-1 km, `unverified`) between the ridge and the hills east of it. Inside C3 it widens into a wedge that opens to the south. South of C3 it narrows again between the ridge and the south-east hills. The trunk river runs down its whole length.
- **East: one dissected upland, not separate ranges.** From about 3500 E eastward (south of about 3500 N) the ground is a block of hills cut by many NW-SE valleys and spurs. The row peaks at 3200-3600, 5400-5900 and 7100-7900 E are high points inside this block. So the first pass's "range spacings of 3.7, 2.3, 2.4 and 1.5-2 km" are **not ridge spacings**; that claim is withdrawn.
- **North-east corner:** blank (held-out window A plus 500 m).
- **Rivers** (numbers, and each is visible in the streams picture):
  1. The trunk river rises NE of C3 near (4720, 6340) at 414 m, flows SW, enters C3's north edge at about 3100 E, follows the apron toe, leaves the south edge at about 1800 E, and keeps on south along x 1700-1800 to (1220, -3980) at 296 m. Catchment 62 km2. Sinuosity 1.12 (D8 routing, which sends all water to the steepest neighbour, inflates this a little).
  2. A west river flows NORTH across the west plain, along x -600 to -3400, from 328 m to 227 m, 28 km2.
  3. A short steep stream drains the north end of the ridge westward, from (1020, 4320) at 632 m.
  4. A SW stream, 15 km2.
- **Tile means:** the east-middle tile (685 m) is the highest and the NW tile (250 m, the plain) the lowest.

### Neighbour influences

```mermaid
flowchart TB
  R[Main ridge, bends and falls south] -->|"so it forms"| D[Water divide]
  D -->|"west side drains to"| W[West river, flows north]
  D -->|"east side drains to"| T[Trunk river at the scarp foot]
  I[Water from N and E, 23 km2] -->|"feeds"| T
  U[Dissected upland east] -->|"walls in, drains to"| T
  T -->|"so it lays down"| F[Flat floor, widens south]
  F -->|"so it trims"| A[Apron toe, curved edge]
```

Simplified: the arrows are my reading of the pictures and the flow numbers. That a river "lays down" a flat floor and "trims" the apron toe is the usual reading of such floors, not researched here (`unverified`).

**So what for the Patch:** C3's look depends on things outside its 4 km. The floor and the apron toe come from a river fed by about 23 km2 of ground beyond the north and east edges. So a generator that only erodes inside the Patch, with every edge a fixed outlet, has no way to make that floor. It needs one ridge that bends and falls south, a strike valley at its east foot, and water entering through the north and east edges (or a stand-in for it). This feeds the base options (handoff step 4).

## Directional rows: now in the schema (2026-11-19)

Folded into `Tools/relief/schema.py` (`directional_rows`). Every row except one is the median over the five 3 x 3 km sub-windows, with C3's range the lowest to highest of its own five. `profile_repeat_3000m` needs the whole 4 km window (a 3 km gap does not fit in a 3 km window); its range is p10 to p90 of C3's 50 section pairs, as the checker does for many-instance rows. The generator Seed 42 field is frozen as a reference (`Tools/data/relief_out/schema/gen42_rejected_heightfield.png`). Rule for keeping a row: C3 passes it, and it fails generator Seed 42 or iteration 10 (the fields it was written to catch). The full six-field table is in `Tools/data/relief_out/schema/separation.md`.

| Row | What it catches | C3 range | C3 | Gen 42 | It 10 | Also fails |
|---|---|---|---|---|---|---|
| `anisotropy_100m` | Ridges copied along strike (height change across over along, 100 m) | 2.46-3.76 | 2.98 | **21.5** | **4.91** | smooth, noise |
| `anisotropy_500m` | The same at 500 m | 2.76-14.5 | 8.01 | **41.6** | 14.1 | noise |
| `profile_repeat_2000m` | E-W sections 2 km apart that repeat | 0.18-0.79 | 0.48 | **0.80** | **0.91** | noise |
| `profile_repeat_3000m` | The same, 3 km apart (whole window) | -0.07-0.27 | 0.12 | **0.50** | **0.81** | noise |
| `flat_floor_share` | Missing valley floor (cells under 3 deg) | 0.12-0.28 | 0.25 | **0.02** | **0.02** | noise, comb |
| `flat_width_middle_m` | Floor width, middle third | 209-926 | 700 | **65** | **45** | noise, comb |
| `flat_width_south_m` | Floor width, south third | 885-1118 | 926 | **97** | **58** | noise, comb |
| `slope_east_deg` | East third is floor, not slope | 2.6-9.1 | 4.0 | **16.6** | **9.8** | noise |
| `trunk_angle_deg` | Trunk river along the scarp foot | 18.8-32.7 | 25.2 | **52.8** | **55.5** | smooth, noise, comb |
| `tributary_bend_deg` | Tributaries bending toward strike near the trunk | 9.3-15.3 | 12.7 | **7.8** | **-12.8** | smooth, noise, comb |
| `crest_fall_m_per_km` | Crest falling to the south | 80-135 | 118 | 94 | **48** | noise |
| `crest_bend_deg` | Crest bending (north half bearing minus south half) | -24.1-5.9 | -1.8 | 1.3 | **6.5** | noise |

Bold = outside C3's range.

**Weak rows** (they separate, barely): `crest_bend_deg` (iteration 10 is 6.5 against a high of 5.9; C3's own median is only -1.8, so the 3 km sub-windows barely see the bend that the ring shows), `tributary_bend_deg` on Seed 42 (7.8 against 9.3), `anisotropy_500m` (wide C3 range). The generator passes both crest rows: its crest falls about as fast as C3's, and C3's sub-windows are too short to see the bend.

**Measured but not kept** (they pass both generator Seed 42 and iteration 10):
- `anisotropy_1000m`: C3's range is 1.4 to 76; nothing fails it.
- `flat_width_north_m`: C3's range is 3.6 to 808 m (the NW sub-window's north third has no floor).
- `slope_west_deg` and `slope_middle_deg`: Seed 42 and iteration 10 both fall inside C3's wide ranges (11.8-24 and 2.6-24.4 deg); only noise fails.

**Not added (candidates, not asked for):** floor widening (south minus north width: C3 108-881 m, Seed 42 34, iteration 10 -1; it would separate); west-minus-east slope contrast (C3 7.5-20.7, Seed 42 6.9, iteration 10 7.6; weak); water entering and leaving by edge (needs the ring, not a Patch-only field).

**Dials** (method settings, placeholders, none tuned to a result): floor = slope under 3 deg; trunk = draining at least 1 km2 inside the window; channel = at least 0.02 km2; near = within 200 m of the trunk, far = over 500 m; the crest trace moves at most 100 m sideways per row; strike is each window's own (structure tensor, as E1).

## Model notes per finding (was the trace table, 2026-11-20)

The trace rule is retired (author, 2026-11-21); the Forms section at the top replaces this table as the check. Kept for its dial names and part-by-part history.

| # | C3 finding (section above) | Generator / erosion | Schema row | Status |
|---|---|---|---|---|
| 1 | Crest bends (about 15 deg north, turning SSW) | `crest_bearing_deg` 7.8 [C3]; swings at C3's tips `swing_tips` [fit] (part 11, 2026-11-21; replaced the Seed-drawn sine and the earlier wander); 30 m bumps | gate step 2, incl. `follows C3's crest` | built; part 11 Seed 42 step 2 point-by-point match 0.75 (was 0.08), wiggle 35.9 m (C3 36). Awaiting the author's sign-off |
| 2 | Crest falls south (about 120 m/km in C3) | `crest_fall_m_per_km`, rock plunge | `crest_fall_m_per_km` | built |
| 3 | One ridge, no copy | option A, `n_thrusts` 0 | `profile_repeat_*`, `anisotropy_*` | built (anisotropy still fails) |
| 4 | West: dip slope to a flat plain | `dip_w_m` then flat | `slope_west` (dropped: does not separate) | built, roughly |
| 5 | Apron wide north, thin south | cliff `cliff_deg` 32, cliff share drifting along the ridge 0.27 to 0.61 [C3] (part 8, row 21), then apron `apron_deg` 12; width follows the crest height | `face_zone_slope_deg` (new) | built; part 8 face width changes 34 % row to row in step 3 (C3 42 %, was 3 %); schema row not re-read this pass |
| 6 | Apron is a smooth debris skirt; outer edge curved and lobed | lobes removed (part 8, author); apron smooth, its width follows the cliff; tongues left to erosion (talus and gully deposit); apron detail x `debris_detail_share` | none (picture) | **GAP** (part 8): erosion makes no rubble tongues on Seed 42; the apron's outer edge is wavy only where the floor fill meets it. The 400 m teeth are gone |
| 7 | Cliff: blocky tors north, single smooth face south | hard/soft contact at the cliff foot (`cap_shift`); cliff band kept sharp; tors = joint blocks cut down (`tor_spacing_m`, `tor_share`) | `cliff_drop_ns_ratio` (new), `crest_knobs_per_km` | built; cliff share N/S matches C3; `cliff_drop_ns_ratio` 1/3, knobs 0/3 |
| 8 | Flat floor widens south | `floor_belt` in erosion: belt = 0.164 x area^0.5 | `floor_widening_m` (new), `flat_floor_share`, `flat_width_*` | built; 3/3, 3/3, middle 3/3, south 2/3 |
| 9 | Trunk river enters N, runs along the apron toe, leaves S at about 1800 E | north inflow; floor belt | `trunk_angle_deg` | **broken (part 5):** with the crest at C3's place the north inflow steps straight off the north edge; needs the author's call on the entry rule |
| 10 | Water also enters from the east (13 km2) | east inflow on the Patch's own rows | test | built (not checked in a picture) |
| 11 | Apron gullies straight, parallel, bending toward strike near the trunk | no rule of its own | `channel_straight_share` 1/3, `tributary_bend_deg` 0/3 | **GAP** |
| 12 | Trunk meanders, tight wiggles in the south | `meander` in erosion (sine channel; sinuosity 1.41 [C3]) | `trunk_sinuosity` (new) | built; **row fails 3/3** (1.15 to 1.28 against 1.39 to 1.44); 2 tries, stopped |
| 13 | Dip slope: spurs and valleys at right angles to the crest, about 500 m apart near it, merging west (revised 2026-11-20; ledge beds dropped by the author) | weak zones `joints`: snaking, soft, `joint_low_m` 20 [PH] low; spacing 500 [C3], fade 1.2 km W / 0.5 km E [C3] | none yet (scratch measures in the part-5 report) | built; spacing near the crest matches (560 m), but zones are narrow grooves, not C3's broad hollows; no merging west (520 m at 700 m W, C3 830) |
| 14 | Second spur line NNW at about 800 E | `spur_offset_m` 550, `spur_m` 40 | none (picture) | built, `unverified` |
| 15 | West side drains to a north-flowing river | plain falls north `plain_fall_north_m_per_km` 10 | none (outside the Patch) | built, `unverified` |
| 16 | East: dissected upland with NW-SE valleys; isolated remnant hill | `upland_edge`, valleys on `up_grain_deg` 150, `hill_place`; upland and hill are hard rock | `east_relief_m` (new), `slope_east_deg` | built; east relief 2/3; SE median 20 to 33 m low; Seed 42's hill falls outside the Patch |
| 17 | Scarp slope: C3 against-dip median 12-14 deg | follows from 5 | E1 against-dip slope | built; passes on Seed 42 before erosion, fails 3/3 after |
| 18 | **Crest position and bend size (found 2026-11-20):** C3's crest runs from about 1340 E (north) to 1020 E (south), a 320 m swing | `crest_x_m` 1240 [C3]; `bend_south_deg` 2, `bend_north_deg` 7 [C3]; the rock moves with it | E1 strike | built; **part 8: strike fails** on Seed 42, 14.0 deg (C3 -1.2 to 12.8); the cliff-share drift and the crest-height drift each add about 2 deg. Not refitted (no fudge dials) |
| 19 | Crest saddles sit at west valley heads (6 of 7), crest height wobble 55 m, local (gone 600 m east) | weak zones notch the crest, `joint_low_m` 30 m [C3 median saddle] (part 8); slow crest-height drift, row 22 | none yet | built (part 8); step 5 wobble 44 m std (C3 38 by the same measure), 4 saddles 22 to 34 m (C3 6, 22 to 170); valley-head link not re-measured. **New fault:** the west dip slope follows the crest height almost exactly (correlation 0.99 at 600 m west; C3 0.53) |
| 20 | Dip-slope valleys snake: 41 % of length more than 30 deg off a right angle to the crest | `joint_stretch` 2 [C3] | none yet | built; 34 % after erosion |
| 21 | East-face shape changes along the ridge (face width 220 to 940 m; cliff share by band 0.27 to 0.61) | cliff share drifts, 2-octave noise, bumps about 1.3 km apart [C3], 5th to 95th percentile 0.27 to 0.61 [C3], stream (seed, 9) | none | built (part 8); face width row change 34 % (C3 42 %); no 400 m repeat left on the face |
| 22 | Crest height rises and falls slowly as well as in saddles (slow and quick parts about equal) | crest-height drift 23 m std [C3], bumps about 1.5 km apart [C3], stream (seed, 10); goes into the cliff, apron top and floor stay (author, round 4) | crest height rows | built (part 8); crest median 720 m (C3 599 to 691, xfail as before) |
| 23 | Cliff bays: cliff top cut back toward the crest (2 bays deeper than 40 m, 46 and 67 m, 620 m apart, 0.2 to 3.2 km north) | `bay_m` 45 m per noise std past `bay_cut` 0.5 [PH], `bay_len_m` 600 [C3, partly `unverified`], stream (seed, 11); a bay widens the apron, its toe stays (author, round 5) | none | built (part 8); step 3 has 1 bay over 40 m (45 m) in the window; step 5 tracer jumps, not read |

Count (part 5, 2026-11-20, Seed 42 only): 18 of 20 built; 2 gaps (11, 19); 9 broken by the crest move; 13 built but weak. Report: `Resources/Docs/Explainers/m03-relief5-process-report.md`.

Count (part 4, 2026-11-20): 16 of 18 built; 2 gaps (11, 18). Rows pass on at least 2 Seeds for 2, 8 and 16. Rows fail after erosion for 5 and 17, partly for 7 and 9, and fully for 12; 13 is weak. 6, 10, 14 and 15 have no row and no picture check yet. Report: `Resources/Docs/Explainers/m03-relief4-process-report.md`.

## Not done yet
- Generator base rebuild (handoff step 4): waits for the author's choice of base.
- The A-masked ring is a 12 x 12 km area only. The whole clip, with every held-out window masked, was not used (the author chose the ring).
