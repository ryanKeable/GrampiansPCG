---
id: "m01-project-setup-2026-11-11--skills-hooks-research"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-12T13:00:00.000Z"
completedAt: null
labels: ["m01", "wayfinder:research"]
order: "a2G"
---
# Investigate Unreal skills/hooks for Claude + Unreal MCP

Blocked by: [Integrate Unreal MCP with Claude](m01-project-setup-2026-11-11--unreal-mcp-claude.md)

Research which existing skills, plugins, hooks and MCP toolsets (Claude Code side, Unreal editor side, and the UE 5.8 MCP plugin) are worth adopting for Unreal C++ and asset work with Claude, and which gaps we would have to write ourselves. Research only: nothing is installed or built here. Run by a sonnet subagent with the `research` skill.

## Test & pass requirements

Findings are saved to `Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md` and linked from the card.

1. **Candidate table exists.** Check: open the findings file. Expected: one row per candidate (Claude skill/plugin/hook, Unreal editor-side tool or script, MCP toolset/plugin) with: what it does, primary-source link, licence, maturity (last update), and a verdict of adopt, adapt or skip with a one-line reason.
2. **Gaps list exists.** Check: findings include a "gaps" section. Expected: things no candidate covers, i.e. what we would have to write ourselves.
3. **Hook topics each answered.** Check: findings have a section per topic: (a) binary asset protection (stop hand-editing `.uasset`/`.umap`, force edits through MCP), (b) editor contention (avoid simultaneous agents hitting the editor/assets, locking or queueing), (c) compile/verify after C++ edits, (d) Unreal style/architecture rules injection before C++ edits. Expected: each has either candidates or an explicit "nothing found", plus a recommended approach.
4. **UE 5.8 MCP surface covered.** Check: findings list what toolsets the built-in `ModelContextProtocol` / `MCPClientToolset` plugins expose and which gaps skills or hooks would need to fill. Expected: sourced from Epic docs or the engine plugin, not memory.
5. **Free / open source only.** Check: every adopt/adapt verdict has a licence stated. Expected: no paid or closed candidate is recommended (brief dependency rule); any excluded ones are listed as skipped with the reason.
6. **Sourced and spot-checked.** Check: the reviewer picks 3 claims at random and follows their links. Expected: all 3 are supported by the cited primary source; no uncited claims in the table.

## Re-check against Plan.md

From `Resources/Docs/Plan.md`: add to the gaps list if nothing is found:
- A determinism check (generate a Seed twice, compare heights).
- An offline step that reduces DEM/EVC data to rule numbers.
- PCG graph inspection through the Unreal MCP. The `unreal-mcp-claude` build notes show `PCGToolset.PCGToolset` and `PCGSpatialToolset` already connected (CreateGraph, SpawnGraphInstance); confirm whether they also read and edit graph nodes.
## Findings

[Skills/hooks research findings](../Research/m01-project-setup-2026-11-11--skills-hooks-research.md)

## Build notes

- Findings file has the base report plus Addenda 2-4 (Epic MCP doc, extra scope, Unreal Fest talk transcript, Project Prales Reddit post). Addenda 2-4 were added from user-supplied sources and follow-up questions.
- Builder self-check against the six requirements: 1-5 pass; 5 carries one caveat (engine toolsets are closed under the UE EULA but already part of the engine, noted in the file). Spot-check done on 3 claims (Epic skills plugin licence/date, asset-seatbelt licence/date, `LiveCodingToolset.CompileLiveCoding` in local 5.8.4 source): all supported. This is not the independent review; the reviewer should pick their own 3.
- Not verified: remaining table rows, Epic docs (headed UE 5.9, so 5.8 behaviour unconfirmed), `Build.bat` flags, headless automation flags. Listed in the file.
- User decisions recorded in the file: enable three toolsets and guard writes; single editor-owner agent; determinism check nice-to-have.
- Follow-up cards: [Install tier-1 Unreal tooling](m01-project-setup-2026-11-11--unreal-tooling-tier1.md) (build, M01) and [Unreal tooling backlog](backlog-unreal-future-skills-tools-2026-11-12.md) (unscheduled).
