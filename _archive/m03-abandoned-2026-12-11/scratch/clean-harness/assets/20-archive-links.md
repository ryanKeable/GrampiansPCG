# Ticket 20: every link into _archive (2026-12-11, round 2)

Made by `20-archive-links.py` (from the repo root: `python -I .scratch/clean-harness/assets/20-archive-links.py <out.md>`). A file is kept when a text file outside `_archive/` (ticket 20's own records excluded) names it: by file name (with its folder when the name is used elsewhere), by ID without `.md` (including at a sentence's end), by card suffix, inside a brace list, in a name shortened with `…`, or through a folder with a README. Links between archived files don't count. Round 1 deleted 61; the fresh review found 7 still named (a full stop, brace lists, `…`, card suffixes), so round 2 restored all 61 and re-judged: 203 files, 154 kept, 49 deleted. A loose plain-text search of the 49 found one hit, `Retro/m03-2026-12-08/04-other.md` naming the Research doc `…--methods-plan-gaps`, not the card `…--methods-plan`.

| Archive file | Verdict | Referenced by (first 3; total) |
|---|---|---|
| `DELETED.md` | delete |  |
| `GeminiReview/check_field.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/04-other.md` (1) |
| `GeminiReview/generator.py` | keep | `Resources/Docs/Retro/m03-2026-12-08/04-other.md` (1) |
| `GeminiReview/validation.json` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Tools/relief/grampians_check.py` (2) |
| `handoff/m03-audit-fixes-2026-11-28.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-census-2026-11-30.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/04-other.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (3) |
| `handoff/m03-claims-review-2026-11-24.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-diag-2026-11-30-floor-stripes.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-e1-method1-try3.patch` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-finish-and-import-2026-11-25.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-fresh-start-brief.md` | keep | `.scratch/clean-harness/assets/harness-inventory.md`; `CLAUDE.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11.md` (7) |
| `handoff/m03-gate-2026-11-30-f2a-try1-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-11-30-f3-m2-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-11-30-f3-m2-try2-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (shortened)` (1) |
| `handoff/m03-gate-2026-11-30-f3-m2-try3-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (shortened)` (1) |
| `handoff/m03-gate-2026-11-30-f4-solo-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-11-30-f4-try1-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-01-f3-on-f4-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-01-f3-try4-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-01-f3-try5-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-01-f4-m2-try2-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-01-f4-try3-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-02-f3-try6-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-02-f5-try4-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-02-f5-try7-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-02-f6-try3-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-02-quilt-try1-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-06-f6-try12-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-06-f6-try5-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-gate-2026-12-06-f6-try9-data.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-handoff-2026-11-27.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-handoff-2026-11-27b.md` | delete |  |
| `handoff/m03-handoff-2026-11-28.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--export-contract.md` (1) |
| `handoff/m03-handoff-2026-11-28b.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-independent-review-brief.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-independent-review.md` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (id)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (id)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (4) |
| `handoff/m03-independent-review/assess_score.json` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/assess_score.py` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md` (7) |
| `handoff/m03-independent-review/cuesta_k1e-05.jpg` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/cuesta_r30_d10.png` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/cuesta_r30_d10_k1e-05.png` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/cuesta_test.py` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/floor_fastscape.jpg` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/floor_fastscape.out` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/floor_space.jpg` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/floor_space.out` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/floor_test.py` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/forms_on_windows.json` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11.md` (5) |
| `handoff/m03-independent-review/forms_on_windows.py` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/probe_a.out` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/probe_b.out` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/time_landlab.out` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-independent-review/time_landlab.py` | keep | `Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md (folder)`; `Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (4) |
| `handoff/m03-layer-plan-2026-12-02.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Tools/relief/ARCHITECTURE.md` (2) |
| `handoff/m03-orchestration-handoff-2026-11-30-f3.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-orchestration-handoff-2026-11-30-f4.md` | delete |  |
| `handoff/m03-orchestration-handoff-2026-11-30.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-orchestration-handoff-2026-12-02.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--cleanup.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--f6-summit-crest.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--f7-cliff.md` (11) |
| `handoff/m03-orchestration-plan-2026-11-30.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--cleanup.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--f6-summit-crest.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--f7-cliff.md` (9) |
| `handoff/m03-plan-reconcile-2026-11-24.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-24-code.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-24-plan.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-25-finish-plan.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-27-tooling.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-27-west-lowland-try3.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md` (1) |
| `handoff/m03-review-2026-11-27-west-lowland.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-28-a2-east-face.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-28-a2-redo.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md` (1) |
| `handoff/m03-review-2026-11-28-audit-deletion.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-28-export-contract.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--export-contract.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-28-forms-census.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (3) |
| `handoff/m03-review-2026-11-28-outlier-decouple.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-28-w1-west-top.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-30-e1-m2-try2.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-e1-m2-try3.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-e1-try3.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-e1-try4.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-e1-try5.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-f2a-try1.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-f2b-stop.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-f3-m2-try1.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-f3-m2-try2.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (shortened)` (1) |
| `handoff/m03-review-2026-11-30-f3-m2-try3.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (shortened)` (1) |
| `handoff/m03-review-2026-11-30-f4-solo.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-f4-try1.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-form-bands.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-11-30-reading.md` | keep | `Resources/Docs/Explainers/m03-c3-reading.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/m03-review-2026-11-30-reviewer.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-review-2026-11-30-three-seed-census.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-review-2026-12-01-f3-on-f4.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-01-f3-try4.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-01-f3-try5.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-01-f4-m2-try2.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-01-f4-try3.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-02-f3-try6.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-02-f5-try4.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-02-f5-try7.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-02-layer-plan.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-02-quilt-try1.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-06-f6-try12.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-06-f6-try3.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-06-f6-try5.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-review-2026-12-06-f6-try9.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-round6-reconciled-tasks.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Tools/relief/ARCHITECTURE.md` (3) |
| `handoff/m03-se-design-2026-11-30.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/04-other.md` (3) |
| `handoff/m03-se-handoff-2026-11-30.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-structure-audit-2026-11-25.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (1) |
| `handoff/m03-visual-audit-review.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--visual-audit.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (4) |
| `handoff/m03-w1-handoff-2026-11-28.md` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (2) |
| `handoff/m03-w1-scripts/w1_c5.py` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (1) |
| `handoff/m03-w1-scripts/w1_c5_oldframe.py` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (2) |
| `handoff/m03-w1-scripts/w1_pick.py` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (1) |
| `handoff/m03-w1-scripts/w1_pick2.py` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (1) |
| `handoff/m03-w1-scripts/w1_profiles.py` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (1) |
| `handoff/m03-w1-scripts/w1_sweep.py` | keep | `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (1) |
| `handoff/m03-w1-scripts/west_top.py` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (2) |
| `handoff/m03-w1-west-top-try4.patch` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md`; `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (3) |
| `handoff/m03-w1-west-top-try6.patch` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md` (2) |
| `handoff/phase1-audit/p1_gate.json` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (folder)`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--phase1-measures.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (3) |
| `handoff/phase1-audit/p1_gate.log` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (folder)`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--phase1-measures.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/02-handoffs.md (folder)` (3) |
| `handoff/phase1-audit/p1_gate.py` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (folder)`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--phase1-measures.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--phase1-measures.md (folder)` (4) |
| `m03-before-fresh-start/Explainers/forces-to-fields.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (id)`; `Resources/Docs/Journal/m02-research-phase-evidence.md (id)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md (id)` (8) |
| `m03-before-fresh-start/Explainers/m03-apron-width.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-base-options.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-calibration-loop.md` | keep | `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--interactive-tuning-viewer.md` (1) |
| `m03-before-fresh-start/Explainers/m03-creep-cost.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-direct-ridges-relief-gap.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (id)` (1) |
| `m03-before-fresh-start/Explainers/m03-erosion-grill.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-grampians-erosion-processes.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-late-uplift.md` | keep | `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--late-uplift.md` (1) |
| `m03-before-fresh-start/Explainers/m03-refocus.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md` (1) |
| `m03-before-fresh-start/Explainers/m03-relief-methods-plan.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-relief10-cliff-range.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-relief3-process-report.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-relief4-gap-plan.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-relief4-process-report.md` | keep | `Resources/Schemas/landforms/relief/c3-features.md` (1) |
| `m03-before-fresh-start/Explainers/m03-relief5-process-report.md` | keep | `Resources/Schemas/landforms/relief/c3-features.md` (1) |
| `m03-before-fresh-start/Explainers/m03-relief5-slope-build.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-relief6-review-map.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (id)` (1) |
| `m03-before-fresh-start/Explainers/m03-relief9-step-gates.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (id)` (1) |
| `m03-before-fresh-start/Explainers/m03-research-to-model-drift.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md`; `Resources/Docs/Plan.md`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md` (3) |
| `m03-before-fresh-start/Explainers/m03-reshape-doc-changes.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-rock-placement-noise.md` | keep | `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--rock-noise-layers.md` (1) |
| `m03-before-fresh-start/Explainers/m03-sim-fixes-plan.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-split-doc-changes.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-step-convergence.md` | delete |  |
| `m03-before-fresh-start/Explainers/m03-two-stages.md` | delete |  |
| `m03-before-fresh-start/Handoff/calibration-run-session.md` | delete |  |
| `m03-before-fresh-start/Handoff/dem-windows.md` | delete |  |
| `m03-before-fresh-start/Handoff/interactive-viewer.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-autopsy-session.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-autopsy-waves-finish.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-direct-ridges.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md`; `Tools/ridges/model.py` (2) |
| `m03-before-fresh-start/Handoff/m03-methods-plan.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-procgen-relief-2.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-procgen-relief-3.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-procgen-relief.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (id)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` (2) |
| `m03-before-fresh-start/Handoff/m03-reshape-next.md` | delete |  |
| `m03-before-fresh-start/Handoff/m03-traced-ridges.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (id)`; `Tools/ridges/traced.py` (2) |
| `m03-before-fresh-start/Handoff/m03a-build-methods.md` | delete |  |
| `m03-before-fresh-start/Handoff/relief-part11-step2-session.md` | delete |  |
| `m03-before-fresh-start/Handoff/schemas-extend.md` | keep | `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md (id)` (1) |
| `m03-before-fresh-start/Handoff/sim-fixes-session.md` | delete |  |
| `m03-before-fresh-start/Handoff/verify-terrain-rules.md` | delete |  |
| `m03-before-fresh-start/Kanban/backlog-determinism-tidyup-2026-11-20.md` | delete |  |
| `m03-before-fresh-start/Kanban/backlog-mirrored-cuesta-2026-11-22.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--autopsy-fixes.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--calibration-method.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--calibration-windows.md`; `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--dem-stats.md (card suffix)` (10) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--calibration-run.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--calibration-report.md (id)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--interactive-tuning-viewer.md (card suffix)` (3) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--check-stats-20m.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--deformation-research.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md (card suffix)`; `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md (shortened)` (8) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--direct-ridges.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)`; `Tools/ridges/model.py (id)`; `Tools/ridges/traced.py (id)` (3) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--erosion-stage.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)`; `Tools/erosion/model.py (id)` (2) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--forces-slice.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)` (1) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--forces-to-fields.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Journal/m02-research-phase-evidence.md`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md (card suffix)` (8) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--graph-params-test.md` | keep | `Resources/Docs/Journal/m02-research-phase-evidence.md` (1) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--interactive-tuning-viewer.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Retro/m03-2026-12-08/04-other.md (card suffix)`; `Resources/Docs/Retro/m03-2026-12-08/04-other.md (shortened)` (3) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--landform-checker.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--landform-list.md` | keep | `Resources/Schemas/landforms/elements.md (id)` (1) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--late-uplift.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md (card suffix)`; `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md (shortened)` (7) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--nonlinear-creep.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--parameter-schemas.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Journal/m02-research-phase-evidence.md`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--parameter-schemas.md (id)` (5) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--process-pictures.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--erosion.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--generator.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)` (1) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--research.md` | keep | `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md (id)` (1) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--schema.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--tune.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)`; `Resources/Docs/Plan.md (card suffix)`; `memory/feedback_look-before-verifying-terrain.md (card suffix)` (3) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim--assemble.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim--finish.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim--loop.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim--outputs.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim--recipe.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim--stack.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--python-sim.md` | keep | `Resources/Docs/Journal/m03-terrain-modelling-evidence.md (card suffix)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--interactive-tuning-viewer.md`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md (card suffix)` (3) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--schemas-extend.md` | keep | `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md (card suffix)` (1) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--start-surface.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md (card suffix)`; `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md (shortened)` (6) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--step-convergence.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--terrain-rules.md` | keep | `.scratch/clean-harness/assets/20-doc-survey.md (card suffix)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md (card suffix)`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md (id)` (13) |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--texture-statistic.md` | delete |  |
| `m03-before-fresh-start/Kanban/m03-terrain-modelling-2026-11-11--toolsets-survey.md` | keep | `Resources/Docs/Journal/m02-research-phase-evidence.md`; `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--toolsets-survey.md (id)` (2) |
| `m03-before-fresh-start/README.md` | keep | `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11.md (folder)`; `Resources/Docs/Plan.md (folder)`; `Resources/Docs/Retro/m03-2026-12-08/01-commits.md (folder)` (5) |
