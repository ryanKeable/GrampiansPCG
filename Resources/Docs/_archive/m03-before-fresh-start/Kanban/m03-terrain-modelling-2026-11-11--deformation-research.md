---
id: "m03-terrain-modelling-2026-11-11--deformation-research"
status: "verified"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:research"]
order: "b11r"
---
# Research: base, forces and erosion stages, traced to rules

Source: M03 reshape grill, 2026-11-19 (author, round 1 Q2 to Q4). Why: `Resources/Docs/Explainers/m03-research-to-model-drift.md`.

Owns: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md`, any new files under `Resources/References/deformation/`, this card.

## Questions

1. **Grampians, citable.** Base layers (rock types, order, thicknesses). Thrust direction, spacing and dip of thrust faults. Fold style, wavelength, axis trend, plunge. Dip angles of beds across the ranges. Timing of the old mountain belt (about 410 to 400 Ma) against today's uplift (about 12 to 6 Ma). Where today's relief comes from: the ground raised long ago, or differential erosion of deformed layers after late uplift.
2. **Geometric fold-and-thrust methods** that suit a fast, seeded generator with readable dials (for example kink-band or fault-bend folding, trishear, implicit geological modelling where the rock layer is a function of position). Open-source tools and their licences.
3. **Fast erosion and example-based options** for stage 3, including what UE 5.8 Mesh Terrain offers (check the installed engine at `C:\Program Files\UE_5.8`, or mark `unverified`).

## Test & pass requirements

1. **Summary first.** About 10 plain-language lines plus a picture where the visual rules apply. Expected: present.
2. **Trace table.** Every stage and process in the M02 geology doc and `forces-to-fields` maps to a proposed rule or a proposed omission for the author to approve. Expected: no stage missing.
3. **Citations.** Every number and Grampians fact cites a source and licence, or is marked `unverified`/`unmeasured`. Video [H] is pointer only. Expected: none uncited.
4. **Recommendation per question**, with options compared in a table. Expected: present.

## Build notes

Written 2026-11-19. Doc: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md`; source log: `Resources/References/deformation/sources.md`.

- Req 1 summary and Mermaid stage diagram: present.
- Req 2 trace table: every M02 stage, rock variety, rule row and forces-to-fields force, field, creative layer and skipped item maps to a rule (B/F/E) or a proposed OMIT for the author.
- Req 3 citations: Grampians facts come from the Cameron 2013 thesis (summary of Cayley and Taylor 1997), GSA Victoria pages and a club report; GSV Report 107 was not obtainable, so structure numbers are `unmeasured`/`unverified`. Video [H] not used.
- Req 4 recommendations: Q1 relief is differential erosion plus late modest uplift, not a raised belt; Q2 home-made inverse geometric lookup (fault-bend/kink geometry); Q3 keep the per-rock stream-power loop, Mesh Terrain brush as polish only.
- Check run: rg for unverified/unmeasured and trace coverage (see report). Status left at ready-to-test; open questions listed in the doc for the author.

## Verification

Orchestrator test, 2026-11-19. Read the output doc in full and the M02 geology doc's stages, rock varieties and "So what" rule rows (lines 18-58).

1. Pass. Summary of 8 bullets, plain language, one Mermaid stage diagram with labelled arrows, simplifications stated.
2. Pass. All 8 M02 stages, all 8 rock-variety rows and all 11 M02 rule rows appear in the trace table, each mapped to a rule (B/F/E) or a proposed OMIT; forces-to-fields forces and fields also mapped. OMITs await the author.
3. Pass. Numbers and Grampians facts carry a source ID and licence status or `unverified`/`unmeasured`. Video [H] appears only as a pointer, marked `unverified`. The primary source (GSV Report 107) was not read; the doc says so.
4. Pass. Q2 and Q3 compare options in tables with one recommendation each; Q1 is a fact question answered from a cited table.

Note for the author: Q3 recommends the per-rock stream-power loop, the same kind of loop as the frozen Landlab sim. Raised in the reshape grill, round 3.
