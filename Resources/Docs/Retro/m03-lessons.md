# M03 lessons: what worked, what failed

What M03 tried, one line each, so successes are kept and failures are not retried blind. It replaces the old run data in `Tools/data/` as the record.
From the independent audit of the 2026-12-08 retro (`m03-2026-12-08/05-audit.md` §7, the corrected list; don't use the lists in reviews 01-04).
What works today: route C (Seeded macro + DEM quilt, `Tools/relief/`). Forms 1-5 pass. Form 6 (summit and crest) is stuck after rulings 35-38.
The common thread (failures 14, 29, 30, 33): rules were treated as fixed. When a rule blocks progress, say so and ask for its exit. Don't log it as a tool limit.

## What worked

Claims the audit confirmed or did not dispute (02-handoffs.md, checked by 05-audit.md).

1. **Route C, a hybrid of Seeded macro and DEM quilt** (the author's ask, 11-23): forms 1-5, E1 and the local quilt pick pass.
2. **A fresh opus visual gate** (20 m block-mean hillshade, blurred vs blurred): it decided every pass from 11-30 on, and no later run reversed it. It went against the data gate in 6 of the 8 disagreements, and the data won once (E1 m2 try 2).
3. **The builder never grades its own test:** fresh reviewers failed L1 try 1, A2, W1 and the export contract, and caught the data gate's flipped pit y and the 101 bar.
4. **Cause check first:** it found real causes (the blur ate the tongues, gully fade made pits, cell-snapped crest x made the ladder, `_crest_shift` moved every row).
5. **One landform per run, plus locality tests:** earlier forms held while later ones changed. The f6 change maps are blank south of y 2300-2800.
6. **Soft, single, Seed-placed shapes** (E1 m2, form 3 m3, the E2 teardrop): they fixed every form that passed.
7. **Local add-ons pass fast** (the 2a creek, the E2 hill, the quilt): 1-2 tries. Forms that reshape shared ground (dip slope, west edge, SE range, crest) take 4-7.
8. **Data gate locality checks** caught form 4 try 1's Patch-wide re-pick, which the picture missed.
9. **Resuming the same builder across tries** kept its context.
10. **The cost:** two fresh gates per try used up the weekly limit and paused form 6 for 4 days. Gating, not generation, is the slow stage.

## What failed

1. **Landlab forward sim:** 12 rounds with a placeholder K gave no tors, cliffs or branching valleys. Don't retry without a real K.
2. **Custom erosion and direct or traced ridges:** neither reached author sign-off. Their code survives only as helpers that live modules import.
3. **Hand-pinned generator with fix chain 1-14:** piling dials on map-pinned shapes; fixes 2, 3 and 10 stalled. Map pins are now banned (guardrail 1).
4. **Schema-row tuning loop (`tune/`, 11-19):** FAIL rows went 18 → 11 → 15 over 13 iterations. That is a noisy optimum, not convergence.
5. **Route B score plus auto search:** the score ranked a known-bad field above real windows (margin −1.21). Don't build a search on it.
6. **Landlab hardness stages 1 and 4:** flat-top artefact.
7. **Hillshade fault finder:** 6 of 10 faults real, stalled twice. The vision reviewer (9 of 10) survives as `gate_sheet` plus a fresh reviewer.
8. **Box-median statistics and the profile band as a pass:** they matched while the picture was wrong. A plain ridge passes the profile band.
9. **Dial sweeps on one landform (A2):** rows trade places and `5b_bow` never passed. The picture closed it, not the sweep.
10. **Batching forms (round 5 changed six at once):** no one could tell which change hurt. Hence one landform per run.
11. **Seed 42 phase:** the 11-30 census found Seed 42 best and 101 and 202 with none close. The direction is plausible; the size is `unverified`.
12. **H1 outlier room:** the numbers said better; the author's eye saw no change.
13. **W1 west shoulder:** 6 tries, and the quilt re-pick moved the crest. Parked; resume from the try 6 patch.
14. **Frozen quilt plus pick-old patches:** the texture described ground that no longer existed. The cause was known 11-28, but the freeze's sign-off exit wasn't used until the author forced it on 12-02.
15. **Global quilt pick:** a macro change moved detail by up to 85 m across the Patch. The local pick cut the reach to about 1.5 km, but still re-picks inside it.
16. **Periodic or row-wise shapes** (combs, ribs, ladders, E-W bars) keep coming back. Soft, single, Seed-placed shapes fixed every form that passed.
17. **E1 method 1 (an evenly spaced spur field):** long E-W bands, with edits reaching far outside the box.
18. **E1 method 2 try 1:** narrow tongues vanish under the 120 m blur, so add height after the blur.
19. **Form 3 gully field and analytic V cuts:** ribs, then grooves, then slashes. Changing dials swaps one fault for another.
20. **Form 3 valley-keyed quilt pick:** under 1 % texture change. C3's blotchiness is shape at 100-300 m.
21. **Form 4 gully fade and carried detail:** closed basins up to 45 m deep, and E-W streaks.
22. **Form 5 height above floor:** one dial can't fit every Seed. Prominence above the col works.
23. **Form 6 attempts:** the per-row crest shift, crest as the face's lip, the radial dome and the ringed mesa all failed (rulings 35-38). The author's dropped "crest breaks into multiple peaks" ruling applies here.
24. **Regional D3 rows as pass/fail:** `block_tilt` flips from 12.2 to 16.8 on a 1° bearing shift.
25. **D4 bands as a judge:** they passed hummocks as spurs and passed the form 6 ring wall 12/12. Use them as diagnostics only.
26. **D5's first version (linear detrend)** was blind to the comb, and a reviewer caught it.
27. **Builder-written form tests** were weak twice: one counted 5 m as a cut, and a macro-only east test missed the export re-pick.
28. **Measures re-based after results** (D4 ±30 %, outside zone 900 m → 1.5 km, the form 6 locality): the gate drifts toward the run.
29. **The 60 KB image hook** forced 300 px gate sheets, about 13 m per pixel, so reviewers can't see under about 10-15 m. Agents logged it as a tool limit and never raised it.
30. **Standing rulings pruned during a move** can drop a live instruction (the crest-peaks ruling).
31. **The 15-image cap and "never guess" (Autopsy):** the AI looked less and asked more.
32. **The GeminiReview snapshot** (11-23 pure-seed generator): 8-10 of 21 rows per Seed. Hypsometry read 1.77 on every Seed, so that measure is suspect (`unverified`).
33. **Trusting rule text as fixed:** three of the costs above lasted until the author stepped in. None of the reviews or handoffs flagged a stale rule unprompted.
34. **Handoffs summarise only the last task:** the 12-08 handoff dropped the open clean-rules experiment, and the next session proposed its own version from memory, drifting from the advice in 6 places (`m03-2026-12-08/06-clean-rules-experiment.md`). Before proposing, read the earlier session's own words, not just the handoff.
