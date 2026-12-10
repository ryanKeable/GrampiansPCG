# M03: finish the reliefs and import Seed 42 into Unreal today (2026-11-25)

**Summary.**
- Goal for today: Seed 42 shown as Mesh Terrain in the editor, with the west back slope fixed (Form A).
- The author answered yes to all 10 grill questions (`m03-claims-review-2026-11-24.md` round 1). One answer conflicts with "the output improved dramatically yesterday": see **Open question** below.
- Shape work today is **Form A only**: A1, the steep top of the west back slope; then A2, the east face angle. Forms B–F wait until after the import.
- Import uses the route already verified on 2026-11-19 (Texture Patch modifier on a copy of the sample Mesh Terrain level; card `--heightfield-to-meshterrain`). An editor agent tests it on today's Seed 42 bundle **while** Form A runs, so re-importing the final terrain is just a re-run.
- Every judgement uses the new **profile-band picture**: C3's median profile with its spread, south, middle and north, with the Seed's curve on top. No shape claim without that picture or a number (rule Q1).
- Reordering note: ARCHITECTURE §6 put the Unreal gate after Phase 2 cleanup. The author has asked for the import today, so the import gate runs now on the Form A terrain and is re-run after Forms B–F.

**Standing author rulings** (copied unchanged):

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

**Author's last message (verbatim):** "We are close, the updates to architecture and the generators with the 4 seed structure yesterday improved the output dramatically. I will say yes to this and then generate a plan to finish the reliefs off. I want to import to Unreal today"

## Grill rulings (2026-11-25, all "yes" to the recommendation)

| # | Ruling |
|---|---|
| Q1 | Every shape claim sits next to a picture or a sourced number, or it is `unverified`. A lint script flags shape words without evidence. |
| Q2 | Landform targets are C3 profile bands (median and quartiles), not sentences. The picture is the test. |
| Q3 | Profile measures are reported per latitude third (south, middle, north), never as one window median. |
| Q4 | Glossary shape words get a measured definition and a C3 picture crop. |
| Q5 | Disproved claims get a `SUPERSEDED (2026-11-25)` stamp; history is not rewritten. |
| Q6 | The broken score comes off the sheets until `gen.score_test` passes. |
| Q7 | C3's measured face governs; the two-tier cliff rule is retired. The north two-step face is a north-only target. |
| Q8 | The range stays a cuesta. Form A gives the west back slope a steep top (C3: about 30° for 150–200 m, then 15–16°). |
| Q9 | **Replaced (2026-11-25):** no full revert. Author: "A full revert probably isnt ideal as we may lose beneficial improvements. sounds like it needs further analysis to understand what the changes are doing well and what they arnet". The reviewer tests each uncommitted change on its own and gives a keep, drop or keep-with-fix verdict for each; the kept set becomes the committed baseline for Form A. |
| Q10 | Gully warp: cause check (warp off, count closed rings) before any ruling. |

## Independent review outcome (2026-11-25): FAIL as written
Report: `m03-review-2026-11-25-finish-plan.md`. Changes to this plan, pending the author's ruling on the baseline:
- **Baseline:** commit the live diff with `FLANK_EASE_MIN = 1.0`, keeping every other change. With that: Part A 12/12 on all 4 Seeds, Part B 12/12/8/7, east drop at 300 m 124/146/108/142 (C3 154), peaks kept. Picture 3 shows the difference; at chat size it is small, so the numbers carry it.
- **A1 is a new named form, not dial tries.** Dials can't make a steep west top (best is `dip_slope_power` 2.5: 58→77 m at 300 m, C3 122). It needs design work and author sign-off (ARCH §2.1), so it moves after the import.
- **A1 re-framed (2026-11-25, `Explainers/m03-west-base-level.md`):** the root gap is a missing west lowland. The Seeds' west side stops on a raised floor 74–156 m above the east floor, while C3's west and east lows agree within 20 m. The author flagged it as critical; the order question goes to the author.
- **A1 targets per third:** C3's 0–200 m west slope is 22–28° in the north and middle and 19–21° in the south, not 30°.
- **Order:** baseline ruling → A2 as one dial run (face about 35–40°) → U1 with a mirror check (top-view marker) and a 40-point transect across the face → import → A1 design.
- **Guard:** Part B, the west ring count and the smoothness test, not "Part A 12/12" alone. The smoothness fail is a 35° mask artefact; changing the test waits for the reviewer and the author.
- **T1 crest pick:** use the top of the east face, not the row maximum (it jumps 300 m west on Seed 42's south third). T2 is deferred.

## Open question (superseded by Q9 and the review above)
Q9 said "revert to c41975e". The uncommitted `macro.py` is scarp try 3 plus Form 2 try 2, which gives the crest its chain of peaks (your 2026-11-24 ruling). If "improved dramatically yesterday" means the peaks, reverting removes them from today's import.
- (a) **Keep the live state:** commit it as today's baseline, noting the failing smoothness test, and build Form A on top. The peaks stay in the import.
- (b) **Revert as ruled:** Form A starts clean; the peaks come back as Form B after the import.
- Recommend (a), because today's goal is an import that looks like C3, and the peaks are part of that.

## Plan

```mermaid
flowchart LR
  subgraph W1["Wave 1 (parallel)"]
    T1["T1 profile-band picture<br/>(sonnet)"]
    T2["T2 language clean-up<br/>(sonnet)"]
    T3["T3 gully-warp cause check<br/>(haiku)"]
    U1["U1 import today's Seed 42<br/>(editor agent, sonnet)"]
  end
  T1 --> A1["A1 west back-slope top<br/>(main, up to 3 tries)"]
  A1 --> A2["A2 east face angle<br/>(main, up to 3 tries)"]
  A2 --> R["Fresh opus reviewer<br/>+ author picture"]
  R --> U2["U2 re-import final Seed 42<br/>+ Phase 3 checks"]
  U1 --> U2
```

Simplified: tests and the commit sit inside each box.

Split: T1, T2, T3 and U1 go to subagents (each owns disjoint files); Form A and the review stay here (coupled in `macro.py`, picture-judged).

| Task | Owns | Done when | Time |
|---|---|---|---|
| T1 profile bands | `Tools/relief/profile_bands.py`, `Tools/relief/tests/test_profile_bands.py` | For C3 + 4 Seeds, renders west and east median profiles per latitude third, with C3's quartile band shaded; prints the share of each Seed curve inside the band, 0–600 m each side. C3 against itself = 100 %; a flat plane fails | ~30 min |
| T2 language clean-up | `.claude/scripts/lint-claims.py`, the evidence rule in `CLAUDE.md`, `SUPERSEDED` stamps in the reconcile plan, the contour explainer and `elements.md`, glossary entries for the M03 shape words | Lint runs on the M03 docs and lists flagged lines; 7 stamps placed; glossary words carry a measure and a crop | ~45 min |
| T3 gully-warp check | nothing in the repo (runtime patch in scratch) | Closed 25 m rings west of the crest, Seed 42, warp on vs off, as a two-panel picture plus the counts | ~15 min |
| U1 import test | `mcp__unreal__*`, `Content/Patch/**` (new level via MCP) | Seed 42's current bundle (1001², 4 m) placed by the verified route; 5-point readback against `heightfield.json` within 1 m; base-mesh spacing read (open gap from the spike); one editor screenshot | ~45 min, needs the editor open and the unreal MCP connected |
| A1 west back-slope top | `Tools/relief/macro.py` | West 0–300 m curve inside C3's band in all three thirds on 42, and no worse on 101/202/303; Part A 12/12 | up to 3 tries × ~5 min |
| A2 east face angle | `Tools/relief/macro.py` | East 0–400 m curve inside C3's band (north two-step included); A1 still holds | up to 3 tries × ~5 min |
| Review | report in `Resources/Docs/Handoff/` | Fresh opus reviewer tries to disprove A1 and A2 from the code, criteria and raw outputs | ~20 min, background |
| U2 final import | as U1 | Re-run of U1 on the final bundle, plus the ARCHITECTURE §6 checks: orientation, Z-scale, cliff shading. The PCG flora check waits for M06 | ~30 min |

Each try ends with the profile-band picture and the heightmap-with-contours sheet sent within minutes. Stall rule: two tries with no visible change in the band picture means stop and report.

## Author decisions (2026-11-27, all "yes" to the recommendation)
Asked in one round with the pictures `m03-review-finish-plan-flank-ease-42.png`, `m03-west-base-sections.png`, `-lowest.png`, `-schematic.png`.

| # | Decision | Answer |
|---|---|---|
| D1 | Commit the live `macro.py` (scarp try 3 + Form 2 try 2) as the baseline, with `FLANK_EASE_MIN = 1.0` | "Yes, commit it" |
| D2 | West lowland is a skeleton landform; build it **before** the Unreal import | "Yes, before import" |
| D3 | Top-down tier sign-off; first the audit's byte-neutral tooling: rank 2, rank 1, rank 3, skeleton part of rank 4 | "Yes, all four first" |

## Build design (2026-11-27)

Split: rank 4 skeleton measures to a sonnet subagent (new files only); rank 1 run tool to a sonnet subagent after rank 2 lands (shares `generator.py`); baseline, ranks 2 and 3 and the west lowland here (coupled in `macro.py`, picture-judged).

| Step | Owns | Done when |
|---|---|---|
| B0 baseline | `macro.py` (`FLANK_EASE_MIN = 1.0`), commit | Committed; Seeds 42/101/202/303 rebuilt into `data/relief_out/baseline_d1`; their 12 PNG sha256 become the new byte baseline |
| R2 provenance | `requirements.txt` (numba 0.68.1, llvmlite 0.50.0), `generator.export` | `heightfield.json` gains `constants` (every upper-case module constant of macro, quilt, generator) and `git` (commit, sha256 of `git diff HEAD`); PNG sha256 equal to B0 |
| R4 skeleton measures | `relief/measures.py`, `relief/tests/test_measures.py` | One crest picker (`visual_audit.crest`, the tracked one, wrapped, not copied); `skeleton(z20)` gives per third: crest height median, lowest ground west and east, west-minus-east; C3 gives −1 / −18 / −11 m (explainer); Seed 42 macro gives about +156 / +117 / +84 m |
| R1 run tool | `relief/run.py`, `relief/tests/test_run.py`, `generator.main(..., out=)` | `python -m relief.run NAME --seeds 42 dial=v CONST=v` writes `data/relief_out/NAME/` (bundle, `run.json`, validation, visual audit, skeleton measures, whole-Patch contour pair vs C3 PNG); no args = default recipe = B0 bytes |
| R3 Skeleton hand-off | `macro.py`, `generator.hybrid_parts` (key rename) | Frozen dataclass `Skeleton` (crest_line, crest_height, saddles, base_east, base_west, dx, er; cropped, cell_m) from `macro.skeleton(r)`; `_structure` builds it; mask key `floor` → `valley_floor`; base_west equals today's plinth; PNG sha256 equal to B0 |
| Review T | report `Handoff/m03-review-2026-11-27-tooling.md` | Fresh opus reviewer tries to disprove byte-identity and the measure values from code and raw outputs |
| L1 west lowland | `macro.py`, recipe dial `west_base_offset_m` | One run, Seed 42; skeleton measure west-minus-east inside C3's 0 to −20 m in all three thirds; crest height per third unchanged within 10 m; deep basins (> 6 m) not more than B0; contour pair vs C3 sent within minutes; opus reviewer; author signs off the picture |

**L1 formula (tier 1 only).** West of the main crest the floor drops by `Dw = max(floor − (thal + west_base_offset_m), 0)`, eased in along the dip slope's own shape: drop = `Dw · (1 − (1 − w/wd)^dip_slope_power)` on the main cuesta (`k = 0`), full `Dw` farther west (`k ≥ 1`). At the crest the drop is 0, so crest heights and the east side do not move. The gully cap reads the lowered floor. `west_base_offset_m` default −10 m, fitted to C3's −1 / −18 / −11 m (Build notes). No new Seed stream (no randomness). Outlet: the lowland runs to the Patch's west edge and falls south with the thalweg grade, so the edge is the outlet; a creek is added only if the deep-basin count rises. The steep top (20–28°) is tier 2 and a later run.

## Logged decisions (author may overrule)
- 2026-11-27: rank 2's "move Form 2 constants into the recipe" is skipped: the `constants` block records them, and new dials would change the recipe's shape. Rank 4 covers the skeleton tier only; the other tiers' wrappers wait.
- ARCHITECTURE.md §5 item 2 (two-tier cliff) is marked retired per Q7.
- The cliff-mask check at 10 m vs the shipped 4 m (code review) is deferred: it changes a frozen audit and does not block the import.
- Not today: Forms B–F, the smoothness-test baseline, the score fix, archiving round-3 code, the minor code-review bugs.
- `unverified`: whether the verified import route keeps 4 m detail on the scaled base mesh. U1 measures it before the final import depends on it.
