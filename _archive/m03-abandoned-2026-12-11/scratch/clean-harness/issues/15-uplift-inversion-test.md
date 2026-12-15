# Uplift inversion test (route A with a measured K)

Type: test
Status: moved to the comparison step card `Resources/Docs/Kanban/backlog-comparison-step-2026-12-11.md` when the map closed (2026-12-11); still proposed, the author picks whether it runs
Blocked by: none (03 closed 2026-12-08 on its round-2 fix log, without a second audit)
Feeds: the comparison step (02 Q5b, 2026-12-09; was 04)

## Question

Can a U/K map inverted from C3, run forward through stream power from a nearly flat start, bring back C3's branching dip-slope valleys and crest line without a flat-topped cuesta? Route A failed without a real K ("Don't retry without a real K", `Retro/m03-lessons.md:25`); this is the retry with a measured one. Method and risks: 03's doc, method 1 and Pointers (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`).

## First one-day test and stop rule

1. Run chi on C3's dip-slope streams. If the χ-z lines are far from straight, C3 is not near steady state: **stop**, and record that the inversion has no sound basis here.
2. If they are straight, invert C3 into a U/K map at 10 m (Schott's code if its release includes the inversion, otherwise from the steady-state law), run forward from a nearly flat start, and compare hillshades with C3.
3. **Pass:** branching dip-slope valleys and the crest line come back, with no flat top on the cuesta. **Fail:** route A's lesson stands; stop.

Only a pass earns a second day: vary the map from a Seed.

Judged by the picture: the fresh visual gate, 20 m block-mean hillshade, blurred against blurred (`Retro/m03-lessons.md:13`), with 13's judging (a fresh reviewer, then the author), beside C3 and C5 (02 Q3).

Unverified: the inversion method (Schott 2023's full text was not read), steady state at C3, and whether the solver works at 10 m.

**Runs in the clean review environment** (map Notes). It needs the reference DEM and a fresh work folder; ignore the current code.
