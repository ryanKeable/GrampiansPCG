---
id: "m02-research-phase-2026-11-11--evc-species-tiers"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-17T00:00:00.000Z"
modified: "2026-11-17T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vk"
---
# EVC species tiers (big / medium / small)

Blocked by: none (reads the [topography and biomes research](../Research/m02-research-phase-2026-11-11--grampians-topography-biomes.md); card 2 is `ready-to-test`, enough to start)

Classify the plants of each Grampians EVC (Ecological Vegetation Class, Victoria's named plant community) into three size layers, **big / medium / small**, so M06 scatter has a species list per biome and nobody guesses later. Method comes from the [Aziel Arts video research](../Research/youtube-HXJehWw4bYc-biome-layering-research.md) (section 2). Author decision (2026-11-17): the more classification the project has up front, the less guesswork later.

Output: `Resources/Docs/Research/m02-research-phase-2026-11-11--evc-species-tiers.md`.

## Scope

- **Which EVCs:** start with the two largest in the topography doc (sandy heath, heathy woodland), then the rest of its EVC table. The 4 x 4 km window is now chosen (A, Mount William ridge, author, 2026-11-17), so limit to that window's EVCs and say so. If not, cover the topography doc's main EVCs and mark the rest as gaps.
- **Layers:** big (trees, large shrubs, large rocks; about 3 types), medium (shrubs, ferns, grass trees; 3 to 5 types), small (ground cover, litter, small rocks). Counts are targets from the video, not rules; record what the EVC actually has.
- **Per species row:** common name, scientific name, layer, which EVC(s) it appears in, where it sits (elevation band, slope, soil or wetness if the sources say), and the source.
- **Also classify rock** for the cliff and scree layers, using the rock kinds from the geology card's table.
- **Free or open data only.** Prefer VicFlora, DataVic EVC benchmarks, Parks Victoria, Atlas of Living Australia (check each licence). Do not guess a licence; unknown = noted `unverified`.
- **Out of scope:** picking meshes or assets (M06), reference photos (done in the reference-images card), building PCG graphs.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines. Expected: present.
2. **Coverage.** Check: every EVC in the scope above has a table with big, medium and small rows, or a listed gap with the reason. Expected: no EVC silently missing.
3. **Row completeness.** Check: every species row has common name, scientific name, layer, EVC, placement info (or "not stated") and a source. Expected: no empty cell without "not stated".
4. **Sources and licences.** Check: each source named has its licence; none guessed. Expected: free or open only; unknowns marked `unverified`.
5. **Layer rule.** Check: the doc states how a species was put in big, medium or small (height ranges or a stated rule). Expected: one rule, applied to every row.
6. **Rock layer.** Check: scree and cliff rock kinds are listed and tied to the geology card's rock table. Expected: present or gap listed.
7. **Picture.** Check: a Mermaid tree (EVC, then layer, then species) for at least one EVC, and a table for the rest. Expected: present.
8. **Hand-off.** Check: closing section says how M06 would consume the table (one row to one scatter layer) and what the rule table in `Plan.md` still needs. Expected: a recommendation flagged for the author; no edit to `Plan.md`.
9. **Open questions.** Check: gaps and unknowns listed as placeholders. Expected: none guessed.

**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. Main body about one page; detail tight below the summary. Mark anything about the Grampians you did not research `unverified`.

## Notes

- Run as a sonnet subagent with the `research` skill. Pass the video research doc and the topography doc in the brief; the agent works from the brief and flags gaps.
- Possible follow-up (not part of this card): a `tier` column in `Resources/References/INDEX.md` for wide/medium/close. The author chose the species table first.

## Build notes

Doc: `Resources/Docs/Research/m02-research-phase-2026-11-11--evc-species-tiers.md`. Species came from the 2004 DSE Greater Grampians EVC benchmark PDF (Wayback copy, text extracted with pdftotext), parsed by a script into one table per EVC; layer is set by one rule on the benchmark's life-form label. At the time the 4 x 4 km window was not chosen (searched cards, Plan.md and the topography doc), so all 19 EVCs of the topography table were covered.

| Req | Result | Evidence |
|---|---|---|
| 1 Doc and summary | pass | Doc exists; 9-bullet plain-language summary at top |
| 2 Coverage | pass | All 19 EVCs of the topography table have a table (48, 6, 20, 28, 192, 193, 22, 709, 8, 184, 19, 285, 3, 882, 704, 710, 30, 23, 37). 8 of them (6, 28, 192, 193, 8, 184, 19, 710) have no big species in the source; flagged in the table and rule note, not hidden. About 30 plains/wetland EVCs listed as a gap with the reason |
| 3 Row completeness | pass | 522 rows, every cell filled; "Where" is "as EVC" (soil/landform per EVC; species-level placement and elevation stated as not stated) |
| 4 Sources and licences | partial, flagged | Licence recorded per source. Main source (benchmark) is NOT open (non-commercial only), so it breaks "free or open only"; raised as the first open question. VicFlora text CC BY 4.0 (per its copyright page). ALA and a DataVic benchmark dataset not used, marked `unverified` |
| 5 Layer rule | pass | Section 1: one rule on the benchmark life-form label, applied by script to every row. Metre cut-offs `unverified` |
| 6 Rock layer | pass with gaps | Section 5 ties cliff and scree rock kinds to the geology table; mudstone, feldspar sandstone and conglomerate listed as gaps; sizes in metres not stated |
| 7 Picture | pass | Mermaid tree for EVC 48 (EVC, layer, species); tables for all the rest |
| 8 Hand-off | pass | Section 8: one (EVC, layer) to one scatter layer, plus what the Plan.md rule table still needs; Plan.md not edited |
| 9 Open questions | pass | Section 9 lists gaps as placeholders |

Unverified: benchmark height definitions, meaning of its r/R/v marks, elevation bands per EVC, whether the Wayback copy equals the current DEECA file. I did not view the doc rendered in a Markdown preview.

Resolved 2026-11-17: the author chose window A (Mount William ridge) and accepted the benchmark's non-commercial-only licence (personal research project, nothing ships).
