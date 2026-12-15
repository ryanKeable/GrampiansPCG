---
id: "m06-seeded-terrain-2026-11-11--made-detail"
status: "backlog"
priority: "high"
assignee: null
epic: "m06-seeded-terrain-2026-11-11"
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-14T00:00:00.000Z"
completedAt: null
labels: ["m05", "wayfinder:grilling"]
judge: "author"
order: "b1c"
---
# M05 step 3 - Detail below 10 m on the 1 km Patch (made, not measured)

Blocked by: [Condensed Seeds](done/m05-patch-1km-2026-12-14--condense-seeds.md)

**Status: backlog; five parts proposed, not yet confirmed. Moved to [M06](m06-seeded-terrain-2026-11-11.md) when M05 closed (2026-12-15, the author: "A").** Was step 3 of [M05 - 1 km Patch](done/m05-patch-1km-2026-12-14.md); starts after step 2 (condensed Seeds). The author: "we haven't solved condensing seeds yet and that must come first prior to inventing detail".

## The author's words (2026-12-14)
"We will have to invent detail now. This will have to go into a new card prior to working on m05"

## Why
No public 1 m LiDAR covers C3 (`Resources/Docs/Research/patch-1km-2026-12-14--condensing-c3.md`, Q5). At 10 m cells, 1 km is 100 x 100 points, faceted underfoot.

## Five parts (proposed; the author confirms or edits)
- **Goal:** add made detail below 10 m to the condensed C3 and to generated 1 km Patches, so the ground reads as rock and soil at walking height while the 10 m forms stay as they are.
- **Done:** _proposed:_ the author walks the 1 km Patch with and without detail and signs that the detail reads as Grampians ground; the 10 m forms are unchanged (detail averaged back to 10 m matches the input).
- **Don't touch:** _proposed:_ the 10 m forms and the decisions on `m05-patch-1km-2026-12-14--condense-c3`; vegetation and scatter (M08); materials beyond what judging the ground needs.
- **Proof:** _proposed:_ an eye-height screenshot pair (same spot, with and without) on the ridge, the scarp, the apron and the floor; the 10 m check above.
- **Where seen:** _missing:_ a reference picture of Grampians ground close up (scarp, apron, floor) to judge the made detail against.

## From the 1 m exemplars research (proposed 2026-12-15, the author: "A")
Source: `Resources/Docs/Research/m05-patch-1km-2026-12-14--1m-exemplars.md` ([card](backlog-research-1m-exemplars-2026-12-15.md)).
- **Method:** example-based amplification (Guérin et al. 2016, MIT code) on the 10 m Patch, with an open sandstone 1 m exemplar. Cliffs stay with rock meshes (Mesh Terrain and PCG, a future milestone): the paper says it "cannot handle terrains with cliffs or overhangs".
- **Where seen:** Capitol Reef, Utah (tilted hard and soft layers) for the slope; Blue Mountains and Stanage Edge for cliff bands. Still missing: a close-up photo of Grampians ground.
- **Grading:** slope, gully spacing and relief per 100 m measured on the exemplar, as numbers to check the made detail against.
- **Weak:** Capitol Reef is bare desert ground; the walk test's ground is a vegetated west-facing slope. Whether Guérin's MATLAB code runs in Octave is `unverified`.

## Risks
- Made detail is where M03N failed (combs of gullies, banding, regular sines). Its send-backs are the list to check against.
