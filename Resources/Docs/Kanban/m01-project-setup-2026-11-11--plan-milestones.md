---
id: "m01-project-setup-2026-11-11--plan-milestones"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-12T02:31:42.936Z"
completedAt: null
labels: ["m01", "wayfinder:grilling"]
order: "a2O"
---
# Plan future milestones

Blocked by: [Detail project scope](m01-project-setup-2026-11-11--project-scope.md)

Create a loose epic card for every milestone after M01 up to the Definition of Done in the brief, and sync the list back into the brief. M02 and M03 come from the brief; later milestones are derived from the Definition of Done gaps (e.g. biomes/vegetation, rendering/lighting, performance, packaging) and marked proposed. This card plans the path only; it does not map or build any milestone.

## Test & pass requirements

1. **Epic cards exist.** Check: list `Resources/Docs/Kanban/` for one epic file per milestone M02+ (M02, M03, plus the derived ones). Expected: each uses the M01 conventions: id `mNN-<slug>-<date>`, label `mNN` (no `wayfinder:map` label yet), status `backlog`, `epic: null`, valid frontmatter, and a `Blocked by:` line on the previous milestone.
2. **Depth is right.** Check: read each epic body. Expected: M02 and M03 carry a goal plus the brief's bullets; derived milestones (M04+) carry only a title and a one-line goal, explicitly marked "proposed, not from the brief". No wayfinder map and no child cards.
3. **Traceable and complete.** Check: for each milestone, trace it to the brief or to a named Definition of Done gap (10 km2 explorable fly-over, 60 fps, high fidelity, Windows app). Expected: every milestone has a traceable source, and no part of the Definition of Done is left uncovered by the full path.
4. **Brief synced.** Check: diff `Resources/ProjectBrief.md`. Expected: MILESTONES gains the derived milestones (title and goal) after M03, existing M01 to M03 text is unchanged, and the additions are marked as added during planning.
5. **Author approval.** Check: the author reads the milestone list and order. Expected: the author explicitly approves it, recorded in the card's `## Review`.

## Re-check against Plan.md

- Scope.md sets the area to 4×4 km (16 km²); this card and the brief still say 10 km², so the brief edit it triggers must use the new figure.
- Derive M02+ from `Resources/Docs/Plan.md` build order (Stage 0 verification, terrain, real-data rules, scatter, sky/lighting, camera/HUD, performance), keeping Tiers.
## Build notes

- Created epics M02-M11 (backlog, `epic: null`, each `Blocked by` the previous). M02/M03 carry the brief's bullets; M04-M11 are goal-only, marked proposed, and trace to Plan.md Stages 0-8.
- Brief: MILESTONES gains 04-11 under an "added during M01 planning" note; M01-M03 text unchanged. DEFINITION OF DONE updated from 10 km² to 4x4 km (16 km²) per Scope.md.
- Not checked: existing frontmatter validity in the Kanban extension UI.

## Review

Author approved the milestone list and order (M04-M11 as proposed) and the area correction, 2026-11-12.
