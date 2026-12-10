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

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in [recommendations.md](../../../.scratch/clean-harness/assets/recommendations.md).

## Scope

- **T1-T6**: one pure `generate(seed, dials)`; a form gets only its box; one random stream per form keyed by name; failed methods deleted; derived data keyed by an input hash; generation in an editor module.
- **`Tools/pgen/streams.py`**: the one module allowed to make NumPy generators. The Seed ban in `Tools/pgen/ruff.toml` is already installed and expects this file name.
- **S15 part 2**: Import Linter contracts (forms can't import each other; nothing imports outside the package).
- **S23**: one form per change (diff part at commit, box part in the full check).
- If the learned-model route (ticket 16) is chosen: add `torch` random calls to the Seed ban.
- Decide where old `Tools/` code goes once the comparison step has picked what survives; then shrink the exclude list in `.lint/lint.toml`.
