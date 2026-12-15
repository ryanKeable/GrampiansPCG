---
id: "m03-terrain-modelling-2026-11-11--landform-list"
status: "verified"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:research"]
order: "b11u"
---
# Draft landform elements list

Source: reshape grill 2026-11-19 (round 1 Q5, round 4 Q3). The list the landform schema will hold; the checker is a later card, built once stage 3 makes heights.

Blocked by: none.

Owns: `Resources/Schemas/landforms/elements.md` (new), this card.

## What it is

One row per landform element from the M02 geology "So what" rule rows and the topography doc: cuesta ridge (strike, steep east face, scarp slope, dip-slope angle), ridge-and-valley band spacing, hogback share, granite basin, notches across ridges, outwash apron (gradient up to about 5%), scree at scarp feet, streams off the dip slope. For each: the attributes, how each is measured on a heightfield, which research row it traces to, and its range source (tuning windows; check window held out). Ranges stay `unmeasured` here; measuring them is the checker card.

## Test & pass requirements

1. **Summary first** (about 10 plain lines) and a table of elements. Expected: present.
2. **Trace.** Every M02 rule row that makes a height feature maps to an element or a named omission (the round 3 Q2 omissions). Expected: none missing.
3. **Measurable.** Each attribute names a measurement a script can make on a 10 m heightfield. Expected: no attribute without one.
4. **No invented ranges.** Every range is `unmeasured` or cites a source. Expected: true.

## Build notes

Written 2026-11-19 by a research agent (sonnet). Output: `Resources/Schemas/landforms/elements.md`.

- Req 1: 8-line-plus summary and element table present.
- Req 2: all 11 M02 geology "So what" rows (G1-G11) and 7 topography landform rows (T1-T7) in the trace tables. Mapped to E1-E8 or to round 3 Q2 omissions (G3, G10, G11, plus ledge lines in G7). Not fully mapped: T7 plateau (no element, not an approved omission); domes (part of G4); Balconies ledges (part of G5). Raised as open questions for the author.
- Req 3: every attribute names a measurement. Reused from `Tools/dem_stats.py`: Horn slope, ridge spacing, drainage density, relief, hypsometry, over-45-degree share. Marked **new** where no code exists. One attribute (fan thickness) is marked not checkable on a surface heightfield.
- Revision 2026-11-19 (author rulings): added E9 broad high ground (T7, G4 domes); omitted rock-fall ledges by name; dropped fan thickness from E6. All G and T rows now mapped.
- Req 4: every range is `unmeasured`; published M02 figures appear only as context with source and "licence not stated".
- Check run: `rg -n "unmeasured"` on the file (below). Not verified: that each new measure is practical on a 10 m grid; no code written.

## Test (orchestrator, 2026-11-19): waiting on the author

Read `Resources/Schemas/landforms/elements.md` in full.

1. Pass. Summary of 8 bullets, element table, Mermaid with labelled arrows.
2. **Open.** All 11 M02 geology rows and 7 topography rows are traced, but three parts have no element or approved omission: plateau (T7), domes (part of G4), Balconies-style rock-fall ledges (part of G5). Needs the author's ruling.
3. **Open.** One attribute (E6 fan thickness) has no heightfield measurement; listed "not checkable". Keep or drop is the author's call.
4. Pass. Every range is `unmeasured`; published figures are context only, with source and licence status.

Stays `ready-to-test` until the author rules on 2 and 3.

## Re-test (orchestrator, 2026-11-19): verified

Author rulings applied (E9 broad high ground; rock-fall ledges omitted by name; fan thickness dropped). Checks: all 18 trace rows (G1-G11, T1-T7) present, none "Unmapped"; 30 "unmeasured" mentions; every element row has a measurement. E9 rows moved after E8 (ordering only). Req 1-4 pass.
