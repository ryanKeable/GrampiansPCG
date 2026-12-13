# The new harness at a glance (ticket 08)

A picture of what ticket 08 proposes, for review before you install it. Installed 2026-12-10 (ticket 08); this page shows the proposal as it was reviewed. Source: `C:\clean-review-08\out\08-harness.md` and `08-carriers.md` §A2-A4 (2026-12-10).

In short: most of today's harness is deleted. What's left lives in two places: a small global layer that every project gets (7 hooks' worth of guards, 7 skills, a 19-line CLAUDE.md) and a PGen layer (scripts, the board, a 35-line CLAUDE.md). A build moves through 11 steps. Hooks guard the risky moves at every step; skills hold the judgement steps; scripts check facts.

## 1. What is installed, and where

![Where each piece of the new harness lives](../Visuals/clean-harness-08-where.svg)

- **Hooks** stop or check a tool call; the model can't talk past them. **Skills** are steps Claude follows when their trigger fires. **Scripts** check facts by code. **Prose** is read every session. **Board** holds status and decisions.
- Open point (footnote ¹): `brief.py` serves two global skills but 08 installs it with the PGen scripts. Settle where it lives before the skills are built.

## 1b. Lints and checks (ticket 06's standard, carried by 08 as scripts)

![Where each lint and check runs, and what it blocks](../Visuals/clean-harness-06-checks.svg)

- **Lints** (code-pattern checks that read the source without running it) block a commit, in git's pre-commit script. They are never a claim criterion.
- **A claim** is blocked by only three facts: the whole test suite, same Seed same bytes, and locality on the export (ticket 13).
- Checks against a number someone chose (Seed variation, function size) only flag; you rule on them.
- The lint set is a global base plus task lints: a correction you make on a code pattern can become a new lint, started as a trial. Source: `C:\clean-review-06\out\06-standard.md`.

## 2. One build, start to finish

![Which piece acts at each step of a build](../Visuals/clean-harness-08-loop.svg)

| # | Step | What it does |
|---|---|---|
| 2 | Prompt check | Fires on a build request; Claude proposes what's missing (done, don't touch, proof) and makes a card |
| 3 | go-ahead page | Method, tries, who judges, out of scope; your "yes" approves that saved page |
| 4 | Run script | Refuses to run without an approved page or past the try cap |
| 5 | `ticket.py claim` | The three checks that block a claim: tests, same Seed same bytes, locality |
| 6 | claim-review | A fresh, read-only reviewer tries to disprove the claim; it can only send back |
| 7 | claimed-pass sheet | C3, C5 and the four Seeds, plus a "Try this:" line, a path you open in the IDE |
| 9 | milestone-close card | Every trial piece is kept or deleted here (backstop 2027-03-09) |
| 10-11 | close-check, `status` | Replace handoff files: the next session reads live status |

## 3. Install order

Rule files go in before the hook that stops Claude writing them.

```mermaid
flowchart LR
  D[1 Delete old pieces] --> C[2 New global CLAUDE.md]
  C --> H[3 git guard, prompt check, label hook]
  H --> P[4 Ponytail off]
  P --> G[5 rule-gate, push-ask, verified-gate]
  G --> S[6 Global skills, one go-ahead each]
  S --> X[7 PGen pieces from the board]
```

Steps 1-5 are one session in a clean folder, from a go-ahead page you say yes to. Before step 3 the prompt-check replay runs and its counts go on that page. Step 6 is a build session; step 7 is PGen cards (06's build order).

Simplified: trial end dates, hook costs and the 154-row carrier table are left out; see `08-carriers.md`.
