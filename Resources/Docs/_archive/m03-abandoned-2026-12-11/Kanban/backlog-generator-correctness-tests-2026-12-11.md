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

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in `.scratch/clean-harness/assets/recommendations.md` (untracked, not linked).

## Scope

- **S2** same Seed, same bytes (42/101/202/303, two processes); **S3** golden hashes; **S4** locality on the export; **S5** compositor at strength 0; **S6** Seed variation (flags only); **S7** property tests; **S8** export round-trip; **S10** render-script golden image.
- **S17** hashed lockfile for the generator's own dependencies (NumPy, SciPy, ...); then set `mypy_python` in `.lint/lint.toml` to that environment, so `mypy --strict` can read NumPy's types.
- **Full check script**: `.lint/run.py --all` plus the tests above, with a log.
- **Milestone close**: read `.lint/trial-log.csv` and keep or drop each new lint (06 r2 Q4).

## S17 done (2026-12-11)
Go-ahead `.claude/go-ahead/2026-12-11-pgen-env.md` (author: "Yes"). `Tools/pgen/requirements.in` pins `numpy==2.4.1` (the version that made the crest test's heights; the old engine's `Tools/.venv` has 2.5.5, and NumPy doesn't promise the same random streams across versions). `Tools/pgen/requirements.lock` is compiled by `uv` with hashes and installed with `--require-hashes` into `.pgen-venv/` (git-ignored). `.lint/lint.toml` sets `mypy_python = "./.pgen-venv/Scripts/python.exe"` (without `./`, Windows searches PATH and mypy reports no such file). Commits a058516, bea5e55. To rebuild: `uv venv --python 3.14 .pgen-venv` then `uv pip install --python .pgen-venv/Scripts/python.exe --require-hashes -r Tools/pgen/requirements.lock`.
