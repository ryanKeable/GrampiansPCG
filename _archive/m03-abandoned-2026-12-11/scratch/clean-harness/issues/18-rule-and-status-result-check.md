# Result check for rule files and card status (shell route)

Type: build
Status: moved to card `Resources/Docs/Kanban/backlog-shell-route-result-check-2026-12-11.md` when the map closed (2026-12-11); not started
Blocked by: nothing
Feeds: 08's `rule-gate` and `verified-gate` (they check Edit/Write tools only since 2026-12-10)

## Question

`rule-gate` and `verified-gate` stopped reading shell commands on 2026-12-10, after four review rounds each found new false blocks or new bypasses in the shell parsing (ticket 08 "Install", review 4). The author accepted the gap: a shell or script write to CLAUDE.md, AGENTS.md, `.claude/rules/**` or a card's `status:` now passes. The replay found 35 real `sed -i` status changes and 8 shell writes to rule files in past sessions, so the route is used.

Proposed method (Claude's idea, 2026-12-10, not from the research): check the result, not the command. Before each Bash/PowerShell call, note the rule files' hashes and the cards' `status:` lines; after it (PostToolUse), compare. If a rule file changed, restore it and queue the change for `rule-apply`; if a status moved to `verified` on a `judge: author` card, or to `ready-to-test` with no `review:`/`skipped:` line, restore the line and say why. A command that changed nothing can't be blocked, so the 15 false blocks of review 4 can't recur; scripts are caught too.

- Done: replay of the 14,382 past calls (`review4/calls.jsonl` method) shows 0 wrong restores; a fresh reviewer tries bypasses.
- Don't touch: the Edit/Write side of the two gates (passed review 4's replay with 0 wrong blocks).
- Open questions for the go-ahead: cost of hashing on every shell call (PGen has 53 cards); what "restore" does when the author edits a card in the same moment; Budget and House, which use CLAUDE.md as a working file and have no rule-gate.
