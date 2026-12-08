# Prior art inverse procedural terrain

Type: research
Status: open
Blocked by: none

## Question

What published methods recover a procedural model, its structure and parameters, from a real heightfield (inverse procedural modelling, example-based terrain synthesis, terrain from sketches or DEMs, parameter fitting)? What does each need as input, and how does each measure the fit?

Search fresh first, then check `Resources/Docs/Research/` for overlap and say where existing research was wrong or incomplete (e.g. `m02-...--terrain-generation-techniques.md`, `m03-...--procgen-relief-methods.md`). Save as a research doc in `Resources/Docs/Research/` that opens with a ~10-line plain summary. Each finding names the visible feature it explains. Include methods that make reverse engineering unnecessary (using the DEM or C3 itself directly), and any that would make route C obsolete. Budget: one session; stop and report at the limit. AFK.

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08: claim reset. It was claimed at charting (14:24) and produced no doc or branch. It now runs in the clean environment: `C:\clean-review\START-03.md`.
- 2026-12-08: first version failed review (`C:\clean-review\out\03-review.md`): its top candidate was route A again, unacknowledged, and it lacked the Delete-column and six-causes checks. Revised in a clean session per `START-03-fix.md`; log in `out\03-fix-log.md`, summary in `out\03-report.md`.
- 2026-12-08: **waiting on audit.** A different clean session checks the fixes: `C:\clean-review\START-03-audit.md`, output `out\03-audit.md`. The ticket closes only if it passes; if it fails, fix and audit again.
- 2026-12-08: **audit failed** (`C:\clean-review\out\03-audit.md`). Most fixes held. Must fix: (1) the Keep for macro forms 1-5 ignores the stamping evidence (`06-clean-rules-experiment.md:38`, `m03-lessons.md:18`, `map.md:21`), which is the very question ticket 04 asks; (2) the six-causes check says causes 3 and 4 are fixed, but both Deletes remove parts that are already gone, every live layer is a Keep, and the Keeps rest on the project's own gate (cause 1). Fix round 2: `C:\clean-review\START-03-fix2.md`; then a fresh clean session runs `START-03-audit2.md`, output `out\03-audit2.md`.

## Answer (pending audit)

> **Contested by the audit:** the "Keep macro forms 1-5" line below, and the claim that the Deletes act on route C. Don't cite them until audit 2 passes.

Doc: [clean-harness-2026-12-08--inverse-procedural-terrain.md](../../../Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md) (byte-identical copy of `C:\clean-review\out\03-inverse-procedural-terrain.md`; recopy if the audit forces changes).

- The closest published answer, Schott 2023 uplift inversion, is route A again with a measured K. It may supply the missing hardness pattern, but not cliffs, tors, deposits, proof that C3 is at steady state, or Seed variation.
- Fitting a whole erosion model pins few dials (Barnhart 2020); the project's own 72 Landlab runs stalled at 7 of 11 statistics.
- Statistic-based fit scores (umami) shouldn't judge: route B's score ranked a known-bad field above real terrain.
- StyleDEM could replace the macro layer and the quilt as one model; untested on cuestas.
- Route C layers: Keep macro forms 1-5, the quilt's local pick, the finishing step. Change crest and summit (form 6). Delete the hardness stages and the separate slope cap. Open: quilt texture level, thermal creep, joints.
- Follow-up relabelled as test work: proposed tickets 15 (uplift inversion) and 16 (StyleDEM), both feeding 04. The author picks whether either runs.
