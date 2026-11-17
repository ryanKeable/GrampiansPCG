---
id: "m02-research-phase-2026-11-11--grampians-topography-biomes"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vb"
---
# Grampians topography and biomes

Blocked by: none

Research the Grampians' topography (elevation range, landforms, slopes, drainage), environment (climate, rainfall, fire) and biome classes (bioregion, Ecological Vegetation Classes, EVCs). Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-topography-biomes.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines. Expected: present.
2. **Topography.** Check: the doc gives elevation range, typical slopes, landform types (ridges, escarpments, valleys, plateaus) and drainage pattern, each with a number and a source where one exists. Expected: a labelled sketch or table, with scale comparisons the author can imagine.
3. **Biomes.** Check: the doc lists the main EVCs and the bioregion, and ties each to elevation, slope, soil or rock where sources allow. Expected: a table, one row per EVC, same columns; unconfirmed links marked `unverified`.
4. **Candidate windows.** Check: the doc proposes 2 or 3 candidate 4×4 km windows of the range with centre coordinates, why each is typical, and its elevation range. Expected: the author can pick one. The agent does not pick.
5. **Citations and licences.** Check: every claim has a source and every source its licence. Expected: free or open source only.
6. **So what for the Patch.** Check: closing section. Expected: terrain features and candidate scatter rules, no uncited numbers.
7. **Open questions.** Check: listed as placeholders. Expected: none guessed.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes

**What I did.** Read the project docs and the card. Researched with web fetches. Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-topography-biomes.md` and one SVG, `Resources/Docs/Visuals/grampians-elevation-biomes.svg` (render checked for overlaps; no look-and-feel judgement).

**Key sources.** VRO archived soil-landform pages (CC BY 4.0 AU) for slopes, elevation, rainfall and EVC shares; the 2004 DSE EVC benchmarks (via Wayback, because environment.vic.gov.au returns 403); VicFlora; Wikipedia (CC BY-SA); Kerr and Gully 2023.

**Window numbers.** Sampled from SRTM 30 m via the opentopodata public API at 100 m spacing. These are rough, not Vicmap 10 m.

**Not verified.** Bureau of Meteorology tables (blocked), Halls Gap rainfall, 2006 fire area (two sources disagree), exact EVC elevation bands, window landmark names, SRTM licence, VicFlora licence, the DataVic EVC layer. The DSE benchmark text is non-commercial only, so it is a facts-only source and breaks the free-or-open rule if reused.

**Requirements I believe pass.** 1 (summary), 2 (tables, scale comparisons), 3 (EVC table, unconfirmed marked), 4 (3 windows, not chosen), 5 (sources and licences, with the caveats above), 6, 7. Req 5 is partly open: B, E, G licences are not free-or-open or unconfirmed.

