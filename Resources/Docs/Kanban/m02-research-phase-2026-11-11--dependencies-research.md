---
id: "m02-research-phase-2026-11-11--dependencies-research"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vg"
---
# Dependencies research

Blocked by: cards 1 to 6 of M02 (all `ready-to-test` or `verified`)

Decide which extra dependencies the project needs and how they are used: the offline toolchain that reduces DEM and EVC data to rule numbers (for example Python GIS libraries or QGIS), plugins deferred in `pcg-install` (PCGFastGeoInterop and others), and anything the other M02 research docs flag. Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--dependencies-research.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines. Expected: present.
2. **Inputs read.** Check: the doc lists the six M02 research docs it drew from and the dependencies each one flagged. Expected: every flagged dependency is accepted, rejected or deferred, with a reason.
3. **Dependency table.** Check: one row per dependency (purpose, licence, free or open source, editor-only or ships, install method, which milestone needs it). Expected: same columns; licences cited from the owner's page.
4. **Install checks.** Check: each recommended dependency has a check for "installed and working". Expected: command or action plus expected result.
5. **Rule.** Check: nothing recommended breaks the brief's "free or open source" rule or ships an editor-only plugin. Expected: confirmed per row.
6. **Open questions.** Check: listed as placeholders. Expected: none guessed. Items for the author's grill before card 8 are listed separately.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes

Done 2026-11-13 by a research agent.

- Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--dependencies-research.md`: summary, Mermaid feed diagram, per-doc flag list, accepted table with install checks, rejected/deferred table, Option A impact, grill questions, open questions.
- Read the six M02 docs, Brief, Scope, Plan, Glossary, pcg-install and CLAUDE.md in full. Fetched licences from owner pages for GDAL, rasterio, numpy, geopandas, scipy, Landlab, Python, QGIS, fastscapelib. Checked locally: Python 3.14.0 present; rasterio, GDAL and QGIS are not installed.
- Not verified: rasterio and geopandas wheels on Python 3.14; Unreal engine plugin licence (EULA page returned 403); licences and module types of the deferred interop plugins; FastNoiseLite, Schott, runevision, Poly Haven licences are second-hand from earlier docs. No install check was run.
- Requirements believed to pass: 1, 2, 3, 4 (checks written, not executed), 5, 6.
