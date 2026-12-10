# M03 data gate: form 2a, candidate f2a_try1 (2026-11-30)

**Summary.** The candidate f2a_try1 (valley-floor rills cut only on the trunk path) passes the code tests (D1), the east-range decoupling test (D2), the stripe-regularity check (D5), and the determinism check (D7). The data gate does not pass yet. D3 has one regression against base_e1 (Seed 42, Part B, with_dip_area_percent: 36.815 to 36.286, band 36.573-49.270), though none against base_1130, the reference VALIDATION names. D4 fails on the candidate in the same cells that already fail on base_e1, and the candidate is strictly worse in three cells by 0.001-0.002 m. D6 is rendered for the reviewer. Seeds 42, 101 and 202 only; Seed 303 was not reported.

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | pytest -m fast | PASS | 27 passed, 52 deselected, exit 0 (`Tools/data/relief_out/f2a_try1_d7/d1_pytest.log`) |
| D2 | east_range decoupling | PASS | `test_decouple.py::test_east_range_moves_only_the_east`: 3 passed. I did not inspect the test's 1 cm threshold. |
| D3 | frozen gate vs base_1130 | PASS | 0 regressions; 2 newly passing (see below) |
| D3 | frozen gate vs base_e1 | FAIL | 1 regression: Seed 42 B with_dip_area_percent |
| D4 | scale bands | FAIL | Candidate fails 8 cells; base_e1 fails the same 8. Candidate is strictly worse in 3 cells (see table). |
| D5 | regularity | PASS | Peak 0.000 for C3 and all three Seeds, so all pass (<= C3 + 0.15). Sanity check: detector returns 0.83 on synthetic 300 m stripes and 0.01 on noise. |
| D6 | whole-Patch contour pair | RENDERED | `Tools/data/relief_out/f2a_try1/relief_sheet.png` (C3 | Seed 42, colour and grey). JPEG preview: `Tools/data/relief_out/f2a_try1/relief_sheet_small.jpg`. Visual verdict left to the reviewer. |
| D7 | determinism | PASS | heightfield_16bit.png sha256 identical for run a, run b and f2a_try1/seed_42: `a2999914a877d71b...e64a4` |

## D3 regression lists

Bands are from `Resources/Schemas/landforms/gate.json`.

**vs base_1130 (the VALIDATION reference): no regressions.**
Newly passing:
- Seed 42, B strike_deg: ref 13.174 (fail, band -1.178 to 12.813); cand 10.799 (pass)
- Seed 202, B crest_sharpness_m: ref 115.0 (fail, band 105.0 to 112.5); cand 110.0 (pass)

**vs base_e1 (the previous form): one regression.**
- Seed 42, B with_dip_area_percent: ref 36.815 (pass, band 36.573 to 49.270); cand 36.286 (**fail**)

Newly passing: none.

## D4 scale bands (std of z - gauss(sigma), metres; box 1700 0 3300 4000, C2 compare box)

Band: s=1 0.236-1.087; s=3 1.096-4.008; s=6 2.581-7.810; s=12 5.296-14.091.

| Seed | s=1 (20 m) | s=3 (60 m) | s=6 (120 m) | s=12 (240 m) |
|---|---|---|---|---|
| C3 | 0.836 | 3.083 | 6.007 | 10.839 |
| 42 cand (base_e1) | 0.777 ok (0.794) | 3.421 ok (3.433) | 7.643 ok (7.650) | 16.080 FAIL (16.078) |
| 101 cand (base_e1) | 0.998 ok (1.010) | 4.680 FAIL (4.688) | 11.400 FAIL (11.404) | 25.923 FAIL (25.922) |
| 202 cand (base_e1) | 1.142 FAIL (1.154) | 5.239 FAIL (5.247) | 11.892 FAIL (11.895) | 25.632 FAIL (25.631) |

Worsened vs base_e1 (strictly larger, by 0.001-0.002 m): Seed 42 s=12; Seed 101 s=12; Seed 202 s=12. All other cells improved slightly. The base_e1 fail set is identical to the candidate fail set, so the D4 failures are inherited, not new.

Note: the band rule in VALIDATION is "each Seed within the band". The candidate fails that rule. The no-worsen rule is what the form is judged on, and it is broken only by the three tiny s=12 increases.

Outputs: `Tools/data/relief_out/f2a_try1/numbers_f2a_gate.json` and `Tools/data/relief_out/base_e1/numbers_f2a_gate.json`.

## D5 regularity (autocorrelation peak, bearing 107)

| | Peak | Lag |
|---|---|---|
| C3 | 0.000 | 0 m |
| 42 / 101 / 202 (candidate) | 0.000 | 0 m |
| base_e1 | 0.000 | 0 m |

No positive autocorrelation lobe after the first zero crossing, so no repeat is detected in any of them. The detector itself works (synthetic stripes 0.83).

## D7 determinism detail

heightfield.json differs from the stored f2a_try1/seed_42 only in `git.diff_sha256`. The two D7 runs match each other exactly. The working-tree diff has changed since f2a_try1 was generated, so the code state is not the same as when the candidate was built. The export itself is identical.

## Not run, or caveats

- D6 visual judgement is for the fresh opus reviewer under VALIDATION §3, not this report.
- The D2 test was run by node ID and I did not read its threshold.
- Seed 303 was excluded from every check above, as requested. The run folder still contains its data.
- The D3 regression against base_e1 is a fail under the rule "no row that passed before the run fails after it" if base_e1 counts as the "before" state. VALIDATION names base_1130 as the D3 reference, so D3 passes under that reading.
- Outputs written: `Tools/data/relief_out/f2a_try1/numbers_f2a_gate.json`, `Tools/data/relief_out/base_e1/numbers_f2a_gate.json`, `Tools/data/relief_out/f2a_try1/relief_sheet.png` and `relief_sheet_small.jpg`, and `Tools/data/relief_out/f2a_try1_d7/` (a, b, a_stdout.txt, b_stdout.txt, d1_pytest.log).
- The base_e1 numbers file is a new file in a folder marked read-only for this task. It was requested by the D4/D5 instruction, but it is noted here.
