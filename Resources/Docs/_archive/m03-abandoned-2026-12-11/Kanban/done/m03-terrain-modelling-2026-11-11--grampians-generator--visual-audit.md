---
id: "m03-terrain-modelling-2026-11-11--grampians-generator--visual-audit"
status: "done"
result: "fail"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--grampians-generator"
dueDate: null
created: "2026-11-24T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: "2026-12-11T00:00:00.000Z"
labels: ["m03"]
order: "b21"
---
# Visual audit: frozen per-fault checks vs C3 (Step 0)

> Parent card archived 2026-12-11 (ticket 20): `Resources/Docs/_archive/kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`. Its standing rulings are there. The `epic:` id names that archived card.

Standing rulings: see the parent card (copied unchanged there). Design: `Resources/Docs/_archive/handoff/m03-visual-audit-review.md` §2 and §4 Step 0.

**Owns:** `Tools/relief/visual_audit.py`, `Tools/relief/tests/test_visual_audit.py`, `Resources/Schemas/landforms/visual_audit.json`.

**Pass:** C2–C6 each pass every check that applies; each check fails at least one negative control built for its fault (flat, tilted plane, fBm, Run 2 output, 34 m wire cliff, periodic ribs). A fresh opus reviewer confirms; then the JSON is frozen with a sha256 test.

## Build notes
Built by an opus subagent (2026-11-24). `relief/tests/test_visual_audit.py`: 12 passed, 5 skipped (re-run by the orchestrator, same result). Not frozen; no reviewer yet. **Step 0 did not pass.**

| Check | Sound? | Why |
|---|---|---|
| 1 scarp profile | yes | fails the wire cliff. But the band from real windows (≤ 6.86°, set by C5's 5.48) also lets Run 2 pass (4.9–6.3°) |
| 1b bench guard | no, as written | C3's own minimum is 19.5°, under the 20° trigger, so it never applies. C3 − 4° (15.5) would fail Run 2 (11–14°) and pass C5 (25.6) |
| 2 contour tortuosity | no | at σ 60 m C3 reads 1.03; a straight contour (1.0) sits inside ±15 % |
| 3 rib period | no | 20 m ribs at 650 m are lost in C3's own along-strike variation (40 m ribs are caught) |
| 4 asymmetry | weak | only fBm fails it |
| 5a bearing | yes | |
| 5b bow | no | C3 itself bows about 400 m (checked on a C3 hillshade); author max 220 m |
| 6 masks, 7 outliers/apron | fixed author bands | 7's apron widths swing 320–580 m with the toe threshold: `unverified` as a measure |

Wider fault: of C2, C4, C5, C6 only C5 has a scarp (median profile reaching 30°), so "bands from real windows" rests on one window.

Scarp try 3 on the audit: check 1 passes on all Seeds (1.8–2.7°, under the author's 4.0); bench minimums 17–20°.

### Fix rounds 2–4 (2026-11-24)
Applied the author's rulings ("Be guided by c3 - don't hard code values"; lobes by picture). Every band is now C3's value with a tolerance. Narrow test: 18 passed, 7 skipped. JSON sha256 `ab176036…2c9c`, not frozen.
- **Judged (each fails an aimed control):** 1 profile (wire cliff), 1b bench ≥ C3 − 4° (all 4 Run 2 Seeds), 5a bearing (40° cuesta), 5b bow 303–505 m (straight and 800 m arc), 6a cliff cover (flat), 6b rim (fBm, blurred C3), 7a 1–2 closed east hills (straight cuesta), 7b hill prominence (fBm).
- **Information only:** 2 tortuosity, 3 ribs (lobes go to the author's picture); 4 and 4b asymmetry (stall rule: two definitions failed, as a mirrored C3 passed both; the west slope goes to the picture as well); 7c/7d apron widths (swing 90–440 m with the toe rule).
- Next: a fresh opus reviewer tries to disprove it before the freeze.

### Fix round 5 (2026-11-24, after reviewer FAIL)
Reviewer found: a terraced C3 passed 1b; two-sided bands were widened on both sides by C5; 5b was unsigned and driven by the crest end. Fixed by the builder; narrow test 19 passed, 7 skipped (info-only checks and the sha test). JSON sha256 `33f036ba…ea2c`, not frozen.
- 1b re-steepening (largest later rise on the slope curve to 600 m): band ≤ 0.91°; fails all 4 Run 2 Seeds (5.2–9.2) and the terrace C3 (31.4).
- One-sided bands: 6a 1.74–4.23 % (wire cliff now fails), 6b 0.405–0.878, 5a −17.7 to 7.53°.
- 5b signed bow −344 to −168 m (C3 −224); west bow, mirrored C3, straight and 800 m arc fail.
- Unsound judged check = test failure; 7a/7b "not found" = fail (C5 fails them); σ 1.25-cell prefilter.
- Scarp try 3 on this audit: 1b fails Seeds 42/202/303, 5b fails 42/101/303, 5a fails 202/303, 7a/7b fail 101/202/303.
- Next: the same reviewer re-checks before the freeze.

### Fix round 6 and freeze (2026-11-24)
- 1b window cut to 0–400 m (past ~380 m it read the apron, info-only). Band ≤ 1.061°: C3 scores 0.00, so C5's one-sided widening sets it (no fixed number, per the author's ruling).
- The reviewer re-checked and passed it: every judged check fails its aimed control; the terrace is a real terrace, not tuned.
- **Frozen:** `visual_audit.json` sha256 `00583c1a009cb1824bbd1af233174eeb27d286634dbd3a8b41ccde871620394a`, pinned in `test_visual_audit.py`. Narrow test: 20 passed, 6 skipped (the info-only checks).
- Known limits (reviewer): 1b can't see a bench more than 400 m out; 5a accepts Seed 42's NNW strike through the C5 widening (the author's call); 7a/7b bands rest on C3 alone.
