# Project CLAUDE.md and memory pruning

Type: build
Status: closed 2026-12-11 (author: "Yes" to landing it, then "Run 4 and 6" from the phone, where `!` doesn't run; rule #4 rejected, #6 applied)
judge: author (accepts each queued entry with `! rule-apply <n>`)
Blocked by: nothing (20 closed 2026-12-11, author "Signed off"; 21 closed 2026-12-11, commit c8099a9)

## Question

Land 08's decided project rule set: the 35-line project `CLAUDE.md` (from 51) and the memory cut (18 notes to 1), with every pointer true after 20's survey.

Why its own ticket: 08's install listed "PGen project CLAUDE.md rewrite" and "memory pruning" as out of scope, "go on the board as cards" (`assets/08-install-goahead.md`), but no card was written. Ticket 20's "Don't touch" line said both were queued; the rule queue held neither (checked 2026-12-11). Briefly merged into 20, then split out (author, 2026-12-11): it's install work, 20 is a survey and already over one session's budget.

## Steps

1. Start from 08's file, `C:\clean-review-08\out\08-project-CLAUDE.md` (35 lines), and `08-rules.md` for the memory cuts. The live file is still 51 lines.
2. Update every line that points to a doc 20 rewrites or archives (l.7-9 of the live file at least: the fresh-start brief and the approaches explainer). Use 20's Tier 1 table (`assets/20-doc-survey.md`).
3. If 21 has closed: add its accepted CLAUDE.md points (go-ahead `.claude/go-ahead/2026-12-11-context-rules-post.md`). If not, land without them; 21's points come later as their own queued entry.
4. Queue the file through `rule-carrier` (D15); rule-gate blocks a direct edit.
5. Memory: as 08 decided, keep `project_m03-failed-ideas` plus a one-line MEMORY.md; queue the same way (or list the deletions for the author if memory files aren't gated).

## Done

- The queued entries exist and the author has accepted them with `! rule-apply <n>`.
- The live project `CLAUDE.md` matches the queued file; MEMORY.md lists one note.

## Proof

- By script: every path the new `CLAUDE.md` names exists on disk and is not under `_archive/` (the doc lint from 19 may already cover this).
- The author reads the diff of the queued entry before accepting.

## Don't touch

- The global `~/.claude/CLAUDE.md` (installed by 08).
- `Retro/m03-lessons.md` and the failed-ideas note.
- Any doc's body: 20 owns those.

## Log

- 2026-12-11: **ticket written** (author: "yes", splitting it out of 20). Dropped after 08's install; found when the author asked why 08 hadn't replaced the project file.
- 2026-12-11: **the outside check doesn't back the cut.** `/doctor` called the live 51-line file "already lean", with nothing to cut, and offered only two optional moves of about 250 est. tokens (21, "/doctor result"). It checks for duplication, contradiction and what a session could derive, not for stale or M03-only lines, so it neither supports nor refutes 08. The case for the 51 → 35 cut rests on 08 and 20's survey alone. Say so when the author reads the diff (Proof).
- 2026-12-11: **landed** (go-ahead `.claude/go-ahead/2026-12-11-ticket-22.md`).
  - Started from queue entry 004. Its paths all existed, but `04-plan.md` was untracked: the author said to commit 04's files (`cd9b552`).
  - The judge line was amended on the author's call: it now names the taste screen ("I want the agent to be able to check against my taste before presenting to catch anything obvious") and drops the unbuilt claimed-pass sheet and milestone-close card. Queued as #6, which differs from 004 in that one line (script).
  - Path check by script: 19 paths, all on disk and in git; `_archive/` is named only as history.
  - Memory: 17 notes deleted (author: "Delete all 17 now"); MEMORY.md is one line. Backup in the session scratchpad (not durable).
  - Claim review 1 sent back: the MEMORY.md line didn't match the page. Fixed. Review 2: no fault found.
  - The author accepted: "Run 4 and 6". Claude ran `rule-apply` at the author's request, because `!` doesn't work on the phone. Live `CLAUDE.md` = #6 (34 lines, byte-compared).
  - Side branch: the author asked how to make sure the taste screen is used. A gate was planned (`backlog-taste-screen-gate-2026-12-11`); try 1's probe showed a PostToolUse hook can't see a background reviewer's verdict; the author stopped it ("Stop the gate here").
  - Step 3: 21 closed before this landed, but its only CLAUDE.md point is ledger P15 (21 called it P13), which is Proposed, not accepted. So nothing was added. P15 goes in later as its own queued entry, if the author accepts it.
