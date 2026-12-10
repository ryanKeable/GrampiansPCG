# M03 layer plan review (2026-12-02, fresh opus reviewer)

**Summary.**
- **Verdict: PASS WITH FIXES.** The cause is right and the order-free pick works: in scratch runs, nothing changed past 2.5 km. But L1's "≤ 1.5 km" fails with today's 2 km descriptor window. Some steps the plan calls optional are needed.
- Fixes, most important first:
  1. **The descriptor window is the binding term.** With `FLOOR_WIN_M` 2000 m and `FLOOR_SIGMA_M` 500 m, texture still moves 5-10 m at 1.5-2 km. Use 1000/250 with a 2 km radius, or 600/150 to reach 1.5 km. Q1 judges the change.
  2. **Pick by min-hash, not "draw an index".** `_nearest` returns its 24 candidates in no fixed order, so any tiny descriptor change re-picks the block. Instead, give each (block, stamp) pair a Seed hash and take the lowest-hash candidate. At 1-1.5 km this cut changed picks from 54 of 131 blocks to 17.
  3. **The local no-reuse ban is required, not optional.** Without it, 54-91 pairs of blocks within 2 blocks of each other share source ground. Check each block only against its neighbours' first-choice picks, so the ban's reach stays fixed.
  4. **Q2 needs a roughness row.** The new pick is ~20 % rougher (detail std 6.4 → 7.8 m; curvature +25 %), because overlap matching used to favour smooth stamps. Compare against C3 at the same blur.
  5. **L1 must use the orchestrator's script** (`quilt_locality.py`), extended with a second bump in the open (1200, 1200). Today's bump sits 350 m from the east edge.
  6. **R must recheck form 3's cut depth (45-70 m) and form 2a's floor stripes.** Both depended on the old pick's detail.
- Minor fixes: the macro is built twice per run, not once (`ex` needs the dial-off macro). Seed keys must not be negative. Export locality is not promised, because rills and breaching follow flow over the whole Patch.

Evidence: scratch scripts in the reviewer's scratchpad (`lp/exp.py`, `cascade.py`, `seams.py`, `reuse.py`), Seed 42/101/202 only, quilt alone (no rills or breaching). 303 was not touched.

## Q1. Is §2's list of couplings complete?
Items 1-4 are right. Additions:
- **Candidate order (new).** `_nearest` uses `argpartition`, which returns the TOP_K in an order that shifts whenever any distance moves. A per-block draw of an index then lands on a different stamp, even when the candidate set is the same. This is the largest residual coupling once items 1-3 are gone (fix 2).
- **The descriptor's real reach** is larger than "~1.5-2 km". The min/max window is square (half-width 1000 m, 1414 m on the diagonal), and the 500 m blur is truncated at 4 sigma (2 km). Measured descriptor change from the bump, in descriptor units: 0.36 at 1-1.5 km, 0.16 at 1.5-2 km, 0.06 at 2-2.5 km, under 0.001 beyond. Any change can flip a TOP_K member.
- **Final 120 m high-pass** (`quilt.py` 244). It is linear and its kernel reaches 480 m, so it adds a tail of about 0.1-0.2 m for 300-500 m beyond the last changed block. It is local but must be counted in the radius.
- **Reflect padding and `_origins`.** Not far couplings. The origins use only the Seed. The reflect pad is under one block wide, at the north and east edges only.
- **The cut join does not cascade** (`cascade.py`). Changing one block's stamp, with every other pick kept, moved cells at most 20-40 m outside that block, in 4 of 4 trials. §3.5's "cuts stay as they are" holds in practice, even though each cut reads the already-joined canvas.
- **`hybrid_parts` after the quilt.** `_rills` (flood and MFD area) and `_breach` act on the final 4 m surface over the whole Patch. So the exported heightfield is not local even with a local quilt. Say this, and limit L1 to the quilt.

## Q2. Will §3 be local? True reach of each piece
| Piece | Reach (measured or read) |
|---|---|
| Descriptor, 2000/500 | ~2.5 km. Picks still flip at 1.5-2 km |
| Descriptor, 1000/250 | ~1.5-2 km. One pick flipped at 1.5-2 km for the open-ground bump |
| Descriptor, 600/150 | ~1 km. Zero change past 1.5 km |
| Pass A pick | the descriptor of its own 320 m block |
| Pass B | +2 blocks (~500-650 m) on top of A |
| Local ban (first-choice rule) | R_ban blocks; if conflicts chain, unbounded, so do not chain them |
| Seam cut | ~40 m past the block (measured) |
| High-pass | +300-500 m tail at 0.1-0.2 m |
| Coarse band | one 320 m window, plus the descriptor |

Measured max texture change by distance (pass A, no ban, min-hash):

| Setup | 1-1.5 km | 1.5-2 km | 2-2.5 km | > 2.5 km |
|---|---|---|---|---|
| 2000/500, edge bump | 66 m | 10.4 m | 0.6 m | 0 |
| 2000/500, open bump | 73 m | 5.0 m | 8.6 m | ≤ 9 m (one pick) |
| 1000/250, edge bump | 16 m | 0.14 m | 0 | 0 |
| 1000/250, open bump | 27 m | 2.9 m | 0 | 0 |
| 600/150, edge bump | 0.19 m | 0 | 0 | 0 |
| plain index draw, 2000/500, edge | 80 m | 29 m | 7.4 m | 0 |

Baseline (today's quilt): 51-63 m past 1.5 km.

**So:** `FLOOR_WIN_M` is the binding term, and L1 at 1.5 km with < 0.1 m is not reachable at 2000/500. It is just reachable at 600/150, and at 2 km with 1000/250. Pass B adds ~0.5 km, so keep it only if a smaller window pays for it. Shrinking the window changes what "height share" means (a 600 m floor-to-top instead of 2 km), so stamps move between scarps and floors. That is a look change for Q1, not a free dial. The builder should state the radius as descriptor reach + 0.5 km.

## Q3. Quality risk of dropping overlap matching
- **Seams and grid.** The lattice score barely moved: pass A 1.05/1.08 against today's 1.03/1.09 on Seed 42; 101 and 202 are similar, all under 1.20. A 2 km hillshade crop of Seed 42 shows no seams or blocks. Pass B looks unnecessary for seams; measure it and drop it.
- **Roughness is the real change.** Detail std rose from 6.3-7.0 m to 7.5-8.6 m, and mean curvature by 23-30 % on all 3 Seeds. Overlap matching had favoured low-contrast stamps, because they match anything. C3's own unscaled detail is std 11.9 m and curvature 0.39 (today's amp-scaled output: 0.31-0.37; pass A: 0.40-0.45). Whether this moves toward C3 or past it is `unverified`. Q2 must check it at the same blur. It may also bring back form 2a's floor stripes (see Q4).
- **Repeats.** With no ban, shared source ground is common (fix 3).
- **A cheaper standard route.** Min-hash (consistent sampling) is the usual way to make a random choice stable under small changes to its candidate set. It costs one Seed draw per block, so prefer it to a ranked re-draw. Pass B can then stay off by default.

## Q4. What the removed picks carried for forms 1-4
| Form | What it relied on | Risk |
|---|---|---|
| 1 E1 spurs | The detail and its **amp** came from the macro without the east range. `amp` uses the picked macro's slope, so the spurs had flat-ground amp (≈ 0.55) | Spurs get full-amp, steeper-ground texture and look rougher. Re-gate by eye |
| 2a floor rills | `_rills` finds the trunk on the final surface. The old floor texture set where the swales split the floor | +25 % roughness can bring back the comb of parallel rills. R must look for stripes |
| 3 dip valleys | The m3 try-6 pick saw the dip slope but not the valleys; floor calm 0.45; the `ex` cut cap was tuned so "dial-off surface minus this one" stays at 45-70 m with the same detail on both sides (generator 357-361) | The detail now differs between dial-on and dial-off, so the export cut can pass 70 m again (try 2 reached 75-81 m). Ruling 28 kept the calm because a valley-keyed pick did not replace it, so expect the calm to stay. Recheck the cut depth numerically |
| 4 west lowland | The `west_pick` blend (smoothstep west of the crest) | Low risk. The new pick sees the dip slope everywhere, without the blend edge |
| 5 hill (paused) | the hill pick | Intended to go. `_east_hill` and the `hill` part stay, because `valley_floor` reads `hill` (macro 848) |
| R1 thalweg | The straight-thalweg pick | The quilt now sees the squiggle. That is fine once the pick is local |

The tests that pin the old behaviour (`test_quilt_seeded_keeps_macro_no_reuse`'s global no-reuse assert, the pick-weight tests in `test_dip_valleys.py` and `test_west_lowland.py`, and the Seed 42 PNG pin) need updating, not deleting. The no-reuse test should assert the local rule.

## Q5. Are the gates enough?
- **L1:** "haiku reruns the builder's script" means the builder grades itself. Use the orchestrator's `quilt_locality.py` as written. Add the open-ground bump (1200, 1200) and a picks-changed count. Fix the radius before the build, not after.
- **L2 and L3:** fine. L3 should keep the existing `< 15 m` blurred-detail bound as its number.
- **Q1:** good, and blind. Add a 10 m crop (seams and repeats sit at 80-320 m and do not show at 20 m), and say which Seeds the builder tuned on.
- **Q2:** add rows for detail roughness (std and curvature of detail, at C3's blur) and source repeats within 2 blocks.
- **R:** add form 3's numeric cut-depth check (45-70 m) and an explicit floor-stripe look for 2a.
- Nothing else is self-graded if L1's script is fixed in advance.

## Q6. Order and split
- **Shared file.** The form 5 code (`_east_hill`, `HILL_PICK_SHARE`) is uncommitted in `macro.py`. The quilt builder edits the same file. It should remove only `HILL_PICK_SHARE`, the generator's hill pick, `dip_pick`, the foot ramp and `west_pick`, and leave `_east_hill`.
- **The floor-calm cause check belongs after Q1 passes,** on the final pick. Checked earlier, the floor-calm verdict would be made on a texture that may still change.
- **§1 says the macro is built once.** It is built twice while `dip_valleys` is on (`ex`). Correct the line.
- **Fix the window and radius (fix 1) before the tuning runs,** so the 3 runs aren't spent finding them.
- **Seed keys.** Coarse windows start at -P/2, and numpy refuses negative Seed keys. Use window indices.
- **Update the R1 bullet and the quilt row in `ARCHITECTURE.md`** in the same commit ("the quilt is chaotic" stops being true).

Checks run: the scratch scripts above (quilt only, Seeds 42/101/202, 2 bump sites, 3 window settings) and one Seed 42 hillshade crop (looked at; no seams seen). Unverified: pass B's effect, the ban's final reach, the full-pipeline export, and Seed 303 (held out).
