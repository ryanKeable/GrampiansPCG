---
id: "m02-research-phase-2026-11-11--grampians-geology"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Va"
---
# Grampians geology and formation

Blocked by: none

Research how the Grampians' geology and landforms formed over time: tectonics, sediment deposition, folding and tilting, magma and volcanic activity, rock varieties, and river, water and wind erosion. Input for M03's rules. Start from the author's PDF `Resources/Docs/GrampiansGeology/grampians ranges ls.pdf` (if the PDF cannot be read, say so and use web sources). Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines (what we found, what it means for the Patch). Expected: present, no C++ or equations.
2. **Formation sequence.** Check: read the doc and the Explainer in `Resources/Docs/Explainers/`. Expected: a numbered stage list with rough dates, a Mermaid timeline, and each stage says what changed (tectonics, deposition, folding/tilting, igneous activity, erosion by river, water and wind).
3. **Rock varieties.** Check: the doc has a table of the main rock types (kind, how formed, how it weathers, landform it makes, where in the range). Expected: one row per kind, same columns.
4. **Citations.** Check: each factual claim has a source (geoscience or government where possible). Expected: no uncited claim; anything not confirmed is marked `unverified`.
5. **Licences.** Check: every source and image names its licence. Expected: free or open source only, per the brief.
6. **So what for the Patch.** Check: the closing section. Expected: for each formation process, the terrain feature it explains and the candidate generation rule (no rule numbers without a citation).
7. **Open questions.** Check: listed as placeholders. Expected: none guessed.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes

- Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md` and `Resources/Docs/Explainers/grampians-formation.md` (Mermaid timeline and flow). New SVG `Resources/Docs/Visuals/grampians-cuesta.svg`, render-checked for overlaps only.
- The author's PDF could not be opened with the Read tool or any PDF library. I pulled its text with a small script and read it; I did not see its figures.
- Sources: that PDF, the DPI Victoria Wimmera geomorphology report, a Parks Victoria schools guide, two field-club notes, Wikipedia (cross-check) and one journal abstract (snippet only).
- Not verified: no Geoscience Australia or GSV page was readable; GSV Report 107 not read. Most sources state no licence in the file, so licences are marked `unverified` (req 5 is only partly met). Dip angle, band spacing and weathering rates are unmeasured. Ages disagree between sources.
- Updated 2026-11-13: folded in two OzGeology videos (sources H, I; pointers only, licence presumed standard YouTube, `unverified`). New: per-block tilt and hogbacks, scree rule rows, two new conflicts (river vs tidal, collision vs stacked slabs), Hall's Gap fault as an open question. Rock materials and veins moved to a new card, `m02-research-phase-2026-11-11--rock-materials-surface`.
- Believed to pass: 1, 2, 3, 6, 7. Weaker: 4 (some cited only to club notes) and 5 (licences unstated).
