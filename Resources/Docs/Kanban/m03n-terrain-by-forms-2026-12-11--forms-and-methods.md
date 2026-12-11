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

## Step 3: one known method per form, and how it is graded

The generator is `Tools/m03n/gen.py` (try 2). Each form has its own dials (one dataclass per form), its own random stream (the Seed plus the form's number), a `draw_<form>` that takes only the Seed and that form's dials, and a `build_<form>`. `Tools/m03n/test_forms.py` changes each of the 48 dials in turn and checks that no other form's draws move. Every dial carries a note in the code: the C3 and C5 measure it spans, "fitted" (set so the Seeds' measure lands in the C3-C5 range) or "unsourced" (a modelling choice). The one shared step is stream power: it cuts every form at once (water crosses form boundaries), with strength set per form from each form's own dials. The order of building is the order above, with the connections the reference shows: the dip slope eases into the lowland, the scarp meets the floor, the floor is shaped around the creek, the hills rise from the floor's east edge.

| # | Form | Method | Evidence | Graded by |
|---|---|---|---|---|
| 1 | Western lowland | A plain at a base level, lower to the south and west, with rough texture (method `unverified`) | colluvium on the map | picture; lowland height and share |
| 2 | Cuesta | Feature curve plus profile: a crest line (bearing, three-sine wander) with a cross-section (Génevaux et al. 2013); crest height in blocks between notches; a hard caprock band along the crest | west dip and east face [VRO]; Serra crest (map) | picture and cross-section beside C3/C5; crest height range, notches, dip gradient, asymmetry |
| 3 | Cliffs | Wood's free face at the top of the scarp where the crest is high, with crag roughness; the band barely creeps | "Easterly facing cliffs" [VRO] | picture; over-45-degree share and where it sits |
| 4 | Scarp and footslope | Wood's slope: free face, then a waning debris slope meeting the floor | "scree slopes on the east" [VRO] | cross-section; scarp drop, width, gradient |
| 5 | Dip-slope valleys | Stream power (Braun and Willett 2013) with creep (Perron et al. 2009 sets the spacing), rock strength varied by joints and faults | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing, median depth, deepest tenth |
| 6 | Floor | Fill to a base level, rising 1.5 % away from the creek; its width is what the scarp leaves before the hills begin, so it can pinch out as in C5 (method `unverified`) | Silverband and alluvium (map); subsequent streams [VRO] | picture; floor width and height |
| 7 | Creek | River first (Génevaux et al. 2013): a random-walk meander (Langbein and Leopold 1966) laid on the floor, carved 1-6 m | as above | picture with D8 flow on top; direction, sinuosity, incision |
| 8 | Eastern hills | Fractal noise with a NNE grain, rising east from the floor's edge (Musgrave et al. 1989, citation `unverified`), kept below the crest, then cut by the same stream power | Major Mitchell / Glen Hills (map) | picture; relief and roughness |

**Plans compared by measuring.** Each change during the first build was judged on the four Seeds' measures (`Tools/m03n/table.py`) and the form pictures beside C3/C5, and is logged in the card. Examples: creep added for valley spacing (about 190 m to 390-500 m; C3/C5 375-556 m); creep kept off the intact dip surface (the dip slope's cross-section straightened on Seeds 42 and 101; 202 and 303 stay more peaked than C3/C5).

**Not tried, listed.** A full landscape-evolution run on dipping layers (Tucker and Slingerland 1994) would make every form at once, which is the failure `method-objective.md` names; it is not used.
