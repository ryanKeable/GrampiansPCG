---
id: "m05-patch-1km-2026-12-14--condense-seeds"
status: "backlog"
priority: "high"
assignee: null
epic: "m05-patch-1km-2026-12-14"
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-15T00:00:00.000Z"
completedAt: null
labels: ["m05", "wayfinder:grilling"]
judge: "author"
order: "b1b"
---
# M05 step 2 - Condensed Seeds: new 1 km Patches from the condensed C3

Blocked by: none. Was [Condensed C3](m05-patch-1km-2026-12-14--condense-c3.md), replaced as the reference by the west-face ground (map fog item 10, 2026-12-15).

**Status: five parts confirmed (the author 2026-12-15: "yes run it in a new session"); next, the go-ahead plan in a fresh session. Open: the `method-objective.md` wording (ask first).** Step 2 of [M05 - 1 km Patch](m05-patch-1km-2026-12-14.md).

## The author's words (2026-12-14)
- "Ultimately we need to generate our own patches based of our condensed c3."
- "we haven't solved condensing seeds yet and that must come first prior to inventing detail"

## Input from the walk test (2026-12-15)
The author, closing [km ridges and gullies](done/backlog-km-ridges-gullies-2026-12-15.md): "we have now found something we think is usable and know that we need to modify it. The next step is to generate seeded versions again." Usable ground: the range's west face (spurs and gullies onto a floor), example `L_WalkFace1Dial`; modified by the gully-depth dial (`Tools/c3patch/gully_dial.py`), whose twin-channel fault is to be fixed when it goes into the generator. Summary on the [M05 map](m05-patch-1km-2026-12-14.md), "Walk test results". Whether this replaces the condensed C3 as the reference is the map's fog item 10.

## The author's words (2026-12-15)
"Try C with everything we have learened to day including why quiliting real pieces solve a problem. if it fails we will go back to A" (C: grow the ground by uplift and erosion from seeded noise; A: quilt real face-area pieces). Decisions behind it: the map's grill log, Q1-Q10.

## Why quilting real pieces solves a problem (what C must match)
- Quilted real ground carries real spur spacing, gully texture and drainage for free; a simulation from noise has to earn them.
- PTRM (2019) found synthetic terrain lacks the valleys, ridges and hollows real terrain has (`Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md:11`); M03N's made ground failed with combs of gullies and banding (made-detail card, Risks).
- So C is graded on the same measures against real face ground; if it misses them, go back to A.

## Five parts (confirmed by the author 2026-12-15: "yes")
- **Goal:** a Seed gives a new 1 km Patch of west-face ground (spurs and gullies onto a valley floor), grown by uplift and erosion from seeded noise (Landlab, already in `Tools/.venv`), then the dials in order: relief (height above the floor x dial), creek beds (start at a draining-area threshold, one V deepening downhill), valley (main floor found by MRVBF and widened; fill buries soft spur ends and laps against steep ones). Writes height plus rock, fill and creek-bed maps, slope and draining area.
- **Done:** the author walks a Seed in Unreal and says it reads like the face ground and has enough to explore; `L_WalkFace1Dial` is the bar.
- **Don't touch:** `c3patch.py` and `out/r2/`, `condense.py`, `gully_dial.py` and `L_WalkFace1Dial` (kept example), M04's window, detail below 10 m (card 3: the finer-grid creek cut from Q6 lands there).
- **Proof:** three Seeds beside face pick 1: hillshade, an east-west profile, and the measures quilting gets for free (spur count and spacing, gully depth, slope spread, ridge/valley/hollow shares); one Seed walked in a plain mesh level. Fail on those measures after the try limit: back to A.
- **Where seen:** face pick 1 (DEM r2875 c2745) and the author's second picture (km east 26-32, north 16-24). Needs `method-objective.md` to name this ground instead of C3/C5 (the author's page; the author gives the wording).
