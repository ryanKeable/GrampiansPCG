Approved: author, 2026-12-12, "Yes" (to the page as sent to the phone). level: Engineer. Ponytail: on.

# M03N try 3: one change of method per form

**Your words:** "A" (resume: commit try 2, review it, then the tries rule; card gap 5: "two tries, then one change of method taken from the research, then stop").

**Where we are:** try 2 sent back on all 8 forms and the plan (`Tools/m03n/review/verdicts.md`). Single Seeds passed: cliffs on 101, floor on 101 and 202.

**Method (usual way, then the change):** tools and papers make cliffs from hard rock over soft and valleys from water. They don't draw the shape. Our try 1 and try 2 drew profiles and noise, and the reviewers keep calling them "smooth", "even" or "generic". Try 3 swaps each drawn form for the method the research names:

| Form | Now (drawn) | Try 3 (from the research) |
|---|---|---|
| Cuesta, cliffs, scarp | crest curve plus a drawn cross-section | tilted hard cap over soft rock, worn by water, and rock that slumps to a resting angle set by hardness. The cliff and scarp come out of the layers (Houdini strata ramp, World Machine hardness mask, Jakó and Tóth 2011). Each form keeps its own dials: cliffs = cap, scarp = soft rock and resting angle, cuesta = crest line |
| Dip valleys | evenly spaced stream-power furrows | branching tree grown up from the dip-slope foot to the crest, then carved (Kelley 1988, Génevaux 2013) |
| Creek and floor | path painted onto a fill | river first: an edge-to-edge creek on the sine-generated curve (Langbein and Leopold 1966), then a floor rising with distance from it (Génevaux 2013) |
| Eastern hills | round fractal lumps | ridged noise grained NNE, then cut by water (Musgrave, `unverified`) |
| Western lowland | no method in the research | **stops here** under gap 5. Its best try is carried, labelled with its faults |

Plan faults are fixed too:
- each form gets its own build function;
- the independence test checks heights, not only random draws;
- method statuses match the research check;
- dial ranges cover the measures they cite;
- the card Log is brought up to date.

**Hypothesis:** the forms fail because they are drawn, not made by their process. **Wrong if** try 3 is sent back on the same faults ("smooth", "even", "unbranched", "straight").

**Weak point:** making the ridge from layers works the cuesta, cliffs and scarp together. That edges toward the "whole Patch in one go" failure. It stays inside the ridge, with each form's dials separate, and the height test shows whether that holds.

**Tries:** one per form (gap 5), then stop. Every form, passed or not, goes into the relief set with its send-backs.

**Who judges:** fresh reviewers (sonnet) screen each form. You grade the whole. Try this: open `Tools/m03n/out/forms_gen/r3/relief_set.png` and check whether each Seed reads as C3 or C5.

**level:** Engineer (branch `m03n-terrain-by-forms`, commits by path, no push).

**Out of scope:** Unreal, the C3 and C5 measures, `_archive/`, the other sessions' uncommitted files.

**Time:** about 3 to 4 hours (`unverified`). Try 1 plus its review took about 50 minutes, and this is a rewrite of 5 methods.

**Reviews:** 8 form reviews plus 1 plan review on the try-3 commit, because gap 4 and the card's adversarial rule require them.

**Code build:** one builder (this session). It owns `Tools/m03n/gen.py`, `test_forms.py`, `measures.py`, `pictures.py` and the forms-and-methods doc. Ponytail: on, switch off?

**Project lines:**
- Seeds 42, 101, 202, 303.
- Criteria are the `Tools/m03n/review/criteria_<form>.md` files, each checked against `measures.json`.
- `judge: author` is already on the card.
- The DEM is not re-read.
- `ticket.py` does not exist, so there is no page hash.
