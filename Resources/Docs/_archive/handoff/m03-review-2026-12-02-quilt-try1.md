# M03 review 2026-12-02: quilt try 1 (local picks), fresh reviewer

**Plain summary**
- **Q1 blind:** no clear winner. 42: equal, slight lean A. 101: B. 202: equal, slight lean A. No seams, grid or repeated stamps in either version at 20 m. Both carry the same kinds of 4 m faults (dashed lines, a few pits).
- **Form 1 (SE spur tips): PASS, weaker.** Lumpy, no comb. Try 6's 42 crumple and 101 blotch are gone. But the WSW tongues read less clearly: the spurs are finely mottled where C3's are smooth and long. So they are slightly too rough, not too smooth. 303 is the same kind and better than try 6.
- **Form 2a (floor not striped): PASS** on all four Seeds. The floors are smooth.
- **Form 3 (dip valleys): PASS.** The valleys are soft and blotchy as in try 6. 42's y≈1100 lens is softer. 202's y 3120 groove is unchanged. 303 is the same kind but fainter than try 6.
- **Form 4 (west edge): PASS.** As in try 6: the dip slope reaches the west edge in the north, there is no full-length apron, and there are no streaks or seams.
- **New from the texture:** the scarp's east face and the dip slope get an even fine mottle ("orange peel") that C3 does not have (303 and 202 most). On 101 at about (1450, 2830), a short bright ledge on the scarp shows at 20 m, with dashed lines and an 8.3 m pit at 4 m. Closed pits over 6 m are fewer than in try 6 on every Seed, and 42's 15.7 m crest hollow is gone.
- **Biggest gap:** the even fine mottle over the scarp face and the dip slope blurs the dip valleys and the SE tongues. C3 has smooth faces with distinct valleys and spurs.

## Part 1: Q1 blind (written before reading any other doc, metadata, quilt_try1 or f3_m3_try6)

Pictures: `Tools/data/relief_out/q1_blind/whole_A.jpg`, `whole_B.jpg`; ×2 crops at 20 m blur in `q1_blind/review/{scarp,dip,se}_{A,B}.jpg`; 4 m hillshade crops (no blur, diagnostic) in `q1_blind/review/m_scarp4.jpg`, `m_se4.jpg`, `m_dip4.jpg` (left A, right B; rows 42/101/202); |A−B| at 20 m in `m_diff.jpg`.

Where A and B differ: everywhere on rough ground (west uplands, scarp, SE hills); the floor and the dip-slope apron are nearly the same. Mean |A−B| 4.3–4.7 m, p99 ≈ 28–29 m on all three Seeds. So the swap is a full texture change on the ranges, not a local tweak.

### By eye (20 m blur, vs C3)

| Seed | Verdict | Why |
|---|---|---|
| 42 | equal, slight lean **A** | Scarp: B is more broken and blocky, closer to C3's lumpy dark scarp; A is a cleaner, more uniform dark band. SE: B has a crumpled stack of short E-W ridges mid-crop (a by-eye fault); A is smoother with diagonal lineation, nearer C3's long spurs. Dip slope: A rounder humps, B longer streaks; C3 is between. |
| 101 | **B** | SE: A has a dark checker-like blotch (cluster of pits) at the lower right; B is softer. Scarp similar; both have the big dark block at top. B's dip-slope bottom is a little crumpled ("brain" texture). |
| 202 | equal, slight lean **A** | B has a short dark horizontal stroke at the scarp foot and crumpled bright/dark speckle in the SE lower left. B's wide dark north scarp is a little more like C3. A is plainer. |

Neither version has a visible seam or grid at 20 m. No repeated stamp I could pick out at 20 m on any Seed. Texture follows the ground in both: floor and apron smooth, scarp and west uplands rough.

### At 4 m (diagnostic, not the author's view)

- Dashed lines: straight, stair-stepped diagonal lines in the SE (look like tracks or DEM stripes carried in from Vicmap). A: one strong one on 101 (SE) and one on 101 scarp running SE from a pit. B: several on 42 and 202 (SE). Both versions have them.
- Gash/lens: A 42 dip slope has a sharp bright/dark slash (about 900, 2050); A 42 scarp has a lens groove. B has fewer slashes but more fine pock-mark speckle on the dip slope (42, 101).
- Straight E-W tonal break across the 101 scarp at about y = 2800, in both A and B: from the large shapes, not the texture.
- Closed pits deeper than 2 m at 4 m (count; deepest): 42 A 10 (6.5 m), B 19 (15.7 m at 1245, 1002); 101 A 22 (10.1 m), B 13 (8.8 m); 202 A 19 (7.4 m), B 17 (14.1 m at 3723, 1003). B has the two deepest pits; neither shows at 20 m in the crops.

**Q1 verdict:** no clear winner. 42 equal (lean A), 101 B, 202 equal (lean A). Both versions carry the same kinds of faults (dashed lines, a few pits); each Seed's worse version has one by-eye fault at 20 m (42 B SE crumple, 101 A SE blotch, 202 B scarp-foot stroke and SE speckle).

Note: the Part 2 sheets (new run against `f3_m3_try6`) show which blind label is which, Seed by Seed. Part 1 was written and saved before I rendered or opened them, and I report Q1 by A/B only. Q1 was a near-tie, so the key decides little either way.

## Part 2: re-gate of forms 1-4 (`quilt_try1` against `f3_m3_try6`, 303 from `quilt_try1_303`)

Pictures (20 m block-mean, hillshade 315°/45° ×2, C3 the first tile; `_new` = quilt_try1, `_old` = f3_m3_try6) in `Tools/data/relief_out/quilt_try1/gate_visual/`:

![whole new](../../../Tools/data/relief_out/quilt_try1/gate_visual/whole_new.jpg)
![whole old](../../../Tools/data/relief_out/quilt_try1/gate_visual/whole_old.jpg)

### Verdicts

| Form | 42 | 101 | 202 | 303 (held out) | Overall |
|---|---|---|---|---|---|
| 1. SE spur tips (reading 13) | PASS (lumpy, faint WSW grain; try 6's stacked E-W crumple gone) | PASS (lumpy, tongues hard to pick out; try 6's dark blotch gone) | PASS (lumpy, one dark E-W valley at the top as in try 6) | same kind, better than try 6 (try 6's crumpled chunks gone, one soft WSW valley) | **PASS**, weaker tongues |
| 2a. Floor not striped (reading 5) | PASS | PASS | PASS | same kind | **PASS** |
| 3. Dip valleys soft, blotchy (reading 8) | PASS (y≈1100 lens softer at 4 m than try 6) | PASS | PASS, logged: y 3120 groove still long and dark, as in try 6 | same kind, fainter than try 6 | **PASS** |
| 4. West edge (readings 7, 10) | PASS (textured to x 0 in the north) | PASS (smooth strip from y≈3700 south, as in try 6) | PASS (as in try 6) | same kind | **PASS** |

**Form 1: too smooth or too rough?** Slightly too rough. C3's SE spurs are smooth, long tongues with clean V valleys. The new texture is a fine, even mottle, so the tongues are there in the grain but do not read as separate spurs (101 most). It is not a comb, and it is less crumpled than try 6.

![SE new](../../../Tools/data/relief_out/quilt_try1/gate_visual/f1se_new.jpg)
![SE old](../../../Tools/data/relief_out/quilt_try1/gate_visual/f1se_old.jpg)

**Form 2a:** the floors are smooth, with the creek's wavy line and no parallel channels, on all Seeds (`f2s_new.jpg`, `f2n_new.jpg`, `m303_f1f2.jpg`).

![floor south new](../../../Tools/data/relief_out/quilt_try1/gate_visual/f2s_new.jpg)

**Form 3 and 4 (dip slope, x 0-1600):** the valley layout is the same as in try 6, because it comes from the macro. The detail on the spurs is finer and more even.
- 42 y≈1100: at 4 m it is still a dark pair of hollows. The try 6 lens's bright gash is softer.
- 202's north grooves: the same.
- 303: valleys present but fainter and more mottled than try 6 (C3 | try 6 | new below).

![dip new](../../../Tools/data/relief_out/quilt_try1/gate_visual/f3w_new.jpg)
![dip old](../../../Tools/data/relief_out/quilt_try1/gate_visual/f3w_old.jpg)
![303 dip C3|old|new](../../../Tools/data/relief_out/quilt_try1/gate_visual/f3w_303_c3_old_new.jpg)

### New things the texture brought
- **Crumpled scarp:** partly. The scarp crest's dark blocks are, if anything, closer to C3's lumpy north scarp. The fault is below the crest: the scarp's east face and footslope get an even, pocked mottle. C3's face is smooth with fine NNE streaks. 303 shows it most; 202 and 101 less. It shows at 20 m as blotchy dark patches down the face. (C3 | 303 try 6 | 303 new, and 4 m try 6 | new.)

  ![303 scarp](../../../Tools/data/relief_out/quilt_try1/gate_visual/scarp303_c3_old_new.jpg)
  ![303 scarp face 4 m](../../../Tools/data/relief_out/quilt_try1/gate_visual/x4_303_scarpface_old_new.jpg)
- **101 at (1450, 2830):** a short bright ledge on the scarp, against a straight E-W tonal break. Try 6 has the break too, so it comes from the shapes. At 4 m it carries a dashed diagonal line, a dotted vertical line and an 8.3 m closed pit at (1468, 2825). The ledge shows at 20 m as a short bright line (`q1_blind/review/scarp_*.jpg`, 101 tile).

  ![101 ledge 4 m try6|new](../../../Tools/data/relief_out/quilt_try1/gate_visual/x4_101_pit1468_old_new.jpg)
- **Dashed lines (4 m only):** straight, stair-stepped diagonals in the SE hills on both versions (`q1_blind/review/m_se4.jpg`). There are several on 42 and 202 new. None reads at 20 m.
- **Small gash, 42 at about (505, 3340), 4 m only:** a sharp dark/bright notch on the dip slope in the north. It does not read at 20 m.

  ![42 north-west 4 m try6|new](../../../Tools/data/relief_out/quilt_try1/gate_visual/x4_42_westedgeN_old_new.jpg)
- **Closed pits over 6 m (4 m export, priority-flood fill):**

  | Seed | f3_m3_try6 | quilt_try1 |
  |---|---|---|
  | 42 | 15.7 (1245,1002), 9.6, 6.5, 6.3 | 6.5 (3780,558) |
  | 101 | 10.1, 9.4, 6.3 | 8.8 (3943,1927), **8.3 (1468,2825) new on the scarp** |
  | 202 | 14.1 (3723,1003), 6.5, 6.2 | 7.4 (3815,1044) |
  | 303 | 12.3, 11.6, 9.3, 9.0, 7.0, 6.8 | 7.7 (2018,3718), 6.9 (2441,3119), 6.2 (1419,3208) |

  Fewer and shallower on every Seed. None reads as a pit at 20 m.
- **Stamp repeats, seams, grid:** none seen at 20 m on any of the four Seeds. I did not run a numeric repeat check (`unverified`).

### Biggest remaining gap
The even fine mottle on the scarp face and the dip slope. It blurs the dip valleys (303) and the SE tongues (101), where C3 has smooth faces with distinct valleys and spurs. This matches the builder's roughness number (each Seed slightly further from C3 than try 6).

## How I checked
- Part 1: `gate_sheet` ×2 crops (scarp, dip, SE) of A and B. A scratch script made 4 m hillshade crops, |A−B| at 20 m and a pit census (priority-flood fill copied from `f3_on_f4/review/scripts/pits4.py`). Heights load through `visual_audit.load_seed`, which reads `hmax_m`; I did not open the json or `run.json`.
- Part 2: `gate_sheet` whole sheets and boxes per form for both runs and 303, 4 m try 6 | new crops at the spots above, and the pit census on both runs. I read every picture linked in this doc.
- Not checked: the numeric roughness row (Q2, haiku's gate), the L1-L3 gates, the form 3 cut depth (builder reports 55-73 m; the plan wants 45-70, and 202's 72.9 is above it, `unverified`), and tests. No code was edited and nothing was committed. Scratch scripts are in the session scratchpad, not the repo.
