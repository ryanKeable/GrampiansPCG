# Reverse engineering plan

Type: grilling
Status: closed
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
  - **Then one review** (correctness only; the author signed off the outcome on 2026-12-09), in a different (new or `/clear`ed) clean session in `C:\clean-review-04`: `Check C:\clean-review-04\out\04-plan.md for correctness only; the author has already signed off its outcome. Re-run every step in out\04-dem\ and confirm it reproduces the numbers and pictures the plan cites. Check each DEM claim on the DEM, and each research claim against the file it cites. Don't judge the ranking or ask the author anything. Write out\04-check.md: a 10-line summary, then pass, or fail with each correctness fault listed. Don't edit other files.`
- 2026-12-09: **closed on the author's sign-off, without the correctness check** (author: "just close it, we will move on"). The brief was revised twice during the session. The first version framed 04 as a build plan; the second made the author rule on a 21-row differences table of repo rules. The final brief asks for an inference, and the author signs off its outcome. Both lessons are in the map's Recommendations. `04-differences.md` and its hand-on file stay unruled in `C:\clean-review-04\out\`.

## Answer

Full answer: [assets/04-plan.md](../assets/04-plan.md); the author's words: [assets/04-answers.md](../assets/04-answers.md); scripts and pictures: `assets/04-dem/` (every step re-runs in seconds). Signed off by the author on 2026-12-09 ("sign off"). Not checked by a second session: its DEM numbers and citations are `unverified` until a later step re-runs `04-dem/`.

- **Most likely process:** a composition along feature lines, built from several simple processes, not one.
- **The large form is one cross-section family swept along two lines:**
  - the crest line, with its dip slope, cuesta, east cliff and apron;
  - the valley line, at its own bearing, pitching south and pulling away from the crest northward. That is the diagonal valley, with its S-shaped creek.
- **On top of the large form:**
  - irregular crest peaks;
  - dip valleys placed with a minimum gap, not in a rhythm;
  - an apron whose width follows the cliff's height;
  - one placed knob ridge;
  - generic small-scale texture (noise-like, not copied from the neighbours).
- **How the analysis shows it:** four cross-section shapes learned only from C3's neighbours along the ridge rebuild C3's arrangement (D1; the author: "go on, with the diagonal valley as its own item"). Directional, irregular and gap-spaced signatures then fit each later layer.
- **Ruled out:**
  - isotropic noise for the whole field;
  - erosion in uniform rock settled into balance;
  - loose rock at its resting angle as the apron;
  - for the drainage, river erosion stepping at one hard bed.
- **Not testable here:** learned models.
- **The case against:** an elongated ridge is low-rank almost by nature, so D1 can't separate composition from erosion of tilted layers for the large form (see "Case against the leader").
- Every step re-runs in seconds from `out/04-dem/`.
