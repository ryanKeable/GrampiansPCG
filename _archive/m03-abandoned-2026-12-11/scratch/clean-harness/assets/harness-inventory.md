# Harness inventory (2026-12-08)

Everything that shapes how Claude works on this project, apart from the generator code. Built by listing `~/.claude/`, `.claude/`, the repo root and `Resources/Docs/`. Hook purposes come from the file headers only; their full logic is `unverified`. This is the starting list for ticket 05.

## Global (`~/.claude/`)

| Element | Path | Fires / loads |
|---|---|---|
| Rules: CLAUDE.md (~30 bullets) | `CLAUDE.md` | Every session |
| Pointed-at docs | `ORCHESTRATION.md`, `PROTOTYPE-PROCESS.md`, `UNITY-ARCHITECTURE.md` | When CLAUDE.md triggers fire |
| Prompt-time rule injection | `settings.json` UserPromptSubmit `echo` ("Ask only about choices…") | Every prompt |
| Quota hooks | `hooks/quota/agent-model-nudge.cjs` (no subagent without `model`), `agent-build-brief.cjs` (no build brief without `Owns:`), `session-age-check.cjs` | Agent calls; every prompt |
| Guards | `hooks/rules-guard.cjs` (no worktrees; delegate-dirs), `parallel-guard.cjs` (ticket before edits), `block-destructive-git.cjs`, `guard-images.cjs` (60 KB per image, 40 per session) | Tool calls |
| Unity hooks (Unity projects) | `hooks/unity/package-router.cjs` (every prompt), `unity-yaml-guard.cjs` (every edit and shell call), `unity-telemetry-hook.cjs`, `unity-hang-diagnose.cjs`, `tooltip-guard.cjs` | Fire in this project too |
| GitNexus | `hooks/gitnexus/gitnexus-hook.cjs` (on Grep, Glob, Bash; injects related symbols), MCP server, `.gitnexus/` index | Searches |
| Plugins | `ponytail@ponytail` (SessionStart mode injection), `mattpocock-skills` | Every session |
| Output style | `outputStyle: Explanatory` (insight boxes) | Every reply |
| Session settings | auto mode rules, `effortLevel`, `autoCompactWindow`, `autoCompactEnabled`, `permissions`, `modelSettings` | Always |
| Global skills (~30, mostly Unity and Blender) | `skills/` (including `milestone-build-loop`, `wayfinder-ticket`, `prototype-fast`) | Listed every session |
| Status line | `statusline.cjs` | Always |
| Auto-memory | `projects/D--Unreal-Projects-PGenAusLandscape/memory/` (19 files, index loaded each session) | Every session |

## Project (`D:\Unreal\Projects\PGenAusLandscape`)

| Element | Path | Notes |
|---|---|---|
| Rules: project CLAUDE.md | `CLAUDE.md` | Still says "M03 follows the fresh-start brief", "unattended", "Seed 42 only" (stale per retro 04) |
| Asset hooks (with tests) | `.claude/hooks/asset-guard.cjs`, `asset-snapshot.cjs`, `asset-snapshot-restore.cjs` | Unused for M03 (retro 04) |
| Project plugin and SessionStart context | `unreal-engine-skills-for-claude-code@pgen-local`, Unreal context hook | Every session |
| Project skills | `.claude/skills/journal` (never fires: no M03 card `verified`), `pgen-unreal`, `ue-cpp-*`, `ue-cpp-SOURCES.md` | |
| Picture pipeline | `.claude/scripts/render-svg.ps1` | CLAUDE.md requires it for SVGs |
| MCP | `.mcp.json` (unreal, gitnexus); `settings.local.json` (`enabledMcpjsonServers`, permissions) | |
| Generator process docs | `Tools/relief/ARCHITECTURE.md` §3-6 (guardrails, phase gates); `Tools/relief/VALIDATION.md` (standing rulings, data and visual gates, run loop, milestone, handoff, commits) | Engine sections (ARCH §1-2, VALIDATION §1) go to ticket 02's compare step |
| Frozen-measure enforcement | `Tools/gen/reference_stats.json` plus its hash test | The freeze is harness; the measures are engine |
| Process docs | `Resources/Docs/Plan.md` (still describes Landlab), `Scope.md`, `VISUAL-EXPLANATIONS.md`, `geology-spec.md`, `Resources/Schemas/landforms/elements.md` ("approximate" rule), `Handoff/m03-fresh-start-brief.md` | |
| Kanban process | `Resources/Docs/Kanban/` conventions (status is the only truth; ready-to-test with no tester) | |
| Journal and Autopsy process | `Resources/Docs/Journal/`, `journal` skill | |
| Handoff mechanism | handoff skill, "copy rulings unchanged" rule, 107 KB orchestration plan, 93+ Handoff docs | Lost the crest ruling and the clean-rules advice |
| Repo plumbing | `.gitignore` (`Tools/data/*`, so deletes there are permanent), `.ignore` (search excludes), `.gitattributes` (LFS), `.git/hooks` (LFS only) | |
| Other agent folders | `.agents/skills/` (empty), `skills-lock.json` (empty) | |
