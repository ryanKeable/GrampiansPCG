---
id: "m03r-overnight-composition-2026-12-11"
status: "in-progress"
priority: "high"
assignee: null
epic: "m03r-generator-rebuild-2026-12-11"
dueDate: null
created: "2026-12-11T10:20:00.000Z"
modified: "2026-12-11T10:20:00.000Z"
completedAt: null
labels: ["m03r"]
judge: "author"
order: "a1"
---
# Overnight: one whole-Patch composition, evidence-based, by known methods

Started 2026-12-11 about 21:20 Melbourne time (10:20 UTC). The author is asleep until morning. This card is the whole brief. Run `date` first and keep to the times below.

## The author's words (2026-12-11)
- [q-2216d7: "Always evidence based using known existing methods would be most suitable to me."]
- [q-2216d7: "I'm going to bed and I'd like to see a final composition in the morning to judge on and we can work back from there."]
- [q-2216d7: "We know the objective, we know the rules of the method. If you are in doubt go back to those two pillars"]
- [q-2216d7: "We've gotten off task so this needs to be formulated into a new prompt for a new session with strong guidelines and the ability to manage itself."]
- Why the change: [q-aec039: "Are you meant to build the base off dice rolls too or evidence based randomisation?"], [q-fa9345: "Sounds like everything is being randomly generated on chance rather than randomized off geological rules"] and [q-f76bf1: "Are there procedural generation engines and methods that already solve these issues? We gathered research on a tonne?"]

## Other words today that set how to work
- Decisions for the author are short and say which option works: [q-c6e22f: "Where is my short actionable decisions ?"]; [q-65b7b5: "Ok if B was right all along why was I asked?"]. So: don't ask what the evidence settles.
- Judge the whole, not code steps: [q-3299ec: "It's so hard to tell without the rest of the process in place"]. So: one whole-Patch sheet in the morning.
- Momentum: [q-e5803a: "I want to keep moving rhe code forward"]. Process loops cost the author: [q-23ad99: "My god the circle jerk off bullshit I've had to deal with with this project."]. So: few reviews, no menus.
- The start is open: [q-06e7e9: "We also built good base form with the original 1-5 , what is the difference?"] and [q-aec039: "Are you meant to build the base off dice rolls too or evidence based randomisation?"]. So: choose the start (old forms 1-5, `pgen` layers 1-2, or a layered rock base) by the pillars, and show which of its values come from evidence.
- Not for this card: [q-843b1a: "What decides the directional flow of a valley and why does c5/3 have more saddles?"] (session d8e7b40a's answer, not checked: downhill along the beds' tilt, so valleys should come from erosion, not a drawn turn); [q-4b0276: "B and note the mistakes for review at close of session"] (the M03R card's close list); [q-80b87c: "Read C:\Users\minion\AppData\Local\Temp\claude\s\156255539155\scratchpad\rebuild-prompt.txt and follow it as your starting brief."] (the earlier start of session d8e7b40a).

## The two pillars (when in doubt, go back to these)
1. **The objective:** `.scratch/clean-harness/assets/02-objective.md`, with the rulings in the M03R card's "Settled" section (`m03r-generator-rebuild-2026-12-11.md`). Seeds 42, 101, 202, 303; judged beside C3 and C5 at 20 m.
2. **The rules of the method:**
   - Every value is set from evidence: a cited source in `Resources/Docs/Research/`, or a measure on C3, C5 or the neighbours along the ridge. The Seed picks only inside those measured ranges. Record each value's source in the code comment and the card log.
   - Every process is a known, published or tool method, named and cited. Nothing invented. Random draws go on the causes (rock layers, hardness, tilt, where the ground rose), not on finished shapes.
   - `CLAUDE.md` "Method" and "Generation", and `Tools/pgen/COMPOSITION.md` (named streams, items, locality), where they don't conflict with the two lines above. If they do conflict, follow the author's words above and log the conflict.

## The method: already recommended in our research, never run as written
`Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`, "Recommended pipeline" (the order Gaea, World Machine, Houdini and World Creator all use):
1. layered base with a hardness map (tilted hard and soft rock);
2. detail noise before erosion;
3. valley cutting: stream power, split-flow routing, rock hardness (K) from step 1;
4. gully pass;
5. slumping, with the rest angle set by hardness;
6. (optional) gully texture;
7. check against C3.

Tools in reach: Landlab 2.11 in `Tools/.venv` (MIT: `LithoLayers`, `StreamPowerEroder`, `SpaceLargeScaleEroder`, `PriorityFloodFlowRouter`, `LinearDiffuser`, `ChiFinder`). Noise and talus slumping are short NumPy code. An RTX 3060 GPU is present.

The start, chosen by the pillars (log the choice and why): the candidates are the old forms 1-5 in `Tools/relief/` (the author: "good base form"; run them, don't edit them), `Tools/pgen/` layers 1-2 (crest, cross-section, creek; dd39602), or a layered rock base built under the pipeline's step 1. Whichever you pick, list which of its values are measured and which are drawn by chance. Session d8e7b40a's call, which you may overturn with evidence: leave out the hand-drawn dip valleys (`dips.py`, today's three failed tries), because of [q-fa9345: "randomly generated on chance rather than randomized off geological rules"].

## Read before building (the newest source wins)
- Why earlier tries failed: `Resources/Docs/Retro/m03-lessons.md` (1, 16-23, 28 above all). Route A (Landlab): a smooth start, made-up K, a small grid, and maybe single-direction routing. Test 15 (`backlog-test15-solver-recheck-2026-12-11.md`): the solver didn't hold C3; no cliff from stream power alone.
- What C3 measures: `.scratch/clean-harness/assets/04-plan.md` and `04-dem/sig_numbers.json` (θ 0.17, χ-z R² 0.79: not uniform rock in a settled state, so hardness has to vary), `.scratch/apron-fit/out/fit2.json` (apron), `.scratch/dip-valleys/out/valleys.json` (dip valleys: width ~1080 m, depth ~36 m, 5 valleys, splay ~200 m/km).
- The geology: `m02-research-phase-2026-11-11--grampians-geology.md`, `m03-terrain-modelling-2026-11-11--sandstone-erodibility-k.md`, `--landscape-evolution-models.md`, `--network-first-terrain.md`, `clean-harness-2026-12-08--inverse-procedural-terrain.md`.
- The board: the M03R card's log (today's tries and their send-backs).

## Done (what the author sees in the morning)
- **One sheet:** `.scratch/overnight/out/final_plain.png` from `Tools/compare/sheet.py` (`--old data/yardstick/run1`): C3, C5 and the new composition on all four Seeds, at 20 m. The sheet also shows the old engine, which the M03R "Done" line compares against.
- **A morning note** at the top of this card, at most 10 lines: what ran, a `Try this:` line, what failed, each call made overnight, and the first decision for the author (the choice, the options, how to reply).
- **Always a composition:** if the erosion route fails, still render the best composition reached, labelled with what failed and why. A sheet the author can judge beats an unfinished perfect one.

## Self-management
- **Times (Melbourne):** building stops by 05:30. Sheet, review and morning note done by 07:00. Before any run over a minute, log on this card what it is and how long it will take.
- **No author until morning.** The author asked for a session with "the ability to manage itself". Where you would ask, decide by the two pillars instead. Write one log line each (the call, the evidence) and list them in the morning note. No go-ahead page: the morning sheet is what the author judges, and the author works back from there.
- **No loops:** two tries at one step with no visible change means change method per the research, or log it and move on. Check a cause before building on it.
- **Look before you claim:** read every sheet you render before writing about it.
- **Reviews (two at most):** one `reviewer` check of the C3 or source numbers you set values from, before you build on them, and one `claim-review` with the taste screen (`--taste Resources/Docs/taste.md`) on the final sheet. Return the results as is; put send-backs in the morning note.
- **Git:** commit by path on a new branch `overnight-composition` from `crest-line`, so the morning can see every step; the lint hook must pass; never `--no-verify`. No push.
- **Licences:** record each library and any copied code. MIT and similar are fine. GPL code may be read only. Nothing research-only ships.

## Don't touch
`Tools/relief/` (frozen), `Tools/compare/` (use only), Unreal and any `.uasset`/`.umap`, `CLAUDE.md`/`AGENTS.md`, the yardstick `data/yardstick/run1`, other sessions' uncommitted changes, and the M03R card's sections other than its Log (append only).

## Stop rules
A failure outside your change: stop that thread, log it, carry on elsewhere. A lint or test failure not fixed in 2 attempts: stop that step. Never soften a result to look done.

## Log
- 2026-12-11 10:20 UTC, card written by session d8e7b40a at the author's request [q-2216d7: "this needs to be formulated into a new prompt for a new session"].
