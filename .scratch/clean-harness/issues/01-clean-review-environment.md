# Clean review environment

Type: task
Status: closed
Blocked by: none

## Question

Set up a session that is outside the harness, and record what still loads.

1. Turn Ponytail off for this effort (author, 2026-12-08: "remove ponytail for now"; it biases planning toward "not needed").
2. Try, in this order: (a) `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; claude`, started in a folder outside any repo, after one `/login`; (b) `claude --bare` (needs an API key); (c) a normal session with every rule framed as "a claim under test" and the remaining bias written on each verdict.
3. Check that no parent folder of the working folder holds a CLAUDE.md. Copy in only the files under review, as material, not instructions.
4. Record what loaded: `/memory`, `/hooks`, output style, plugins, skills listing.
5. The clean session's first job: critique this map's ticket questions (02-10) for status-quo bias. They were charted from inside the harness. Record its edits under ## Answer.

HITL: the author runs `/login` and starts the session.

## Progress (2026-12-08, setup session)

Done (AFK):
- Step 1: Ponytail off for this project only: `"enabledPlugins": {"ponytail@ponytail": false}` in `.claude/settings.local.json` (gitignored). The global setting is unchanged. New sessions here start without it; the setup session itself still had it loaded.
- Step 3: `C:\clean-review\` built. No CLAUDE.md in `C:\`, no managed settings (`C:\Program Files\ClaudeCode`, `C:\ProgramData\ClaudeCode` absent), not a git repo. Material copied to `material/` (map, harness global and project, practice-review verdict, research, retros, process reviews; 1.7 MB). Every CLAUDE.md copy is renamed (`global-CLAUDE.md`, `project-CLAUDE.md`) so none auto-loads; a `find` for CLAUDE.md, AGENTS.md, CLAUDE.local.md and `.claude/` came back empty. The reference DEM is not copied (binary); its path is in the repo.
- Step 5 brief: `C:\clean-review\START.md` (job 1: record what loaded; job 2: critique tickets 02-10). Answers go to `C:\clean-review\out\`.
- `C:\claude-clean\` created, empty, as the config dir.

Waiting on the author (HITL):
1. New PowerShell window: `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review; claude`
2. `/login` once.
3. Prompt: `Read START.md and do both jobs.`
4. If (a) fails, fall back to (b) `claude --bare` (API key) or (c) per the Question.

Unverified: that Claude Code 2.1.337 honours `CLAUDE_CONFIG_DIR` for every file (job 1 checks this).

Closing: a session in the repo copies `out/01-loaded.md` and `out/01-ticket-critique.md` under ## Answer, applies the accepted ticket edits, and closes this ticket.

## Answer (2026-12-08)

Option (a) worked: `CLAUDE_CONFIG_DIR=C:\claude-clean`, run from `C:\clean-review`.
- Job 1, `assets/01-loaded.md`: none of the global or project harness loaded. What still came in: one leak (VS Code passed in a selected line from `~/.claude/plans/enforce-not-prose-2026-12-08.md`, so start from a plain terminal), the account's claude.ai connectors (turned off in the harness, so the clean session had more tools), the account email, and Claude Code's built-in system prompt. Not yet confirmed: the author's `/memory`, `/hooks`, `/plugin` and `/mcp` output.
- Job 2, `assets/01-ticket-critique.md`: status-quo bias in tickets 02-10 and the map.

Author rulings on the critique (2026-12-08):
- Applied: every ticket runs in the clean environment, from a plain terminal (map Notes; the clean paragraph is added to 03, 04, 06, 08 and 10).
- Applied: "who judges" promoted to ticket 13 (Who judges and when), which blocks 02, 04 and 07. Harness cost and the usage budget are now in 05; both fog entries are removed.
- Not applied: merge 08 into 05 (08 got the "if kept separate" wording instead); make 07 and 09 conditional (07 got its comparison wording without the conditional close; 09 is unchanged, so `terrain-measures` stays on its list).
- Applied after a plain-English explanation: every per-ticket wording edit, the Notes edits and the Destination rewording. Each ticket's long clean-environment brief is now one pointer to the map Notes, which add the structural check (a Delete column, plus an audit by a different session).
- The clean-vs-harness test became ticket 14 (Clean vs harness test), on a form that already passed rather than form 6, so the engine can't confuse the result (the author's concern). It blocks 05 and 10.
- Talk-order note: the critique's missing ticket 4 (code and API design) wasn't added; the Notes now call the talk's order a claim under test until the talk is read.

Job 1 confirmed from the clean session's own files (2026-12-08): `history.jsonl` shows the author ran `/memory`, `/hooks`, `/mcp` and `/plugins`. Only `/memory` saved output ("Opened C:/claude-clean/CLAUDE.md"), and it created an empty `C:\claude-clean\CLAUDE.md`, now deleted so later clean sessions can't pick up rules typed into it. The other three open dialogs that aren't saved, so they're confirmed indirectly: `C:\claude-clean\settings.json` is `{"theme":"auto"}` (no hooks), `plugins\` holds only marketplace caches (none installed), and `.claude.json` has no MCP servers at top level or for `C:/clean-review`. Memory is stored per working folder (`projects\C--clean-review\memory\`, empty), so tickets 11 and 12 can share `C:\claude-clean` without sharing memory.
