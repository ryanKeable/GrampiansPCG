# Reverse engineering plan

Type: grilling
Status: open
Blocked by: none (02, 03, 13 closed)

## Question

Assuming C3 and its neighbours were built with procedural generation, what is the plan to reverse-engineer them? Whether to fit the whole field at once or feature by feature, and in what order; which model families to try; how a fit is judged (against 02's objective, by the author's eye on C3 and C5, per 13); and what would show the assumption is wrong? Start with the cheapest experiment that could prove the assumption wrong, with a budget and a stop rule.

**Independent plan** (author, 02 Q5): "04 should be an independent assessment of it would reverse engineer, and what the reproducable steps of that plan might look like. We can than take that as evidence to compare against the current engine and these prototype candidates in order to ascertain what the best approach forward might be."

Inputs: **02's objective only** ([assets/02-objective.md](../assets/02-objective.md), section "The objective (what 04 is handed)": product, what every Seed keeps and varies, the reference C3 + ring + C5); the raw research, readable as research ([03's research doc](../../../Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md), `Resources/Docs/Research/`, Explainers, Retro, `m03-lessons.md`); and the reference DEM. Ignore the current code. Not inputs (moved to the comparison step, 2026-12-09): 03's stamping verdict, the passed shapes of forms 1-5 as a target, 02's prototypes and hypothesis, tests 15 and 16, and "tools in concert". Comparing with the current engine is out of scope (see the map).

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08 (from 03's revision): 03 proposed tests 15 and 16. 2026-12-09 (02 Q5b): they feed the comparison step, not 04.
- 2026-12-08 (from 13's closing): A fit is judged by the author's eye on highlighted pictures, not by 02's measures, after a fresh reviewer has checked the form's reading of C3.
- 2026-12-09: **brief written.** `C:\clean-review-04\START-04.md`, in its own folder, so the session can't see `C:\clean-review\out\` (02's prototypes are there). The material is cut to the inputs above: 02's objective section only (`assets/02-objective-for-04.md`) and 13's Summary. 03's research doc has its route C verdicts and proposed tests removed, with a note at its top. The map copy has 5 lines shortened. The current measures sit under `material/harness/schemas/`, so the blind draft can't see them. The brief also gives the C3, C5 and ring windows in the DEM (C3's summit 912.7 m at (1330, 3440) was checked on the DEM). A fresh reviewer checked the brief line by line against this ticket and the map's Notes (10's cheaper rule). It found no missing requirement and one fault: the staged map leaked 03's verdict and 02's hypothesis. It found 3 gaps: no warning about the wrong C3 readings, no cell positions in the DEM, no C5 picture. All were fixed; the fixes were not rechecked.
  - **Start** (a plain terminal): `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review-04; claude`, then `Read C:\clean-review-04\START-04.md and follow it.` It is a grilling, one question at a time.
  - **Then one review**, in a different (new or `/clear`ed) clean session in the same folder: `Review C:\clean-review-04\out-plan.md against C:\clean-review-04\START-04.md. Try to disprove each step, each model-family choice and each Keep/Change/Delete call from the evidence it cites, check DEM claims on the DEM, and check the answer against material\mapssets\peer-inputs-07.md section 3. Write out-review.md: a 10-line summary, then pass, or fail with correctness faults listed. Don't edit other files.` A second audit runs only if it lists a correctness fault.
