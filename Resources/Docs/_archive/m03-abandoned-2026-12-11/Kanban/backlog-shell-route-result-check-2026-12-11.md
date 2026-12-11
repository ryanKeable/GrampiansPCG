---
id: "backlog-shell-route-result-check-2026-12-11"
status: "backlog"
priority: "low"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "check"
order: "c3"
---
# Result check for rule files and card status (shell route)

Moved from clean-harness [ticket 18](../../../.scratch/clean-harness/issues/18-rule-and-status-result-check.md) when the map closed (2026-12-11); the ticket holds the history.

`rule-gate` and `verified-gate` check Edit/Write only. A shell or script write to CLAUDE.md, AGENTS.md, `.claude/rules/**` or a card's `status:` passes (accepted gap; past sessions show 35 `sed -i` status changes and 8 shell writes to rule files).

Proposed method (Claude's idea, not from research): check the result, not the command. Before each Bash/PowerShell call, note the rule files' hashes and the cards' `status:` lines; after it, compare. A changed rule file is restored and queued for `rule-apply`; a status moved to `verified` on a `judge: author` card, or to `ready-to-test` with no review line, is restored with the reason.
