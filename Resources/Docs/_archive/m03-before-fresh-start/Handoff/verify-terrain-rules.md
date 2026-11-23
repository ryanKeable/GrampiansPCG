Project: D:\Unreal\Projects\PGenAusLandscape (UE 5.8 Grampians case study). Read CLAUDE.md first. Follow ask-dont-guess: if the brief has a gap, ask the author. Do not commit.

# Task: verify card terrain-rules (the author asked you to test it, so you may set status)

Card: Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--terrain-rules.md (status ready-to-test). Output under test: Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md and Resources/Docs/Visuals/terrain-rules-rock-stack.svg. Inputs it claims to read: Research/m03-terrain-modelling-2026-11-11--forces-to-fields.md, --landscape-evolution-models.md, --sandstone-erodibility-k.md, Resources/Schemas/terrain/.

Do an INDEPENDENT review (the builder only self-checked). For each of the card's 7 Test & pass requirements, read the output doc in full and record pass/fail with evidence (quote the row or line):
1. Plain ~10-line summary + one Mermaid picture in step order, arrows labelled, no C++.
2. Table: rule, field, dial, step, source+licence; a row for every force listed on the card.
3. No invented numbers: list every number in the doc and check it has a source, or is marked unmeasured/placeholder/unverified. Sandstone K must be carried as unverified placeholders.
4. Every rule states whether the Seed touches it.
5. Skipped-physics list present (flexure, deposition, lakes...).
6. Dial list present, existing vs new vs the pilot squeeze/dome schemas in Resources/Schemas/terrain/. Spot-check 3 dials against the real schema files.
7. Open questions are placeholders, none guessed.
Also check: the SVG renders (.claude/scripts/render-svg.ps1) and has no overlapping labels; do not judge look and feel.

Outcome: if all 7 pass, set the card's status to "verified" and add a short "Verification" section to the card's Build notes with your evidence. If any fail, leave "ready-to-test", list the failures in the card, and tell the author. Owns: that one card file only. Do not edit the research doc, schemas or any other card; report fixes needed instead. Another session may be working elsewhere in the repo; do not touch other files.

Note: the author said schemas-extend and parameter-schemas are already verified (confirmed in the board).
