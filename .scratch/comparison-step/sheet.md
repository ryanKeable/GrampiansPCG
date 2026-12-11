# Comparison step: the sheet (2026-12-11)

**Author ruling, 2026-12-11, on test 16's licence stop:** "This is a private case study so the stop is too strict." Test 16 was resumed from step 2 under research use; its result replaces part B when it reports. Nothing from StyleDEM ships.

**Author rulings on the page's items, 2026-12-11:** "1 recheck" (card `backlog-test15-solver-recheck-2026-12-11`), "2 why? We are trying to work out if the engine should change" (answered, not ruled), "3 amend" (queued as rule #8 for `rule-apply`), "4 fix" (card `backlog-taste-file-wildcard-2026-12-11`), "5 fix" (done).

**The author's decisions after reviewing the objective, 2026-12-11** (q-a9e672: "As is", to the set `16 stop, 15 close, crest yes, engine layers (decided after the crest test), taste go`):
- Test 16: **stopped**. The fail stands; StyleDEM is done.
- Test 15: **closed**. This replaces "1 recheck"; the recheck card is closed unbuilt.
- Crest line: **tested on its own**, as the first layer of a layered engine (card `backlog-crest-line-layer-2026-12-11`).
- Engine shape: **layers of feature lines**, confirmed or reversed by the crest test.
- Taste-file fix: **go** (card `backlog-taste-file-wildcard-2026-12-11`).
- The objective got three rulings on the way (creek not straight; drifts allowed on real ground or a researched process): `.scratch/clean-harness/assets/02-objective.md`, last section.

Card: `Resources/Docs/Kanban/backlog-comparison-step-2026-12-11.md` (`judge: author`). Go-ahead: `.claude/go-ahead/2026-12-11-comparison-step.md`. Nothing was built; the author decides.

**What the reviewers flagged for you first** (lines where you might rule the other way; full lists in each `review-*.md`):
- Test 16: try 3 (C3's 80 m layout fed back in) may read as a pass at 80 m; the builder and I read it as a near copy, not new country.
- Part C: "fourth method" may be loose speech for the fourth try, and failures 13-15 may be fairly cited for coupling (the local pick still re-picks inside 1.5 km).
- Test 15: the picture shows no cuesta crest, no scarp and about 40 % of C3's relief. You may accept "fail" as it stands, despite review 2's solver doubt.
- The look screen did not run on any review: the review tool refused the taste file (see "Fault found"). So nothing was screened against `taste.md`, and you see every picture.

## Result

| Part | Result | Reviews |
|---|---|---|
| A. Test 15, uplift inversion | **Unresolved.** The forward run lost the crest line and the scarp, but the solver didn't hold C3 when started from C3 | 1: send-back, fixed once. 2: **send-back, so the part stops** |
| B. Test 16, StyleDEM | **Fail.** From the model's code alone, the cliff and dip valleys are lost; the version that keeps them is a near copy of C3 | Stop: no fault. Decode: 1 send-back (ship guard, fixed), 2 no fault |
| C. Analysis | Below. My readings are marked | 1: send-back, fixed once. 2: **send-back, so the part stops** with two known errors (below) |
| Recommendation | A layered engine of feature lines, not one model | (part of C) |

## 1. The tests

### A. Test 15: uplift inversion (ticket 15, prototype P3)

![Test 15: try 1, try 2, C3, C5, the U/K map](15-uplift/result.png)

From left: try 1 (from nearly flat), try 2 (from C3 itself, as a code check), C3, C5, and the U/K map inverted from C3. All are 20 m block-mean hillshades with the same light and grey scale. I checked the render.

- **Step 1, chi: mixed** (`15-uplift/out/chi_step1.png`). Channels draining 0.1 km² or more are mostly straight; gully heads under that split onto separate lines. The builder called it "not far from straight" and went on. The 0.1 km² cut-off and θ = 0.45 were picked after seeing the plots. Judged the other way, the ticket's outcome is "stop: no sound basis for the inversion".
- **Try 1:** fine gullies and a rough ridge band where C3's crest is. No crest line, no scarp, and 240 m of relief against C3's 609 m (about 40 %).
- **Review 2's send-back, which stops this part:** started from C3, the builder's own solver didn't hold C3 (913 m fell to about 491 m). So "route A's lesson stands" isn't separated from "the solver is unsound at 10 m". Step size was never varied, and route A's result moved with step size before.
- Not run: try 3, day 2, and the builder's idea of a smoothed, hardness-only map. Schott's released code has no inversion, so the builder wrote its own inversion and forward model. Every licence used is permissive (`15-uplift/LICENCES.md`).

### B. Test 16: StyleDEM (ticket 16, prototype P2)

Run after the author lifted the licence stop. The picture is kept local, not committed: `16-styledem/result.png` (git-ignored, research-use output). The author sees it on the results page.

**Fail (builder's claim; review 2: no fault found).** C3 was encoded with the 5 m model and decoded three ways:
- **Try 1, the model's code alone** (what a Seed would set): the cliff band is lost, the dip-slope valleys smear, and only the broad east-facing lean survives.
- **Try 2, plus C3's 320 m layout** (the add-on's default): the cliff is a smooth wall, and the bench east of it is gone.
- **Try 3, plus C3's 80 m layout:** close to C3, but mostly copied from the input. It isn't new country.

Weights loaded as plain arrays (no pickled code ran); GPU peak about 1.8 GB. Reviews: the licence stop (no fault); the decode, review 1 sent back on a missing ship guard (fixed: decodes, latents and their pictures are git-ignored); review 2, no fault found.

## 2. The analysis (`analysis/analysis.md`)

- **What made forms 1-5 pass** (my reading): mostly the shape rule, plus the process around it. The shape rule is soft, single, Seed-placed shapes, sized by the Seed's own ground (prominence), with no periodic phase shared by many features. The engine wasn't neutral, though: forms 3 and 4 passed only after engine patches, and tries followed coupling (local add-ons took 1-2 tries; forms on shared ground took 4-7).
- **04's plan against the old engine:** 04's leader, "composition along feature lines", is close to route C's own idea (a swept cuesta plus placed shapes). They differ in what is tied to what. Route C ties the crest's peaks and the detail to one shared frame and one shared macro, and ties the valley's base line to the crest's toe. In C3 those are separate items. 04 also found no sign that detail needs to be copied from real ground.
- **Stamping verdict** (my reading): keep placing soft single shapes; stop stacking them on one shared macro that one quilt picks from. This goes further than 03, which keeps the local quilt pick. The quilt half is the weaker half. Failure 20 and `02-handoffs` l.125 say the pick didn't drive texture. And some of the pick patches (failures 13-14) came from the freeze rule that ruling 30 lifted, not from the pick's design.
- **Two errors review 2 found** were corrected on the author's ruling ("5 fix", 2026-12-11), with no new review: failure 20 is now cited as evidence against the quilt driving texture, and form 6's dome and mesa as method 2, tries 1-2.
- **Dead code:** a trace of the old engine making Seed 42 shows no dead module runs. Only the forces slice's strata lookup runs (`analysis/dead_code_trace.json`). So dead code makes none of lesson 16's combs, ribs, ladders or bars. But the strata lookup does feed the 2300 m cuesta cycle and the 45 m apron steps.
- **02's hypothesis** (form 6 failed because of the old set-up): supported on the cause, which the record names as coupling (rulings 35-36, the quilt re-picks). Untested on whether a fresh set-up succeeds: P1 wasn't run, test 16 stopped, and test 15 tests erosion, not set-up.

## 3. Engine shape: the recommendation (`analysis/recommendation.md`)

**A layered engine of feature lines, not one model:**
1. **Lines:** a crest line with irregular peaks and saddles, the summit near the north. A separate valley line at its own bearing, with S-bends. The off-Patch east range.
2. **Sweeps:** the cuesta cross-section swept along the crest line, with strengths inside the neighbours' range; the apron sized by the cliff.
3. **Placed shapes:** dip valleys, the knob ridge, spur tips; soft, single, sized by prominence.
4. **Texture** not picked from the shape.
5. **Finish:** route C's rills and breaching, kept.

**Seeds** vary positions within C3, its ring and C5, never the kinds. Each layer has its own stream.

**It reopens what "a form" is:** the build units become a line, a sweep, a placed shape and the texture. A line spans the Patch, so "a form gets only its box" can't hold.

**The case against:**
- Layer 1 is form 6's shape again: a seventh go, under a new process.
- The sweep can express C3, but a random draw looking like C3 is untested.
- Noise texture may lose C3's 100-300 m blotchiness (failure 20).
- C3's drainage is fully joined, and composition leaves hollows.
- Forms 1-5's passes don't carry over.
- One model isn't ruled out: it was stopped on a licence, not a result.

**The generator-layout card would need:**
- "A form gets only its box" redefined per line, sweep and shape.
- One stream per item.
- A written composition rule (what reads what; the texture reads no shape).
- No forces lookup.
- torch in the Seed ban only if test 16's stop is lifted.

## 4. Not run, and why

- **P1** (the fresh whole-Patch sketch): it builds form 6's shape, and ruling 39 stops form 6 tries.
- **Test 16, day 2** (varying the code by Seed): needs the author to judge day 1.
- **Test 15:** try 3, day 2 and the smoothed-map idea (stopped after review 2's send-back, and day 2 needs a pass).
- **Refused tools:** none.
- **The look screen:** not run (see "Fault found").

## 5. Questions for the author

1. **Engine shape?** (a) feature-line layers: the generator-layout card is rewritten around lines, sweeps and placed shapes before it's built. (b) Keep route C and fix its coupling in place: the layout card stays as written, and the quilt pick and the toe-tied valley get their own cards. (c) Hold for a single model: nothing is built until test 16's licence is settled.
2. **Build the crest line (a P1-like sketch, a seventh go at form 6's shape)?** Yes: a new card tests layer 1 alone on Seeds 42/101/202/303, beside C3 and C5. No: the crest stays open, and any new engine is built without it for now.
3. **Test 15?** Close it: route A's lesson is extended to "inversion too". Re-check the solver: one card makes C3 hold under the solver first (smaller step, raw vs filled inversion), then re-reads try 1, within 3 tries. Test the smoothed map: a new test with a changed method.
4. **Test 16's licence?** Keep the stop: StyleDEM is out. Allow research use (only if the project is never sold) and ask the paper's author for a licence on the weights: test 16 runs steps 2-3.
5. **The taste-file fault below?** Fix it on a card: the look screen runs again on later reviews. Leave it: reviewers keep running without the screen, and you see every try.

## Fault found (outside this run; not fixed)

`brief.py review --taste Resources/Docs/taste.md` refuses with "taste file names a missing picture: seed42_*_C3_X_Y.jpg". The Notes line in `taste.md` names the row 1 pictures with a wildcard, and the tool treats it as a path. Both real files exist in `D:/clean-vs-harness-sealed/`. So the four reviews ran without the taste record. Test 16 had no terrain to screen; test 15 did.

## Ledger row (proposal only; the ledger wasn't touched)

| P19 | The comparison step's engine-shape decision: feature-line layers (recommended), route C fixed in place, or a single model; plus closing or re-checking test 15 and test 16's licence stop | Proposed | comparison step (2026-12-11) | generator-layout card |

## Log

- The brief check passed with one flag, kept on purpose: q-e494b1 is quoted as a fragment so the briefs don't carry the start-prompt path. Its reviewer's four faults were fixed before launch.
- The subagents were fresh-context `general-purpose` agents, not the clean review environment (`C:\claude-clean`), which ledger D3 limits to reviewing the harness. They still loaded the project's `CLAUDE.md`, hooks and memory. Each brief held only its own ticket's facts.
- Builders ran on opus; all reviewers on sonnet.
- The dead-code trace's first run (with `sys.setprofile`) timed out at 15 minutes; the second ran in 28 s.
- `.gitignore`: `ext/` folders and `*.npz` arrays under `.scratch/comparison-step/` stay local. The arrays (47 MB) aren't LFS-tracked and can be regenerated.
