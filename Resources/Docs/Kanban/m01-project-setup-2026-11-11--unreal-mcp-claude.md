---
id: "m01-project-setup-2026-11-11--unreal-mcp-claude"
status: "verified"
priority: "medium"
assignee: "ryanKeable"
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-11T06:00:00.000Z"
completedAt: null
labels: ["m01", "wayfinder:task"]
order: "a2"
---
# Integrate Unreal MCP with Claude

## Test & pass requirements

Server: Epic's built-in UE 5.8 `ModelContextProtocol` plugin (HTTP, default `http://127.0.0.1:8000/mcp`).

1. **Connects.** With the project's editor open, run `claude mcp list` from the repo root. Expected: `unreal` shows as connected and Claude can list its tools.
2. **Write action.** Via MCP, Claude spawns or edits an actor in the open level. Expected: the change is visible in the editor and undoable (Ctrl+Z).
3. **Reproducible.** Project-scoped `.mcp.json` is committed, plus setup notes (plugin names, port, "editor must be open") in `## Build notes`. Expected: a fresh checkout needs no extra steps beyond opening the editor.

## Build notes

- `.mcp.json` written at repo root. `ModelContextProtocol` and `MCPClientToolset` were already enabled in the `.uproject`.
- The plugin's `bAutoStartServer` defaults to **false**, so the server never listened (editor was open, port 8000 closed). Fixed by committing `Config/DefaultEditorPerProjectUserSettings.ini` with `bAutoStartServer=True`, `ServerPortNumber=8000`. Takes effect on editor start.
- Setup: plugins `ModelContextProtocol` + `MCPClientToolset` (in `.uproject`); port 8000; the editor must be open for `unreal` to connect.
- Req 1 verified: `claude mcp list` shows `unreal: http://127.0.0.1:8000/mcp - Connected`. Toolsets: `ToolsetRegistry.AgentSkillToolset`, `PCGToolset.PCGToolset`, `PCGToolset.PCGSpatialToolset`. There is no generic actor-spawn tool; the write path is PCG (`CreateGraph`, `SpawnGraphInstance`). The first call after connect can fail with ECONNRESET; retry.
- Req 2 write done: created `/Game/PCG/PCG_MCPSmokeTest` and spawned PCGVolume `MCPSmokeTestVolume` in the untitled level. Still needs a human check that the volume is visible and Ctrl+Z removes it. Delete the smoke-test graph afterwards.
- `Config/DefaultEditorPerProjectUserSettings.ini` also has a `[Terminal]` startup-command block (unrelated to MCP), and the `.uproject` has the `Terminal` plugin enabled.

## Review

Independent review, 2026-11-12. Editor used read-only (list_toolsets, describe_toolset, SceneTools `find_actors` / `get_current_level`). No asset writes.

1. **Connects: pass.**
   - `claude mcp list` from the repo root printed `unreal: http://127.0.0.1:8000/mcp (HTTP) - ✔ Connected`.
   - `list_toolsets` returned 25 toolsets, including `editor_toolset.toolsets.scene.SceneTools`, `actor.ActorTools`, `PCGToolset.PCGToolset` and `LiveCodingToolset.LiveCodingToolset`.
   - Drift: Build notes say there are only 3 toolsets and "no generic actor-spawn tool". That is now out of date. SceneTools has `add_to_scene_from_class`, `add_to_scene_from_asset` and `remove_from_scene`.
2. **Write action: `unverified`.**
   - The write was reported in Build notes. I could not confirm that it is visible in the editor or that Ctrl+Z undoes it. That needs a human, and this review was read-only.
   - `find_actors(name="MCPSmokeTest")` returned `[]`. The current level is `/Game/Samples/PCGSmokeTest/L_Smoke`, not the untitled level used in the build, so the volume is not there to inspect.
   - `Content/PCG/PCG_MCPSmokeTest.uasset` still exists. Build notes say to delete it.
   - To close: with the editor open, spawn an actor through SceneTools `add_to_scene_from_class`, check it shows in the Outliner, press Ctrl+Z, and confirm it is gone.
3. **Reproducible: pass on the files; the fresh checkout is `unverified`.**
   - `git ls-files` lists both `.mcp.json` and `Config/DefaultEditorPerProjectUserSettings.ini`.
   - `.mcp.json` defines `unreal` as `type: http`, `url: http://127.0.0.1:8000/mcp`.
   - The ini has `bAutoStartServer=True` and `ServerPortNumber=8000`.
   - The `.uproject` enables `MCPClientToolset` (line 22) and `ModelContextProtocol` (line 26).
   - Build notes give the plugin names, the port and "editor must be open".
   - Not tested: a fresh clone. Claude Code may also ask once to approve a project-scoped `.mcp.json` server (`unverified`).
   - The committed `[Terminal]` block holds an absolute path, `D:/Unreal/Projects/PGenAusLandscape`, which only works on this machine.

**Verdict:** not verified. Requirement 2 needs the author's visible/undo check. Status stays `ready-to-test`.

## Author sign-off (2026-11-12)

Closed by the author with the M01 milestone, ruling over the independent Review above. Status set to `verified` by author decision, not because every requirement passed. Items the Review marked failed or unverified are accepted as open and are recorded in that Review; those that need work are on the backlog or deferred to M02.
Undo check (requirement 2), stale Build notes, the leftover PCG_MCPSmokeTest asset and the absolute [Terminal] path remain open.
