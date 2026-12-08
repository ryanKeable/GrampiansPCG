# Reverse engineering plan

Type: grilling
Status: open
Blocked by: 02, 03, 13

## Question

Assuming C3 and its neighbours were built with procedural generation, what is the plan to reverse-engineer them? Whether to fit the whole field at once or feature by feature (the current route stamps forms on layers; say if that should continue), and in what order; which model families to try; how a fit is judged (using 02's and 13's answers); and what would show the assumption is wrong? Start with the cheapest experiment that could prove the assumption wrong, with a budget and a stop rule.

**Handed over by 03: should forms keep being stamped onto shared layers?** 03's doc marks this method Open and does not decide it (doc line 164). Its evidence against the method:
- the author's "repeatedly applying stamped fixes on top of existing layers" (`Resources/Docs/Retro/m03-2026-12-08/06-clean-rules-experiment.md:38`);
- forms that reshape shared ground took 4-7 tries, against 1-2 for local add-ons (`Resources/Docs/Retro/m03-lessons.md:18`);
- "the form may fail as the generation engine may be set up wrong" (map Notes, `map.md:21`);
- this ticket's own Question above.
The only evidence for it is the passes at the project's own visual gate, and that gate is part of the process under review. The plan must answer this, with the experiment that would settle it.

Ignore the current code. Inputs: 02's answer, 03's research doc ([Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md](../../../Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md); its route C table, lines 161-176, and its Pointers section), the reference DEM, and **the passed shapes of forms 1-5 as the reference**. 03 keeps only those shapes, not the method that built them, and any method this plan picks must reach them. Comparing with the current engine is out of scope (see the map).

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08 (from 03's revision): 03 proposes two test tickets as candidate model families, 15 (uplift inversion, a layered engine) and 16 (StyleDEM, a single model). They feed 04 but don't block it; the author picks whether either runs.
- 2026-12-08 (from 13's closing): A fit is judged by the author's eye on highlighted pictures, not by 02's measures, after a fresh reviewer has checked the form's reading of C3.
