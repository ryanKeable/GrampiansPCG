---
id: "backlog-taste-file-wildcard-2026-12-11"
status: "backlog"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "check"
order: "c4"
---
# The review tool refuses the taste record (wildcard picture name)

Found in the comparison step, 2026-12-11. `brief.py review --taste Resources/Docs/taste.md` stops with "taste file names a missing picture: seed42_*_C3_X_Y.jpg". The Notes line in `taste.md` names row 1's pictures with a wildcard, and `brief.py` (l.241-246) reads every backticked image name as a path. Both real files exist in `D:/clean-vs-harness-sealed/`. So the comparison step's four reviews ran with no look screen.

The author, 2026-12-11, on the sheet's item "Fix the taste-file fault?": "fix".

## Five parts (proposed, for the author to confirm or edit)

- **Goal:** `claim-review` can pass `--taste Resources/Docs/taste.md` again, so the reviewer screens pictures against the author's rulings.
- **Done:** `brief.py review --taste` builds a brief from today's `taste.md`, with row 1's two pictures listed and hashed. A name that matches no file is still refused.
- **Don't touch:** the rows and words in `taste.md` (the author's verbatim record); the `screen:` line; other hooks.
- **Proof:** a test in `~/.claude/bin/tests/test_brief_taste.py` that fails on today's `brief.py` (wildcard name → refused) and passes after the fix; plus the same `--taste` command from the comparison step, now building.
- **Where seen:** the refusal above, from `brief.py review` on 2026-12-11 (`.scratch/comparison-step/sheet.md`, "Fault found").

Proposed method (lightest first): `brief.py` expands a backticked name containing `*` or `?` with a glob and needs at least one match. That leaves `taste.md` untouched.

The author, 2026-12-11: `taste go` (q-a9e672: "As is"), to the option "Start it as its own session". The five parts above stand as proposed.
