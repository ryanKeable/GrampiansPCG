---
id: "backlog-editor-terminal-dock-2026-12-14"
status: "backlog"
priority: "low"
assignee: null
epic: null
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-14T00:00:00.000Z"
completedAt: null
labels: ["backlog", "tooling"]
judge: "author"
order: "c5"
---
# Editor terminal dock: more utilities in the docked panel

The author, 2026-12-14: "I want the docked version, but ultimately, I want more utilities using this dock." Utilities named so far: "open linked files in explorer"; a new line with Shift or Ctrl + Enter ("I cant even create a new line in this terminal").

## What the dock is now (read from the installed engine, 2026-12-14)
- Epic's experimental **Terminal** plugin (`Engine/Plugins/Experimental/Terminal`, UE 5.8), enabled in `PGenAusLandscape.uproject`. Window > Tools > Terminal opens a new docked tab each time.
- Settings in `Config/DefaultEditorPerProjectUserSettings.ini` under `[/Script/Terminal.TerminalSettings]`: one shell, one font, one colour scheme, and one `StartupCommands` list that every tab runs (today: `set TERM`, `cd` to the project, `claude`). So every new tab starts another Claude; there are no per-tab profiles.
- Has: copy and paste (Ctrl+C with a selection, Ctrl+V), mouse selection, scrollback, a scrollbar.
- Enter always sends the same byte (carriage return) whatever modifier is held (`TerminalKeyTranslator.cpp:268`), so Shift+Enter and Ctrl+Enter can't make a new line in Claude. Workarounds today: `\` then Enter; Ctrl+J (`unverified` in this panel). Fix in a subclass: send ESC + carriage return for Shift+Enter, the sequence Claude Code's `/terminal-setup` binds in other terminals (`unverified` for this panel).
- Doesn't have: clickable links (no OSC 8 hyperlinks, no click on a file path), right-click menu, split panes, tab profiles.
- Can be extended without touching the engine: `STerminal` is exported (`TERMINAL_API`) with virtual mouse and key handlers and `ExecuteCommand`, so a project editor module could register its own dock tab around a subclass. That a subclass can read the text under the mouse is `unverified` (the screen buffer may be private).

## Five parts (proposed, for the author to confirm or edit)
- **Goal:** the docked panel gains the utilities the author names, starting with opening a file the terminal prints in Explorer.
- **Done:** in the editor, Ctrl+click a file path that Claude printed and Explorer opens with that file selected; Epic's plain Terminal tab still works.
- **Don't touch:** the engine's plugin source (`C:\Program Files\UE_5.8`); the terrain generator; the MCP server settings.
- **Proof:** the author Ctrl+clicks three printed paths (a file, a folder, a path with spaces) and signs.
- **Where seen:** Windows Terminal and VS Code's terminal (Ctrl+click opens a path).

Open: the full list of utilities; which milestone holds it (none of M04 to M11 fits, so it may stay a side card).
