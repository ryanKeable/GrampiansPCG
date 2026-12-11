---
id: "backlog-taste-screen-gate-2026-12-11"
status: "done"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T09:30:00.000Z"
completedAt: "2026-12-11T09:30:00.000Z"
labels: ["backlog"]
judge: "author"
review: agent-a6ee32a6431c872e7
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

## Try 2 (2026-12-11): the gate reads the reviewer's own transcript

Reopened by the author. Go-ahead: `.claude/go-ahead/2026-12-11-taste-screen-gate-try2.md` (author: "Y").
- **Cause checked first:** 35 real reviewer runs in this project. Each has `agentType`, `finished`, the taste heading in what it read (when `--taste` was passed) and the verdict in its `SubagentHandback` call.
- **Built (in `~/.claude`, which is not a git repo; the before copies are in the session scratchpad):** `hooks/verified-gate.cjs` rules (d) and (e); `hooks/tests/verified-gate.test.cjs` (+19 refusals, +8 passes); `hooks/tests/fixtures/subagents/` (copies of 3 real runs: taste + pass, taste + send-back, no taste + pass); `skills/claim-review/SKILL.md` step 4 (one line).
- **Checks:** verified-gate 93/93 on the new gate; on the old gate the 38 new refusal checks fail (55/93). All hook tests 568/568. 0.3 s on the largest real transcript (16 MB).
- **Beyond the page, small:** rule (e) also covers the session's own transcript (`<session>.jsonl`), since the skip check reads it. A typed prompt is one with `origin.kind: "human"`; an answer picked in a question box (for example "Do it before 22") is a tool result, so a skip can't quote it.
- **Review 1 (sonnet): send-back, 3 faults, all valid.** (1) The taste check passed any run that merely held the heading's words, e.g. a brief quoting the criteria. (2) The skip check counted pasted text. (3) No test read a real session transcript.
- **Found while fixing (1):** the "real taste + pass" fixture from try 2 had never read a taste section. It reviewed `brief.py`'s source, which contains the heading's words. Swapped for a run that really read one (the try-1 probe reviewer); the brief.py-source run is now a refusal test.

## Try 3 (2026-12-11): fixes for review 1; the live demo is the new check

- Taste: brief.py's real section only (the heading on its own line, then its `Screen is ON|OFF` line), in the run's prompt or tool results. Skip: pasted text is cut out first, as `brief.py yardstick` does. Queued prompts (typed while Claude works) count as typed.
- Tests: verified-gate 105/105 (+5 real session transcript lines; +2 taste refusals). The 3 new refusals fail on try 2's gate. All hook tests 580/580.
- Live demo on `.scratch/taste-gate-demo/demo-card.md`: `review: done` refused; another session's run refused; a skip with words from another session refused; a skip with words typed in this session passed; the running review refused as not finished; review 1's send-back refused.
- Review 2 (sonnet, fresh, taste section in its brief): **no fault found**. It ran no tests (no shell); the runs above are the check. The demo card then went through with it, and this card moved to `ready-to-test` through the gate on the same run (the demo card sat outside `Kanban/`, so the "on no other card" check didn't see it, and it is deleted).
- Review 2's "the author might rule the other way": a skip can quote boilerplate you typed (like "and follow it as your starting brief"); the transcript block covers every `.jsonl`/`.meta.json` under `projects/`, wider than the page's `subagents/`; the taste section can come from a brief file the reviewer read, not only its launch prompt; a quote can span a paste (the words either side are joined); `fixtures/session/` is beyond the page's named fixture folder.
- "On no other card" looks only in the card's own board folder (and `done/`).
- **Author, 2026-12-11: "Visible only"** (taste-armed review only for cards with something to look at). Open question: how the gate knows a card has nothing to look at. Each option is also a way to dodge the taste check:
  - A: a `look: none` line Claude writes at the go-ahead. Weak: Claude could put it on a visible card; only the author's eye catches it.
  - B: `look: none "<five+ words the author typed this session>"`, checked like a skip. Weak: the author types a line for each such card.
  - C: no taste needed when the review brief names no pictures. Weak: Claude could leave pictures out, and the reviewer then judges words only.
- **Author: "A", then "Y"** on `.claude/go-ahead/2026-12-11-taste-gate-look-none.md`. Built: `look: none` drops the taste need; it must be on the card before the edit that moves it (refused if added in that edit). claim-review step 4 says so.
  - Checks: verified-gate 117/117 (+7 cases; 3 fail on the try-3 gate); all hook tests 592/592.
  - Review (sonnet, no taste: nothing to see): **no fault found**. Might rule the other way: `look: none` added seconds before the move passes (the gate can't tell when the plan was approved; your eye is the guard); `look: None`/`"none"` count too.
  - Listed, not built: the project's `.claude/go-ahead.md` "Judge on the card" line could also ask for `look: none` on cards with nothing to see.
- **`look: none` removed** (author: "Why would I want to visibly review a code change though? That's the incremental efforts we want to avoid", then "Do it"). A lets Claude skip the taste check with one line, so it didn't hold. "Visible" is the judge line: `judge: author` only for visible work, `judge: check` for code, rules and harness, set on the plan page the author approves. Gate and tests back to try 3 (105/105; all hook tests 580/580); claim-review step 4 says it. This card is code, so it moves to `judge: check`; the gate keeps that line the author's to change.
- **Correction carried by a check** (author: "You always give me 3 choices but never explain to me which one would work and expect me to guess", then "Yes to both"). Carrier: hooks, no prose line. `decision-length.cjs` (Stop) blocks a reply that asks and offers 2+ lettered options (A:, **B.**, "· C:") without one "Works:" per option. `no-recommended.cjs` (AskUserQuestion) refuses 2+ options unless every description has "Works:"; its "(Recommended)" message now points there. Tests: decision-length 23/23 (one case is the real A/B/C reply that drew the correction), no-recommended 27/27, 8 new checks that fail on the old hooks; adversarial's question fixture gained "Works:" descriptions; all hook tests 595/595. `~/.claude` isn't in git; before copies in the session scratchpad.
- **Judge line:** the author said yes to `judge: "check"`; the gate refuses Claude that edit by design, so the author changes line 12.
- **Done:** the author, 2026-12-11: "Movw and close this session". The judge line was left as `author`; the author's word closes it.
- **Before "Visible only", every `judge: author` card needed a taste-armed review**, not only visible work, because the project names a taste file. That's how the goal reads; say if non-visual cards should be let off.

## Known limit

Shell writes to a card or to the record folder aren't checked (the Edit/Write-only rule, 2026-12-10; ticket 18's result-check card).
