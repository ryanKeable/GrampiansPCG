---
id: "backlog-engine-checks-2026-12-11"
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
# Engine checks: clang-tidy, warnings as errors, Unreal import test

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in [recommendations.md](../../../.scratch/clean-harness/assets/recommendations.md).

## Scope

- **S18 part 2**: build with warnings as errors; a clang-tidy check list (slow and noisy on Unreal code: start small).
- **S9** Unreal import test, including the L-marker orientation, read back by an automation test.
- The C++ format lint is installed (`.clang-format`, an approximation of Epic's standard, `unverified`): compare it with real Epic source here and adjust.
