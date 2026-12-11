# M03N forms list and methods (steps 2 and 3)

Part of `m03n-terrain-by-forms-2026-12-11.md`. Every number below comes from a script: `Tools/m03n/forms_ref.py` (C3, C5) writes `Tools/m03n/out/forms_ref/measures.json` and one picture per form in `Tools/m03n/out/forms_ref/`. The rock under each form is from `Tools/m03n/geology.py` (`out/geology_map.png`). Sources: `Research/m03n-terrain-by-forms-2026-12-11--research-check.md`.

C3 is DEM rows 3600-4000, columns 2800-3200 (VicGrid bounds from `.claude/go-ahead/2026-12-11-comparison-step.md`). C5 is taken as 8 km north (rows 2800-3200, same columns), from the glossary's "C5 is 8 km north of it"; the exact C5 used before is in archived code, which this card does not read. The author should confirm C5 against `out/ref_c3_c5.png`.

## Step 2: the forms, west to east

Measures diagnose; the pictures are the benchmark. "Neighbours" says what the cells around C3 and C5 do to the form (`out/ref_ring.png`).

| # | Form | Picture | Where | Measures, C3 / C5 | Rock (GSV) | Neighbours |
|---|---|---|---|---|---|---|
| 1 | Western lowland | `forms_ref/west.png` | West edge, west of the dip-slope foot (C3 0.24 km, C5 0.75 km) | lowland height about 323 / 279 m | colluvium | The plain is mostly in the west cells; only its edge enters |
| 2 | Cuesta: crest and dip slope | `forms_ref/cuesta.png` | Crest north-south at 1.16 / 2.43 km | crest 461-913 (median 622) / 765-989 (866) m; bearing -3.7 / 12.7 deg; wander sd 85 / 134 m; notches 3 / 4; dip slope 0.31 / 0.29 over 960 / 1630 m | Serra Sandstone crest, Wartook Sandstone dip slope | The ridge runs on through the north and south cells: the crest enters and leaves the Patch |
| 3 | Cliffs | `forms_ref/cliffs.png` | Top of the east face, on the high blocks | over 45 deg: 1.1 / 1.9 % of the window, 88 / 83 % of it on the scarp, on 41 / 76 % of rows | Serra Sandstone | - |
| 4 | Scarp and footslope | `forms_ref/cuesta.png` (cross-section) | East of the crest | scarp drop 243 / 317 m over 740 / 790 m (90 % width); gradient 0.36 / 0.42 | Serra above, colluvium below | - |
| 5 | Dip-slope valleys and spurs | `forms_ref/dip_valleys.png` | West face, running down-dip | spacing 556 / 375 m; depth median 22 / 39 m, deepest tenth 51 / 93 m | Wartook Sandstone | They run out into the west cells' plain |
| 6 | Strike-valley floor | `forms_ref/floor_east.png` | East of the scarp foot | width 860 m (C3); none in C5: the measure's 10-40 m is a narrow valley bottom, not a floor, so C5 counts as "floor pinched out" | Silverband Formation, alluvium | The floor runs on north and south through the neighbouring cells |
| 7 | Creek | `forms_ref/drainage.png` | On the floor, 460 / 720 m east of the scarp foot | flows S (C3), N (C5); sinuosity 1.61 / 1.31 (on the D8 path); incision 1.1 / 6.0 m; outlet area 9.2 / 1.6 km2 | alluvium | Its catchment reaches into the north (C3) or south (C5) cells |
| 8 | Eastern hills | `forms_ref/floor_east.png` | From about 3.0-3.5 km east | counted east of the creek only: relief above the floor 167 / 130 m; roughness sd 18 / 11 m; share 0.15 / 0.10; they begin 2.0 / 0.8 km east of the crest | Major Mitchell Sandstone (C3), Glen Hills Sandstone Member (C5) | The toe of the higher range in the east cells (Mount William Range, `unverified` name); the Patch shows only its edge |

Smaller features, each placed in a form above (call logged in the card):
- C5's deep straight valley running south-east down the middle of the dip slope (`forms_ref/dip_valleys.png`): the deepest of the dip-slope valleys, carried by form 5's "deepest tenth" measure (93 m in C5). Not modelled as its own form; the generator's deepest tenth is graded against it.
- C3's band of debris below the scarp, east of the crest: part of form 4, the footslope (Wood's debris slope).
- C3's low foothill ridge on the west edge (about 0.3-0.6 km east): not modelled. It is a gap, listed for the author.
- C5's branching gullies in the north-east hills: part of form 8; the hills are cut by stream power so they branch.
- The small knob in C3's south-east (one hill on a mapped fault): part of form 8.
- The C5 east face's parallel gullies: part of form 4.

## Step 3: one known method per form, and how it is graded (try 3)

The generator is `Tools/m03n/gen.py` (try 3, the one change of method each form gets under card gap 5). Each form has its own dials (one dataclass per form), its own random stream (the Seed plus the form's number), a `draw_<form>` that takes only the Seed and that form's dials, and its own build function(s):

| Form | Build function(s) |
|---|---|
| cuesta | `build_cuesta`, then `along_crest` and `on_crest` |
| cliffs | `build_cliffs` |
| scarp | `scarp_rule`, `build_scarp_base` and `build_scarp` |
| dip valleys | `build_valleys` |
| floor | `build_floor_level` and `build_floor` |
| creek | `build_creek` and `carve_creek` |
| hills | `build_hills` |
| lowland | `build_west` |

`gen.CONNECTS` lists which forms each form's output feeds: the reference's connections, for example the scarp's base sets where the creek runs. `Tools/m03n/test_forms.py` changes each dial in turn and checks two things:
- no other form's draws move;
- no form's heights move except the dial's own form and the forms it connects to.

Its result is in `Tools/m03n/out/test_forms.txt`. The connections are many, because the forms touch: the floor starts where the scarp ends. So "fixed alone" means a form's method and dials are its own; it does not mean its neighbours never move.

Two helpers, each written for this project:
- `slump.py` is rock that slumps to the angle its layer holds;
- `network.py` is a stream tree grown up a slope.

Status marks follow `Research/m03n-terrain-by-forms-2026-12-11--research-check.md`, where "unverified" means no quote was read this session. The tool and paper sources for the try-3 methods come from the earlier notes `Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` and `--network-first-terrain.md`. They were not re-read this session, so they are `unverified` here too.

| # | Form | Method (try 3) | Source, status | Evidence | Graded by |
|---|---|---|---|---|---|
| 1 | Western lowland | **Stopped after try 2** (gap 5: the research names no method). Try 2's plain is kept: base level, lower to the south and west, rough texture. Its dial range was corrected to the measured lowland height (270-330 m; try 2 had 180-250) | none (`unverified`) | colluvium on the map | picture; lowland height and share |
| 2 | Cuesta | Crest as a feature curve: a straight line at the bearing plus noise bends. The ridge is built across the straight line, then laid along the bent one, fading by 3 km east. A bedding surface (the top of the hard layer) dips west through the crest | Génevaux et al. 2013 (citation checked; method details `unverified`) | west dip and east face [VRO]; Serra crest (map) | picture and cross-section; crest height range, wander, notches, dip gradient |
| 3 | Cliffs | The hard cap's thickness along strike: thick where the crest is high, thinned in joint blocks (a Voronoi map). The cap holds a free face of 65 degrees | strata hardness: Houdini "Strata Erodability", World Machine "Hardness Mask", Jakó and Tóth 2011 (all `unverified` this session) | "Easterly facing cliffs" [VRO] | picture; over-45-degree share and where it sits |
| 4 | Scarp and footslope | Rock slumps to the angle its layer holds. The surface is solved as the steady state of talus slumping, by a shortest-path pass from the creek: the cap is a free face; the soft rock below eases from 0.45-0.6 to 0.06 near the base (Wood's waning slope); alluvium at the base is nearly flat. Running water then cuts gullies in the soft face, which slumps again with each place keeping its first angle | World Machine Thermal Erosion "repose angle"; Houdini strata ramp; Jakó and Tóth 2011; Wood 1942 (all `unverified`) | "scree slopes on the east" [VRO] | cross-section; scarp drop, width, gradient |
| 5 | Dip-slope valleys | A stream tree grows from outlets along the dip slope's foot, up to 70 m short of the crest: tips wander, sometimes split, and keep a gap from other trees. Channel depth grows with the nodes upstream. The slope is cut to the steady slope rising from the channels at the valley-side angle, then softened | Kelley et al. 1988; Génevaux et al. 2013 (`unverified`) | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing, median depth, deepest tenth |
| 6 | Floor | River first: alluvium laid around the creek, rising 1.5 % away from it. Its width is the scarp's alluvium band, and it pinches out where that is thin (C5) | Génevaux et al. 2013 (`unverified`) | Silverband and alluvium (map) | picture; floor width and height |
| 7 | Creek | Sine-generated curve: direction angle = w sin(2 pi s / M), with w and M wobbling a little along the channel. Laid at the scarp's base line, with a flat bed 1-6 m below the floor and banks under 45 degrees | Langbein and Leopold 1966 (**checked**: "direction angles are sine functions of channel distance") | as above | picture with D8 flow; direction, sinuosity, incision |
| 8 | Eastern hills | Ridged noise grained NNE (Musgrave's ridged multifractal), rising east from an irregular margin at 3.0-3.5 km (or from the creek where it runs further east). Then cut by stream power and creep on the hills alone | Musgrave et al. 1989 (`unverified`); Braun and Willett 2013 (`unverified`); Culling 1960 (`unverified`) | Major Mitchell / Glen Hills (map) | picture; relief and roughness |

**Plans compared by measuring.** Each try-3 change was judged on the four Seeds' measures (`Tools/m03n/measures.py`) and the whole Patch beside C3/C5. The main calls are in the card's Log.

**Not fixed from the plan review (try 2), listed:**
- C5's broad, dissected east slope is still filed under the scarp, not a form of its own.
- C5's west straight valley and the small hill at 1.5 km / 1.5 km are not placed.
- The lowland has no share in the step-2 table.

**Not tried, listed.** A full landscape-evolution run on dipping layers (Tucker and Slingerland 1994) would make every form at once, which is the failure `method-objective.md` names. The slumping solver is used inside the ridge only, with each form's dials kept separate.
