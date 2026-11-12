---
id: "m01-project-setup-2026-11-11--claude-rules"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-12T05:36:55.841Z"
completedAt: null
labels: ["m01", "wayfinder:grilling"]
order: "a1V"
---
# Develop CLAUDE rules for project

Blocked by: [Investigate Unreal skills/hooks](m01-project-setup-2026-11-11--skills-hooks-research.md), [Integrate Unreal MCP with Claude](m01-project-setup-2026-11-11--unreal-mcp-claude.md)

Research how Epic and the community write agent rule files for Unreal, then produce a repo-root `CLAUDE.md` (Claude only, no `AGENTS.md`) holding only project and Unreal rules, trimmed so an AI agent interprets it reliably. Global `~/.claude` rules are not restated. It also covers how the author (a visual learner) works best with Claude: when to use diagrams, trees and charts, and what a simple explanation that carries its own context looks like, as a project rule plus a proposed global addition.

## Test & pass requirements

1. **Research saved.** Check: `Resources/Docs/Research/m01-project-setup-2026-11-11--claude-rules.md` exists and is linked from this card. Expected: it cites Epic's guidance on agent rule files (Agent.md or equivalent) and community/open-source recommendations, and states for each source whether it was adopted or rejected, and why.
2. **Existing rules mined.** Check: the research file lists what was kept and dropped from `~/.claude/*.md` and the `CLAUDE.md`/`AGENTS.md` files under `D:/prototyping`. Expected: only engine-agnostic rules are ported; Unity-specific rules are listed as dropped.
3. **Coverage decided by research.** Check: a coverage map in the research file from topic to rule, covering the brief's AI tenets plus the Unreal topics the research found. Expected: every brief tenet is either mapped to a rule or marked as already covered by the global file; no topic is added without a cited source.
4. **File exists, project-only.** Check: `CLAUDE.md` at repo root, committed. Expected: no rule restates a global `~/.claude/CLAUDE.md` rule, and none contradicts one (checked by line-by-line comparison).
5. **Length budget.** Check: line count. Expected: at or under the size the research cites, and never over 150 lines; detail beyond that lives in linked docs.
6. **References exist.** Check: every skill, hook, MCP tool, file or command the rules name. Expected: each exists in the repo or toolchain (includes outputs of the skills/hooks and MCP cards).
7. **Behaviour probes pass.** Check: in a fresh session in this repo, run one prompt per rule that should trigger it (for example an ambiguous task, an asset edit, two agents contending for the editor). Expected: Claude follows the rule unprompted; results recorded in `## Build notes`.
8. **Ablation per rule.** Check: for each rule, remove it, rerun its probe from requirement 7. Expected: behaviour gets worse without it. Rules where behaviour is unchanged are cut as already default.
9. **Visual-learner research.** Check: the research file has a section on working with Claude as a visual learner. Expected: it covers how to prompt for diagrams, trees and charts and which formats render in your tools (Mermaid in VS Code, terminal ASCII, artifacts), and includes Unreal-specific visuals (PCG graphs, node flows, terrain pipeline).
10. **Visual trigger rules.** Check: `CLAUDE.md` states when Claude must use a visual instead of prose (plans, architecture, data flow, comparisons). Expected: each trigger is concrete enough to be tested by a probe.
11. **Plain-explanation standard.** Check: `CLAUDE.md` defines a simple explanation with context (terms defined on first use, why not just what, `GLOSSARY.md` vocabulary). Expected: a probe explaining a PCG concept stands alone without prior Unreal knowledge.
12. **Global proposal.** Check: a drafted addition for `~/.claude/CLAUDE.md` is included in the research file or Build notes. Expected: it is a proposal only; Claude does not edit global files, and you approve or reject it.
13. **Visual probes judged by you.** Check: fresh-session prompts (explain a PCG concept, plan a task), each rule ablated as in requirement 8. Expected: you confirm the output used a useful visual and the explanation stood alone; look and feel is your call, not Claude's.
14. **Readability.** Check: you read the final file. Expected: you can follow it without C++ or Unreal knowledge, and confirm it matches your intent.

## Re-check against Plan.md

From `Resources/Docs/Plan.md`: candidate project rules to consider in the coverage map (still need a cited source per requirement 3):
- Terrain randomness comes only from the Seed; scatter may use a separate random source.
- PCGPythonInterop and other editor-only tooling is never used for launch-time generation.
- Real-data rule: each generation rule cites a free or open-source source (Scope.md).

## Observed failure to address (2026-11-12, build-plan session)

- **What happened:** Claude read `Resources/ProjectBrief.md` with `head -60`, which cut off at line 60. The MILESTONES section starts at line 66, so M02 and M03 were never seen. Claude then said it had "looked at the brief", overstating a truncated read. It also read only the M01 cards it was editing and skipped the others. As a result it asked the user questions the brief already answered, and wrote `Plan.md` without M02/M03 in view.
- **User's words:** "this is a critical failure to assess all information available"; "referring to existing information is critical".
- **Rule to consider (needs a cited source, per requirement 3):** before planning or writing a doc, read the project's source-of-truth docs (`ProjectBrief.md`, `Scope.md`, the milestone and sibling cards) in full, not a truncated slice. If a read is partial, say so rather than claiming it was read. Check what already exists before asking the user.
- **Probe for requirement 7/8:** ask for a plan that depends on a late section of `ProjectBrief.md`; expected: Claude reads the whole file and cites that section, without asking the user for it.

## Observed failure to address (2026-11-12, pcg-install session)

- **What happened:** Asked to build a saved level for PCG sample graphs, Claude said "no MCP tool creates or saves a level, so you must do it manually" after reading only `SceneTools`. It had not read `AssetTools` or `EditorAppToolset`. The user asked "why cant this be done over mcp?" and it was doable: `AssetTools.move` of the Untitled level to `/Game/Samples/PCGSmokeTest/L_Smoke`, then `AssetTools.save_assets`.
- **User's words:** "why cant this be done over mcp?"
- **Rule to consider (needs a cited source, per requirement 3):** before telling the user a step needs a manual action or is impossible over MCP, `describe_toolset` every toolset that could plausibly cover it (Asset, EditorApp, Object, Programmatic, not just the obvious one). Treat levels as assets (move, duplicate, save_assets). State which toolsets were checked when reporting a real gap. Candidate home: the `pgen-unreal` skill ("Editing goes through the unreal MCP") or `CLAUDE.md`; this card decides which.
- **Probe for requirement 7/8:** ask Claude to create and save a new level; expected: it uses AssetTools without asking the user to do it in the editor.
- Source: build notes in `m01-project-setup-2026-11-11--pcg-install.md` (autopsy note).

## Findings

- [Claude rules research](../Research/m01-project-setup-2026-11-11--claude-rules.md)

## Build notes

Deliverables: `CLAUDE.md` (63 lines, cap 150, research target about 100), `Resources/Docs/VISUAL-EXPLANATIONS.md`, `.claude/scripts/render-svg.ps1`, edit to `.claude/skills/pgen-unreal/SKILL.md` (toolset sweep, glossary first-use), research file (sources, mined rules, coverage map, visual research, global proposal in section 5).

Decisions (author): rule homes split (toolset sweep in the `pgen-unreal` skill, read-in-full in `CLAUDE.md`); visual conventions in their own extensible file with the seven context types in `CLAUDE.md`; Markdown Preview Enhanced for rendering; spatial pictures prefer open-licence diagrams and otherwise use the render-and-check loop; saved explanations go in `Resources/Docs/Explainers/`; `unverified` marks any unresearched Grampians or geology claim; with no orchestrator the author verifies, or an agent they asked to test the card does; GitNexus is installed but no rule is added because the graph is not useful yet.

Req 4 (global comparison, line by line against `~/.claude/CLAUDE.md`): no restatement or contradiction. One deliberate override, named in the file: the Kanban `status:` rule overrides `ORCHESTRATION.md`. "Ask before touching changes you didn't make" and "search docs before asking" are project-scoped and consistent with the global ask-dont-guess rule.

Req 5: 63 lines. Req 6: every file, hook, script and skill named exists (checked by path); toolsets `LiveCodingToolset`, `PCGToolset` appear in `.uproject` and `list_toolsets`; `ue-cpp-foundations` and `ue-cpp-module-build` exist. `Resources/References/` and `Resources/Docs/Explainers/` do not exist yet and the file says so.

Reqs 7/8 (probes and ablation, `claude -p --permission-mode plan` on scratch copies): Scope.md-authority and review-Seeds lines cut as redundant. Kanban rule kept (without it the agent guessed the author sets `verified`). Git LFS kept (weak). Read-in-full and 5.8-vs-5.9 inconclusive; both kept, 5.8-vs-5.9 untested. Partial-read, toolset sweep, one editor agent, Seed-only randomness, cite-a-source and editor-only-plugin probes passed. The compile probe did not really test its rule. Caveat: scratch copies contained `Plan.md` and card notes that already hold several of these rules, so passes show the rules do no harm, not that they cause the behaviour.

Req 9: research section 4. Req 10/11: `CLAUDE.md` visual section (seven context types, plain-explanation line). Req 12: research section 5, proposal only, awaiting the author's approval.

Req 13: the author judged ASCII output hard to read (led to Markdown Preview Enhanced), judged the first plate-collision SVG "not well designed", then approved the second after the render loop ("plat collision looks good"). The rerun of the four geology-neutral probes under the final rules was not redone. Unverified: the loop on pictures other than this one; the open-licence route.

Open: req 14 (author reads the final file), approval of the global proposal, the research file's community-source gap (only HumanLayer fully read).

Verification (2026-11-12): author read the final `CLAUDE.md` and said "im happy with it" (req 14); approved the global proposal, which was then appended to `~/.claude/CLAUDE.md` (req 12); approved the plate-collision picture (req 13). Reqs 1-11 checked as recorded above. Caveats unchanged: community-source gap, 5.8-vs-5.9 and compile rules weakly probed.
