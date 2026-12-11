# Ticket 20: stale docs survey, as applied (2026-12-11)

**Summary.**
- Every doc outside `_archive/` was read in full (steering docs) or from its heading and summary line (history docs). Each was checked against the map's decisions (02, 04, 05, 08, 13, 19) and `Retro/m03-lessons.md`.
- The plan had been to **delete by default**. The checks changed that: `ProjectBrief.md`, `Scope.md` and `Plan.md` hold product decisions found nowhere else, so they were kept and their stale lines fixed.
- The old-engine docs are needed for the comparison step. Code comments, research docs and open cards link to them. So they got a banner and stayed in place: "old engine, reference, not instructions".
- **Moved to `_archive/`:**
  - 93 M03 handoffs. 05 and 08 decided that handoffs go.
  - The `GeminiReview/` snapshot, as retro 04 recommended.
  - Their links in 21 docs and cards were rewritten. Code comments were left alone, because code is out of scope.
- The project `CLAUDE.md` is queued as rule #4 (08's file plus a Terrain section pointing at 02 and 04). It needs the author's accept.
- Memory pruning is not done. Neither are the stale open cards or the trim of images in `Visuals/`. See "Left open" below.
- **Archive pruned** (author's rule: delete what nothing outside the archive names). Round 1 deleted 61. The fresh review found 7 of those still named, so round 2 restored all 61 and fixed the matcher: of 203 files, 154 are kept and 49 deleted (`_archive/DELETED.md`, `20-archive-links.md`).
- **Proof is `20-checks.py`** (coverage, stale lines, archive), not a hand table. This follows the author's 2026-12-11 ruling to follow best practice and the context-engineering post; see the ticket's Done section.

## Kept, stale lines fixed

| Doc | What changed | Source |
|---|---|---|
| `Resources/ProjectBrief.md` | GitNexus line struck through. Done-when: the author signs off Seeds 42/101/202/303 beside C3 and C5 (was the 12 C3 forms). 03a reworded to the product. M05's "name three Seeds" replaced by the four. | 08; 02 Q1, Q3, Q4 |
| `Resources/Docs/Scope.md` | The calibration loop replaced by 02's objective and 13's judging. The determinism rule split: same Seed gives the same export bytes (blocking) vs across machines (Nice). Review Seeds 42/101/202/303. The DEM's role is now reference, not ranges. | 02, 13, 06 D9, D5 |
| `Resources/Docs/Plan.md` | l.38 rewritten (P6). Determinism lines, C3 + ring + C5, Stage 1 and 2 checks, Seeds, erosion method (no longer chosen), window A marked as history. A 12-11 revision line added. The M01 "cards to re-check" removed. | 02, 04, 13, 19, lessons |
| `Resources/Docs/VISUAL-EXPLANATIONS.md` | "a hook blocks larger images" removed (the image hook is deleted) | 05, 08 |
| `Explainers/clean-harness-08-at-a-glance.md` | "Nothing is installed yet" → installed 12-10 | 08 |
| `CLAUDE.md` | Queued, not applied: rule #4 | D5, D7, 08 |

Kept as is: `GLOSSARY.md`, `VSCODE-SETUP.md`, `References/INDEX.md` and the source notes, `Tools/unreal/README.md`, `Journal/` (PROCESS, TEMPLATE and the evidence records), `Retro/`, `m03-lessons.md`, `Explainers/grampians-formation.md`, the M02 research, `pcg-landscape-5.8.md`, transcripts, and 03's research doc.

## Banner, kept in place

| Banner | Docs |
|---|---|
| Old engine, reference | `Tools/relief/ARCHITECTURE.md`; `VALIDATION.md` (plus: gates replaced by 05, 08 and 13; rulings carried into 02); `Schemas/landforms/elements.md` (plus: was the pass/fail list); `relief/rows.md`; `Schemas/terrain/README.md`; `geology-spec.md`; Explainers `m03-generator-layers`, `-tiers`, `-west-base-level`, `-contour-comparison-try3`, `-sim-diagnosis` |
| Superseded C3 reading (use 02's keeps list) | `relief/c3-features.md`; `Explainers/m03-c3-reading.md` (shapes 4, 5, 6, 10 and 11) |
| Read with 02 | `Explainers/m03-se-neighbours.md` ("rounded hill") |
| History section | `Explainers/m03-terrain-approaches.md` ("Where we are") |
| Research for a frozen route | 9 Research docs from retro 04's list: `late-uplift`, `sandstone-erodibility-k`, `forces-to-fields`, `terrain-rules`, `deformation-research`, `parameter-schemas`, `start-surface`, `interactive-tuning-viewer`, `procgen-relief--methods-plan-gaps` |

## Moved to `Resources/Docs/_archive/`

- `handoff/`: all 92 `m03-*` handoffs and folders, plus `phase1-audit/` (93 entries). Left in `Handoff/`: the 12-08 and 12-10 process reviews and the skill-adoption files, which are inputs to the map.
- `GeminiReview/` (3 files).
- Known side effect: relative links inside the archived handoffs that point out of the folder now miss by one level, and so do links to the 49 deleted files. They are history, so this was accepted.

## Left open

1. **Memory pruning** (20's last step, from `08-rules.md`): not done. It needs its own short session.
2. **Stale open cards: archived** (author, 2026-12-11). 13 cards moved to `_archive/kanban/`, each with a banner giving the reason: the M03 epic, the grampians-generator card and its sub-cards f6-f9, pit-sweep, quilt-roughness, cleanup and milestone-review (old engine; ruling 39 for f6), and calibration-windows, dem-stats and phase1-measures (superseded by 02). Still on the board: `export-contract` and `visual-audit`, whose parent card is archived.
3. **`Visuals/` trim:** about 270 pictures of failed tries (retro 04's trim list). Images were out of scope.
4. **GLOSSARY gaps (an idea, not built):** C3, C5, ring, form, recipe, dial, claimed pass and judge are used everywhere and not defined.
5. **`04-differences.md` and 02's differences table** (P7) were not folded in row by row. Their substance (C3 reading, Seeds, who judges) is covered by the fixes above.
6. **Code comments** in `Tools/relief/visual_audit.py` and `Tools/ridges/*.py` still name `Handoff/` paths.

## `CLAUDE.md` lines that point at surveyed docs (for ticket 22)

Ticket 22 owns `CLAUDE.md`. The queued rule #4 drops or replaces lines 7-9.

| Line | Points at | Now |
|---|---|---|
| 3 | `Resources/Docs/GLOSSARY.md` | Kept as current |
| 7 | `Resources/Docs/Handoff/m03-fresh-start-brief.md` | Moved to `_archive/handoff/`; dead path. #4 replaces the line with the 02 and 04 pointers |
| 8 | `Tools/relief/ARCHITECTURE.md` | Old-engine banner; #4 calls it reference for the comparison step |
| 11 | `Explainers/m03-terrain-approaches.md` | Kept, with a note on its stale section; `.claude/go-ahead.md` points here too |
| 12 | `Resources/Schemas/landforms/elements.md` | Old-engine banner. The "Approximate" rule still cites it for the author's named omissions; #4 keeps that pointer |
| 14 | `Resources/Docs/Plan.md` | Kept and fixed |
| 19 | `Resources/Docs/VISUAL-EXPLANATIONS.md` | Fixed (the image-hook clause removed) |
| 46 | `Resources/Docs/Kanban/` | 13 stale open cards archived to `_archive/kanban/`, including the M03 epic. Ticket 22: line 10 ("standing rulings sit at the top of the active card") now has no active M03 card; the rulings are in the archived epic and generator card |
