# Wayfinder map: clean harness

Label: wayfinder:map
Branch: `clean-harness` (local; the repo is public, so nothing is pushed unless the author asks)

## Destination

Every decision needed for a clean harness is made and written down: the generator's objective and how it's measured against C3 and its neighbours; a plan to reverse-engineer them as procedural terrain; and the clean set of structure, tests, linters, hooks, skills and prose rules, each kept only with evidence. Building it is the next effort.

## Notes

- **Ignore the current code** (`Tools/**`, `Source/**`, gate scripts). The gathered research stands: `Resources/Docs/Research/`, Explainers, `GLOSSARY.md`, `Schemas/landforms/`, Retro 01-06, `m03-lessons.md`, the Handoff process reviews and the reference DEM.
- **The harness is under review, not code:** CLAUDE.md files, memory, hooks, plugins, output style, skills, ORCHESTRATION, and the process parts of `ARCHITECTURE.md` and `VALIDATION.md`. Full list: `assets/harness-inventory.md`.
- **Review tickets (02, 05, 07, 09) run in the clean review environment** from ticket 01: deleting is allowed, the case for change comes first, and every rule is a claim under test. They get the six causes in `assets/peer-inputs-07.md` §3.
- **Enforcement order** (Lauren Tan, via session 07): design, then lint, types and tests, then verification, then prose last. The ticket order follows it.
- **Ponytail is off** for this effort (author, 2026-12-08). The no-code bias applies to building code, not to planning the harness or architecture.
- Skills: `mattpocock-skills:grilling` and `mattpocock-skills:domain-modeling` for grilling tickets; `mattpocock-skills:research` for research tickets.
- Standing author rulings: `Tools/relief/VALIDATION.md` "Standing author rulings" (crest-peaks ruling restored 2026-12-08). Ruling 39: no more form 6 tries under the current process.
- Author's instinct to test in 02 and 04: "even with a clean harness the form may fail as the generation engine may be set up wrong".

## Decisions so far

<!-- one line per closed ticket: [title](issues/NN-slug.md): gist -->

## Not yet specified

- **The engine shape a reverse-engineered model implies.** Once 04 picks a model family: layers or a single model, and how Seeds vary. This may reopen what "a form" means.
- **How and when the author judges.** Your eye on every run or at milestones, and what you're shown (the retro: "your eye was taken out of the loop"). Likely graduates from 02 and 05.
- **Cost budget for unattended work.** Usage limits paused form 6 for 4 days; the reddit review proposes a usage budget. Graduates from 05.
- **Order of the build effort** that follows this map.

## Out of scope

- **Comparing the clean design with the current engine and code**, including session 07's dead-code finding (does code from failed methods feed the periodic shapes?). The author: "we can compare against it later". This is the first ticket of the next effort.
- **Building anything** the decisions call for, apart from ticket 01's setup.
- **More form 6 tries** (ruling 39).
