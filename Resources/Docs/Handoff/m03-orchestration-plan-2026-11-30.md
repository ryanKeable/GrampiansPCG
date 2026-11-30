# M03 orchestration plan and log (2026-11-30)

**Summary.**
- The orchestrator session runs M03 terrain by `Tools/relief/VALIDATION.md`: reading → census → tooling → forms one per run → milestone review.
- No grill: the goal, the gates and the method rulings are already written; the only open question (does the reading match C3?) is for the reader and its reviewer, not the author.
- Split (ORCHESTRATION "When to split"): wave 1 runs three disjoint tasks in parallel; forms run one at a time (all share `macro.py`).
- Seeds: 42 tune, 101 and 202 shown, 303 held out (reviewer only).
- This file is the live log. The card gets a short entry per phase end.

**Standing author rulings:** the block in `Tools/relief/VALIDATION.md`, unchanged.

**Author's last message (verbatim):** see `m03-orchestration-handoff-2026-11-30.md`.

## Waves

| Wave | Task | Model | Owns | Needs |
|---|---|---|---|---|
| 1 | R: reading of C3 + 3x3 ring | opus | `Resources/Docs/Explainers/m03-c3-reading.md`, `Resources/Docs/Visuals/m03-reading/` | DEM |
| 1 | B: `form_bands.py` (D4, D5) | sonnet | `Tools/relief/tests/form_bands.py`, `Tools/relief/tests/test_form_bands.py` | - |
| 1 | P: `gate_sheet.py` (visual gate pictures: box + whole, any Seeds) | sonnet | `Tools/relief/tests/gate_sheet.py` | - |
| 1 | run `base_1130` (42/101/202/303, current code) | orchestrator, background | `Tools/data/relief_out/base_1130/` | - |
| 2 | V-R: reading reviewer (tries to disprove the reading against the DEM pictures) | opus | review doc | R |
| 2 | V-B: form_bands reviewer (script vs VALIDATION §2) | opus | review doc | B |
| 2 | C: census of `base_1130` vs the reading, ranked by fault | opus | `Resources/Docs/Handoff/m03-census-2026-11-30.md`, `Visuals/m03-census-1130/` | R, P, run |
| 3+ | forms, one per run, ranked order | sonnet build, haiku gate, opus reviewer | per-form Owns | C |
| end | milestone reviewer | opus | review doc | all |

## Decisions logged (orchestrator's call; author may overrule at milestone end)
- No grill round: nothing the author would see is undecided before the reading exists.
- Picture script is generalised (`gate_sheet.py`) rather than editing `Visuals/m03-se/hillshade_plain.py` (SE box only, no 303).
- The D4 reference band uses C2, C4, C5, C6 boxes of the same landform kind, which the reading names; until a box is named for a form, D4 uses ±30 % of C3 and flags it.
- Commits: the uncommitted R1/T1/F1-F3/C1 + E1 work shares `macro.py` hunks. The first passed form is committed with the files whole; the commit message lists every form the diff carries.

## Forms table

| Form | Reading entry | Status | Last run | D | V |
|---|---|---|---|---|---|
| E1 east range spurs (comb) | tbd | gate failed by eye (builder) | `e1_try2` | - | - |
| E2 one rounded hill | tbd | not started | - | - | - |
| West dip slope closed contours | tbd | not started | - | - | - |

## Log
- 2026-11-30: plan written; wave 1 started.
- `base_1130` (current code, 42/101/202/303) done; its 42/101/202 `heightfield_16bit.png` are byte-identical to `e1_try2` (cmp), so the code state is E1 try 2 and a re-run in a new process repeats (D7 evidence).
- Wave 1 B done: `form_bands.py` + test (2 passed). D5 gave peak 0 for all on the SE box at bearing 0: sent to reviewer V-B (running) to check whether D5 is blind to the comb.
- Wave 1 P done: `gate_sheet.py`. Read tool refuses images over ~60 KB, so gate sheets use `--px 300` (2x2 whole ≈ 55 KB). Baseline sheets: `Visuals/m03-census-1130/whole.jpg`, `whole_holdout.jpg` (303, reviewer only).
- V-B verdict (`m03-review-2026-11-30-form-bands.md`): **D4 pass, D5 fail** (linear detrend hides the ~300-360 m spur repeat; full SE box dilutes it). Fix sent back to builder B: 240 m high-pass detrend, missing bearing fails unless `--no-d5`, output `numbers.json`. Box choice is per form, from the reading (comb sits in ~3000 0 4000 1500). Then V-B re-checks.
- V-B re-check: **D4 and D5 pass** (4 tests; CLI reproduced; merge run for real). Minor open: `--no-d5` with `--bearing` still runs D5. Tooling wave closed and committed.
- Orchestrator's own glance at `whole.jpg` (not a verdict, for the census brief only): SE E-W knife-line comb on 42/202; evenly spaced NNE parallel lines across the east floor on all Seeds, which C3 lacks.
