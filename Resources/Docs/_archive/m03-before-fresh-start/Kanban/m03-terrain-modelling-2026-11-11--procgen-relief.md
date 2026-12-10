---
id: "m03-terrain-modelling-2026-11-11--procgen-relief"
status: "in-progress"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-21T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "b12"
---
# Procedural relief: tested proc-gen techniques, validated against C3's feature schema

```text
Goal: Seed 42's relief reads as C3 in a side-by-side hillshade.
Reference: C3 hillshade. The AI first writes each form as a plain model with a marked-up picture; the author confirms or corrects.
Done when: the author signs off the side-by-side. Numbers are for the AI's diagnosis only.
The AI decides: measures, tolerances, windows, iteration count. Logged in Build notes; the author may overrule.
Ask the author only: choices that change what the picture will show, each with a picture.
Standing rulings: below, word for word.
Stop and tell the author: after two rounds with no visible change, with a different method to try.
```

## Standing author rulings (copy unchanged into every handoff)

- Seed 42 only: "only need one seed for now - multiple seeds is for the final build" (2026-11-19).
- Approximate: "We cannot be so precise ... The window exists as a rough guide as to what kind of terrain we need to achieve." (2026-11-18); "this is starting to sound like we are heading into precision rather than approximtion and emulation" (2026-11-19).
- Base-step gate: "the first 4 passes needed to be verified first as that leads to the rest of the shape of everything else" (2026-11-20).
- Build what I describe: "c3's crest line in the zoomed picture looks like a low freq sine wave along a bearing with each peak of the wave hitting diff amplitudes and layered wioth additional contanst bump noise" (2026-11-20), then "I've asked you to iterate on the sine wave algorithm until it fits the current c3 swing with a tolerance of 10%" (2026-11-20, quoted from the autopsy).
- Sources: "Yes for this project and all others treat sources as a guide and idea. We do not have to be constrained by them" (2026-11-21).
- Test: "looks like C3 to the author; geology is a source of ideas, not a test" (autopsy proposal, approved 2026-11-21).
- Plan before building: "The phrase measure twice build once holds value here. No point wasting build time on methods that may fail." (2026-11-22)
- Outcome: "The ultimate outcome is to have the ability to tweak dials in the editor or set different seeds to generate terrain landscapes that fit the profile without being put copies of C3 - for instance, the ridge line could be in the east and bearing on a different angle in another seed but the flow on steps would still generate appropriate terrain" (2026-11-22)
- Mirrored layout: "1 B - it would hold the assumption that the tectonic folding came from forces in the opposite direction. A plausible hypothesis to generate from. If A gets us there sooner that's fine but b needs to be added to the backlog" (2026-11-22)

Source: author, 2026-11-19, after round 2 of direct ridges stalled. Brief: `Resources/Docs/Handoff/m03-procgen-relief.md`.

**Why:** two days of rebuilding C3 from hand-made rules (traced lines, measured profiles, warps, Landlab erosion) gave nothing usable. C3 is there to validate the procedural work and to set a goal, not to be copied. So: take C3's features and rules out as a schema, and generate relief with tested proc-gen techniques until it passes that schema and the author's eye.

Supersedes: `--direct-ridges` (parked, results kept as evidence).

Owns: `Tools/relief/` (new), `Tools/data/relief_out/` (new), this card and its sub-task cards, `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`, `Resources/Schemas/landforms/relief/` (new). Reads only: `Tools/landforms/`, `Tools/ridges/`, `Tools/forces/`, `Tools/dem_stats.py`, `Tools/data/ridges_out/`.

## Sub-tasks (order: 1, then 2 and 3 in parallel, then 4, then 5)

| # | Card | Does |
|---|---|---|
| 1 | `--procgen-relief--research` | How studios, terrain tools and papers build this kind of relief and validate it; the gap list |
| 2 | `--procgen-relief--schema` | C3's feature schema: rows that can tell a good field from iteration 10, with C3 ranges |
| 3 | `--procgen-relief--generator` | Base shape, rock layers and pre-erosion detail (family 1) |
| 4 | `--procgen-relief--erosion` | A tested erosion pass (family 2) |
| 5 | `--procgen-relief--tune` | Tune to the schema on Seed 42, confirm on 1337 and 2026, show the author |
| done | `--procgen-relief--methods-plan` | One planned, sketched method per C3 form; **approved by the author 2026-11-22**. The build resumes on `--generator` from that plan |

## Test & pass requirements

1. The author signs off the Seed 42 side-by-side with C3. This is the only stop rule (autopsy fixes, 2026-11-21). Seeds 1337 and 2026 wait for the final build.
2. A schema row or gate is added only when the author points at a visible fault it would catch. Held-out windows run once, at milestone end.
3. Look and feel is the author's call only.
4. Same Seed gives the same field twice (test).
5. Every technique cites its source and licence; reused code is open-licence and not GPL.
6. Held out: `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` finds nothing.
7. At `ready-to-test`, the AI sends the annotated form overview into the chat (`python -m relief.forms` from `Tools/`; `Resources/Docs/Visuals/m03-forms/overview.jpg`): each form numbered on C3 and Seed 42, red where Seed 42 is visibly wrong. The author asked for this on 2026-11-21 ("Additional checks like this will be super useful when the tickets to build the relief are ready for test").

## Build notes

- **2026-11-19, handoff `m03-procgen-relief-2` (author asleep; steps 1-3 and 5 done, step 4 waiting):**
  - Ring survey corrected from the pictures: one bending ridge, a flat plain to the west, a strike-valley floor to the east, and inflow from the N and E. See `Resources/Schemas/landforms/relief/c3-features.md`.
  - 12 direction rows added to the schema; `--schema` is back to `ready-to-test`.
  - New batch runner, 40 m preview, cache and `pytest -m fast`.
  - **Waiting on the author:** which base shape the generator rebuild uses, `Resources/Docs/Explainers/m03-base-options.md` (A, B or C; A recommended). The generator is unchanged.
- **2026-11-20, handoff `m03-procgen-relief-3`:**
  - The author chose **A**, plus edge inflow, and a fold plunge at the crest-fall rate.
  - Generator rebuilt to one bending, plunging ridge; edge inflow added to erosion; both cards are `ready-to-test`.
  - Process report with pictures: `Resources/Docs/Explainers/m03-relief3-process-report.md`. Rows passing after erosion: 26 / 24 / 26 of 45; direction rows 6 / 5 / 6 of 12.
  - Erosion is too weak to make the flat floor, and the east inflow misses the Patch. The questions for the author are at the end of the report.

### Part 4 (2026-11-20)

All C3 trace gaps but two were given rules (generator, erosion, schema sub-cards; report `Resources/Docs/Explainers/m03-relief4-process-report.md`). Open: apron gullies (11) and crest position/bend (18, the cause of the strike failure, needs the author's call on re-reading the bend dials). The pictures are not yet looked at.

### Part 5 (2026-11-20, Seed 42 only)

Row wobble and ledges replaced by snaking weak zones; crest moved to C3's place (strike now passes). The dip slope gets valleys in the right places and directions but as narrow grooves, not C3's hollows. The north river is broken by the crest move. Both need the author's call: `Resources/Docs/Explainers/m03-relief5-process-report.md`.

### Part 8 (2026-11-20, Seed 42 only)

East-face fix built on the generator card (lobes out; cliff-share drift; crest wander at its C3 size; crest-height drift into the cliff; deeper weak-zone notches; cliff bays). Teeth gone, face width change 34 % row to row (C3 42 %). Open for the author: strike fails by 1.2 deg, the west dip slope follows the crest drift, and the cliff-top wiggle is still short. Details: `Resources/Docs/Explainers/m03-relief6-review-map.md`, Build result section.

### Part 11 (2026-11-21, Seed 42 only)

Step 2's crest had C3's swing sizes but not its places (match 0.08). Swings now sit at C3's tips (`swing_tips` [fit]): match 0.75. Gate steps 1-2 pass. Waiting on the author's sign-off of step 2. Details: generator card, part 11.

### 2026-11-22: methods plan first

Grill with the author (Q1 to Q6): generator work pauses until `--methods-plan` is approved. From now on, two review pictures, both Seed 42: the C3 preset beside C3, and a moved layout (bearing 30 deg) judged as plausible. C3-copied values (`swing_tips`, upland, hill, spur positions) become Seed-drawn, with C3's values kept only in a C3 preset. Mirrored layout: `backlog-mirrored-cuesta-2026-11-22`. New rulings are in the block above.
