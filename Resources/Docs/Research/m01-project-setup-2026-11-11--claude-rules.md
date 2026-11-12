# Research: CLAUDE.md rules for PGenAusLandscape (M01)

Date: 2026-11-12. Research only; no CLAUDE.md written, no global file edited. Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--claude-rules.md` (14 requirements; this file serves 1, 2, 3, 9, 12 and feeds 5, 10, 11).

Tags used for local sources:
- **SH** = `Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md` (cited by section; "A1/A2/A3/A4" = Addendum 1-4).
- **TALK** = `Resources/Docs/Research/Integrating MCP into the Unreal Editor transcripts.md` (Epic, Unreal Fest 2026; auto-captions; timestamps mm:ss).
- **BRIEF** = `Resources/ProjectBrief.md`. **PLAN** = `Resources/Docs/Plan.md`. **CARD** = the card above. **GLOSS** = `Resources/Docs/GLOSSARY.md`.
- **SKILL** = `.claude/skills/pgen-unreal/SKILL.md`. **SET** = `.claude/settings.json`. **GUARD** = `.claude/hooks/asset-guard.cjs`. **SNAP** = `.claude/hooks/asset-snapshot.cjs`.
- **MEM** = https://code.claude.com/docs/en/memory. **BP** = https://code.claude.com/docs/en/best-practices (both fetched 2026-11-12; the page text was read through a summarising fetch tool, then the quoted lines were checked in the saved output).

Read status (honest): read in full: CARD, BRIEF, PLAN, GLOSS, SH, TALK (to its end; the file's last lines are page chrome), SKILL, SET, GUARD, SNAP, `ORCHESTRATION.md`, `PROTOTYPE-PROCESS.md`, `UNITY-ARCHITECTURE.md`. NOT re-read from disk: `~/.claude/CLAUDE.md` (30 lines; I used the copy injected into my context at session start, which I believe is identical). `asset-guard.test.cjs`, `asset-snapshot.test.cjs`, `asset-snapshot-restore.cjs` not read. `D:\Prototyping` partial: see section 2.

## 1. Sources (card req 1)

| # | Source | Link / path | Verdict | Why |
|---|---|---|---|---|
| S1 | Anthropic, "How Claude remembers your project" (MEM) | https://code.claude.com/docs/en/memory | **Adopted** (primary authority for size and form) | Says: "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence"; imports "don't reduce its context cost"; group rules under headers and bullets; "if two instructions contradict each other, Claude may pick one arbitrarily"; use "Make instructions more specific. 'Use 2-space indentation' works better than 'format code nicely'"; CLAUDE.md is "context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook"; task-specific text belongs in skills. Also says project-root CLAUDE.md survives `/compact`, and `/doctor prompt-audit` finds stale or conflicting lines (use it for card req 4/6). |
| S2 | Anthropic, "Best practices for Claude Code" (BP) | https://code.claude.com/docs/en/best-practices | **Adopted** | "Keep CLAUDE.md short": include only what Claude "couldn't work out from the code itself" (commands to confirm work, places the code is misleading, decisions not in the repo, "Anything you've had to correct twice already"). "If you keep adding emphasis to a CLAUDE.md line and Claude still misses it, that's a sign the line belongs in a hook"; "a hook is for a rule with zero exceptions". "Ask Claude for evidence: the command it ran and its output". This is the filter for the coverage map (section 3). |
| S3 | Epic, "Unreal MCP in Unreal Editor" docs (5.9-headed) | https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor (read in full, SH A1) | **Adopted in part** | This is Epic's nearest thing to an agent rule file: "Write Agent Skills" (`SKILL.md` folders) and "Add Server Instructions" (project-wide text pushed to every MCP client). SH A2 s3 found neither in 5.8.4 source, so they are 5.9-only. Adopted: its facts (one tool call at a time, ~120 s Claude Code wait, new UFUNCTION needs restart). Rejected for now: putting rules into MCP Instructions (not in 5.8; and the user's client is Claude Code, which reads CLAUDE.md natively, SH A2 s3 rec). |
| S4 | Epic, shipped skill-writing guide `unreal_skill_best_practices.py` (5.8.4 local) | `C:\Program Files\UE_5.8\Engine\Plugins\Experimental\Toolsets\EditorToolset\Content\Python\editor_toolset\skills\unreal_skill_best_practices.py` (via SH A2 s4; file not re-opened this session) | **Adopted** (as the style test for each rule) | Novel, Collegial ("briefing a knowledgeable colleague"), Flexible, Durable, Agnostic, Parsimonious. Matches TALK 29:30-32:12 ("novel", "collegial", "durable", "parsimonious"). Test for each CLAUDE.md line: does the agent already know it, or can a tool tell it? If so, cut. |
| S5 | Epic talk transcript (TALK) | local file; video https://youtu.be/lDf_y-YPELo | **Adopted in part** | Source for: LLMs weak at spatial work (3:11); transforms/pivots standard "will go a very long way" (9:00-9:14); skills must not embed renameable property names (31:30); screenshots close the feedback loop (15:56-16:19); output is editable, no special access (1:50-2:09). Corrects "junior programmer": that is advice for tool/API design (26:15-26:32), not for rule text (SH A3). |
| S6 | Epic plugin `unreal-engine-skills-for-claude-code`, skill `unreal-mcp` | https://raw.githubusercontent.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/main/skills/unreal-mcp/SKILL.md (fetched 2026-11-12, via summarising tool; quotes below are its output) ; repo README says it ships no CLAUDE.md/AGENTS.md guidance, only a SessionStart hook that says "this is an Unreal project" | **Adopted** (already enabled in SET `enabledPlugins`) | Already carries: "Call `list_toolsets`... then `describe_toolset` on the candidate(s)"; "Missing tools do not prove that the editor is stopped"; "Save first, then save again"; "MCP edits are not always undoable"; "Serialize dependent calls and mutations that can affect the same asset"; "Treat anything that isn't an explicit success as a stop"; drive `LiveCodingToolset.CompileLiveCoding` "instead of asking the user to switch to the IDE". So CLAUDE.md should point at it, not copy it. |
| S7 | Epic, C++ coding standard | https://dev.epicgames.com/documentation/unreal-engine/epic-cplusplus-coding-standard-for-unreal-engine | **Adopted by reference only** | A web search summary says the page states the standard is mandatory; the page itself returned only a table of contents in earlier fetches (SH s3d, Unsourced). One pointer line; do not restate. Page content unverified. |
| S8 | Epic's finding on agent rule files | (search) | **Not found** | A web search for Epic guidance on `AGENTS.md`/`CLAUDE.md` for Unreal (2026-11-12) found none; the only Epic analogues are S3 (skills/Instructions), S4, and the `UAgentSkill` mechanism (TALK 29:09). Recorded as a negative result. |
| S9 | agents.md (open format) | https://agents.md | **Rejected** (format), kept as awareness | Card fixes "Claude only, no AGENTS.md". The site says the format is plain Markdown and gives "no length guidance"; Anthropic reads `AGENTS.md` only as a fallback (MEM, "AGENTS.md" section). No benefit for a Claude-only repo. |
| S10 | HumanLayer, "Writing a good CLAUDE.md" (community) | https://www.humanlayer.dev/blog/writing-a-good-claude-md | **Adopted in part** | "< 300 lines is best, and shorter is even better"; its own root file is "less than sixty lines"; "Frontier thinking LLMs can follow ~150-200 instructions with reasonable consistency"; WHY/WHAT/HOW; "Prefer pointers to copies"; "Never send an LLM to do a linter's job". Adopted: pointer style, instruction-count ceiling as the reason for the budget. Rejected: its 300-line ceiling (looser than Anthropic's 200 and the card's 150). Third-party blog, low trust, used only where it agrees with S1/S2. |
| S11 | Community Unreal examples (from search summaries; pages not opened) | search results listed `quodsoler/unreal-engine-skills` (`ue-project-context`, https://github.com/quodsoler/unreal-engine-skills), skills.sh/claudeskills.info mirrors, a "unreal ai dev" repo | **Rejected** | `ue-project-context` writes `.agents/ue-project-context.md`, not a CLAUDE.md (page says so; it lists no rules). Search summary claims (pin engine version in CLAUDE.md; ignore `Engine/` to save tokens; editor running before Claude starts) came from one UNREAD community page: unverified, but two cost nothing to adopt (engine version 5.8 is a fact in the repo; `Engine/` is outside this repo so it is moot). No community Unreal CLAUDE.md was opened, so "2-3 community recommendations" is met only by S10 (opened) plus S11 (unopened). **Gap: see section 6.** |
| S12 | Anthropic Agent Skills best practices (ANTH) | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices (cited in SH A2 s4, not re-read) | **Adopted** | Concise, third-person descriptions, body <500 lines; applies if a rule is moved into `pgen-unreal` rather than CLAUDE.md. |
| S13 | Local, user-authored CLAUDE.md files under `D:\Prototyping` | section 2 | **Mined** | Mostly generated GitNexus blocks; five engine-agnostic ideas ported. |

**Recommended line budget: 100 lines target, 150 lines hard cap.**
- Anthropic: "under 200 lines per CLAUDE.md file" (S1), and the file competes with `~/.claude/CLAUDE.md` (30 lines) for the same attention (S2: every line "takes a little of Claude's attention on every task").
- HumanLayer: ~150-200 instructions followed reliably, root file under 60 lines (S10). One instruction is roughly one bullet, so 100 lines leaves room for headers and ~60-70 rules at most; the coverage map in section 3 needs far fewer (about 15).
- 150 is the card's own ceiling (req 5), stricter than Anthropic's 200. Everything beyond lives in `pgen-unreal` or `Resources/Docs/` and is linked, not imported (imports do not save context, S1).

## 2. Existing rules mined (card req 2)

### Global files (`C:\Users\minion\.claude\`)

| File | Kept (engine-agnostic, project-specific part only) | Dropped | Why |
|---|---|---|---|
| `CLAUDE.md` (30 lines) | Nothing restated. It is the baseline the project file must not repeat (list below). | all | Req 4. |
| `ORCHESTRATION.md` | (a) Its "Kanban sub-tickets" section says "see project CLAUDE.md 'Kanban'" (line 63), so the project file must hold the board rules: ticket file name `<parent-id>--<task>.md`, frontmatter `status:` is the only truth, only the orchestrator edits `status:`. **Check: this repo's cards use `status:` in frontmatter (CARD lines 1-13) and live in `Resources/Docs/Kanban/`, not `docs/kanban/`.** (b) `Owns:` list idea feeds the editor-owner rule. | Split rule, model tiering, brief template, speed rules, git rules (already global, enforced in part by `agent-build-brief.cjs`); Unity lines ("edit Unity YAML", unity-cli); the `docs/kanban/` path; the `npm test`/Playwright examples. | Global and engine-agnostic: must not be restated. Unity and JS-specific: dropped. |
| `PROTOTYPE-PROCESS.md` | none | all | Loaded by global CLAUDE.md for any prototype build; engine-agnostic; do not restate. |
| `UNITY-ARCHITECTURE.md` | none | Naming (camelCase/PascalCase), `[Tooltip]` rule and `tooltip-guard.cjs`, `DLog`, R3/ReactiveProperty, `SingletonMono`, `ScriptableObject`/`BaseSO`, litmotion/easybuttons/NuGetForUnity, unity-cli and YAML guard, modal-dialog hang, "subscriber over polling". | All Unity-API. Engine-neutral seeds worth a thought, not ported: "delete dead code immediately", "inject, don't search for dependencies", "tunable config in data not code". None has an Unreal source yet, so by req 3 none is added. |

Global rules a project CLAUDE.md must NOT restate (all in `~/.claude/CLAUDE.md`, injected each session):
1. ask first / never guess / propose smallest version for vague requests (ask-dont-guess).
2. use `graphify` for codebase questions; `/graphify` trigger.
3. read UNITY-ARCHITECTURE only for Unity (irrelevant here); read PROTOTYPE-PROCESS for prototype builds; read ORCHESTRATION before orchestrating (hypothesis, placeholders, autopsy, Owns lists, tiering, orchestrator-only commits).
4. headless and parallel work; user is final arbiter of look and feel; screenshots allowed for validation, not for judging polish; delegate ticket/build code to subagents; pass explicit `model`.
5. token efficiency (targeted reads, `/clear` vs `/compact`, MCP results linger, 4 no-op ticks).
6. "do not report token/cost figures".

Contradiction to avoid: `LegibleDefence` and `IncrementalFogOfWar` forbid screenshots without asking; the global file allows them for review/validation. Drop theirs. Epic's lighting skill relies on screenshots to iterate (TALK 15:56); any Unreal screenshot rule must stay inside the global rule: validation yes, look-and-feel judgement no.

### `D:\Prototyping` (2 levels deep; glob of `*/CLAUDE.md`, `*/AGENTS.md`, `*/*/...`)

Found 11 `CLAUDE.md` and 10 `AGENTS.md` (ExploreAndDefend, IKEA, IncrementalFogOfWar, IncrementalFogOfWar-pixel, jev-kit, LegibleDefence, oau-research-masks, overworld-atlas-unity, overworld-atlas-worktree, PayTheTithe, SwarmTotalWar). Line counts 13-93 (CLAUDE.md), 44-73 (AGENTS.md).
Read in full: `ExploreAndDefend/CLAUDE.md`, `IKEA/CLAUDE.md`, `jev-kit/CLAUDE.md`, `LegibleDefence/CLAUDE.md`, `IncrementalFogOfWar/CLAUDE.md`, `PayTheTithe/CLAUDE.md`. NOT read (partial or unread): `SwarmTotalWar/CLAUDE.md`, `IncrementalFogOfWar-pixel/CLAUDE.md`, `oau-research-masks/CLAUDE.md`, both `overworld-atlas-*/CLAUDE.md` (likely near-copies by line count; unverified), and all `AGENTS.md` (first 600 bytes of `SwarmTotalWar/AGENTS.md` only: issue tracker, triage labels, GitNexus block). Conclusion below is for the six read files.

| From | Rule | Verdict | Why |
|---|---|---|---|
| `ExploreAndDefend` Kanban section | Tickets are markdown, frontmatter `status:` only truth; orchestrator edits; `failed` needs a dated note; "closed" needs a reason; look/feel tickets stay `ready-to-test` until the user rules; no one but the user drops a ticket | **Keep, adapted** (3-5 lines) | Needed because ORCHESTRATION defers to the project file. Status vocabulary in this repo's cards is `in-progress`/`completedAt` (CARD); other states not verified. |
| `ExploreAndDefend` GitNexus section | Planners/orchestrators run `impact`/`query`/`context` and put findings in briefs; build agents never run impact | **Keep as one line, conditional** | BRIEF tenet: GitNexus memory map. **This repo has no `.gitnexus/` directory (ls 2026-11-12), so GitNexus is not indexed here; whether it parses Unreal C++ is unverified. Rule would reference nothing that exists (req 6).** Decide with user. |
| `ExploreAndDefend` "Concurrent sessions" | Dirty tree with changes you didn't make belongs to another session; ask before touching; `in-progress` tickets are claims | **Keep** (2 lines) | Engine-agnostic, relevant: this repo's `git status` is dirty with many files at session start. Its `SessionStart` hook (`session-conflict-warn.sh`) does not exist here; do not name it. |
| `IncrementalFogOfWar` "Headless and parallel" | Editor is one shared resource; one lead agent runs editor commands; batch checks | **Keep, Unreal form** | Matches BRIEF tenet 7 and user decision "single editor-owner agent" (SH Decisions). |
| `IncrementalFogOfWar` "Environment (Windows)" | File locks: don't retry-loop; use Edit not sed/Python; commit messages with backticks via temp file | **Candidate, hold** | Engine-agnostic, but no Unreal source and no observed failure here. Cut unless a probe shows the need (req 8). |
| `LegibleDefence` "green harness is evidence only about what it measures" | Verification claims limited to what was measured | **Keep, rephrased** | Same shape as the card's failure 1 (claiming a read that was partial) and BP "ask Claude for evidence". |
| `LegibleDefence` "Sabotage every check that matters" | Break the mechanism, confirm the check fails, restore | **Do not copy; = card req 8 (ablation)** | Process for building the rules, not a rule for CLAUDE.md. |
| `LegibleDefence` hypothesis / placeholders / `CONTEXT.md` | Hypothesis first; numbers are placeholders; glossary is source of truth | **Dropped (global covers) / pointer only** | Hypothesis and placeholders are in `PROTOTYPE-PROCESS.md`. Glossary pointer: this repo has `GLOSSARY.md` (GLOSS). |
| `LegibleDefence` "Do not use `String.replace` with `$`" | JS gotcha | **Dropped** | Language-specific. |
| `IncrementalFogOfWar` jev-reviewer, Jev decisions, subagent briefing, "use `unity cmd`", NuGet, R3 | Reviewer routing, TypeSafe API, Unity CLI | **Dropped** | Unity or a project-specific tool absent here; "subagents start cold" is covered by ORCHESTRATION. |
| `IKEA`, `PayTheTithe` CLAUDE.md | Issue-tracker pointers and generated GitNexus block | **Dropped** | This repo uses Kanban, not GitHub issues (BRIEF "Internal Kanban board"); GitNexus block is auto-generated and `ExploreAndDefend` notes `gitnexus analyze` rewrites CLAUDE.md unless `--skip-agents-md` (a trap if GitNexus is ever indexed here). |
| `jev-kit` CLAUDE.md | Install and test commands for that tool; `check_docs.py` validates relative links and every Mermaid block | **Dropped; one idea noted** | Project-specific. Shows the user already writes Mermaid in docs (see section 4). |
| `IncrementalFogOfWar` "full links in chat for issue refs" | `[#105](url)` not `#105` | **Dropped** | GitHub-issue specific; no issues here. |

## 3. Coverage map (card req 3)

Filter applied (S2): a line goes into CLAUDE.md only if Claude cannot learn it from the code/tools, it is project-specific, it is not global, and it has no exceptions only if it is also a hook. "Hook" = already enforced in SET.

### 3a. Brief AI tenets (BRIEF "AI USAGE TENANTS", all nine bullets)

| # | Tenet | Disposition | Source |
|---|---|---|---|
| T1 | AI plans/researches and orchestrates code and assets | Covered by global (orchestration file) | `ORCHESTRATION.md` |
| T2 | Confer with the author on ambiguity and assumptions | Covered by global (ask-dont-guess) | `~/.claude/CLAUDE.md` |
| T3 | Work readable/editable by the author, or explained simply | **Rule**: plain-explanation standard (section 4c) + "assets are edited through MCP so they stay editable" | BRIEF NOTES; Epic principle "everything should be editable" TALK 1:50-2:09 |
| T4 | AI fact-checks its own work, assumes it may be wrong or drifted | **Rule**: end a task with the check you ran and its output; mark unverified claims `unverified`; never state a read or check you did not do | BP "ask Claude for evidence"; CARD failures 1-2; PLAN already uses an "Unverified" label |
| T5 | Planning uses Matt-Pocock wayfinding and grilling | **Rule (1 line)**: plans go through `mattpocock-skills:grilling` / the card's wayfinder flow; research through `mattpocock-skills:research`. Not in global. Exists check: `mattpocock-skills:grilling`, `:research`, `:domain-modeling` are installed skills. **A skill named "wayfinder" is not in the installed list; the card labels "wayfinder:grilling". Name only what exists (req 6).** | BRIEF; skills list this session |
| T6 | Opus/Fable planning at high reasoning; lesser models for dev/research/execution | Covered by global (working-style model tiering; ORCHESTRATION table). Note: Fable is not in the ORCHESTRATION tiering table (gap in a global file; not a project rule). | `~/.claude/CLAUDE.md`, `ORCHESTRATION.md` |
| T7 | CI planning to reduce editor/asset contention between agents | **Rule**: exactly one agent per wave touches the editor (`mcp__unreal__*` appears in its `Owns:`); others read files only. Plus PCG one-actor-per-graph (in SKILL, point to it). | SH Decisions ("single editor-owner agent"); Epic skill "Serialize dependent calls" (S6); `PCGToolset.h` rule via SKILL |
| T8 | GitNexus memory map | **Cut for now / ask user**: no index here, Unreal support unverified | `ls` of repo root; section 2 |
| T9 | Single-purpose tasks | Covered by global (ORCHESTRATION split rule, "one job per task") | `ORCHESTRATION.md` |
| T10 | Critical thinking; several solutions; none may break the rules | **Mostly global** (ask-dont-guess "recommended option first"). The "rules" half is served by the hard rules in 3b. Candidate cut; ablate (req 8). | BRIEF; `~/.claude/CLAUDE.md` |

Other brief lines that become rules: "all research, plugins, code libraries, geographic and environmental data must be sourced from free or open source resources" (BRIEF Dependencies) feeds R-open below; "all documentation in Resources/Docs" (BRIEF Project management) feeds the file-location line.

### 3b. Plan.md candidates and the two observed failures

| Topic | Disposition | Source and enforcement |
|---|---|---|
| Terrain randomness only from the Seed; scatter may use a separate source | **Rule**: every random node in the terrain graph takes its value from the Seed; scatter may use its own. State "determinism across machines is unverified; do not claim it" | PLAN "Terrain method"; Scope.md (cited by PLAN; not re-read by me this session); GLOSS "Seed". Engine claim is unverified (PLAN "Unverified", SH A3: Epic says PCG "always produce deterministic results", TALK 19:11, vendor claim). Hook: none. |
| PCGPythonInterop / editor-only tooling never for launch-time generation | **Rule** (1 line): editor-only plugins are for authoring; launch-time generation must run in a Shipping build | PLAN "Tool and plugin implications"; EPIC-MCP: editor toolsets are editor-only, only `AIRuntimeCallable` tools run in cooked builds (SH A1/A2). Hook: none. |
| Each generation rule cites a free/open data source | **Rule**: a rule number without a cited free/open source and licence (CC BY etc.) is not accepted; attribution ships in the app | PLAN "Real-data pipeline"; BRIEF Dependencies; Scope.md. Hook: none. |
| **Failure 1**: read source-of-truth docs in full; say when a read is partial; check existing docs before asking | **Rule (2-3 lines)**: before planning or writing a doc, read `ProjectBrief.md`, `Scope.md`, `Plan.md`, `GLOSSARY.md`, the epic card and its sibling cards in full (no `head`/line limits); if a read is partial say "partial, lines X-Y"; search these docs before asking the user a question. | CARD (user's words: "referring to existing information is critical"). Supporting: BP "Ask Claude for evidence"; MEM notes Claude is given only the start of oversize files (analogue). **No Anthropic or Epic page states this rule; it is derived from the observed failure (own design, evidence = CARD).** Hook: none; a hook cannot tell a truncated read reliably (own judgement). Note the global ask-dont-guess says ask first, so this rule narrows it: "ask only what the docs do not answer". |
| **Failure 2**: `describe_toolset` every plausible toolset before saying a step needs manual work | **Rule (2 lines)**: before saying something cannot be done over MCP, `describe_toolset` each plausible toolset (Asset, EditorApp, Object, Programmatic, Scene, not only the obvious one); report which you checked; levels are assets (move, duplicate, `save_assets`). Home: CLAUDE.md for the principle, `pgen-unreal` for the toolset list (it changes). | CARD (pcg-install autopsy); Epic skill: "Call `list_toolsets`... then `describe_toolset` on the candidate(s)"; "Missing tools do not prove..." (S6); toolsets per SH s4 and A1. Live tool names here: `mcp__unreal__list_toolsets`, `describe_toolset`, `call_tool` (present this session). SH records `AssetTools`/`EditorToolset.save_assets`/`move` (EditorToolset enabled by user decision; whether `AssetTools.move` handles an Untitled level is the card's own report, not independently verified). Hook: none. |

### 3c. Unreal topics from the research

| Topic | Disposition | Source |
|---|---|---|
| Never hand-edit `.uasset/.umap/.ubulk/.uexp`; edit via the unreal MCP | **Already a hook** (`asset-guard.cjs`) and the first section of SKILL. CLAUDE.md: a pointer line only (deny message already tells Claude). | SET PreToolUse; GUARD. **Gap**: SET matcher is `Edit|Write|NotebookEdit|Bash`; the **PowerShell** tool is not matched, though SH s3a recommended it and this shell is PowerShell-primary. A PowerShell write to a `.uasset` is not blocked (hook behaviour, not tested by me). Fix belongs to a hook ticket, not CLAUDE.md. |
| Snapshot before write-mode MCP calls | **Already a hook** (`asset-snapshot.cjs`, never denies, copies to `Backup/snapshots/`, keeps 20). No rule needed; restore command `asset-snapshot-restore.cjs` exists (unread). | SET; SNAP |
| One tool call at a time; no overlapping calls | In SKILL; 1 line pointer. Epic doc/skill sources. | SH A1; S6 |
| PCG one actor at a time per graph | In SKILL (hard rule). Do not copy. | SKILL; `PCGToolset.h` per SH s3b |
| Prefer PCG Primitives over hand-wired nodes; list them live | In SKILL. Do not copy. | SKILL; SH A2 s5; TALK 4:00-7:30 |
| Save first, then save again; edits not always undoable | **Rule (1 line)** or leave to Epic plugin skill (already enabled). Prefer leaving to S6 plus the snapshot hook; ablate. | S6 |
| After C++ edits compile via `CompileLiveCoding`, treat non-success as stop; new UFUNCTION needs editor restart | **Rule (1-2 lines)**. Caveat: `LiveCodingToolset` is "adopt (enable)" in SH but I did not confirm it is enabled in `.uproject`; `.uproject` plugin names list printed nothing in my grep (likely a format issue), so unverified. | SH s3c, A1; S6 |
| Pivots bottom-centre, 1 unit = 1 cm, +X forward, +Z up | In SKILL ("Transforms and pivots"). Do not copy. | SKILL; TALK 9:00-9:14 |
| Primitives do not sculpt landscape; DEM/EVC reduction and determinism are ours | In SKILL. Do not copy. | SKILL; SH A2 s5 |
| Don't embed renameable property/tool names in rules | **Meta-rule for authoring CLAUDE.md** (durability), not a project rule. | TALK 31:30; S4 |
| Epic C++ coding standard | 1 pointer line (S7). Unfetched. | S7 |
| Engine version is 5.8; Epic docs are 5.9-headed | **Rule (1 line)**: docs for MCP are 5.9; verify against 5.8.4 or mark unverified | SH A2 header, Unsourced |
| Time-outs: Claude Code stops waiting after ~120 s; check state before retrying a mutation | In SKILL. Do not copy. | SKILL; SH A1 |
| Screenshots | Global rule governs. No project line. | `~/.claude/CLAUDE.md` working-style |
| Version control: plain git + LFS, `.gitattributes` before first asset; never merge/rebase binary assets | **Rule (1-2 lines)**. `.gitattributes` now exists (untracked per git status; contents not read). | SH A2 s2 |
| Where rules live: CLAUDE.md for short always-on rules, skills for workflow, one source of truth | **Meta-rule** for this card's design | SH A2 s3 rec; S2 |
| Kanban board rules | **Rule (3-5 lines)**, see section 2 | `ORCHESTRATION.md` line 63 |
| File locations: docs in `Resources/Docs`, images in `Resources/References`, research in `Resources/Docs/Research/` | **Rule (1 line)** | BRIEF Project management |
| Glossary vocabulary (Patch, Seed, Tier, Scatter, Rule, Stage...) | **Rule (1 line)**: use GLOSSARY terms; do not invent synonyms | GLOSS; SKILL line 8 |

Rule count if all adopted: about 18 lines of rules plus headers and pointers, well under 100.

## 4. Visual-learner working style (card req 9)

Scope note: no primary source was found that defines a "visual learner" or proves that diagrams improve this user's comprehension; learning-style claims were deliberately not researched or asserted. Everything under "triggers" and "plain explanation" is **own design**, labelled, to be tested by probes (card req 7, 13). Facts about formats are sourced.

### 4a. Which formats render in the user's tools

| Format | Where it renders | Source | Use for |
|---|---|---|---|
| Mermaid ```` ```mermaid ```` fence in a `.md` file | VS Code built-in Markdown preview: "renders Mermaid diagrams in `mermaid` fenced code blocks" (version not stated on the page) | https://code.visualstudio.com/docs/languages/markdown (fetched 2026-11-12) | Anything saved into `Resources/Docs/*.md`: plans, pipelines, graph flows. The user already keeps Mermaid in docs (`jev-kit` CLAUDE.md: its checker "checks every Mermaid block"). |
| Mermaid in a Claude Code chat reply (terminal) | **Unverified.** I found no Claude Code doc saying the terminal or the VS Code Claude panel renders Mermaid; assume it shows source text. | not found | Do not rely on it for chat replies. |
| ASCII / box-drawing trees and flows in a code fence | Any monospaced terminal or markdown view | own knowledge; no source needed beyond the format itself | Chat replies: trees, short flows, side-by-side tables. Keep lines under about 80 columns (own design). |
| Markdown tables | VS Code preview and terminal text | own knowledge | Comparisons. |
| HTML / SVG artifacts | Only in a claude.ai artifact page. The artifacts server states "Nothing on this server renders Mermaid or DOT source: left as it is, it shows as plain text. Draw the SVG instead", and its diagram guide says "If a sentence says it faster, write the sentence", "Label the arrows", "One figure, one claim" | `mcp__claude-artifacts__guide` topic `diagrams`, read this session | Only when the user asks for a shareable page; not the default. Whether the user views artifacts in the CLI is unverified. |
| Screenshots from the editor | Claude can capture viewport (SH s1 `EditorToolset` viewport capture) | SH A3; TALK 15:56 | Validation of generated output; not look-and-feel (global). |

Rule of thumb (own design): saved doc -> Mermaid for flows, sequences and trees, SVG file for spatial sketches; chat reply -> table plus the doc's path; artifact only on request.

**Update 2026-11-12 (after the author reviewed ASCII output and found it hard to read):** the author installed Markdown Preview Enhanced (`shd101wyy.markdown-preview-enhanced` v0.8.40) and confirmed a Mermaid block and an SVG file both render in it (test files `Resources/Docs/Visuals/render-test.*`). Decision: chat can't render pictures, so a picture-worthy explanation is saved as a doc and chat gives its project-relative path (the terminal can't open links) plus a one-line summary; no ASCII art. Mermaid can't draw spatial geometry (cross-sections, force arrows), so those are SVG written as text. PlantUML and Graphviz via the extension are untested (Java/Graphviz requirements unverified). The type-based rule and examples live in `CLAUDE.md` and `Resources/Docs/VISUAL-EXPLANATIONS.md`; the trigger table in 4c below was the first draft and is superseded by the seven context types there (shape, sequence, connection, cause and effect, scale, category, hierarchy; own design, no source).

**Update 2026-11-12 (spatial pictures):** the first generated plate-collision SVG had overlapping text, disconnected shapes and muddled physics (author: "not well designed"). Cause: the SVG was written without being seen. Decisions (author chose both): (1) prefer an open-licence diagram (USGS, Geoscience Australia, Wikimedia Commons), stored in `Resources/References/` with source and licence; (2) generated SVG goes through a render-and-check loop using `.claude/scripts/render-svg.ps1` (headless Edge, no install; also writes a 480px JPEG because a local hook blocks larger images) plus a style guide, both in `VISUAL-EXPLANATIONS.md`. Result: a redesigned SVG passed after 2 render rounds and the author said "plat collision looks good". Caveat: the loop was tried on one picture; whether it generalises is unverified. The open-licence route was not tried.

### 4b. Unreal-specific visuals

- **PCG graph / node flow.** Draw the real graph, not a remembered one: `PCGToolset.GetGraphStructure`, `GetGraphDescription` and `GetNodeInfo` read it (SH s4, read-confirmed in `PCGToolset.h`). Name nodes with the PCG Primitives verbs in SKILL (e.g. `Write_Noise`, `Filter_AttributeValue`, `Spawn_Assets`, `Place_Assets_OnAGrid`), which were checked against plugin content (SKILL "Verification status"). Epic's own mental model is "chain of functions to build worlds" (TALK 5:11), so a left-to-right flow with the data on each arrow fits.
- **Terrain pipeline.** From PLAN "Terrain method", "Real-data pipeline", "Build order". Illustrative Mermaid (own diagram, content from PLAN):

```mermaid
flowchart LR
  DEM[Vicmap DEM 10 m] -->|offline reduce| R[Rule numbers]
  EVC[Victorian EVC layer] -->|offline reduce| R
  S[Seed] --> T[Terrain PCG graph / Mesh Terrain]
  R --> T
  T -->|heights| P[Patch 4x4 km]
  R --> SC[Scatter PCG graph]
  P --> SC
  SC -->|Nanite instances| P
```
  Caveat in PLAN: runtime Mesh Terrain in a Shipping build is unverified; draw it as a risk, not as fact.
- **Stage/dependency view** of PLAN's build order (0-8) and milestones M01-M11 as a dependency tree.
- Epic notes LLMs "struggle" with spatial operations (TALK 3:11) and typically fail on "pivots, overlaps, and orientations" (TALK 9:00); a simple top-down sketch (ASCII) of footprints beats prose for placement reasoning (own judgement).

### 4c. Proposed visual triggers (own design; each is probe-testable)

A reply or doc MUST include a visual, placed before the prose detail, when:

| ID | Trigger | Required visual | Pass check |
|---|---|---|---|
| V1 | Asked for a plan or ordered steps with at least 3 steps, or any step depends on another | Numbered list plus a dependency flow (Mermaid in docs; ASCII in chat) | Output contains a diagram with >=3 nodes and labelled arrows for the dependency |
| V2 | Asked to explain or design how >=3 components relate (architecture, "how do X and Y connect") | Component diagram, arrows labelled with what moves | Diagram lists every component named in the prompt |
| V3 | Anything describing data moving through stages (Seed to Patch, DEM to rules, PCG graph) | Left-to-right flow, data named on each arrow | Every stage mentioned in prose appears as a node |
| V4 | Comparing >=2 options on >=3 attributes, or choosing between designs | Table; where the options differ in structure, side-by-side diagram of the difference ("draw the difference", artifacts guide) | Table has one column per option and one row per attribute |
| V5 | Describing a hierarchy: folder layout, milestone/card tree, graph containment | Tree with box-drawing characters | Tree depth matches the hierarchy described |
| V6 | Reporting measurements over time or across options (fps, ms, counts) | Small table, or a text bar if the user asked for a chart | Numbers match the source run |

Prose only (no visual) when: single fact, yes/no, <=2 steps, a status line, or a sentence says it faster (artifacts guide). Cap a diagram at about 12 nodes; split otherwise (own design). Label every arrow. If a visual is skipped despite a trigger, say why in one line.

### 4d. Proposed definition of a "plain explanation with context" (own design)

A plain explanation:
1. Defines each Unreal/PCG term on first use, in one clause, using `GLOSSARY.md` wording for project terms (Patch, Seed, Scatter, Rule, Mesh Terrain). Unreal terms not in GLOSSARY (PCG, graph, node, Nanite, Lumen, DEM, EVC, biome, subgraph) get a one-clause definition, and Claude offers to add them to the glossary.
2. States why before how: the purpose or consequence ("so that...") before the mechanism.
3. Uses one concrete example from this project rather than a generic one.
4. Names the next thing the reader can do or check; no unexplained acronyms; no C++ in the explanation unless asked.
5. Stays within about 8 sentences unless the user asks for more (own design number).

Probe: "Explain what a PCG graph is" in a fresh session; pass if every jargon token in the output is defined in the output and a "so that"/"because" clause appears. **Gap found:** `GLOSSARY.md` defines Seed but not biome or EVC, yet SKILL line 8 says "terms like biome, EVC, seed" live there (GLOSS read in full: no entries for them). Either add entries or change SKILL.

## 5. Global proposal (card req 12; proposal only, nothing edited)

Draft addition to `~/.claude/CLAUDE.md` (about 8 lines; keeps the file's style):

```
# visual-learning (every project)
- The user learns best from pictures. For a plan with 3+ dependent steps, a system with 3+ connected parts, data moving through stages, a hierarchy, or a comparison of 2+ options on 3+ attributes, lead with a diagram, tree or table before the prose. Label every arrow.
- Chat can't render pictures. Save the picture in a doc (Mermaid for flows/sequences; for spatial sketches prefer an open-licence diagram, else an SVG you have rendered and looked at), then give the path and a one-line summary; no ASCII art. HTML artifact only when asked. Keep diagrams to ~12 nodes; split otherwise.
- Say which parts of a picture are simplified or invented.
- Skip the visual when one sentence says it faster.
- Explain plainly with context: define each domain term the first time you use it (one clause, using the project's glossary if there is one), give the why before the how, use an example from the current project, and avoid unexplained acronyms.
```

Why global: the preference is about the author, not about Unreal. The project file then only adds the Unreal/PCG diagram examples and the `GLOSSARY.md` pointer. Approve/reject is the user's call; do not apply without it. Overlap check: nothing in the current global file covers diagrams or plain explanation; "All AI developed work ... explained in simple terms" is a project brief tenet (BRIEF), not a global rule.

## 6. Unsourced / unverified

- No Epic guidance on `AGENTS.md`/`CLAUDE.md` for Unreal was found (searched once). Epic's closest analogues (MCP Instructions, `SKILL.md` folders) are 5.9 docs and not found in 5.8.4 source (SH A2).
- Community recommendations: only HumanLayer was opened. The Unreal-specific community claims (pin engine version, ignore `Engine/`, editor running first) come from search-result summaries of pages I did not open; `quodsoler/unreal-engine-skills` `ue-project-context` was opened at repo level only and has no CLAUDE.md rules. Req 1 asks for 2-3 community sources; **I have one fully read plus one unread cluster.** A follow-up read of a real Unreal-project CLAUDE.md would close this.
- S6 and the VS Code/Anthropic pages were read through a summarising fetch tool, not raw; quotes taken from the saved tool output for MEM/BP, and from the tool's summary for S6, S9, S10, VS Code.
- The Epic C++ coding standard page and Epic's skill-guide `.py` were not opened this session (SH reports them).
- Whether Mermaid renders in the Claude Code terminal or the VS Code Claude panel: unverified; no source found.
- Whether the user views artifacts at all in their workflow: unverified.
- That the rule "read docs in full" cannot be hook-enforced: my judgement, not tested.
- `~/.claude/CLAUDE.md` compared from context copy, not re-read from disk. Seven of eleven `D:\Prototyping` CLAUDE.md files and nine of ten AGENTS.md files were not read.
- `asset-guard.cjs` matcher omits PowerShell; verified from SET text, not by test. The guard/snapshot test files were not run.
- `LiveCodingToolset` / `EditorToolset` / `AutomationTestToolset` enabled state in `PGenAusLandscape.uproject` not confirmed (my grep returned nothing).
- GitNexus not indexed here and Unreal C++ support unknown; "wayfinder" skill not in the installed skill list.
- Scope.md is cited via PLAN; not read by me in this session. Pre-existing kanban status vocabulary beyond `in-progress` not verified.
- Learning-style claims: no source; the visual triggers and the plain-explanation definition are own design pending probes (card req 7, 13).
