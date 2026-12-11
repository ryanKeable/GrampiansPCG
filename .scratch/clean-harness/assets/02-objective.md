# 02: Objective and measures (answer)

Clean review session, 2026-12-08 to 12-09. Method: blind draft (`out/02-draft.md`), compare with the harness (`out/02-differences.md`), then a grilling of the author (`out/02-answers.md`). DEM checks are in `out/02-dem-check/`: scripts and their output, 20 m block mean of the 10 m DEM. Positions are in Patch metres from C3's SW corner.

## Summary

- **Product** (author, Q1): a generator of new 4×4 km Patches of C3's kind of country. Each Seed gives a new Patch of the same place, not a copy of C3. Seeds **42/101/202/303** ship as the prototype that shows the generation works (Q4). The phrase "seeded heightfield generator" is dropped: the heightfield is only the output format.
- **A Seed keeps the arrangement and the kinds of landform, and moves positions** (Q2 option b) within the spread seen in C3, the ring and C5. The generator's job ends at the large form. Sharper cliffs and peaks, a deeper creek or more gullies may be added in Unreal (Q2; `unverified`, since nothing has tested those edits).
- **Reference** (Q3): C3, plus the ring of neighbouring cells where they shape C3, **plus C5**, the same ridge 8 km north. Every comparison picture shows **C3 and C5**. C2, C4 and C6 are diagnostic context only. The whole range is out.
- **The "keeps" list was corrected on the DEM** (Q6). The author caught that the "flat floor" is a valley pitching south whose sides meet at an S-shaped creek. A check of every item found two more errors in kind (the "rounded hill" and the "west lowland"). From now on, the fresh reviewer checks the list against the DEM before the author's go-ahead.
- **04 gets the objective only** (Q5, author's ruling). The prototypes, the hypothesis and "tools that work in concert, unpacked and reapplied" (Q7) go to a later **comparison step**: 04's independent plan against the current engine against the prototypes.
- **Three prototypes are named, none run now:** P1, a fresh top-down whole-Patch sketch, about 1 day; P2, StyleDEM (ticket 16), about 1 day plus a licence check; P3, uplift inversion (ticket 15), about 1 day with chi first.
- **Numbers only diagnose.** The candidate list below has no thresholds; the engine effort chooses from it. Try budget proposed: **3 gated tries per method**, with runs recorded as well.

## The objective (what 04 is handed)

**Product.** A generator of new 4×4 km Patches of C3's kind of country. The output is a heightfield for Unreal Mesh Terrain. The prototype ships Seeds 42, 101, 202 and 303.

**Every Seed keeps** these kinds of landform, in this order from west to east (wording corrected on the DEM, Q6):
- A **dip slope** falling west to about the valley's level at or past the west edge. A narrow level strip appears only where the crest is low (south). DEM: the west edge is 306-391 m, within about 20 m of the creek's height in every row.
- **Dip-slope valleys** that are irregularly spaced, splayed and of varied length, heading below the crest's peaks (crest-peaks ruling).
- **One cuesta**, N to NNE, leaving both the north and south edges. Its **crest breaks into several peaks and saddles**, with the summit near the north end. DEM: saddles at y≈500 (477 m), y≈700-1100 (about 500-535 m) and y≈2100 (573 m); summit 913 m at (1330, 3440).
- An **east cliff**, tall the full length and tallest in the north. DEM: it drops 114-199 m within 400 m in the south and 204-296 m in the north.
- An **apron** at the cliff foot that widens and steepens northward. DEM: about 7° over about 540 m in the south; about 13° over about 1,360 m in the north.
- A **valley pitching south between the apron and the east rise, its two sides meeting at one S-shaped creek.** The creek follows the apron foot in the south, swings NE across the valley in the middle, and runs NNE near the east side in the north. The low ground is a few hundred metres of nearly level ground in the south and narrows to little more than the creek in the north. DEM: the low line runs x 1880 → 1740 → 2240 → 2620 → 2900 → 3140 going north, falling 372 → 318 m, about 15 m/km; the cross-section at y 2800 is 514/446/393/**359**/370/389 m.
- **One short ridge** rising NE out of the valley's east side to a steep-nosed knob, tied by a col to the east range. DEM: an 8° tail climbing 375 → 492 m over about 800 m, with steep NE and NW faces; the col is about 442 m.
- A gentle **east rise** (2-3°) toward a **range off the Patch**, which shows only its spur tips at the SE corner.
- No evenly spaced or parallel repeats, no stamped edges, and clean, drained contours.

**A Seed varies**, within the spread in C3, the ring and C5:
- where the crest runs and bends, and where its peaks, saddles and summit sit;
- the creek's bends and the valley's width;
- the valleys' spacing, splay and length;
- where the short ridge sits;
- which spur tips enter.

**Where the generator's job ends:** the large form and the arrangement. Sharpness can come from Unreal (Q2; `unverified`).

**Reference:** C3, plus the ring where it shapes C3 (V §1's rule: a structure from a neighbouring cell is built off the Patch, and the Patch shows only its part), plus C5.

## How output is compared

13 already decided who looks and when. This adds what they look against:
- **Every picture the author sees sets C3 and C5 beside the Seeds** (Q3), blurred against blurred at 20 m (the author's 11-30 ruling), plain and highlighted, with the contour pair. The ring picture sits beside C3 so the edges can be read.
- **Judge the arrangement and the kinds, not C3's positions** (Q2). The reading's ±200 m positions describe C3; they are not targets for a Seed. Per-form boxes at fixed positions (V §3) must follow each Seed's own layout.
- **The "keeps" list is itself a reading of C3.** The fresh reviewer checks it against the DEM before the author's go-ahead (Q6). This applies to `m03-c3-reading.md` shapes 4, 5, 6, 10 and 11, whose wording the DEM contradicts (table row R1).
- Numbers only diagnose. Only correctness blocks a claim (13).

## The prototypes (named, not run; held for the comparison step)

**Hypothesis** (the author's instinct, made disprovable): *a Seeded engine can give C3's arrangement, including a crest that breaks into several peaks, on most Seeds; form 6 failed because of how the old engine was set up, not because the form is out of reach.*

**What it tells 04: nothing, by design** (Q5, author's ruling). 04 makes an independent plan. These prototypes are evidence for the later comparison of 04's plan, the current engine and the prototypes.

| | What | Cost | Yes | No | Stop rule |
|---|---|---|---|---|---|
| **P1** fresh top-down sketch | A clean session in a blank folder, with no old code. It builds the whole Patch skeleton-first: crest polyline with peaks and saddles, base levels both sides, the S-creek valley, the off-Patch east range. Then one smooth profile, then real-DEM detail by a local pick. Seeds 42/101/202/303. | 1 session (about a day) and 1 author look | On ≥ 3 of 4 Seeds, beside C3 and C5 at 20 m, the author reads the "keeps" arrangement: the crest breaks into peaks, the summit isn't dropped on, and there are no ramps, stripes or seams. Sharpness doesn't count. A yes supports the instinct. | The stamped crest, ramps or stripes come back in a fresh engine. The limit is then hand-building this form, not the old set-up. | One session; at most 3 tries; stop after 2 tries with no visible change; no tuning to numbers. |
| **P2** StyleDEM (ticket 16) | Encode C3, decode it, then nudge the latent per Seed | Licence check, then about a day; needs a capable GPU | The cuesta asymmetry, cliff band, dip valleys and S-creek valley survive the round trip, and the nudged Seeds still read as C3's kind | The round trip loses the cuesta or cliff, or the training data (France) can't hold it | Stop at a licence block or a failed round trip |
| **P3** uplift inversion (ticket 15) | Chi on C3's dip-slope streams, then invert to a U/K map, then run forward from a near-flat start | About a day | Branching dip valleys and the crest line return with no flat top | χ-z far from straight (stop before inverting), or a flat-topped cuesta | Stop at either "no" |

Notes:
- P1 builds the crest and summit, which is form 6's shape. Ruling 39 stops form 6 tries "under the current process". P1 isn't that process, but the author should know it is a seventh go at that shape.
- A "no" from P1 doesn't fully disprove the instinct, because a fresh engine can be set up wrong too.
- **The comparison step also holds** "tools that work in concert, unpacked and reapplied" (Q1, Q7): find what made forms 1-5 work, and check whether 04's plan or a prototype reapplies it.

## Candidate diagnostics (the engine effort chooses; no thresholds)

| Diagnostic | Fault it helps find |
|---|---|
| Lowest ground on each side of the crest, per third | A raised west plinth: the skeleton base-level gap (`m03-west-base-level.md`) |
| Crest height along strike: peaks, saddles, prominence above the col | A flat top or mesa, a ring wall, a crest that doesn't break up (F23) |
| Valley low line: planform bends, long profile, cross-section shape per third | A straight trough, a flat floor where C3 has a V, drainage in the wrong direction (the Q6 error) |
| Closed pits after the generator's own breaching (C3 has 0-6) | Undrained basins; contours that aren't "clean" |
| Scale bands: std of z − blur at 20/60/120/240 m (D4) | Too smooth or too rough at a given scale. It passed hummocks as spurs (F25), so diagnostic only |
| Regularity: autocorrelation along the repeat direction, high-passed (D5) | Combs, ribs, ladders (F16). Its first version was blind (F26) |
| Directional spectrum or stripe check | E-W bars and grid stripes |
| Change map and locality reach | Patch-wide re-picks (W8, F15) |
| Slope and area share by facing, against-dip vs with-dip | Lost cuesta asymmetry. It is sensitive to bearing (F24) |
| Dip-valley count, spacing, splay and length | Evenly spaced parallel valleys |
| Chi-z linearity (stream-power routes only) | Whether the steady-state assumption holds (P3) |
| Geomorphon class shares | A wrong mix of landform types |
| Hypsometric integral | Height distribution. Suspect: it read 1.77 on every Seed (F32) |

## Try budget

**Proposed: 3 gated tries per method, with runs counted alongside.** A stall stays at 2 tries with no visible change (13).
- **Evidence:** in the record, every method that passed did so at gated try 1-3 of that method: E1 m2 try 3, 2a try 1, form 3 m3 at its first try (try 6 overall), form 4 m2 try 2, quilt try 1, form 5 try 2 (`Retro/m03-2026-12-08/02-handoffs.md` §1). Form 3's method 2 got 5 tries and never passed. Runs per form, the real cost, ran 3-12 (`05-audit.md`).
- **Weakness:** the methods ran under a 3-try rule, so few methods had a 4th try that could have passed. The evidence is partly shaped by the rule it supports.
- **Hand-off:** 05 may revisit it if 04 changes what a "try" is (one form, or a whole Patch). The author wasn't asked about this.

## Differences table (draft vs harness, updated by the answers)

Sources: A = `ARCHITECTURE.md`, V = `VALIDATION.md`, P = project CLAUDE.md, E = `elements.md`. The full case for and against each row is in `out/02-differences.md`.

| # | Current rule or assumption | Keep | Change | Delete | Call and evidence |
|---|---|:-:|:-:|:-:|---|
| H1 | Goal (V, 11-30): "tools that work in concert to generalise seeded replicatation the type of …" | | ✔ | | Product reworded (Q1). "Tools in concert" moves to the comparison pool (Q7). |
| H2 | Neighbours "where they influence c3"; off-Patch structures (V §1) | ✔ | | | Plus C5 (Q3). E1 spur tongues passed this way; author's 11-30 ruling |
| H3 | Three-layer pipeline with fixed ownership (A §1-2) as part of the objective | | | ✔ | From the objective. It is a *how*: comparison pool (Q5, Q7). Evidence: old-pick hack, quilt freeze (F13-F15), "stamped fixes" |
| H4 | "A layer may not fix another layer's faults" (A) | ✔ | | | An engine principle, for the comparison pool. `m03-generator-tiers.md`, `m03-west-base-level.md` |
| H5 | Per-form Seed ranges fixed in code (A §2.1) | | ✔ | | Evidence of what passed, not the objective. The objective's "varies" list replaces it (Q2) |
| H6 | Review Seeds 42/101/202 + 303, never linked to the shipped 42/1337/2026 | | ✔ | | The judged Seeds ship (Q4) |
| H7 | Rulings on the objective: "looks like C3 to the author", "way to fiddly", crest-peaks | ✔ | | | Built into the "keeps" and "varies" lists |
| H8 | Form box at C3's fixed position (V §3) | | ✔ | | Boxes follow each Seed's layout (Q2) |
| H9 | Export spec: 4 m, 1001², 16-bit; raw may be sharper | ✔ | | | Plus the Unreal sharpening assumption (Q2, `unverified`) |
| S1 | Elements E1-E9 are "the pass/fail list" (E l.15) | | | ✔ | C3 lacks E3, E4, E5 and E9. Checker loops failed (F4, F5, F8). Numbers don't judge (13). Attributes survive only as candidate diagnostics |
| S2 | C2-C6 define the natural variation band (`gate.json` A, D4) | | ✔ | | C5 joins the reference (Q3). C2, C4 and C6 are diagnostic context only. F24, F25, F28 |
| S3 | Every Seed reproduces every named shape of the reading (V §1, §3) | | ✔ | | Arrangement and kinds kept, positions vary (Q2). 11-28 ruling |
| S4 | "Approximate: a geology detail enters only if it changes a landform the author would see" (P l.12) | ✔ | | | Route A's invisible physics cost 12 rounds (F1). It doesn't ban mechanism routes (P3) |
| S5 | Macro has zero random noise under 250 m (A §2.1) | | | ✔ | From the objective; comparison pool. W6, F16 |
| S6 | The objective is built form by form (A §2.1, V) | | ✔ | | The objective is the whole Patch; "a form" is a build unit for 04 to decide |
| R1 | **The C3 reading is the checklist and is right** (V §1; `m03-c3-reading.md` shapes 4, 5, 6, 10, 11) | | ✔ | | Found in the grilling: the DEM contradicts the "flat floor", "creek on the west side", "rounded hill, steep east", "even 7-10° apron" and "~100 m cliff in the south". The fresh reviewer checks the reading and the "keeps" list against the DEM before the go-ahead (Q6). The builder still never edits it |

Count: 16 rows. Keep 5, Change 8, Delete 3. Two of the deletes (H3, S5) move content to the comparison pool rather than removing it: the "delete as X" pattern 13's audit flagged. The only outright delete is S1.

## The author's answers, word for word

**Q1. What is the product?** (Recommended: "a generator of new 4x4 km Patches of C3's kind of country"; drop "tools that work in concert". Against: only a few baked Seeds ship; layered tools built forms 1-5.)

> a generator of new Patches of C3's kind of country - is the right product
> we ship a few seeds to verify the generation works as a prototype
> if tools in concert was part of the process that produced the great results in 1-5 that shouldnt be dropped but unpacked and reapplied

**Q2. What does a Seed vary, and what must stay the same?** (Options: (a) fixed layout; (b) fixed arrangement, moving positions (recommended); (c) the arrangement varies too.)

> b with the assumption that we can further modify the landscape in Unreal to produce sharper cliffs/peaks, a deeper creek or additional gullies using Mesh Terrain operations such as boolean (this is an example)

**Q3. What is the reference?** (Recommended: C3 + ring where it shapes C3. Against: C5 as a second sample.)

> c3 + ring + c5 (comparision reliefs for my visual assesment would require both c3 and c5 going forward)

**Q4. Which Seeds are the product?** (Recommended: the judged Seeds. Against: overfitting to viewed Seeds.)

> Ship the judged Seeds (42/101/202/303)

**Q5. Which prototype runs first?** (P1 recommended, as input to 04.)

> why are we running a prototype now? what is the hypothesis we are trying to test?

> what exactly is ticket 04?

> that sounds like this answer from 02 would steer the plan for 04 - which it should not. 04 should be an independent assessment of it would reverse engineer, and what the reproducable steps of that plan might look like.
>
> We can than take that as evidence to compare against the current engine and these prototype candidates in order to ascertain what the best approach forward might be.
>
> reevaluate based on that consideration

**Q5b. The split (04 gets the objective only; the prototypes and hypothesis go to the comparison step). Name all three or only P1?**

> agree with the split, name all three
>
> what is the objective we are handing 04?

**Q6. Is this the objective?**

> - a flat floor running NNE and draining south, with its creek on the west side; Does this match the feature in c3? to me, the relief looks like  pitching valley meeting at an S shaped creek. am i wrong?

> yes - If this mistake was made, what other features are an incorrect assumption?

> OK

**Q7. "Tools that work in concert": to 04 or the comparison pool?** (Recommended: the comparison pool.)

> comp pool

## Effects on other tickets (for a repo session; nothing under `material/` was edited)

- **04:** hand it the objective above only.
  - Keep raw research readable.
  - Move 03's stamping verdict ("handed over by 03" block) and the "02's answer, 13's" judging inputs, apart from the objective, out of its text.
  - Its question "how a fit is judged (using 02's …)" now means: against the objective, by the author's eye on C3 and C5.
- **15, 16:** change "Feeds: 04" to "Feeds: the comparison step" (Q5b). Their judging line should name C3 and C5.
- **The comparison step** (the map's "first ticket of the next effort"): it now holds 04's plan, the current engine, P1-P3, the hypothesis, and "tools in concert, unpacked and reapplied". The map should say so.
- **13 / the reviewer:**
  - Check the C3 reading and the "keeps" list against the DEM before the go-ahead (row R1).
  - Add C5 to every author picture.
- **05:** the try budget above, if 04 changes what a try is.
- **10:** reconcile the M02 shipped Seeds (42/1337/2026) to 42/101/202/303.

## Check against the six causes (`peer-inputs-07.md` §3)

1. **Yardstick.**
   - The draft was blind to the harness files, but it took its picture of C3 from the reading, which was written inside the harness. Its errors went straight into my objective ("flat floor", "rounded hill", "west lowland").
   - **I didn't catch it; the author did.** That is this cause in a new form: a harness-made description of the target treated as ground truth. Fixed by checking the DEM directly, and by row R1.
2. **Credit without evidence.**
   - Keeps H4 and S4 rest on an explainer and on one route's failure, with no tested outcome.
   - The try-budget evidence was produced under the rule it supports (stated above).
   - The Unreal sharpening assumption has no test.
3. **Shielding.**
   - The reading was shielded until the author challenged it.
   - I kept the 20 m blur and the crest-peaks ruling because they are author rulings, and didn't test them.
   - I didn't check C5 against the "keeps" list.
4. **Adding vs deleting.**
   - 3 deletes, 2 of them "moved, not removed". Added: C5 in every picture, a DEM check of the reading, a prototype pool.
   - Deference: the author took my recommendation on Q1 (with an addition), Q2 (with an assumption), Q4 and Q7. They overrode me on Q3 (chose the case against), Q5 (rejected steering 04) and the floor reading.
   - Q4 and Q7 got short answers to questions that did give a case against.
5. **Ponytail:** not loaded in this environment.
6. **Written warning.**
   - I read the six causes before starting and still framed the prototype as an input that would steer 04, until the author stopped it (Q5). Prose didn't prevent it.
   - A different clean session audits this answer (`START-02-audit.md`).

## Not done

- No prototype was built or run.
- The Unreal Mesh Terrain edit assumption is untested.
- C5 was not checked against the "keeps" list.
- "Deepest valleys below the highest crest" was not measured.
- DEM checks used my own projection code. The summit lands at the reading's (1330, 3440), which checks the georeferencing to about one 10 m cell.

## Author rulings after the answer (2026-12-11, comparison step)

Recorded word for word; they change the "keeps" list above.

- [q-d63594] "5 doesn't have to be an S shaped creek, just can't be a linear creek." Item: the valley's creek may bend any way; it must not be straight.
- [q-d63594] "Organic drifts from the laws are acceptable as long as their organic drift is founded in acceptable geological rulea" (sic). A Seed may drift from the "keeps" list where a geological rule accounts for the drift.
- [q-0bebd9] "B it's the one thing we can check and evaluate- but it can be extended to the neighbours" (answering what counts as an acceptable geological rule: (a) a researched process, (b) real ground shows it, (c) either). A drift is accepted when real ground shows the same kind of thing: C3, C5, or C3's neighbours along the ridge, in the elevation data. This widens the "Reference" line above for drifts: C2, C4 and C6 are no longer diagnostic context only.
- [q-accd3c] "Actually c. This gives us two vectors as a compromise" (replaces q-0bebd9's choice of b; its extension to the neighbours stands). A drift is accepted when either real ground shows the same kind of thing (C3, C5 or the neighbours along the ridge), or a researched geological process accounts for it, with the research saved in `Resources/Docs/Research/` and naming the visible feature it explains.
