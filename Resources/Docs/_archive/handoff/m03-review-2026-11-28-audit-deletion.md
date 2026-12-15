# Review: audit fix 6, deleting the old terrain routes (2026-11-28)

**Summary.**
- Verdict: **PASS WITH CONDITIONS.**
- Nothing the live run reaches was deleted. An import check over all 58 kept `.py` files, top-level and inside functions, finds no import of a deleted module. No live doc or `.claude/` script names a deleted script as a command the author runs today.
- Seed 42 is unchanged. All three PNGs from `relief.run rev_del_check --seeds 42` match `a2_final` byte for byte.
- Tests pass: 59 passed, 6 skipped. `--collect-only` over `Tools/` collects 112 tests with no import errors.
- `requirements.txt`: only `jsonschema` was dropped. No kept file imports it. It is still installed, because `check-jsonschema` needs it.
- Condition: the rewritten export round-trip test is weaker than the old one. It misses a north/south row flip. For the height PNG, other tests catch that flip; for the splat mask, no test does.
- Reviewer: fresh context, read-only. It did not read the builder's "Results" section.

## Checks run (raw output)

| Criterion | Check | Output | Verdict |
|---|---|---|---|
| 1. Live set intact | AST import closure of every kept `.py` file (`data/relief_out/rev_del_imports.py`), resolved with `find_spec` | `567 import names checked`; the only unresolved names are `landforms` sibling imports (`measure`, `check`, `gate`, `c3`), which exist and load through `sys.path` | pass |
| 1. Dynamic imports | grep `importlib`, `__import__`, `import_module`, `from relief import ...`, `-m` in `Tools/`, `.claude/` | none reach a deleted module; `contract.py:46` imports `generator` inside a function (kept) | pass |
| 1. Removed generator names | grep `(generator\|g\|gen).<name>` for all 50 removed names in kept code and live docs | only history rows in `Handoff/m03-round6-reconciled-tasks.md:115` and `phase1-measures.md:90` | pass |
| 1. Data files | string literals for `.json/.npy/.npz/.tif` in the deleted scripts, checked against what kept modules read | kept modules read `tuning.json` (written by `dem_stats.py`, kept) and `gen/reference_stats.json` (`gen.reference_stats`, kept). Nothing kept reads a file only a deleted script writes | pass |
| 1. `run.apply` overrides | CONST= names in documented `relief.run` commands, plus every `data/relief_out/*/run.json` `constants`, checked against `macro.py`/`generator.py` | none gone (no output) | pass |
| 1. Undefined names | AST scan of `generator.py` for loaded names that are not defined | `['git']`, which is the nested `def git` at `generator.py:141` (a false hit) | pass |
| 2. Seed 42 unchanged | sha256 of `rev_del_check/seed_42/*.png` | `caf793c8…ded49`, `20236e8b…84b98bd9`, `f6ed93b8…7fb40`, identical to `a2_final/seed_42/` | pass |
| 3. Tests | `pytest relief -q -k "not smooth"` | `59 passed, 6 skipped, 2 deselected, 7 warnings in 143.21s` | pass |
| 3. Collection | `pytest --collect-only -q` over `Tools/` | `112 tests collected in 4.00s`, EXIT 0, no errors | pass |
| 3. Round trip is real | mutation script `data/relief_out/rev_del_mutate.py`: break the export after it writes, then run `test_export_round_trip` | caught: column flip, transpose, `hmax_m` off by 1 %. **Missed:** height rows flipped, splat rows flipped, flow mask zeroed, contract block dropped | condition |
| 4. requirements | grep `jsonschema` in kept files; HEAD vs now | the only importer was `sim/recipe.py:37` (deleted). `landforms/check.py:19` runs the `check-jsonschema` CLI, which requires `jsonschema>=4.18.0,<5.0`; 4.26.0 is still installed | pass |

## Findings

1. **Condition: the round trip misses a north/south flip.** `relief/tests/test_generator.py:31-32` builds `z` from `x` only, so every row is the same. A height PNG flipped top to bottom still passes. So does a splat PNG flipped the same way.
   - The height flip is still caught elsewhere: by `test_contract.py:29-38` (the marker L goes through `generator.export`) and by the hash pin in `test_decouple.py:30`.
   - The splat flip is now caught by no test. The old test used a generated field that varied in both directions, so it likely caught this flip (`unverified`).
   - Fix: give the ramp a north–south tilt too, so it is not the same top to bottom, for example `z += y * 2`, and keep the 50° face. The slope checks at `:39` still hold.
2. **Note (not a condition): flow mask and contract block.** The round trip checks neither. `test_contract.py:20-23` covers the contract block. The flow mask was not checked before either.
3. **Note: a stale audit row.** `Tools/relief/ARCHITECTURE.md:74` still says to route the `to20` callers `gen/stages.py:87` and `gen/render.py:21,39`, and both files are deleted. No kept module now calls `gen.common.to20`; `visual_audit` has its own `to20`. The rules say docs are not rewritten. This row is an open task, not history, though, so it now points at nothing.
4. **Note: `jsonschema` is no longer pinned.** It now floats inside `check-jsonschema`'s range (`>=4.18,<5.0`). The frozen gate's schema check runs through that CLI (`landforms/check.py:19`). The file does not pin other packages that come in through dependencies either, so dropping it fits the file's own convention. If the gate must reproduce exactly, pin it again.
5. **Info.** Run-history docs still name deleted commands, for example `python -m gen.faults` and `gen.vision` in `Kanban/m03-terrain-modelling-2026-11-11.md:144,283`, and `gen.score_test` and `gen.stages` at `:83-84`. These are logs of the 2026-11-23 sessions, not commands run today, so the rules leave them alone. Stale `__pycache__/*.pyc` files of deleted modules remain on disk. Python 3 does not import them, because the source is gone.

## Not checked
- Running `Tools/unreal/*` in the editor: the MCP is down. Only the import resolution of those files was checked.
- Whether the old round-trip test would catch a splat row flip: inferred from the field it used, not run.
