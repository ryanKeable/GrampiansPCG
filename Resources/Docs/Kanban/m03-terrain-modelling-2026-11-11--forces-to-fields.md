---
id: "m03-terrain-modelling-2026-11-11--forces-to-fields"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m03", "wayfinder:research"]
order: "a0"
---
# Geological forces as spatial fields

Blocked by: none (reads the finished M02 geology cards)

Turn the Grampians formation research into a spatial/math description that can be applied to 3D geometry: for each geological force, which direction it pushes, what rock moves, why, and what field (a number or arrow per spot on the 4x4 km grid) it becomes for the PCG terrain pipeline.

Author's questions (2026-11-13):
- What force does rising magma apply under the crust, and in which directions?
- What tectonic squeezing forces act on the surface crust, and what erupts during these changes?
- Which rock types move in which direction, and why?

Decided with the author: Grampians-true model (squeeze and tilt main, granite a small local intrusion, volcanics only beside the ranges); game-ready fields, not stress/strain equations. The OzGeology video says granite rose AFTER folding and was "not large enough to create their own mountains"; the "upfolded domes" (Wonderland, Mt Difficult) come from squeeze, not magma.

Author rulings (2026-11-13): axes convention N=+X, E=+Y, up=+Z accepted. Which of the 14 candidate parameters become real is deferred until the PCG and Mesh Terrain tools are known. No further reading of GSV Report 107 or the Henry Mountains papers for now. Follow-up: `m03-terrain-modelling-2026-11-11--parameter-schemas`.

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--forces-to-fields.md` and `Resources/Docs/Explainers/forces-to-fields.md`.

## Test & pass requirements

1. **Summary.** Check: the research doc opens with a plain-language summary of about 10 lines (what we found, what it means for the Patch). Expected: present, no equations, one picture where the visual rules apply.
2. **Three questions answered.** Check: a section per question (magma push, squeeze and eruptions, rock movement). Expected: each says direction, what moves, and why, in plain terms. It states clearly where the Grampians do NOT show a textbook effect (magma doming, eruption during the squeeze).
3. **Force table.** Check: one row per force (west-directed thrust squeeze, folding/doming by squeeze, granite intrusion, uplift of the land ~6 Ma, differential erosion, outwash). Expected: columns for force, direction (compass and up/down), rock moved, why, when, source.
4. **Field table.** Check: each force maps to a field on the grid (for example direction vector, dip angle, uplift rate, rock hardness, intrusion footprint). Expected: field name, shape (scalar or vector), units, value or `unmeasured` with how to measure it (for example Vicmap DEM in M05). No invented numbers.
5. **Coordinate convention.** Check: the doc states one axes convention for the Patch (north-south ridges, west tilt, up) and how it maps to Unreal's axes. Expected: stated, marked as a proposal; Unreal axis facts verified or `unverified`.
6. **Visuals.** Check: the Explainer has a cross-section and a plan-view picture with arrows for each force, plus a cause chain. Expected: Mermaid or an open-licence/render-checked SVG; says what is simplified. Look and feel is the author's call.
7. **Citations and licences.** Check: each claim has a source and licence; videos are pointers only. Expected: no uncited rule number; unverified items marked.
8. **Link to pipeline.** Check: a section maps the fields to the candidate M03 pipeline in `m02-research-phase-2026-11-11--terrain-generation-techniques.md`. Expected: which step consumes which field.
9. **Open questions.** Check: listed as placeholders, none guessed.
10. **Author-set parameters (added 2026-11-13).** Check: the research doc has a parameters section covering squeeze direction (compass bearing), squeeze intensity, and magma dome (count, position, radius, height). Each parameter says its default (from the research, or `unmeasured`), whether it is pinned or "value plus range" (Seed picks inside the range; unset means the Seed picks inside the researched default range), and that user settings are inputs, not randomness, so the Seed-only-randomness rule holds. Expected: set through an editor data asset (Must-tier HUD unchanged; HUD sliders listed as Nice); dome controls are marked as a creative layer, "not seen in the Grampians", with a real open-licence doming source cited for dome shape/uplift or the gap stated; the Explainer shows the parameters and the squeeze direction as a variable, not a fixed arrow.

**Style (author).** Written like the Journal: short headings, plain bullets, no jargon without a one-clause definition. Main body about one page; detail below.

## Build notes

Research doc written (task 1): `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--forces-to-fields.md`. It has the summary, one Mermaid cause chain, the three question answers, force and field tables, a proposed coordinate convention (N=+X, E=+Y, up=+Z; 1 uu = 1 cm and yaw direction checked in the UE 5.8 headers), a rock-moves-where table, a pipeline mapping, open questions and a sources/licences detail section.

Requirements: 1, 2, 3, 4, 5, 7, 8, 9 written and self-checked. Weak points: 5 (Y-right and left-handed wording only seen via search snippet, `unverified` in the install); 7 (most sources have no stated licence; videos are pointers only). Requirement 6 (Explainer pictures) is not done; it is task 2.

Not verified: squeeze azimuth (sources conflict: E-W vs NW-SE), per-block dip, any value from GSV Report 107 or Cayley and Taylor 1997 (unread, only a thesis summary), granite size, the 60 degrees west dip location, licences.

Task 2 (Explainer) written: `Resources/Docs/Explainers/forces-to-fields.md` with `Resources/Docs/Visuals/forces-cross-section.svg` and `forces-plan-view.svg`, a Mermaid cause chain, a rock-moves-where table, a So-what line and a simplified/invented note. Requirement 6 met: both SVGs were rendered and checked for overlaps, cut-off labels and size (no overlaps seen in one round each). Squeeze azimuth drawn as E-W solid arrow plus dashed NW-SE arrow, both marked disputed. Gap: the plan-view "streams run west" arrow is inferred from west dip, marked `unverified`. Look and feel is the author's call, so status is `ready-to-test`, not verified.

Task 3 (requirement 10, research doc only) 2026-11-13: added "Parameters (author-set)" to the research doc: one scheme table (name, group, type, default, mode, drives, read by), pin/range/unset rules, inputs-not-randomness note, data-asset placement (HUD sliders Nice-tier), the six named-example rows (bearing, intensity, dome count/position/radius/height), a plain-words worked example, how the bearing rotates the N=+X convention, and a Candidates table (14 rows, author picks). Summary, field table, pipeline mapping, conflicts and open questions updated; dome source D1 added. Dome source: USGS Bulletin 2158 / Pollard and Johnson 1973 (Henry Mountains laccoliths), snippets only (pages 403), licence `unverified`; McCaffrey and Petford not found. Dome ratio is a placeholder. Requirements 1, 4, 7, 9 re-read and still hold. The Explainer still shows a fixed squeeze arrow and must be revised (second half of requirement 10); status stays `in-progress`.

Task 4 (requirement 10, Explainer half) 2026-11-13: Explainer revised. Plan view is now two panels: (1) squeeze bearing as a fan of arrows (default plus dashed alternatives) labelled "bearing: author-set, Seed picks inside range", with the "disputed" note kept only as the source of the default range; (2) ridges perpendicular to the squeeze, with a dashed second ridge set for another bearing. Cross-section is now two panels: A the real forces with granite kept as the small intrusion, B an optional dashed dome (wide low lens, layers bending away) labelled "default off, not seen in the Grampians". Explainer gained a "Parameters you can set" table (bearing, intensity, dome count/position/radius/height; pinned / value plus range / unset), a pointer to the research doc's Candidates table, a labelled Mermaid flow (data asset to terrain pipeline), and an updated simplified/invented note (dome ratio and fan angles are placeholders). Both SVGs rendered once and checked for overlapping text, cut-off labels and size; none seen; the dome label leader and the converging arrowheads in plan panel 1 are close but clear. No numbers added. Requirement 6 and the visual half of 10 are met; look and feel is the author's call, so status is `ready-to-test`.
