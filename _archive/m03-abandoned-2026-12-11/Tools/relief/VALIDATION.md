# Grampians generator: validation gates, run loop and handoff (2026-11-30)

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine. Its gates, run loop and handoff rules are replaced by tickets 05, 08 and 13 (a fresh reviewer and the author judge by eye; numbers diagnose). Its standing rulings were carried into 02's keeps list.

**Summary.**
- **Goal** (author, 2026-11-30): "produce terrain generation tools that work in concert to generalise seeded replicatation the type of mountain ranges and valleys and overall geological formations that are present in c3 and its neightbour cells where they influence c3".
- **Who judges:** an orchestrator session plans the work, hands tasks to subagents and has every result checked by fresh reviewers. The author judges only at milestone end, or on an escalation: "I should not be required to make granular judgements and changes."
- **Two gates per run:** a **data gate** (scripted, any model can run it) and a **visual gate** (a fresh opus reviewer tries to disprove a pass). Both must pass. If they disagree, the picture wins and the data row is checked for a bug.
- **Like for like:** every comparison is blurred vs blurred. Seeds and C3 both go through the same 20 m block mean and the same hillshade. The raw export may be sharper than C3.
- **One form per run** still holds (ARCHITECTURE §3.6). Author sign-off per run (ARCHITECTURE §5.5) is replaced by the two gates here. The author signs off once per milestone.

This file adds to `ARCHITECTURE.md`. Its layer contracts and guardrails still hold. Where the two disagree on who signs off a run, this file wins (author ruling above).

## Standing author rulings (copy unchanged into every handoff)

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "We still need to make sure our crest is breaking up into multiple peaks like c3 and that that enforces the ranges, gullies and other features of the slopes" (2026-11-24; restored 2026-12-08, it was dropped when rulings moved here)
>
> "this is being way to fiddly trying to exactly match c3. the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" (2026-11-28)
>
> "there is one rounded hill, the other slopes are part of ranges in neighbouring cells. you need to visually inspect the neighbouring cells to build a picture of what these ranges are" (2026-11-30)
>
> "remember that c3 is by default blurred because of how it reads the data, we can only compare blurred vs blurred visually and with data, but the raw numbers preblur should be acceptable for export" (2026-11-30)
>
> "I should not be required to make granular judgements and changes." (2026-11-30)

## 1. The reference reading (written before any build)

A form is built only against a written reading of C3 and the cells around it.
- A **reader** subagent (opus, fresh) gets plain hillshades of C3 and its 3x3 ring, from `Resources/Docs/Visuals/m03-se/neighbours/neighbours.py` (full Vicmap DEM), plus the research docs. It writes a numbered list of **named shapes**. Each entry gives:
  - where it is, ±200 m, in Patch metres (origin SW);
  - its size;
  - its plan shape (rounded, linear, branching);
  - which side is steep;
  - whether it belongs to a structure outside the Patch.
- Example: `Resources/Docs/Explainers/m03-se-neighbours.md`.
- A shape that comes from a neighbour cell is modelled as a structure off the Patch, and the Patch shows only its part. Example: the east range's spur tips.
- The reading is the visual gate's checklist. The builder never edits it. If the reading is wrong, the reader is re-run, never the builder.

## 2. Data gate (scripted; fail blocks)

All measures run on 20 m grids: C3 from `visual_audit.windows20`, Seeds from `measures.seed_grid`. Both are block means, so the blur matches. The match was checked 2026-11-30: whole-Patch `z - gauss(1 cell)` std is C3 1.19 m vs Seeds 1.17-1.28 m.

| # | Check | Pass |
|---|---|---|
| D1 | `pytest -m fast` | all pass |
| D2 | **Decoupling:** each form has a dial that, when off, gives the old macro bit for bit, and a test that the macro outside the form's mask is unchanged | < 1 cm outside the mask, past 5σ of the blur |
| D3 | **Frozen Phase 1 gate** (`landforms/gate.py`, Parts A and B) on 42/101/202 | no row that passed before the run fails after it |
| D4 | **Scale bands** in the form's box: std of `z - gauss(σ)` for σ = 1, 3, 6, 12 cells (20, 60, 120, 240 m) | each Seed within the band. Band = ±30 % of C3 at least, widened to take in C2, C4, C5, C6 boxes of the same landform where named (2026-11-30: C3 shifted ±200-400 m spreads 20-30 %, so a single near-identical compare box must not narrow it). No compare box: the band is flagged as a guess |
| D5 | **Regularity** (catches combs and stripes): the peak height of the autocorrelation of the form's detrended profile, taken along its repeat direction | ≤ C3's peak + 0.15 |
| D6 | **Whole-Patch contour pair** vs C3 (`relief_sheet`) | rendered and attached; the reviewer reads it (no number) |
| D7 | **Determinism:** the same Seed twice gives the same export | identical hash |

D4 and D5 run from one script (`Tools/relief/tests/form_bands.py`, to be written by the first wave), which writes `numbers.json` per run. Scale bands found the E1 fault that prominence numbers missed. Prominence and 1-D sections are diagnostics only.

## 3. Visual gate (fresh opus reviewer; fail blocks)

- **Pictures:** plain hillshade, no overlays, light from 315° at 45°, vertical exaggeration 2, the same 20 m grids as §2 (`Resources/Docs/Visuals/m03-se/hillshade_plain.py`). Three sets:
  - the form's box: C3 | 42 | 101 | 202;
  - the whole Patch: C3 | 42 | 101 | 202;
  - Seed **303 held out**: only the reviewer sees it.
- **The reviewer gets:** the pictures, the reading (§1), the D-gate `numbers.json`, and the code diff. It does not get the builder's reasoning. It is told to try to disprove the pass.
- **Verdict per named shape:** present, absent or wrong (with what is wrong, in plain words).
- **Pass, all of these:**
  1. every named shape in the form's reading is present on at least 2 of 42/101/202, and not wrong on the third;
  2. the shape reads as the same kind of thing on 303;
  3. no new artefact anywhere on the whole Patch: stripes, combs, evenly spaced parallel lines, knife-edge crests, terraces, seams at mask edges, pits;
  4. no form outside this run's mask looks different from the last passed run.
- **Picture first:** the reviewer writes the by-eye differences before it opens the numbers.

## 4. Run loop (one form)

```
reading (§1) → design on the card (form, fault, dials, mask, decoupling test)
  → build (sonnet; opus if the method is new) → data gate (haiku runner)
  → visual gate (opus reviewer) → pass: record, next form | fail: iterate
```
- **Tries:** at most 3 tries per method.
- **Stall rule:** 2 tries with no visible change mean the method has stalled. Switch method, starting from the common route (`Resources/Docs/Explainers/m03-terrain-approaches.md`).
- **Escalate** to the author only when 2 methods stall on one form, or when the reading itself is in doubt. The escalation is one picture and one question.
- **Revert:** a failed final try is reverted in full (code, dial, test). The lesson goes on the card.
- **Methods are the orchestrator's call.** It writes them on the card; the author may overrule at milestone end.

## 5. Milestone end (the author's one review)

When every form in the reading passes both gates, the orchestrator does three things:
1. A fresh opus reviewer gets the whole-Patch set C3 | 42 | 101 | 202 | 303, the reading and all `numbers.json`. It writes one verdict on the brief's goal: do the Seeds generalise C3's ranges, valleys and formations?
2. Card Build notes are written and status is set to `ready-to-test`, never `verified`.
3. The author gets one picture sheet, a 10-line result, and the reviewer's verdict.

## 6. Handoff (any session that stops mid-work)

Write `Resources/Docs/_archive/handoff/m03-<topic>-handoff-<date>.md` with:
1. the standing-rulings block above, unchanged, and the author's last message verbatim;
2. a table of forms: reading entry, status (not started / building / gate failed / passed), last run folder, D and V verdicts;
3. background agents still running (to resume with SendMessage, not restart);
4. uncommitted files and which session owns them;
5. the next step, in one line.

Copy large findings to the shared notes folder, not into messages.

## 7. Commits

- Agents never commit.
- The orchestrator commits each passed form by explicit path, never `git add -A`. This tree holds other sessions' uncommitted work.
- Branches that change the same `.uasset` are not merged or rebased (project rule).
