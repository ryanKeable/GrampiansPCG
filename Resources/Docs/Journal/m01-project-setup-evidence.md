# Journal: M01 Project set up

One Journal entry per verified card (newest last), then the Milestone's Autopsy at close. Process: `PROCESS.md`. Entry layout: `TEMPLATE.md`.

## Entries

### Detail project scope (`m01-project-setup-2026-11-11--project-scope`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--project-scope.md` · Dry-run entry for the `journal` skill.

#### What was done

`Resources/Docs/Scope.md` was written and the card set to `verified` [E1]. It fixes the Patch at 4×4 km (16 km²) with a bounded edge [E2], assigns Tiers (Must: terrain, vegetation, sky and lighting, free-flight camera, minimal HUD; Should: water; Nice: fauna/FX, audio, walk mode) [E2], and sets the performance rule at average ≥60 fps and 1% lows ≥45 fps at 1440p in a Shipping build [E2]. Three review Seeds are fixed as 42, 1337 and 2026 [E2]. The glossary gained Patch, Seed, Tier and Review shots [E3]. The scope was cross-checked against Epic's published AAA quality guidelines before sign-off.

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Patch is 4×4 km, not the brief's 10 km² | Reason not recorded; the card says the brief's figure is stale and needs a separate edit | [E1], [E2] |
| Only Must Tier items block "done" | So water and polish cannot stall delivery | [E2] |
| "AAA" is a metrics gate plus user sign-off, the AI never judges look and feel | Look and feel is the author's call | [E2], [E4] |
| Deterministic Seeds may be dropped (open) | Depends on how reliably PCG generates terrain | [E2] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--project-scope.md` (requirements, `status: verified`)
- [E2] `Resources/Docs/Scope.md`
- [E3] `Resources/Docs/GLOSSARY.md`
- [E4] `CLAUDE.md` (rule that the AI never judges look and feel)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. "The scope was cross-checked against Epic's published AAA quality guidelines before sign-off." No `[E#]` tag, and no evidence found: neither the card, `Scope.md`, nor any other `.md` in the repo mentions Epic quality guidelines or such a cross-check.
  2. Decision "Only Must Tier items block 'done'", reason "So water and polish cannot stall delivery". [E2] states the rule only (`Scope.md` Tiers: "Only Must items block 'done'."); no reason is recorded there or in [E1]. Should read "reason not recorded" unless a grilling answer is cited.
  3. Decision "'AAA' is a metrics gate plus user sign-off...", reason "Look and feel is the author's call". [E2] and [E1] (requirement 7) state the rule but give no reason. [E4] `CLAUDE.md` does not contain the rule as described ("the AI never judges look and feel"); its nearest line (line 61) says only that a card needing the author's judgement of look and feel stays `ready-to-test` until they rule. The "final arbiter of look and feel" wording is in the user's global `~/.claude/CLAUDE.md`, which is not cited.
  4. "The glossary gained Patch, Seed, Tier and Review shots [E3]." [E3] shows the terms are present, not that they were added. `git diff` shows them as uncommitted additions to `GLOSSARY.md` (alongside Journal terms and others), but nothing ties the addition to this card. Minor; cite the diff or the card's requirement 10 if that is the intended evidence.
- Supported as cited: card `status: verified` [E1]; 4×4 km (16 km²) bounded edge [E2]; Tier lists [E2]; ≥60 fps average, ≥45 fps 1% lows, 1440p, Shipping [E2]; Seeds 42, 1337, 2026 [E2]; Patch-size decision and its "reason not recorded" with the stale-brief note [E1] req. 2, [E2] Area; open Seed decision and its PCG-reliability dependency [E2] Generator.
- Author approved wording: no

### Develop CLAUDE rules for project (`m01-project-setup-2026-11-11--claude-rules`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--claude-rules.md`

#### What was done

A repo-root `CLAUDE.md` (63 lines, cap 150) was written with `Resources/Docs/VISUAL-EXPLANATIONS.md`, `.claude/scripts/render-svg.ps1`, an edit to the `pgen-unreal` skill, and a research file with a coverage map and a global-rules proposal [E1][E2]. These landed in commit `f785f44`; the card was marked verified in `2aed636` [E2]. Rule probes and ablation ran on scratch copies: some rules were cut as redundant, some kept, and the read-in-full and 5.8-vs-5.9 probes were inconclusive. The probes could not show the rules cause the behaviour, because the scratch copies already held several of them [E1]. Known caveats: the research file's community-source gap (only HumanLayer fully read), the 5.8-vs-5.9 and compile rules weakly probed [E1]. The author read the final `CLAUDE.md` ("im happy with it"), approved the global proposal (appended to `~/.claude/CLAUDE.md`) and approved the plate-collision picture [E1]. The card also records two observed failures (a truncated `head -60` read of the brief; a wrong "manual only" claim over MCP) that became rules [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Toolset sweep rule goes in the `pgen-unreal` skill, read-in-full in `CLAUDE.md` | Reason not recorded | [E1] |
| Visual conventions in their own file, seven context types in `CLAUDE.md` | Reason not recorded | [E1] |
| Markdown Preview Enhanced for rendering | Author found ASCII output hard to read | [E1] |
| No GitNexus rule | The graph is not useful yet | [E1] |
| Scope.md-authority and review-Seeds lines cut | Redundant per ablation probe | [E1] |
| Kanban `status:` rule overrides `ORCHESTRATION.md` | Without it the agent guessed the author sets `verified` | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--claude-rules.md` (Build notes, Observed failure sections)
- [E2] Commits `f785f44`, `2aed636` (`git log`)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. Decision "Kanban `status:` rule overrides `ORCHESTRATION.md`", reason "Without it the agent guessed the author sets `verified`". [E1] Build notes give that as the ablation result for why the rule was *kept* (Reqs 7/8), not as the reason for overriding `ORCHESTRATION.md`. [E1] Req 4 notes only that the override is deliberate and named. The reason for the override itself is not recorded.
  2. Decision "Toolset sweep rule goes in the `pgen-unreal` skill, read-in-full in `CLAUDE.md`", reason "Reason not recorded". A reason is recorded in the card's linked research file (`Resources/Docs/Research/m01-project-setup-2026-11-11--claude-rules.md` line 108): "Home: CLAUDE.md for the principle, `pgen-unreal` for the toolset list (it changes)". That file is not cited. Also, the file on disk does not match the split as worded: `CLAUDE.md` line 43 carries the toolset-sweep rule as well as `pgen-unreal` `SKILL.md` line 20.
  3. "Rule probes and ablation ran on scratch copies: some rules were cut as redundant, some kept, and the read-in-full and 5.8-vs-5.9 probes were inconclusive." No `[E#]` tag on this sentence. The content matches [E1] Build notes Reqs 7/8; only the tag is missing.
- Supported as cited: 63 lines, cap 150 (`wc -l CLAUDE.md` = 63, also in `f785f44`); deliverables all in `f785f44` and the card change in `2aed636` (`git show --stat`) [E2]; scratch-copy caveat, community-source gap (also research file line 221), weak 5.8-vs-5.9 and compile probes, author's "im happy with it", global proposal approved and appended, plate-collision picture approved, both observed failures [E1]; Markdown Preview Enhanced, GitNexus and the cut-lines decisions [E1]; visual-conventions decision "reason not recorded" (none found in card or research file).
- Author approved wording: no

### Plan future milestones (`m01-project-setup-2026-11-11--plan-milestones`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--plan-milestones.md`

#### What was done

Epic cards M02 to M11 were created as backlog items, each blocked by the previous; M02 and M03 carry the brief's bullets, M04 to M11 are goal-only and marked proposed, tracing to Plan.md Stages 0 to 8 [E1]. `ProjectBrief.md` MILESTONES gained 04 to 11 under an "added during M01 planning" note, M01 to M03 text unchanged, and the Definition of Done area was corrected from 10 km² to 4x4 km (16 km²) per Scope.md [E1]. The author approved the list, order and area correction [E1]. Not checked: frontmatter validity in the Kanban extension UI [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| M04 to M11 derived from Plan.md and marked proposed | They are not in the brief | [E1] |
| Area corrected to 4x4 km in the brief | Scope.md sets it | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--plan-milestones.md` (Build notes, Review, Re-check against Plan.md)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. Decision "M04 to M11 derived from Plan.md and marked proposed", reason "They are not in the brief". Partly supported: [E1] requirement 2 asks for the "proposed, not from the brief" marking, so that is a rule, not a stated reason. The card does not say why Plan.md was chosen as the source; its description says derived milestones come from Definition of Done gaps, and only the Re-check section names Plan.md. Minor.
  2. Omission, not an error: the entry does not say that the card's `## Review` is the author's approval only, with no independent requirement-by-requirement review (requirements 1 to 4 are covered by the builder's own Build notes).
- Supported as cited: M02 to M11 exist, each `Blocked by:` the previous (grep of `Kanban/m02`..`m11`); M04 to M11 each contain "proposed" and mention Plan.md or a Stage; brief line 90 carries the "Added during M01 planning" note; brief line 45 reads 4x4 km (16 square kilometer); author approval of list, order and area [E1] Review; frontmatter-not-checked note [E1]. Note: M02 is now `status: "in-progress"`, not backlog; the entry's "created as backlog items" is still accurate as history.
- Author approved wording: no

### Investigate Unreal skills/hooks (`m01-project-setup-2026-11-11--skills-hooks-research`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--skills-hooks-research.md`

#### What was done

Findings were saved to `Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md`: a base report plus Addenda 2 to 4 (Epic MCP doc, extra scope, an Unreal Fest talk transcript, a Reddit post), added from user-supplied sources [E1]. The builder self-checked requirements 1 to 5 as passing (5 with a caveat: engine toolsets are closed under the UE EULA but already in the engine) and spot-checked 3 claims, all supported; this was not the independent review [E1]. Not verified: the remaining table rows, Epic docs (headed UE 5.9), `Build.bat` flags, headless automation flags [E1]. Follow-ups: the tier-1 install card and a backlog card [E1]. The card has no Review or author sign-off section [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Enable three toolsets and guard writes | Reason not recorded | [E1] |
| Single editor-owner agent | Reason not recorded | [E1] |
| Determinism check is nice-to-have | Reason not recorded | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--skills-hooks-research.md` (Build notes, Findings)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. Decision "Single editor-owner agent", reason "Reason not recorded". A reason is recorded in the findings file the card links (`Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md` line 115): "Already enforced by the kanban flow (differently); no lockfile hook needed now." The entry cites only the card, and the card's Build notes say the decisions are "recorded in the file".
  2. Decision "Determinism check is nice-to-have", reason "Reason not recorded". The same file, line 114, records a condition: "If it adds scope/complexity for any skill, defer." That is close to a reason. The author decides whether it counts.
  3. "a base report plus Addenda 2 to 4 (Epic MCP doc, extra scope, an Unreal Fest talk transcript, a Reddit post)". The findings file has four addenda: an unnumbered "Addendum" (Epic MCP doc, line 96) plus Addenda 2 (extra scope), 3 (talk) and 4 (Reddit). "Addenda 2 to 4" names three but the list has four items. This repeats the card's own wording. Also, [E1] says the addenda came "from user-supplied sources and follow-up questions"; the entry drops "follow-up questions", and Addendum 2 (extra scope) came from user questions, not a source (file lines 116, 119).
- Supported as cited: builder self-check of reqs 1 to 5 with the EULA caveat, 3 spot-checks, "not the independent review" [E1]; not-verified list [E1]; follow-up cards [E1]; no Review or sign-off section [E1]. Decision "Enable three toolsets and guard writes", "reason not recorded": the findings file (line 113) states the decision with no reason, so this is accurate.
- Author approved wording: no

### Draft build plan (`m01-project-setup-2026-11-11--build-plan`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--build-plan.md`

#### What was done

Verified by author sign-off despite a failed independent Review; the Review verdict was "failed" [E1]. `Resources/Docs/Plan.md` came from the grilling session; the build pass checked it against the nine requirements and reconciled it with the finished `pcg-install` card (Stage 0 spike and determinism shown as open, plugin list aligned, PCGToolset, PCGPythonInterop and MeshTerrainMode marked authoring-only, a Mermaid data-flow diagram added); the glossary gained PCG [E1]. The Review failed requirement 1 and 8 (Plan.md listed the review Seeds as open while Scope.md fixed them as 42, 1337, 2026) and left requirement 9 unverified (Nanite, Lumen, DEM, EVC have no glossary entries) [E1]. The Seeds contradiction was fixed the same day by demoting Seeds to Nice tier in Scope.md; the glossary-term question and the Stage 0 follow-up card remain open [E1]. Not verified: Mermaid rendering [E1]. `Plan.md` is untracked, so no commit holds it [E2].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| PCG Option B chosen | Chosen by the user; further reason not recorded | [E1] (Review, req 2) |
| Seeds demoted to Nice tier in Scope.md | Resolves the Plan/Scope contradiction; deeper reason not recorded | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--build-plan.md` (Build notes, Review, Author sign-off)
- [E2] `git status` at draft time (`Resources/Docs/Plan.md` listed untracked)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. Decision "PCG Option B chosen", reason "Chosen by the user; further reason not recorded". A reason is recorded in `Resources/Docs/Plan.md` lines 7-13 (options table: B "**Chosen.** PCG-native; best case-study story."; A is the fallback because runtime Nanite build for a Landscape is unproven; C rejected because it breaks launch-time generation). The Review the entry cites (req 2) passed exactly because Plan.md states "the reason one was chosen". Plan.md is not cited.
  2. "The Seeds contradiction was fixed the same day by demoting Seeds to Nice tier in Scope.md". This repeats the sign-off wording, but the files show something different. The contradiction was about the three *review* Seeds (42, 1337, 2026). Scope.md line 14 demotes *deterministic* Seeds to Nice; the review Seeds stay fixed (Scope.md line 34). The fix was that Plan.md line 70 now names 42, 1337, 2026 and the open question was replaced (Plan.md line 105). The decision row "Seeds demoted to Nice tier" has the same imprecision.
  3. Omission: the Review's third fix item (stale pcg-install line at Plan.md:85, req 7 "drift") is not in the list of what remains open. Whether it was fixed was not checked.
- Supported as cited: verdict "failed" and author sign-off ruling over it [E1]; Build-notes reconciliation list and glossary gaining PCG [E1]; req 1 and 8 fail cause, req 9 unverified with Nanite, Lumen, DEM, EVC [E1]; glossary-term question and Stage 0 card still open [E1]; Mermaid rendering not verified [E1]; `Plan.md` untracked (`git status --short` shows `??`) [E2].
- Author approved wording: no

### Install Unreal PCG frameworks (`m01-project-setup-2026-11-11--pcg-install`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--pcg-install.md`

#### What was done

Verified by author sign-off despite a failed independent Review: requirements 4, 7 and 8 failed, 2 (Plugins UI part) and 5 were unverified [E1]. A 12-plugin required list (including core `PCG`) was agreed with the user, enabled in `PGenAusLandscape.uproject`, and the log showed no load errors [E1]. Nine small PCG sample graphs were built under `Content/Samples/PCGSmokeTest` with the level `L_Smoke`; seven are proven by point counts and data views, two MeshTerrain graphs are unproven because the MeshPartition actors have no terrain [E1]. Not built: PythonInterop, BiomeCore, GeometryScript CombineActors; evidence images exist for two graphs only [E1]. Committed in `aeed93a` and `52c8da1`, not pushed [E1][E2]. The Shipping runtime spike (req 7) and Seed determinism (req 8) were deferred to M02 pending research, and requirement 4 was amended; parked work is in two backlog cards [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Many tiny single-use-case samples with `USE WHEN ... SHOWS ...` descriptions | So an agent can find examples by intent (user, stated twice) | [E1] |
| Wrap plugin samples via `AddSubgraphNode` | Keeps each sample 2 to 4 nodes; accepts graphs outside `ListAvailableSubgraphs` | [E1] |
| Strip `L_Smoke` to a clean level (132 actors removed) | The author chose it after the level arrived as a copy of Sample | [E1] |
| Reqs 7 and 8 deferred to M02 | Pending research; Seeds demoted to Nice tier | [E1] |
| Mesh Terrain creation becomes a new toolset and skill | User: "this sounds like an example of a new toolset/skill we will need to build" | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--pcg-install.md` (Build notes, Autopsy, Review, Author sign-off)
- [E2] Commits `aeed93a`, `52c8da1` (`git log`)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. "Committed in `aeed93a` and `52c8da1`, not pushed [E1][E2]." Out of date. [E1] said "Not pushed" at build time, but `git status -sb` now shows `main...origin/main [ahead 2]`, and the two unpushed commits are `f785f44` and `2aed636`. So `aeed93a` and `52c8da1` are on `origin/main`. [E2] (`git log`) cannot show push state either way.
  2. Decision "Wrap plugin samples via `AddSubgraphNode`", reason "Keeps each sample 2 to 4 nodes; accepts graphs outside `ListAvailableSubgraphs`". This comes from the Autopsy's "What went well", an outcome noticed after the fact, not a reason recorded when the choice was made. The Build notes contradict "2 to 4 nodes": `PCG_Smoke_GeometryScript` wraps `BooleanOp`, "about 8 nodes". The reason at decision time is not recorded.
  3. Decision "Many tiny single-use-case samples...", reason "So an agent can find examples by intent (user, stated twice)". [E1] records the user's principle as "the more simple examples showing different contexts/use cases Claude can refer to, the better". The "find by intent" part is the builder's reason for the `USE WHEN ... SHOWS ...` descriptions, not the user's words. [E1] also cites the engine's "dynamic examples" guidance as a reason (Build notes, Req 4 update), which is left out. Minor attribution blur.
  4. "seven are proven by point counts and data views". [E1] Final status says the two GeometryScript graphs are proven by JPEG captures and "the rest are proven by point counts and data views". Minor.
- Supported as cited: Review fail/unverified list (4, 7, 8 fail; 2 UI part and 5 unverified) and author sign-off [E1]; 12-plugin list including `PCG`, agreed with user, `.uproject`, log clean [E1]; nine graphs under `Content/Samples/PCGSmokeTest` and `L_Smoke` (`git show --stat aeed93a`) [E1][E2]; MeshTerrain blocker; not-built list; two evidence images (both in `aeed93a`); reqs 7 and 8 deferred, req 4 amended, two backlog cards [E1]; strip-level and MeshTerrain-toolset decisions with the quoted user line [E1].
- Author approved wording: no

### Integrate Unreal with VS Code (`m01-project-setup-2026-11-11--vscode-integration`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--vscode-integration.md`

#### What was done

Verified by author sign-off despite an unrun Review: requirements 1 to 4 (workspace opens, IntelliSense, editor compile, debugger attach) were never run and the author accepted them [E1]. The setup was already committed in `d089337`: workspace file, `.vscode/c_cpp_properties.json`, an "Attach to UnrealEditor" launch config, gitignore for generated files, and `Resources/Docs/VSCODE-SETUP.md`; generated compile commands and `.sln`/`.slnx` files were untracked [E1][E2]. Only requirement 5 (repo hygiene) passed on file evidence; requirement 6 passed on content but its reproducibility is unverified [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Building stays in the Unreal editor, VS Code is for editing and debugging | Reason not recorded | [E1] |
| Accept requirements 1 to 4 unrun | Author ruling at M01 close; reason not recorded | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--vscode-integration.md` (description, Build notes, Review, Author sign-off)
- [E2] Commit `d089337` (`git show --stat`)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. "Verified by author sign-off despite an unrun Review". Inaccurate. [E1] has a full independent Review (2026-11-12, files and git only) with a verdict of "not verified". What went unrun was requirements 1 to 4 (they need the VS Code GUI, editor and debugger), not the Review. The sign-off itself says "not run by the reviewer".
  2. "The setup was already committed in `d089337`: workspace file, `.vscode/c_cpp_properties.json`, ... [E1][E2]". [E2] does not support `c_cpp_properties.json`: `git show --stat d089337` lists `.gitignore`, the workspace file and `VSCODE-SETUP.md`, plus deletions of the generated compile-commands and `.sln`/`.slnx` files. `c_cpp_properties.json`'s only commit is `83c3d28` (initial project). The error comes from the card's Build notes. The "Attach to UnrealEditor" config is inside the workspace file, so it is covered.
- Supported as cited: requirements 1 to 4 never run and accepted by the author [E1]; generated files gitignored and untracked [E1], deletion of tracked copies in `d089337` [E2]; req 5 pass, req 6 content pass with reproducibility unverified [E1]. Both decisions marked "reason not recorded": the card description states the editor-builds split without a reason, and the sign-off gives no reason. Accurate.
- Author approved wording: no

### Develop journalistic review process (`m01-project-setup-2026-11-11--journalistic-review`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--journalistic-review.md`

#### What was done

Verified by author sign-off; no requirement failed in the Review, but requirements 3, 5 and 8 were `unverified` [E1]. `Resources/Docs/Journal/PROCESS.md`, `TEMPLATE.md`, `m01-project-setup.md` and the skill `.claude/skills/journal/SKILL.md` (modes `draft`, `check`) were written, and the map line in the M01 card updated [E1]. A dry run drafted the `project-scope` entry; a fresh opus agent flagged the planted claim plus three more, and the drafting lesson was to write "reason not recorded" when no reason exists [E1][E2]. The tools named for the autopsy (ponytail-review, `/insights`, `/usage`, `/skill-doctor`, `/context`) came from the docs and none was run locally [E1]. After the Review, the skill was set to run at milestone close alongside the Autopsy [E1]. These files are uncommitted at draft time [E3].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Warn-only hook skipped | Author decision; reason not recorded | [E1], [E4] |
| Journal skill invoked at milestone close with the Autopsy | Author decision at sign-off; reason not recorded | [E1], [E4] |
| Drafts write "reason not recorded" when none exists | My own draft invented "why" text and the check caught it | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--journalistic-review.md` (Build notes, Review, Author sign-off)
- [E2] `Resources/Docs/Journal/m01-project-setup.md` (project-scope entry and its Fact-check)
- [E3] `git status` at draft time (`Resources/Docs/Journal/` untracked)
- [E4] `Resources/Docs/Journal/PROCESS.md` line 3

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. Decision "Drafts write 'reason not recorded' when none exists", reason "My own draft invented 'why' text and the check caught it". First-person wording copied from the builder's Build notes. In the Journal, "My" has no clear owner. It reads as the entry's drafter, but the card's builder wrote the original draft. Content supported by [E1] Lesson line; wording needs a named subject.
  2. "a fresh opus agent flagged the planted claim plus three more [E1][E2]". The flags are supported ([E2] lines 36-39). The "fresh opus" part is not independently supported: [E1] Review req 5 says the separate fresh session "rests only on the entry's own text" and marks req 5 `unverified`. The entry states it as fact.
  3. "requirements 3, 5 and 8 were `unverified` [E1]". Partly supported. The Review rates req 8 "Pass (spec), tools `unverified`", not plain `unverified`. The sign-off says "Requirements 5 and 8 stayed unverified" and does not mention 3. The entry merges the two sources without saying so.
- Supported as cited: no requirement failed (Review verdict) [E1]; files written and map line updated [E1]; tools named from docs, none run [E1]; skill set to run at milestone close after the Review (sign-off) [E1], PROCESS.md line 3 [E4]; Journal and `.claude/skills/journal/` untracked (`git status --short`) [E3]; hook-skipped and milestone-close decisions marked "reason not recorded", and no reason found in [E1] or [E4].
- Author approved wording: no

### Integrate Unreal MCP with Claude (`m01-project-setup-2026-11-11--unreal-mcp-claude`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--unreal-mcp-claude.md`

#### What was done

Verified by author sign-off despite an unverified requirement: requirement 2 (visible and undoable write) was not confirmed, and the Review could not find the test volume [E1]. `.mcp.json` was added at the repo root, and `Config/DefaultEditorPerProjectUserSettings.ini` sets `bAutoStartServer=True` and `ServerPortNumber=8000`, because the plugin's default is false and the server never listened [E1][E2]. `claude mcp list` showed `unreal` connected at `http://127.0.0.1:8000/mcp` (requirement 1 passed in Review) [E1]. The Terminal plugin was enabled in the `.uproject` [E2]. Open items: the undo check, stale Build notes (they say only 3 toolsets and no actor-spawn tool; the Review found 25 toolsets including SceneTools `add_to_scene_from_class`), the leftover `PCG_MCPSmokeTest` asset, and an absolute `[Terminal]` path [E1].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Use Epic's built-in `ModelContextProtocol` plugin over HTTP | Reason not recorded | [E1] |
| Commit the auto-start ini setting | Plugin default is not to start the server | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--unreal-mcp-claude.md` (Build notes, Review, Author sign-off)
- [E2] Commit `61a276a` (`git show --stat`: `.mcp.json`, ini, `.uproject`)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. "Verified by author sign-off despite an unverified requirement: requirement 2". Incomplete. [E1] Review also marks requirement 3's fresh-checkout half `unverified` ("Not tested: a fresh clone"), and the Review verdict was "not verified". Saying "an unverified requirement" (singular) understates it.
- Supported as cited: `.mcp.json` at repo root and ini with `bAutoStartServer=True`, `ServerPortNumber=8000` because the default is false and the port was closed [E1]; all three files in `61a276a` (`git show --stat`) [E2]; Terminal plugin added to `.uproject` in `61a276a` (diff shows `"Name": "Terminal", "Enabled": true`) [E2]; `claude mcp list` connected and req 1 pass [E1]; open items including 25 toolsets and `add_to_scene_from_class` drift, leftover asset, absolute `[Terminal]` path [E1]; both decisions (the plugin choice has no recorded reason; the auto-start reason matches Build notes).
- Author approved wording: no

### Install tier-1 Unreal skills, toolsets and hooks (`m01-project-setup-2026-11-11--unreal-tooling-tier1`)

Verified: 2026-11-12 · Card: `Resources/Docs/Kanban/m01-project-setup-2026-11-11--unreal-tooling-tier1.md`

#### What was done

Verified by author sign-off; no requirement failed in the Review, but 1, 2, 5 and 7 were partly `unverified` (live editor or fresh session needed) and 9 had gaps [E1]. Added to the `.uproject`: `EditorToolset`, `LiveCodingToolset`, `AutomationTestToolset` [E1]. Epic's skills plugin (v3.1.2, MIT) was pinned by sha through a local marketplace at project scope [E1]. Hooks `asset-guard.cjs`, `asset-snapshot.cjs` and a restore script were written with tests, which passed in Review [E1]. `.gitattributes` (20 LFS patterns) was added, committed in `aeed93a` [E1]. The `pgen-unreal` skill and two C++ skills from `quodsoler/unreal-engine-skills` (MIT, sha `f3742d7`) were added [E1]. Open: editor and fresh-session checks, an absolute marketplace path in `.claude/settings.json`, and uncommitted `.claude` files (hooks, settings, marketplace, ue-cpp skills) [E1][E2].

#### Decisions made and why

| Decision | Why | Source |
|----------|-----|--------|
| Hooks in project `.claude/hooks`; Epic plugin at project scope | Reason not recorded | [E1] |
| Pivot bottom-centre, UE defaults for units and axes | Author decision; reason not recorded | [E1] |
| Snapshot reimplemented from `asset-seatbelt` rather than copied | Reason not recorded | [E1] |
| Unknown MCP call kind is snapshotted | `AIAccessMode` is only a client hint, so it is not trusted | [E1] |
| Single editor-owner agent, no lock hook | Author decision; reason not recorded | [E1] |

#### Evidence

- [E1] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--unreal-tooling-tier1.md` (Build notes, Review, Author sign-off)
- [E2] `git status` at draft time (`.claude/hooks/`, `.claude/settings.json`, `.claude/local-marketplace/` untracked)

#### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims:
  1. Decision "Pivot bottom-centre, UE defaults for units and axes", reason "Author decision; reason not recorded". A reason is recorded in the skill the card names (`.claude/skills/pgen-unreal/SKILL.md` lines 72-78): pivots at bottom-centre "so scatter lands on the ground without offsets", and Epic's advice "is to standardise transform conventions per project and write them down". Not cited.
  2. Decision "Single editor-owner agent, no lock hook", reason "Author decision; reason not recorded". A reason is recorded in the research file the card builds from (`Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md` line 115): "Already enforced by the kanban flow (differently); no lockfile hook needed now." Not cited.
  3. Decision "Unknown MCP call kind is snapshotted", reason "`AIAccessMode` is only a client hint, so it is not trusted". Misattributed. In [E1] Build notes item 5, the `AIAccessMode` point is why read and write are judged from tool-name verbs. The reason for snapshotting unknown calls is that it "is safe" (same item: "every call is snapshotted, which is safe").
  4. "no requirement failed in the Review, but 1, 2, 5 and 7 were partly `unverified`... and 9 had gaps". Incomplete. [E1] Review also marks requirement 3 "mostly passes; one part `unverified`" (hook on a real session start; code read before install). The entry copies the Review's verdict line, which also leaves 3 out. Requirement 2 is fully `unverified`, not partly.
  5. Possible recorded reason, author to judge: decision "Hooks in project `.claude/hooks`" is marked "Reason not recorded", but the card's open question frames that option as "(committed, travels with the repo)". That is an option's description, not a stated reason for the choice.
- Supported as cited: three toolsets in `.uproject` [E1]; Epic plugin v3.1.2 MIT pinned by sha through `pgen-local` at project scope [E1]; hooks plus restore script with tests passing in Review [E1]; `.gitattributes` 20 patterns, in `aeed93a` (`git show --stat`: `.gitattributes | 20`) [E1]; `pgen-unreal` and two C++ skills from `quodsoler/unreal-engine-skills` MIT `f3742d7` [E1]; open items, and `.claude` hooks, settings, marketplace and ue-cpp skills untracked (`git status --short`) [E1][E2]; snapshot "reimplemented rather than copied" marked reason not recorded (card says only that the Python original was reviewed; no reason stated).
- Author approved wording: no

## Autopsy

### Summary

A **Review** here is a check of a card's requirements by a session that did not build it; a **sign-off** is your ruling that closes a card regardless of the Review.

- **Went well.** All ten M01 cards are closed and M02 to M11 are on the board. The toolchain works: the Unreal MCP connects [E7], PCG plugins load and nine sample graphs exist, seven proven [E5], and the asset-guard hooks and Git LFS pass their tests [E8]. Reviews and fact-checks caught real errors before they spread, such as `Plan.md` contradicting `Scope.md`.
- **Went wrong.** No card passed its Review on its own: six were closed by your sign-off over failed or incomplete Reviews, and four had no independent Review. Checks that need the live editor, VS Code or a fresh clone were never run. The setup only works on this machine (two absolute paths, uncommitted `.claude` files, `Plan.md` and `Scope.md` untracked). Journal drafts often invented reasons, or missed reasons recorded in linked files.
- **Changes for M02 (for you to accept or reject).** Commit the untracked files first; give the deferred Shipping runtime test a card and decide if it is M02 or M04; plan one review wave that owns the editor; capture reviewer-session usage before those sessions end.
- **Needs your answer.** The reported HTTP 429 reviewer stop has no record on disk; confirm it or cut it.

The detail below is evidence-tagged. Groupings and proposals are this Autopsy's own reading, not recorded decisions. Written 2026-11-12 by a fresh opus session that built, reviewed and drafted nothing in M01 [E1].

### How each card closed

| Card | Planned in brief? | Review | Verdict | How it closed |
|------|-------------------|--------|---------|---------------|
| project-scope | yes [E3] | none on the card [E12] | none | `verified`, no Build notes or Review section [E12] |
| plan-milestones | yes [E3] | author approval only [E11] | approved | author approval [E11] |
| skills-hooks-research | yes [E3] | builder self-check, "not the independent review" [E13] | none | `verified` with no Review section [E13] |
| claude-rules | yes [E3] | author read the file and approved [E10] | approved | author verification [E10] |
| vscode-integration | yes [E3] | independent [E6] | not verified | author sign-off; reqs 1 to 4 accepted unrun [E6] |
| unreal-mcp-claude | yes [E3] | independent [E7] | not verified | author sign-off; undo check open [E7] |
| journalistic-review | yes [E3] | independent [E9] | no fail, stays `ready-to-test` | author sign-off [E9] |
| unreal-tooling-tier1 | no, added 2026-11-12 [E8] | independent [E8] | no fail, stays `ready-to-test` | author sign-off [E8] |
| build-plan | no, added 2026-11-12 [E4] | independent [E4] | **failed** | author sign-off [E4] |
| pcg-install | yes [E3] | independent [E5] | **failed** | author amended and deferred reqs, then sign-off [E5] |

### Plan vs actual

- **Plan.** The brief lists eight M01 items [E3]. The map's Destination is "all child cards `verified`, and M02+ exist on the board" [E2]. The map's review rule is that the user or a fresh opus session checks the requirements and sets `verified` or `failed` [E2].
- **Actual.** Ten child cards: the eight from the brief plus `build-plan` and `unreal-tooling-tier1`, both created 2026-11-12 [E4][E8]. All ten are `verified` and M02 to M11 exist [E2][E11]. The Destination is met on the `status:` field.
- **Gap.** Six cards had an independent Review; none of those six reached `verified` through its Review. Two failed, two were "not verified", two stayed `ready-to-test` [E4][E5][E6][E7][E8][E9]. All six carry the same author sign-off paragraph: "Status set to `verified` by author decision, not because every requirement passed" [E4][E5][E6][E7][E8][E9]. The other four had no independent Review at all [E10][E11][E12][E13].
- **Still open on the map.** The M01 map card itself is still `status: "in-progress"` [E2], while M02, which is `Blocked by` M01, is already `in-progress` [E23].
- **Not committed.** The commits for M01 build work all fall on 2026-11-12, ending with `2aed636` [E21]. The six sign-offs, `Plan.md`, `Scope.md`, this Journal and the M02 to M11 cards are uncommitted or untracked [E20].

### The two cards that failed review

**`build-plan`.** The Review failed requirements 1 and 8: `Plan.md` listed the review Seeds as an open question, but `Scope.md` already fixed them as 42, 1337 and 2026 [E4]. It also flagged a stale `pcg-install` line (Plan.md:85) and left requirement 9 `unverified` (Nanite, Lumen, DEM, EVC have no glossary entries) [E4].
- Resolved: `Plan.md` now names 42, 1337, 2026 in Stage 2 [E15], and the stale line now says the plugin work is done [E15]. Both were fixed after the Review; the card was then closed by sign-off, not by a re-review [E4].
- Still open: the glossary question (no entries for those four terms [E24]) and the Stage 0 follow-up card [E4].

**`pcg-install`.** The Review failed requirements 4 (no sample for BiomeCore, BiomeSample, PythonInterop; two MeshTerrain graphs produce nothing; screenshots for two graphs only), 7 (Shipping spike not run) and 8 (determinism not run), with 2 (UI part) and 5 `unverified` [E5]. It offered two ways to pass: amend the card to match the author's decisions with sign-off, or build the missing samples and run the spike [E5].
- Resolved by the first route: requirement 4 was amended to pass "on the graphs that were built", and 7 and 8 were deferred to M02 pending research [E5]. The card was closed by sign-off, not by passing [E5].

### Requirements left unverified and accepted

| Card | Requirement | Why it stayed open |
|------|-------------|-------------------|
| vscode-integration | 1 to 4 (workspace, IntelliSense, editor compile, debugger); 6 reproducibility | Need the VS Code GUI, running editor, debugger [E6] |
| unreal-mcp-claude | 2 (visible, undoable write); 3 fresh-checkout half | Needs a human undo check; no fresh clone tested [E7] |
| unreal-tooling-tier1 | 1, 2, 5, 7 partly; 3 one part; 9 gaps | Live editor or fresh session needed; the editor was owned by another reviewer that wave [E8] |
| journalistic-review | 3 (manual-only ambiguity), 5 (fresh-session claim), 8 (tools not run) | Author ruling needed; claim rests on entry text; commands not run [E9] |
| build-plan | 9 (glossary) | Author to say whether product names and acronyms count as new terms [E4] |
| pcg-install | 2 UI part, 5 | Need the live editor or MCP, which the reviewer could not call [E5] |
| claude-rules | 5.8-vs-5.9 and compile rules | Weakly probed; ablation probes ran on copies that already held the rules [E10] |

### Wrong assumptions caught

Caught by the independent reviewers:
- `Plan.md` contradicted `Scope.md` on the review Seeds [E4].
- Stale Build notes on `unreal-mcp-claude`: "3 toolsets" and "no generic actor-spawn tool"; the Review found 25 toolsets, including SceneTools `add_to_scene_from_class` [E7].
- Stale `Plan.md` line saying `pcg-install` still had plugin work to do [E4].
- `pgen-unreal` skill recorded as "~75 lines"; it is 84 [E8].
- The `journal` skill's description let the model invoke it automatically, while the card asked for manual invocation [E9].

Caught by the author, not by a review:
- "No MCP tool creates or saves a level, so you must do it manually." The builder had read only `SceneTools`; `AssetTools.move` plus `save_assets` did it [E5][E10].
- A `head -60` read of `ProjectBrief.md` missed M02 and M03, and the session said it had "looked at the brief" [E10].

Caught by the builder in its own Autopsy:
- `PCG_Smoke_MeshTerrain` was recorded as a "weak pass" while it was reading an empty actor (`megaMeshComponent = None`) [E5].
- A new level was assumed empty; it was a copy of the Sample level with 132 stray actors [E5].

### Decisions revisited

| Decision | Before | After | Source |
|----------|--------|-------|--------|
| Deterministic Seeds | Required ("same seed gives the same terrain") [E12] | Demoted to Nice; review Seeds stay fixed [E14] | [E14] |
| `journal` skill trigger | "Use when a card has just been set to `verified`" [E9] | Run at milestone close with the Autopsy [E17][E1] | [E9][E17] |
| `pcg-install` reqs 4, 7, 8 | One sample per plugin; card absorbs Plan Stage 0 [E5] | 4 amended; 7 and 8 deferred to M02 [E5] | [E5] |
| Sample design | "One graph per plugin" [E5] | Many tiny use-case graphs (user, stated twice) [E5] | [E5] |

Knock-on effects the evidence shows, with no recorded resolution:
- The `build-plan` sign-off says the Seeds contradiction was fixed by "Seeds demoted to Nice tier"; the files show the fix was `Plan.md` naming the review Seeds [E4][E15][E16].
- With deterministic Seeds Nice, whether HUD seed entry stays Must is "awaiting the author" [E15].
- The deferred Shipping spike has no card. The two backlog cards do not mention it; only determinism appears, in a third backlog card [E22]. `pcg-install` and `Plan.md` say "M02" [E5][E15], but M04's goal is "prove runtime terrain creation in a Shipping build" [E22]. Which Milestone owns it is not recorded.

### Fact-check flags

This file holds **30** numbered unsupported-claim flags across the ten entries, counted from their Fact-check sections [E16]. The brief for this Autopsy said 22; that does not match the file, and the difference is not explained here.

| Pattern | Flags (entry #flag) | Count |
|---------|---------------------|-------|
| "Reason not recorded" written when a linked, uncited file records a reason | claude-rules #2; skills-hooks #1, #2; build-plan #1; tier1 #1, #2, #5 (possible) | 7 |
| Reason invented, or attached to the wrong decision | project-scope #2, #3; claude-rules #1; plan-milestones #1; pcg-install #2, #3; tier1 #3 | 7 |
| Error copied from the card's own text | skills-hooks #3; vscode #2; build-plan #2; tier1 #4; journalistic #1 | 5 |
| Understates what stayed unverified, or how the card closed | vscode #1; mcp #1; journalistic #3; plan-milestones #2; build-plan #3 | 5 |
| Missing or weak evidence tag | project-scope #1 (planted), #4; claude-rules #3; journalistic #2; pcg-install #4 | 5 |
| Stale at check time | pcg-install #1 (push state) | 1 |

Main pattern: 14 of 30 flags are about reasons, either invented or missed in a linked file the entry did not cite [E16].

### Rate-limit stop

The brief for this Autopsy reports that all six independent reviewers stopped on HTTP 429 (rate limit) and were later resumed. **Unsupported:** no file, commit or card section records the stop, the resume, or which Review steps ran before and after it. Searching the repo for "429", "rate limit" and "resume" found nothing relevant. Six independent Reviews do exist, all dated 2026-11-12 [E4][E5][E6][E7][E8][E9]. The author should confirm this and say where it is recorded, or it should be cut.

### Reproducibility gaps (recurring)

The same gap appeared on three cards: setup works on this machine only.
- Absolute local paths: the `[Terminal]` startup command in the committed ini [E7][E19], and the `pgen-local` marketplace path in `.claude/settings.json` [E8][E18].
- Uncommitted `.claude` files: hooks, `settings.json`, the local marketplace, the `journal` and `ue-cpp` skills are untracked; only `pgen-unreal/SKILL.md` and `render-svg.ps1` are tracked [E8][E20].
- Uncommitted source-of-truth docs: `Plan.md` and `Scope.md` are untracked [E20][E4].
- A one-line change to `Source/PGenAusLandscape/PGenAusLandscape.cpp` of unknown owner, flagged in the `vscode-integration` Review, is still uncommitted [E6][E20].
- No fresh clone was tested on any card [E6][E7][E8].

### Process changes proposed for M02

Proposals for the author to accept or reject. Each traces to the evidence above.
1. Commit the `.claude` files, `Plan.md`, `Scope.md`, the Journal and the M02 to M11 cards before M02 build work, and decide what to do about the two absolute paths [E18][E19][E20].
2. Give the Shipping runtime spike an owning card, and settle whether it belongs to M02 or M04 [E5][E15][E22].
3. Settle the M01 map card's own status, since M02 is `in-progress` while it is `Blocked by` M01 [E2][E23].
4. Plan one review wave that owns the editor, so live-editor requirements are run instead of marked `unverified` [E8][E7][E5].
5. When drafting entries, read the research files and skills a card links before writing "reason not recorded", and check Build notes against the files [E16].
6. Before building, ask when a card's wording and its stated purpose differ (the builder's own recommendation) [E5]; before saying a step is manual, sweep every plausible toolset (now a rule in `CLAUDE.md` and `pgen-unreal`, per the `claude-rules` card) [E10].
7. Capture reviewer-session output (see below) before each reviewer session ends [E1].

### Reviewer context usage

**Not captured.** `PROCESS.md` requires this Autopsy to cite `ponytail-review` findings on the reviewers' work and the output of `/insights`, `/usage`, `/skill-doctor` and `/context` from the reviewer sessions, captured while those sessions still exist [E1]. This session cannot run slash commands, and the six reviewer sessions have ended. No such output is in the repo. The `journalistic-review` card already notes that none of these commands has been run on this machine [E9].

The only usage data known to exist is the subagent token counts the harness reported to the orchestrator. This session does not have them, so none are given.

For the author to paste here, if still available:
- `ponytail-review` findings on each of the six Reviews (`build-plan`, `pcg-install`, `vscode-integration`, `unreal-mcp-claude`, `unreal-tooling-tier1`, `journalistic-review`).
- `/insights` output covering the reviewer sessions.
- `/usage` output for each reviewer session (per-skill and per-subagent breakdown).
- `/skill-doctor` output.
- `/context` output from a reviewer session.
- The harness's subagent token report for the six reviewers, with the tool named.

This Autopsy states no token or cost figures.

### Evidence

- [E1] `Resources/Docs/Journal/PROCESS.md` (line 3: skill at milestone close; "Milestone autopsy" section: author, coverage, reviewer-insight tools, no-own-figures rule)
- [E2] `Resources/Docs/Kanban/m01-project-setup-2026-11-11.md` (line 3 `status: "in-progress"`; Destination line 20; Review rule line 32)
- [E3] `Resources/ProjectBrief.md` lines 68-76 (the eight planned M01 items)
- [E4] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--build-plan.md` (created line 8; Build notes lines 36-38; Review lines 46-56; Author sign-off lines 59-60)
- [E5] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--pcg-install.md` (reqs lines 25-31 with amendment line 26; "absorbs Plan Stage 0" line 38; Build notes lines 67, 68, 77, 79; Autopsy lines 92-113; Review lines 115-128; Author sign-off lines 130-133)
- [E6] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--vscode-integration.md` (Review lines 36-45, uncommitted `.cpp` line 38; Author sign-off line 50)
- [E7] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--unreal-mcp-claude.md` (Build notes line 29; Review lines 37-55; Author sign-off line 60)
- [E8] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--unreal-tooling-tier1.md` (created line 8; Review lines 55, 61, 63, 65; Author sign-off line 70)
- [E9] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--journalistic-review.md` (Build notes line 43; Review lines 55, 57, 60, 64; Author sign-off line 69)
- [E10] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--claude-rules.md` (Observed failures lines 44-57; Build notes lines 73, 81)
- [E11] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--plan-milestones.md` (Build notes line 34; Review line 40)
- [E12] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--project-scope.md` (requirements only, lines 18-33; req 3 "same seed gives the same terrain"; no Build notes or Review section)
- [E13] `Resources/Docs/Kanban/m01-project-setup-2026-11-11--skills-hooks-research.md` (Build notes line 44; no Review section)
- [E14] `Resources/Docs/Scope.md` (line 14 Seeds demoted; line 24 Nice tier; line 34 review Seeds 42, 1337, 2026)
- [E15] `Resources/Docs/Plan.md` (line 68 Stage 0 deferred to M02; line 70 review Seeds named; line 85 pcg-install line; line 105 HUD seed-entry question)
- [E16] This file, `## Entries`, the Fact-check section of each entry (unsupported-claim lists)
- [E17] `.claude/skills/journal/SKILL.md` (line 3 description; line 8)
- [E18] `.claude/settings.json` line 28 (absolute `pgen-local` path)
- [E19] `Config/DefaultEditorPerProjectUserSettings.ini` line 7 (absolute `StartupCommands` path)
- [E20] `git status --short` and `git ls-files .claude`, run 2026-11-12 at Autopsy time (untracked `.claude` files, `Plan.md`, `Scope.md`, `Journal/`, M02 to M11 cards; modified cards and `PGenAusLandscape.cpp`)
- [E21] `git log` (commits `61a276a`, `d089337`, `aeed93a`, `52c8da1`, `4aa0279`, `f785f44`, `2aed636`, all dated 2026-11-12)
- [E22] `Resources/Docs/Kanban/backlog-unreal-future-skills-tools-2026-11-12.md` line 26 (determinism check); `backlog-pcg-sample-unbuildable-2026-11-12.md` and `backlog-meshterrain-toolset-2026-11-12.md` (no Shipping spike, by grep); `m04-seeded-terrain-2026-11-11.md` line 18
- [E23] `Resources/Docs/Kanban/m02-research-phase-2026-11-11.md` (line 3 `status: "in-progress"`; line 16 `Blocked by` M01)
- [E24] `Resources/Docs/GLOSSARY.md` (Autopsy line 24; no Nanite, Lumen, DEM or EVC entry, by grep)

### Fact-check

- Status: `checked`
- Checked by: fresh opus session, 2026-11-12
- Unsupported claims (flagged for the author, not blocking):
  1. Rate-limit stop and resume of the six reviewers (Summary "Needs your answer"; "Rate-limit stop" subsection). No file, commit or card section records an HTTP 429 stop or a resume. A repo grep for "429" and "rate limit" only finds this Journal file and its copy `m01-project-setup.md`. The Autopsy already marks this unsupported.
  2. "The brief for this Autopsy said 22" (Fact-check flags subsection). No `[E#]` tag, and the brief is not on disk, so this cannot be checked. The count itself is correct: 30 numbered flags (4+3+2+3+3+4+2+3+1+5 across the ten entries), and the pattern table adds up to 30 with every flag placed once.
  3. "Written 2026-11-12 by a fresh opus session that built, reviewed and drafted nothing in M01 [E1]." [E1] (`PROCESS.md`) states the rule, not that this session followed it. Nothing on disk records who wrote the Autopsy. This is the same gap as journalistic-review flag #2.
  4. "No card passed its Review on its own" (Summary). This depends on the Autopsy's own definition of Review, which is a check "by a session that did not build it". The map's review rule [E2] line 32 also lets the user check the requirements and set `verified`. `plan-milestones` requirement 5 asks for author approval recorded in `## Review`, and that approval was given [E11] line 40. `claude-rules` was verified by the author [E10] line 81. Under the [E2] rule, those two cards passed their Review. The split "six closed by sign-off over failed or incomplete Reviews, four with no independent Review" is supported: the six sign-off paragraphs match [E4]-[E9], and project-scope and skills-hooks-research have no Review section [E12][E13].
  5. "Checks that need the live editor, VS Code or a fresh clone were never run" (Summary, no `[E#]`). This overstates the evidence. The `unreal-mcp-claude` Review ran read-only live-editor calls (`list_toolsets`, `find_actors`, `get_current_level`) [E7] line 35, and the `pcg-install` builder ran its graph checks in the live editor over MCP [E5]. What the evidence supports is narrower: the requirements marked `unverified` because they need these were not run.
  6. "`Plan.md` and `Scope.md` are untracked [E20][E4]" (Reproducibility gaps). [E4] (the build-plan card) does not record tracking state. [E20] supports the claim (`git status --short` shows both `??`). The second citation is wrong.
  7. Reviewer context usage: "This session cannot run slash commands, and the six reviewer sessions have ended" and "The only usage data known to exist is the subagent token counts the harness reported to the orchestrator". Neither has an `[E#]` tag, and nothing on disk records either. The subsection states no token or cost figures, which is correct.
  8. The `journal` skill trigger is listed under "Wrong assumptions caught" [E9]. The Review [E9] line 55 calls it an ambiguity in the card's "manually invoked" wording, for the author to settle. It does not call it a wrong assumption. Minor: the Autopsy's grouping differs from the source.
- Checked and supported (summary): card closure table [E2]-[E13]; brief lines 68-76 list eight M01 items [E3]; map status, Destination and Review rule [E2]; M02 `in-progress` and `Blocked by` M01 [E23]; commits all dated 2026-11-12, ending `2aed636` [E21]; `.claude` tracked files are only `pgen-unreal/SKILL.md` and `render-svg.ps1`, and the other `.claude` items, `Plan.md`, `Scope.md`, `Journal/` and M02-M11 cards are untracked, with the `.cpp` change (1 line) and the six signed-off cards uncommitted (`git status --short`, `git ls-files .claude`, `git diff --stat`, run at check time) [E20]; absolute paths at `.claude/settings.json` line 28 [E18] and ini line 7 [E19]; Scope.md lines 14, 24, 34 [E14]; Plan.md lines 68, 70, 85, 105 [E15]; no Nanite, Lumen, DEM or EVC glossary entry [E24]; `pgen-unreal` SKILL.md is 84 lines [E8]; the Shipping spike has no card, since only `backlog-unreal-future-skills-tools` line 26 mentions determinism and the other two backlog cards mention neither (grep), while M04 line 18 claims "prove runtime terrain creation in a Shipping build" [E22]; the Reviewer context usage subsection has no token or cost figures.
- Note: `m01-project-setup.md` was identical to this file at check time. This Fact-check was written only here, per the brief.
- Author approved wording: no
