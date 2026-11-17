---
id: "m01-project-setup-2026-11-11--build-plan"
status: "verified"
priority: "high"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-12T02:00:22.645Z"
completedAt: null
labels: ["m01", "wayfinder:grilling"]
order: "a1"
---
# Draft build plan

Blocked by: m01-project-setup-2026-11-11--project-scope

Settle a rough plan for how the Patch will be built and write it as `Resources/Docs/Plan.md`. The user expects to use Unreal's PCG framework but does not yet know how best to; the plan decides that. Its choices (PCG graph structure, plugins, data pipeline, tooling) then inform the toolset, plugin, rules and skills cards, which should be re-checked against it.

The grilling session starts by researching how PCG is best used for large-scale landscape generation in the installed engine version (5.8), using the `research` skill where needed, and explains options to the user in plain terms before asking for decisions.

## Test & pass requirements

1. **Plan doc exists.** Check that `Resources/Docs/Plan.md` is present. Expected: it traces back to `Resources/Docs/Scope.md` and contradicts nothing in it.
2. **PCG approach.** Check the doc's stated approach. Expected: it says what PCG generates (terrain, vegetation scatter, other), what it does not, and why, with options considered and the reason one was chosen.
3. **Terrain method.** Expected: states how the 4×4 km heightfield is produced and how it is seeded, so the same Seed gives the same terrain.
4. **Real-data pipeline.** Expected: names the free or open-source Grampians data sources and how each feeds a generation rule.
5. **Generation timing.** Expected: states that generation runs at app launch in the Shipping build and how it meets the performance rule in Scope.md.
6. **Build order.** Expected: a rough sequence of stages, mapped to Tier (Must first), with a check for each stage.
7. **Tool and plugin implications.** Expected: lists the plugins, tools, rules and skills the plan needs, and flags any existing M01 card that must change as a result.
8. **Open questions.** Expected: anything undecided is listed as a placeholder, not guessed.
9. **Glossary.** Expected: new terms are added to `Resources/Docs/GLOSSARY.md` with no implementation detail.

## Build notes (2026-11-12)

- `Resources/Docs/Plan.md` existed from the grilling session. This pass checked it against the nine requirements by reading, then reconciled it with the finished `pcg-install` card: Stage 0 now shows the runtime spike and determinism test as still open, the plugin list matches `pcg-install`'s final list, PCGToolset/PCGPythonInterop/MeshTerrainMode are marked authoring-only, the empty-Mesh-Terrain gap and Scope's "Seeds may be dropped" note were added, and a Mermaid data-flow diagram was added. Glossary gained **PCG**.
- Not verified: Mermaid rendering; plugin list not re-read from `.uplugin` files; M02/M03 section untouched.
- For the tester: the deferred Stage 0 spike (pcg-install reqs 7 and 8) has no card yet and Stage 1 depends on it. Nanite and Lumen are not in the glossary.

## Review (2026-11-12, independent reviewer)

Read in full: `Plan.md`, `Scope.md`, `ProjectBrief.md`, this card. Partial: `Research/pcg-landscape-5.8.md` (grep for licence, Shipping and determinism lines), `pcg-install` card (grep), `GLOSSARY.md` (git diff), `PGenAusLandscape.uproject` (grep `"Name"`).

| # | Requirement | Result | Evidence |
|---|-------------|--------|----------|
| 1 | Plan exists, traces to Scope, no contradiction | **Fail** | Plan.md exists and cites Scope.md (line 3). But Scope.md:35 fixes the review Seeds as **42, 1337 and 2026**. Plan.md:105 lists "Which three review Seeds? (named at the first generator build, per Scope.md)" as open, and Plan.md:70 (Stage 2) says "the three review Seeds named". Scope says no such thing, so the plan contradicts it. |
| 2 | PCG approach | Pass | Plan.md:7-17: options A/B/C table with verdicts, Option B chosen by the user, generates terrain and scatter, not sky, lighting, camera or HUD, risk and fallback stated. |
| 3 | Terrain method and seeding | Pass | Plan.md:37-41: Seed-driven PCG graph, Seed is the only randomness, determinism marked unverified with a Stage 0 test. The node chain is listed as undecided (line 40), which is fine. |
| 4 | Real-data pipeline | Pass | Plan.md:45-53: Vicmap DEM (CC BY 4.0) feeds terrain rules, EVC (CC BY 4.0) feeds scatter rules, OSM is a candidate only. Licences match research lines 65 and 68. |
| 5 | Generation timing | Pass | Plan.md:57-60: launch-time generation in Shipping, how the 60 fps rule is met after loading (Scope.md:31), Shipping marked unverified. |
| 6 | Build order | Pass | Plan.md:66-76: Stages 0-8 mapped to Tier with Must first, each with a check. |
| 7 | Tool and plugin implications | Pass, with drift | The plugin list (Plan.md:80-81) matches the `.uproject` entries and the pcg-install table. Tools, rules, skills and cards to re-check are listed. Drift: Plan.md:85 still says pcg-install "must add core PCG and Mesh Terrain, mark PCGPythonInterop editor-only", which pcg-install has already done (its lines 46-56 and 61). The Stage 0 follow-up card still does not exist (no matching file in `Kanban/`); the plan flags this correctly. |
| 8 | Open questions as placeholders | Fail (same cause as 1) | Plan.md:100-106 lists real unknowns as placeholders. But the review-Seeds item is decided in Scope.md, so listing it as open is wrong. |
| 9 | Glossary | Unverified (gap) | `GLOSSARY.md` diff adds Patch, Seed, Tier, Review shots, Mesh Terrain, PCG, Scatter, Rule and Stage, with no implementation detail. Plan.md also uses Nanite, Lumen, DEM, EVC and "diorama edge", which have no entries. The card does not say whether engine product names or data acronyms count as "new terms", so I can't rule on this. The author should decide. |

**Verdict: failed.** To fix: make Plan.md:70 and :105 match Scope.md's Seeds (42, 1337, 2026), or have the author change Scope first. Update the stale pcg-install line at Plan.md:85. Have the author say whether Nanite, Lumen, DEM and EVC need glossary entries. Not checked: Mermaid rendering, and anything that needs the editor.
## Author sign-off (2026-11-12)

Closed by the author with the M01 milestone, ruling over the independent Review above. Status set to `verified` by author decision, not because every requirement passed. Items the Review marked failed or unverified are accepted as open and are recorded in that Review; those that need work are on the backlog or deferred to M02.
Plan.md Seeds contradiction was fixed the same day (Seeds demoted to Nice tier in Scope.md). Glossary-term question and the Stage 0 follow-up card remain open.
