# Handoff: plan a method for every C3 form before building

Author's last messages, verbatim (2026-11-22): "Once the grilling is done and approved I want to continue in a new session / All approved so far", then, on the plan brief: "Yes"

## Standing author rulings (copied unchanged from `--procgen-relief`)

- Seed 42 only: "only need one seed for now - multiple seeds is for the final build" (2026-11-19).
- Approximate: "We cannot be so precise ... The window exists as a rough guide as to what kind of terrain we need to achieve." (2026-11-18); "this is starting to sound like we are heading into precision rather than approximtion and emulation" (2026-11-19).
- Base-step gate: "the first 4 passes needed to be verified first as that leads to the rest of the shape of everything else" (2026-11-20).
- Build what I describe: "c3's crest line in the zoomed picture looks like a low freq sine wave along a bearing with each peak of the wave hitting diff amplitudes and layered wioth additional contanst bump noise" (2026-11-20), then "I've asked you to iterate on the sine wave algorithm until it fits the current c3 swing with a tolerance of 10%" (2026-11-20, quoted from the autopsy).
- Sources: "Yes for this project and all others treat sources as a guide and idea. We do not have to be constrained by them" (2026-11-21).
- Test: "looks like C3 to the author; geology is a source of ideas, not a test" (autopsy proposal, approved 2026-11-21).
- Plan before building: "The phrase measure twice build once holds value here. No point wasting build time on methods that may fail." (2026-11-22)
- Outcome: "The ultimate outcome is to have the ability to tweak dials in the editor or set different seeds to generate terrain landscapes that fit the profile without being put copies of C3 - for instance, the ridge line could be in the east and bearing on a different angle in another seed but the flow on steps would still generate appropriate terrain" (2026-11-22)
- Mirrored layout: "1 B - it would hold the assumption that the tectonic folding came from forces in the opposite direction. A plausible hypothesis to generate from. If A gets us there sooner that's fine but b needs to be added to the backlog" (2026-11-22)

## The card

`Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan.md` (`in-progress`). Its "Decisions" table holds the six grill answers (Q1 to Q6); its "Do" and tests are the work. The grill is closed: don't reopen decided questions.

## Where things stand

- The 12 forms, each in words with its current model and verdict: `Resources/Schemas/landforms/relief/c3-features.md`, section "Forms". Map of all 12 on C3: `Resources/Docs/Visuals/m03-forms/schema_map.jpg` (`python -m relief.forms` from `Tools/`).
- Wrong on Seed 42 (author agreed 2026-11-21): 1 crest kink, 3 cliff gap and weak north cliff, 4 no tors, 9 narrow grooves, 10 no spur, 11 no east upland. Close: 2 face width, 5 apron. Erosion's, not judged: 6 floor, 7 trunk, 8 gullies (no method at all). 12 is outside the Patch.
- Generator: steps 1-2 signed off; step 3 in progress (12 of 14 rules) and now paused. C3 copies to turn into Seed draws plus a C3 preset: `swing_tips` (`Tools/relief/generator.py:95`), `upland_edge`, `hill_place`, spur position. `crest_x_m` and `crest_bearing_deg` are already dials.
- Earlier research to start from: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` (recommended pipeline: layered base, noise, valley cutting, gully pass, hardness-aware slumping) and `Resources/Docs/Explainers/m03-terrain-approaches.md`.
- Schema rows are diagnostics only; the schema and landform checker cards were verified on 2026-11-22.

## Do

1. Work the card's "Do" list: common route per form, then research gaps, then sketches for forms 1, 3, 4, 8, 9, 10, 11, then the plan doc.
2. Announce runs over about a minute. Two sketch rounds with no visible change on a form: stop, say "stalled", propose another method.
3. Show the author the plan doc (with pictures sent into the chat) and wait for approval. No change to `Tools/relief/generator.py` or `erosion.py` before that.
