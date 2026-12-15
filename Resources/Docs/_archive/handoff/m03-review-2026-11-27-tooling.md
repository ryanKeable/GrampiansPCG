# M03 tooling review: structure audit ranks 1-4 (2026-11-27)

Fresh-context reviewer. Asked to disprove that ranks 1-4 are correct and leave the terrain byte-identical. Code reviewed and run from the frozen snapshot (`scratchpad/tooling_snapshot`), not the live tree.

**Summary.** The terrain is byte-identical: my own 4-Seed rebuild through `relief.run` matches `baseline_d1` on all 12 PNGs, and `validation.json` is equal. The `floor` rename is complete, the frozen files are unchanged, the pins match the installed versions, and the measure layer gives C3 -1 / -18 / -11 m. The weak part is `run.py` overrides. Overriding `BREACH_MIN_M` or `BREACH_MAX_M` does nothing to the terrain, but `run.json` records it as applied. Overriding `MACRO_SIGMA_M` quietly splits macro's blur from quilt's frozen split. Neither shows in any default run.

| Rank | Verdict |
|---|---|
| 2 pins + `constants`/`git` blocks | PASS WITH CONDITIONS (F3: untracked files are not in the diff hash) |
| 1 `relief.run` | PASS WITH CONDITIONS (F1, F2 before anyone uses a constant override; F4, F5) |
| 3 `Skeleton` + `valley_floor` | PASS (F6 is a note on the crest shortcut, not a defect) |
| 4 `measures.py` skeleton tier | PASS WITH CONDITIONS (F7: edge cases crash or write NaN) |

## Findings

| # | Sev | What | File:line | Evidence | Fix |
|---|---|---|---|---|---|
| F1 | High (overrides only) | `BREACH_MIN_M` / `BREACH_MAX_M` overrides are a silent no-op on the terrain. `_breach` and `_pits` bind them as default arguments when the module loads. `apply()` sets the module global, and `run.json` and provenance then record the new value. | generator.py:706, 718; run.py:45-50 | Probe: after `run.apply(*run.parse(["BREACH_MIN_M=5.0"]))`, `G.BREACH_MIN_M 5.0`, but the `_breach` defaults are still `(4.0, 6.0)` and the `_pits` defaults `(4.0, inf)`. Only the printed pit count in `main` picks up the new value. | Read the globals inside the body (`min_m=None` → `BREACH_MIN_M`), or have `parse` refuse names used as defaults. Add a test that an override changes `_breach`'s output. |
| F2 | Medium | `MACRO_SIGMA_M` exists in both quilt and macro. `parse` accepts it because macro has it, and sets only macro's copy. Quilt keeps 120, so the macro blur and quilt's detail split drift apart, against macro.py:89 ("quilt.py splits the DEMs with the same sigma"). The quilt-refusal test only checks names that are in quilt alone. | run.py:33-36 | Probe: quilt ∩ (macro ∪ generator) = `['MACRO_SIGMA_M']`. | Refuse any name that quilt also defines. |
| F3 | Medium | The provenance hash is `git diff HEAD -- .`, which leaves out untracked files. Right now `run.py`, `measures.py` and `visual_audit.py`, which the measures use, are all untracked (`git status`). An edit to any of them does not change `diff_sha256`, so two code variants can share one provenance. | generator.py:597 | `git status --short Tools/relief` shows `?? visual_audit.py`, `?? run.py`, `?? measures.py`. The live-tree run.json has `dirty: True` with one hash for the tracked diff only. | Also hash `git ls-files -o --exclude-standard` contents, or commit these files before relying on provenance. |
| F4 | Low | The one-Seed `gc.sheet = lambda *x: None` patch is never restored. In one process, for example pytest, every later `gc.validate` with 2 or more Seeds also skips its sheet. `test_run.py::test_overrides_reach_main` calls `run.main` with one Seed, so it leaks the patch to later tests. It only ever hides `sheet` errors. `validation_summary.md` still links a `validation_sheet.png` that is not written (`tool_check_r1` has none). | run.py:82-83 | Code read. `tool_check_r1/` listing: no sheet. | Use `try/finally` or `unittest.mock.patch` around `generator.main`. Better: let `sheet` skip the histogram row when there is only one Seed (but grampians_check is frozen, so keep it in run.py). |
| F5 | Low | Override hygiene. (a) 13 names exist in both macro and generator (`SADDLE_POWER` 1.0 vs 4.0, `MAIN_ACROSS` differ, `MARGIN_M`, `CAP_SHARE`…), and `apply` writes both copies, so the legacy generator's constants change too and provenance shows that. (b) A dial `seed=` is accepted but `generator.main` replaces it per Seed, so it is ignored. (c) Dial types are not checked. | run.py:31-50 | Probe: macro ∩ generator list; differing values listed. | Set only the module that `hybrid_parts` uses (macro), and refuse `seed`. |
| F6 | Note | `Skeleton.crest_line` (the easternmost k ≥ 0 cell, the strata lip) is not the same line as `measures.crest` (the tracked summit). On 4 Seeds against `baseline_d1`, the skeleton line runs +10 to +80 m east (median per third), at most 310 m (Seed 42 south). Heights agree within about 20 m (Seed 42 south: 488 m skeleton vs 500 m on the export's crest). No fold-island jump: the largest row-to-row step is 10 m on all 4 Seeds. | macro.py:293-297 | probe.log | Say in the `Skeleton` docstring that crest_line is the strata lip, and don't mix it with `measures.crest`. |
| F7 | Low | `measures.crest` is documented to return `None`, but `skeleton()` unpacks it unconditionally, so it raises `TypeError`. An empty third gives `np.median([])` = NaN, and `run.json` then writes `NaN` (not strict JSON). | measures.py:12-14, 24-33 | Code read. | Guard both cases, and pass `allow_nan=False` in run.py. |
| F8 | Info | The snapshot is incomplete. It lacks `Tools/dem_stats.py` and `Tools/ridges/`, so `relief.run` fails to import from it. The builder's `tool_check_r1` was run from the live tree: its run.json has a git commit, and the snapshot has no git. | n/a | First rebuild: `ModuleNotFoundError: dem_stats`, then `ridges`. I supplied both from `git archive HEAD` through PYTHONPATH (both are unchanged from HEAD). | Make the snapshot from `git archive` + patch. |
| F9 | Info | Audit items outside the brief's criteria were not done: rank 1's "profile bands"; rank 2's "move the Form 2 constants into the recipe"; the `visual_audit_result.json` equality in the byte check plan (`baseline_d1` has no audit file to compare). | audit:91-95, 102 | `ls baseline_d1` | Author to decide whether they are still in scope. |

Checked and clean: no caller of the old `floor` key is left (I grepped the snapshot's tests, sketches, `gen/`, `landforms/` and `survey_scratch`; the `S["floor"]` hits are the height in `_structure`/`generate`, a different dict). `Skeleton` is frozen and cropped with `slice(m,-m)` == `slice(m,m+n)` (m = 40 > 0). `base_west` equals the toe height `thal + (ta/2+tv)·W`. The constants dict is deterministic: insertion order, no str/Path, no non-finite values, and `json.dumps(allow_nan=False)` succeeds (2531 B). The numba globals that hybrid reads are only `DI`/`DJ`. measures thirds use row 0 = north, matching `windows20`.

## Commands and outputs

The commands ran from the snapshot's `Tools/`, with `PYTHONPATH=reviewer_tooling/extra;Tools/landforms` (HEAD copies of `dem_stats.py` and `ridges/`).

- `python -m relief.run review_tooling --seeds 42 101 202 303`: exit 0, 16-22 s per Seed. Output is in `data/relief_out/review_tooling/`.
- `sed 's#baseline_d1#review_tooling#' baseline_d1.sha256 | sha256sum -c -`, verbatim:
```
review_tooling/seed_101/heightfield_16bit.png: OK
review_tooling/seed_101/pcg_flow_and_rims.png: OK
review_tooling/seed_101/pcg_splat_rgb.png: OK
review_tooling/seed_202/heightfield_16bit.png: OK
review_tooling/seed_202/pcg_flow_and_rims.png: OK
review_tooling/seed_202/pcg_splat_rgb.png: OK
review_tooling/seed_303/heightfield_16bit.png: OK
review_tooling/seed_303/pcg_flow_and_rims.png: OK
review_tooling/seed_303/pcg_splat_rgb.png: OK
review_tooling/seed_42/heightfield_16bit.png: OK
review_tooling/seed_42/pcg_flow_and_rims.png: OK
review_tooling/seed_42/pcg_splat_rgb.png: OK
```
- `validation.json` against `baseline_d1`: equal for `review_tooling` and for `tool_check_r23`. The builder's `tool_check_r23`: 12/12 SAME. `tool_check_r1` Seed 42: 3/3 SAME.
- Measures (C3 / Seed 42 west-minus-east, per third N/M/S): C3 `-1 / -18 / -11` (raw -0.5, -18.3, -10.6, with 64/67/66 lines); 42 `157 / 117 / 86`; 101 `129 / 101 / 77`; 202 `144 / 122 / 102`; 303 `142 / 123 / 89`.
- `pytest relief/tests/test_run.py test_skeleton.py test_measures.py test_generator.py test_phase1.py`: **27 passed in 53 s**. `pytest landforms/tests/test_gate.py`: **9 passed** (frozen gate.json and reference_stats.json sha256).
- Frozen files, compared with `git show HEAD:` after normalising line endings: `relief/quilt.py`, `landforms/gate.py`, `landforms/check.py` (`gen/check.py` does not exist), `gen/score.py`, `gen/reference_stats.json`, `relief/grampians_check.py` are all the same. `Resources/Schemas/landforms/gate.json` is unmodified in git. `relief/visual_audit.py` is **not in HEAD** (untracked), so it can only be compared with the live tree: identical.
- Pins: installed `numba 0.68.1`, `llvmlite 0.50.0`, which match requirements.txt.
- I read `tool_check_r1/contours_vs_c3.png` as a 480 px JPEG: a C3 / Seed 42 pair, north-up, with a shared colour range. The render is checked; the shapes are not judged.

Probe script and logs: `C:\Users\minion\AppData\Local\Temp\claude\1276eb9ca2902a20\a604be72-a9b6-4208-afb8-0eadf0bffe7f\scratchpad\reviewer_tooling\` (probe.py, probe.log, review_run.log, pytest.log, hash_check.txt).

## Not checked (`unverified`)

- Whether `diff_sha256` in `tool_check_r1` matches the tooling state (the live tree has moved on since).
- Same bytes on another machine.
- `visual_audit_result.json` equality (no baseline file).
- That `crest_height` is truly "pre-blur" (I only compared it with export heights, within about 20 m).
- Running a real non-default override end to end (F1 was shown by inspecting the defaults, not by a terrain diff).
- The full 7-minute test suite.
