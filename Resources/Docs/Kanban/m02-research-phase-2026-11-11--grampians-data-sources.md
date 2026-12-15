---
id: "m02-research-phase-2026-11-11--grampians-data-sources"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vc"
---
# Grampians data sources and licences

Blocked by: none

Settle the open data and licence questions in `Resources/Docs/Plan.md`, so M03 and M05 know what real data they may use. Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-data-sources.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines. Expected: present.
2. **Sources covered.** Check: the doc has a row for each of: Victorian geology maps (and recorded geoscience data such as Geoscience Australia), Geoscience Australia 5 m DEM (and Grampians coverage), ELVIS LiDAR tiles (per-tile licence), Vicmap Elevation 10 m, the EVC layer, and OpenStreetMap. Expected: one row per source with columns for format, Grampians coverage, licence, attribution string, ship or reference only.
3. **Licence evidence.** Check: each licence is quoted or linked from the data owner's own page. Expected: no licence from memory; unconfirmed ones marked `unverified`.
4. **OSM answer.** Check: the doc answers whether OSM data can be used in a shipped app under ODbL, citing the OSMF produced-work guidance, and states it is not legal advice. Expected: a yes, no or "avoid" with reasons.
5. **Attribution.** Check: exact attribution wording for each CC BY source that would ship. Expected: copied from the source record.
6. **Plan.md proposal.** Check: proposed new rows for the Real-data table and answers to the data-related open questions. Expected: proposed only. The agent does not edit `Plan.md`.
7. **Open questions.** Check: listed as placeholders. Expected: none guessed.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes
- Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-data-sources.md`: summary, Mermaid diagram, sources table (6 rows plus geology), OSM answer (avoid, not legal advice), draft credit text, proposed Plan.md/GLOSSARY edits, open questions.
- Read only owner pages (DataVic, Vicmap metashare, GA ecat, OSM/OSMF, creativecommons.org). No data downloaded.
- Not verified: GA 5 m citation string came from the Google Earth Engine page (owner data.gov.au page was blocked); Land Vic page, GA copyright page and ELVIS returned 403 or empty, so the CC BY-NC note is from a search snippet; Grampians coverage of the GA 5 m DEM and the geology layer; licence of the 2022 Grampians LiDAR tiles; geology layer licence conflict; EVC attribution wording is proposed, not quoted.
- Requirements believed passing: 1, 2, 4, 6, 7. Partial: 3 (unconfirmed ones marked `unverified`), 5 (exact wording exists for Vicmap 10 m, geology and GA only; EVC proposed).
