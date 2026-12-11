---
id: "backlog-generator-layout-2026-12-11"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "check"
order: "c3"
---
# Generator layout and its structural checks

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in `.scratch/clean-harness/assets/recommendations.md` (untracked, not linked).

## Scope

- **T1-T6**: one pure `generate(seed, dials)`; a form gets only its box; one random stream per form keyed by name; failed methods deleted; derived data keyed by an input hash; generation in an editor module.
- **`Tools/pgen/streams.py`**: the one module allowed to make NumPy generators. The Seed ban in `Tools/pgen/ruff.toml` is already installed and expects this file name.
- **S15 part 2**: Import Linter contracts (forms can't import each other; nothing imports outside the package).
- **S23**: one form per change (diff part at commit, box part in the full check).
- If the learned-model route (ticket 16) is chosen: add `torch` random calls to the Seed ban.
- Decide where old `Tools/` code goes once the comparison step has picked what survives; then shrink the exclude list in `.lint/lint.toml`.

## Run 1 (2026-12-11): the crest moved into `Tools/pgen/`, not committed
Go-ahead `.claude/go-ahead/2026-12-11-crest-to-pgen.md` (author: "Yes"). Built: `Tools/pgen/__init__.py` (`generate(seed, dials)`), `streams.py` (streams keyed by name, same numbers as the crest test), `crest.py` (try 4, unchanged; the measured spacings and drops copied in as constants). `.scratch/crest-line/scripts/crest.py` is now a thin runner; try 4's own code is in `out/crest_try4.py.txt`, its outputs in `out/try4_saved/`.
- Check: Seeds 42, 101, 202 and 303 give try 4's heights, crest line and trend exactly (largest difference 0.0 m), and the same drawn values.
- ruff (with the Seed ban) and ruff-format pass. `mypy --strict` passes when pointed at a Python that has NumPy.
- **Blocked:** the commit lint runs mypy in `.lint-venv`, which has no NumPy, so the commit is stopped (`import-not-found`). `mypy_python` is left to S17 on `backlog-generator-correctness-tests-2026-12-11`. The files are left uncommitted until the author chooses.
- Flag (not blocking): `build()` has 53 statements (limit 50).
- **Unblocked and committed** (author: "Env", then "Yes" to `.claude/go-ahead/2026-12-11-pgen-env.md`): S17 done on the correctness-tests card, then the move committed (66f7a29) through the full commit lint (ruff, mypy --strict, vulture). Heights rechecked in `.pgen-venv`: 0.0 m on all four Seeds. Left from this card: T2, T4-T6, S15 part 2, S23, and the old `Tools/` code.

## The composition rule (T2), 2026-12-11: stopped after three send-backs
Go-ahead `.claude/go-ahead/2026-12-11-composition-rule.md` (author: "Y"). Written: `Tools/pgen/COMPOSITION.md` (uncommitted). Reviews in `.scratch/composition-rule/` (briefs 1-3; reports in this session).
- Review 1: send-back (placed shapes read the sweep, against the recommendation; locality check failed by design; shared streams hidden). Rewritten.
- Review 2: send-back (two more in-item reads missed; the saddle level's fix broke the rule; peaks split off from the crest line, where the recommendation puts them in layer 1). Rewritten with the peaks inside the crest line: two cross-item ties left (`Wc` read by the peaks; the valley floor tied to the apron's foot).
- Review 3: send-back, on completeness and wording, not on the design: the page claims to list every cross-item read but leaves out the sweep's reads of the crest trend and `xc` and the peaks' read of `xc` (all allowed); the per-peak width draw at line 189 shares `crest.peak_shapes` with `B`; the "every range is fit: or objective" sentence overclaims; "one stream per item" became "its own streams" and the locality check added dependents, both unflagged departures from the page's wording; the peaks add onto the sweep's value at the crest, which equals the saddle level only while the 20 m floor at line 147 doesn't bind (a hidden read).
- Stopped here (the stop after repeated send-backs); the author decides.
- **The author, 2026-12-11: "A"** (fix review 3's six points and commit, no fourth review; Claude's pick, asked for). Fixed: every cross-item read listed (sweep reads the trend and `xc`; peaks placed by `xc`), `B` first in `crest.peak_shapes` before the per-peak widths, unsourced numbers listed by line, the several-streams and dependents wordings flagged as deliberate widenings, and the 20 m floor added as a third tie for the split. T2 is written; its code carriers (item functions, import contracts, the locality test) come with the crest split.
