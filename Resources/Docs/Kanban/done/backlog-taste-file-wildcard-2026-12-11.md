---
id: "backlog-taste-file-wildcard-2026-12-11"
status: "done"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T03:40:00.000Z"
completedAt: "2026-12-11T03:40:00.000Z"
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
- **Proof:** a test in `~/.claude/bin/tests/test_brief_taste.py` that fails on today's `brief.py` (wildcard name â†’ refused) and passes after the fix; plus the same `--taste` command from the comparison step, now building.
- **Where seen:** the refusal above, from `brief.py review` on 2026-12-11 (`.scratch/comparison-step/sheet.md`, "Fault found").

Proposed method (lightest first): `brief.py` expands a backticked name containing `*` or `?` with a glob and needs at least one match. That leaves `taste.md` untouched.

The author, 2026-12-11: `taste go` (q-a9e672: "As is"), to the option "Start it as its own session". The five parts above stand as proposed.

## Done (2026-12-11, judge: check)

- **Method, one step past the proposal:** a glob alone would still refuse today's `taste.md`. Its Notes name is bare (`seed42_*_C3_X_Y.jpg`), and no such file sits beside `taste.md` or at the repo root. So a name with `*` or `?` counts if it matches a file on disk (absolute, next to the taste file, or from the repo root) **or** the file name of a picture the record already lists. A wildcard that matches nothing is refused: "the wildcard matches nothing". Code: `~/.claude/bin/brief.py`, the `--taste` block in `cmd_review`; usage text updated.
- **Proof:** `~/.claude/bin/tests/test_brief_taste.py` has 3 new tests. Two of them failed on the old `brief.py` with the card's error ("taste file names a missing picture: seed42_*_X.jpg", "pics/*.jpg"). After the fix 11/11 pass. The real command `brief.py review ... --taste Resources/Docs/taste.md` exits 0, and the brief lists `c3_20m_plain.jpg` and row 1's two pictures with hashes. `seed42_whole` sha256 54e6bc28a67e198b matched a separate `Get-FileHash`. `taste.md`: no diff.
- **Review (claim-review, sonnet reviewer):** no fault found. Not run by the reviewer, because it can only read: the tests and the real command.
- **Idea, not built:** a wildcard whose only matches are folders named like pictures (`x.jpg/`) would crash instead of being refused. It is untested and unlikely in practice.
