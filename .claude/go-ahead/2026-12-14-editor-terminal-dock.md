# Go-ahead: editor terminal dock, first two utilities
Card: `Resources/Docs/Kanban/backlog-editor-terminal-dock-2026-12-14.md` (five parts confirmed 2026-12-14).

1. **Your words:** "I want the docked version, but ultimately, I want more utilities using this dock." Named: "open linked files in explorer"; "I cant even create a new line in this terminal".

2. **Method:** the usual way (Windows Terminal, VS Code) is to read the text on the clicked line, pick out a path with a pattern, check it exists on disk, then open it on Ctrl+click; Shift+Enter sends a distinct key sequence the program inside binds. Route: a new editor-only module `PGenAusLandscapeEditor` adds a second tab, **Window > Tools > Terminal (PGen)**, built on Epic's terminal widget with two additions:
   - Ctrl+click: take the clicked line, cut out the path around the click (quotes, backticks, brackets and end punctuation stripped; `:line` read off the end; project-relative paths resolved from the project folder; a path with spaces found by growing the span until it names a real file). Source and text files (`.cpp .h .cs .py .md .ini .json .txt .ps1 .bat .yml .uproject .uplugin .usf .ush`) open in VS Code at the line; folders open in Explorer; other files open Explorer with the file selected. A click on no path behaves as today.
   - Shift+Enter: sends ESC + Enter (what Claude reads as "new line"). If that fails in this panel, it sends `\` + Enter, the workaround you said "works nicely".
   **Weak point:** the screen text, cell size and scroll position are private in Epic's widget. Reading them uses a standard C++ trick that needs no engine change, but an engine update that renames those fields breaks our build (a compile error, not a silent fault). The alternative, copying Epic's plugin into the project, means owning about 6,000 lines.

3. **Hypothesis:** a subclass can read the clicked line and send keys without touching the engine. Wrong if the trick won't compile or link, or ESC + Enter and `\` + Enter both fail to give a new line.

4. **Tries:** 2. Try 1: build, plus an automated test of the path picker on ten printed lines (your four proof cases, a URL, plain words, trailing punctuation). Try 2 only if try 1 fails your check, with one new check: the picked line and path written to the Output Log on each Ctrl+click.

5. **Who judges:** you (`judge: author` already on the card). Try this: open Window > Tools > Terminal (PGen); ask Claude to print a file with `:line`, a folder, a path with spaces and a project-relative path; Ctrl+click each and see it open in the right place; press Shift+Enter once and see a new line, not a send; open Epic's plain Terminal tab and see it unchanged.

6. **level:** Engineer, on a new branch `editor-terminal-dock` from here.

7. **Out of scope:** the engine's plugin source; Epic's Terminal tab and its settings; the terrain generator; the MCP server settings. Not built (listed on the card as ideas): underline on hover, hand cursor, a path wrapped over two lines, right-click menu, split panes, tab profiles.

8. **Looks open?** No: the tab looks like Epic's; only the name differs.

9. **Reviews:** claim-review before you see it (a fresh reviewer tries to disprove "it works"); clang-format on the new files (project rule).

10. **Code build:**
   - One builder, this session: `Source/PGenAusLandscapeEditor/**` (new), `PGenAusLandscape.uproject` (module entry), `Source/PGenAusLandscapeEditor.Target.cs` (one line).
   - Ponytail: on, switch off?
   - The main session commits by path.
   - **Needs you once:** a new module can't be added by Live Coding. The editor must close for one full build, then reopen. Every Claude running inside the editor's terminal tabs ends when it closes. You say when.

## Project
- Reading checked, Seeds, Method form: n/a (tooling card, no DEM, no terrain).
- Judge on the card: already `judge: author`.
- Criteria linked: no map JSON for tooling; each criterion has no check except the path-picker test.
- Page hash: `tools/ticket.py` doesn't exist yet (its card is in backlog), so the page is saved in `.claude/go-ahead/`.
