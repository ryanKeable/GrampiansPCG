---
id: "backlog-editor-terminal-dock-2026-12-14"
status: "ready-to-test"
priority: "low"
assignee: null
epic: null
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-13T23:57:02.032Z"
completedAt: null
labels: ["backlog", "tooling"]
judge: "author"
review: "agent-a831b41e43e442ef6"
order: "a0"
---
# Editor terminal dock: more utilities in the docked panel

The author, 2026-12-14: "I want the docked version, but ultimately, I want more utilities using this dock." Utilities named so far: "open linked files in explorer"; a new line with Shift or Ctrl + Enter ("I cant even create a new line in this terminal").

## What the dock is now (read from the installed engine, 2026-12-14)
- Epic's experimental **Terminal** plugin (`Engine/Plugins/Experimental/Terminal`, UE 5.8), enabled in `PGenAusLandscape.uproject`. Window > Tools > Terminal opens a new docked tab each time.
- Settings in `Config/DefaultEditorPerProjectUserSettings.ini` under `[/Script/Terminal.TerminalSettings]`: one shell, one font, one colour scheme, and one `StartupCommands` list that every tab runs (today: `set TERM`, `cd` to the project, `claude`). So every new tab starts another Claude; there are no per-tab profiles.
- Has: copy and paste (Ctrl+C with a selection, Ctrl+V), mouse selection, scrollback, a scrollbar.
- Enter always sends the same byte (carriage return) whatever modifier is held (`TerminalKeyTranslator.cpp:268`), so Shift+Enter and Ctrl+Enter can't make a new line in Claude. Workarounds today: `\` then Enter; Ctrl+J (`unverified` in this panel). The author tried the workaround, 2026-12-14: "works nicely". Fix in a subclass: send ESC + carriage return for Shift+Enter, the sequence Claude Code's `/terminal-setup` binds in other terminals (`unverified` for this panel).
- Doesn't have: clickable links (no OSC 8 hyperlinks, no click on a file path), right-click menu, split panes, tab profiles.
- Can be extended without touching the engine: `STerminal` is exported (`TERMINAL_API`) with virtual mouse and key handlers and `ExecuteCommand`, so a project editor module could register its own dock tab around a subclass. That a subclass can read the text under the mouse is `unverified` (the screen buffer may be private).

## Five parts (confirmed by the author, 2026-12-14: "go")
- **Goal:** the docked panel gains the utilities the author names: first, opening a file the terminal prints; second, Shift+Enter for a new line.
- **Done:** in the editor, Ctrl+click a file path that Claude printed and it opens (source files in VS Code at the line, others in Explorer with the file selected); Shift+Enter starts a new line in Claude without sending; Epic's plain Terminal tab still works.
- **Don't touch:** the engine's plugin source (`C:\Program Files\UE_5.8`); the terrain generator; the MCP server settings.
- **Proof:** the author Ctrl+clicks four printed paths (a file with `:line`, a folder, a path with spaces, a project-relative path), presses Shift+Enter once, and signs.
- **Where seen:** Windows Terminal and VS Code's terminal (Ctrl+click opens a path).

Open: the full list of utilities; which milestone holds it (none of M04 to M11 fits, so it may stay a side card).

## Log
- 2026-12-14: go-ahead approved (`.claude/go-ahead/2026-12-14-editor-terminal-dock.md`). Branch `editor-terminal-dock`. Read in the engine: the screen buffer, cell size and scroll offset are private in `STerminal` (the card's `unverified`); read through explicit template instantiation, no engine change. `ExecuteCommand("\x1b")` writes ESC + CR, so Shift+Enter needs no private access. The editor's VS Code source accessor isn't set, so files open through `code -g` on PATH.
- 2026-12-14: try 1 written: module `Source/PGenAusLandscapeEditor` (tab Window > Tools > Terminal (PGen), `SPGenTerminal`, path picker `PGenTerminalLinks`, test `PGen.Terminal.Links`, 13 lines). Not yet built: needs the editor closed once.

Ideas (not built): underline a path on Ctrl+hover; hand cursor over a path; a path wrapped over two rows; right-click menu; split panes; tab profiles.
- 2026-12-14: built (UBT, no warnings); editor reopened; `PGen.Terminal.Links` passed in the editor. The card's `judge: "author"` line was dropped by an outside edit that set `status: ready-to-test`; restored.
- 2026-12-14: review 1 sent back: the VS Code extension list was longer than agreed (`.hpp .inl .cmd .sh .yaml .log .csv`). Trimmed to the agreed 15; Live Coding success; `PGen.Terminal.Links` passed again.
- 2026-12-14: review 2: no fault found. Open points the reviewer named for the author: if `code` is missing from the editor's PATH the click does nothing (no Explorer fallback); Shift+Enter does not scroll to the bottom as typing does. Handed to the author for the hands-on check.
- 2026-12-14: note for the author: branch `editor-terminal-dock` was made in the shared working tree, so the M04 session's uncommitted changes will commit onto it.
