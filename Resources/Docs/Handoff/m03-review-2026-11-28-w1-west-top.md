# M03 review: W1 west crest shoulder, candidate `w1_try3` (2026-11-28)

**Verdict: FAIL** (criterion 5, tier 1 moved). The shoulder itself works: the middle third now has C3's steep top. But the crest and the east drop move far more than the fixed limits allow, and most of that comes from the macro change, not only from quilt noise.

- Criterion 1 passes. Middle drop at 100/200/300 m is 47/91/125 (bands 42-52 / 88-108 / 119-145).
- Criterion 2 passes. Middle slope 0-200 m is 24.4°, 300-600 m is 12.1°: a break of +12.3° (needs +5; C3 +9.5). It overshoots C3 because 300-600 m is too gentle (C3 16.6°).
- Criterion 3 passes in the export (north 40/87; bands 38-46 / 82-100). The macro alone gives 32/76, which would fail. The pass leans on quilt detail.
- Criterion 4 (south, reported): 34/71/95/119 m, break +15.1° (C3 +9.7°). The top now matches C3; below 300 m it is too gentle (4.5° vs 10.4°).
- **Criterion 5 fails.** South crest 511 → 485 m (-27, limit 5). East drop at 300 m: N +11.6, M +13.9, S -25.0 m (limit 3). Lowest west ground passes (all within 3.1 m).
- Criterion 5 on the macro alone also fails, narrowly: middle crest -5.0 m at 4 m cells (-6.9 at the export's 10 m), east drop M +4.5, S -4.1. The macro lowers ground up to 100 m east of the crest (lip) by up to 30 m.
- Criterion 6 passes as written: Part A 12/12, Part B 12/14, cliff band 100 m, no new audit fail. But strike (already failing) moved -8.4 → -14.5°, and Part B crest-height min fell 519 → 482 m.
- Criterion 7 passes: both pictures exist and include the try.
- Visible defect the measures miss: a near-flat step 700-800 m west in the middle third (2.4°), then a 17-19° drop below it. Part of it is in the macro (6° at 600-700 m).
- The guard test catches a missing or too-gentle top, and a crisp band that leaks east. It does **not** catch a broken total fall (tier 1) or a missing crisp band.

## Criteria (fixed on the card before the runs)

All numbers are my own, from `relief.measures.crest` (tracked crest) and `measures.seed_grid`, Seed 42, 20 m grid, row 0 = north. Drop = crest cell minus the cell N m due west, median over the lines in each third.

| # | Criterion | `w1_try3` | Result | Raw output |
|---|---|---|---|---|
| 1 | Middle drop 100/200/300 m: 42-52 / 88-108 / 119-145 | 47 / 91 / 125 | **pass** (91 is 3 m inside) | `w1_try3 middle drop 47/ 91/ 125/ 189` |
| 2 | Middle slope 0-200 m at least 5° over 300-600 m | 24.4° vs 12.1°, +12.3° | **pass** | `sl0-200 24.4 sl300-600 12.1 brk +12.3`; C3 `brk +9.5`, a2_final `+4.9` |
| 3 | North drop 100/200 m: 38-46 / 82-100 | 40 / 87 | **pass** (export only) | export `north drop 40/ 87`; macro alone at 4 m `32/ 76` (fail); macro at 10 m `32/ 74` |
| 4 | South reported | 34 / 71 / 95 / 119, break +15.1° | reported | C3 `35/ 73/ 109/ 164 brk +9.7`; a2_final `26/ 49/ 63/ 89 brk +8.6` |
| 5 | Skeleton crest and lowest west per third within 5 m of a2_final; east drop 300 m within 3 m | Crest N +4.4, M -4.3, **S -26.6**. Lowest west N -1.8, M -0.1, S -3.0. East drop **N +11.6, M +13.9, S -25.0** | **FAIL** | a2_final crest 784.2/668.0/511.2, east 173.6/140.3/122.7; w1_try3 crest 788.6/663.6/484.5, east 185.2/154.2/97.7 |
| 6 | Part A 12/12, Part B ≥ 12/14, cliff band 80-120, no audit row newly fails | A 12/12, B 12/14 (strike, against-dip fail as before), cliff 100, audit fails 5b and 7b as before | **pass as written** | `validation.json ['42']['gate']`; `visual_audit_result.md` diff |
| 7 | Contour pair and redrawn profile picture | `w1_try3/contours_vs_c3.png`, `Visuals/m03-w1-w1_try3-profiles.png` | **pass** | I read both (as ≤480 px JPEG copies) |

## Criterion 5: where the tier-1 change comes from

I rebuilt the quilted 10 m grid for both versions (HEAD `macro.py` in a scratch copy, and the working copy). They reproduce the exports: rebuilt south crest 511.7 and 484.0 vs exports 511.2 and 484.5. Then I put the **old** detail on the **new** macro, which removes the quilt's re-picking.

| South crest / east drop 300 m (N, M, S) | Crest S | East N | East M | East S |
|---|---|---|---|---|
| a2_final rebuilt (old macro + old detail) | 511.7 | 173.0 | 139.7 | 122.1 |
| new macro + old detail (macro change only) | 491.9 (**-19.8**) | 172.8 (-0.2) | 149.8 (**+10.1**) | 112.5 (**-9.6**) |
| w1_try3 rebuilt (new macro + re-picked detail) | 484.0 (-27.7) | 184.5 (+11.5) | 153.6 (+13.9) | 97.5 (-24.6) |
| macro alone, old → new, 10 m | 491.1 → 486.6 (-4.5) | 167.5 → 164.6 | 149.2 → 154.5 | 111.0 → 107.9 |

So:
- **The macro change causes most of the south crest drop (-20 of -28 m).** On a2_final the tracked south crest sat on detail high ground just west of the macro crest. The shoulder lowers exactly that ground (macro, 4 m cells, median per line: -6.5 m at the crest, -15.5 m 40 m west, -29 m 100 m west). The re-pick adds about -8 m.
- **East drop: north is all re-pick; middle is mostly macro (+10 of +14); south is split (-10 macro, -15 re-pick).**
- **The quilt re-picks across the whole Patch.** Where the macro did not move (67 % of cells), 42 % of cells still changed detail by more than 2 m (p95 14 m, max 70 m). In the export, the east face 100-300 m east of the crest changed by mean 9 m (max 76 m), and ground over 600 m east by p95 11 m (max 67 m). The macro is exactly unchanged there (0.0 m from 200 m east of the crest). Audit 7a went 1 → 2 outlier hills from this.
- Width 0 reproduces HEAD: max difference 0.49 m, no cell over 0.5 m. The new dials are a clean switch.

The macro alone (4 m cells, `west_top_width_m` 0 vs 200, my 20 m measure):

| Third | Crest | Lowest west | East drop 300 m | Max change 0-100 m east of crest (4 m) |
|---|---|---|---|---|
| North | -0.7 | +0.1 | +0.4 | 3.5 m |
| Middle | **-5.0** | +0.5 | **+4.5** | **33.8 m** (median -3.7) |
| South | **-5.0** | -0.6 | **-4.1** | **28.6 m** (median -6.5) |

The design said the east face is untouched. In the macro it is untouched from 200 m east of the crest, but the lip (0-100 m east) moves. The likely cause: the crisp band now covers both sides of the crest, so a 25° west top meets the east cliff in a knife edge at `SCARP_SIGMA_M`, and narrow lines lose their top. The code comment already notes a south crest -19 m in try 2 (`unverified` as the cause; I did not isolate it).

## Other checks

| Check | Raw output | Finding |
|---|---|---|
| Narrow test | `pytest relief/tests/test_west_top.py -q` → `1 passed in 2.39s` | passes |
| Fast suite | `pytest relief/tests -q -m fast` → `16 passed, 52 deselected` | no fast test broken |
| Mutation M1: no steep top (`a * 0`) | `assert 57.0 > (52.9 + 15)` failed | caught |
| M2: top at 15° | `assert 62.0 > 67.9` failed | caught |
| M3: total fall not kept (rest of slope × 0.8) | `1 passed` | **missed**: tier 1 can break silently |
| M4: shoulder removed from crisp band | `1 passed` | **missed** |
| M5: crisp band on all cuestas | `assert 21.2 < 0.5` failed | caught |
| M6: shoulder 400 m wide | `assert 58.4 > 67.9` failed | caught |
| Test's east guard | only checks east of the main scarp toe (`er > 0`) | the lip and the face itself are not guarded |
| Slope per 100 m band, middle, 600-1000 m west | export 8.1 / **2.4** / 17.0 / 19.3°; macro 6.2 / 12.4 / 19.0 / 18.3°; a2_final 14.2 / 18.1 / 21.1 / 13.1°; C3 10.3 / 9.9 / 10.9 / 8.5° | flat step then a steep drop: a bench C3 does not have. Height 1 km west is 19 m above a2_final (273 vs 292 m drop) |
| Profile picture, middle third | read crop | the red slope curve dips to about 3° at 750 m, the blue and black do not. The 200 m break is smooth (no crease) |
| Contour pair, south half | a2_final vs w1_try3 crops | the south ridge's high closed ring is smaller and lower; west lumps are fewer. The south tip gains a small closed ring |
| Contour pair, north half | crops | west contours below the crest are more even; a few tiny closed rings appear on the west side. East face looks the same at this scale |
| Part B detail | crest height min 519.5 → 482.0, median 659.1 → 646.1, block tilt contrast 7.26 → 4.14, strike -8.37 → -14.54 | all still pass their bands except strike, which failed already and got worse |
| ARCHITECTURE | §2.1 line added; `quilt.py` and frozen measures untouched (git status); no random term added | complies. The §2.1 line says "approved 2026-11-28"; the design section says sign-off was still needed. I did not read later sections, so the approval is `unverified` here |
| Design vs code | design step 2: "slope linear in distance, as in `_scarp`'s talus"; code uses `(1 - u) ** dip_slope_power` | small deviation from the written design |

## What would fix criterion 5 (for the builder, not tested)

- Start the shoulder a little west of the crest line (or keep the crest cells out of the crisp band), so the crest top keeps its height.
- Add a tier-1 assertion to `test_west_top.py`: macro crest height and east drop per third within the criterion's limits, width 200 vs 0.
- Report criterion 5 twice: macro only, and export. The export carries 10-25 m of quilt re-pick noise per third, which a 3 m limit cannot absorb. If the author accepts that, the criterion should say "macro only".

## Scratch scripts

In `C:\Users\minion\AppData\Local\Temp\claude\b1c420ca526c394d\1ba19bd6-229e-4c64-b157-b22c769ec3cc\scratchpad\`: `m.py` (drops, slopes, skeleton), `mac.py` and `east.py` (macro alone), `headcmp.py`, `q.py` and `w1attrib.py` (HEAD vs new, detail attribution), `step.py` (100 m bands), `zones.py` (export change by zone), `mut.py` (mutations). Not kept in the repo.

Not checked: Seeds 101/202/303 (Seed 42 only, standing rule); the 5-panel sheet; whether the lip change is visible in Unreal.
