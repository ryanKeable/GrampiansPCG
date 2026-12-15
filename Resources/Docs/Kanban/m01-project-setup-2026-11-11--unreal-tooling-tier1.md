---
id: "m01-project-setup-2026-11-11--unreal-tooling-tier1"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-12T04:47:43.625Z"
completedAt: null
labels: ["m01", "wayfinder:task"]
order: "a0V"
---
# Install tier-1 Unreal skills, toolsets and hooks

Blocked by: [Investigate Unreal skills/hooks](m01-project-setup-2026-11-11--skills-hooks-research.md)

Build the "install now" set recommended by the research (`Resources/Docs/Research/m01-project-setup-2026-11-11--skills-hooks-research.md`; see its Addenda 2-4 for 5.8 vs 5.9 caveats). Later items live in [Unreal tooling backlog](backlog-unreal-future-skills-tools-2026-11-12.md). Grill these requirements before building; build tasks own disjoint files (`.uproject`, `.gitattributes`, `.claude/**`) so they can run in parallel waves.

Decisions already made (user, 2026-11-12): enable the three toolsets and guard writes; single editor-owner agent (no lock hook); determinism check is nice-to-have and out of scope here.

## Test & pass requirements

1. **Toolsets enabled.** `PGenAusLandscape.uproject` lists `EditorToolset`, `LiveCodingToolset`, `AutomationTestToolset` (`PCGPrimitives` stays enabled). Check: restart the editor, run `list_toolsets`. Expected: all three appear alongside the existing PCG and AgentSkill toolsets, and the editor loads with no plugin errors.
2. **Compile works over MCP.** Check: with Live Coding enabled in Editor Preferences, make a trivial body-only C++ change and call `LiveCodingToolset.CompileLiveCoding`. Expected: returns success or UBT diagnostics. Note in Build notes that a new `UFUNCTION` needs an editor restart.
3. **Epic skills plugin installed.** Source: `EpicGames/unreal-engine-skills-for-claude-code-plugin` (MIT). Check: its code and hook are read before install and the install scope (project vs user) is recorded; start a new Claude session. Expected: the `unreal-mcp` skill is listed and the SessionStart hook runs without error on Windows (Git Bash).
4. **Asset guard hook.** A project-level PreToolUse hook (cloned from `unity-yaml-guard.cjs`) denies Edit/Write/Bash writes to `.uasset|.umap|.ubulk|.uexp` and points at MCP. Check: attempt to write a dummy `Content/test.uasset`. Expected: denied with the MCP message; editing a `.cpp` file is unaffected; a hook parse error fails open.
5. **Pre-write snapshot.** Before Write/Execute-mode `mcp__unreal__call_tool` calls, assets are copied to the git-ignored `Backup/`. Source idea: `klavdiy-core/asset-seatbelt` (MIT), reviewed first; adapt or reimplement. Check: run an MCP write on a test asset. Expected: a snapshot exists and can be restored. Record how read-only calls are told apart from writes (`AIAccessMode` is only a client hint).
6. **Git LFS set up.** `.gitattributes` marks `.uasset`, `.umap`, `.ubulk`, `.uexp` and other binary content for LFS before the first asset is committed. Check: `git lfs track` and a test commit of a dummy asset. Expected: stored as an LFS pointer; the existing `.gitignore` is reviewed and gaps (e.g. `.claude/settings.local.json`, `.devtool/`) recorded.
7. **Project skill written.** One `.claude/skills/<name>/SKILL.md` as the single source of truth for Unreal work: which PCG Primitives to prefer, transform/pivot conventions, the PCG "one actor at a time per graph" rule, and a pointer to `GLOSSARY.md`. Follows Epic's guidance (novel info only, collegial, short, no embedded property/function names). Check: a fresh session loads it for a PCG task. Expected: the skill is used and stays under about 100 lines.
8. **C++ style skills (optional cherry-pick).** From `quodsoler/unreal-engine-skills` (MIT), only the C++ style/reflection skills relevant to this project, not the 27-skill pack. Check: each imported skill is listed with its source and licence. Expected: no skill is imported unread, and none references a pre-5.8 API without a note.
9. **Documented.** `## Build notes` records what was enabled or installed, versions/commit hashes, and every unverified item (5.8 behaviour, hook Windows quirks). Expected: a fresh checkout plus the notes reproduces the setup.

## Open questions to grill before building
- Hook location: project `.claude/hooks` (committed, travels with the repo) or user-level `~/.claude/hooks`?
- Plugin scope for Epic's skills plugin: project or user?
- Is the project skill allowed to be edited inline by the main session, or does it go to a subagent (see `delegate-dirs.json`)?
## Build notes (2026-11-12)

Decisions: hooks in project `.claude/hooks`; Epic plugin at project scope; project skill written by subagent; task 8 included.

1. **Toolsets**: `EditorToolset`, `LiveCodingToolset`, `AutomationTestToolset` added to `.uproject`. NOT yet verified: restart editor, run `list_toolsets`.
2. **Compile over MCP**: NOT yet verified (needs editor restart + Live Coding enabled). A new `UFUNCTION` needs an editor restart; body-only changes can live-compile.
3. **Epic plugin**: the repo is a bare plugin (no `marketplace.json`), so `.claude/local-marketplace/.claude-plugin/marketplace.json` (`pgen-local`) pins it by sha `0e27bde2b55c5d3f6948532f4296aaa3654d8f4b` (v3.1.2, MIT). Installed at project scope; keys are in `.claude/settings.json`. Code and hook were read: the SessionStart hook is local, read-only, no network. Unverified: it runs under Git Bash on a new session; the skill expects an MCP server named `unreal-mcp`/`unreal-mcp-proxy`, but ours is `unreal` (`mcp__unreal__*`).
4. **Asset guard**: `.claude/hooks/asset-guard.cjs` (+ test). Regex heuristic for Bash; PowerShell tool not covered; fails open.
5. **Snapshot**: `.claude/hooks/asset-snapshot.cjs`, `asset-snapshot-restore.cjs` (+ test), reimplemented from `klavdiy-core/asset-seatbelt` (Python original reviewed). Read vs write is judged from tool-name verbs in the args (`AIAccessMode` is only a client hint); unknown means snapshot. Snapshots go to `Backup/snapshots/<ts>/`, newest 20 kept. Unverified: the real `call_tool` payload shape (if the tool-name key differs, every call is snapshotted, which is safe).
6. **Git LFS**: `.gitattributes` (20 patterns) added; verified in a scratch repo that a dummy `.uasset` becomes an LFS pointer. git-lfs 2.13.2 is old. Already-committed binaries are not migrated. `.gitignore`: added `.claude/settings.local.json`; `.devtool/` and `graphify-out/` need nothing yet.
7. **Project skill**: `.claude/skills/pgen-unreal/SKILL.md` (~75 lines). Pivot bottom-centre, UE defaults for units and axes (user, 2026-11-12). Unverified: `Write_Noise` determinism.
8. **C++ skills**: `ue-cpp-foundations`, `ue-cpp-module-build` from `quodsoler/unreal-engine-skills` @ `f3742d7b688690810df369802b90430324e380b9` (MIT); provenance in `.claude/skills/ue-cpp-SOURCES.md`. `ue-cpp-module-build` suggests `BuildSettingsVersion.V7`/`Unreal5_8`; check against `Target.cs` before following. Upstream `references/` not imported.

## Review (2026-11-12, independent reviewer, files only, no editor)

| # | Result | Evidence |
|---|--------|----------|
| 1 Toolsets | file part passes; editor part `unverified` | `PGenAusLandscape.uproject` lines 77-88: `EditorToolset`, `LiveCodingToolset`, `AutomationTestToolset` are enabled, and `PCGPrimitives` (line 62) is still enabled. I did not restart the editor or run `list_toolsets`, because another reviewer owns the editor this wave. |
| 2 Compile over MCP | `unverified` | Needs the live editor. The Build notes record the `UFUNCTION` restart note (item 2). |
| 3 Epic plugin | mostly passes; one part `unverified` | `.claude/local-marketplace/.claude-plugin/marketplace.json` pins sha `0e27bde…`. `.claude/settings.json` enables `unreal-engine-skills-for-claude-code@pgen-local` at project scope. The plugin cache holds v3.1.2 with a SessionStart hook (`bash …/hooks/unreal-context.sh`). I ran that hook by hand under Git Bash. It returned valid `hookSpecificOutput` JSON with no error. The `unreal-engine-skills-for-claude-code:unreal-mcp` skill is listed in this reviewer session. Not verified: that the hook fires on a real session start, and that the code was read before install (that rests on the Build notes alone). |
| 4 Asset guard | passes | `node .claude/hooks/asset-guard.test.cjs` printed "asset-guard tests passed" (exit 0). I piped payloads to the hook directly. Write to `Content/test.uasset` was denied with the MCP message. Edit of `Source/.../PGenAusLandscape.cpp` gave no output, so it was allowed. Bash `echo x > Content/test.uasset` was denied. Bad JSON (`not json{`) gave no output and exit 0, so it fails open. Live evidence too: the hook denied one of this reviewer's own Bash commands that contained that redirect. Known gaps, already recorded: the PowerShell tool is not covered, and the Bash check is a heuristic. |
| 5 Snapshot | unit test passes; MCP part `unverified` | `node .claude/hooks/asset-snapshot.test.cjs` printed "asset-snapshot tests passed" (exit 0). The header in `asset-snapshot.cjs` (lines 9-14) records how reads are told apart from writes, and says `AIAccessMode` is not trusted. I did not make a real MCP write or restore a snapshot from one. |
| 6 Git LFS | passes | `git lfs track` lists 20 patterns, including `.uasset`, `.umap`, `.ubulk` and `.uexp`. `.gitattributes` is committed (aeed93a). `git check-attr filter Content/test.uasset` returns `lfs`. `git lfs ls-files` lists the committed `Content/*.umap` and `Content/*.uasset` files. `git show HEAD:Content/Sample.umap` is an LFS pointer (`version https://git-lfs.github.com/spec/v1`). `.gitignore` has `.claude/settings.local.json` and `Backup/`. |
| 7 Project skill | content passes; session-use part `unverified` | `.claude/skills/pgen-unreal/SKILL.md` covers the Primitives to prefer (lines 38-58), the pivot and axis conventions (lines 70-78), the one-actor rule (lines 31-36) and a pointer to `GLOSSARY.md` (line 9). It is 84 lines, under the limit of about 100. The Build notes say "~75", which is a small drift. It is listed in this session's skills. Not verified: that it is loaded for a real PCG task. Possible tension: it names Primitive assets and the MCP tools `describe_toolset` and `save_assets`, while the card asks for "no embedded property/function names". The card also asks for the Primitives, so I am not counting this as a failure; the author decides. |
| 8 C++ skills | passes | `.claude/skills/ue-cpp-SOURCES.md` records the source repo, commit `f3742d7…` and MIT licence for both skills, plus what was rejected and why. Both SKILL.md files carry a "Verify against UE 5.8" note (line 11) and a "Deprecated — do not use" table that cites the 5.x versions. I did not re-read either skill in full against the upstream copy. |
| 9 Documented | gap | The Build notes cover each item, the shas and the unverified points. Gaps: (a) `.claude/settings.json` points `pgen-local` at the absolute path `D:\Unreal\Projects\PGenAusLandscape\.claude\local-marketplace`, so a checkout at any other path will not resolve it, and the notes don't say so. (b) `git ls-files .claude` shows only `pgen-unreal/SKILL.md` and `scripts/render-svg.ps1` are tracked; the hooks, `settings.json`, marketplace and ue-cpp skills are untracked, so a fresh checkout has none of them yet. That is a commit step for the orchestrator, but until it is done the requirement cannot pass. |

**Verdict:** no requirement fails. Items 1, 2, 5 and 7 are partly `unverified` because they need the live editor or a fresh session, and item 9 has the two gaps above. Status stays `ready-to-test`.

## Author sign-off (2026-11-12)

Closed by the author with the M01 milestone, ruling over the independent Review above. Status set to `verified` by author decision, not because every requirement passed. Items the Review marked failed or unverified are accepted as open and are recorded in that Review; those that need work are on the backlog or deferred to M02.
Live-editor and fresh-session checks, absolute marketplace path and uncommitted .claude files remain open.
