---
id: "backlog-terrain-measures-skill-2026-12-11"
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
# terrain-measures skill

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in [recommendations.md](../../../.scratch/clean-harness/assets/recommendations.md).

## Scope

08 Part B ruled **adapt** the draft [terrain-measures-draft-SKILL.md](../Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md); the author dropped the with/without retest (08 Q2). Its seven changes:
1. Apply the reviewer's fixes 1-9.
2. Move `fit_range_m` into a script with a known-answer test; the skill holds no code.
3. Index the measure scripts the next effort keeps (at least 04's), not `gen/score` and the frozen gate.
4. Add 04's needs: crest and valley line along strike, cross-section rank, feature spacing, chi-z and knickpoints.
5. Flow rules: count pits before any fill; run two stream thresholds.
6. Remove the hard-coded `D:/` paths.
7. A drift test: every function the skill names must exist.

Also from 08: terrain-hydrology's cautions; geomaster's input guards and known-answer tests as scripts. Trigger: measuring or comparing C3, C5 or a generated Patch. Needs the measure scripts chosen first.
