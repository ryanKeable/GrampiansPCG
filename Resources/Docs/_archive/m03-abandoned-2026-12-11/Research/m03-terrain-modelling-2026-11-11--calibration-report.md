# Calibration report (in progress): tuning stopped at the round cap

Card `m03-terrain-modelling-2026-11-11--calibration-run`. Written 2026-11-18. **Status: tuning hit the 12-round cap with 4 of 11 tuning statistics still outside tolerance. The check set has NOT been scored (0 scorings).**

## Summary

- I ran the offline Landlab simulation 72 times (12 rounds x 6 variants, Seed 42) against the tuning window C3 only. Heights are compared relative to each field's own lowest cell (your call).
- Best recipe so far (`Tools/calibrate/best_so_far_recipe.json`): **7 of 11** tuning statistics inside tolerance (relief, slope p90/p99, height p5/p25/p50/p95 pass).
- Still failing: height p75 (sim 255 m vs real 175 m), median slope (8.4° vs 10.3°), slope p10 (0.5° vs 2.0°) and hypsometric integral (0.34 vs 0.22).
- Plain reading: the sim makes the right amount of relief and steepness but too much of the Patch sits on high ground. The real C3 is mostly low valley floor with a few high ridges; the sim gives a low floor plus a wide high band. That is a shape of the rock stack (hard and soft bands are equal thickness) more than a dial problem. (My reading, `unverified`.)
- Round 1 showed the placeholder K values (3e-7 and lower) were about 100x too weak: erosion never beat the start noise, so relief just followed the noise amplitude. Working K is about 3e-5 (soft) and 3e-7 (hard), with thick layers (900 m) and a gentle dip (intensity 0.3, 24 degrees).
- I did not run the scoring: your stop rule says score once all tuning statistics are in tolerance, and they are not. Decision needed from you below.
- Whether it looks like the Grampians is your call: `Tools/data/sim_out/calib/r09/b/compare.png` (real C3 vs sim hillshade, same light and scale, plus histograms). I rendered it but did not look at it (image size hook); I only read the numbers.

## Result for the best recipe (round 9, variant b), against C3

| Statistic (height = metres above own minimum) | Real C3 | Sim | Gap | Tolerance | Result |
|---|---|---|---|---|---|
| height_m.p5 | 24.45 | 27.71 | 3.257 | ±3.667 | pass |
| height_m.p25 | 58.11 | 57.04 | -1.065 | ±8.716 | pass |
| height_m.p50 | 96.29 | 92.88 | -3.408 | ±14.44 | pass |
| height_m.p75 | 175.3 | 255 | 79.65 | ±26.3 | **FAIL** |
| height_m.p95 | 406.1 | 407.7 | 1.628 | ±60.91 | pass |
| relief_m.p95_minus_p5 | 381.6 | 380 | -1.629 | ±57.24 | pass |
| slope.median_degrees | 10.34 | 8.371 | -1.971 | ±1.551 | **FAIL** |
| slope.percentiles_deg.p10 | 1.973 | 0.475 | -1.498 | ±0.2959 | **FAIL** |
| slope.percentiles_deg.p90 | 30.38 | 31.96 | 1.585 | ±4.557 | pass |
| slope.percentiles_deg.p99 | 45.53 | 38.84 | -6.693 | ±6.83 | pass |
| hypsometry.hypsometric_integral | 0.2239 | 0.3371 | 0.1132 | ±0.05 | **FAIL** |

Tolerance: ±15% of C3's value; ±0.05 for the hypsometric integral. Slope p50 is the median, listed once. Height min/max and relief max-min are not gated.

## Round log (best variant per round; full tables are in `Tools/data/sim_out/calib/rNN/result.json`, git-ignored)

| Round | Best | In tolerance | Loss (mean gap/tolerance) | Dials set (others at base: rainfall 860, bearing 90 range 80-100, Seed 42, 20 steps) |
|---|---|---|---|---|
| 1 | d | 2/11 | 3.10 | `{"timeStep":500000,"upliftRate":0.0001,"kBase":1e-7,"kCap":3e-9}` |
| 2 | c | 3/11 | 4.80 | `{"timeStep":500000,"upliftRate":0.00002,"kBase":0.00001,"kCap":3.3333333333333335e-7}` |
| 3 | e | 3/11 | 4.56 | `{"timeStep":500000,"upliftRate":0.00002,"kBase":0.00003,"kCap":0.000001,"layerThickness":200}` |
| 4 | d | 4/11 | 2.37 | `{"timeStep":500000,"upliftRate":0.00002,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.2}` |
| 5 | c | 4/11 | 2.60 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.2}` |
| 6 | d | 4/11 | 2.29 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3}` |
| 7 | a | 6/11 | 1.99 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3,"noiseAmplitude":80}` |
| 8 | a | 7/11 | 1.79 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3,"noiseAmplitude":80,"criticalSlope":0.6}` |
| 9 | b | 7/11 | 1.30 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3,"noiseAmplitude":120,"criticalSlope":0.6,"diffusivity":0.005}` |
| 10 | f | 5/11 | 1.61 | `{"timeStep":500000,"upliftRate":0.000025,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3,"noiseAmplitude":120,"criticalSlope":0.6,"diffusivity":0.005}` |
| 11 | d | 7/11 | 1.32 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3,"noiseAmplitude":120,"criticalSlope":0.65,"diffusivity":0.005}` |
| 12 | a | 6/11 | 1.35 | `{"timeStep":500000,"upliftRate":0.00003,"kBase":0.00003,"kCap":3e-7,"layerThickness":900,"intensity":0.3,"noiseAmplitude":120,"criticalSlope":0.7,"diffusivity":0.005}` |

What each round learned (my reading):
- R1: uplift and K at placeholder strength changed nothing; relief followed start noise (noise 150 gave relief 292 vs 100).
- R2-3: K up 30x to 100x gave real incision. Hypsometric integral stuck near 0.5.
- R4-5: thick layers (900 m) and gentle dip (intensity 0.2) cut the high-ground share.
- R6-7: uplift 3e-5 and start noise 80 raised slope and relief into range.
- R8-9: slope cap 0.6 and creep 5e-3 pulled slope p90 into range.
- R10-12: local nudges; results are sensitive (layer thickness 700 broke everything), so the 7/11 plateau is not a smooth optimum.

## Limits (stated, not hidden)

- Dials are fitted to one window (C3) and one Seed; this does not show the model is right elsewhere. Seed-to-Seed spread not measured.
- Cross-machine determinism `unverified`. All runs are on this machine.
- Every K, uplift, creep and layer value above is calibrated against one window only and not independently sourced: `unverified`. Schemas were NOT updated, so placeholders remain in `Resources/Schemas/terrain/**` until you decide.
- The 4 failing statistics may be limited by structure the dials cannot change: hard and soft layers are equal thickness, there is no deposition (no alluvial floor), and the finish step does not apply scree or outwash.
- Squeeze bearing 90 used as given; the 153.4/333.4 vs right-angle question is unresolved and I did not test it.
- Search was by hand-picked variants, not an automated optimiser; a better recipe may exist.

## Decision needed

1. Score anyway on the check set (1 scoring, 7/11 tuning)? 2. Or change the rules first (candidates: hard/soft thickness ratio dial, an alluvial/outwash floor, K-contrast by layer, granite share), then re-tune? 3. Or relax tolerance on p75/hypsometry (your call; I won't loosen it).

How to reproduce: `Tools/.venv/Scripts/python.exe Tools/sim/run.py Tools/calibrate/best_so_far_recipe.json --out <dir>` (Seed 42, ~4 min). Reproducibility of a second run not yet re-checked for this recipe.
