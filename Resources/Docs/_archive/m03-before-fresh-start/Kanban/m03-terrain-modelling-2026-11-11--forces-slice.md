---
id: "m03-terrain-modelling-2026-11-11--forces-slice"
status: "verified"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "b11t"
---
# Python slice: base and forces stages, as pictures

Source: reshape grill 2026-11-19 (round 2 Q1, round 3 Q3, Q6, Q7, round 4 Q1, Q2). Rules from `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md` (B1, F1, F2, F3).

Blocked by: none (placeholders approved by the author, 2026-11-19).

Owns: `Tools/forces/` (new), output under `Tools/data/forces_out/`, this card.

## What it builds

- **B1 base stack:** three flat packages, bottom to top: Red Man Bluff Subgroup (hard), Silverband Formation (soft, 750 m), Mount Difficult Subgroup (hard). Thicknesses from the research table; pairing `unverified`, labelled on every picture.
- **F1 thrust repeat:** 0 to 3 thrusts at the cited levels (Thermopylae: low in Red Man Bluff; Salamis: high in Red Man Bluff; Leuctra: inside Silverband). Slabs move west. Kink-style geometry: the slab above a thrust moves along the thrust's flat-ramp-flat shape.
- **F2 folds:** a plain wave, default off.
- **F3 west tilt.**
- **Lookup:** "which rock is at this point?" answered by undoing tilt, then folds, then thrusts, and reading the depth in the flat stack. Forward order: thrust, fold, tilt.
- 2D cross-section across the ridges, extruded along strike. Squeeze bearing fixed at east-west for the pictures (the range is a recipe dial; pictures need one value).
- Not in this slice: granite (F4), notches (F5), uplift, erosion, Unreal.

## Dials for the pictures

Sweep (author, round 4 Q1): west dip 10, 25, 40 degrees; thrust count 0 to 3; fold off plus one on example.

Placeholders, no source (author approved 2026-11-19 for pictures only; never recipe defaults). Each picture prints them as `placeholder`:

| Dial | Value |
|---|---|
| Thrust slip | 1.5 km |
| Ramp angle | 30 degrees (`unverified`) |
| Fold (when on) | wavelength 2 km, amplitude 200 m |
| Section | 4 km wide, 4 km deep |
| Flat cut for the map | mid-depth of the deformed stack |
| Squeeze bearing | east-west |

## Test & pass requirements

1. **Pictures.** Cross-section across the ridges and a top-down map of the rock at the surface of a flat cut, for every sweep case; each labelled with its dials. Saved as PNG plus a 480 px JPEG. Expected: present.
2. **Trace.** A table in the Build notes: each rule (B1, F1, F2, F3) to the function that applies it and the research row it comes from. Expected: no rule missing.
3. **Lookup round trip.** Deforming a point forward and then looking it up gives back its original layer and depth, for 1000 Seeded points per case. Expected: all match within 1 m.
4. **Thrust repeat visible.** With 1 thrust, a vertical line through the hanging wall crosses the repeated layer twice. Expected: true.
5. **Tests pass.** `Tools/.venv/Scripts/python.exe -m pytest Tools/forces/tests -q`. Expected: all pass.
6. **Look.** The author judges the pictures; the card stays `ready-to-test` until they rule.

## Build notes

Built 2026-11-19 by a build agent. Code: `Tools/forces/model.py` (rules and lookup), `Tools/forces/plot.py` (pictures; run `python -m forces.plot` from `Tools/`), `Tools/forces/tests/`. Pictures: `Tools/data/forces_out/` (4 contact sheets, each a PNG plus a 480 px JPEG: `forces_dip10`, `forces_dip25`, `forces_dip40`, `forces_fold_dip25`; each row is one case: cross-section plus mid-depth map). Run times: tests 0.2 s, all pictures about 10 s.

**Thicknesses (B1), bottom to top: 1925 / 750 / 1025 m**, midpoints of cited ranges, Cameron 2013 Table 3.1 after Cayley and Taylor 1997 (membership per the coordinator's re-extraction with `pdftotext -layout`, confirmed by thesis 3.2.1-3.2.3; I did not re-read the thesis myself). Red Man Bluff = Major Mitchell, Kalymna Falls, Murray Hill, Watgania Gap, Gariwerd, Thermopylae Conglomerate (1850-2000 m). Mount Difficult = Wartook, Moora Moora, Serra (800-1250+ m). Silverband 750 m. Midpoints sum to 3700 m, the table's stated minimum total. Pictures say "midpoints of cited ranges", not "pairing unverified".

**Placeholders chosen by the builder (no source, shown on pictures):** thrust flat heights Thermopylae 300 m, Salamis 1200 m, Leuctra 2000 m (each inside its cited package: low RMB, high RMB, Silverband); ramp rise 500 m each; ramp foot x 3700 / 3350 / 3000 m; tilt pivot (2000 m, 1850 m); plus the card's slip 1.5 km, ramp 30 deg (unverified), fold 2 km / 200 m.

**Simplifications:** a thrust moves the hanging wall west by the slip and keeps its vertical thickness (not thickness normal to the ramp), so it is a kink-style flat-ramp-flat, not a full Suppe fault-bend fold. Thrusts are applied highest first, so each lower thrust cuts rock still at its cited depth; later thrusts carry earlier fault traces west. Thrust count n takes Thermopylae, then Salamis, then Leuctra. Tilt is a rigid rotation about the pivot. Fold is a vertical-shear sine wave. The map is the cut of the section at mid-depth (y = 1850 m) extruded along strike, so it is stripes. Section height is a 4 km window; "mid-depth" is the window centre.

**Revision (author-approved, 2026-11-19).** Ramps now climb from the cited level into the package above, so each repeat carries a hard-soft contact. New placeholders (flat height / rise / ramp foot x): Thermopylae 1400 / 700 / 3700 m (ends in Silverband), Salamis 1700 / 600 / 3350 m (ends in Silverband), Leuctra 2300 / 700 / 3000 m (ends in Mount Difficult). Rises are held under slip x tan(ramp) = 866 m so the 1.5 km slip carries the hanging wall fully up the ramp; because of that, Thermopylae and Salamis flats sit higher in Red Man Bluff than the first version (all values are placeholders; the "low" and "high" ordering is kept). The map method is unchanged but its stripes now differ because the faults moved. Req 4 test now counts crossings of the RMB/Silverband contact (1925 m) at x = 2350 m (twice with 1 thrust, once with 0). Tests: `14 passed in 0.23s`. Sheets re-rendered; checked the render of `forces_dip25_480.jpg` (labels readable); the other three sheets share its layout and were not re-opened. The earlier thrust-flat and rise values above and the sentence on a thicker band are superseded by this paragraph.

### Trace (requirement 2)

| Rule | Function | Research row |
|---|---|---|
| B1 flat stack | `PACKAGES`, `EDGES`, `lookup` | Q1 rows "Layer order" and "Thickness" (Table 3.1 membership above) |
| F1 thrust repeat | `THRUSTS`, `fault_y`, `_thrust` / `_unthrust`, `applied` | Q1 rows "Thrust levels", "Thrust style", "Thrust direction"; Q2 option A geometry inside option D; dials slip and ramp are placeholders |
| F2 fold | `_fold` (default off) | Q1 rows "Fold generations", "Fold shape"; Q2 "plain wave for folds"; size is placeholder |
| F3 west tilt | `_tilt` | Q1 row "Bed dip" (under 45 deg); sweep 10/25/40 per the author |
| Inverse lookup (tilt, fold, thrusts) | `inverse`, `lookup` | Q2 option D "undo tilt, undo folds, undo each thrust slip, read the stratigraphic height" |

No rule missing.

### Checks run

- `Tools/.venv/Scripts/python.exe -m pytest Tools/forces/tests -q`: `14 passed in 0.17s`.
- Req 3: round trip for 1000 seeded points (numpy seed 1234) in each of 13 cases (3 dips x 4 thrust counts, plus fold on, dip 25, 3 thrusts): max height error under 1 m and package index matches.
- Req 4: dip 0, 1 thrust, vertical line at x = 2500 m: horizon h = 550 m is crossed twice (once in the footwall, once in the hanging wall); with 0 thrusts it is crossed once. The repeat is a slice inside Red Man Bluff, so the package colour shows as a thicker band, not a repeated colour sequence; the 250 m dark bands show the repeat.
- Req 1: checked the render of `forces_dip25_480.jpg`, `forces_dip40_480.jpg` and `forces_fold_dip25_480.jpg`: after fixing a cut-off footnote, labels are not overlapping and are readable at 480 px. `forces_dip10_480.jpg` I did not open (same layout). JPEGs are quality 50 because the image-read hook caps files at 60 KB. Whether the pictures look right is the author's call.
- Not verified: that the shapes match real Grampians structure (design is mine, per the research doc); thickness membership against the thesis itself.
- Req 6 open: the author judges the pictures.

## Test (orchestrator, 2026-11-19): waiting on the author's look

- Req 1 pass: 4 contact sheets, 13 cases, each labelled with dials and placeholders; I checked the renders of dip 10 and dip 25 (480 px).
- Req 2 pass: trace table covers B1, F1, F2, F3 and the lookup.
- Req 3 and 4 pass: `pytest Tools/forces/tests -q` re-run by me: `14 passed in 0.18s`.
- Req 5 pass (same run).
- Req 6 open: the author's look.

Two findings for the author (not failures of the card):
1. Each thrust's 500 m ramp rise (builder's placeholder) stays inside one package, so a repeat is a thicker band of the same rock, not a repeated hard-soft pair. The thesis (3.2.1) says Major Mitchell and Silverband both repeat above the Salamis Fault, so the ramp should cross a package contact.
2. The mid-depth map is stripes only, because the section is extruded along strike with nothing varying along it. With 2 or 3 thrusts at dip 10 it is all one rock.

## Re-test after revision (orchestrator, 2026-11-19)

`pytest Tools/forces/tests -q`: `14 passed in 0.18s`. Checked the dip 25 render: each thrust now repeats the Red Man Bluff-Silverband contact; the mid-depth map shows alternating hard and soft stripes (2 repeats with 2 thrusts). Req 1-5 pass; req 6 (the author's look at the cross-sections) open.

## Author sign-off (2026-11-19)

Author: "the pictures look good". Req 6 passes; card verified by the orchestrator.
