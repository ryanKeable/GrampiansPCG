---
id: "backlog-crest-line-layer-2026-12-11"
status: "done"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T04:42:30.000Z"
review: "try 3: send-back (review 1). try 4 (seams only): send-back twice (reviews 2-3), so it stops: the south N-S line is gone, the summit-row edges are weaker, not gone, and hairline pairs across the crest come from the peak shapes (peak-off check). Author decides"
completedAt: "2026-12-11T04:42:30.000Z"
labels: ["backlog"]
judge: "author"
order: "c3"
---
# Crest line: the first layer, tested on its own

From the comparison step (`.scratch/comparison-step/sheet.md`). The author, 2026-12-11, took the set `crest yes, engine layers (decided after the crest test)` (q-a9e672: "As is"). It is the only direct test of 02's hypothesis: does a new set-up make the ridge break into peaks, where the old engine's form 6 failed four tries? It is also a seventh go at form 6's shape, under a new process (ruling 39 stopped tries under the old one).

The objective's item: "One ridge running north to north-north-east through the Patch. Its top breaks into several peaks and saddles, with the highest point (about 913 m on C3) near the north end." Drifts are accepted on real ground (C3, C5 or the neighbours along the ridge) or a researched process (`02-objective.md`, last section).

## Five parts (proposed, for the author to confirm or edit)

- **Goal:** a Seeded crest line whose top breaks into several peaks and saddles, summit near the north, on most of Seeds 42, 101, 202 and 303.
- **Done:** on at least 3 of the 4 Seeds, you read the crest as C3's kind: several peaks and saddles, the summit not dropped on, and no ramps, stripes, mesa or ring wall. Sharpness doesn't count. Each Seed's peak and saddle layout is backed by a neighbour crop or a research note.
- **Don't touch:** `Tools/relief/` (frozen; read only), the rest of the Patch (only the crest line and the cross-section swept along it are built, enough to see the crest), other cards.
- **Proof:** 20 m shaded relief of the four Seeds beside C3 and C5, plain and with the crest highlighted, plus the neighbour crops that back each layout; a fresh `claim-review` with the taste screen (after the wildcard fix).
- **Where seen:** C3's crest (`02-objective.md`: saddles at about 477, 500-535 and 573 m; summit 913 m near the north). 04's crest measures over the 16 km strip: peaks placed irregularly, median spacing about 400 m (`.scratch/clean-harness/assets/04-plan.md`). The old engine's form 6 failures to avoid: the per-row crest shift, the crest as the cliff's lip, the dome, the mesa (`Resources/Docs/Retro/m03-lessons.md` failure 23).

Proposed method (from 04's account and the shapes that passed): a Seeded crest polyline; peaks and saddles placed along it with a minimum gap, spacing drawn from the strip's measured spread; heights sized by prominence above the col (failure 22); a cross-section swept along the line. At most 3 tries, stop after 2 with no visible change. Work folder outside `Tools/relief/`.

The author, 2026-12-11: "Crest" (read as `crest go`, to the option "start it as its own session once the taste fix is done"). Started while the taste-file card (`backlog-taste-file-wildcard-2026-12-11`) was still open: run its `claim-review` with `--taste` once that card lands; if it has not, say on the sheet that the review ran without the taste screen. The five parts above stand as proposed.

## Run, 2026-12-11

Three tries, all used. Sheet: `.scratch/crest-line/sheet.md`; review: `.scratch/crest-line/review-1.md` (send-back); run record: `.scratch/crest-line/note.md`. Try 3 made knobs and a northern summit on every Seed, without try 1's E-W bars. The review found seams at the summit rows, from the height trend applied to whole rows (`unverified` cause), and peaks too faint to read by eye. The sheet asks the author: `accept`, `fail` or `try 4`.

Dials fitted to C3: the crest's start x (900-1500 m), the cliff's share of the relief (all of it at a 550 m crest, half at 900 m), and the cliff width (450-600 m south, 300-400 m north).

Blur check (author asked, 2026-12-11): Seed 101 blurred at 60 m and 120 m (`.scratch/crest-line/out/blur_check_seed101.png`). The summit-row seams stay; the crest knobs soften first. The detector still finds 3 peaks and 4 saddles at both. Diagnosis only; the generator was not changed.
Seam marks (author asked, 2026-12-11): `scripts/seams.py` -> `.scratch/crest-line/out/seams_try3.png`. West seams sit 0-630 m north of each summit row (42 y 2950, 101 y 3390, 202 y 3270, 303 y 3350). East seams: 42 at its summit row and 101 just above it (weak), plus weaker marks at 101 y 590, 202 y 1890 and 303 y 2090. The reviewer's "lower west flank" seam on 202 was not found by this measure.

Try 4 (author, "Fix it at the source in a sub agent", seams only; go-ahead `.claude/go-ahead/2026-12-11-crest-line-try4.md`). A subagent builder fixed both causes in `crest.py`: (1) the trend now shapes only the crest and about 400 m around it; (2) the apron curve no longer adds a 10 m step at the crest in the south. Result (`out/try4_plain.png`, `out/seams_try3_vs_try4.md`): the circled south line is gone, and the summit-row west edges fell 34-59% but are not gone. Reviews 2 and 3 sent it back (claim wording, then unchecked pairs and east marks), so try 4 stops. Peak-off check (`out/check_pairs_peaks_off.png`): the hairline pairs across the crest come from narrow, close-spaced peak shapes, not from the sweep.

**The author, 2026-12-11 (q-647446): "Accept"**, to try 4 (`.scratch/crest-line/out/try4_plain.png`), after being told of the soft summit-row edge and the hairlines across the crest where peaks sit close. The card passes on the author's eye, against reviews 1-3's send-backs. Per the comparison step's decision (`engine layers (decided after the crest test)`), the layered feature-line engine is now confirmed. Left open: the summit-row edge (weaker, not gone) and the narrow-peak hairlines (`out/check_pairs_peaks_off.png`).
