---
id: "backlog-taste-screen-gate-2026-12-11"
status: "backlog"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "author"
order: "c4"
---
# Taste screen gate: a visible card reaches the author only after a real review with the taste record

The author, 2026-12-11 (during clean-harness ticket 22): "I want the agent to be able to check against my taste before presenting to catch anything obvious", then "Rules are also often not read so how do we make sure the skill is used?", then "Do it before 22".

## Five parts (proposed, for the author to confirm or edit)

- **Goal:** a `judge: author` card can't move to `ready-to-test` unless a fresh `reviewer` really ran on it with `Resources/Docs/taste.md` in its brief.
- **Done:** `verified-gate` denies that move when the card's `review:` line doesn't name a review record that the harness wrote (not the session), with the taste record in the brief and "no fault found" as the verdict.
- **Don't touch:** `taste.md`, other hooks, the `ticket.py` card's scope, ticket 22's files.
- **Proof:** hook tests that fail on today's hook, then a live demo the author sees: a fake `review: done` is denied; a real `claim-review` run is allowed.
- **Where seen:** CI's required status check (a merge is blocked until a check the author can't fake has passed). Ticket 21 row 17 (the look screen), and the leak found 2026-12-11: today `verified-gate` checks only that a `review:` line exists.

## Try 1 (2026-12-11): stopped on the author's call

Go-ahead: `.claude/go-ahead/2026-12-11-taste-screen-gate.md` (author: "Yes").
- **Probe result:** subagents run in the background, so a PostToolUse(Agent) hook fires at launch. It gets the brief (`tool_input.prompt`, `subagent_type`) but no verdict (`tool_response.status: "async_launched"`). The planned record hook can't work.
- **What would work instead (not built):** Claude Code writes each subagent's transcript itself, at `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl` with `.meta.json` (`agentType`, `finished`). The brief and the final verdict (the `SubagentHandback` call) are both in it. `verified-gate` could look up a finished `reviewer` run whose brief names the card and holds the taste section.
- **Author:** "Stop the gate here". The probe hook and its global registration are removed. Today's check stays: a `review:` or `skipped:` line must exist.

## Known limit

Shell writes to a card or to the record folder aren't checked (the Edit/Write-only rule, 2026-12-10; ticket 18's result-check card).
