---
id: "m03-terrain-modelling-2026-11-11--grampians-generator"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-23T00:00:00.000Z"
modified: "2026-11-24T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "b20"
---
# Pure-seed Grampians generator (GrampiansRecipe)

Blocked by: none

**Standing author rulings** (copied unchanged from the parent card):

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
> "yes and please add this context to the global calude rules" (2026-11-23, agreeing to the narrowed form now in ~/.claude/CLAUDE.md, "The builder doesn't grade its own test")

**Author's request (2026-11-23), opening line verbatim:** "We are stopping all `fix7..fix14` coordinate-pinning work (`C3_PRESET`, `FIX6`, `F7A..F14`) and fixing the underlying pure-seed procedural generator in `relief/generator.py` so it generates authentic Grampians (Gariwerd) 4km × 4km terrain across any random seed—and exports clean, high-resolution heightmaps and PCG masks for Unreal Engine Mesh Terrain."

The request then lists four flaws to fix (warp order, single spine, coarse grid, erosion), the exact dial set, three exports per Seed, and validation by `check_field` plus distributions against C3 over Seeds 42, 101, 202 and 303.

## Test & pass requirements

1. No pins or map coordinates. All randomness comes from the Seed.
2. Warp is applied before the strata. The relief comes from Tools/forces strata, with hard Red Man Bluff and Mount Difficult over soft Silverband. Outliers form in the east valley.
3. `cell_m` is a dial: 4 m gives 1001². A 201² view is used for `check_field`. No `round_m`.
4. Numba stream power and thermal talus read hardness and joints.
5. Each Seed exports `heightfield_16bit.png` + json, `pcg_splat_rgb.png` and `pcg_flow_and_rims.png`.
6. Seeds 42, 101, 202 and 303 go through `check_field` and the distributions against C3, and a sheet is made.
7. The author judges the sheet. This is a look-and-feel card, so it stays `ready-to-test` until the author rules.

## Build notes

**Author verdict (2026-11-23):** "the current results fail the eye test". The card goes back to `in-progress`.

**State when work stopped (2026-11-23):**
- **Generator and exports:** the generator, the exports (1001² at 4 m, about 31 s per Seed), and `tests/test_generator.py` (5 pass) all exist.
- **Old generator:** kept as `relief/legacy_generator.py`, which is HEAD plus the uncommitted knolls change (off by default).
- **Erosion:** custom Numba, not Landlab as the brief says. Stream power acts only where upslope area is above 2e4 m², a channel-head threshold that removed the parallel combed gullies.
- **Validation bug:** the independent reviewer (opus) failed the validation. `gen/common.to20`'s `ndi.zoom` wrote 0 m into the last row and column of 1001² fields, so hypsometry was fixed at 1.77. Fixed in `grampians_check.to200`, but not re-run. `validation.json` and the sheet on disk come from the buggy run. The reviewer's correct re-score for Seed 42 is total 2.20 (hypsometry 0.61, slope 0.87, PSD 1.10).
- **check_field:** passed 8–10 of 21 rows per Seed.
- **Builder's read of the eye-test fail**, not yet confirmed by the author:
  1. Ridges are smooth planar slabs with clean sharp edges. C3's ridge belt is finely cut up everywhere.
  2. About 44% of the Patch is flat floor. C3 has low rolling ground almost everywhere.
  3. Geometric shapes no real range has: the Seed 42 bowl, the Seed 202 flat-topped mesa, crescent hooks in the east.
  4. Erosion barely shows: there are thin channels on the floor and no gullies on the ridges.
- **Unverified:** the Texture Patch and Landscape scales at 1001 px in the engine.

**Round 3 (author spec 2026-11-23, "combine our statistical calibration fixes with the missing Grampians geomorphology"):**

Built as specified:
- `macro_warp` set to 175/1800 and `CYCLE` to 0.15–0.45. An east upland rise (`east_upland_rise_m` 90, `east_upland_len_m` 1500, smoothstep) is added to `S["floor"]`.
- Lobe envelope (`ridge_pinch_strength` 0.35, `lobe_spacing_m` 1000), with saddles counted as cross-strike joints. Benches (`bench_step_strength` 0.5, `spur_frequency` treads).
- `A_CRIT` 1e3. Two orthogonal joint sets plus fissures (`fissure_depth_m` 8, `fissure_sharpness` 3). `debris_smooth_share` 0.02.
- Post-erosion rock texture on faces over 25°: Worley blocks and fBm.
- Detachment-only stream power replaced by sediment transport with deposition (`deposition_lobe_strength` 1.0), plus debris slump of deposits above 16° (`debris_slump_iters` 24). Mass balance is exact (test).

Decided while building:
- The Voronoi facets were first tilted planes. They made 15–30 m steps (crazy paving), so they became continuous Worley blocks.
- `JOINT_STRETCH` went from 2 to 4, because curving worm-track trenches appeared.
- The fissure default is 8 m (20 m was too deep).

Result: [sheet](../Visuals/m03-grampians-generator-round3-sheet.png), summary at `Tools/data/relief_out/grampians/validation_summary.md`.
- Score totals: 1.46, 2.37, 1.63 and 1.94 (Seeds 42, 101, 202, 303), against the corrected baseline of 2.20 (42).
- Hypsometry: 0.20–0.66.
- check_field: 7, 6, 8 and 11 of 21. Strike is −17° on 42 and −2° on 101. Asymmetry fails on all four, with against-dip slopes of 21–44°.

**Builder's eye read: fail, and stalled** (two rounds with no improvement in the look):
- The ridge is pushed against the west edge, and the east half is an empty plain.
- An even cobble skin covers the faces, and an orthogonal grid of trenches cuts the ridge.
- No branching drainage net shows.
- Seed 202 is a blocky mesa.

The distribution scores improved while the look got worse, so the score does not capture what fails the eye.

The independent reviewer was not run this round, because nothing is reported as passed.

## Build notes: hybrid round 1, seeded macro + Vicmap detail quilting (2026-11-23)

**Author's request (2026-11-23), verbatim opening:** "We are pivoting `relief/generator.py` to a Hybrid Seeded Macro + Example-Based Vicmap DEM Detail Quilting architecture."

![round 1 sheet](../Visuals/m03-hybrid-quilt-round1-sheet.png)

**What was built:**
- `Tools/relief/macro.py`: the round-3 strata, warp, lobes, outliers and east upland, with joints, fissures, ridged detail, rock facets, benches and erosion removed, Gaussian-blurred at σ 120 m. It reads no DEM (test). Dials use the author's defaults (scarp 38°, lobes 650 m, outliers 0.45, east rise 95 m starting 800 m east of the scarp toe, `MAIN_ACROSS` (0.35, 0.50)). `dip_deg` 25 and `ridge_spacing_m` 2300 are kept because the strata need them. `east_upland_len_m` is 1200 (95 m over 1200 m is 4.5° on average).
- `Tools/relief/quilt.py`: the stamp library is a 12 × 12 km block, C3 and its 8 neighbour tiles, of `grampians_clip_dem10m.tif` (Vicmap Elevation, CC BY 4.0, State of Victoria; the attribution ships in the app). The library includes C3, as the author asked (2026-11-23), so **C3 is not held out**: the distribution scores flatter the result. Detail = DEM minus Gaussian (σ 120 m), cut into 320 m stamps every 40 m in 4 strike-keeping variants (as read, N–S mirror, E–W mirror, 180°), about 343k stamps. Each stamp's descriptor is mean slope, facing across and along a 7.8° strike, and height between the local floor and top. No stamp's ground is used twice.
- Joining (decided while building, by picture):
  1. A plain minimum-error cut left height steps at stamp edges.
  2. Level-matching left a 320 m lattice on flat ground.
  3. A plane-match left horizontal bands.
  4. Cause: the σ 120 m residual holds wavelengths up to about 600 m, too long to join across an 80 m overlap.
  5. Fix: the detail is split again at σ 30 m. The **fine band** uses 320 m blocks, 80 m overlaps, top-24 by descriptor, Efros-Freeman tolerance 15%, the Seed picks, and a minimum-error cut feathered 1.5 cells. The **coarse band** uses half-overlapping sin² windows, each stamp matched to what is already laid down, summed and divided by √Σw² (variance-preserving). Randomly picked coarse stamps gave round blobs, so matching was added.
- Amplitude: 0.55 on flat ground, rising to 1 at 15° of macro slope.
- `generator.hybrid()` builds the macro at 10 m, quilts it, and resamples it cubic to 1001² at 4 m. `main()` runs it; the round-3 `generate()` stays for its tests. Timing is about 21 s per Seed.

**First independent review (opus): FAIL on "seam-free".**
- Curvature by position mod 16 peaked at 1.41–1.53× on all 4 Seeds; C3 gives 1.04. Seed 42's dip slope read as a checkerboard.
- Cause: coarse stamps matched to their neighbours are correlated, so the √Σw² normalisation lifted the overlap midlines by up to √2.
- Fix: normalise by Σw (sin² at half overlap sums to 1).
- The reviewer also found that the N–S and E–W mirror variants turned the 7.8° grain to −7.8°. The library now uses only "as read" and 180°, about 172k stamps.
- `test_no_block_lattice` was added (peak/mean at mod 16 and 24 must stay under 1.25), and the unregistered `slow` mark was dropped.

**Check run after the fix:** `python -m relief.generator` (Seeds 42, 101, 202, 303; about 11–20 s per Seed) and `pytest relief/tests/test_quilt.py` (4 pass).
- Lattice measure on the 10 m quilt: 1.05–1.15 at mod 16 and 24, the same as off-lattice controls (1.07–1.12) and C3 (1.05–1.11). On steep ground only: 1.07–1.10.

| | 42 | 101 | 202 | 303 |
|---|---|---|---|---|
| score total (round 3: 1.46 / 2.37 / 1.63 / 1.94) | 2.30 | 1.71 | 1.79 | 2.00 |
| hypsometry / slope / PSD | 0.19 / 0.57 / 1.28 | 0.17 / 0.72 / 0.75 | 0.28 / 0.62 / 1.00 | 0.26 / 0.67 / 1.03 |
| check_field | 9/21 | 9/21 | 9/21 | 8/21 |

Distributions are not held out (C3 is in the library). Totals did not improve on round 3. Before the fix, totals were 2.04 / 1.42 / 2.02 / 1.70 with the grid in place.

**Builder's eye read against C3** (480 px sheet and full 4 m crops):
- No checkerboard, lattice lines or stamp edges.
- A few short straight edges remain on the east face, off the lattice; they are probably real DEM features carried in (unverified).
- Slope texture reads as real ground, though softer than C3. The reviewer adds that the dip slope reads as rounded blobs and lacks C3's strike-parallel bedding grain.
- The remaining faults are confirmed by the reviewer with numbers:
  1. The east half is an empty flat plain on all 4 Seeds. On the east 3/8, the median slope is 2.4–3.8° against C3's 5.8°, and p90 is 10–13° against 18.9°.
  2. The scarp is a broad soft band 600–800 m wide, with a straight smooth apron at its foot. C3 has a sharp line, a mid-level bench, an east hill and western outlier ridges, and none of these appear.
  3. The hypsometry spike is mild: the modal bin holds 9–10% of the area against C3's 7.4%.

**What would move the picture next** (ideas, not done):
1. The macro needs C3's second-order forms (bench, east hill, outliers): the quilt cannot invent them.
2. Align stamps to the macro scarp, for example by matching on macro curvature or a distance-to-crest feature, so cliff stamps land on the crest line and re-sharpen it.
3. Rotate stamps to the local strike so that bedding grain runs parallel to it.

**Unverified:**
- the Unreal import of the 1001² exports;
- the source of the short straight edges;
- same Seed, same terrain on other machines.

**Second independent review (opus, after the fix): partial pass; status stays `in-progress`.**
- Pass:
  - Coarse lattice (mod 16): 1.05–1.10, within the controls; the old normalisation gave 1.46–1.54.
  - Strike is kept: only the as-read and 180° variants are used.
  - `test_no_block_lattice` fails on the old code (1.54) and passes on the new (1.15).
  - Exports are 1001² uint16, row 0 = south, deterministic, and match `hybrid()` to 0.008 m.
  - pytest: 4 passed.
- Marginal fail: a faint fine lattice (mod 24) remains.
  - Seed 42: 1.146 on all ground and 1.161 on steep ground, against a control max of 1.117 / 1.149.
  - Seed 101: 1.154 on steep ground, against a control max of 1.103.
  - It peaks just before the fine block boundary. One short edge on the Seed 42 scarp (about 50 rows at 4 m column 320) sits on that lattice.
  - Suspected cause: the step where the feathered cut mask meets "not yet laid" (`np.where(have, feathered, 1)`). Unverified.
- By eye: the layout matches C3. The scarp is a broad, blurry, pitted band, where C3 has a crisp continuous cliff. The dip slope lacks C3's bold gully ridges, and the east plain is too smooth.
- Next round: first, close the fine seam by extending the feather into the unlaid side. Then fix the macro (scarp sharpness, bench, east hill, outliers, east plain). The macro is the larger visual fault.

## Build notes: hybrid round 2, seam fix + macro forms (2026-11-24)

**Author's request (2026-11-24), opening line verbatim:** "Great work on the hybrid prototype—the radial power spectrum now matches C3 across all scales, and the western dip slopes have authentic Grampians debris-lobe texture. Let's apply four targeted fixes in `relief/quilt.py` and `relief/macro.py` so we can pass review and commit:"

![round 2 views](../Visuals/m03-hybrid-quilt-round2-views.png)

Sheet: [round 2 sheet](../Visuals/m03-hybrid-quilt-round2-sheet.png).

**What was built:**
1. **Seam (quilt.py):** fine-block corners now step `P - O ± JITTER_CELLS` (3 cells, the Seed draws each step), so seams have no fixed period. Overlaps vary from 5 to 11 cells. `_join` normalises the feather weights over laid ground only, and the laid side's weight fades to 0 over 2 cells before unlaid ground.
2. **Valley (macro.py):** a meandering thalweg (`VALLEY_EAST_M` 400 m east of the scarp toe, ±150 m meander over 1500 m) replaces the flat floor. Both sides rise at `valley_converge_slope_deg` 2.5°: the west side up to the toe, the east side over 600 m, then the east upland rise. The thalweg falls `valley_grade_m_per_km` 15 m/km southward (the old floor plunge). `macro.valley()` writes the PCG wet mask into the **B channel of `pcg_flow_and_rims.png`**: 1 on the thalweg, 0 at 250 m off it or 15 m above it.
3. **Scarp (macro.py):** `scarp_steepness_deg` is 58. The scarp and outlier faces, plus 80 m around them, are blurred at `SCARP_SIGMA_M` 25 m instead of 120 m, so the lip stays crisp. `bench_strength` 0.8 and `bench_height_share` 0.5 add a sine terrace on the scarp's height share. Toe, lip and height are unchanged; the risers either side steepen, so the face reaches 61–72°.
4. **East (macro.py):** 1–3 outlier hills per Seed (stream (seed, 9)), placed 900–1700 m east of the toe, 500–1200 m long, 55–110 m high, with a 10° west back and a 35° east face. Strike ridges on the SE upland (`se_ridge_relief_m` 30, 800 m across, stream (seed, 10)).

**Tests changed (decided, logged):**
- `test_no_block_lattice` now measures the detail (quilt minus macro) with the limit at 1.12 (was the full field at 1.25). Reason: the crisp macro cliff alone, with no blocks, scores 1.11–1.36 at mod 24.
- `test_macro_never_reads_a_dem_and_is_smooth` now skips ground within 200 m of any slope over 20°, because the cliff band is crisp on purpose. Off the cliff, the high-pass std is 2.4–3.3 m, against a limit of 8–11 m.

**Check run:** `pytest relief/tests/test_quilt.py relief/tests/test_generator.py` (10 pass). `python -m relief.generator` on Seeds 42, 101, 202 and 303 took about 20 s per Seed.

| | 42 | 101 | 202 | 303 | C3 |
|---|---|---|---|---|---|
| mod 24, full field, before → after | 1.146 → 1.084 | 1.088 → 1.190 | 1.091 → 1.086 | 1.096 → 1.095 | 1.106 |
| mod 24, detail only (after) | 1.086 | 1.112 | 1.090 | 1.097 | 1.095 |
| 0–2° share at 20 m, before → after | 0.21 → 0.10 | 0.22 → 0.14 | 0.25 → 0.16 | 0.20 → 0.10 | 0.11 |
| score total, before → after | 2.30 → 1.30 | 1.71 → 2.04 | 1.79 → 1.36 | 2.00 → 1.42 | |
| check_field | 13/21 | 9/21 | 11/21 | 14/21 | |

Seed 101's PSD term got worse (2.27).

**Builder's eye read against C3:**
- The scarp is now a crisp, continuous wall, but it is too even: a dark contour-packed band with none of C3's broken, buttressed lip.
- The bench does not show at sheet scale. Its tread is about 40 m wide.
- The valley trough reads on all four Seeds. The wet mask is continuous on 42, 202 and 303, and broken on 101.
- Outliers show on 42 and 303, but they read small and blob-like. None is visible on 202.
- The SE ridges barely show.

**Independent review (opus), round 2: FAIL as specified.** Scripts are in the session scratchpad `review/m1-m5.py`.
- **1. Seam: pass in substance.**
  - The detail measures 1.086 / 1.112 / 1.090 / 1.097 at mod 24, so Seed 101 misses the 1.11 wording.
  - mod 24 ranks only 4th–12th among mod 17–31, so it is not an outlier.
  - `_join` never blends toward unlaid zeros.
  - Measuring the detail is fair. The smoothness-test mask is too wide: it drops 29–35% of the Patch.
- **2. Valley: pass, but weak on Seed 202.** Both sides rise from the thalweg on 95–100% of profiles, and the thalweg falls 13–15 m per km south. The flats on 101 and 202 are still about 30–50% above C3's share.
- **3. Scarp: partial, and the bench fails.**
  - The steepest slope per profile has a median of 46.7 / 66.6 / 42.4 / 63.3°.
  - The lip is crisper only on 101 and 303.
  - The bench moves the macro by only 3–8.5 m, so it is invisible.
- **4. East: partial.**
  - There are 3 / 2 / 1 / 3 hills, and they are asymmetric.
  - Seed 202's only hill has its east face off the Patch.
  - The SE ridges are 24 / 24.5 / 16.6 / 19.1 m after the blur, so 202 and 303 are under 20 m.
- **Other:** the 5 failures in `test_legacy_generator.py` are untouched by this round. Whether they failed before is unverified.

**Round 2b (fixes after the review, 2026-11-24):**

![round 2b views](../Visuals/m03-hybrid-quilt-round2b-views.png)

- **Scarp slope:**
  - Cause: widths were set in strata space. The warp and the fold stretch that space by 0.4–1.8× against real metres, so 58° came out as 42–67°.
  - Fix: widths are scaled by the measured stretch `|∇(q · ridge_spacing_m)|`.
  - Result: the median steepest slope per row is now 55.0 / 56.6 / 56.2 / 56.7° in the macro.
- **Bench:** it is now a real 80 m tread (`BENCH_TREAD_M`) between two risers, replacing the sine remap. It shows on the sheet as a pale strip along the whole scarp.
- **Outliers:** the east face is kept at least 150 m inside the Patch. Seed 202's hill now shows.
- **SE ridges:** `se_ridge_relief_m` raised from 30 to 45.
- **Smoothness test:** the mask now covers only the cliff band (slope over 35°, plus 100 m).
- **Check run:** pytest 10 pass. Generator results:
  - Totals: 1.47 / 1.62 / 1.69 / 1.41.
  - check_field: 11 / 6 / 12 / 12 of 21.
  - Detail mod 24: 1.112 / 1.121 / 1.102 / 1.135. It ranks 3rd–11th of mod 17–31, and the measure's spread across periods reaches 1.14–1.20.
  - 0–2° share: 0.117 / 0.136 / 0.189 / 0.099.
- **Builder's read:**
  - The 1.12 target sits inside the measure's own noise, so it cannot tell a seam from no seam.
  - Seed 202's flats came back.
  - Seed 101's check_field fell to 6/21: the against-dip slope is now 29.8°.
  - The doubled scarp band reads very regular.
- Re-review pending.

**Independent re-review (opus), round 2b: partial.**
- **Scarp: pass.**
  - Median steepest slope per row: 54.8–57.4°.
  - Lip: 80–100 m.
  - Bench: two slope peaks show in 13–24 of 37 profiles.
- **SE ridges: pass.** 23–37 m after the blur.
- **Seam: pass on the evidence, fail on the wording.**
  - Detail mod 24: 1.10–1.14, ranking 3rd–10th of mod 17–31.
  - C3's own detail scores up to 1.118 at other periods.
  - Seed 303 moved 0.04 on macro changes alone.
  - The reviewer agrees the 1.11/1.12 target is below the measure's noise. It recommends a rank or z-score against mod 17–31 instead.
- **Valley: partial, and it regressed.**
  - The west side falls to the thalweg on 78–100% of profiles.
  - The low point wanders up to 294 m from the thalweg on Seed 303 (p90).
  - 0–2° share: 0.117 / 0.136 / 0.189 / 0.099 against C3's 0.107. Seed 202 is worst.
- **Outliers: partial.** Seed 303's hill 2 is inverted: back 20.6°, face 18.8°.
- **Other:** steep-rock share is about twice C3's (0.05 against 0.023). That was already true in round 2a.
- **Unchecked by the reviewer:** pytest, and Seed 101's check_field.
- **Status:** stays `in-progress`.

## Round 3 design (in progress, checkpoint 2026-11-24)

Author's request: one clean round of all the remaining review fixes plus the C3 landforms that are still missing. Every form gets a new dial and there are no coordinate pins. The check is the hillshades side by side with C3, not the aggregate scores. The seam test is now a rank test: spacing 24 (and 16) must not be the #1 peak among spacings 17–31. `image_JLS-7D.png` is not in the project, so the comparison uses the generated hillshades against C3.

**New dials (defaults):**
- Scarp: `scarp_lower_deg` 34 (talus riser below the bench), `bench_width_m` 100, `cliff_bay_depth_m` 170.
- West slope: `west_gully_depth_m` 60, `west_spur_wavelength_m` 550.
- Apron: `apron_width_north_m` 900, `apron_width_south_m` 250, `apron_step_ripple_m` 6.
- Valley: `ravine_depth_m` 18, `ravine_width_m` 80, `valley_rill_depth_m` 3.5.
- SE upland: `se_ridge_relief_m` 65.

**Real-metre east coordinate.** `er` is the signed distance transform from the main scarp toe, so its gradient is 1. The old `east` was in strata metres, stretched 0.4–1.8× by warp and fold (`ga`). That stretch caused the round-2b flats, the thalweg drift and the inverted outlier. The thalweg (`dx = er - e_t`), apron, upland and outliers now all use `er`. Seed 303's trough-to-thalweg drift went from 258 m to 9 m (p95).

**Apron and valley.**
- The toe-to-thalweg width `e_t` wedges from 900 m in the north to 250 m in the south, plus a meander.
- The apron is concave: 8° at the toe, easing to 2.5° at the thalweg.
- Both sides keep a cross-slope down into the thalweg, with no flat-capped zones.
- `relief` is reduced by the apron lift, so the crest height holds.

**Post-blur forms.** These are added after the macro blur and smoothed at `POST_SIGMA_M` 10 m:
- Ravine: a U profile on |dx|.
- West gullies: a V on the gully axis, deepening downslope. They reach full depth at 0.6 of the dip slope and are capped at 0.6 of the slope's height above the floor.
- South-apron bed steps: a sawtooth on strata metres, 45 m spacing.
- SE spurs: NW-trending ridged noise.

**Scarp.**
- Upper cliff at 58°, a tread `bench_width_m` wide, then the lower riser at 34°.
- Bays are broad sin² arcs on the lobe pattern. First try: sin^8 notches cut E-W walls. Second try: shifting the strata lookup moved the whole cuesta. Now only the lip is cut back (`ub` profile west of the old lip), so the dip slope stays.

**Outliers.**
- 1–2 per Seed, in separate along-strike halves.
- Each is 1000–1400 m long, with a 14° back and a 35° face.
- The back foot sits at least 300 m east of the thalweg (p90 of `e_t` along the hill) and the face stays inside the Patch.
- With no room, H and both widths scale down. At s = 0 the hill is skipped. This fixed Seed 303's "high - low < 0" crash.

**Rills.** These are delegated to a subagent. They go in `generator.hybrid` at 4 m after the zoom:
- Run `_flood`, then `_area_mfd`.
- Depth = `valley_rill_depth_m` × (0.4 + 0.6f), from about 5e3 m² of contributing area.
- Zero on slopes over 40°.
- `maximum_filter(3)`, then Gaussian σ 1 cell.

**Open issues (numbers at 10 m, before rills):**
- Ground over 40°: macro 0.034–0.041, quilted 0.036–0.046, against C3's 0.019. All of it is in the scarp band. The bays add about +0.012; `bench_height_share` 0.75 without bays gives 0.014. Next step: try narrower bay walls or a lower bay depth.
- Flat share under 2° is 0.04–0.08 against C3's 0.11. The convergence asked for removes flats; this is lower than C3, logged, not tuned.

**Remaining steps:** fix the steep share; merge the rills; run pytest, update the smoothness test to zero the post-blur dials, then the generator on 42/101/202/303; render the sheet and views against C3; send them to the author; get an independent opus review; then Build notes. No commit until the author rules.

### Round 3 result (2026-11-24, awaiting the author's picture review)

![round 3 views](../Visuals/m03-hybrid-quilt-round3-views.jpg)

Sheet: [round 3 sheet](../Visuals/m03-hybrid-quilt-round3-sheet.png).

**Changes since the checkpoint:**
- Bays now cut only the lip: an `ub` profile west of the old lip, so the dip slope stays. Scarp widths use the stretch `gb` of the bayed coordinate.
- New defaults: `cliff_bay_depth_m` 120 (was 170) and `bench_height_share` 0.65.
- `er` is smoothed at `ER_SMOOTH_M` 150 m. Before, distance-transform creases and rings round the bastions showed as arcs.
- The apron width is capped so the thalweg sits at least 400 m inside the east edge, with the cap smoothed along y over 600 m. Seed 303's north edge is only 510–770 m east of the toe, so its thalweg had fallen off the Patch.
- Rills landed in `generator._rills` (subagent), with `RILL_A0_M2` raised to 2e4 (5e3 combed 17% of cells).

**Checks:** pytest test_quilt + test_generator: 11 passed. Generator ran on Seeds 42/101/202/303.

| | 42 | 101 | 202 | 303 | C3 |
|---|---|---|---|---|---|
| flat < 2° | 0.035 | 0.060 | 0.038 | 0.082 | 0.109 |
| > 40° | 0.041 | 0.047 | 0.046 | 0.037 | 0.019 |
| trough off thalweg, p95 | 13 m | 20 m | 15 m | 20 m | — |
| score total | 1.62 | 1.38 | 1.74 | 1.34 | — |

**Builder's read** (`unverified`; no independent review yet):
- **Seed 303 ravine loop:** the ravine makes a looping bend in the north-east. It follows the `er = e_t` contour near the edge cap; smoothing the cap did not remove it. Stalled.
- **Steep ground (> 40°):** stalled at about 2× C3. Bays add about +0.012 however the bench is set, and two fixes did not move it.
- **Ravine look:** it reads as a crisp, even-width channel, more like a cut road than C3's broad trough.
- **Apron bed steps and west gullies:** both show as fine striations.
- **Flats:** lower than C3, as the convergence ask intended.

Status stays in-progress until the author rules on the pictures. Nothing is committed.

## Round 4 design: polish round (2026-11-24)

**Author's request (2026-11-24), opening line verbatim:** "Look at the 5-panel sheet—the western dip slopes, jagged cliff bays, east upland spurs, and overall histograms (`14–15/21` checks passing) are very close now. Execute one clean, comprehensive polish round in `relief/macro.py` that fixes all four items from your 'Still wrong' list alongside four final visual silhouette refinements from comparing `C3` side-by-side with the seeds—without adding any coordinate pins or trimming existing dials:"

Split: none. All five items live in `macro.py` and are judged on the same sheet.

| # | Item | How (macro.py) | Dials touched |
|---|---|---|---|
| 1 | Thalweg and trough | Thalweg = smoothed toe line per row (σ 800 m along y) + `e_t` wedge + a 2-sine meander (1500 / 2600 m). It is one x per row, so it cannot loop. `dx` = x − thalweg x. Apron and convergence use the local toe-to-thalweg width W = er − dx, so bastions narrow the trough. Ravine → broad trough: asymmetric `(1 − u²)²` U, west half-width 0.4 W (80–300 m), east 150–350 m (noise), depth `ravine_depth_m` × 0.7–1.3 along strike. Creek: new `creek_depth_m` 5.5 (4–7 m along strike), width `ravine_width_m` × 0.5–1.5. | `ravine_*` now mean trough depth and creek width; new `creek_depth_m` |
| 2 | Steep share and talus | Upper cliff 52° (was 58) over the top 35%. The lower riser becomes concave: `scarp_lower_deg` 30 at the bench edge, easing to `APRON_TOE_DEG` 8 at the toe (slope linear in distance). | `scarp_steepness_deg` 58 → 52, `scarp_lower_deg` 34 → 30 |
| 3 | Bastions and gorges | The broad lip-shifting bays are removed (they added +0.012 of > 40° ground and left thin fingers). V-notch gorges sit at the lobe saddles: cut = max(0, C − \|Δb\| tan 32°), C = upper-cliff height × ramp (0 at `cliff_bay_depth_m` back from the lip, full at the lip, 0 by the bench's far edge). Bench tread keeps `drop` > 0, so it always falls east; checked by the twin-lip count. | `cliff_bay_depth_m` now means gorge reach back into the plateau |
| 4 | Corduroy | Apron steps: phase warped by 150 m-wavelength 2D noise (±0.6 of a step), amplitude modulated along strike (0–1.3). Gullies: 2D warp of `bb` at 150 m (±80 m) on top of the existing one, depth modulated 0.4–1.2 along strike. | none |
| 5 | North-south plunge | Southern-third taper on relief (`y` < 1200 m): smoothstep to a share that brings the south-edge crest to 450–550 m. Value set from the band measure below. | new `south_taper_share` |

**Checks:** per-band p98 height (10 bands south→north) against C3; > 40° and 15–35° shares; twin-lip rows; thalweg single-valued by construction; pytest; generator on 42/101/202/303; `validation_sheet.png` against C3; independent opus review of the sheet and numbers.

### Round 4 result (2026-11-24, awaiting review)

**Built (macro.py):**
1. Thalweg: its own line, one x per row (toe line smoothed 800 m along y + wedge + 1500/2600 m two-sine meander), so it cannot loop. Ravine replaced by a broad asymmetric trough (west half-width 0.4 × local toe-to-thalweg width, 80–300 m; east 150–350 m) with a 4–7 m creek (`creek_depth_m` 5.5, new). Seed 303's NE loop is gone.
2. Caprock: `scarp_steepness_deg` 58 → 52, `bench_height_share` 0.65 → 0.70 (caprock = top 30%). Lower riser is a concave talus slope, `scarp_lower_deg` 30 easing to 8° at the toe.
3. Broad lip-shifting bays removed; V-notch gorges (32° walls) at the lobe saddles. `cliff_bay_depth_m` now sets how far a gorge reaches back into the plateau.
4. Apron steps and west gullies are domain-warped at 150 m and vary in strength along strike.
5. `south_taper_share` 0.35 (new): relief eases down over the southern 1200 m.
- Also fixed: `_outliers` crashed with "high - low < 0" when the scaled hill exactly filled the room (rounding).

**Decided while building (logged):**
- Steep share: the macro alone now sits at C3's level (> 40°: 0.014–0.019). The quilt doubles it to 0.027–0.034 (C3 0.023; round 3 0.040–0.050). Tried and reverted: halving quilt detail on steep macro ground (0.0303 → 0.0300, no change); a tighter cliff blur, `SCARP_SIGMA_M` 12 (worse, 0.034–0.038); a gentler talus top, 22–26° (no change). **Stalled at about −30%, not −50%.** Next method to try: the cliff stamps themselves (steep descriptors pick real C3 cliff detail, which lands on a macro cliff already there), unverified.
- Twin lip: the across-strike profile is monotone by construction (the tread falls about 25 m over 100 m). Row profiles still rise behind the lip on 23–71 of 401 rows, up to 24 m, with gorges off too: rows crossing lobe saddles obliquely. Judged on the picture, not by this count.
- Flats < 2°: 0.016–0.068 against C3's 0.099. The trough's sides remove floor flats. Not asked for this round; logged.

![round 4 views](../Visuals/m03-hybrid-quilt-round4-views.jpg)

Sheet: [round 4 sheet](../Visuals/m03-hybrid-quilt-round4-sheet.png).

**Independent review (opus), first pass: did not pass.** Criteria 4 and 5 passed; criterion 1 was partial; criteria 2 and 3 failed.
- Criterion 1: thalweg legs ran 43–55° off north. Seed 303 ran 930 m along the east-edge clamp.
- Criterion 2: over-40° share at the 4 m export is 0.029–0.038, only about 20–25% below round 3.
- Criterion 3, bug: the gorge front taper ran over the tread too, which left closed hollows at the gorge mouths. Seed 202 showed twin walls.
- Criterion 5: the south-third median top is 517–547 m (C3 558).
- check_field on Seed 202 re-measured 10/21, not 11/21.

**Fixes after the review:**
- The gorge front taper now runs over the upper riser only.
- The thalweg toe line is smoothed 1200 m, the combined line 300 m more.
- `scarp_lower_deg` 30 → 26: the 30° talus top shaded as a second wall below the bench.
- Check: pytest 11 passed. Generator on 42/101/202/303: check_field 14/16/13/15 of 21, totals 1.46/1.42/1.82/1.46.

**Re-review (opus): partial.**
- Gorge mouths: pass, no hollows.
- Twin walls on 202: pass (rows 0.33 → 0.05). On 101: partial (0.22 → 0.14; C3 0.03).
- Over-40° moved toward C3 on every Seed: 0.027/0.029/0.030/0.025 at 10 m.
- Thalweg: partial.
  - Legs are 29/34/44/49°. Seed 303 still runs 530 m on the clamp.
  - Bug: the re-cap after smoothing at macro.py:245 brings the flat run back.
- Not new: closed hollows 3–12 m deep on the plateau behind the gorge heads (gorge `back` cut, macro.py:340). Overall 60–123 hollows over 2 m per Seed; C3 has none.
- Seed 202's `crest_height_min` 747.9 FAIL is caused by the three fixes together. The crest finder swings 200–270 m on small edits.

**Still wrong (builder + reviewer):**
1. Over-40° share is stalled at about 1.2–1.3× C3. The quilt doubles the macro's share.
2. Thalweg legs on 202/303, and the clamp run.
3. Closed hollows behind the gorge heads.
4. Twin wall on 101.
5. The west dip slope reads lumpy against C3's smooth slope.

Status stays `in-progress`. Nothing committed.

## Round 5 design: sharp scarp, rough ravine, calm dip slope (2026-11-24)

**Author's request (2026-11-24), opening line verbatim:** "Look at `image_53HW6F.png` next to `C3`—we lost too much definition on the scarp and the valley ravine looks too smooth. Make these targeted fixes in `relief/macro.py` (and the post-quilt ravine shoulder pass):"

No split: all coupled. Every item is in `macro.py` (the shoulder pass is called from `generator.hybrid`) and all are judged on the same sheet. `image_53HW6F.png` is not in the repo; read as the round-4 sheet.

| # | Item | How | Dials touched |
|---|---|---|---|
| 1a | Sharp caprock | Upper cliff 52° → 68°, bench 100 → 45 m. Cliff blur `SCARP_SIGMA_M` 25 → 8 m, crisp-band pad 80 → 50 m so the lip and toe stay sharp. | `scarp_steepness_deg` 68, `bench_width_m` 45 |
| 1b | Apron under 18° | Talus top `scarp_lower_deg` 26 → 18, easing to 8° at the toe. Only the caprock band is over 40°. | `scarp_lower_deg` 18 |
| 1c | No caterpillar | Gorge cut at the crest is held to `GORGE_CREST_SHARE` 0.45 of the caprock height (full depth only on the face below the lip); reach back into the plateau 120 → 60 m. Notches bite the face, the rim stays continuous. | `cliff_bay_depth_m` 60, new `GORGE_CREST_SHARE` |
| 2 | Rough ravine | New `macro.ravine_shoulders(r)` at the 4 m export cell, added after the quilt and before the rills: 2-octave domain-warped noise (30 m and 15 m, warp 20 m), 5 m amplitude, in a band 10–90 m from the thalweg; plus tributary notches every ~110 m along strike (warped), V-shaped, 4 m deep, cutting through the band. | new `ravine_shoulder_m` 5, `tributary_depth_m` 4 |
| 3 | Calm dip slope | `west_gully_depth_m` 60 → 22, `west_spur_wavelength_m` 550 → 900. | both |
| 4a | Clamp run | The thalweg's east-edge clamp becomes a soft clamp (softplus, 150 m knee) before the 300 m smoothing; no hard cap after. | none |
| 4b | Gorge hollows | After the blur, closed depressions inside the gorges (dilated 60 m) are filled by priority flood (`generator._flood`'s fill, or a local one) with a 0.5 % drain slope, so each gorge head drains out the cliff face. | none |

**Checks:** pytest; generator on 42/101/202/303; > 40° share and talus share 18–40° vs C3; clamp-run length; closed hollows > 2 m inside gorges; whole-Patch contour pair vs C3; sheet against C3; independent opus review.

### Round 5 result (2026-11-24, not passed; awaiting the author's picture review)

![round 5 contours](../Visuals/m03-hybrid-quilt-round5-contours.png)

Sheet: [round 5 sheet](../Visuals/m03-hybrid-quilt-round5-sheet.png). Close-up: [C3 vs Seed 42 centre](../Visuals/m03-hybrid-quilt-round5-closeup.png).

**Built:** as the design table, plus after the first review: `scarp_lower_deg` 18 → 14 (with 18, 42-62 % of talus was over 18° after the quilt), `bench_strength` 0.8 → 0.95 (at 68° the tread fell about 27° and shaded as more cliff), shoulder noise 5 → 3 m led by a 45 m octave with a 100 m outer fade, notches run on into the creek, and `generator.hybrid` fills every closed hollow on the export after the rills. The thalweg's edge clamp is soft on the base line with the meander added after, plus a soft cap at +100 m where the toe itself is near the edge. The gorge-hollow fill in `macro.py` is a local grey reconstruction (`_fill`), because importing generator breaks the DEM-blind test.

**Checks (second run):** pytest 11 passed. Generator ran on 42/101/202/303. check_field totals 2.02 / 1.75 / 2.23 / 1.95.

| | 42 | 101 | 202 | 303 | C3 |
|---|---|---|---|---|---|
| > 40° share, 10 m | 0.0136 | 0.0255 | 0.0233 | 0.0166 | 0.0232 |
| 18-40° share | 0.201 | 0.197 | 0.233 | 0.232 | 0.274 |
| Closed hollows > 2 m, export | 1 | 0 | 0 | 1 | 0 |
| Flats < 2° | 0.032 | 0.074 | 0.036 | 0.044 | 0.099 |
| Thalweg run within 10 m of its max | 270 m | 190 m | 360 m | 190 m | |

**Independent review (opus), first run: did not pass.**
- 1 Scarp: partial. Caprock holds at the export: median 63.7°, p90 69-70°, 34 m wide. No caterpillar; Seed 202's slash is gone.
- 2 Shoulders: fail. They read as two crumpled-noise bands, and they pitted the ground.
- 3 Dip slope: partial, not measured.
- 4a Clamp: pass, 88 m on Seed 303 (was 530 m).
- 4b Hollows: fail on the export. 81-95 per Seed; the quilt and rills added them after the macro fill.
- The second run's fixes are not re-reviewed.

**Still wrong (builder, from the second-run pictures):**
1. The export fill leaves visible flat pans, for example Seed 202 at about (2.4, 2.4) km.
2. The ravine edge still looks serrated on Seed 202 in the north-east.
3. Biggest difference from C3: C3's scarp is a rough cliff zone a few hundred metres across. The Seeds draw it as one thin, uniform 34 m wall. The request asked for a short, sharp wall, and that moves it away from C3's contours.
4. Macro hollows not caused by gorges (2-12 per Seed) come from the trough, gullies and upland. The export fill hides them.
5. strike_deg fails on 42 (-1.6) and 303 (15.9).

Status stays `in-progress`. Nothing committed.

### Round 5 reverted (2026-11-24)

**Author, verbatim:** "jeez this is worse than the previous version"

Reverted `macro.py` and `generator.py` to round 4. Kept only the thalweg edge-clamp fix: a soft clamp on the base line, with the meander added after it. Round 5's code is saved outside the repo in the session scratchpad (`round5_code/`).

Lessons:
- One 34 m wall at 65-70° reads as a thin line. C3's cliff zone is a few hundred metres across, so a sharp edge has to come from rough rock on a wide face, not from a narrow one.
- Noise in a narrow band beside the thalweg reads as a seam.
- Filling every hollow on the export leaves flat pans.

**Checks:** pytest 11 passed. Generator ran on 42/101/202/303: totals 1.51 / 1.49 / 1.94 / 1.46 (round 4: 1.46 / 1.42 / 1.82 / 1.46).
- > 40° share: 0.029 / 0.031 / 0.027 / 0.023 (C3 0.023).
- Thalweg run within 10 m of its maximum: 270 / 100 / 330 / 40 m. Seed 303 was 530 m on the clamp.

Pictures: [contours](../Visuals/m03-hybrid-quilt-round4b-contours.png), [sheet](../Visuals/m03-hybrid-quilt-round4b-sheet.png). The round-4 "Still wrong" list stands, minus the clamp run.

### Review of the files outside generator, macro and quilt (2026-11-24)

Two independent opus reviewers, read-only. Each finding was proved with a script; the builder re-checked the top ones. Not fixed yet.

**Yardstick (the scores the author sees):**
1. `gen/common.py:28` `to20` writes 0 m into the last row and column of grids that are not 400 or 200 cells. This caused the old hypsometry stuck at 1.77. Live validation avoids it through `grampians_check.to200`. `gen/stages.py:87` and `gen/render.py:21,39` still call it. Re-checked by builder: a flat 500 m, 1001 grid gives min 0.0.
2. `landforms/measure.py:343-380,420,433` `crest_height_*` pools every 20 m-proud crest, spurs included. On Seeds the crest breaks into 3-13 short pieces. Seed 303's median moves 583 / 654 / 709 m with the threshold; C3 moves under 9 m. These rows are mostly noise on Seeds.
3. `strike_deg` passes only within about 6° of C3, because the band is C3's own sub-windows. C3 rotated 5° fails, and so do real windows C2, C4, C5 and C6. Real windows pass only 6-10 of 21 check_field rows, so "14/21" is not a gap to real terrain. Seed 101's FAIL is false (its crest line is at 0.2°); Seed 42's is real.
4. `gen/score.py:81-85,201` `tex.fine_relief` is clipped at 3.0 on every Seed: a fixed +0.33 in each texture total.

**Inputs and tests:**
5. `macro.py:297` and `quilt.py:184` both draw from stream `(seed, 11)`, so the gully noise and the stamp picks are not independent. Re-checked by builder.
6. `test_quilt.py:62-64`: the lattice test's per-16 half cannot fail, and the per-24 half misses a plain lattice. `test_quilt.py:24`: the smoothness limit is loose; +8 m of 30 m noise still passes.
7. `test_generator.py` mostly tests the round-3 `generate()`. Nothing tests that `hybrid()` gives the same field for the same Seed. The reviewer checked by hand that it does, on this machine.
8. There is no requirements or lock file, so same terrain on another machine is `unverified`. numpy does not promise its streams stay the same across versions.

**Found fine:**
- Perlin and warp math.
- Strata dip direction.
- DEM loading: C2-C6 are aligned and have no nodata.
- Orientation: flipped once, consistently.
- C3 is not in its own reference spread.
- 4 m to 20 m block mean.

### Round 6 handoff (2026-11-24)

**Author, verbatim:** "but this has not had a full review of the code. Everything needs to be reconciled and noted as tasks for fixing to be taking to a new session"

The gen prompt, the external review, both opus reviews and the round-5 lessons are reconciled into one ordered list: `Resources/Docs/Handoff/m03-round6-reconciled-tasks.md`. Order: yardstick, rills, lobes and west slope, scarp (by picture), breaching, cleanup. Nothing is built. Code stays at round 4b.

## Phase 2 Run 1: valley-floor rills and pit breaching (2026-11-24)

**Author's message, verbatim (2026-11-24):**

> Phase 1 is approved—having the two-part gate SHA-256 frozen and verified against negative controls gives us a reliable ruler.
> Before starting Run 1, add two quick notes to `ARCHITECTURE.md`:
> 1. In §5 Run 2 (Scarp), clarify that the `170–220 m` escarpment comprises `~90–120 m` of `> 30°` caprock cliff (matching `C3`'s measured `100 m` in the frozen Part B gate) plus `~90–110 m` of `20°–30°` rocky upper talus, so Run 2 widens the `34 m` wire cliff without failing the frozen `> 30°` row.
> 2. Add a Phase 3 Unreal Integration Gate after Phase 2 cleanup to verify `Seed 42`'s exported `heightfield_16bit.png` and PCG masks inside Unreal Engine Mesh Terrain + PCG (orientation, Z-scale, cliff mesh shading, and rock/flora placement).
> Now execute Phase 2 Run 1 (single landform/fix per `ARCHITECTURE.md` §5):
> * Restrict `_rills()` in `relief/generator.py` strictly to gentle valley-floor ground (`slope < 9°` and on the valley floor only, removing `ndimage.maximum_filter(depth, 3)`), and reuse the valley distance from `macro` rather than running `_structure(r)` three times per seed.
> * Confirm both the Round-5 ravine shoulder noise and flat-pan depression fill remain absent, and add least-cost outlet breaching for closed pits deeper than `4.0 m` only (1-cell outlet path, zero flat-pan filling).
> Run `pytest`, regenerate `SEEDS = (42, 101, 202, 303)` against the frozen gate, run the fresh opus reviewer, and pause to show me the whole-Patch contour pair vs C3 and the updated 5-panel sheet before starting Run 2.

**Landform:** valley-floor rills. **Visible fault:** rills cut combed lines across every slope under 40° (dip slope, apron, east upland), not only the valley floor; closed pits can sit in the floor with no outlet.

**Design (builder's choices, logged; the author may overrule):**
- Valley floor = east of the main scarp toe (`er > 0`), west of where the east upland rise starts (`dx < VALLEY_HALF_M`, 600 m east of the thalweg), and off the outlier cuestas (outlier height under 1 m). Rills cut only there and where slope < 9°.
- The `maximum_filter(depth, 3)` widening is gone; the 1-cell gaussian stays so no rill is a 1-cell crack.
- `macro.macro_parts(r)` returns the macro grid plus the thalweg distance, the thalweg height and the floor mask from its one `_structure` call. `hybrid` zooms them to 4 m (linear). `macro.valley` takes them, so the wet mask no longer runs a second `_structure` at 4 m. `macro()` returns the same array as before.
- Breaching (`generator._breach`): find closed depressions on the priority-flood surface; for each deeper than 4.0 m, a least-cost (Dijkstra, cost = metres cut) path runs from its lowest cell to the nearest lower cell or the edge, and the path is lowered to a straight descent. Cells are only lowered, never raised; no depression is filled; pits of 4 m or less are left. Repeats up to 8 passes for nested pits.
- Absent-check (grep, 2026-11-24): no ravine shoulder noise and no fill in `macro.py`/`generator.py` live paths. `_flood`'s filled surface is used only for flow routing; `quilt.py`'s `filled` is stamp coverage; the fill-first deposition in `_transport` is round-3 code not called by `hybrid`.

### Run 1 result (2026-11-24, ready-to-test: awaiting the author's picture ruling)

![contours](../Visuals/m03-phase2-run1-contours.png)
![sheet](../Visuals/m03-phase2-run1-sheet.png)
![change](../Visuals/m03-phase2-run1-change.png)
![SW close-up](../Visuals/m03-phase2-run1-closeup.png)

| Seed | Part A | Part B | Score total (Phase 1 → Run 1) | Rilled share (old → Run 1) | Pits > 4 m (before → after) | Deepest breach cut |
|---|---|---|---|---|---|---|
| 42 | 12/12 | 9/14 | 1.69 → 1.64 | 9.0 % → 2.3 % | 49 → 0 | 66 m |
| 101 | 12/12 | 11/14 | 1.81 → 1.80 | 12.5 % → 2.3 % | 32 → 0 | 29 m |
| 202 | 12/12 | 11/14 | 1.92 → 1.89 | 10.0 % → 2.3 % | 55 → 0 | 38 m |
| 303 | 12/12 | 10/14 | 1.87 → 1.77 | 10.3 % → 2.1 % | 41 → 0 | 35 m |

- No gate row changed (all 132 booleans equal the Phase 1 baseline). Frozen sha256s match.
- pytest `relief/tests` + `landforms/tests`: 93 passed, 8 xfailed, 0 failed (7 min 51 s). New tests: `test_rills_only_on_gentle_valley_floor`, `test_breach_deep_pit_only_never_raises`.
- `_structure` now runs once per Seed (in `macro_parts`); the 4 m wet mask reuses its dx and thalweg height.

**Reviewer (fresh opus, 2026-11-24): PASS WITH CONDITIONS.** All six criteria hold. It rebuilt the old pipeline for Seed 42 and matched the baseline heightmap to 0.008 m, so macro and quilt are unchanged. Conditions:
1. **Deep 1-cell slots (author decision).** 51 slots on Seed 42; 22 deeper than 10 m, max 66 m, 4 m wide, straight 8-direction lines (visible in the SW close-up). They add 32–45 cells over 60°. `tex.cliff_heights` worsened on 3 of 4 Seeds (link unconfirmed). This is the spec's literal "1-cell outlet"; Lindsay's method caps breach depth. Fix options need the author's words: cap the depth (leave deeper pits), or widen and soften cuts deeper than ~5 m.
2. Change picture clipped at ±3 m hid the slots: **fixed**, cuts > 5 m now overlaid in black.
3. Rill leak: the 1-cell blur after the gate puts 13–15 % of rilled cells on ≥ 9° ground (max 2.5 m). Accept as the soften, or gate after the blur.
4. Note: the deep pits come from macro (18 over 4 m, up to 23 m) and quilt (raises to 48, up to 62 m). Generator breaching hides them; worth its own card.
5. Note: the floor mask includes the concave apron; the 9° gate does the limiting there.
6. ARCHITECTURE lines 6 and 24 now mention breaching: **fixed**.

Builder's verdict: built as specified; not passed until the author rules on condition 1 by picture. Nothing committed.

### Run 1b: breach cap and rill re-mask (2026-11-24)

**Author's message, verbatim (2026-11-24):**

> "Good catch by the reviewer—definitely cap the breach depth; 66 m deep, 4 m wide vertical slots will break Unreal mesh normals and PCG cliff-rim masks.
> Finish Phase 2 Run 1 (keeping Run 1 isolated from Run 2 per `ARCHITECTURE.md` §5) with these three exact edits in `relief/generator.py`:
> 1. Cap breach depth at `6.0 m` (`BREACH_MAX_M = 6.0`) & soften laterally: In `_pits()` / `_breach()`, breach only closed depressions whose depth is between `BREACH_MIN_M = 4.0` and `BREACH_MAX_M = 6.0` (leaving deep `> 6 m` structural basins behind the west crest unbreached rather than carving 66 m slots through ridges—log a follow-up note for those deep west-ridge pockets), and widen/soften any `4–6 m` breach path across `1–2` cells (`gaussian_filter` sigma `1.0`) so it reads as a natural gully notch instead of a 1-pixel razor cut.
> 2. Enforce the `< 9°` slope mask after softening `_rills()`: Re-apply `(slope < RILL_MAX_DEG) & (floor > 0.5)` after `ndimage.gaussian_filter(depth, 1.0)` in `_rills()` so `0%` of rilled cells spill onto `> 9°` ground.
> 3. Update `ARCHITECTURE.md` & verify Run 1: Note the `4–6 m` breach cap in `ARCHITECTURE.md` §2 & §3.2, re-run `pytest`, regenerate `SEEDS = (42, 101, 202, 303)` against the frozen gate, run the fresh opus reviewer, and pause to show me the updated Run 1 5-panel sheet and SW close-up so I can sign off Run 1 before we start Run 2 (Scarp)."

**Design (builder's choices, logged):**
- Pit depth = priority-flood depth (spill height minus lowest cell), as `_pits` already measures it. Breached: 4.0 < depth ≤ 6.0. Deeper pits are left closed, and `main()` reports how many remain and how deep.
- Soften, per pass: cut = height before the pass minus height after. Widen with a 3-cell max filter, then `gaussian_filter(sigma=1.0)`. New height = min(path-cut height, before − softened cut), so the 1-cell bed still drains. A neighbour is never lowered below the lowest bed cell next to it (3×3 min of the bed). That stops the widening digging new side pits on the pit flank. Lowers only.
- Rills: incision = gaussian(depth, 1.0), then set to 0 wherever slope ≥ 9° or floor ≤ 0.5 (slope from the pre-rill z, the same gradient the gate uses).
- Tests: the breach test plants a 5 m pit (breached), an 8 m pit (left closed, untouched) and a 3 m pit (untouched); it checks lowers-only and that the cut is wider than 1 cell. The rill test asserts no incision on ≥ 9° or off-floor cells.
- Follow-up note: the deep (> 6 m) closed pockets come from macro and quilt (Run 1 review note 4). They are a separate card, not generator work.

**Changes the build made to the design (logged):**
- A straight descent to the end cell cut 8–18 m even on 4–6 m pits (the end cell is often far lower). The bed is now near-flat at the pit bottom (Lindsay), and a pit whose outlet would still cut > 6 m is left closed: 1–3 per Seed.
- A hard zero after the blur left 2–3 m lips between neighbour cells where a rill met the 9° line. Now the blurred depth is multiplied by a taper: 0 on masked cells, rising to full over 3 cells (`RILL_EDGE_CELLS`). Masked cells stay at exactly 0.
- The crack test bound `d2 < 0.5·depth` became `< 1.0·depth`. Held inside the 5-cell test floor, the rill is a 5-cell V (0.73·depth). A 1-cell crack scores ~2·depth, so it still fails.

### Run 1b result (2026-11-24, ready-to-test: awaiting the author's picture ruling)

![SW close-up](../Visuals/m03-phase2-run1b-closeup.png)
![sheet](../Visuals/m03-phase2-run1b-sheet.png)
![contours](../Visuals/m03-phase2-run1b-contours.png)

| Seed | Part A | Part B (Run 1 → 1b) | Score total (Run 1 → 1b) | Rills on ≥ 9° (pre-rill slope) | Notches / deepest cut | 4–6 m pits left | Basins > 6 m left (max) |
|---|---|---|---|---|---|---|---|
| 42 | 12/12 | 9 → 9 | 1.64 → 1.63 | 0 % | 11 / 5.93 m | 3 | 35 (64.2 m) |
| 101 | 12/12 | 11 → 11 | 1.80 → 1.84 | 0 % | 6 / 5.66 m | 1 | 25 (27.4 m) |
| 202 | 12/12 | 11 → 10 | 1.89 → 1.89 | 0 % | 12 / 5.91 m | 3 | 39 (36.2 m) |
| 303 | 12/12 | 10 → 10 | 1.77 → 1.78 | 0 % | 8 / 5.88 m | 3 | 30 (30.3 m) |

- pytest `relief/tests` + `landforms/tests`: 93 passed, 8 xfailed, 0 failed (8 min 18 s). Frozen sha256s match. No cell raised.
- The 66 m Run 1 slot in the SW close-up is gone; that pocket stays closed (blue outline).

**Reviewer (fresh opus, 2026-11-24): PASS WITH CONDITIONS.** Criteria 1, 3, 4 and 5 met; criterion 2 partly met. Findings:
1. **Notch rim (author's picture call).** The notch is ~3 cells (12–14 m) wide, but its rim is hard: median 1.8 m step, max 4.3 m, about 45° over one cell. It reads as a box notch, not a razor cut. If it looks too sharp: let the flank clamp reach 2 cells (`minimum_filter(bed, 5)`).
2. Docstring still said "straight descent": **fixed**. ARCHITECTURE said "3–5-cell notch": **fixed** to ~3.
3. The 1–3 pits left per Seed come from Dijkstra minimising total cut rather than deepest cut. A minimax path might open some of them. Not done.
4. The 6 m cap is checked per pass; the total cut measures ≤ 5.93 m on all Seeds, but no test guards it.
5. 0–2 notches per Seed end inside another closed basin (they drain into it, not out).
6. Rills on the exported heightmap: 28–32 % of rilled cells read ≥ 9° there. These are the rills' own banks (3.5 m deep, ~27° walls), not spill. The floor now has steep-sided rills.
7. Seed 202 Part B loss (against-dip slope 11.964 vs band 11.969): the raw macro+quilt field already fails. Run 1 passed only because rills spilled onto steep ground, which is the bug this run fixes. So this is band-edge noise, not a lost landform.

Follow-up (separate card): deep closed basins (25–39 per Seed, up to 64 m) behind the west crest, made by macro and quilt.

Builder's verdict: built as specified, plus the two logged changes; not passed until the author rules on the close-up. Nothing committed.

**Author sign-off (2026-11-24), verbatim:** "Run 1b is signed off—the 66 m slots are gone, breach cuts stay cleanly under 6.0 m (`5.66–5.93 m`), and the valley-floor rills look clean (`image_Ao0Phs.png`). Don't spend another sub-round on the 1.8 m notch rim (log a note to widen the clamp to 2 cells during Run 5 cleanup if needed)."

Run 5 cleanup note: if the notch rim reads too hard, widen the flank clamp to 2 cells (`minimum_filter(bed, 5)`).
