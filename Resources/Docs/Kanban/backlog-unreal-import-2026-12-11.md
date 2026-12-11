---
id: "backlog-unreal-import-2026-12-11"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "author"
order: "c4"
---
# Unreal import: the generator's heights into Mesh Terrain

Cut from M03 when it closed as a fail (the author, 2026-12-11: "closed as a fail with the unreal import cut to another card"). Holds M03's old Unreal half:
- `m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain` (verified: Texture Patch modifier over MCP, within 0.1 cm): the proven route.
- `m03-terrain-modelling-2026-11-11--grampians-generator--export-contract` (ready-to-test, built for the old engine): tracked importer, mirror marker.
- `m03-terrain-modelling-2026-11-11--editor-module` and `--pcg-terrain-graph` (backlog; written for the old calibrated simulation, to be rewritten).

## Five parts (proposed, for the author to confirm or edit)
- **Goal:** a Seed's heights from the new generator (`Kanban/m03n-terrain-by-forms-2026-12-11.md`) land in Mesh Terrain in the editor, the right way round.
- **Done:** the four Seeds open in the editor and the author sees each one matches its 20 m picture (no mirror, no step at the edge).
- **Don't touch:** the generator's shapes; Shipping and baking (M04).
- **Proof:** an editor screenshot per Seed beside its hillshade; heights read back at 5 points within a stated tolerance.
- **Where seen:** the verified import spike; the export contract card.

Open: which milestone holds it (M04 "Seeded runtime terrain" is the nearest), and whether it waits for the rebuild or uses the crest layer's heights now.
