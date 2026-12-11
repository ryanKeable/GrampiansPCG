# Geology spec for the M03 generator

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

One page, distilled 2026-11-23 from `Resources/Schemas/landforms/elements.md`, the M02 geology research (`Research/m02-research-phase-2026-11-11--grampians-geology.md`) and the erodibility research (`Research/m03-terrain-modelling-2026-11-11--sandstone-erodibility-k.md`). Open the full research only to check a specific fact. Geology is a source of ideas, not a test (author, 2026-11-21): every number below may be fitted to C3, and the fit is logged in the M03 card's Build notes.

## Summary

- The Patch shows a small piece of one cuesta: hard quartz sandstone layers over soft mudstone, tilted west, worn down by rivers.
- A **cuesta** is a ridge with a steep face on one side (the scarp, east in C3) and a gentle slope that follows the tilted layers on the other (the dip slope, west).
- The generator needs four things from geology: which way the layers tilt, how thick hard and soft layers are, how much harder the hard rock is, and where it is cracked (joints and faults).
- Everything else in the research (ages, granite, volcanoes, wind, sea) does not change a landform inside a 4 km window and is left out.
- Most numbers are field notes or low-confidence estimates, so they are ranges for the search, not targets.

## Rock units (top of the pile first)

| Unit | Rock | Role in the generator | Thickness | Confidence |
|---|---|---|---|---|
| Mt Difficult Subgroup | Quartz sandstone, very hard, splits on joints | Hard layers: crest, cliff band, tors | ~150 m beds | `unverified` (field-trip notes) |
| Silverband Formation | Red mudstone and siltstone, soft | Soft layers: valleys, scarp foot | ~750 m | `unverified` (field-trip notes) |
| Red Man Bluff Subgroup | Muddier sandstone, softer than quartz sandstone | Not modelled separately (below the Patch's relief) | part of 3.7 km pile | sources disagree on rock type |
| Loose sand and gravel | Washed off the ranges | Apron and flat floor (stages 4b and 5) | 20-50 m fans | published, licence not stated |

## Structure

| Property | Value for the generator | Source and confidence |
|---|---|---|
| Dip direction | West (layers rise to the east, so the scarp faces east) | M02 geology [B][C]; C3 agrees |
| Dip angle | 5-20 deg range; start near 10 deg. No source measures it, so fit it to C3's west-facing slope | not measured; take from the DEM |
| Strike | Near north-south, bending SSW through C3 (about 15 deg in the north) | C3 ring survey (`c3-features.md`) |
| Plunge | Crest falls south about 100 m/km in C3 | DEM (`c3-features.md` form 1) |
| Fault blocks | Tilt changes block to block; some near-vertical hogbacks | OzGeology video, pointer only, `unverified` |
| Joints | Sets that crack the sandstone into blocks; spacing 100-300 m at the C3 tors (from the tor size) | tor size from the DEM; joint sets themselves `unverified` |

## Erodibility (stream-power K, m = 0.5, n = 1)

| Dial | Range for the search | Confidence |
|---|---|---|
| Hard/soft K ratio | about 30 (10-200) | medium on "tens", low on the value |
| Soft K | 3e-7 (5e-8 to 3e-6) per year, at real time scales | low (two estimates differ 20-100x) |
| Late uplift | 100-250 m, roughly even | M02 [D], `unverified` |

The generator runs on model time, so K and uplift rate are scaled together; only their ratio to each other and the hard/soft ratio carry over. The independent review found K = 1e-5 (model units, dt 2000) cut a cuesta in 1200 steps where 1.5e-6 left a plateau.

## Processes that matter at 4 km and 10 m

1. Differential fluvial erosion of tilted hard/soft layers (makes the cuesta, valleys, crest). Stage 1 + 4.
2. Deposition from water flowing in from outside the Patch (makes the flat floor and trunk river). Stage 4b.
3. Meandering of that trunk on the floor. Stage 4c.
4. Rock fall and talus below the cliff (makes the apron). Stage 5.
5. Joint-guided erosion (tors on the north cliff, broad dip-slope hollows). Stage 3.
6. Folding and fault-block tilt (second spur line, east upland). Stage 2.

## Left out (does not change a landform the author would see in the Patch)

Ages and the order of events; granite basins and dyke or sill ledges (none in C3); volcanic arc and basalt plains (outside the ranges); wind dunes and lunettes (on the plains); the sea headland stage; fracture-surface types (a material tag, not a height); undercut ledges such as the Balconies (finer than 10 m).

## So what for the Patch

The cuesta, cliff band and crest all come from one rule: hard layers resist erosion, so where they reach the surface they stand up. Stage 1 must therefore put hard rock under the crest and cliff more often than across the Patch as a whole; the cause check measures exactly that.
