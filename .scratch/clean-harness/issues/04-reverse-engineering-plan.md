# Reverse engineering plan

Type: grilling
Status: open
Blocked by: 02, 03, 13

## Question

Assuming C3 and its neighbours were built with procedural generation, what is the plan to reverse-engineer them? Whether to fit the whole field at once or feature by feature (the current route stamps forms on layers; say if that should continue), and in what order; which model families to try; how a fit is judged (using 02's and 13's answers); and what would show the assumption is wrong? Start with the cheapest experiment that could prove the assumption wrong, with a budget and a stop rule.

Ignore the current code. Inputs: 02's answer, 03's research doc, the reference DEM. Comparing with the current engine is out of scope (see the map).

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08 (from 03's revision): 03 proposes two test tickets as candidate model families, 15 (uplift inversion, a layered engine) and 16 (StyleDEM, a single model). They feed 04 but don't block it; the author picks whether either runs.
- 2026-12-08 (from 13's closing): A fit is judged by the author's eye on highlighted pictures, not by 02's measures, after a fresh reviewer has checked the form's reading of C3.
