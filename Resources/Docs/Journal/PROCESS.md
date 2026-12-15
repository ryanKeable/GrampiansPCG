# Journal process

How the Journal is kept up to date and fact-checked. Terms (Journal entry, Fact-check, Autopsy, Milestone, Card) are in `../GLOSSARY.md`. Tooling: the `journal` skill (`.claude/skills/journal/SKILL.md`), invoked when the milestone tick is closed, alongside the Autopsy (author decision, 2026-11-12). No hook is required; a warn-only hook was considered and skipped (author decision, 2026-11-12).

## Where things live

- `Resources/Docs/Journal/<milestone-slug>.md`: the public journal, one file per Milestone (first: `m01-project-setup.md`). Third person, plain and casual, about 1 page, no evidence tags. It is written from the evidence file after the fact-check, and must not repeat any claim the Fact-check flagged.
- `Resources/Docs/Journal/<milestone-slug>-evidence.md`: the working file. Entries go under `## Entries` with `[E#]` tags and Fact-check blocks, the Autopsy under `## Autopsy`. Drafting and `check` happen here.
- `Resources/Docs/Journal/TEMPLATE.md`: the entry layout (what was done, decisions and why, evidence, fact-check result).

## Per-card cadence

```mermaid
flowchart LR
    V[Card set to verified] -->|orchestrator runs| D[journal draft]
    D -->|entry, status unchecked| C[journal check]
    C -->|fresh opus session| F[Flags written into entry]
    F --> A[Author approves wording]
```

1. A **Journal entry** is written when a card is set to `verified`, not before.
2. **Roles.** The builder's orchestrator drafts (`journal draft`). A fresh opus session that did not draft it fact-checks (`journal check`). The author approves the final wording.
3. **The drafting session must never run `check` on its own entry.** The same applies to any session that built the card.

## Evidence rule

- Every factual claim traces to the card's Build notes or Review, a commit, or a file on disk, cited as `[E#]` in the entry.
- Every decision and its reason traces to a grilling answer or card text. If the reason was never recorded, the entry says "reason not recorded"; it is never invented.
- A claim with no evidence is **unsupported**. Unsupported claims are flagged for the author in the entry's Fact-check section. They do not block anything: the entry stays, the author decides.

## Milestone autopsy

- Written at Milestone close by a fresh opus session, appended under `## Autopsy` in that Milestone's Journal file.
- Covers process and outcome: plan vs actual, rework or failed cards, wrong assumptions caught by review, decisions revisited, process changes for the next Milestone.
- Fact-checked under the same evidence rule (by a different fresh session than the one that wrote it). The author approves the wording.
- **Reviewer context-usage insight.** The autopsy cites, with their output pasted or linked, these sources (named here at build time, 2026-11-12, from the Claude Code docs; commands are unverified on this machine until run):
  - `ponytail-review` findings on the reviewer's work.
  - `/insights`: report on how sessions went (where things go wrong). Per the docs it carries no token figures.
  - `/usage` (aliases `/cost`, `/stats`): per-session usage, including per-skill and per-subagent breakdown. Contains token and cost figures.
  - `/skill-doctor`: skill context cost and usage. Whether it prints token units is unverified.
  - `/context`: current context breakdown. Whether it prints token units is unverified.
- The autopsy states no token or cost figures of its own. A figure may appear only if copied from a cited tool's output, with the tool named. Evidence must be captured from the reviewer's session while it still exists.
- Not used for this purpose: `/code-review`, `/security-review` and `/simplify` review code, not sessions.
