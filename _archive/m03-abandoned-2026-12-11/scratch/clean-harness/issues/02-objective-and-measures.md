# Objective and measures

Type: grilling
Status: closed
Blocked by: none (01, 13 closed)

## Question

What is the generator for, and how is its output compared with the reference (C3 and its neighbouring cells)? Use 13's answer on who judges; say whether numbers judge or only diagnose. Confirm with the author that "seeded heightfield generator" is the right product, and name the cheapest prototype that would show a Seed can give C3-like form at all.

- Start clean: from the research in `Resources/Docs/Research/`, the Explainers, `GLOSSARY.md`, `Schemas/landforms/` (as research only; `gate.json` and the "approximate" rule are harness and go to the compare step), the Retro (01-06, `m03-lessons.md`) and the reference DEM. Ignore the current code.
- Draft blind, then compare: after the draft, read `Tools/relief/ARCHITECTURE.md` §1-2 and `VALIDATION.md` §1-3, and list every difference: what they had that the draft lacks, and what they assumed that the draft doesn't.
- The author's instinct to test: "even with a clean harness the form may fail as the generation engine may be set up wrong."

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

## Brief

`C:\clean-review\START-02.md` (written 2026-12-08). Start it from a plain terminal: `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review; claude`, then prompt: `Read C:\clean-review\START-02.md and follow it.` The audit brief `START-02-audit.md` runs after it, in a different (new or `/clear`ed) clean session. Material refreshed for it: `material/map/` (the map as of 2026-12-08 20:45, with 13's answer files and tickets 15-16), 03's research doc in `material/research/Research/`, the C3 and neighbour pictures the Explainers link (`material/research/Visuals/m03-reading/`, `m03-se/`; pictures only, no scripts) and the reference DEM (`material/research/dem/`), so the clean session reads nothing inside the repo.

- 2026-12-08 (from 13's closing): "How output is measured" becomes the author's eye at claims and milestones; numbers only diagnose. Who chooses the diagnostics is open (13 Open, item 4): this ticket's question asks it, but the author's Q3 ("when we judge the engine that can be decided") points to the engine effort, so ask the author when this ticket opens. The size of the try budget behind the stall rule is left to 02 or 05 (verdict R4). 01 and 13 are closed, so this ticket is unblocked.
- 2026-12-08 (on opening; author, asked by the repo session): the diagnostic numbers are chosen by the **engine effort**, not this ticket. 02 states that numbers only diagnose and may list candidates, with no thresholds. This answers 13's Open item 4.
- 2026-12-08: brief checked against this ticket and the map Notes by a fresh opus reviewer, two rounds. Round 1: matches with fixes (reference widened to a choice, "numbers only diagnose" not required, gate files readable before the blind draft, a .py and a measures skill draft under research). Round 2: those fixed; two more leaks (13's answer copies in `out/`, the process reviews) fixed after it, not re-reviewed. The moved files are in `material/harness/process-review-extras/`; `skill-adoption-2026-12-08.md`'s links to them now lead nowhere.

## Answer

Answered 2026-12-09 in the clean environment. Full answer: [assets/02-objective.md](../assets/02-objective.md) (the author's words in its last section and [02-answers.md](../assets/02-answers.md); blind draft, differences and DEM scripts beside it in `assets/`). Gist:
- **Product:** a generator of new 4×4 km Patches of C3's kind of country; Seeds 42/101/202/303 ship as the prototype (Q1, Q4).
- **A Seed keeps the arrangement and kinds of landform and moves positions** within the spread of C3, the ring and C5; sharper detail may come from Unreal Mesh Terrain edits (Q2, `unverified`).
- **Reference:** C3 + ring + C5; every author picture shows C3 and C5 (Q3).
- **The C3 reading had wrong kinds** (the author caught the "flat floor"; it is a south-pitching valley meeting at an S-shaped creek). The "keeps" list was corrected on the DEM, and the fresh reviewer checks it against the DEM before each go-ahead (Q6, row R1).
- **04 gets the objective only** (Q5, Q5b). Prototypes P1-P3, the hypothesis and "tools in concert, unpacked and reapplied" go to a later comparison step (Q7).
- Numbers only diagnose; 13 candidate diagnostics, no thresholds. Proposed try budget: 3 gated tries per method.
- Differences table: 16 rows, Keep 5, Change 8, Delete 3.

**Closed without a separate audit** (author, 2026-12-09): "the clean session already audited itself against the DEM on my request as a mistake was found in the desc of the valley floor and creek". That self-check re-measured every "keeps" item and found two more errors in kind. The independent check is row R1: the fresh reviewer checks the reading and the "keeps" list against the DEM before each go-ahead. Quotes, leading questions and the differences table were not audited; 05 and 10 recheck a claim before a rule rests on it (10's cheaper rule, as for 12). `START-02-audit.md` stays in `C:\clean-review\`, unused.

Effects applied 2026-12-09: 04 (objective only; 03's stamping verdict and the forms 1-5 reference moved to the comparison step), 15 and 16 (feed the comparison step; judged beside C3 and C5), 13 (reviewer DEM check, C5 in every picture), 05 (try budget), 10 (shipped Seeds), the map (comparison step).
