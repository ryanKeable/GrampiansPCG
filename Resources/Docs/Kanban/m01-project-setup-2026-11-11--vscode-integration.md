---
id: "m01-project-setup-2026-11-11--vscode-integration"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-12T01:46:01.832Z"
completedAt: null
labels: ["m01", "wayfinder:task"]
order: "a3"
---
# Integrate Unreal with VS Code

Make VS Code a working C++ editing and debugging environment for the project, so the author and agents can edit C++ without opening Visual Studio. Building stays in the Unreal editor (compile / Live Coding); Visual Studio is only needed as the installed compiler toolchain. Claude-side tooling is out of scope (covered by the Unreal MCP card).

## Test & pass requirements

1. **Workspace opens.** Check: open `PGenAusLandscape.code-workspace` in VS Code. Expected: opens with no error prompts and the project's source folders are listed.
2. **IntelliSense works.** Check: open a project C++ file under `Source/`, then Go to Definition on an Unreal type (e.g. `AActor`) and hover a symbol. Expected: it resolves into engine headers, with no red squiggles on valid code. Uses the extension the generated `c_cpp_properties.json` / workspace expects, with no extras added.
3. **Editor compile still works.** Check: edit a trivial C++ line in VS Code, then compile from the Unreal editor (or Live Coding). Expected: compile succeeds and the change is picked up. No VS Code build task is required.
4. **Debugger attaches.** Check: with the editor running, attach the VS Code debugger to the UnrealEditor process and set a breakpoint in a project C++ class that gets executed. Expected: the breakpoint is hit and locals are visible.
5. **Repo hygiene.** Check: `git status` after the setup. Expected: useful `.vscode` config is committed; generated files (`compileCommands_*`, `.sln`/`.slnx`, `Intermediate`, `Binaries`) are gitignored, not committed.
6. **Setup note exists.** Check: a short note in `Resources/Docs` listing required extensions, how to open the workspace, and how to attach the debugger. Expected: someone fresh can follow it and reproduce checks 1 to 4.
## Build notes
Setup was already committed in d089337 (workspace, `.vscode/c_cpp_properties.json`, "Attach to UnrealEditor" launch config, gitignore for `compileCommands_*`/`.sln`/`.slnx`, `Resources/Docs/VSCODE-SETUP.md`). No new files this pass.
- Verified (files/git only): `cl.exe` and `Unreal.natvis` paths exist; `compileCommands_PGenAusLandscape.json` + `.rsp` exist; they and `.sln`/`.slnx` are gitignored and untracked; `.vscode` and the workspace file have no uncommitted changes; `git ls-files` shows only `c_cpp_properties.json` and `settings.json` under `.vscode`.
- Unverified (need VS Code GUI / running editor): checks 1 (workspace opens), 2 (Go to Definition on `AActor`), 3 (editor compile after an edit), 4 (debugger attach and breakpoint hit).

## Review
Independent review, 2026-11-12, files and git only (no VS Code GUI, no editor, no MCP). Read: project CLAUDE.md, ProjectBrief.md, Scope.md, Plan.md, VSCODE-SETUP.md in full; workspace file partial (lines 1-80, 475-515).

| # | Result | Evidence |
|---|--------|----------|
| 1 Workspace opens | `unverified` (needs VS Code GUI) | Static only: `PGenAusLandscape.code-workspace` lines 2-11 list folders `.` and `C:\Program Files\UE_5.8`. Opening it with no error prompts was not run. |
| 2 IntelliSense | `unverified` (needs VS Code GUI) | Static only: `.vscode/c_cpp_properties.json` points at `.vscode/compileCommands_PGenAusLandscape.json`; that file has one entry for `Source/PGenAusLandscape/PGenAusLandscape.cpp` with a 31 KB `.rsp`; `cl.exe` 14.44.35207 path exists (`ls`). Workspace recommends only `ms-vscode.cpptools`. Go to Definition on `AActor` and red-squiggle check not run. |
| 3 Editor compile | `unverified` (needs running editor) | Not run. Note: `Source/PGenAusLandscape/PGenAusLandscape.cpp` has an uncommitted 1-line change (`git diff --stat`) this review did not make; owner unknown. |
| 4 Debugger attaches | `unverified` (needs debugger attach) | Static only: workspace line 479-483 "Attach to UnrealEditor", `cppvsdbg`, `pickProcess`, `Unreal.natvis` path exists (`ls`). Breakpoint hit not run. |
| 5 Repo hygiene | pass | `git ls-files .vscode` -> only `c_cpp_properties.json`, `settings.json`; workspace file tracked. `git ls-files \| grep -iE 'compileCommands\|\.slnx?$\|^Intermediate/\|^Binaries/'` -> empty. `git check-ignore -v`: `.gitignore:84 .vscode/compileCommands_*`, `:37 *.sln`, `:85 *.slnx`, `:71 Intermediate/*`, `:50 Binaries/*`. `git status --short .vscode PGenAusLandscape.code-workspace .gitignore` -> clean. |
| 6 Setup note | content pass; reproducibility `unverified` | `Resources/Docs/VSCODE-SETUP.md`: extensions (lines 5-7), open workspace (9-11), attach debugger (20-23). "Someone fresh can reproduce 1-4" can't be shown until 1-4 are run. |

Gap: the workspace also carries generated build tasks and launch configs (e.g. "Win64 Debug Build"). The card says none is required, not that none may exist, so this is not a failure.

**Verdict:** not verified. 5 passes; 1-4 and the reproducibility half of 6 need the author (VS Code GUI, running editor, debugger). Status stays `ready-to-test`.

## Author sign-off (2026-11-12)

Closed by the author with the M01 milestone, ruling over the independent Review above. Status set to `verified` by author decision, not because every requirement passed. Items the Review marked failed or unverified are accepted as open and are recorded in that Review; those that need work are on the backlog or deferred to M02.
Requirements 1 to 4 (VS Code GUI, editor, debugger attach) were not run by the reviewer; the author accepts them.
