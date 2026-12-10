# M03: review of the visual-audit prompt, and who owns what

**Summary (2026-11-24).**
- The idea is sound. A frozen script that measures each visible fault against C3 can replace round-by-round picture checks. It is the usual route (a metric gate before a human look).
- As written, the prompt will most likely **reach iteration 3 with checks failing, then commit anyway** and mark Phase 2 complete. Four causes:
  1. The tolerances come from C3 alone. Nothing checks that real tiles C2 and C4–C6 pass them. Phase 1 hit this trap with `check_field`: real windows passed only 6–10 of 21 rows.
  2. Three of the five checks measure detail under 250 m. That band belongs to the frozen `quilt.py`, and the prompt only allows macro dials to move.
  3. It changes four landforms at once (scarp, lobes, west gullies, crest bow) plus the masks. That is the Round 5 failure: when the result is wrong, nobody can tell which change caused it.
  4. "12 of 14 Part B rows" is a new bar. No Seed has reached it (they sit at 9–11 now), and most of those rows don't depend on the forms being changed.
- Fix: audit the audit first, then change one form per iteration, guided by the checks, and commit only on a pass. You look at one picture at the end, not one per round. The revised prompt is in §4.
- Part 2 (§5–§7) sets out who owns what, so the same traps don't come back.

## 1. What holds up (checked against the code)

| Prompt claim | Code at `c41975e` + working tree | Verdict |
|---|---|---|
| Revert Run 2 to `c41975e` | The working-tree diff in `macro.py` is exactly Run 2 (talus tier, `bench_height_share` 0.60) | OK. Keep the Run 2 card notes and PNGs: they hold the lesson (§5.6) |
| One broad face, no bench | The Run 2 reviewer measured C3: about 250 m of > 20° ground at 26–33°, with no bench on about 80 % of C3's crest lines | Supported by evidence |
| Decouple gorge depth from caprock | `macro_parts` gorge = `(1 − bench_height_share) · rel · lobe`. Run 2 raised gorge volume ×2.3–2.7 | Real bug, right fix |
| `bench_strength = 0`, `bench_width_m = 0` | `tr = 0`, `drop = 0`; `np.maximum(tr, 1e-9)` guards the divide | Works. You also need `scarp_steepness_deg` ≈ 30 and a lower `bench_height_share`, and the prompt does not set these |
| Lobes: Perlin at 950 m | Over 250 m, so guardrail 3 holds | OK. Update the §2.1 table: `GORGE_WALL_DEG` 32 → 22, bay depth 120 → 70 |
| West gullies 1200 m, 40 m smoothing | Currently 550 m, under `POST_SIGMA_M` 10 m | OK, but it replaces your earlier 450–650 m ruling: update §2.1 |
| Mask thresholds 28–34° | `generator.masks`: R = `(s − 38)/4`. C3 has about 10.5 % of its ground over 30° at 10 m, so 4–12 % cliff cover is plausible | OK. This is a `generator.py` edit, not macro. Update the `heightfield.json` mask text and ARCHITECTURE §6 |

## 2. What breaks, and the fix

| # | Problem | Why it fails | Fix |
|---|---|---|---|
| 1 | Tolerances set on C3 alone | A band no real tile passes is unpassable. A band that a flat plane passes means nothing (the Phase 1 lesson) | **Audit the audit:** C2–C6 must pass under leave-one-out bands. Flat, tilted-plane, fBm, the Run 2 output and a 34 m wire cliff must each fail their target check. Freeze `visual_audit.json` with a sha256, as `gate.json` is |
| 2 | Checks 2–4 measure the quilt's band | Check 4's 20–100 m high-pass is exactly quilt's residual (σ 120 m), and quilt is frozen. Contour tortuosity at 10 m is mostly quilt detail. Quilt scales its detail by macro slope, so macro moves these checks only through slope (`unverified` how much) | Measure checks 2–4 at **> 120 m** (on the field blurred at σ 60–120 m, the macro's band), or ask the author to unfreeze quilt. Otherwise the run stalls as Run 2 did |
| 3 | C3 is in the quilt library | Detail copied from C3 flatters any C3 comparison | Report each check vs C3 **and** vs the held-out mean of C2/C4/C5/C6, as `texture_vs` does today |
| 4 | Fixed 450/500/550 m contours | Seed crest heights swing from 583 to 709 m, so on some Seeds those heights hit the apron or the bench | Use contours at 30/50/70 % of the local scarp height (toe to lip) |
| 5 | FFT peak-to-median ratio | Terrain spectra are red (power falls with frequency), so the lowest frequency bin always wins. One 4 km line holds only about 4 cycles at 950 m | Detrend, divide by a fitted power law, and keep 300–1500 m wavelengths. Average over 5 lines along the face |
| 6 | "Horizontal ladder ribs" | An FFT along strike finds evenly spaced gorges, not bands that run along the contours | **Assumed:** the ribs are the even `sin^8` saddle spacing at 650 m. If they are bands along the contours, the check belongs on the across-strike profile |
| 7 | 4 forms + masks in one iteration | Guardrail 6. The cause can't be found | One form per iteration, in a fixed order. Each check names the one form that owns it (§6) |
| 8 | "Commit at iteration 3 regardless" | Commits failing work as "Phase 2 complete" | Commit only on a pass. Otherwise stop with the audit table and one picture |
| 9 | Part B ≥ 12/14 | No Seed has reached it, and most rows don't depend on these forms (crest heights, plunge, hypsometry) | Rule: **no Part B row that passed at `c41975e` fails**, and `cliff_band_width_m` passes on all Seeds. Part A stays at 12/12 |
| 10 | Outliers: 1–2 Seeds, ≥ 35 m | `_outliers` skips a hill when there is no room (`s ≤ 0`) and shrinks H. Today some Seeds may already fail this | Measure the live Seeds first. If one fails now, this is a separate bug, not a regression |
| 11 | Gully depth 25 m vs 45 m north and 15 m south-west | Contradictory as written | Depth 25 × a smooth ramp from south to north (about 0.6 → 1.8), like `south_taper_share`. It is a dial, not a coordinate pin |
| 12 | "Detrend xw drift" | Something bows the crest, but it is not yet shown to be the warp (the fold field or the toe line might do it) | Check the cause first. Zero each term on Seeds 42 and 303 and see which one moves the bow |
| 13 | Block-average 4 m to 10 m | 2.5 is not a whole number | Average 5 × 5 blocks to 20 m (as the gate does), or compare the 10 m `z10` before the upsample |
| 14 | Archive keep-list | Missing: `_breach_path`, `_pits`, `hybrid_parts`, `hybrid`, `main`, `SEEDS`, `DI`/`DJ`, `MFD_P`, `HMAX_M`, the rill and breach constants. `test_generator.py` lines 25–60 use the round-3 `generate` and `hardness` | Keep everything `hybrid_parts`, `main` and `export` reach. Move the round-3 tests next to the archive |
| 15 | "Clean up the repo" | `GeminiReview/`, the m06 card and the research doc are not this work and may belong to another session | Touch only the relief files and the M03 card |
| 16 | No reviewer | The builder writes, tunes and judges `visual_audit.py`, which breaks guardrail 7 | A fresh opus reviewer checks the script against the criteria **before** tuning, and the final pass **before** commit |

## 3. Can it converge in 3 iterations?

- **Likely to pass:** check 1 (scarp profile), check 5 (strike and bow), check 6 (mask cover) and check 7 (outliers). They depend on macro dials directly.
- **At risk:** checks 2–4. Measured at 10 m they mostly see quilt detail. Measured in the macro band (fix 2 above), they become reachable.
- With 4 Seeds, each iteration takes about 10–15 min to generate and measure, plus about 8 min of pytest at the end.

## 4. Revised prompt (drop-in)

> **Step 0: Audit the audit (no dials move).** Build `Tools/relief/visual_audit.py`: checks 1–7 as specified, with these definitions:
> - Contours at 30/50/70 % of the local scarp height.
> - Checks 2–4 measured on the field blurred at σ 60 m.
> - The FFT whitened by a fitted power law over 300–1500 m wavelengths and averaged over 5 lines.
> - Seeds compared as 5 × 5 block means at 20 m.
>
> Set each band from C2–C6 using leave-one-out (where the author gave a ± range, take the wider). Pass when C2–C6 each pass every check, and flat, tilted-plane, fBm, the Run 2 output (from the working tree) and a 34 m wire cliff each fail their target check. A fresh opus reviewer confirms. Freeze `visual_audit.json` with a sha256 test.
>
> **Step 1: Revert** `Tools/relief/macro.py` to `c41975e`. Keep the Run 2 card notes and PNGs.
>
> **Step 2: One form per iteration, at most 3 iterations per form,** in this order:
> 1. Scarp (check 1, cliff_band row).
> 2. Lobes and gorges (checks 2, 3).
> 3. West slope (check 4, item 9).
> 4. Crest bow, after a cause check (check 5).
> 5. Masks (check 6).
>
> Each iteration runs the 4 Seeds, the frozen gate and the audit. A form is done when its checks pass and nothing earlier regresses: Part A 12/12, no Part B row that passed at `c41975e` fails, and checks 6 and 7 hold. If a form stalls (3 iterations with no movement on its check), stop and report.
>
> **Step 3: Only if everything passes:** a fresh opus reviewer gets the code, the criteria and the raw outputs. Then archive the round-3 code. Keep everything that `hybrid_parts`, `main` and `export` reach, and move the round-3 tests with it. Run pytest and `python -m relief.generator`. Update ARCHITECTURE.md (§2.1 table, §3, §5 rules, §6 masks), commit, and send me **one** 5-panel sheet and the contour pair for sign-off.
>
> **If anything fails:** no commit. Send the audit table, the failing check and the one picture.
>
> **Guardrails unchanged:** no `quilt.py` edits, no coordinate pins, no flat fills, no noise under 250 m in macro. Touch only `Tools/relief/` and the M03 card.

---

# Part 2: responsibilities, so we stop falling into these traps

## 5. Who owns what

| Role | Owns | Never |
|---|---|---|
| **Author** | Landform intent, the sign-off on the final picture, rulings that change a frozen file or a guardrail | Per-round dial review (the audit replaces it) |
| **Orchestrator session** (this one, one per milestone run) | The card, the order of forms, starting builder and reviewer, the stop and commit decision | Writing or tuning the generator itself during a build wave |
| **Measure builder** (one session or subagent per measure change) | `visual_audit.py` and `gate.py`, until frozen | Touching generator dials. Grading its own measure |
| **Form builder** (one per form) | That one form's code and dials in its layer | Editing a measure, another form or another layer |
| **Reviewer** (fresh opus, no builder reasoning) | Trying to disprove a pass: the measure audit, and each form's pass | Fixing anything |
| **Frozen measures** (`gate.json`, `reference_stats.json`, `visual_audit.json`) | The definition of "matches C3" | Changing during tuning. A change goes back to Step 0 |

## 6. Which layer owns which check

| Check | Landform | Owning layer, function | Dials it may move |
|---|---|---|---|
| 1 Scarp profile, cliff_band row | Main scarp | `macro._scarp_widths`, `_scarp` | `scarp_steepness_deg`, `bench_*`, `scarp_lower_deg` |
| 2 Contour tortuosity, 3 rib period | Lobes and gorges | `macro._lobes`, gorge in `macro_parts` | `lobe_spacing_m`, `cliff_bay_depth_m`, `ridge_pinch_strength`, `GORGE_WALL_DEG` |
| 4 Cuesta asymmetry, item 9 | West dip slope | `macro._post` gully term | `west_*`, the gully N–S ramp |
| 5 Strike and bow | Main crest line | `macro._structure` warp and fold | `macro_warp_*`, the detrend |
| 6 Mask cover and rim | PCG masks | `generator.masks` | the threshold constants |
| 7 Outliers and apron | East outliers, apron | `macro._outliers`, `_structure` apron | Read-only during 1–5 (regression guard) |
| Detail under 250 m | Texture | `quilt.py` (frozen) | None, unless the author unfreezes it |

A check with no owning layer, or with two, gets redesigned at Step 0 before anyone tunes against it.

## 7. The flow

```mermaid
flowchart TD
  A[Author: intent and rulings] --> M[Step 0: measure builder writes the audit]
  M --> R1{Reviewer: real tiles pass, bad fields fail?}
  R1 -- no --> M
  R1 -- yes --> F[Freeze audit with sha256]
  F --> P[Orchestrator picks the next form]
  P --> B[Form builder: one form, at most 3 iterations]
  B --> G{Audit and gate: its checks pass, no regression?}
  G -- stalled --> S[Stop: table and one picture to author]
  G -- yes, forms left --> P
  G -- yes, all forms done --> R2{Reviewer disproves the pass?}
  R2 -- fails --> S
  R2 -- holds --> C[Archive, tests, commit]
  C --> SO[Author signs off one picture]
```

Simplified: the gate and audit run inside each iteration. The diagram shows only the decision.

### Traps we fell into, and the rule that now blocks each

| Trap (when) | Rule |
|---|---|
| Scores improved while the look got worse (round 3) | Audit checks are named after a visible fault and must fail a field that shows it (Step 0) |
| Real windows failed `check_field` (Phase 1) | Bands come from C2–C6, never from C3 alone |
| Six forms changed at once (round 5) | One form per iteration, with each check owned by one layer (§6) |
| Talus tuning stalled, ≤ 0.001 movement (Run 2) | The stall stops the form. Spec-vs-evidence conflicts go to the author as a design question |
| Gorge volume grew from a scarp change (Run 2) | Regression guard: earlier checks and passed Part B rows must hold |
| The builder's own talus measure was unsound (Run 2) | The reviewer audits measures before tuning, not only after |
| Commit-on-timeout (this prompt) | Commit only on a pass |
