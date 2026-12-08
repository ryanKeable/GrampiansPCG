# Wayfinder map: clean harness

Label: wayfinder:map
Branch: `clean-harness` (local; the repo is public, so nothing is pushed unless the author asks)

## Destination

Every decision needed for a clean harness is made and written down, and the main one (does the harness beat a plain session?) is tested once (ticket 14): the generator's objective, and who judges it and how, against C3 and its neighbours; a plan to reverse-engineer them as procedural terrain; and the smallest set of structure, tests, linters, hooks, skills and prose rules the evidence supports. Zero in any category is a valid result. Building it is the next effort.

## Where it stands (2026-12-08, 20:45)

4 of 16 tickets closed (01, 03, 11, 13). The critical path runs 12 → 05 → 06/07 → 08 → 09 → 10, and 14 also gates 05 and 10.

| Next move | Tickets |
|---|---|
| **Author starts it** | 12: judge set up in `C:\clean-review-ab\` (steps in 12's Setup, HITL list); 15, 16: proposed tests, the author picks whether either runs |
| **Ready to open** | 02 (ask the author who chooses the diagnostics when it opens); 14 |
| **Blocked** | 04 on 02; 05 on 12, 14; 06, 07 on 02, 05; 08 on 05, 06, 07; 09 on 04, 08; 10 on all the rest |

## Notes

- **Ignore the current code** (`Tools/**`, `Source/**`, gate scripts). The gathered research stands: `Resources/Docs/Research/`, Explainers, `GLOSSARY.md`, `Schemas/landforms/`, Retro 01-06, `m03-lessons.md`, the Handoff process reviews and the reference DEM.
- **The harness is under review, not code:** CLAUDE.md files, memory, hooks, plugins, output style, skills, ORCHESTRATION, and the process parts of `ARCHITECTURE.md` and `VALIDATION.md`. Full list: `assets/harness-inventory.md`.
- **Every ticket runs in the clean review environment** (`CLAUDE_CONFIG_DIR=C:\claude-clean`, started from a plain terminal, not VS Code; author, 2026-12-08): deleting is allowed, the case for change comes first, and every rule is a claim under test. They get the six causes in `assets/peer-inputs-07.md` §3. Structural check: each review answer has a table with a Delete column, and a different clean session audits it before the ticket closes.
- **Global practice review, A/B (tickets 11, 12; added 2026-12-08 at the author's request).** The A arm (made inside the harness: brief, prompt extraction, verdict, audit) is in `assets/practice-review-a-arm.md`. Ticket 11 reruns it blind in `C:\clean-review-practice\`. Ticket 12 compares the two blind, layer by layer, and its merged list replaces the A-arm verdict as 05's input. `C:\clean-review\material\` already holds A-arm files 00-02, so don't reuse it for 11 or 12. 12 runs in `C:\clean-review-ab\` with the coin-flip key sealed in `C:\clean-review-ab-sealed\`; don't open the sealed folder in a repo session before the judge's phase 2.
- **Enforcement order** (Lauren Tan, via session 07; relayed, not read): design, then lint, types and tests, then verification, then prose last. A claim under test until the talk is read; the ticket order follows it for now.
- **Ponytail is off** for this effort (author, 2026-12-08). The no-code bias applies to building code, not to planning the harness or architecture.
- Skills: `mattpocock-skills:grilling`, `domain-modeling` and `research` are optional; they don't load in the clean environment.
- **Ticket types are under test** (01's critique): when a ticket is worked, relabel it if its answer needs a test or research rather than a conversation.
- Standing author rulings apply to generator work; for this map they are inputs under test (ticket 10): `Tools/relief/VALIDATION.md` "Standing author rulings" (crest-peaks ruling restored 2026-12-08). Ruling 39: no more form 6 tries under the current process.
- Author's instinct to test in 02 and 04: "even with a clean harness the form may fail as the generation engine may be set up wrong".

## Decisions so far

<!-- one line per closed ticket: [title](issues/NN-slug.md): gist -->

- [Clean review environment](issues/01-clean-review-environment.md): `CLAUDE_CONFIG_DIR=C:\claude-clean`, started from a plain terminal, loads none of the harness (VS Code leaked a selection). Its bias critique moved every ticket into the clean environment and widened questions so delete and zero are valid answers. It added Who judges and when and Clean vs harness test.
- [Practice review clean rerun](issues/11-practice-review-clean-rerun.md): the B arm is run 2 in `C:\clean-review-practice\out\`, checked clean (run 1 had loaded the harness by mistake and was overwritten). 12 is unblocked.
- [Who judges and when](issues/13-who-judges-and-when.md): the author gives a go-ahead before each form is built and judges every claimed pass and milestone end by eye; a fresh reviewer checks each form's reading of C3, handles stalls and tries to disprove a claim before the author sees it; numbers only diagnose, and only correctness (tests, determinism, locality) blocks a claim. About 12 author looks per milestone.
- [Prior art inverse procedural terrain](issues/03-prior-art-inverse-procedural-terrain.md): the closest published method (Schott 2023 uplift inversion) is route A again with a measured K; StyleDEM could replace the macro layer and the quilt as one model. The passed shapes of forms 1-5 stay as the reference, and the stamping method is handed to 04 as Open. Nothing live in route C is deleted. Proposed tests 15 and 16 feed 04. **Closed without a passing audit** (author's call): round 2 answered `03-audit.md` item by item, and no session checked it.

## Not yet specified

- **The engine shape a reverse-engineered model implies.** Once 04 picks a model family: layers or a single model, and how Seeds vary. This may reopen what "a form" means. 03's doc frames both shapes (its [Pointers section](../../Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md#pointers), line 214): the uplift-map route is a layered engine (tested by proposed ticket 15), StyleDEM a single-model one (ticket 16).
- **Order of the build effort** that follows this map.

## Out of scope

- **Comparing the clean design with the current engine and code**, including session 07's dead-code finding (does code from failed methods feed the periodic shapes?). The author: "we can compare against it later". This is the first ticket of the next effort.
- **Building anything** the decisions call for, apart from ticket 01's setup and ticket 14's test.
- **More form 6 tries** (ruling 39). Ticket 14 uses a form that already passed, so it can tell the harness apart from the engine.
