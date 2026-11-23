---
id: "m03-terrain-modelling-2026-11-11--procgen-relief--tune"
status: "in-progress"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T10:07:22.808Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12e"
---
# Tune and review: pass the schema, then the author's eye

Parent: `m03-terrain-modelling-2026-11-11--procgen-relief`. Brief: `Resources/Docs/Handoff/m03-procgen-relief.md`.

Tune dials against the schema on Seed 42, then check Seeds 1337 and 2026 untouched. Log every change in `Tools/data/relief_out/log.md`.

Dial rule (author, 2026-11-19): dials may be tuned to pass the schema, with the citation rule waived for tuned values. Each tuned value is logged as "tuned, not sourced" with its default and final value, in the log and the Build notes. Seeds 1337 and 2026 must pass untouched.

Stall rule: if 3 iterations in a row don't visibly improve the side-by-side picture, stop and report to the author with a recommendation; don't add new measures to keep going. Cap 20 iterations.

## Test & pass requirements
1. The author signs off the Seed 42 side-by-side with C3. Seeds 1337 and 2026 wait for the final build (author, 2026-11-19).
2. Card stays `ready-to-test` until the author rules. Schema rows are diagnostics, not the gate (autopsy fixes, 2026-11-21).
3. Report: pictures, schema table, dials tuned, what is `unverified`.

## Build notes
