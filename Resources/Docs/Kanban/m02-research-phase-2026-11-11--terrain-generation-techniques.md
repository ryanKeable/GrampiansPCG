---
id: "m02-research-phase-2026-11-11--terrain-generation-techniques"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vd"
---
# Terrain generation techniques

Blocked by: none

Research procedural terrain methods that could turn the geology rules into a 4×4 km heightfield: noise, hydraulic and thermal erosion, river-first hydrology, tectonic uplift models. Include the author's reference post `Resources/Docs/Research/Project Prales is a procedural wildernes.md` (its video and linked write-ups, where free to read). Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--terrain-generation-techniques.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines, with a picture (Mermaid) of the pipeline. Expected: present.
2. **Techniques table.** Check: one row per technique (what it does, what landform it makes, cost, determinism from a Seed, fit for Grampians sandstone ranges). Expected: same columns throughout, no equations.
3. **Open-source references.** Check: each named implementation or paper has a link and licence. Expected: free or open source only; licence conflicts with a shipped app flagged.
4. **Offline vs launch-time.** Check: the doc compares running the M03 simulation offline (ship rule numbers) against at launch (drive terrain), against Scope.md's "generation at launch" and the 60 fps rule. Expected: a table and a recommendation, labelled as a recommendation for the author.
5. **Seed discipline.** Check: the doc says which techniques draw randomness only from the Seed. Expected: stated, with determinism claims marked `unverified`.
6. **So what for the Patch.** Check: closing section. Expected: which technique maps to which formation process, and a candidate M03 pipeline.
7. **Open questions.** Check: listed as placeholders. Expected: none guessed.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes
- Wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--terrain-generation-techniques.md`: summary, Mermaid pipeline, 10-row techniques table, sources and licence table, Prales section, offline-vs-launch table with recommendation, seed discipline, so-what with candidate M03 pipeline, open questions.
- Checked licences through the GitHub API (fastscapelib GPL-3.0, flagged; SimpleErosion and terrainHydrology have none, flagged; the rest MIT; the erosion filter is MPL 2.0 per its blog post).
- Not verified: paper contents beyond abstracts and search summaries (Tzathas, Jako and the Cordonnier PDF were not opened; two fetches failed); paper licences; the Prales YouTube description; any determinism claim (all `unverified`); the launch-time cost of a stream power step; the rock-layer idea (mine, unsourced); Grampians geology claims (left to the geology card).
- No public Prales write-up or repo found.
- Believe pass: 1 to 7. Weakest: 2 (some cost cells are qualitative) and 3 (paper licences not checked line by line).
