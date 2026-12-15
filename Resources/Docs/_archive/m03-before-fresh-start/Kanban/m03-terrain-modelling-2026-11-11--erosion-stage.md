---
id: "m03-terrain-modelling-2026-11-11--erosion-stage"
status: "ready-to-test"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "b11v"
---
# Stage 3 erosion on the forces stack, with pictures through the run

Source: erosion and checker grill 2026-11-19, rounds 1 and 2 (M03 card). Picture of the choices: `Resources/Docs/Explainers/m03-erosion-grill.md`.

Blocked by: none ([forces-slice](m03-terrain-modelling-2026-11-11--forces-slice.md) verified).

Owns: `Tools/erosion/` (new), `Tools/data/erosion_out/`, this card. Reads, never edits: `Tools/forces/` (verified), `Tools/sim/` (frozen reference).

## What it builds

- **Method (round 1 Q1):** the frozen Landlab loop's parts (FlowAccumulator D8 with depression routing, FastscapeEroder, TaylorNonLinearDiffuser), in new code under `Tools/erosion/`, fed by `Tools/forces`: each cell's erodibility comes from the rock the forces lookup finds at that cell's current position in the stack.
- **Relief (round 1 Q2):** the start surface is a flat cut through the stage 2 stack standing **H** above the valley floor. H stands for what is left of the thrust pile, topped up by rebound (M02 stage 5, long stripping). H = 600 m, flagged placeholder (minimum implied by C3 relief 607 m), never tuned. **E3** late uplift 175 m (midpoint of 100-250 m, `Research/m03-terrain-modelling-2026-11-11--late-uplift.md`), plain even raise, applied over the last part of the run (timing placeholder).
- **Rock (round 2 Q3):** K hard 1e-8, soft 3e-7, m 0.5, n 1 (`unverified`, sandstone-erodibility-k). Model time is worked out from these rates before any run: soft valleys can cut about H deep while hard ridges survive. The sum goes in Build notes.
- **Grid (round 1 Q3, round 2 Q5):** 20 m cells, 4 x 4 km (200 x 200). All four edges fixed at base level; no inflow ring.
- **Seed (round 2 Q4):** Seed 42 only (author: more Seeds are for the final build). The Seed picks the squeeze bearing inside E-W to NW-SE and adds 2 m start roughness (placeholder, never tuned). Seed is the only randomness.
- **Forces dials for this card (placeholders, author may change):** west dip 25 degrees, 3 thrusts, fold off, other forces placeholders as in forces-slice.
- **Not in this card:** scree and apron (E4, deferred to the fine-detail pass), granite (F4), notches (F5), Unreal.

## Test & pass requirements

1. **Hypothesis first** (round 2 Q1), in Build notes before code: the stack standing H above the valley floor plus E3, eroded by river cutting by rock and creep, gives north-south cuesta ridges on the hard packages (steep east faces, gentler west faces, valleys on the Silverband). Wrong if crests do not sit over hard rock in the cross-section, or there is no east-west slope asymmetry.
2. **Gate first** (round 2 Q2): the same model time at 50, 100 and 200 steps. Settled if 100 vs 200 median absolute height difference is under 10 m and crest cells move at most one cell (placeholders). Expected: table of both numbers. **If it fails, stop and report**; the orchestrator re-briefs for hardness emulation (round 1 Q1).
3. **Pictures through the run** (author): one contact sheet for Seed 42, frames left to right: (1) flat stack, (2) after thrusts and tilt, (3) start surface cut H above the valley floor, (4-8) erosion at 20, 40, 60, 80, 100% of model time. Each frame: cross-section across the ridges with rock colours below the surface line, plus a hillshade of the Patch; labelled with model time and dials; one height scale for every frame. Plus the gate's three final frames side by side. PNG plus a 480 px JPEG under 60 KB. Expected: present.
4. **Outputs** (round 2 Q6): final heightfield as GeoTIFF (20 m) and a 16-bit PNG in the card 11 format (`Tools/data/spike_heightfield/heightfield_201.json` and the card 11 Build notes). Expected: both files, format stated.
5. **Seed only randomness:** run Seed 42 twice; heightfields identical. Cross-machine sameness `unverified`.
6. **Trace:** table of each rule (E1 river cutting by rock, E2 creep, E3 late uplift, H long stripping) to the function that applies it and its research row; E4 named as deferred. Expected: no rule missing.
7. **Tests pass:** `Tools/.venv/Scripts/python.exe -m pytest Tools/erosion/tests -q`.
8. **Look and verdict:** hypothesis verdict and a short autopsy; the author judges the pictures, so the card stays `ready-to-test` until they rule.

## Build notes

### Hypothesis and model time (written 2026-11-19, before any code)

**Right if:** a flat surface standing H = 600 m above the valley floor (H placeholder, never tuned), cut through the tilted hard-soft-hard stack, then eroded by river cutting that is 30 times faster in soft rock than hard (K soft 3e-7, hard 1e-8, `unverified`), plus creep, plus 175 m of even late uplift, gives north-south cuesta ridges on the hard packages: steep east faces, gentler west faces, valleys on the Silverband.
**Wrong if:** crests do not sit over hard rock in the cross-section, or there is no east-west slope asymmetry.

**Model time, worked out from K and H before any run.** River cutting rate E = K x A^m x S (m = 0.5, n = 1; A = catchment area in m2 with unit runoff, so K is per year; slope S).
Reference reach (a placeholder pick, not measured): A = 2 km2 = 2e6 m2 (Patch is 16 km2), so A^0.5 = 1414; S = 0.1 (about 6 degrees).
- Soft: E = 3e-7 x 1414 x 0.1 = 4.2e-5 m/yr. Time to cut H = 600 m: 600 / 4.2e-5 = 14 Myr.
- Hard: E = 1e-8 x 1414 x 0.1 = 1.4e-6 m/yr. Time to cut 600 m: 600 / 1.4e-6 = 425 Myr.
- Pick **T = 20 Myr**. Soft valleys could cut 4.2e-5 x 20e6 = 840 m (more than H, so they reach the floor); hard ridges lose 1.4e-6 x 20e6 = 28 m (they survive). 
- E3 late uplift 175 m over the last 25% of T (5 Myr), so 3.5e-5 m/yr, about the size of soft cutting (4.2e-5). The 25% is a timing placeholder.
- Steps for the gate: 50 / 100 / 200 steps = 400,000 / 200,000 / 100,000 years each.
- Creep (the card gives no value): diffusivity 0.001 m2/yr and critical slope 1.0, the frozen sim's untuned placeholders. Flagged, never tuned.

### Build and first gate try (2026-11-19): crest part FAILED with my own crest definition (superseded by "Gate re-measured" below)

Code: `Tools/erosion/model.py` (`run`: Landlab FlowAccumulator D8 + depression routing, FastscapeEroder with K per cell from the `forces.lookup` package at the cell's current height, TaylorNonLinearDiffuser, even E3 uplift), `metrics.py` (crest and gate measures), `gate.py` (`python -m erosion.gate` from `Tools/`). Setup as the card: 201 x 201 nodes (200 x 200 cells of 20 m), all four edges fixed at 0, start surface H = 600 m + 0..2 m roughness, forces dials dip 25 / 3 thrusts / fold off, Seed 42, T = 20 Myr, E3 175 m over the last 25%. Seed 42 gave squeeze bearing 124.8 degrees (NW-SE end of the range, so ridges run roughly NE-SW, not north-south). Output: `Tools/data/erosion_out/seed42_steps{50,100,200}.npz` and `seed42_gate.json`.

Wall times: 50 steps 15.3 s, 100 steps 23.3 s, 200 steps 42.6 s. No run over 1 minute.

**Gate table (req 2), same 20 Myr model time:**

| Pair | Median abs height difference (pass: under 10 m) | Crest cells within 1 cell (pass: all) | Crest max shift | Crest p95 shift |
|---|---|---|---|---|
| 100 vs 200 | **3.7 m, pass** | **86.3% of 249, FAIL** | 7 cells (140 m) | 4 cells |
| 50 vs 200 | 7.6 m | 71.1% of 256 | 14 cells | 8 cells |

Verdict: the height half passes, the crest half fails as built. Caveat: "crest cell" is my placeholder definition (the card gives none): a local maximum along the squeeze bearing, at least 10 m above the mean of the cells 5 steps either way. The crest result depends on that choice (diagnostic on the saved 100 vs 200 fields, nothing re-run): prominence 10 m gives max 7 cells (fails); 30 m gives 69 cells, 91% within 1 (fails); 60 m gives 38 crest cells, max shift 1 (passes). I did not pick one; the threshold is a design choice for the orchestrator or author.

Other numbers from the 200-step run (for the hypothesis, not a verdict): height p5 / p50 / p95 / max = 65 / 631 / 776 / 776 m. Over half the Patch is still the untouched start surface plus the 175 m uplift (775 m); erosion in 20 Myr has cut valleys but not consumed the plateau. Crest cells over hard rock 79% against 79% of all cells being hard (no enrichment at this crest definition). Median slope on faces looking along +s (east-ish) 0.28 against 0.42 on west-ish faces (the opposite of "steep east faces"); with bearing 124.8 "east-ish" is only roughly east. Not interpreted; pictures not made.

Not done because the gate failed: picture sheets (req 3), final GeoTIFF and 16-bit PNG (req 4), the Seed-twice check (req 5), trace table (req 6), pytest tests (req 7, `Tools/erosion/tests/` has only `conftest.py`), verdict and autopsy (req 8). All `unverified`.

Choices I made that the card did not settle (all placeholders, never tuned): creep diffusivity 0.001 m2/yr and critical slope 1.0 (frozen sim's untuned values); E3 timing last 25%; bearing range 90 to 135 degrees read from "E-W to NW-SE"; start roughness is raw uniform noise with no smoothing; drainage area used directly with no rainfall factor (K per year); points outside the stack take the nearest package; creep deposits are not tracked as soft rock; the model-time reference reach (A = 2 km2, S = 0.1). Cross-machine sameness `unverified`.

### Gate re-measured with the checker's crest rule (author ruling, round 3, 2026-11-19): PASSED

Crest cells now come from the landform checker's tracing rule (`Tools/landforms/measure.py` `trace_crests`: highest cell within 5 cells across the ridge, 20 m above both ends, lines of 5+ cells; read-only, its constants and `_sample` imported). `trace_crests` does not return cell positions, so `erosion/metrics.py crest_mask` rebuilds the same mask from those constants; a test checks its cell count equals the sum over `trace_crests` crests. Re-measured the saved fields (no new runs): `python -m erosion.remeasure`, output `Tools/data/erosion_out/seed42_gate_checker_crest.json`.

| Pair | Median abs height difference (under 10 m) | Crest cells | Within 1 cell (all) | Max shift |
|---|---|---|---|---|
| 100 vs 200 steps | 3.7 m, pass | 35 | 100%, pass | 1 cell |
| 50 vs 200 steps (not required) | 7.6 m | 34 | 100% | 0 cells |

Gate passes. 35 crest cells is few; the gate is a loose test of the crests, which are short. The 200-step run is the main run.

### Build notes: pictures, outputs, checks

Run: 200 steps x 100,000 yr (T = 20 Myr), Seed 42, bearing 124.8 degrees. Code: `Tools/erosion/{model,metrics,gate,remeasure,plot,outputs,finalise,determinism}.py`, tests `Tools/erosion/tests/test_erosion.py`.

- **Req 3 pictures:** `Tools/data/erosion_out/seed42_run.png` (8 frames, 2 columns, read left to right then down; each frame a cross-section along the squeeze bearing through the Patch centre with rock colours below the surface line, plus a map of the surface rock shaded by hillshade; frames 1-2 show rock at the flat cut, unshaded) and `seed42_run_480.jpg` (480 x 1260 px, 57,545 bytes). Gate finals side by side: `seed42_gate.png`, `seed42_gate_480.jpg` (34,912 bytes). One height scale (-400 to 850 m above the valley floor) in every section. Frames 4-8 are 4, 8, 12, 16, 20 Myr. Checked the render of `seed42_run_480.jpg` once: found cut-off frame titles and a header overlapping frame 1's title; fixed by shortening them and added `check_text` in plot.py, which fails on text outside the figure or overlapping long labels (passed on the final render; I did not look at the final image or the gate sheet). Whether they look right is the author's call.
- **Req 4 outputs:** `Tools/data/erosion_out/final_seed42/heightfield.tif` (float32, 201 x 201, 20 m, north-up, no CRS, pixel centres 0 to 4000 m) and `heightfield.png` (16-bit grey, 201 x 201, value = h / 1000 m x 65535, row 0 = south, as card 11) with `heightfield.json` (card 11 keys). Heights are metres above the valley floor. Read back: tif shape (201, 201), res 20.0; png mode I;16, size (201, 201); a test checks both match the field to within one quantisation step (0.015 m).
- **Req 5 Seed only randomness:** re-ran Seed 42 at 200 steps: identical to the first run (max abs difference 0.0), wall 42.2 s. Test also shows seed 7 differs. Cross-machine sameness `unverified`.
- **Req 7:** `Tools/.venv/Scripts/python.exe -m pytest Tools/erosion/tests -q`: `9 passed in 4.85s`. Covers seed-only randomness, edges held at 0 and no NaN, uplift total 175 m in the last 25% for 50/100/200 steps, K follows the rock at the cell's height (and uplift lowers the stack position), crest rule equals the checker's trace, crest shift of a field against itself is 0, file round trip.
- Run times: gate runs 15.3 / 23.3 / 42.6 s; pictures about 8 s; second 200-step run 42.2 s. None over 1 minute.

### Trace (req 6)

| Rule | Function | Research row |
|---|---|---|
| E1 river cutting by rock | `model.run`: FastscapeEroder (m 0.5, n 1) with K per cell from `model.package_at` (forces `lookup`) via `HARD` | erosion rules in `Research/m03-terrain-modelling-2026-11-11--terrain-rules.md` L2 (K hard 1e-8, soft 3e-7 `unverified`, sandstone-erodibility-k); stack from the forces card (B1, F1, F3). I did not re-open the research doc, rows taken from the card. |
| E2 creep | `model.run`: TaylorNonLinearDiffuser (D 0.001, slope_crit 1.0, placeholders) | terrain-rules L3 creep (card: nonlinear-creep). Not re-read. |
| E3 late uplift 175 m | `model.uplift_in_step` (even raise, last 25%, edges held), applied in `run`; `u_cum` shifts the rock lookup | `Research/m03-terrain-modelling-2026-11-11--late-uplift.md` (100-250 m midpoint). Not re-read. |
| H long stripping | `Params.H` start surface 600 m above the valley floor, `run` start surface | `Explainers/m03-erosion-grill.md`, round 1 Q2 (placeholder, never tuned) |
| E4 scree and apron | not built: deferred to the fine-detail pass (card) | n/a |

No rule missing.

### Slope by facing direction (author ruling 3), 200-step field

Faces looking down-slope toward +s (against the dip, the scarp side) against -s (with the dip); cells at least 5 degrees steep, core only; 29.7% of core cells are flatter than that.

| Facing | Area share of core | Median slope |
|---|---|---|
| Against the dip (+s) | 16.2% | 40.4 deg |
| With the dip (-s) | 23.5% | 32.0 deg |
| Along strike | 30.6% | 41.8 deg |

### Req 8: verdict and autopsy

**Hypothesis: not refuted, only weakly supported.** Neither "wrong if" condition triggered: all 34 crest cells sit over hard rock (79% of core cells are hard), and faces against the dip are steeper than faces with it (40.4 against 32.0 deg). But the evidence is thin: 34 crest cells, a third of the Patch is flat plateau, over half the Patch is still the start surface plus 175 m of uplift, and the rock map shows the Patch is mostly Red Man Bluff with Silverband only as thin stripes in the north-west, with no Mount Difficult at the surface. So "valleys on the Silverband" is barely tested and the picture reads mainly as the edges cut into a plateau. The author judges the pictures.

Autopsy: the model-time sum (T = 20 Myr) was right for soft cutting but the start surface covers the Patch's hard rock far from the edges, so little of the interior is touched. My first crest definition was too noisy to gate on; the checker's rule is a firmer one. Step convergence passed at 100 vs 200 steps here, unlike the frozen sim (different setup: fixed-edge cliff, 20 m cells). Unverified: other Seeds, cross-machine sameness, trace research rows not re-opened.
