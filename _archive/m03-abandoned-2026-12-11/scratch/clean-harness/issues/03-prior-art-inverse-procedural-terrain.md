# Prior art inverse procedural terrain

Type: research (follow-up relabelled as test work: tickets 15, 16)
Status: closed
Blocked by: none

## Question

What published methods recover a procedural model, its structure and parameters, from a real heightfield (inverse procedural modelling, example-based terrain synthesis, terrain from sketches or DEMs, parameter fitting)? What does each need as input, and how does each measure the fit?

Search fresh first, then check `Resources/Docs/Research/` for overlap and say where existing research was wrong or incomplete (e.g. `m02-...--terrain-generation-techniques.md`, `m03-...--procgen-relief-methods.md`). Save as a research doc in `Resources/Docs/Research/` that opens with a ~10-line plain summary. Each finding names the visible feature it explains. Include methods that make reverse engineering unnecessary (using the DEM or C3 itself directly), and any that would make route C obsolete. Budget: one session; stop and report at the limit. AFK.

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08: claim reset. It was claimed at charting (14:24) and produced no doc or branch. It now runs in the clean environment: `C:\clean-review\START-03.md`.
- 2026-12-08: first version failed review (`C:\clean-review\out\03-review.md`): its top candidate was route A again, unacknowledged, and it lacked the Delete-column and six-causes checks. Revised in a clean session per `START-03-fix.md`; log in `out\03-fix-log.md`, summary in `out\03-report.md`.
- 2026-12-08: **waiting on audit.** A different clean session checks the fixes: `C:\clean-review\START-03-audit.md`, output `out\03-audit.md`. The ticket closes only if it passes; if it fails, fix and audit again.
- 2026-12-08: **audit failed** (`C:\clean-review\out\03-audit.md`). Most fixes held. Must fix: (1) the Keep for macro forms 1-5 ignores the stamping evidence (`06-clean-rules-experiment.md:38`, `m03-lessons.md:18`, `map.md:21`), which is the very question ticket 04 asks; (2) the six-causes check says causes 3 and 4 are fixed, but both Deletes remove parts that are already gone, every live layer is a Keep, and the Keeps rest on the project's own gate (cause 1). Fix round 2: `C:\clean-review\START-03-fix2.md`.
- 2026-12-08: **no second audit** (author, verbatim: "I'd happily run the fix again if the brief is verified to contain all items without drifting or dropping any. that should be enough without the seperate audit"). The fix2 brief was checked against `03-audit.md` item by item, by its writer and by a fresh reviewer. The ticket closes on round 2's fix log in `out\03-fix-log.md`.
- 2026-12-08: **closed without a passing audit.** This is an exception to the map's structural check ("a different clean session audits it before the ticket closes"). The audit was run (`out\03-audit.md`, failed on 2 must-fix items) and round 2 answered every item; the fix log's "Round 2" table gives each one with doc line numbers. No session checked round 2 against the audit. The report's step 2 ("audit before closing") was skipped for this reason.

## Answer (2026-12-08)

Doc: [clean-harness-2026-12-08--inverse-procedural-terrain.md](../../../Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md), a byte-identical copy of round 2 (`C:\clean-review\out\03-inverse-procedural-terrain.md`). The doc cites the map as `map/map.md` and tickets as `map/issues/...`; in the repo those are `.scratch/clean-harness/map.md` and `.scratch/clean-harness/issues/...`.

- The closest published answer, Schott 2023 uplift inversion, is route A again with a measured K. It may supply the missing hardness pattern, but not cliffs, tors, deposits, proof that C3 is at steady state, or Seed variation.
- Fitting a whole erosion model pins few dials (Barnhart 2020); the project's own 72 Landlab runs stalled at 7 of 11 statistics.
- Statistic-based fit scores (umami) shouldn't judge: route B's score ranked a known-bad field above real terrain.
- StyleDEM could replace the macro layer and the quilt as one model; untested on cuestas.
- Route C layers (doc's table, lines 161-176):
  - **Keep, as the reference:** the passed shapes of macro forms 1-5.
  - **Open, handed to ticket 04:** the method of stamping forms onto shared layers.
  - **Keep, with Change open:** the quilt's local pick, which still re-picks inside about 750 m-1.5 km.
  - **Keep:** the finishing step's rills and pit breaching. Its 4 m upsample is Open.
  - **Change:** crest and summit (form 6), with the method Open.
  - **Delete:** the hardness stages and the separate slope cap. Both were already gone, so the Deletes remove nothing live in route C.
  - **Open:** the quilt texture level, thermal creep and the joint stage.
- Every Keep rests on the project's own visual gate, which is part of the process under review (doc's six-causes check, cause 1). The record supports the Keeps, but they are not independent evidence.
- Follow-up, relabelled as test work: tickets [15](15-uplift-inversion-test.md) (uplift inversion) and [16](16-styledem-test.md) (StyleDEM), both feeding 04. The author picks whether either runs.

Still open in the doc:
- The opening summary runs about 12-14 lines; the brief asked for about 10.
- No web citation was re-fetched in either revision.
- NEXT.md from the clean environment was not mirrored into the repo.
