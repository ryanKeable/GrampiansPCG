---
id: "m03-terrain-modelling-2026-11-11--terrain-rules"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:research"]
order: "b05"
---
# Terrain rules: one rule per force

Blocked by: none (reads finished research)

Brief bullet 1: "classify terrain modelling as a set of rules based on research (tectonic shifts, geological make up, ancient volcanic/river activity, erosion)". Write the rule set the simulation will implement. One rule per force: west-directed squeeze, folding, granite intrusion, uplift, erosion that wears hard and soft rock at different speeds (stream-power cutting), hillslope smoothing, outwash.

Reads: `Research/m03-terrain-modelling-2026-11-11--forces-to-fields.md`, `--landscape-evolution-models.md`, `--sandstone-erodibility-k.md`, `Resources/Schemas/terrain/`. These two last docs have no card; this card is their home.

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md`.

## Test & pass requirements

1. **Summary.** Check: opens with a plain-language summary of about 10 lines (what the rules are, what they mean for the Patch) and one Mermaid picture of the rules in simulation-step order, arrows labelled. Expected: present, no C++.
2. **One row per force.** Check: a table with columns rule, field it uses, dial it exposes, simulation step that applies it, source and licence. Expected: every force listed above has a row.
3. **No invented numbers.** Check: every number cites a source or is marked `unmeasured` or placeholder. Sandstone K values are carried over as `unverified` placeholders from the sandstone-erodibility-k doc. Expected: no uncited rule number.
4. **Seed boundary.** Check: each rule says whether the Seed touches it. Expected: only ranged dials and starting noise take the Seed; hardness map, exponents and step order are pinned.
5. **Skipped physics.** Check: a list of what is left out (flexure, deposition, lakes) with the reason and `unverified` where it is my reasoning. Expected: present, for the author to confirm.
6. **Dial list handed on.** Check: a list of the dials the rules need, flagged against the pilot squeeze and dome schemas (existing vs new). Expected: this list is the input to `schemas-extend`.
7. **Open questions.** Expected: placeholders, none guessed.

**Style (author).** Journal style: short headings, terms defined in one clause, main body about one page, detail below.

## Build notes

Built 2026-11-18 after a 4-round grill with the author (decisions listed at the end of the output doc).

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md`; picture `Resources/Docs/Visuals/terrain-rules-rock-stack.svg` (rendered, overlaps fixed, read the JPEG; looks-good is the author's call).

Checked against the 7 requirements (my read of the doc, not an independent review):
1. Summary and Mermaid in step order, arrows labelled, no C++: present.
2. Table with rule, field, dial, step, source and licence: one row per force (squeeze, folding, granite, uplift, stream power, creep, outwash), plus rain and start surface.
3. Numbers: each has a source or `unverified`/`unmeasured`/placeholder. Sandstone K carried as `unverified` placeholders. Not machine-checked.
4. Seed boundary: a column in the table; pinned items listed.
5. Skipped physics: flexure, deposition, lakes, dykes, reasons marked `unverified`.
6. Dial list handed on, existing vs new, with the x-read-by remap note.
7. Open questions: placeholders, none guessed.

Not verified: granite size (search summaries only), Landlab runoff input, inflow ring design (mine). The author confirms the skipped-physics list.

## Verification

Independent review 2026-11-18 (author asked for the test). Read the output doc in full; checked numbers against the source docs and dials against the schema files. All 7 pass.

1. Pass. Summary has 9 bullets (about 10 lines), no C++. One Mermaid flowchart S (setup) to L (loop) to F (finish), arrows labelled ("rock stack, K per rock, start heights", "final heights").
2. Pass. Table columns Step, Rule, Field, Dial, Seed, Source and licence. Rows: S1 squeeze, S2 folding, S3 granite, S4 start surface, L1 rain, L2 stream power, L3 creep, L4 uplift, F1 slope cap, scree and outwash. Every force on the card has a row (outwash shares F1).
3. Pass. Checked against sources: K cap 1e-8, base 3e-7, ratio 30, m 0.5, n 1 match `sandstone-erodibility-k` and are marked `unverified`. D 1e-7 to 1e-1, critical slope 0.6 to 1.4, 5% apron, fan 20 to 50 m, uplift 1e-5 to 1e-4 and 2e-5 match `forces-to-fields` / `landscape-evolution-models`. 860 and 815 mm/yr are in the M02 topography doc ([A]), not the M03 docs. Granite 20 x 11 km is marked `unverified`. Loop count and step are placeholders. No uncited number.
4. Pass. Seed column on every row. Pinned: stack layout, hardness map, exponents, loop count, step order.
5. Pass. Flexure, deposition, lakes, dykes and sills, each with a reason; marked mine and `unverified`.
6. Pass. Existing and new dials listed. Spot-checked against schemas: squeeze has bearing, intensity, layerThickness; dome has count, position, radius, height; erosion has rainfall (default 860, note says Landlab runoff `unverified`), kCap, kBase, diffusivity. Also run has loopCount and timeStep.
7. Pass. Six open questions, all placeholders (granite K, granite size, numeric ranges, loop count, Landlab runoff, inflow ring).

SVG: rendered with `render-svg.ps1` and read the JPEG. No labels overlap each other. One nit, not a failure: at 480 px the bottom-left edge of the sandstone band runs behind the legend swatch row. Look and feel is the author's call.

Minor notes for the author (not failures): S3 says "one granite body per Patch" but the dial list defaults granite share to 0; the summary does not say whether granite is on by default.
