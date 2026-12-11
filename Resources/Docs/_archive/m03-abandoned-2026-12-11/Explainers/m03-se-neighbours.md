# What the south-east of C3 really is: the foot of the next range (2026-11-30)

> **Read with ticket 02 (2026-12-11, clean-harness ticket 20).** The rule here (a shape from a neighbour cell is built off the Patch) still holds, but 02 found the "rounded hill" wording wrong on the DEM. Use the keeps list in `.scratch/clean-harness/assets/02-objective.md`.

**Summary.** The author pointed out that C3's SE slopes belong to ranges in the neighbouring cells, so the SE was read again with the cells around C3 in view (plain hillshade from the Vicmap 10 m DEM, no overlays). Reading by eye: the SE is not a landform of its own. It is the ragged western foot of a big range east of C3 (the Mount William Range, per the research doc, `unverified` name). That range's body rises east to ~1100 m; long spurs run west and south-west off it, down to the flat valley floor, and only their tips cross into C3, at the SE corner. A southern lobe of the same range sits just south of C3. Between the main ridge and that range is a broad flat floor running NNE. On the floor, near the range's edge, sits one rounded hill. The generator gets all of this wrong in kind: it builds a ramp in every row, NW-SE stripes and ramp-shaped outlier hills, inside the Patch.

![C3 and its east and south neighbours, annotated](../Visuals/m03-se/neighbours/se_east_south_annotated.jpg)

Unannotated: [3x3 cells](../Visuals/m03-se/neighbours/ring_3x3.jpg), [east and south, 25 m contours](../Visuals/m03-se/neighbours/se_east_south.jpg). Script: `Visuals/m03-se/neighbours/neighbours.py`.

## What each number shows
1. **Main ridge:** the Patch's crest and its east cliff.
2. **Flat valley floor:** broad (~1.5-2 km), runs NNE and carries on north and south of C3.
3. **The one rounded hill:** on the floor, near the range's edge (C3 ~3650 E, 2010 N).
4. **Eastern range body:** a separate range, rising east to ~1100 m, mostly outside C3.
5. **Its spurs:** ridges a few hundred metres wide with V valleys between, running W/SW down to the floor. Their tips are what climbs out of C3's SE corner.
6. **Southern lobe:** more of the eastern range, just south of C3.

Positions are read by eye: `unverified` to ±200 m.

## So what for the Patch
- **Feature:** the SE corner is spur tips of a range beyond the edge, not a hill block inside the Patch. **Rule it suggests:** model an east range off the Patch's east/south-east edge (body rising east, spurs running down W/SW with valleys between), and let the Patch show only its tips. The floor stays flat out towards the east edge elsewhere.
- **Feature:** one rounded hill on the floor. **Rule:** one Seed-placed rounded hill near the range's edge, not 1-2 ramp-shaped cuestas.
- **Replaces:** the east upland ramp (in every row), the NW-SE SE stripes, and the cuesta outliers.
- Open: whether spur tips also enter along the east edge further north (a few small hills sit just outside C3's east edge at ~3 km N).
