---
id: "backlog-ticket-py-board-check-2026-12-11"
status: "backlog"
priority: "medium"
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
# ticket.py: board check, claim check, try counter

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in [recommendations.md](../../../.scratch/clean-harness/assets/recommendations.md).

## Scope

- **S19 board check** (blocks a commit): the map JSON's schema; cards agree with it; decisions append-only; acceptance criteria unchanged since the go-ahead; `judge:` and `epic:` present. Add it to `.lint/lint.toml` as a check once it exists.
- **S20 claim check**: `ready-to-test` refused unless tests, same Seed same bytes and locality passed on the named commit; `verified` on `judge: check` needs a reviewer record from another agent.
- **S21 try counter**: the run script reads the tries allowed and refuses the next past the cap.
- `ticket.py goahead`: hash a go-ahead page; "yes" approves the hash (`.claude/go-ahead.md`).
