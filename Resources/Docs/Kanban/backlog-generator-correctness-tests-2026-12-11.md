---
id: "backlog-generator-correctness-tests-2026-12-11"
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
# Generator correctness tests and the full check

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in [recommendations.md](../../../.scratch/clean-harness/assets/recommendations.md).

## Scope

- **S2** same Seed, same bytes (42/101/202/303, two processes); **S3** golden hashes; **S4** locality on the export; **S5** compositor at strength 0; **S6** Seed variation (flags only); **S7** property tests; **S8** export round-trip; **S10** render-script golden image.
- **S17** hashed lockfile for the generator's own dependencies (NumPy, SciPy, ...); then set `mypy_python` in `.lint/lint.toml` to that environment, so `mypy --strict` can read NumPy's types.
- **Full check script**: `.lint/run.py --all` plus the tests above, with a log.
- **Milestone close**: read `.lint/trial-log.csv` and keep or drop each new lint (06 r2 Q4).
