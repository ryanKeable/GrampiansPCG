---
id: "m01-project-setup-2026-11-11--journalistic-review"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-12T08:00:22.533Z"
completedAt: null
labels: ["m01", "wayfinder:grilling"]
order: "a0G"
---
# Develop journalistic review process

Define how the Journal is kept up to date and fact-checked: a Journal entry per verified card (what was done, plus the decisions made and why), and a per-Milestone autopsy of process and outcome. Delivers a process spec, a skill (with an optional warn-only hook) and a Journal entry template.

## Test & pass requirements

1. **Process spec.** Check `Resources/Docs/Journal/PROCESS.md` exists. Expected: it states the per-card cadence (entry at `verified`), the roles (builder's orchestrator drafts, a fresh opus session fact-checks, user approves wording), the evidence rule (claims trace to Build notes, Review, commits or files on disk; decisions and reasons trace to grilling answers or card text), and that unsupported claims are flagged for the user, not blocking.
2. **Location and template.** Check `Resources/Docs/Journal/` holds one file per Milestone (starting with `m01-project-setup.md`) and an entry template file. Expected: the template has sections for what was done, decisions made and why, evidence links, and a fact-check result.
3. **Skill modes.** Check the skill exists in the project and is manually invoked. Expected: `draft` mode writes an entry from a card; `check` mode fact-checks an entry and flags unsupported claims in it. The skill needs no hook to work.
4. **Optional hook.** If built, check it is warn-only. Expected: moving a card to `verified` with no Journal entry prints a warning and never blocks.
5. **Dry run.** Run `draft` then `check` (fresh opus session) on one already-resolved M01 card. Expected: the entry records decisions and why, each claim cites evidence, and a deliberately planted unsupported claim is flagged by `check`.
6. **Builder never checks own work.** Expected: the spec forbids the drafting session from running `check` on its own entry.
7. **Milestone autopsy.** Check the spec defines it. Expected: written at Milestone close by a fresh opus session, appended to that Milestone's Journal file, covering process and outcome (plan vs actual, rework or failed cards, wrong assumptions caught by review, decisions revisited, process changes for next Milestone), fact-checked under the same evidence rule, wording approved by the user.
8. **Reviewer context-usage insight.** Expected: the autopsy cites `ponytail-review` findings on the reviewer's work, the output of `/insights`, and the output of any other built-in Anthropic skill that evaluates sessions (the builder identifies these at build time and names them in the spec). It states no token or cost figures of its own; figures appear only if a cited tool's output contains them.
9. **Glossary.** Expected: **Journal entry**, **Fact-check** and **Autopsy** are in `Resources/Docs/GLOSSARY.md` with no implementation detail.
10. **Map update.** Expected: the "Not yet specified" autopsy item on the M01 map is marked as covered by this card.
## Build notes (2026-11-12)

Files: `Resources/Docs/Journal/PROCESS.md`, `TEMPLATE.md`, `m01-project-setup.md`; skill `.claude/skills/journal/SKILL.md` (modes `draft`, `check`, manual); map line updated in `m01-project-setup-2026-11-11.md`. Glossary terms Journal entry, Fact-check, Autopsy were already present (uncommitted).

| Req | Result |
|---|---|
| 1 spec | Written (cadence, roles, evidence rule, flags not blocking). |
| 2 location/template | Done. |
| 3 skill | Written; no hook needed. Not yet invoked via `/journal` in a new session (unverified it is listed). |
| 4 hook | Skipped by user decision. |
| 5 dry run | `draft` on `project-scope`, then `check` by a fresh opus agent. It flagged my planted claim (Epic AAA guidelines cross-check) and 3 more: two reasons I had invented (Tier and AAA decisions) and a glossary claim citing no diff. Entry left `checked`, wording not approved, as the demo. |
| 6 builder never checks | In PROCESS.md. |
| 7 autopsy | Defined in PROCESS.md. |
| 8 insight tools | Named: ponytail-review, `/insights`, `/usage`, `/skill-doctor`, `/context`. From docs via a haiku lookup; `/skill-doctor` and `/context` units unverified; none run locally. |
| 9 glossary | Present. |
| 10 map | Done. |

Lesson: my own draft invented "why" text; the check caught it. Drafts must write "reason not recorded" when none exists.

## Review (2026-11-12, independent reviewer, read-only file checks)

| Req | Result | Evidence |
|---|---|---|
| 1 spec | Pass | `Resources/Docs/Journal/PROCESS.md` exists. Cadence: line 20 (entry at `verified`). Roles: line 21 (orchestrator drafts, fresh opus checks, author approves). Evidence rule: lines 26-27 (Build notes, Review, commit, file on disk; decisions trace to grilling answer or card text). Not blocking: line 28. |
| 2 location/template | Pass | Glob of `Resources/Docs/Journal/`: `PROCESS.md`, `TEMPLATE.md`, `m01-project-setup.md`. `TEMPLATE.md` sections: What was done (l.5), Decisions made and why (l.9), Evidence (l.15), Fact-check (l.20). |
| 3 skill modes | `unverified` (gap) | `.claude/skills/journal/SKILL.md` exists with `draft` (l.10-16) and `check` (l.18-26); l.8 says no hook needed. The skill is listed in this session's available skills. Gap: the frontmatter has no `disable-model-invocation`, and its description (l.3) says "Use when a card has just been set to `verified`", so the model may invoke it automatically. The card does not say whether "manually invoked" means "can be run by hand" or "only by hand". Author to rule. |
| 4 hook | Pass (not built) | PROCESS.md l.3 records it skipped by author decision. Glob of `.claude/hooks/` shows only asset-guard/snapshot files; `.claude/settings.json` has no journal or `verified` match. |
| 5 dry run | `unverified` | Artifacts only: `m01-project-setup.md` l.7-41 holds the `project-scope` entry (that card is `status: "verified"`, l.3). Decisions table with reasons (l.17-22); claims tagged `[E#]`; planted claim (l.13, Epic AAA guidelines) flagged at l.36, plus 3 more flags (l.37-39). Not checked: that `check` ran in a fresh opus session separate from the drafter. That rests only on the entry's own text (l.34). I did not re-run draft/check: it needs a fresh session and would edit a file I do not own. |
| 6 builder never checks | Pass | PROCESS.md l.22; SKILL.md l.16 and l.20. |
| 7 autopsy | Pass | PROCESS.md l.32-34: fresh opus session at Milestone close, appended under `## Autopsy`, the five process/outcome items, same evidence rule, author approves wording. |
| 8 insight tools | Pass (spec), tools `unverified` | PROCESS.md l.35-41 names ponytail-review, `/insights`, `/usage`, `/skill-doctor`, `/context`; l.41 has the no-own-figures rule. None run here; whether each command exists on this install and what units it prints is `unverified`. |
| 9 glossary | Pass | `GLOSSARY.md` l.18-25: Journal entry, Fact-check, Autopsy. Plain definitions, no implementation detail. |
| 10 map | Pass | `m01-project-setup-2026-11-11.md` l.44: autopsy item struck through, "Covered by" link to this card. |

**Verdict:** No requirement fails. Status stays `ready-to-test` because req 3 has an ambiguity the author must settle (manual-only or not) and req 5's fresh-session claim cannot be verified from files.

## Author sign-off (2026-11-12)

Closed by the author with the M01 milestone, ruling over the independent Review above. Status set to `verified` by author decision, not because every requirement passed. Items the Review marked failed or unverified are accepted as open and are recorded in that Review; those that need work are on the backlog or deferred to M02.
Journal skill is now invoked at milestone close alongside the Autopsy (SKILL.md and PROCESS.md updated). Requirements 5 and 8 stayed unverified.
