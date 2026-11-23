# Relief methods plan: one method per C3 form, before any build

Card: `m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan`. Written 2026-11-22. **Approved by the author, 2026-11-22.** The build follows it on `--generator`.

## Summary

- Every C3 form now has a method that follows the ridge wherever the Seed puts it. Form 9, the dip-slope valleys, failed three methods. The author picked A, a Dendry-style valley tree written fresh. It survives: its valleys join.
- Six sketched methods are kept: crest (1), cliff (3), tors (4), gullies (8), spur (10) and east upland (11). Each is drawn on C3's crop beside today's Seed 42 and a moved ridge turned to 30 deg.
- Two found causes, both checked: the crest "kink" was the ridge fading out in the south, which made the tracer hook west; the cliff gap was the cliff drift taking the cliff to 1 m at 2.6 km N.
- Partial or stalled: tors look too regular (a chain of round knobs); the north cliff is still no stronger than the south (1.25 against C3's 2.9); the gullies don't bend near the trunk (stalled after two rounds).
- Side effect to tune at build: easing the crest's low end widens the south face to 894 m (C3 642).
- C3's own positions (swing tips, upland edge, hill, spur) move into a **C3 preset**. By default the Seed draws them relative to the ridge.
- No GPL code is reused. Dendry (GPL-3.0) was read only. The runevision gully idea (MPL-2.0) was written fresh.
- Research: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan-gaps.md`. Sketches: `Tools/relief/sketches/` (throwaway). Pictures: `Resources/Docs/Visuals/m03-methods/`.

## Build order

```mermaid
flowchart TB
  S1["Step 1 section: cap + cliff + apron profile<br/>forms 2, 3 (cap floor), 5"] -->|"profile per row"| S2["Step 2 crest line: bearing + Seed swings + bumps,<br/>relief eased at the low end<br/>form 1"]
  S2 -->|"crest in the ridge frame"| S3["Step 3 along the ridge: cliff share, crest drift, bays<br/>form 3 (continuity)"]
  S3 -->|"varying face"| S4["Step 4 rounding<br/>(unchanged)"]
  S4 -->|"base surface"| S5["Step 5 zones, all in the ridge frame<br/>4 tors, 9 dip valleys (tree), 10 spur, 11 upland + hill"]
  S5 -->|"rough surface"| S6["Step 6 detail noise<br/>(unchanged)"]
  S6 -->|"start surface"| E["Erosion: stream power, slumping,<br/>floor belt, meander, inflow<br/>forms 6, 7, 12"]
  E -->|"floor + trunk"| G["Gully filter on the apron<br/>form 8"]
```

Simplified: the gate after steps 1 to 4 (author's sign-off) is unchanged. The gully filter goes after erosion because its mask needs the floor edge. The sketch ran it on step 5, judged by eye only.

## The plan: one row per form

"Frame" means the method works in the ridge's own frame (across the crest and along it), so it follows a moved or turned ridge. Licences apply to code we would reuse; the tool docs are read for ideas only.

| # | Form | Step | Common route | Precedent (licence) | Dials it exposes | Follows a moved ridge by | Port to C++/PCG | Sketch result |
|---|---|---|---|---|---|---|---|---|
| 1 | Crest line | 2 | Curve, distance to it, height profile; smooth curve plus low-frequency 1D noise | Unreal landscape splines; World Machine layout shapes (docs, read only) | bearing, crest x, swing half-wave, swing lo/hi, bump size, **min relief** (new), crest fall | Seed draws swings along its own bearing (Q3); bearing drawn within 45 deg (Q5); placed so face + floor are in (Q6) | 1D noise per row in the editor module; FastNoiseLite (MIT) | **Kept.** Swing 352 m (C3 353, now 713); south carries on |
| 2 | East face width | 1 | Profile from angles: cliff then talus apron | World Machine Thermal Erosion repose angle (docs) | cliff deg, apron deg, cliff share | Profile is across the crest, so it turns with it | Per-cell profile loop | **Kept, already close** (N 1629 / S 645 m, C3 1736 / 642). Re-check: form 1's ease widens S to 894 |
| 3 | Cliff band | 1, 3 | Cap rock of some thickness under the crest (strata tools) | Houdini terrace tilt trick; Gaea Stratify (docs) | **cap min share** (new, 0.25), cliff deg 32 → **38** | Cap follows the crest's frame | Per-row numbers, per-cell profile | **Kept** after round 2: rows with no cliff 14 (C3 12, now 48). N/S strength 1.13 (C3 2.9): open |
| 4 | Tors | 5 | Cell (Worley) noise, thresholded, times a crest mask | Houdini boulders; Gaea Voronoi "isolated peaks" (docs) | tor cell size 200 m, depth share, mask width, **relief where knobs start** | Strength rises with crest height above the floor, so knobs go to the high end of any ridge | FastNoiseLite Cellular (MIT) or own Worley | **Kept, partial** (round 3): knobs visible; too regular, and in a chain, not C3's wide steep band |
| 5 | Apron | 1 | Talus skirt at repose angle | World Machine Thermal Erosion; Jako 2011 (paper) | apron deg, debris detail share | Across the crest | Per-cell profile | **Kept, already close** (N 200 m too wide; outer edge straight) |
| 6 | Flat floor | Erosion | River planes a belt; width grows with drainage area | Leopold and Maddock 1953 (paper, `unverified`); existing `floor_belt` | belt coef, exponent | Follows the trunk, which follows the apron toe | Plain loops, single thread | Not sketched (erosion's job, not judged yet) |
| 7 | Trunk river | Erosion | Stream power with split flow, then a meander path | Whipple and Tucker 1999, Freeman 1991 (papers); existing `stream_step`, `meander` | K, m, meander length, sinuosity | Inflow enters at the strike valley's upstream end (whichever edge that is) | Plain loops | Not sketched. Known break: north entry rule (trace row 9) |
| 8 | Apron gullies | After erosion | Gully filter: stripes along the slope, not a simulation | runevision erosion filter / phacelle noise (**MPL-2.0**, idea only, written fresh) | spacing 160 m, depth 8 m, pivot size, slope smoothing | Stripes follow the local slope, whatever its bearing | Per-cell function; can run per chunk in PCG (Nice tier) | **Kept** for straight parallel gullies. **Bend near trunk stalled** (-4.2 deg, C3 +8.9) |
| 9 | Dip-slope valleys | 5 (+ erosion) | Merging needs a tree or a flow run; noise alone does not merge | Dendry, Gaillard et al. 2019 (paper read; code **GPL-3.0**, not used, ours written fresh); Genevaux 2013 (paper) | level spacings (800, 400 m), hollow widths, depth, lift (how often valleys join), bend | "Down" is measured across the local crest, so the tree drains down any ridge's dip | Points, polylines, distance per level: plain loops; per chunk in PCG is Nice tier | **Kept, partial** (method A, round 2): valleys branch and join; softer than C3, spurs less sharp |
| 10 | Second spur | 5 | A second curve with a lesser ridge profile | Unreal landscape splines; Houdini mask by distance (docs, `unverified`) | spur angle 15 deg, length, height, **hollow between** (new) | Leaves the crest's high end at a drawn angle | Same as form 1's curve code | **Kept**: E-W sections show C3's spur-hollow-crest shape; faint in plan view (light runs along it) |
| 11 | East upland + hill | 5 | Mask, stretched ridged noise inside it; a lone blob | Houdini masking; Gaea Voronoi stretch (docs) | **floor width** (drawn 800-1100 m), widening, grain off the crest, hill size | Edge set a floor width past the apron toe; grain set off the crest bearing; hill in the floor, inside the Patch | Mask + FastNoiseLite ridged (MIT) | **Kept, partial**: upland and hill now show on both layouts; valleys too fine, hill round (C3's long), upland runs the whole edge |
| 12 | Outside the Patch | Erosion | Boundary inflow (landscape models take water in at edges) | Landlab boundary conditions (MIT, `unverified` for this use) | inflow N/E km2 | Inflow enters at the upstream end of the strike valley and the upland side | Extra drainage area at entry cells | Not sketched (built as inflow rules) |

**C3 copies → preset** (test 3). The C3 preset holds C3's swing tips. It also holds the dial values (floor width, hill draw, spur start) that put the upland, hill and spur where C3 has them. The default draws each from the Seed, relative to the ridge. One left: the sketch started the spur at the Patch's north edge. The build reads the ridge's high end from the crest's fall instead.

## Sketches

Each picture, left to right: C3 crop, Seed 42 today, the sketch on the C3 preset, the sketch on the moved layout (bearing 30 deg, whole Patch). The moved crest leaves the Patch's west edge south of about 0.3 km, because at 30 deg the face and floor can't both fit everywhere (Q6). The red line hooking east along the bottom is the tracer, not the terrain.

### 1 Crest line: kept
![Crest lines traced on each field](../Visuals/m03-methods/s1_crest_lines.jpg)
The cause was checked, not guessed. Today's designed crest line has no kink of the size the tracer shows. The red line's west hook below 0.6 km is the ridge fading out: the crest falls to the floor, so the tracer jumps to other high ground. With the relief eased to 220 m at the low end: swing 352 m (C3 353), largest 300 m step 120 m (C3 140), south crest 508 m (C3 554, today 433). Seed-drawn swings (green) look like C3 too, which is what Q3 needs. Fall reads 83 m/km (C3 102) and needs a small retune.
![Crest sketch](../Visuals/m03-methods/s1_crest.jpg)

### 3 Cliff band: kept after round 2
![Cliff round 2](../Visuals/m03-methods/s3_cliff_r2.jpg)
Round 1 (cap never thinner than a quarter of the relief) helped: 48 → 29 rows with no cliff. But the gap still showed, because the face was drawn at 32 deg, only 2 deg over the 30 deg mark. Detail noise then flips rows in and out (row maximum slope 30-35 deg at every stage). Round 2 draws the face at 38 deg: 14 rows with no cliff (C3 12). C3's 32 deg was an average over the band, so a steeper face is consistent with it.

### 4 Tors: kept, partial
![Tors round 3](../Visuals/m03-methods/s4_tors_r3.jpg)
Round 1 (today's carved joints, made bigger) was barely visible. Round 2 (deeper) read as a crack network. Round 3 uses rounded knobs, one per cell, with the ground between them lowered. These read as knobs and appear only where the ridge stands high, on both layouts. Still wrong: too round and too regular, in one chain on the cap top. C3's are irregular lumps inside a wide steep band. Build fix to try: vary knob size and jitter more, and put the knobs on the face, not the top.

### 8 Apron gullies: kept; bend stalled
![Gullies round 1](../Visuals/m03-methods/s8_gullies.jpg)
Straight, parallel gullies run SE down the apron, as on C3, and turn with the moved ridge. The downstream bend near the trunk did not come. Bend −4.9 deg; round 2 eased the toe flat over 450 m and got −4.2 deg (C3 +8.9), with no visible change (`s8_gullies_r2.jpg`). **Stalled.** Proposal: let erosion's flow make the joins (the gully filter runs after erosion anyway). If that fails, turn the stripe direction toward the trunk's downstream direction within about 200 m of it, as a rule.

### 9 Dip-slope valleys: method A kept, partial
![Method A round 2, C3 beside the sketch](../Visuals/m03-methods/s9_dendry_r2_big.jpg)
Method A (author's pick) is a valley tree drawn coarse to fine, written fresh from the Dendry paper. Each point on an 800 m jittered grid drains to the lowest of its eight neighbours. "Low" means further down the dip, plus a random lift per point, so two neighbours sometimes drain into the same point: that is the joining. Points on a 400 m grid then join the nearest valley below them, which makes the side branches. A hollow is cut round each line.
- Round 1 used three levels (800, 450, 225 m). The valleys branch and join for the first time (Y-junctions in the cyan channels), but the 225 m twigs made the slope busy (`s9_dendry.jpg`, `s9_dendry_big.jpg`).
- Round 2 uses two levels, with trunk hollows 350 m wide and 80 m deep. It reads as broad branching hollows, like C3's (above; both layouts in `s9_dendry_r2.jpg`).
- Still different from C3: the relief is softer and the spurs between the hollows are less sharp. C3's upper slope is also fuller (see form 10). Erosion should sharpen the spurs; that is `unverified` until the erosion card.

Earlier tries, all dropped:
![Dip round 3](../Visuals/m03-methods/s9_dip_r3.jpg)
- Today: weak zones on thin noise lines: narrow grooves at an even spacing.
- Round 1, channel tree drawn first (heads 500 m apart, pairs merge 0.5-1.1 km west), with broad hollows cut round it: faint (`s9_dip.jpg`).
- Round 2, the same at 60 m deep: the grooves are gone and the hollows are broad, but they read as soft parallel bands, with no merging seen (`s9_dip_r2.jpg`). **Stalled.**
- Round 3, the research's other route: the tree, then the existing stream-power run (36 s): real spurs and valleys at right angles to the crest (above). But they form a comb, evenly spaced and parallel, and still don't merge like C3's.

### 10 Second spur: kept
![Spur sections](../Visuals/m03-methods/s10_spur_r2_sections.jpg)
At 3400 m N the section has C3's shape: a spur about 600 m west of the crest, a hollow, then the crest. In plan view it is faint (`s10_spur_r2.jpg`), because the NW light runs along a NNW line, and C3's spur is faint there too. Two side findings: C3's upper dip slope is fuller than ours (700 m against 550 m at 700 E), and the tor carving notches the face (the dip at 1600 E).

### 11 East upland and hill: kept, partial
![Upland](../Visuals/m03-methods/s11_upland.jpg)
The upland now sits a Seed-drawn floor width past the apron toe, and the hill lands in the floor inside the Patch, on both layouts. Today it is a corner in Patch coordinates, with the hill outside. Still to fix at build: the valleys are too fine (raise the spacing), the hill should be long along the grain, and the upland should cover only part of the ridge's length (a drawn extent).

## Dropped methods, and why

| Form | Dropped | Why |
|---|---|---|
| 1 | Crest falls straight to the floor | Ridge fades out in the south; caused the "kink" reading |
| 1 | C3's swing tips as the default | Q3: C3 values live only in the preset |
| 3 | Cliff share drift with no floor | Takes the cliff to 1 m (2.6 km N) |
| 3 | Cliff drawn at 32 deg | 2 deg over the mark; noise breaks the band (round 1) |
| 4 | Carved joint network (today, rounds 1-2) | Invisible, then a crack network, not knobs |
| 8 | Bend from a flattened toe | Two rounds, no change: stalled |
| 9 | Ridged-noise weak zones (today); drawn tree (rounds 1-2); tree plus stream power (round 3) | Grooves; soft bands; comb. None merge |
| 10 | Parallel bump 550 m west | Lost in the slope; no hollow to set it off |
| 11 | Upland edge and hill in Patch coordinates | A C3 copy; misses the Patch on other layouts |

## Decided

**Form 9: method A** (author, 2026-11-22: "Form 9: A"). The other options were B, a flow run from irregular heads, and C, leaving it to erosion. Sketched in two rounds; kept, partial.

## Checks run

- `python -m relief.sketches.s1_crest`, `s3_cliff` (and `round2`), `s4_tors` (`round2`, `round3`), `s8_gullies` (and `round2`), `s9_dip` (`round2`, `round3`), `s9_dendry` (`big`, `round2`), `s10_spur` (`round2`), `s11_upland` from `Tools/`. Numbers above are from their output; each picture was read before writing its paragraph.
- `generator.py` and `erosion.py` unchanged (sketches swap functions only inside a `with` block).
- Not checked: other Seeds (Seed 42 only, standing ruling); step-gate rules on the sketched fields (`unverified`); the gully filter after real erosion (`unverified`).
