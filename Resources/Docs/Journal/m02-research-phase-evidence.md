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
