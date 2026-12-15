# Journal: M02 Research phase

One Journal entry per verified card (newest last), then the Milestone's Autopsy at close. Process: `PROCESS.md`. Entry layout: `TEMPLATE.md`.

## Entries

### Planning-session decisions, 2026-11-17 (`m02-research-phase-2026-11-11`)

Recorded: 2026-11-17 · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11.md` · **Not a verified-card entry.** Written at the author's request ("important decisions have been made in this session, with clear thought and intent from me. Notarize them in a journal entry") to fix the decisions before the cards are verified. The `journal` skill normally drafts only for `verified` cards; this is an authorised exception.

#### What was done

All 11 child cards of M02 were `ready-to-test` by the end of the session; none was set to `verified` [E1][E2]. The install card (`...--install-dependencies`) was grilled with the author, then built: a git-ignored Python 3.14.0 venv in `Tools/.venv/` holds rasterio 1.5.2 (GDAL 3.12.2), numpy 2.5.5, geopandas 1.2.0 and Landlab 2.11.0, each import-checked, and QGIS 4.2.3 was installed through winget [E2][E5]. QGIS was not opened, so its "shows a hillshade" check is not run [E2]. No DEM or EVC data was downloaded [E2]. The Vicmap 10 m DEM is published through Vicmap DataShare, not a direct link, and the public ArcGIS item found for it is a shaded-relief picture service, not height values, so heights for windows A, B and C were not re-sampled [E6]. A draft of the proposed `Plan.md` changes was written; `Plan.md` and `Scope.md` were not edited [E3].

#### Decisions made and why

| Decision | Why (author's words where recorded) | Source |
|----------|-------------------------------------|--------|
| **M03 builds terrain by simulating the forces (tectonics, tilting, erosion), then calibrating against the DEM.** | "A is content that has value to other environmental artists." "Calibrating the simulation or fixing the simulation to a derived outcome based off the DEM proves our process so that has validation value." "Knowing that what our simulation does is correct, means re-shaping the inputs to differ from the DEM data provides usable outcomes too." | [E1][E4] |
| **The simulation runs offline first; running it at launch is Nice tier.** | Reason not recorded beyond: "simulation runs offline first - runtime is a nice to have." | [E1][E3][E4] |
| Rules-from-DEM-numbers (the `Plan.md` approach) is not the chosen M03 route. | The author weighed it: parameters still leave "open interpretation", and a simulation "can drift based on how we change the input parameters". The author chose the simulation anyway. | [E4] |
| Offline scripts live in `Tools/`, venv `Tools/.venv/` git-ignored, try Python 3.14 first. | Reason not recorded; the author picked the recommended option. It worked on 3.14, so no fallback was needed. | [E2][E4][E5] |
| Install QGIS. | The author first asked "what data, what is all this?" and then said yes to a map viewer for the height and plant data. No further reason recorded. | [E2][E4] |
| Install Landlab to prototype the erosion in Python. | Reason not recorded. The author picked it over "skip it, go straight to C++". | [E2][E4] |
| Biome Core stays enabled until the Stage 0 spike (M04). | Reason not recorded; the author picked the recommended option. | [E1][E4] |
| Unreal Engine's own plugins count as "free" for the brief's rule. | Reason not recorded. | [E1][E4] |
| MIT and MPL 2.0 code are both acceptable. | "Nothing ships, this is a personal research project." | [E1][E4] |
| Window: the author wants "whichever has the most dramatic rock faces, cliffs and or canyons for now". **Window A (Mount William ridge) is only the agent's provisional reading, not an author decision.** | The agent read A as steepest from 30 m satellite samples (59% steepest-tenth slope), which smooth cliffs. The 10 m DEM is meant to confirm. | [E1][E4][E7] |
| **Plan-edit grill (later in the session): the app ships baked terrain for a small fixed set of recipes; launch-time generation from a typed Seed is Nice.** First pass: Seeds 42, 1337, 2026; the HUD picks among them. | Author: "that's a start sure". Reason not recorded beyond that. | [E3][E4] |
| **Terrain C++ and PCG graphs generate terrain offline in the editor.** Python is only the prototype and stays as the reference for the C++. | Author: "python is for prototyping. We want usable C++ and PCG graphs to generate terrain offline in the editor". | [E3][E4] |
| **A landscape is a recipe: a Seed (random starting detail) plus author-set dials** (erosion amount, tectonic force and direction, rock hardness and others). The calibrated recipe is the Grampians setting. | Author, asked to define calibration: "I would assume that the variation can still define x amount of erosion OR direction/magnitude of tectonic forces and etc". Confirmed "yes". | [E3][E4] |
| Terrain C++ lives in an editor-only module. | Reason not recorded; author answered "y". | [E3][E4] |
| Vegetation stays EVC rule-based scatter, "as the first pass". | Reason not recorded. | [E3][E4] |
| Tuning data and check data are kept separate, but which statistics, areas and what tolerance are **not set yet**. | Author: "we cant set this without first knowing how we are running the simulations or what data we have to check against". | [E3][E4] |
| Add the Option B finding to `Plan.md` as a note worded "research finding, not decided". | Author: "sure". | [E3][E4] |
| "Nothing ships" covers licences only; the Windows app stays the deliverable. | Author: "y". | [E3][E4] |

#### Open at the time of writing

- **`Scope.md` and `CLAUDE.md` conflicts, resolved.** The baked-terrain decision contradicted `Scope.md` "generation runs at app launch", the Must item "seed entry", and the project `CLAUDE.md` rule that launch-time generation works in Shipping. The author approved the wording in [E3] ("yes apply the edits", 2026-11-17 [E4]) and it was applied to `Plan.md`, `Scope.md` and `CLAUDE.md`. Not committed.
- **Calibration method.** Which statistics tune, which are held back, the tolerance, the dial list and ranges, and whether scatter is baked are unset placeholders (Q-A to Q-E in [E3]).
- **"Nothing ships" vs the brief.** The author said nothing ships, while the brief's definition of done is a Windows app. Not reconciled in any file [E4][E8].
- **Independence of the check.** The author accepts calibration against the DEM as validation. The agent raised that tuning and checking on the same data is circular; a held-back area or statistic was proposed, not decided [E3][E4].
- **`Plan.md` edit not approved.** The edit is a proposal only [E3].
- **Other cards.** Ten cards await the author's ruling. Several have partial licence passes, and the reference photos were not viewed by the agent [E2][E9].

#### Evidence

- [E1] `Resources/Docs/Kanban/m02-research-phase-2026-11-11.md` (`## Decisions (author, 2026-11-17)`)
- [E2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--install-dependencies.md` (grill note, install table, `status: ready-to-test`)
- [E3] `Resources/Docs/Research/m02-plan-edit-proposal-2026-11-17.md` (proposed `Plan.md` edits, questions Q1 to Q3)
- [E4] The planning conversation of 2026-11-17: the author's grill answers and statements, quoted above. **Not a file on disk**, so a fact-checker cannot open it; the decisions in [E1] and [E2] are the written copy.
- [E5] `Tools/.venv/` and the `Tools/.venv/` line in `.gitignore` (venv created; `git check-ignore Tools/.venv/x` matched)
- [E6] DataVic API record for dataset `e28c6ecb-b2f7-4fe1-99df-e1d7e89d0dc0` (CC BY, resources link to `datashare.maps.vic.gov.au`), and ArcGIS item `ac169d7b7c4a487183bd11aae7fa17ed` (type Map Service, "Shaded_Relief"). Fetched live in the session, not saved to disk.
- [E7] `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-topography-biomes.md` (section 4, candidate windows table)
- [E8] `Resources/ProjectBrief.md` (Definition of Done: "built as a windows app")
- [E9] `Resources/References/INDEX.md` and the reference-images card Build notes (photos not viewed)

#### Fact-check

- Status: `unchecked`
- Checked by: not yet. Must be a fresh opus session that did not draft this entry.
- Unsupported claims (flagged for the author, not blocking):
  - [E4] and [E6] are not on disk. Claims resting only on them: the author's quoted words, the DataVic and ArcGIS findings.
  - Package versions and QGIS 4.2.3 come from command output in the session; the install card's table is the written copy [E2].
- Author approved wording: no

### Grampians geology and formation (`m02-research-phase-2026-11-11--grampians-geology`)

Verified: 2026-11-17 (commit date; no verification date recorded) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--grampians-geology.md`

#### Summary

- The Grampians (Gariwerd) are tilted layers of hard sandstone and soft mudstone laid down roughly 440-400 million years ago in a sinking basin [E1].
- The layers were later squashed, stacked, folded and tilted west; granite magma then pushed in [E1].
- Water wore the soft mudstone away faster than the sandstone, leaving north-south ridges with a gentle west slope and a steep east cliff (a cuesta) [E1].
- Volcanic rock exists but sits beside the ranges, not in them [E1].
- The sources disagree on the exact age, on whether the basin was tidal or river-laid, and on the cause of the tilt. The doc lists these as open, not settled [E1].
- Most sources state no licence, so licences are marked `unverified`; the card's own note says requirement 5 is only partly met [E2].
- A key source (Geoscience Australia / Geological Survey of Victoria pages, GSV Report 107) could not be read [E2].
- For the Patch: the working idea is "tilted hard and soft layers, then differential erosion". The doc gives candidate rules (lopsided ridges, alternating bands, scree, sand apron) but dip angles, band spacing and weathering rates are unmeasured [E1][E2].
- The real range is about 90 km long and the Patch is 4 km wide, so the Patch is a small piece of one ridge system [E1].
- Nothing here is decided; the rules are candidates for M03.

#### What was done

A research doc and a picture version were written: `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md` and `Resources/Docs/Explainers/grampians-formation.md`, plus a cuesta SVG `Resources/Docs/Visuals/grampians-cuesta.svg` checked for overlaps only [E2][E3]. The doc has an 8-stage formation list, a rock-variety table (8 rows), a "So what for the Patch" rule table and an open-questions list [E1]. The author's PDF could not be opened with the Read tool or a PDF library; its text was pulled with a small script and its figures were not seen [E2]. Sources used: the PDF, the DPI Victoria Wimmera geomorphology report, a Parks Victoria schools guide, two field-club notes, Wikipedia (cross-check), one journal abstract (snippet only) [E2]. On 2026-11-13 two OzGeology YouTube videos were added as pointers, and rock materials and veins moved to a separate card [E2]. The card says it believes requirements 1, 2, 3, 6, 7 pass; 4 (some claims cited only to club notes) and 5 (licences unstated) are weaker [E2].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Treat Wikipedia as the weak source and not use it to back any rule | Reason not recorded beyond the doc calling it a cross-check; it conflicts with the Cayley group on age (Devonian vs Silurian) | [E1] |
| Do not use the Parks Victoria line about the basin forming when Australia separated from Africa and Antarctica | It does not fit the Wimmera report's ~170 Ma split date | [E1] |
| Suggest quoting "about 440-400 Ma, sources disagree" | Reason: sources give four different ages. This is a suggestion; the author's choice is not recorded | [E1] |
| Move rock materials and veins to a new card | Reason not recorded | [E2] |
| Patch location left open | Doc asks the author to decide which 4x4 km part is the Patch | [E1] |

#### Evidence

- [E1] `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md` (Summary, Stages, Rock varieties, So what, Open questions, Conflicts)
- [E2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--grampians-geology.md` (`## Build notes`, `status: verified`)
- [E3] `Resources/Docs/Explainers/grampians-formation.md` and `Resources/Docs/Visuals/grampians-cuesta.svg` (exist on disk)
- [E4] Commit `e8c0fad` (2026-11-17), the only commit touching the card

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "A key source (... GSV Report 107) could not be read [E2]" : the card says no GA or GSV *page* was readable, but says only that Report 107 was "not read", not that it could not be read.
  - "The real range is about 90 km long [E1]" : the doc's summary says 85-90 km; only its Key facts say about 90 km [B]. Close, but the summary range differs.
  - "Nothing here is decided; the rules are candidates for M03." : no [E#] tag. [E1] supports it ("Every rule is a candidate for M03, not decided").
  - Decision "Patch location left open [E1]" : true of the doc, but `Plan.md:114` now records window A as chosen by the author 2026-11-17. The doc is stale on this point.
  - Verified date : no verification record in the card; its frontmatter `modified` is 2026-11-13. Confirmed `e8c0fad` is the only commit touching the card and the card is already `verified` in it, so the date is the commit date only.
  - Confirmed against sources: 8-stage list, 8-row rock table, source list, PDF extraction note, 2026-11-13 video update, req 1-3, 6, 7 believed passing and 4, 5 weaker, the three decision reasons, and that [E3] files exist.
- Author approved wording: no


### Grampians topography and biomes (`m02-research-phase-2026-11-11--grampians-topography-biomes`)

Verified: 2026-11-17 (commit date; no verification date recorded) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--grampians-topography-biomes.md`

#### Summary

- The Grampians are a row of sandstone ridges about 90 km long, north to south, highest point Mount William at 1,167 m [E1].
- Ridges stand 450-1,000 m; the steepest ground averages 45% slope (about 24 degrees); valley floors are 3-8% [E1].
- It is wet on the ridges (about 860-1,177 mm a year) and dry in summer; big fires hit in 2006, 2013-15 and 2024-25 [E1].
- Plants are grouped into EVCs (Ecological Vegetation Classes, Victoria's named plant communities); about 50 are listed for the Greater Grampians bioregion [E1].
- The doc gives a table of 19 main EVCs. Most have no stated elevation band, so elevation cut-offs are `unverified` [E1].
- Three candidate 4x4 km windows (A: Mount William ridge, B: west of Halls Gap, C: southern massif) were proposed and the agent did not choose one [E1].
- Window numbers come from a rough 30 m satellite height map sampled every 100 m, not Vicmap 10 m, and likely understate slope [E1][E2].
- Several sources disagree (Halls Gap rainfall, 2006 fire area) and one key plant source is non-commercial only, so it is facts-only [E1][E2].
- For the Patch: a lopsided ridge with scree, a sand apron and branching streams (~1.1 km of stream per km2), plus candidate plant-scatter rules to check against the EVC layer [E1].
- Window A was later named as the provisional choice by the parent card; not final [E3].

#### What was done

A research doc `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-topography-biomes.md` and an SVG `Resources/Docs/Visuals/grampians-elevation-biomes.svg` were written (render checked for overlaps only) [E1][E2]. Key sources: archived Victorian Resources Online soil-landform pages (CC BY 4.0 AU), the 2004 DSE EVC benchmarks read via Wayback (environment.vic.gov.au returned 403), VicFlora, Wikipedia (CC BY-SA), Kerr and Gully 2023 [E2]. Window numbers were sampled from SRTM 30 m through the opentopodata public API at 100 m spacing [E2]. Not verified per the card: Bureau of Meteorology tables, Halls Gap rainfall, the 2006 fire area, exact EVC elevation bands, window landmark names, the SRTM and VicFlora licences, and the DataVic EVC layer [E2]. The card says requirement 5 is partly open because the DSE benchmark text is non-commercial only [E2]. The doc itself flags that [D] has no row in its source table while section 2 cites it for fires [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Propose three windows and do not pick one | Card requirement 4: "the author can pick one. The agent does not pick." | [E2] |
| Use DSE EVC benchmarks for facts only, never ship or copy | Text allows non-commercial use only; reuse would break the free-or-open rule | [E1][E2] |
| Use SRTM 30 m for the window numbers | Reason not recorded beyond the card calling them "rough, not Vicmap 10 m"; Vicmap 10 m was not obtained | [E2] |
| Window A is provisional, not final | Author decision 2026-11-17: "provisionally A (Mount William ridge), not final. The 10 m DEM should check the cliffs first" | [E3] |

#### Evidence

- [E1] `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-topography-biomes.md` (Summary, sections 1-7)
- [E2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--grampians-topography-biomes.md` (`## Build notes`, `status: verified`)
- [E3] `Resources/Docs/Kanban/m02-research-phase-2026-11-11.md` (`## Decisions (author, 2026-11-17)`)
- [E4] `Resources/Docs/Visuals/grampians-elevation-biomes.svg` (exists on disk)
- [E5] Commit `e8c0fad` (2026-11-17), the only commit touching the card

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "The doc itself flags that [D] has no row in its source table while section 2 cites it for fires [E1]" : wrong. The doc says [D] has no row in the section 5 table and that section 2 cites **[G]**, not [D], for those fires.
  - "Window A was later named as the provisional choice by the parent card; not final [E3]" and the decision row "Window A is provisional, not final" : [E3] does say this, but `Plan.md:114`, the install card Build notes (line 29) and the `e8c0fad` commit message all say the author **chose** A on 2026-11-17 from 10 m Vicmap measurements. The parent card line is stale; the entry gives only the stale state.
  - Decision "Use SRTM 30 m ... Vicmap 10 m was not obtained [E2]" : the card does not say Vicmap was not obtained; it says only "rough, not Vicmap 10 m". This is an inference.
  - Verified date : no verification record in the card (frontmatter `modified` 2026-11-13); commit date only. `e8c0fad` confirmed as the only commit, card already `verified` in it.
  - Confirmed against sources: 90 km, 1,167 m, 450-1,000 m, 45% (about 24 degrees), 3-8% valley floors, 860-1,177 mm, fire years, about 50 EVCs, 19 EVC rows, windows A/B/C not chosen, SRTM 30 m at 100 m spacing, 1.1 km per km2, the DSE non-commercial terms, the not-verified list, and that [E4] exists.
- Author approved wording: no


### Grampians data sources and licences (`m02-research-phase-2026-11-11--grampians-data-sources`)

Verified: 2026-11-17 (commit date; no verification date recorded) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--grampians-data-sources.md`

#### Summary

- Every Victorian dataset wanted is listed as CC BY 4.0 on DataVic (a licence that allows reuse if you credit the owner, link the licence and say what changed) [E1].
- The two already planned, the Vicmap 10 m height map and the EVC plant layer, are CC BY 4.0 on DataVic [E1].
- The geology map layer is unclear: DataVic says CC BY 4.0 but the Victorian metadata record also says a licence agreement is required. Conflict unresolved [E1].
- Geoscience Australia's 5 m height map is CC BY 4.0, but the doc later records no Grampians coverage (NoData at every tested point, 2026-11-17) [E1].
- ELVIS LiDAR (laser-scanned heights) is licensed per tile; some Victorian LiDAR is non-commercial, so it is reference only [E1].
- OpenStreetMap: the doc's answer is "avoid" for anything shipped, because the OSMF guidance does not cover apps and share-alike risk is unclear. Not legal advice [E1].
- Only rule numbers plus a credits screen would ship, never raw data [E1].
- Several pages could not be read (Land Victoria, GA copyright, ELVIS returned 403 or empty), so some licence notes come from search snippets [E1][E2].
- For the Patch: use Vicmap 10 m and EVC (with credit lines); hold geology and LiDAR as reference only until cleared [E1].
- The doc proposes edits to Plan.md and GLOSSARY.md but did not make them [E1][E2].

#### What was done

Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-data-sources.md` with a summary, Mermaid diagram, a sources table (6 rows, plus geology), the OSM answer (avoid), draft credit text, proposed Plan.md and GLOSSARY edits, and open questions [E1][E2]. Only owner pages were read (DataVic, Vicmap metashare, GA ecat, OSM/OSMF, creativecommons.org); no data was downloaded [E2]. Not verified per the card: the GA 5 m citation string (taken from the Google Earth Engine page because the owner page was blocked), the CC BY-NC note (from a search snippet), Grampians coverage of the GA DEM and geology layer, the licence of the 2022 Grampians LiDAR tiles, and the geology licence conflict; the EVC attribution wording is proposed, not quoted [E2]. The card says requirements 1, 2, 4, 6, 7 are believed passing; 3 and 5 are partial [E2]. Note: the card's Build notes say GA coverage is unconfirmed, but the doc's proposed-edits table now says "no Grampians coverage: NoData at every tested point (2026-11-17)", while its open-questions list still says unverified. The test that produced the NoData result is not recorded in the card [E1][E2].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| OSM: avoid in anything shipped | The Patch is invented terrain so OSM adds little; OSMF Produced Work guidance does not address apps; share-alike may apply to derived output | [E1] |
| Treat geology as reference only until the licence conflict is settled | DataVic and the Victorian metadata record disagree | [E1] |
| ELVIS LiDAR is reference only | Licence per tile; the 2022 record states none | [E1] |
| Credit every source anyway | Doc: "it costs nothing"; a proposal, not an author ruling | [E1] |
| Do not edit Plan.md | Card requirement 6: proposed only | [E2] |
| Whether the Patch should show before-1750 modelled vegetation or current | Not decided; left to the author | [E1] |

#### Evidence

- [E1] `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-data-sources.md` (Summary, Sources table, OSM section, Proposed Plan.md edits, Open questions)
- [E2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--grampians-data-sources.md` (`## Build notes`, `status: verified`)
- [E3] Commit `e8c0fad` (2026-11-17), the only commit touching the card

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "Geoscience Australia's 5 m height map is CC BY 4.0, but the doc later records no Grampians coverage [E1]" : the doc contradicts itself. Only line 81 (the proposed Plan.md row) says "no Grampians coverage: NoData at every tested point (2026-11-17)". Its summary (line 10), diagram (line 22), sources table (line 43), proposed answer (line 89) and open questions (line 97) all still say coverage is unconfirmed or `unverified`. The test behind the NoData result (which points, which file, which method) is not recorded in the doc, the card or `Plan.md:108`.
  - "a sources table (6 rows, plus geology) [E1][E2]" : the doc's table has 6 rows **including** geology (Vicmap, EVC, geology, GA 5 m, ELVIS, OSM). The wording is copied from the card's Build notes, which say the same thing ambiguously.
  - Licence statements : they rest on live owner pages (DataVic, metashare, GA ecat, OSMF, creativecommons.org) that are not saved to disk. This check did not re-fetch them.
  - Verified date : no verification record in the card; commit date only (`e8c0fad`, card already `verified` in it).
  - Confirmed against sources: the CC BY 4.0 listings, the geology conflict, ELVIS per-tile and the 2022 record having no licence, OSM "avoid" and its reasons, the 403/empty pages, the not-verified list, req 1, 2, 4, 6, 7 passing and 3, 5 partial, the Plan.md/GLOSSARY edits proposed but not made, and the before-1750 question.
- Author approved wording: no


### Terrain generation techniques (`m02-research-phase-2026-11-11--terrain-generation-techniques`)

Verified: 2026-11-17 (commit date; no verification date recorded) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--terrain-generation-techniques.md`

#### Summary

- A heightfield is a grid of ground heights; the Patch is one, 4x4 km. Every technique in the doc fills it from a Seed [E1].
- Noise makes rough shapes; hydraulic (water) and thermal (slumping) erosion make them look weathered [E1].
- The doc's best fit for the Grampians is a stream power model: push land up, let rivers cut it down until they balance, which gives branching valleys and ridges [E1].
- A 10-row techniques table compares each method on landform, cost, Seed determinism and sandstone fit [E1].
- Licence flags: fastscapelib is GPL-3.0 (do not link); two repos have no licence (no code use); the rest checked are MIT; the erosion filter is MPL 2.0 per its blog post [E1][E2].
- No public Prales write-up or repo was found, only the Reddit post and trailer [E1][E2].
- The doc recommended a hybrid: coarse stream power at launch, with the real DEM used offline for tuning. That recommendation was for the author to decide [E1].
- The author later chose differently: simulate offline first, run at launch only as Nice tier (2026-11-17) [E3]. The doc was not rewritten to match [E1][E3].
- Every determinism claim is `unverified`; paper contents were read only as abstracts [E2].
- For the Patch: a candidate M03 pipeline of uplift map, rock-hardness layer, stream power, thermal pass, erosion filter, then scatter inputs [E1].

#### What was done

Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--terrain-generation-techniques.md`: summary, Mermaid pipeline, techniques table, sources and licence table, Prales section, an offline-vs-launch table with a recommendation, seed discipline, so-what with a candidate M03 pipeline, and open questions [E1][E2]. Licences were checked through the GitHub API [E2]. Not verified per the card: paper contents beyond abstracts (Tzathas, Jako and the Cordonnier PDF not opened; two fetches failed), paper licences, the Prales YouTube description, every determinism claim, the launch-time cost of a stream power step, the rock-layer idea (labelled the agent's own, unsourced), and Grampians geology claims [E2]. The card says requirements 1 to 7 are believed to pass, with 2 (some cost cells qualitative) and 3 (paper licences not checked line by line) weakest [E2].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Recommend a hybrid (coarse sim at launch, DEM offline for tuning) | Doc reasons: Scope.md allows slow launches, the Seed then changes the Patch's real shape, and the offline step stays small. Labelled a recommendation, not a decision | [E1] |
| That recommendation was not adopted. M03 builds terrain by simulating forces offline first; launch-time running is Nice tier | Author's reasons (2026-11-17) concern reuse and validation of the simulation; why offline-first was chosen: "runtime is a nice to have" (reason otherwise not recorded) | [E3] |
| Do not link fastscapelib | GPL-3.0 would force the app open; reimplementing from the paper is fine | [E1] |
| Do not use code from repos with no licence | All rights reserved by default | [E1] |
| Rock layers as a technique | The agent's own idea, unsourced, `unverified` | [E1][E2] |

#### Evidence

- [E1] `Resources/Docs/Research/m02-research-phase-2026-11-11--terrain-generation-techniques.md` (Summary, techniques table, Sources and licences, Offline or at launch, So what)
- [E2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--terrain-generation-techniques.md` (`## Build notes`, `status: verified`)
- [E3] `Resources/Docs/Kanban/m02-research-phase-2026-11-11.md` (`## Decisions (author, 2026-11-17)`; "Not yet specified" still lists offline vs launch as open, so that section is stale) and `Resources/Docs/Journal/m02-research-phase-evidence.md` (planning-session entry, offline-first row)
- [E4] Commit `e8c0fad` (2026-11-17), the only commit touching the card

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - Decision row 2, quote "runtime is a nice to have" : the parent card in [E3] does not contain it. It appears only in the planning-session entry, whose own source is the conversation (not on disk). The decision itself is on disk in `Plan.md:98` ("Runtime simulation is Nice") and the `5738348` commit message, neither of which is cited.
  - Decision row 2, "Author's reasons (2026-11-17) concern reuse and validation of the simulation" : in [E3] those reasons back "simulate the forces, then calibrate against the DEM" (the M03 approach), not "offline rather than at launch". As worded, the row can be read as giving them as reasons for offline-first.
  - Parent card stale : confirmed. Its "Not yet specified" list still names offline vs launch (and the window) as open.
  - "Every determinism claim is `unverified` [E2]" : the card says so, but the doc's techniques table gives rock layers a plain "Yes" for "Same Seed, same result?" with no `unverified` in that cell (the row is marked `unverified` elsewhere).
  - Verified date : no verification record in the card; commit date only (`e8c0fad`, card already `verified` in it).
  - Confirmed against sources: 10-row table, licence flags (GPL-3.0, two unlicensed repos, MIT, MPL 2.0 per blog), GitHub API check, no Prales write-up, the hybrid recommendation and its reasons, the not-verified list, req 1-7 with 2 and 3 weakest, the candidate pipeline.
- Author approved wording: no

### PCG and Mesh Terrain in the 5.8 engine (`m02-research-phase-2026-11-11--pcg-meshterrain-engine`)

Verified: 2026-11-17 (author ruling date in the card [E1]; commit `e8c0fad` [E2]) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md`

#### Summary (plain language)

- We asked the installed Unreal 5.8.4 engine, not the 5.9 web docs, how PCG and "Mesh Terrain" work [E3].
- Mesh Terrain is the user-facing name of the Mesh Partition plugin (Experimental). The terrain is cut into sections [E3].
- Making new terrain only happens in editor code. At runtime the plugin only reads sections that an editor or commandlet step baked, then packaged [E3].
- PCG does not create terrain. Its nodes read terrain (Query) and move existing vertices (Write); the Write node logs "not supported at runtime" outside the editor [E3].
- So "PCG builds Mesh Terrain at launch in a Shipping build" is not supported by the source read. Plan.md records this as a research finding, not a decision [E4].
- Building the Patch in the editor and shipping it baked looks supported; the M04 spike decides [E4].
- Not answered: how a simulated heightfield becomes Mesh Terrain. Four candidate routes are listed, all `unverified`; the author deferred it to M03/M04 [E1][E4].
- "Same Seed, same terrain" stays `unverified` until a hash test [E3].
- Nothing was run in a Shipping build [E3].
- For the Patch: terrain generation stays an authoring-time step, and an 8-step M04 spike plan is ready to become requirements [E3].

#### What was done

A research agent wrote the engine research doc from the 5.8.4 source, `.uplugin` files and example graphs, using read-only MCP calls [E1][E3]. It names the node chain Query, To Point, point transform, Write, Query, with a Mermaid diagram [E3]. It lists five creation routes with file and line numbers and whether each runs packaged [E3], a per-module editor/runtime table [E3], the seed mechanism (`PCGComponent.h:314`, `PCGHelpers.cpp:35-53`) [E3], and Nanite/Lumen settings on baked sections [E3]. On 2026-11-13 it added a section from Epic's Unreal Fest talk transcript, which confirms runtime data is built by the editor or a commandlet, and adds that Mesh Terrain has no RVT (runtime virtual texturing) in 5.8 [E1][E3]. The card's own notes list what was not verified: any Shipping run, PCG noise/GPU/scheduler determinism, two interop plugins' module types, and runtime Nanite on non-baked terrain [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Verify the card on its letter although the "how does a simulated heightfield become Mesh Terrain" question is not answered. | Author ruling: the question is "NOT answered by this research"; the author chose to defer it to M03/M04. No further reason recorded. | [E1] |
| Open question recorded in Plan.md open questions. | Reason not recorded beyond the ruling above. | [E1][E4] |
| Use the installed 5.8.4 engine as primary source, 5.9 web docs secondary. | The card text says to answer from the installed engine rather than 5.9 docs; the project CLAUDE.md states Epic's docs describe 5.9. | [E1][E5] |
| Research agent's findings recommend Option A (code-built Landscape) or a custom runtime mesh as likely fallbacks. | Agent's reasoning from the source reading. Not an author decision; reason from the doc only. | [E3] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md` (Build notes, "Author ruling (2026-11-17)", `status: "verified"`)
- [E2] commit `e8c0fad` (2026-11-17, "M02: research docs, cards, references and visuals; DEM window A chosen; install-dependencies verified"), the only commit touching the card
- [E3] `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md` (Summary; "The node chain"; "How terrain gets created"; per-module table; "Seed and determinism"; "Nanite and Lumen"; "Epic's Unreal Fest talk"; "M04 spike plan")
- [E4] `Resources/Docs/Plan.md` (line 18 "Research finding, not decided"; line 105 open question, "Decided by the author to defer to M03/M04")
- [E5] `CLAUDE.md` (Check your own work: "Epic's MCP docs describe UE 5.9...")

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "It lists five creation routes with file and line numbers [E3]" : five routes, confirmed, but the heightmap-import row cites only a header file (`MeshPartitionHeightmapImporter.h`), with no line number.
  - Engine line numbers, spot-checked in `C:\Program Files\UE_5.8\Engine\Plugins` and all matching: `PCGComponent.h:314` (`int Seed = 42`), `PCGHelpers.cpp:35+` (`ComputeSeed`, integer multiply/add), `PCGMeshPartitionWrite.cpp:72-74` and `136-138` (`#if !WITH_EDITOR` logs "not supported at runtime"), `MeshPartition.h:24` (`NotPlaceable`) and `:51` (its UFUNCTION), `MeshPartitionRectangleGenerator.cpp:514` (`Generate`), `MeshPartitionStaticMeshComponent.cpp:9` (`bLumenHeightfield = true`), `PCGCommon.h:336` (`DefaultSeed = 42`). The doc's other line numbers were not opened.
  - No RVT in 5.8 : the transcript on disk [43:30] says RVT for Mesh Terrain "missed the 5.8 release". Supported. Note that the same talk [36:30-37:30] mentions an "RVT transformer" in the build pipeline, so the doc's "no RVT" is a simplification.
  - Confirmed against sources: card ruling text and date, `Plan.md:18` and `:105` wording, the CLAUDE.md 5.9 line, the node chain, the 8-step spike plan, the not-verified list, and `e8c0fad` as the only commit (card `verified` in it).
- Author approved wording: no


### PCG biome and scatter techniques (`m02-research-phase-2026-11-11--pcg-biome-techniques`)

Verified: 2026-11-17 (commit date `e8c0fad`; card has no verified date field) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--pcg-biome-techniques.md`

#### Summary (plain language)

- The question: how to place trees, shrubs and rocks by rule (height, slope, plant community), and whether to use Biome Core or plain PCG scatter [E1][E3].
- Short answer in the doc: plain PCG scatter, a graph of about six standard nodes, one node per rule [E3]. This is labelled a recommendation for the author [E1][E3].
- Biome Core is built for hand-placed biome volumes, is Experimental, and its simple filter reads only density and height, not slope [E3].
- A trap: PCG's point "Steepness" is edge softness, not terrain slope [E3].
- Nanite: PCG's mesh spawner already swaps HISM for ISM on Nanite meshes; Nanite Foliage (voxel/assemblies) is Experimental and Epic says to take care shipping it [E3].
- Speed: Epic gives no frame-rate figure for scatter; the only hard number is a 16 million instance cap for Nanite [E3].
- Free assets: Poly Haven (CC0) is the safe pick; Megascans terms were not read, so it is left out [E3].
- Nothing was run in the editor. Whether the Surface Sampler can read Mesh Terrain is the main open risk and is `unverified` [E1][E3].
- For the Patch: M06 would be one plain PCG scatter graph per plant group, fed by an EVC rule table [E3].

#### What was done

A research agent read the 5.8.4 `.uplugin` files, PCG headers and `PCGActorHelpers.cpp`, and extracted strings from the binary Biome Core `.uasset` files (so Biome Core graph logic is inferred from names); it also read Epic's 5.9 Nanite pages and the Poly Haven licence as secondary sources [E1]. The doc has a three-way options table (plain scatter, Biome Core, Biome Core GPU scatter) with sources, a Mermaid data-flow diagram, a list of attributes a rule can read, a performance table, a licence table and a "So what" section [E3]. Believed passing requirements 1 to 8 per the Build notes [E1]. Not verified: anything in the editor, Mesh Terrain with the Surface Sampler or Biome Core, launch-time generation in Shipping, the Megascans licence [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Recommend plain PCG scatter for M06, not Biome Core. | Doc's reasons: fewest moving parts, no Experimental dependency, rules map one to one. A recommendation, not an author decision. | [E1][E3] |
| Leave Megascans out. | Epic's licence text was not read, so it is unconfirmed. | [E3] |
| Use plain Nanite meshes first; Nanite Foliage/Assemblies as optional later upgrade. | Doc: they are Experimental. | [E3] |
| Biome Core stays enabled until the Stage 0 spike (M04). | Author's decision in the install-dependencies grill. Reason not recorded. | [E4] |
| Card verified on 2026-11-17. | Reason for verifying not recorded in the card text. | [E2] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--pcg-biome-techniques.md` (Build notes, `status: "verified"`, "Recommendation (for the author): plain PCG scatter for M06")
- [E2] commit `e8c0fad` (2026-11-17), the only commit touching the card
- [E3] `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-biome-techniques.md` (Summary; options table; "What a scatter rule can read"; "Nanite foliage"; "Performance"; licence table; "So what for the Patch"; "What I did not verify")
- [E4] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--install-dependencies.md` (Build notes, grill decisions)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "Nanite Foliage (voxel/assemblies) is Experimental and Epic says to take care shipping it [E3]" : the doc's quote ("use caution when shipping with it") comes from Epic's **Dynamic Wind** page, about Dynamic Wind. The doc's summary generalises it to Nanite Foliage, and the entry repeats that.
  - Web sources (Epic's 5.9 Nanite, Assemblies and Dynamic Wind pages, the Poly Haven licence) are not on disk and were not re-fetched.
  - Engine citations, spot-checked in the 5.8 install and all matching: `PCGActorHelpers.cpp:139-155` (Nanite meshes moved from HISM to ISM, "potentially less efficient"), `PCGSurfaceSampler.h:124` (`UseSeed` true), `:135` (`PointsPerSquaredMeter = 0.1`), `:155-161` (`PointSteepness` is "hard" or "soft" volume, not slope).
  - Confirmed against sources: Biome Core stays on until M04 ([E4] line 29), the plain-scatter recommendation and its reasons, Megascans left out, the 16 million cap, the not-verified list, and `e8c0fad` as the only commit (card `verified` in it, with no verification record).
- Author approved wording: no


### Dependencies research (`m02-research-phase-2026-11-11--dependencies-research`)

Verified: 2026-11-17 (commit date `e8c0fad`; card has no verified date field) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--dependencies-research.md`

#### Summary (plain language)

- The project needs very little new software [E3].
- The one real addition is an offline toolchain that runs on the dev PC and never ships: Python plus rasterio, numpy and geopandas, turning the Vicmap height map and the EVC plant map into rule numbers [E3].
- All of it is free or open source (MIT, BSD, PSF). QGIS (GPL-2) is optional and used only as a viewer [E3].
- For Unreal, nothing new to install; the 12 plugins already on are enough and the deferred ones stay deferred [E3].
- fastscapelib (GPL-3) is rejected because linking it would force the app open; stream-power erosion would be reimplemented from the paper [E3].
- Poly Haven (CC0) for free models; Megascans left out until Epic's licence is read [E3].
- Biome Core is not recommended, but is already enabled, so keeping it is the author's call [E3].
- Unverified at write time: whether rasterio and geopandas install on Python 3.14, and the Unreal plugin licence (Epic's page returned 403) [E1].
- Eight questions for the author's grill were listed; the install card records the answers [E3][E4].
- For the Patch: this fixed the offline toolchain that M03 and M05 numbers will come from.

#### What was done

A research agent read the six M02 research docs plus Brief, Scope, Plan, Glossary, the `pcg-install` card and CLAUDE.md, and fetched licences from owner pages on 2026-11-13 for GDAL, rasterio, numpy, geopandas, scipy, Landlab, Python, QGIS and fastscapelib [E1][E3]. The doc has a feed diagram, a per-doc "what was flagged and the verdict" table, an accepted table (purpose, licence, shipping status, install method, milestone, install check), a rejected/deferred table, an "If Option A" plugin impact diagram and the grill questions [E3]. Locally it found Python 3.14.0 present and rasterio, GDAL and QGIS not installed [E1]. No install check was run [E1]. Licences for FastNoiseLite, Schott, runevision and Poly Haven are second-hand from earlier docs [E1][E3].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Recommend Python + rasterio + numpy + geopandas as the offline toolchain. | Doc: turns DEM and EVC data into rule numbers; free/open; nothing ships. | [E3] |
| Reject fastscapelib. | GPL-3.0; linking would force the whole app open. | [E3] |
| Reject McDonald SimpleErosion / terrainHydrology. | No licence file, so all rights reserved. | [E3] |
| Defer Landlab, FastNoiseLite, runevision filter, Megascans and the deferred PCG interop plugins. | Per-row reasons in the doc's rejected/deferred table (for example Landlab only needed if prototyping in Python). | [E3] |
| Recommend not using Biome Core. | Plain scatter does the job; its filters have no slope. Disabling is left to the author. | [E3] |
| Later, with the author: Landlab yes, QGIS yes, MIT and MPL 2.0 both acceptable, Biome Core stays until M04, engine plugins count as free. | Author's grill 2026-11-17; the card quotes "nothing ships, this is a personal research project"; other reasons not recorded. | [E4] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--dependencies-research.md` (Build notes, `status: "verified"`)
- [E2] commit `e8c0fad` (2026-11-17), the only commit touching the card
- [E3] `Resources/Docs/Research/m02-research-phase-2026-11-11--dependencies-research.md` (Summary; Table 1; Table 2; "If Mesh Terrain fails"; "Questions for the author's grill"; "Sources used")
- [E4] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--install-dependencies.md` (Build notes: "Grill with the author, 2026-11-17")

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "For the Patch: this fixed the offline toolchain that M03 and M05 numbers will come from." : no [E#] tag. Also, this card only recommended the toolchain ([E3] header: "Recommendation only"); the install-card grill ([E4]) fixed it.
  - Licence claims : the owner pages fetched 2026-11-13 are not saved to disk and were not re-fetched. FastNoiseLite, Lague, dandrino, Schott, runevision, Poly Haven, DataVic, GA and OSM licences are copied from earlier docs, per [E3] "Sources used".
  - Verified date : no verification record in the card; commit date only (`e8c0fad`, card `verified` in it).
  - Confirmed against sources: 12 plugins, MIT/BSD/PSF, QGIS GPL-2 viewer only, fastscapelib rejected, Poly Haven/Megascans, Biome Core "Rejected" but the author's call, the 3.14 and EULA (403) unknowns, Python 3.14.0 present and rasterio/GDAL/QGIS absent at write time, no install check run, 8 grill questions, and the final row's grill answers ([E4] line 29).
- Author approved wording: no


### Install dependencies (`m02-research-phase-2026-11-11--install-dependencies`)

Verified: 2026-11-17 (install card results dated 2026-11-17 [E1]; commit `e8c0fad` [E2]) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--install-dependencies.md`

#### Summary (plain language)

- After a short grill with the author on 2026-11-17, the offline toolchain was installed and each item checked [E1].
- A Python 3.14.0 venv (a private folder of packages) holds rasterio 1.5.2 (GDAL 3.12.2), numpy 2.5.5, geopandas 1.2.0 and Landlab 2.11.0; each import check passed [E1].
- QGIS 4.2.3 was installed with winget. The author opened the DEM clip and ran Hillshade, which showed a hillshade; that closed the last check [E1].
- Python 3.14 wheels exist on Windows, so no 3.11/3.12 fallback was needed [E1].
- The Vicmap 10 m DEM opened with rasterio: EPSG:3111, 10 m cells, real heights (clip spans 166 to 1,167 m) [E1].
- The EVC layer came from the open DataVic WFS (CC BY 4.0): 31,659 features, saved to a git-ignored GeoPackage, and geopandas reads it with an EVC name column [E1].
- The author chose window A (Mount William ridge), recorded in Plan.md from 10 m Vicmap measurements [E3].
- The Geoscience Australia 5 m DEM has no Grampians coverage (NoData at every tested point), so it cannot cross-check Vicmap [E3][E4].
- For the Patch: M03 now has a working offline toolchain and a real height clip to calibrate against.

#### What was done

The grill settled the install list: scripts in `Tools/`, venv `Tools/.venv/` git-ignored, Python 3.14 first, QGIS yes, Landlab yes [E1]. Five items were installed (rasterio, numpy, geopandas, Landlab, QGIS) with licences recorded in the card table [E1]. Not installed on purpose: Vicmap DEM and EVC raw data at the time of the first draft, Poly Haven (M06), FastNoiseLite, the runevision filter, fastscapelib (GPL-3, rejected) [E1]. Credits-screen wording is left for M09 [E1]. The card's test requirement 2 (installed and working) passes for all items; requirement 3 (licences recorded) is met by the table [E1]. The git-ignore line for `Tools/.venv/` is in `.gitignore` (working-tree change, uncommitted at drafting) [E5].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Scripts in `Tools/`; venv `Tools/.venv/` git-ignored; try Python 3.14 first. | Reason not recorded. It worked, so no fallback was needed. | [E1] |
| Install QGIS. | Viewer for DEM and EVC. No further reason recorded. | [E1] |
| Install Landlab to prototype erosion in Python. | Reason given in the table: "Prototype erosion in Python". | [E1] |
| Biome Core stays on until the Stage 0 spike (M04). | Reason not recorded. | [E1] |
| Unreal engine plugins count as free; MIT and MPL 2.0 both acceptable. | Author's words: "nothing ships, this is a personal research project". | [E1] |
| Window A (Mount William ridge). | Author wanted the most dramatic rock faces, cliffs or canyons; 30 m research numbers made A steepest; 10 m Vicmap confirmed it; the author chose A. Plan.md gives 4.0% of cells over 45 degrees and median slope 41%. | [E1][E3] |
| Do not use the GA 5 m DEM as a cross-check. | No Grampians coverage (NoData at every tested point, 2026-11-17). | [E3][E4] |
| Reject fastscapelib. | GPL-3, listed as rejected in the card. | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--install-dependencies.md` (Build notes: grill, final install list table, "Not installed, on purpose", "Req 3", "Passed 2026-11-17", `status: "verified"`)
- [E2] commits `e8c0fad` (2026-11-17) and `5738348` (2026-11-17, "M02: decide offline-simulation terrain, install toolchain, update plan and scope"), both touching the card
- [E3] `Resources/Docs/Plan.md` (line 108 GA 5 m DEM "no Grampians coverage"; line 114 "Window: A (Mount William ridge), chosen by the author 2026-11-17...")
- [E4] `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-data-sources.md` (line 81, GA 5 m: "no Grampians coverage: NoData at every tested point (2026-11-17)"; note line 43 and line 89 still say "unverified", an earlier state of the same doc)
- [E5] `.gitignore` (contains `Tools/.venv/`; file listed as modified in git status at drafting)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "The git-ignore line for `Tools/.venv/` is in `.gitignore` (working-tree change, uncommitted at drafting) [E5]" : wrong. `Tools/.venv/` (`.gitignore:87`) was committed in `5738348`. The uncommitted working-tree change to `.gitignore` is a different new line, `Tools/data/` (`.gitignore:88`). [E5]'s description has the same error.
  - Window A "10 m Vicmap confirmed it ... 4.0% of cells over 45 degrees and median slope 41% [E1][E3]" : the card and `Plan.md:114` say this, but no script or output for the 10 m measurement is on disk (`Tools/` holds only `.venv/` and `data/`), so it was not reproduced. It also conflicts with the parent card ("provisionally A ... not final"), which the topography and planning entries rely on.
  - GA 5 m "no Grampians coverage" [E3][E4] : no record of the test exists (points, file, method). [E4]'s note lists doc lines 43 and 89 as still saying `unverified`; lines 10, 22 and 97 do too.
  - "Not installed on purpose: Vicmap DEM and EVC raw data at the time of the first draft [E1]" : the card (line 43) says "waits for the window choice" with no "first draft" qualifier. That card line is stale against its own line 47 (data pulled and checked). The entry adds a qualifier the card does not have.
  - The author opening QGIS and running Hillshade : rests only on the card (line 39). At `5738348` that cell said "not run"; the pass was added in `e8c0fad`. No screenshot or file.
  - Re-run by this check, all matching the card: the venv's Python is 3.14.0 and imports rasterio 1.5.2 (GDAL 3.12.2), numpy 2.5.5, geopandas 1.2.0 and landlab 2.11.0. `Tools/data/grampians_clip_dem10m.tif` is EPSG:3111, 10 m cells, heights 166.2-1,166.8 m. `Tools/data/evc_grampians_clip.gpkg` has 31,659 rows and an `x_evcname` column. `C:\Program Files\QGIS 4.2.3` exists (`winget` could not run from this shell). `Tools/data/` is on this machine only (git-ignored).
- Author approved wording: no

### Grampians rock materials and surface looks (`m02-research-phase-2026-11-11--rock-materials-surface`)

Verified: 2026-11-17 (commit date; no verified date in card) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--rock-materials-surface.md`

#### Summary

- We wrote a reference doc on what the Grampians' rocks are made of and what their surfaces look like, so M03 and later can build materials from it [E1].
- The main rock, quartz sandstone, is almost pure quartz (90-95%+) and nearly white when fresh [E2]. The orange, red, black and grey you see on cliffs is a thin skin of iron and manganese stain plus lichen [E2].
- That colour story rests on one expert email, not a paper, so it needs a second source before it becomes a rule [E2][E3].
- Veins (quartz, gold-bearing) are only a few cm thick and invisible at 4 km. Staining, lichen and bedding stripes are what show from the ground [E2].
- Almost no open source gives dry versus wet colour for any rock, so those cells are marked `unverified` [E2][E3].
- The best source, GSV Report 107, was not read (catalogue entry only) [E3].
- Photos are thin: Grampians sandstone has open photos, but ripples, burrows, shale and quartz veins only have analogue photos from elsewhere [E3][E4].
- For the Patch: build one sandstone material first (pale base, stain and lichen layers, bedding stripes); the other rocks follow [E2].
- The card is `verified`; the author's open calls (is one email enough, and which 4x4 km Patch) are still open [E3].

#### What was done

A research doc was written on 2026-11-17 with a material table covering all 8 rock kinds in the geology card, a veins-and-features table (9 features), a "what matters from the ground" list, a per-rock "so what for the Patch" table and 8 open questions [E1][E3]. Reference pointers were appended to `Resources/References/INDEX.md`; no images were downloaded, because the folder already held 13 rock-surface photos from the reference-images card [E3][E4]. Sources read: VRO archived pages (CC BY 4.0 AU), the Wimmera Land Resource Assessment PDF, an email reply from Cayley (GSV) on Mt Stapylton geology, Talent and Spencer-Jones 1963 (CC BY-NC 3.0), abstracts of Gouramanis 2003 and Hergt 2007, and both OzGeology transcripts [E3]. Requirement results on the card: 1, 3, 5, 7, 8 pass; 2 pass with gaps; 4 and 6 partial [E3]. The work sits in commit `e8c0fad` [E5].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Ripples, mud cracks and slaty cleavage are flagged `unverified` and not used as rules | They are video-only claims; the card says the videos are never the only source for a rule | [E3] (req 6), [E6] |
| Photos: use analogue photos and Commons category pointers where no Grampians photo exists, mark the gap | Reason not recorded beyond the card's "free or open only" requirement | [E3] (req 4), [E6] |
| Which feature scale matters for the Patch is marked "the author's call" | Card requirement 5 says look-and-feel items are the author's call | [E1], [E6] |

#### Evidence

- [E1] `Resources/Docs/Research/m02-research-phase-2026-11-11--rock-materials-surface.md` (the doc; sections Rocks at a glance, Veins and extras, What matters from the ground, So what for the Patch, Open questions)
- [E2] Same doc, `## Summary`
- [E3] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--rock-materials-surface.md` (`## Build notes`: sources read, requirement table, Unverified, Needs the author)
- [E4] `Resources/References/INDEX.md` (pointers appended; 13 rock-surface photos from the reference-images card per the card text)
- [E5] Commit `e8c0fad` ("M02: research docs, cards, references and visuals...", 2026-11-17); the card's only commit per `git log`
- [E6] Same card, `## Test & pass requirements`

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "the author's open calls (is one email enough, and which 4x4 km Patch) are still open [E3]" : the card says so, but `Plan.md:114` records window A as chosen by the author 2026-11-17. Only the one-email question is still open in writing.
  - Verified date : no verification record in the card. Its frontmatter `modified` is 2026-11-13 although the Build notes say it was built 2026-11-17, so the frontmatter is stale. Commit date only (`e8c0fad`, card `verified` in it).
  - "the folder already held 13 rock-surface photos [E3][E4]" : card text, and true at the time. INDEX.md now lists 20 rock-surface images (`reference-gaps` added 7 on 2026-11-17).
  - Confirmed against sources: quartz 90-95%+ and nearly white, the stain/lichen colour story resting on one email [L], veins a few cm thick, dry/wet colour `unverified`, GSV Report 107 not read, 8 rock rows, 9 features, 8 open questions, the source list, req results (1, 3, 5, 7, 8 pass; 2 with gaps; 4, 6 partial), and the INDEX.md pointers (`INDEX.md:255`).
- Author approved wording: no


### Grampians reference images (`m02-research-phase-2026-11-11--reference-images`)

Verified: 2026-11-17 (per the brief, after the author skimmed the 48 open photos; the card itself has no verified date) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--reference-images.md`

#### Summary

- We collected real photos to compare the Patch's Review shots against, plus still frames from the two OzGeology videos [E1].
- At build time that was 76 images: 23 landscape, 12 biomes, 13 rock surfaces, 28 video frames, 35 MB in total [E1][E2].
- 48 are open (Wikimedia Commons: CC BY, CC BY-SA, public domain); the 28 video frames are study-only, never shipped or cited by a rule [E1][E3].
- Landscape is well covered (9 ridge/escarpment, 6 valley/plateau, 8 wide-view open images); there is no confirmed hogback [E2].
- Biomes are thin: 8 of 19 plant communities (EVCs) have a nearest photo, none confirmed; 11 are gaps [E2].
- Rocks are partial: Grampians sandstone has open photos; ripples, mud cracks, burrows, quartz veins, granodiorite and shale only have analogue photos from elsewhere; red siltstone, conglomerate, andesite, basalt and sand have none [E2].
- The building agent could not view the open photos (a 15-per-session image limit), so captions are Commons titles; the author later skimmed the 48 open photos and the card was set to `verified` (per the brief; no written record of what was found) [E2].
- For the Patch: the author now has a reference set for comparing Review shots, with known holes in biomes and some rocks.
- INDEX.md has grown since (83 images after a later gap-filling card) so current counts differ from the above [E4].

#### What was done

On 2026-11-13 the build agent created `Resources/References/INDEX.md` and 76 images in `landscape/`, `biomes/`, `rock-surfaces/` and `video-frames/` (V1 17 frames, V2 11) [E2]. ffmpeg was already installed by WinGet but not on PATH, so it was called by full path; videos went to the scratchpad at 720p and were deleted, and no video files are in the repo [E2]. A script compared files to INDEX rows: 76 files, 76 rows, no empty cells [E2]. Every row has a source URL and licence; Commons licences are as Commons states them and Commons' licence-review status was not checked [E2]. Not verified at build: the 48 open photos were not viewed, video frames were seen only as 160 px contact sheets, EVC matches are guesses from captions, and Commons search was rate-limited (HTTP 429) so coverage is not exhaustive [E2]. Parks Victoria, VicFlora, DataVic, Flickr and Geoscience Australia were not searched [E2]. The work is in commit `e8c0fad` [E5].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Open-licence images first; non-open allowed only as `study-only`, never shipped, textured or cited by a rule | Author licence rule, 2026-11-13; reason beyond that not recorded | [E3] |
| Unknown licence means `study-only` and `unverified`; no guessed licences | Author licence rule | [E3] |
| Use ffmpeg by full path instead of installing anything | Already installed via WinGet, so no install or OK needed | [E2] |
| Left the card `ready-to-test` for the author's call on whether the images suit the project | Look and feel is the author's call | [E2] |
| Set `verified` after the author skimmed the open photos | Per the brief; reason beyond that not recorded in the card | brief only (no file) |

#### Evidence

- [E1] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--reference-images.md` (card scope and `## Build notes`, "Done 2026-11-13")
- [E2] Same card, `## Build notes` (checks run and output; Not verified)
- [E3] Same card, `## Licence rule (author, 2026-11-13)`
- [E4] `Resources/References/INDEX.md` (current summary: 83 images, 55 open, 28 study-only; rock-surfaces +7 on 2026-11-17 by card `reference-gaps`)
- [E5] Commit `e8c0fad` (2026-11-17); the card's only commit per `git log`. Note: git status shows the card file also has uncommitted changes at drafting time (likely the verified status).

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "the author later skimmed the 48 open photos and the card was set to `verified`", the 2026-11-17 Verified date, and the decision row "Set `verified` after the author skimmed the open photos" : the source is the author's answer in this session, **not on disk**. No file records the skim or what it found.
  - Card status : the `verified` status is an uncommitted working-tree change (`git diff`: `ready-to-test` to `verified`). In commit `e8c0fad` the card is still `ready-to-test`, and its Build notes still say "Left `ready-to-test`". This confirms [E5]'s guess.
  - "The work is in commit `e8c0fad` [E5]" : true of the images and INDEX.md, but not of the verified status (see above).
  - Confirmed against sources: 76 images (23/12/13/28, V1 17 and V2 11), 48 open, 28 study-only, 35 MB, 9/6/8 landscape, 8 of 19 EVCs, the rock gaps, the 15-image limit, ffmpeg by full path, 76 files to 76 rows, HTTP 429, unsearched sites, and the licence-rule decisions ([E3]). Current state also confirmed: INDEX.md says 83 images, 55 open, 28 study-only; the folders hold 23, 12, 20 and 28 files.
- Author approved wording: no


### EVC species tiers: big, medium, small (`m02-research-phase-2026-11-11--evc-species-tiers`)

Verified: 2026-11-17 (commit date; card created and modified 2026-11-17) · Card: `Resources/Docs/Kanban/m02-research-phase-2026-11-11--evc-species-tiers.md`

#### Summary

- Every plant in the 19 main Grampians plant communities (EVCs, Victoria's named vegetation types) is sorted into three size layers: big, medium, small, so M06 scatter has a species list per biome [E1][E2].
- 19 tables and 522 species rows, all from the 2004 government benchmark for the Greater Grampians region [E2][E3].
- One rule sorts every row, using the benchmark's own plant-form label (tree, medium shrub, grass-tree...). No heights in metres, because the benchmark gives none [E1][E3].
- Heathy woodland (EVC 48) has only 2 big plants (two stringybark gums), 7 medium and 21 small; the video's target of about 3 big is a target, not a rule [E1].
- Eight EVCs (6, 28, 192, 193, 8, 184, 19, 710) list no big plant; for them the big layer is rock [E1][E2].
- Biggest problem: the benchmark is not open licence (non-commercial only). The author must decide if that is acceptable [E1][E2].
- Where a species sits (elevation, slope) is not stated at species level in any source read [E1][E2].
- The 4 x 4 km window was not chosen when this was built, so all 19 EVCs were covered; about 30 plains and wetland EVCs are gaps [E1][E2].
- For the Patch: M06 gets a ready list, one (EVC, layer) to one scatter layer; the licence, the window and the size cut-offs are still open [E2][E3].

#### What was done

The doc was built from the 2004 DSE Greater Grampians EVC benchmark PDF (Wayback copy, text extracted with pdftotext), parsed by a script into one table per EVC; layer is assigned by one rule on the benchmark's life-form label [E2]. Coverage: EVCs 48, 6, 20, 28, 192, 193, 22, 709, 8, 184, 19, 285, 3, 882, 704, 710, 30, 23, 37 [E2]. The doc has a Mermaid tree for EVC 48 (EVC, layer, species), a rock-layer section tying cliff and scree rock to the geology table (mudstone, feldspar sandstone and conglomerate listed as gaps), a hand-off section for M06, and open questions [E1][E2]. `Plan.md` was not edited [E2]. Requirements: 1, 2, 3, 5, 7, 8, 9 pass; 6 pass with gaps; 4 partial and flagged [E2]. The work is in commit `e8c0fad` [E4].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Classify species into big/medium/small up front | Author decision 2026-11-17: "the more classification the project has up front, the less guesswork later" | [E5] |
| Species table first; a `tier` column in `INDEX.md` is a possible later follow-up | Author chose the species table first; further reason not recorded | [E5] |
| Cover all 19 EVCs of the topography table | The 4 x 4 km window is not chosen (cards, Plan.md and topography doc searched), and the card says cover the main EVCs if so | [E2], [E5] |
| Use the 2004 benchmark despite its non-commercial terms, and raise the licence as the first open question | Names and plant forms are facts and no benchmark prose is copied; the author has not ruled | [E1] (Detail, note on [B]), [E2] |
| Layer by life-form label, not by metres | The benchmark gives no heights; metre cut-offs are `unverified` | [E1], [E2] |
| Do not edit `Plan.md` | Card requirement 8 asks for a recommendation only | [E5] |

#### Evidence

- [E1] `Resources/Docs/Research/m02-research-phase-2026-11-11--evc-species-tiers.md` (`## Summary`, the EVC 48 diagram, Detail note on [B], section 9 Open questions)
- [E2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--evc-species-tiers.md` (`## Build notes`: method, requirement table, Unverified, For the author)
- [E3] Same doc, summary bullets on the 2004 benchmark and the layer rule
- [E4] Commit `e8c0fad` (2026-11-17); the card's only commit per `git log`
- [E5] Same card, intro, `## Scope` and `## Test & pass requirements`

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - Card `verified` with open calls : the card's Build notes end with "the benchmark licence decision and the window choice are the two open calls". No written ruling on the benchmark licence was found (searched `Plan.md`, `Scope.md`, the parent card and the other Kanban cards). Nothing on disk records why the card was verified with that call open.
  - "the licence, the window and the size cut-offs are still open [E2][E3]" : the window is recorded as chosen (A) in `Plan.md:114`, the same day and in the same commit. Licence and size cut-offs are still open.
  - "Eight EVCs (6, 28, 192, 193, 8, 184, 19, 710) list no big plant; for them the big layer is rock [E1][E2]" : the counts are confirmed (recounted: none of those 8 tables has a big row). But the doc's own hand-off (section 8) uses rock as the big layer only for 28, 192 and 193 (plus cliff and scree), not for the heaths (6, 8, 184, 710) or riparian shrubland (19). The doc's summary and section 8 disagree.
  - Decision row 2 "a `tier` column in `INDEX.md` is a possible later follow-up [E5]" : supported, but the text is in the card's `## Notes`, not the intro, Scope or Test sections that [E5] names.
  - Verified date : commit date only (`e8c0fad`, card `verified` in it, no verification record).
  - Confirmed against sources: 19 EVC tables and 522 species rows (recounted), EVC 48 at 2 big, 7 medium and 21 small (recounted), the life-form layer rule, no metre heights, pdftotext and the Wayback copy, about 30 plains/wetland gaps, req results (1, 2, 3, 5, 7, 8, 9 pass; 6 with gaps; 4 partial), `Plan.md` not edited, and the "less guesswork" author quote.
- Author approved wording: no

## Autopsy

### Summary

A **Review** here is a check of a card's requirements by a session that did not build it; a **sign-off** is your ruling that closes a card. A **DEM** (digital elevation model) is a grid of real ground heights.

- **Went well.** 11 of 12 child cards are `verified` [A11]. The research produced what M03 needs: a formation story, plant communities (EVCs), data licences, engine limits, a working offline toolchain, and a real 10 m height clip of the chosen window [A8][A7]. The fact-check caught real errors in every one of the 11 card entries [A13].
- **Went wrong.** No M02 card has a Review section; cards closed on your word, and only one records a ruling [A10]. Several key results exist only as a sentence, not as a saved test: the 10 m window measurement, the GA 5 m "no coverage" test, the reference-photo skim [A13]. Decisions moved faster than the docs, so five entries repeated stale "window not chosen" lines [A13][A2].
- **Big turns.** Terrain is now an offline simulation calibrated against the DEM and shipped baked, not rules read from the DEM and built at launch [A2][A7]. The GA 5 m DEM turned out to have no Grampians coverage [A7].
- **For the Patch.** M03 starts with window A (Mount William ridge) and a real height clip to calibrate against [A7][A8].
- **Changes for M03 (for you to accept or reject).** Fix the stale lines listed below; save the scripts and output behind each measured claim; add a one-line verification record to each card; settle `reference-gaps` against the M02 Destination; commit the working tree.

| | Planned | Actual |
|---|---|---|
| Child cards | 8 (two waves, then a grilled install) [A2] | 12: four added mid-milestone [A2][A3] |
| Closed `verified` | all [A2] | 11; `reference-gaps` is `ready-to-test` [A11] |
| Independent Reviews | not set for M02 [A2] | none [A10] |
| Terrain route | rules from DEM numbers [A12] | offline simulation, calibrated, baked [A7] |

The groupings and proposals below are this Autopsy's own reading, not recorded decisions. Written 2026-11-17 [A1].

### Plan vs actual

- **Plan.** Eight cards: six research cards in parallel, then dependencies research, then the install card after a grill [A2]. Destination: all child cards `verified` [A2].
- **Added mid-milestone.** `rock-materials-surface` and `reference-images` (2026-11-13), `evc-species-tiers` (2026-11-17), `reference-gaps` (2026-11-17) [A2]. The `reference-gaps` row in the map's card table is an uncommitted change [A3].
- **Destination.** Not met as written. `reference-gaps` is `ready-to-test` [A11]; its own grill says it "does not block closing M02" [A9], but the map's Destination still says all child cards [A2]. The map card itself is `in-progress` [A2].
- **Two commits, one day.** All M02 work landed on 2026-11-17: `5738348` at 13:13 (decisions, Plan, Scope, CLAUDE.md, install) and `e8c0fad` at 17:54 (research docs, cards, references, window A) [A4][A5]. The 11 card Journal entries, the `reference-images` `verified` status and the `.gitignore` line `Tools/data/` are still uncommitted [A6].
- **M03 ran ahead.** Four M03 child cards were created 2026-11-13 and are `ready-to-test`, while the M03 map is `backlog` [A15]. They were created before the 2026-11-17 decision to simulate offline [A15][A2].

### Rework

- **Install card.** At `5738348` the QGIS hillshade check was "not run" and no DEM or EVC data was downloaded [A13 install][A12]. By `e8c0fad` the DEM clip and EVC layer were pulled and checked, and the hillshade passed [A8]. The card's line 43 still says data "waits for the window choice" [A8].
- **Reference photos, twice.** `reference-images` left 11 of 19 EVCs and several rocks with no photo [A13 ref-images]; `reference-gaps` was opened for those gaps, scoped by a grill to the 8-row rock table, and added 7 photos, 5 of them analogues from outside the Grampians [A9].
- **Plan, Scope and CLAUDE.md** were rewritten after the planning grill to match the baked-terrain decision [A4][A12].

### Wrong assumptions caught

| Assumption | What was found | Caught by | Evidence |
|---|---|---|---|
| The GA 5 m DEM can cross-check Vicmap 10 m | No Grampians coverage, NoData at every tested point | builder, 2026-11-17 | [A7] line 108; the test itself is not on disk [A13 install, data-sources] |
| Window numbers from 30 m satellite heights are good enough | They smooth cliffs, so A was only provisional | author, then 10 m Vicmap | [A2] line 63; [A7] line 114; [A8] line 29 |
| The Vicmap 10 m DEM is a direct download | Published through DataShare; the ArcGIS item found was a shaded-relief picture | builder | [A12] line 13 (its source is not on disk) |
| PCG can build Mesh Terrain at launch in Shipping | Creation and the PCG write node are editor-only in 5.8.4 | engine research | [A7] line 18 |
| PCG point "Steepness" is slope | It is edge softness | biome research | [A13 pcg-biome] |
| Python 3.14 may lack wheels | Wheels exist; no fallback needed | install | [A8] line 41 |

**Stale docs the fact-check found** (each still on disk at Autopsy time):
- The map card still says the window is "provisionally A ... not final" (line 63) and lists window and offline-vs-launch as "Not yet specified" (lines 68-69) [A2]. Five entries copied this [A13].
- The planning-session entry still says no DEM was downloaded, QGIS was not opened, and window A is only provisional [A12].
- The `grampians-data-sources` doc says "no Grampians coverage" in one line and `unverified` in five others [A13 data-sources].
- The geology doc still leaves the Patch location open [A13 geology].

**Found by this Autopsy, not by the fact-check:** the M04 card still aims to "prove runtime terrain creation in a Shipping build" [A14], while Plan.md now ships baked terrain ([A7] lines 7, 60). Plan.md still says the determinism test is "deferred to M02" ([A7] lines 40, 104), while the map card says it runs in M04 ([A2] line 55). Plan.md calls OSM a candidate to check later ([A7] line 52); the data-sources doc says avoid [A18].

### Decisions revisited

| Decision | Before | After | Source |
|---|---|---|---|
| Terrain route | Rules from DEM numbers (the Plan.md approach) | Simulate the forces, calibrate against the DEM | [A12] line 21; [A2] line 62 |
| When terrain is made | Research recommended a coarse simulation at launch | Offline in the editor, shipped baked; launch is Nice | [A13 terrain]; [A7] lines 13, 60, 98 |
| Window | Agent does not pick (A, B, C proposed) | Provisional A, then chosen A from 10 m Vicmap | [A2] line 63; [A7] line 114 |
| Shipping spike and determinism test | Deferred to M02 (M01) | Planned in M02, run in M04 | [A16]; [A2] line 55 |
| Biome Core | Research recommended not using it | Stays enabled until the M04 spike | [A13 deps]; [A8] line 29 |
| `reference-gaps` and M02 close | Open grill question 7 | Does not block M02 | [A9] line 48 |

### Fact-check flags

All 11 card entries were fact-checked by a fresh opus session; each had 2 to 5 flags [A13]. The planning-session entry is still `unchecked` [A12]. Grouping by this Autopsy:

| Pattern | Entries |
|---|---|
| Stale window state ("not chosen" or "provisional") | geology, topography, rock-materials, evc, install [A13] |
| No verification record on the card; date is the commit date | geology, topography, data-sources, terrain, deps, rock-materials, evc; ref-images `verified` is uncommitted [A13] |
| Claim rests on something not on disk (live pages, a session answer, an unsaved test) | data-sources, pcg-biome, deps, install, ref-images [A13] |
| Source doc contradicts itself, or the entry misreads it | data-sources (GA), evc (big layer), topography ([G] not [D]), terrain (rock-layer "Yes"), pcg-biome (Dynamic Wind), pcg-meshterrain (RVT) [A13] |
| Reason or claim stretched beyond the source | terrain (reasons on the wrong decision), topography (SRTM inference), deps ("fixed" vs recommended), install (added qualifier) [A13] |
| Wrong citation, tag or count | geology, deps (no tag), pcg-meshterrain (no line number), evc (wrong section), data-sources (6 rows), install (`.gitignore` line), rock-materials (13 vs 20 photos) [A13] |

Main pattern: decisions and measurements made on 2026-11-17 reached `Plan.md` and the install card, but not the map card or the research docs, so drafters quoted the stale copy [A13][A2][A7].

### M01 proposals: what happened

| M01 proposal [A16] | In M02 |
|---|---|
| 1. Commit `.claude`, Plan, Scope, Journal | Plan, Scope and the M01 Journal committed [A4][A5]; `.claude` hooks, settings, marketplace and skills still untracked, and the `PGenAusLandscape.cpp` change still uncommitted [A6] |
| 2. Give the Shipping spike an owner | Spike plan written in M02, run in M04 [A2]; M04 card wording is stale [A14] |
| 3. Settle the M01 map status | `verified` [A17] |
| 4. One review wave owning the editor | No Reviews ran [A10] |
| 5. Check linked files before "reason not recorded" | Fact-check still found reason errors [A13 terrain] |
| 7. Capture reviewer-session usage | Not done (below) |

Proposal 6 (ask when wording and purpose differ; sweep toolsets) has no M02 evidence either way.

### Process changes proposed for M03

For the author to accept or reject. Each traces to the evidence above.
1. Before M03 drafting, update the stale lines: map card lines 63 and 68-69, M04 card line 18, Plan.md lines 40, 52 and 104, the planning entry, and the data-sources and geology docs [A2][A14][A7][A12][A13].
2. When a decision or measurement changes, update every card and doc that states the old value in the same session, not only `Plan.md` [A13].
3. Save the script and output behind each measured claim (window slope numbers, GA NoData test) in `Tools/` or `Resources/Docs/Research/` [A13 install].
4. Add one line to each card when it is verified: who, date, what was checked [A10][A13].
5. Decide whether `reference-gaps` leaves M02 or the Destination changes, then close the M02 map [A2][A9].
6. Re-check the four M03 cards made 2026-11-13 against the 2026-11-17 decisions before M03 starts [A15][A2].
7. Commit the working tree and the `.claude` files [A6].
8. Rule on open calls: the EVC benchmark's non-commercial licence, the one-email rock-colour source, and the calibration method questions ([A13 evc, rock-materials]; [A7] line 109).

### Reviewer context usage

Reviewer context-usage evidence: not captured; author to run these if wanted. `PROCESS.md` asks for `ponytail-review`, `/insights`, `/usage`, `/skill-doctor` and `/context` output [A1]; none is on disk. This Autopsy states no token or cost figures.

### Evidence

- [A1] `Resources/Docs/Journal/PROCESS.md` ("Milestone autopsy", lines 31-43)
- [A2] `Resources/Docs/Kanban/m02-research-phase-2026-11-11.md` (line 3 `in-progress`; line 28 Destination; lines 32-47 card table and waves, rows 9-12 marked "added"; line 55 spike run in M04; lines 60-65 decisions 2026-11-17, line 62 M03 approach, line 63 window provisional; lines 67-71 "Not yet specified")
- [A3] `git diff` of the map card (row 12 `reference-gaps` added, uncommitted)
- [A4] Commit `5738348` (2026-11-17 13:13; Plan, Scope, CLAUDE.md, ProjectBrief, install card, map card, Journal decision record)
- [A5] Commit `e8c0fad` (2026-11-17 17:54; message "DEM window A chosen; install-dependencies verified")
- [A6] `git status`, `git diff --stat` and `git ls-files .claude`, run 2026-11-17 at Autopsy time (this file +561 lines uncommitted; `reference-images` `ready-to-test` to `verified`; `.gitignore` `Tools/data/`; `PGenAusLandscape.cpp`; `.claude` hooks, settings, marketplace, skills untracked; only `render-svg.ps1` and `pgen-unreal/SKILL.md` tracked)
- [A7] `Resources/Docs/Plan.md` (lines 7, 13, 18, 40, 52, 60, 98, 104, 105, 108, 109, 114)
- [A8] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--install-dependencies.md` (lines 29, 39, 41, 43, 47)
- [A9] `Resources/Docs/Kanban/m02-research-phase-2026-11-11--reference-gaps.md` (line 3 `ready-to-test`; grill outcome lines 41-49, line 48 timing; Build notes lines 66-86)
- [A10] `grep -c '^## Review'` on every M02 child card: 0 for all 12; the only ruling is `pcg-meshterrain-engine` line 43 "Author ruling (2026-11-17)"
- [A11] Frontmatter `status:` of the 12 M02 child cards (11 `verified`, `reference-gaps` `ready-to-test`)
- [A12] This file, planning-session entry (line 13 What was done; line 21 rules-from-DEM row; line 28 window row; line 40 Scope/CLAUDE.md edits; Fact-check line 61 `unchecked`)
- [A13] This file, the Fact-check sections of the 11 card entries: geology, topography, data-sources, terrain, pcg-meshterrain, pcg-biome, deps, install, rock-materials, ref-images, evc
- [A14] `Resources/Docs/Kanban/m04-seeded-terrain-2026-11-11.md` line 18
- [A15] `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--{forces-to-fields,graph-params-test,parameter-schemas,toolsets-survey}.md` (created 2026-11-13, `ready-to-test`); `m03-terrain-modelling-2026-11-11.md` `backlog`
- [A16] `Resources/Docs/Journal/m01-project-setup-evidence.md`, Autopsy "Process changes proposed for M02" (lines 449-458)
- [A17] `Resources/Docs/Kanban/m01-project-setup-2026-11-11.md` frontmatter `status: "verified"`
- [A18] `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-data-sources.md` line 12 (OSM: "avoid")

### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-17
- Unsupported claims (flagged for the author, not blocking):
  - "a real 10 m height clip of the chosen window [A8][A7]" : the clip is of the Grampians, not of the window. [A8] line 47 gives the clip area as 142.17-142.74 E, 37.44-36.99 S (about 50 km across), and [A7] line 114 calls it the "Grampians clip".
  - "five entries repeated stale 'window not chosen' lines [A13][A2]" and the pattern row listing geology, topography, rock-materials, evc, install : four card entries are stale on the window (geology, topography, rock-materials, evc). The install entry states A as chosen; its flag is about the missing 10 m script and a conflict with the map card, not a stale window.
  - "Five entries copied this [A13]" (the map card's "provisionally A" line) : of the card entries, only topography cites the map card for it (the planning entry also relies on it). Geology, rock-materials and evc took their stale state from their own research docs or cards.
  - "each had 2 to 5 flags" and "caught real errors in every one of the 11 card entries [A13]" : the pcg-meshterrain fact-check has one unsupported claim (one route row with no line number). Its RVT item is marked "Supported", a simplification, and its line-number item is a spot-check confirmation.
  - Pattern row "Source doc contradicts itself, or the entry misreads it ... pcg-meshterrain (RVT)" : the pcg-meshterrain fact-check calls "no RVT" supported by the transcript, a simplification, not a contradiction or misreading.
  - Pattern row "Wrong citation, tag or count ... rock-materials (13 vs 20 photos)" : the fact-check says 13 was card text and "true at the time"; 20 is the later count. Not a wrong count.
  - Pattern row "No verification record on the card" : omits pcg-biome, whose fact-check also says "with no verification record".
  - Wrong-assumption row GA 5 m, "Caught by: builder, 2026-11-17" : no source names who ran the NoData test. [A7] line 108 gives the date only. The attribution is not on disk.
  - Wrong-assumption row "PCG point 'Steepness' is slope" : no source shows anyone held this assumption. The pcg-biome research doc (line 10, line 60) reports it as a trap up front.
  - Decisions-revisited row "Shipping spike and determinism test, Before: Deferred to M02 (M01) [A16]" : [A16] lines 449-458 (proposal 2) say "settle whether it belongs to M02 or M04", not "deferred to M02". The "deferred to M02" wording is in `Plan.md` lines 40 and 104 [A7].
  - [A2] description "rows 9-12 marked 'added'" : row 12 (`reference-gaps`) reads "excluded from closing M02 by its own card", with no "added". Its 2026-11-17 date is in the card's frontmatter `created`, not the map card.
  - "Written 2026-11-17 [A1]" : [A1] is `PROCESS.md`, which gives no date for this Autopsy.
  - "cards closed on your word [A10]" : [A10] shows only that no card has a Review section. That the author closed them is not recorded on disk except the pcg-meshterrain ruling (line 43); the reference-images skim rests on a session answer (see that entry's Fact-check).
  - "Proposal 6 ... has no M02 evidence either way." : no tag.
  - "Stale docs the fact-check found (each still on disk at Autopsy time)" and proposal 1 : true at `e8c0fad`. The working tree now (uncommitted, another session) has the map card window line changed to "chosen" (line 64), the "Not yet specified" window and offline lines removed (line 69 now says GA 5 m is settled), and the data-sources doc lines 10, 22, 43, 89 and 97 updated to "no Grampians coverage". Those parts of proposal 1 may already be done.
  - Confirmed against sources: 11 of 12 child cards `verified`, `reference-gaps` `ready-to-test`, map card `in-progress`, M01 map `verified`; 0 `## Review` sections on all 12 cards and the one "Author ruling (2026-11-17)" at pcg-meshterrain line 43; the 8 planned cards, two waves and grilled install (map card line 47); cards 9-10 added 2026-11-13 and 11 on 2026-11-17 (map card), `reference-gaps` created 2026-11-17; the row-12 diff is uncommitted; commits `5738348` 2026-11-17 13:13 and `e8c0fad` 17:54 with the files named; the 11 card entries, `reference-images` `verified`, `.gitignore` `Tools/data/` and `PGenAusLandscape.cpp` uncommitted; only `render-svg.ps1` and `pgen-unreal/SKILL.md` tracked under `.claude`; the four M03 child cards created 2026-11-13 and `ready-to-test` with the M03 map `backlog`; install card at `5738348` with hillshade "not run" and at HEAD lines 39, 41, 43, 47; `reference-gaps` grill (8-row rock table, line 48 timing) and 7 photos, 5 outside the Grampians; `Plan.md` lines 7, 13, 18, 60, 98, 105, 108, 109, 114; terrain research's launch recommendation (its line 15); Biome Core; Python 3.14 wheels; the planning entry `unchecked` (line 61); the M01 proposals table rows and proposal 6; no token or cost figures stated; the 8 M03 changes are labelled "For the author to accept or reject" and the summary says "for you to accept or reject", so they read as proposals, not decisions.
  - Confirmed stale lines (found by the Autopsy): `Resources/Docs/Kanban/m04-seeded-terrain-2026-11-11.md:18` "Prove runtime terrain creation in a Shipping build", against `Plan.md:7` and `:60` (baked terrain). `Resources/Docs/Plan.md:40` "deferred to M02 pending research" and `Plan.md:104` "(Nice tier; deferred to M02)", against map card line 55 "run in M04". `Plan.md:52` OSM "Candidate only ... check the licence later", against `Research/m02-research-phase-2026-11-11--grampians-data-sources.md:12` "avoid".
- Author approved wording: no
