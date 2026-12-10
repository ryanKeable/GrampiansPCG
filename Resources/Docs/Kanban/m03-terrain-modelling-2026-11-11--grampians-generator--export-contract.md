---
id: "m03-terrain-modelling-2026-11-11--grampians-generator--export-contract"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--grampians-generator"
dueDate: null
created: "2026-11-28T00:00:00.000Z"
modified: "2026-11-28T00:00:00.000Z"
completedAt: null
labels: ["m03"]
order: "b22"
---
# Export contract, tracked importer, mirror marker (audit rank 5)

> Parent card archived 2026-12-11 (ticket 20): `Resources/Docs/_archive/kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`. Its standing rulings are there. The `epic:` id names that archived card.

**Standing author rulings** (copied unchanged from `_archive/handoff/m03-handoff-2026-11-28.md`):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "yes and please add this context to the global calude rules" (2026-11-23)
>
> "Be guided by c3 - don't hard code values" (2026-11-24)
>
> "Keep c3 at 10m for the reference. If ours should be more noisy because of actual hydration tests then so be it." (2026-11-24)
>
> "We still need to make sure our crest is breaking up into multiple peaks like c3 and that that enforces the ranges, gullies and other features of the slopes" (2026-11-24)
>
> "A full revert probably isnt ideal as we may lose beneficial improvements. sounds like it needs further analysis to understand what the changes are doing well and what they arnet" (2026-11-25)
>
> "this is critical if it underpins the terrain generation and has flow on effects on other algorithms." (2026-11-25, on the west landform)

Author's last message (verbatim): "handoff and spawn a new autonomous session" (2026-11-28).

## Design (2026-11-28)
Source: structure audit finding 15, rank 5. No author gate. The PNG bytes must not change.
1. One `CONTRACT` in `relief/generator.py` (or `relief/contract.py`): orientation, Z encoding, cell size, registration, mask channels, north axis. `export` writes it into `heightfield.json`; ARCHITECTURE §6 points to it.
2. `texture_patch_coverage_cm`: 4004 m (n × cell) or 4000 m ((n−1) × cell). Settle it from the spike evidence, or mark it `unverified` and name the readback that settles it.
3. Importer tracked under `Tools/unreal/` (it is a copy of the gitignored `data/spike_heightfield/place_heightfield.py`).
4. An asymmetric L-marker test export, plus a pytest. Then an in-editor top-view check: where the L must appear, and how a mirror shows.
5. Byte check: sha256 of the three Seed 42 PNGs before and after (`relief_out/rank5_before`, `rank5_after`).
6. A fresh reviewer checks steps 1–5.

Split: built by one sonnet subagent while A2 waits for sign-off. Its files don't overlap A2, which changes dials only on the command line.

## Build notes (2026-11-28)
- Added `Tools/relief/contract.py` (`CONTRACT`, `marker_mask`, `write_marker_export`), `relief/tests/test_contract.py`, and `Tools/unreal/` (`place_heightfield.py`, `readback_heightfield.py`, `make_heightfield.py`, README), copied from the gitignored spike folder.
- `generator.export` writes the contract into `heightfield.json` as `contract`. It is now the only copy: the top-level `png_value`, `row0` and `masks` keys are gone, and nothing reads them (reviewer checked). ARCHITECTURE §6 points to it and holds the on-screen mirror check.
- Coverage: n × cell (4004 m) is right. The spike Run 1 read 955 cm off at 400000 cm, and within 0.1 cm at 402000 cm (201 px = pixel registration). At 1001 px it is `unverified`; the settling check is a 1001 px ramp field, read back at the edges to 1 cm.
- Mirror: north = +Y under a left-handed engine is probably a mirror image (`unverified`). The L marker is a 400 m arm north and a 200 m foot east at (1000 m, 3500 m). In the top view with +X right, an upright L passes. **Open author decision** at import: flip rows on export (changes PNG bytes), patch Y scale −1 (`unverified`), or accept.
- Checks: Seed 42 PNG sha256 match across `l1_try3`, `rank5_before`, `rank5_after` and `rank5_after2` (f2da3b…, ac9e8f…, 2cade9…). `pytest relief/tests/test_contract.py relief/tests/test_phase1.py`: 10 passed.
- Review: `_archive/handoff/m03-review-2026-11-28-export-contract.md`. It failed step 4 on the first pass; after the fixes it is **PASS WITH CONDITIONS**. Still open (low): `readback_heightfield.py` holds only the 5 spike points, and `make_heightfield.py` at N=1001 would overwrite the 201 px spike files. Every in-editor step is `unverified`.
