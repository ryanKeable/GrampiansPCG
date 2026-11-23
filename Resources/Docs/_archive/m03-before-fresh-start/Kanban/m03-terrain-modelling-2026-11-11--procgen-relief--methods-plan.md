---
id: "m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan"
status: "ready-to-test"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-22T00:00:00.000Z"
modified: "2026-11-22T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12b5"
---
# Methods plan: how each C3 form gets built, before any build

Parent: `m03-terrain-modelling-2026-11-11--procgen-relief`. Source: grill with the author, 2026-11-22 (Q1 to Q6, all decided; brief confirmed "Yes"). Handoff: `Resources/Docs/Handoff/m03-methods-plan.md`.

```text
Goal: a written, approved plan with one method per C3 form, before any generator change.
Reference: the 12 forms in `Resources/Schemas/landforms/relief/c3-features.md` ("Forms"); the map `Resources/Docs/Visuals/m03-forms/schema_map.jpg`.
Done when: the author approves the plan.
The AI decides: plan format, sketch crops, measures, research questions. Logged here; the author may overrule.
Ask the author only: choices that change what the picture will show, each with a picture.
Standing rulings: on `--procgen-relief`, word for word.
Stop and tell the author: a form with no method that survives its sketch, with what was tried.
```

**Why:** "measure twice build once" (author, 2026-11-22). Six forms were built and still look wrong, and gullies have no method. The aim is dials and Seeds that make C3-type terrain in new layouts, not copies of C3.

Owns: this card; the plan doc `Resources/Docs/Explainers/m03-relief-methods-plan.md` (new); sketches in `Tools/relief/sketches/` (new, throwaway) and `Resources/Docs/Visuals/m03-methods/` (new). Research docs via `mattpocock-skills:research` in `Resources/Docs/Research/`. Reads only: `Tools/relief/` (generator, erosion, forms), `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`, `Resources/Docs/Explainers/m03-terrain-approaches.md`.

## Decisions (author, 2026-11-22)

| Q | Decision |
|---|---|
| 1 Layout | One cuesta ridge. Mirrored (face to the west, folding forces from the other side) is the target; east-facing first if quicker. Mirrored is `backlog-mirrored-cuesta-2026-11-22`. Every method works in the ridge's own frame. |
| 2 Judging | Two pictures, both Seed 42: the **C3 preset** beside C3, and a **moved layout** (bearing 30 deg, ridge moved) judged as plausible C3-type terrain. The author's sign-off stays the only gate. |
| 3 C3 copies | Steps 1-2 keep their methods and sign-offs. `swing_tips` and the upland, hill and spur positions become Seed-drawn by default; C3's values live only in the C3 preset. Steps 1-2 are re-checked on both pictures. |
| 4 Proof | A precedent (named tool, game or paper) for every method, plus a throwaway sketch on a crop beside C3's crop for the six wrong forms (1 crest kink, 3 cliff, 4 tors, 9 dip valleys, 10 spur, 11 upland) and gullies (8). A sketch that fails drops the method. |
| 5 Bearing | The Seed draws within 45 deg of north; the dial takes any angle when set by hand. |
| 6 Placement | The Seed places the crest so the face and part of the floor are inside the Patch. |

Decided by the AI (author approved "all approved so far"): no generator change until the plan is approved (step 3 paused); all 12 forms are planned, erosion forms included; size ranges a Seed may draw (height, face width, cliff strength) are rough ranges around C3, per the "approximate" ruling; layout dials default to "Seed picks within range", any can be pinned.

## Do

1. Per form, write the common route first: how terrain tools, games and papers usually make that form. Research gaps with `mattpocock-skills:research`, each question naming the form ("how do tools make blocky tors on a cliff top?").
2. Order: big shapes, then noise, then water erosion, then slope collapse, mapped onto the step gate (1 section, 2 crest line, 3 along the ridge, 4 rounding, 5 zones, 6 detail, erosion).
3. Sketch the methods for forms 1, 3, 4, 8, 9, 10, 11 on a crop, beside C3's crop, about an hour each. Keep or drop.
4. Write the plan doc; show the author.

## Test & pass requirements

1. The plan doc has one row per form (all 12), each with: step, common route, precedent and licence, dials it exposes, how it follows a moved or turned ridge, how it ports to C++/PCG, sketch result (or "kept, already passes").
2. Forms 1, 3, 4, 8, 9, 10, 11 each have a sketch picture beside C3's crop; dropped methods are listed with why.
3. No method places a form by C3 coordinates; C3's values appear only in the C3 preset.
4. No reused code is GPL; each licence is recorded.
5. The plan doc opens with a plain summary of about 10 lines and one picture of the build order.
6. The author approves the plan. This is the stop rule.

## Build notes

2026-11-22: card written from the grill; nothing built yet.

2026-11-22: plan written, waiting for the author. Plan: `Resources/Docs/Explainers/m03-relief-methods-plan.md`. Research: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan-gaps.md`. Sketches: `Tools/relief/sketches/` (throwaway; each swaps generator functions inside a `with` block). Pictures: `Resources/Docs/Visuals/m03-methods/`.
- Kept: 1 crest (relief eased at the low end), 3 cliff (cap floor + 38 deg face), 10 spur (offset curve + hollow).
- Kept, partial: 4 tors (rounded cell knobs; too regular), 8 gullies (slope stripes; bend near the trunk stalled after 2 rounds), 11 upland (edge set off the apron toe; valleys too fine).
- **No method survived: 9 dip valleys** (tree, deeper tree, tree + stream power). The plan asks the author to pick A Dendry-style written fresh, B a flow run from irregular heads, or C leave it to erosion.
- Decided by the AI (author may overrule): moved layout uses crest x 1100 m at 30 deg; floor width drawn 800-1100 m; cliff face 38 deg; tor knobs start 250 m above the floor.
- `generator.py` and `erosion.py` not edited. Status stays `in-progress` until the author approves.

2026-11-22: author: "Form 9: A". Sketched `Tools/relief/sketches/s9_dendry.py`: a Dendry-style valley tree, written fresh (Dendry's code is GPL-3.0 and not used). Round 1 (three levels) branched and joined but was busy. Round 2 (two levels, 800 and 400 m; trunk hollows 350 m wide, 80 m deep) is **kept, partial**: broad branching hollows, softer than C3. Plan doc updated (form 9 row, section, "Decided"). Decided by the AI: two levels, lift 0.45 of spacing, depth 80 m. Waiting on approval of the whole plan.

2026-11-22: **author approved the plan** ("Approved. Continue with M03a in a new session"), after the short version in chat. Test 6 met. Status `ready-to-test`, per the project rule (only set `verified` when asked). The build continues on `--generator`; handoff `Resources/Docs/Handoff/m03a-build-methods.md`.
