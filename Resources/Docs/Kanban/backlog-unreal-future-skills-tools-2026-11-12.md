---
id: "backlog-unreal-future-skills-tools-2026-11-12"
status: "backlog"
priority: "low"
assignee: null
epic: null
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-12T00:00:00.000Z"
completedAt: null
labels: ["backlog", "wayfinder:task"]
order: "c0"
---
# Unreal tooling backlog: future skills and tools to build or install

Not tied to a milestone. Parked list from the M01 research (`Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md`). Split an item into its own card when the milestone that needs it starts. The "install now" set is in [Install tier-1 Unreal tooling](m01-project-setup-2026-11-11--unreal-tooling-tier1.md).

## Items (roughly in order of expected need)

1. **Compile gate.** Hook or end-of-task check that builds after C++ edits and feeds errors back (Live Coding when the editor is open; `Build.bat` otherwise). Needs verified flags and a check on building with the editor open. Needed when C++ editing starts (M03/M04).
2. **Headless lane.** Run plain C++ logic tests with `UnrealEditor-Cmd -nullrhi`; run PCG/landscape generation in a real editor (`-RenderOffscreen` if unattended). Verify the automation command flags and whether PCG/landscape work under `-nullrhi`.
3. **DEM/EVC to rule numbers.** Offline script outside the editor, producing a reviewed numbers file the generator reads. No candidate exists; GIS library choice not yet researched. Needed for M07 (M05 before the 2026-12-14 renumberings). Must cite real data (Scope.md).
4. **Landscape / heightmap writing tools.** No engine toolset writes landscape heights. If built as custom MCP tools, follow Epic's checklist: derive `UToolsetDefinition`, set `AIAccessMode`, return async results for long work, add list functions beside get/set, return informative errors.
5. **Save and undo wrapper for PCG edits.** `PCGToolset` has neither; plain `call_tool` edits are not reliably undoable.
6. **Scatter grounding check.** Assert that every placed instance touches the surface (floating plants were seen in a comparable Claude-built project). Needed for M08 (M06 before the 2026-12-14 renumberings).
7. **Determinism check (nice-to-have).** Same Seed twice gives identical output; prefer hashing the generated data over diffing heights; host as a C++ automation test via `AutomationTestToolset`. Epic claims PCG output is deterministic, which is unverified here.
8. **Screenshot feedback loop for landscape work.** Epic's lighting skill only worked with screenshot iteration. Needs a user decision on the screenshot rule (current rule: validation only, not look-and-feel).
9. **Unreal architecture rules doc plus injection hook.** A short `UNREAL-ARCHITECTURE.md` and a PreToolUse hook on `Source/**` edits that injects a rule digest once per session. Alternative: a project skill plus a CLAUDE.md line.

## Deferred or not planned
- Editor lock hook: single editor-owner agent already enforced by the kanban flow.
- `UAgentSkill` assets: binary; keep skill text in `.claude`.
- Community MCP servers, Perforce/Plastic/Diversion: skipped in the research.

## Test & pass requirements

Not applicable until an item is split into its own card; each split card writes its own numbered requirements.
