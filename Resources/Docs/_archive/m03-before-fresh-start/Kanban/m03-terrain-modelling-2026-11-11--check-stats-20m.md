---
id: "m03-terrain-modelling-2026-11-11--check-stats-20m"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b10f"
---
# Check statistics at 20 m

Author decision 2026-11-19: re-measure `Tools/data/check.json` at 20 m now (2 x 2 averaging with `dem_stats.coarsen()`, the same as `tuning.json`), so the single scoring run compares like with like. Nobody reads its numbers before scoring; only file hashes are reported.

Owns: `Tools/dem_stats.py` (the check-set measuring path only), `Tools/data/check.json`, this card.

## Test & pass requirements

1. **Measured at 20 m.** Check: the code path that writes `check.json` coarsens each check window with `coarsen()` before measuring. Expected: shown in code.
2. **Nothing else changes.** Check: sha256 of `tuning.json`, `window_a_stats.json`, `window_c3_stats.json`, `windows_candidates.json` before and after a `dem_stats.py` rerun. Expected: identical; only `check.json`'s hash changes.
3. **Numbers unseen.** Check: no check.json value printed in the agent's output or this card. Expected: hashes only.

## Build notes

Code change: `dem_stats.py` main() now coarsens A and each non-C3 candidate with `coarsen(z, round(SIM_CELL_M / cell))` and measures at `SIM_CELL_M` for `check.json` only (new `check_a` / `check_cand`), and `check.json` method gains `cell_m` and `resample` like `tuning.json`; `window_a_stats.json`, `windows_candidates.json` and the SVG still use the 10 m measurement. Window geometry in `check.json` stays the 10 m window (same as `tuning.json`).

Ran `Tools/.venv/Scripts/python.exe Tools/dem_stats.py` once: exit 0, no stderr. Syntax checked with `ast.parse`. Output not reviewed for values; check.json was not read or printed.

SHA-256 (before -> after):

| File | Before | After | Result |
|---|---|---|---|
| Tools/data/tuning.json | fcb7f752c9a68f5b3dde659eff4e034a4e3ce9ad123906303d9b7af3c8aa6c19 | fcb7f752c9a68f5b3dde659eff4e034a4e3ce9ad123906303d9b7af3c8aa6c19 | identical |
| Tools/data/window_a_stats.json | 1141f94726ab4205fde64ddaf613ffb1982cbf33081392a87dce37e8a75fa01a | 1141f94726ab4205fde64ddaf613ffb1982cbf33081392a87dce37e8a75fa01a | identical |
| Tools/data/window_c3_stats.json | b4b7e788e392bf6ed6e8bb9e6ab311bc8d953f63aa73789d4e4d4ba31a1a14f5 | b4b7e788e392bf6ed6e8bb9e6ab311bc8d953f63aa73789d4e4d4ba31a1a14f5 | identical |
| Tools/data/windows_candidates.json | 28b6f47d0d5dc89400d691684fbfcf3aa3d3df19fddd8b3b1028d0390190f8ca | 28b6f47d0d5dc89400d691684fbfcf3aa3d3df19fddd8b3b1028d0390190f8ca | identical |
| Tools/data/check.json | b9e5257c0c293cbb5e8b558eaefffad4f7db8a8b55ca6acf59801ef54e1c38ec | 3320029e838e0fcd3aba0ff980c234b21b16956134567353cec0471b7f61f38b | changed (expected) |
| Resources/Docs/Visuals/window-a-hypsometry-slope.svg | 674a4b046c5d59e3aeb142cc61ea85458877727a8f93bd5b73cb33e3af6192d0 | 674a4b046c5d59e3aeb142cc61ea85458877727a8f93bd5b73cb33e3af6192d0 | identical (extra check) |


Unverified: that the 20 m averaging matches what the scoring step expects (the spec only says "as tuning does"); that the check.json stats are sensible (not checked, by design).

Verified 2026-11-19 (orchestrator): req 1, `rg` shows `check_a` (l.237) and `check_cand` (l.272) both measured on `coarsen(..., round(SIM_CELL_M / cell))`; req 2, sha256 of the five files rerun, matching the table above; req 3, no check.json value appears in the agent report or this card.
