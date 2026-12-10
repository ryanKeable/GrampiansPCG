# StyleDEM test (single model)

Type: test
Status: moved to the comparison step card `Resources/Docs/Kanban/backlog-comparison-step-2026-12-11.md` when the map closed (2026-12-11); still proposed, the author picks whether it runs
Blocked by: none (03 closed 2026-12-08 on its round-2 fix log, without a second audit)
Feeds: the comparison step (02 Q5b, 2026-12-09; was 04)

## Question

Can a pretrained learned generator (StyleDEM 2023, 5 m model) encode C3 and decode it with the cuesta asymmetry, the cliff band and the dip-slope valleys intact? If so, one model could replace the macro layer and the quilt, and a Seed would be a point in its latent space. Method and risks: 03's doc, method 7 and Pointers (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`).

## First one-day test and stop rule

1. Check the code and model licences (data and code used must be free or open source, with the licence recorded). If they don't allow use: **stop**.
2. Encode C3 with the 5 m model, decode it, and compare hillshades with C3.
3. **Pass:** the cuesta asymmetry, the cliff band and the dip-slope valleys survive the round trip. **Fail:** stop.

Only a pass earns a second day: vary or style-mix the latents from a Seed, and check the result still reads as Grampians.

Judged by the picture: the fresh visual gate, 20 m block-mean hillshade, blurred against blurred (`Retro/m03-lessons.md:13`), with 13's judging (a fresh reviewer, then the author), beside C3 and C5 (02 Q3).

Main risk: it was trained on France and may never have seen cuestas. Licence unchecked.

**Runs in the clean review environment** (map Notes). It needs the reference DEM and a fresh work folder; ignore the current code.
