# Proposal: independent review as a skill, a hook and one line

Made 2026-12-08 in a **harness** session (Explanatory output style, global and project CLAUDE.md loaded), from the author's question "what should we be proposing as a clean rule/skill/hook to adopt in the map?". The author agreed to record it. It is a claim under test, not a decision: the clean sessions working 05, 08 and 10 may cut it, delete it or replace it, and should argue for change first. Because the harness wrote it, the yardstick bias (cause 1) applies to it too.

## Summary

- Routine independent review is a fresh-context subagent in the project, used at a claimed pass. Clean environments are only for reviewing the harness itself, as this map does. Author: "ultimately we do not want to be spawning clean projects to audit reviews/milestones/anything surely?"
- The reviewer brief is the part that drifts (ticket 03), so it becomes a fixed skill. The reviewer checks the work against the ticket, not the brief.
- Before any delegated session starts, its brief is checked against the ticket and the map's Notes. Author: "the cheaper rule is great".
- One hook makes the review decision visible on the card. Skipping stays allowed.
- Four things are deleted.

## Proposal

| Kind | What | Evidence | Carrier test (ticket 08) |
|---|---|---|---|
| Skill `claim-review` (global; each project adds its output format) | A fixed reviewer brief. It checks against the **ticket**. It gets the artefact, criteria and raw outputs, never the builder's reasoning. It tries to disprove the claim, verifies its own findings, and returns pass or send-back. Terrain output format: 13's author review sheet (pictures, plain words, no numbers). | Reviewers caught L1, A2, W1 and the flipped pit y (`Retro/m03-lessons.md:14`). Reviewers over-flag (global CLAUDE.md, unmeasured here). 03's first review caught brief drift because it read the ticket and the map. | Trigger: a claimed pass, or a card or ticket about to close |
| Skill step: brief check | Before a delegated session or subagent starts: **first**, each of the brief's questions asks what the author's own words ask (quote them; the ticket may have reworded them); **then** every requirement in the ticket and the map's Notes is in the brief, and nothing was added. | 03: `START-03.md` pointed to two Research docs not the whole folder, never named the Retro (so route A came back as new), and dropped the Delete column, the six causes and "ignore the code" (`issues/10` note, 2026-12-08). 04: `START-04.md` v1 matched its ticket but turned the author's "reverse engineer" into a build plan, and the session drifted (map, Recommendations, 2026-12-09). | Trigger: writing a brief for another session |
| Hook on card status | A PreToolUse hook on edits to Kanban cards and map tickets. It blocks `status: ready-to-test` or a ticket close unless the card has a `Review:` line (a link, or `skipped: <reason>`). | Cause 6: written warnings didn't stop drift. Project CLAUDE.md "the orchestrator tests and sets verified" was prose and went stale (13's closing). | **Conflicts with 08's rule of thumb** (hooks for "never do X" safety rules, not method rules). This is a method rule, so it tests that rule of thumb directly. Exit: `skipped: <reason>`. Cost to measure: fires, denies, false denies, and the share of `skipped:` |
| Prose (one line, global) | "At a claimed pass, a fresh reviewer runs `claim-review`. No review of a review unless it found a correctness fault." | Replaces a longer bullet; the skill holds the detail. | Prose last (enforcement order) |

## Keep / Change / Delete

| Element | Keep | Change | Delete | Why |
|---|---|---|---|---|
| Fresh reviewer at a claimed pass (13's answer) | ✔ | | | Caught real faults at claims (`m03-lessons.md:14`) |
| Global CLAUDE.md "The builder doesn't grade its own test" bullet | | ✔ | | Becomes the one-line prose plus the skill |
| Memory `independent-review-for-validation` | | | ✔ | Folded into the skill |
| Clean-environment audits for routine work | | | ✔ | Two extra sessions to repair one brief (03). Kept only for reviewing the harness |
| Review of a review | | | ✔ | Adds another LLM judgment, not new outside evidence. Kept only when the review found a correctness fault |
| ORCHESTRATION's haiku visual verdicts | | | ✔ | LLM judges are weakest on pictures; 13 gives the look to the author |
| A hook forcing review of every subagent result | | | ✔ (not proposed) | It would bring back the per-try gate, which paused form 6 for 4 days (13, W10) |

## How to test it

Ticket 14 (clean vs harness) can log how often `skipped:` appears, what each `claim-review` caught, and how many of its findings were false.

## Unverified

The literature behind "fresh context, external feedback, disprove framing, verify findings" was cited from the builder's training (to mid-2026), not looked up: Panickssery et al. 2024; Zheng et al. 2023; Huang et al. 2023; Kamoi et al. 2024; Anthropic "Building effective agents" 2024. A research doc would confirm it.
