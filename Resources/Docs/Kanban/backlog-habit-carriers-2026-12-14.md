---
id: "backlog-habit-carriers-2026-12-14"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-14T00:00:00.000Z"
completedAt: null
labels: ["backlog", "tooling"]
judge: "check"
review: "agent-aceab3855b70f849c"
order: "a1"
---
# Habit carriers from the M04 review

The author, 2026-12-14: "how do we modify the habits for future sessions?" then "A" (one go-ahead page for all four). From the review of the M04 import (habits: two sessions in one editor; "call returned" read as "engine finished"; a proven route's label outliving its test conditions; try limits per idea, not per goal; a recipe step skipped silently). Already built in the review session: `.claude/hooks/research-first.cjs`, `.claude/hooks/level-save-first.cjs`.

## Plan detail
**Method.** The usual way to stop a repeated agent mistake is to make it impossible or checked by a machine; prose is last (rule-carrier order). Each carrier below checks one fact.

1. **Editor lock** (`.claude/hooks/editor-lock.cjs`, project hook on `mcp__unreal__call_tool`). Each call writes `{session_id, time}` to `Saved/claude-editor-lock.json` (ignored by git). A call from another session is refused while the lock is under 30 minutes old; the message names the holder, its age, and the fix (ask the author; delete the file to take over). Simplest without the file: the CLAUDE.md line "one agent at a time", which already exists and was broken on 2026-12-14.
2. **Wait until built** (`Tools/unreal/wait_idle.py`, run from the shell, stdlib only). Polls the editor log for `MegaMeshBuild` lines and the editor's CPU; returns when there's been no build line for 20 s and CPU is under one core, or fails at a timeout. Sessions run it after `load_level` and before PIE or read-backs. Simplest without it: a prose rule "wait for the build"; it fails because the MCP calls return at once and nothing shows when the build ends.
3. **Go-ahead page check** (extends `~/.claude/hooks/go-ahead-length.cjs` and its test; no new file). Two more facts on a page as it would be saved: a line saying a route is "proven" or "verified" must also say "tested at"; the page must have a "Tries:" line giving a number for the whole goal ("goal"). Edits to old pages pass if they don't remove what was there. The go-ahead skill's page list gains the Tries line.
4. **One prose line**, global CLAUDE.md "Working method": "Before skipping a step of a proven recipe, say which step and why." No hook can see a skipped step. Applied by the author with `rule-apply`.

**Hypothesis.** Each carrier fires on its 2026-12-14 case and stays quiet otherwise. Shown wrong if: a replay of the 39a4fe12 transcript's PIE start isn't held by `wait_idle.py`'s rule; the M04 go-ahead page ("proven route" with no "tested at") passes; a second session's call gets through the lock.

**Tries.** Two for the whole card. Checks: unit tests per hook (good and bad cases); the full global hook suite (`~/.claude/hooks/tests/run-all.cjs`); `wait_idle.py` run against a saved log with a known build sequence.

**level:** Engineer. Works in the tree; doesn't commit (the author chose to leave this work uncommitted).

**Reviews.** claim-review at the claimed pass (a fresh reviewer tries to disprove it).

**Code builds only:**
- One builder (this session): `.claude/hooks/editor-lock.cjs` + test, `.claude/settings.json`, `Tools/unreal/wait_idle.py`, `~/.claude/hooks/go-ahead-length.cjs` + its test, `~/.claude/skills/go-ahead/SKILL.md` (Tries line), the `pgen-unreal` skill (one line: run `wait_idle.py` after load).
- Ponytail: on, switch off?

**Project lines (`.claude/go-ahead.md`).**
- Reading checked: no DEM read.
- Judge on the card: `judge: check`.
- Criteria linked: no map JSON; every criterion is "no check".
- Seeds: not used.
- Method objective: not a form; tooling.
- Page hash: `tools/ticket.py` doesn't exist, so there is no hash.

**Weak points.** The lock is per session: subagents of one session share it. `wait_idle.py` trusts log lines and CPU, not the engine's own state; a build that logs nothing would slip.

## Log
- 2026-12-14: card and go-ahead page written, waiting for the author's yes.
- 2026-12-14: the author approved the page ("ok build it"). Try 1 built:
  - Editor lock: `.claude/hooks/editor-lock.cjs`, registered in `.claude/settings.json`; `editor-lock.test.cjs` 8/8 (holder continues, other session refused with holder and fix named, refused call doesn't take the lock, 31-min-old lock taken over, deleted lock frees, other tools ignored, bad input fails open).
  - Wait helper: `Tools/unreal/wait_idle.py` (log + CPU); `test_wait_idle.py` 4/4 with pytest (3 s after load not idle; silent long build at 6 cores not idle; between build batches not idle until 20 s quiet; quiet and low CPU idle). Run with no editor: exits 1 "No UnrealEditor process." Not run on a live build. ruff and mypy are not installed in `Tools/.venv`: not run. The plan's "run against a saved log" became unit cases built from the saved log's batch timing (the parser that read real log stamps was only used by the test, so it was removed).
  - Go-ahead page check: `~/.claude/hooks/go-ahead-length.cjs` gains two facts (a "proven" line needs "tested at"; a line starting "Tries" with a number and "goal"). The card said "proven or verified": built for "proven" only, since "verified" appears on pages for other things (e.g. "verified by the author"). Test 35/35; full suite 630/630. The real M04 page and the length card's page are now refused (no goal try limit; M04 also "proven" with no "tested at"); that expected-value change is written in the test. Go-ahead skill page list gains the Tries item.
  - CLAUDE.md line: Edit refused by `rule-gate` and queued as rule #14; the author applies it with `! node "C:/Users/minion/.claude/bin/rule-apply.cjs" 14`.
  - `pgen-unreal` skill: three lines, run `wait_idle.py` before PIE or a read-back.
  - Claim-review launched (fresh `reviewer`, Sonnet). Brief from `brief.py review`, then cut by hand: the criteria section points to this card instead of quoting it; file paths outside the repo added.
- 2026-12-14: claim-review of try 1: **send-back** (fresh `reviewer`, Sonnet). Reasons: (1) the page had no goal Tries line, so the new hook would refuse a rewrite of it; (2) no saved-log replay for `wait_idle.py`, only `is_idle` with typed numbers; (3) code matched any `LogMegaMesh`, the card says `MegaMeshBuild`, and warnings/errors would reset the quiet timer; (4) suite not seen by the reviewer; (5) the length test reads live project pages; (6) asset-snapshot may run on a call the lock refuses. Author might rule the other way: broader match safer; approved page never rewritten; unit tests enough.
- 2026-12-14: try 2 (the last):
  1. Page: "Tries: 2 for the goal" added (the card's count); the page now passes the hook as a rewrite. It changed after the yes, so it is shown to the author again.
  2. `wait_idle.py`: the loop is now `watch(log, cpu, clock, sleep, ...)`, so a test replays a log file being appended to (real 2026-12-14 lines) with a fake CPU and clock: load then builds waits until 20 s after the last build line (40 s, not 5 s); warnings alone don't hold it; an endless build times out; lines already in the log before the watch are ignored. 7/7 pass. Broken on purpose, each shown failing: build pattern renamed (2 fail), pattern that matches nothing (2 fail), CPU dropped from the idle rule (1 fail), reading from the file start instead of the offset (2 fail).
  3. Pattern, with the reason: build lines are `MegaMeshBuild` (mesh built), `ConvertMeshToComplexCollision` (collision built) and `ADDED Placeholder` (PIE making placeholder sections); `LogMegaMeshEditor` warnings and errors ("Cannot get World", base modifier, pre-v8 data) are not builds and no longer count. Taken from every distinct `LogMegaMeshEditor` message kind in today's `Saved/Logs`.
  4. Suite: `~/.claude/hooks/tests/run-all.cjs` ALL 630/630; project hook tests asset-guard, asset-snapshot, editor-lock, level-save-first, research-first pass.
  5. Live pages in the length test: kept. That test existed before this card; the facts it checks are also covered by inline cases (proven without tested at, Tries with no goal), so a page edit can't hide them.
  6. asset-snapshot on a refused call: hooks in a group run in parallel, so it may copy assets for a call the lock refuses. Harmless (a backup copy); not changed.
  - Not run: `wait_idle.py` against a live editor build (no editor running); ruff and mypy (not installed in `Tools/.venv`).
  - New claim-review launched (another fresh `reviewer`).
- 2026-12-14: claim-review of try 2: **send-back** (second fresh `reviewer`, Sonnet). Reasons: (1) no replay of a real saved log: the test's lines are real but the timing and CPU are typed, and the comment "rotated away since" is false (e.g. `Saved/Logs/PGenAusLandscape-backup-2026.12.14-04.55.41.log` line ~2500 holds the 04:43:45 PIE start); (2) "every distinct message kind" is not checked by a test; (3) reviewer had no shell, so test and suite counts are the builder's word; (4) the lock renews on a call another hook refuses (minor, unnamed weak point). Author might rule the other way: typed replay is enough for tooling; the comment is cosmetic; renewal is harmless.
  - Both tries used: stopped, by the page. The author decides: accept as is, allow a third try (fixture slice of the 04.55.41 log replayed by its own timestamps, plus a test over all message kinds), or stop.
- 2026-12-14: the author: "B" (a third try). Try 3:
  - Fixtures cut from real saved logs (only the load, PIE and Mesh Terrain lines; the project path trimmed), in `Tools/unreal/fixtures/`: `log_playcheck_pie_3s.log` (session 39a4fe12: L_PlayCheck load 07:29:54.5, PIE asked for 2.9 s later, builds to 07:30:02.65; from `PGenAusLandscape-backup-2026.12.14-07.30.02.log` lines 2473-2569) and `log_patchcompare_load.log` (L_PatchCompare load 04:30:47.3, builds to 04:30:55.2; from `...-04.55.41.log` lines 2462-2486).
  - The replay appends each line when its own log time comes (timed from the load). The 39a4fe12 case: not idle at the 2.9 s PIE request; idle at 29 s (last build 8.13 s + 20 s quiet). The L_PatchCompare load: idle at 28 s. The logs hold no CPU record, so CPU is held low in these two and only the log decides; a separate case shows busy CPU with no log lines times out.
  - Every `LogMegaMeshEditor` line in all of today's `Saved/Logs` is either a build line or one of three not-build kinds (base modifier warning, pre-v8 warning, "Cannot get World"); a test fails on any other kind (skipped on a machine without `Saved/Logs`).
  - The false comment ("rotated away since") is replaced: the lines are copied because `Saved/` is ignored by git.
  - 9/9 pass. Broken on purpose, each shown failing: build pattern renamed (4 fail), pattern that matches nothing (4), reading from the file start (3), CPU dropped from the idle rule (2), "Cannot get World" dropped from the not-build kinds (1).
  - Weak point added (review 2, item 4): the lock renews on a call another hook refuses; harmless while the holder is the active session.
  - Third claim-review launched (another fresh `reviewer`).
- 2026-12-14: claim-review of try 3: **no fault found** (third fresh `reviewer`, Sonnet). Not checked by the reviewer (no shell): test and suite runs; the go-ahead SKILL.md text; whether subagents share their session's id. Author might rule the other way: the page says "Tries: 2 for the goal" though a third was allowed; only "proven" is enforced, not "verified"; "not proven" would be flagged; CPU in the replays is typed, only log timing is real.
  - Open for the author: apply the CLAUDE.md line with `! node "C:/Users/minion/.claude/bin/rule-apply.cjs" 14`; try the lock from a second session. Nothing committed (the author's B).
- 2026-12-14: the author applied rule #14; the line is in `~/.claude/CLAUDE.md` (read back).
