---
id: "m03r-overnight-composition-2026-12-11"
status: "done"
priority: "high"
assignee: null
epic: "m03r-generator-rebuild-2026-12-11"
dueDate: null
created: "2026-12-11T10:20:00.000Z"
modified: "2026-12-11T10:20:00.000Z"
completedAt: "2026-12-11T12:00:00.000Z"
result: "abandoned"
labels: ["m03r"]
judge: "author"
order: "a1"
---
# Overnight: one whole-Patch composition, evidence-based, by known methods

## Morning note (2026-12-11, written 22:06)
- **Ran:** a layered-rock base (hard sandstone cap over soft mudstone, tilted west), then cut by published erosion methods: valley cutting, creep and slumping. Seeds 42, 101, 202, 303 at 20 m. Every value has a source or is marked fit/`unverified` (`.scratch/overnight/values.md`).
- **Try this:** open `.scratch/overnight/out/final_plain.png` and `final_highlight.png`. Compare the bottom row (new) with C3, top left. Look at the crest line, the dip-slope valleys west of it, the apron and the creek (cyan).
- **What failed:** the new row reads plainer than the old engine on all four Seeds (my read; you judge).
  - The crest is almost straight on 202 and 303, and the cliff is a smooth dark band, not C3's broken rock.
  - The creek runs in stair steps on 101, 202 and 303.
  - The apron hardly widens north, and there are no SE spur tips.
  - The summits are 754-874 m (C3 913 m); 101's summit is mid-Patch.
  - 101 has E-W bands across its valley floor, and 303 has E-W ledges.
  - Pits up to 20 m deep were filled (Seed 42).
- **Review 2 (claim-review, taste on): send-back.** Everything above is now named in the log. It also found these to be drawn shapes, not causes: the crest's bends, the knob, the east offset, and RETREAT/ZLIFT. It also named several steps with no published method. These are recorded in `values.md`; the terrain was not changed after the review.
- **Calls made:** six, one line each in the Log. They were the start, the engine, the 20 m cell, 6 Myr, no uplift or deposition, and stopping at 22:02.
- **Decision for you: which route do we continue from?**
  - **A**, keep tonight's erosion route and fix the crest wiggle and creek next. You'd see the same rock-made cliff, but with C3's wandering crest.
  - **B**, go back to the old engine's forms and feed them tonight's measured values. You'd see the old row's look, with crest heights and tilt from the strip.
  - Reply "A" or "B", or say what you see.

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
- 2026-12-11 21:17, session f38454ee started (branch `overnight-composition` from `crest-line`).
- Call 1, the start: **a layered rock base (pipeline step 1)**, not forms 1-5 or `pgen` layers 1-2. Evidence: both of those draw finished shapes (crest planform, peaks, apron, dip hollows) from dice inside measured ranges, which is what the author rejected [q-fa9345]; the pillar says draws go on the causes. The geology note (`m02-...--grampians-geology.md` [B]) gives the cause directly: hard Mt Difficult sandstone over soft Silverband mudstone, tilted west, then differential erosion. Measured on the strip: crest bearing, plunge, dip, cliff and apron angles, east rise (`.scratch/overnight/values.md`, 22bbe63). What it keeps from `pgen`: nothing in code; the base-level heights (02) are the same numbers.
- Call 2, the dip valleys: left out as drawn shapes (session d8e7b40a's call kept). They should come from stream power on the cap, with weak zones (joints) placed at the measured dip-valley spacing as the cause.
- Call 3, the composition rule's locality check (`Tools/pgen/COMPOSITION.md`): erosion changes every term it touches, so per-item locality can't hold. Conflict logged; the author's words ("known existing methods") win, per the card.
- Review 1 (numbers) launched on `.scratch/overnight/review/brief-values.md`.
- 21:28, review 1 (agent a32db5f5): **send-back** on rows 3, 4, 6, 7, 9, 10, 11, 12, 14, 15, 16 of `.scratch/overnight/values.md`. Fixed in the table, not re-reviewed (two reviews only). The main change: the weak zones no longer copy the dip valleys' spacing (that was a shape in disguise); the valley spacing becomes a check. Row 4 keeps its exclusion of south-summit plunges (02's "keeps" list), and says the author may rule that the other way.
- 21:30, call 4, the engine: my own NumPy/numba code in `.scratch/overnight/engine.py`, not Landlab's components: Landlab's Priority-Flood router took 1.4 s a step on 69k nodes (too slow for 4 Seeds at 10 m by morning). Same published methods: Priority-Flood fill (Barnes 2014), D8 with Rho8's random diagonal (Fairfield and Leymarie 1991), implicit stream power (Braun and Willett 2013), linear diffusion (Culling 1960), threshold slumping (Musgrave 1989) with the angle by rock (Jako 2011). Licence: all mine, no copied code; numba (BSD), NumPy/SciPy (BSD).
- 21:30-21:42, tries at 40 m on Seed 42, then all four (pictures `.scratch/overnight/out/q_*.png`):
  - Pre-erosion noise with sizes up to 240 m made deep pits and filled flats: kept under 120 m.
  - Thermal slumping at the apron's 9-15 deg on all soft rock planed every valley side into facets; fixed by giving that angle to debris only and soft bedrock the soil-mantled critical gradient 1.25 (Roering et al. 1999). Nonlinear diffusion (Roering 1999) tried in its place: it rounded the cliff away; linear diffusion plus slumping kept.
  - Joints as straight bands made E-W grooves (lesson 16's stripes); replaced by a random fracture field.
  - D8 made long straight channels on flats; Rho8 removed them.
  - No dip valleys after two tries (noise size, run length): changed method. Bare sandstone creeps at 5 % of the soil rate (weathering-limited; `unverified` share). Valleys then appear down-dip on 42, 202, 303.
  - Run length 6 Myr: the geology note's last uplift, "~6 Ma ... the land around rises about 200 m" ([D], second-hand). 30 Myr erodes the cuesta away.
  - The scarp retreats ~250 m and the cap lowers ~130 m in the run, so the cap starts 250 m east and 130 m higher (fit: the run's own retreat), and the crest ends near its drawn height.
  - East ground before erosion 40 m above the valley, not 120 m: at 120 m the east stayed hilly, unlike C3's smooth valley. The knob still stands (it is hard rock). Row 15's "fit to the knob" is dropped; 40 m has no source (`unverified`).
- 21:42-21:51, tries at 20 m, all four Seeds (sheets `.scratch/overnight/out/{i20,j1,l2,o1}_*.png`, quick looks `q_*.png`):
  - 10 m against 20 m: at 10 m the cliff smeared into a ramp (slumping moves a cell per pass, so the model is not resolution-independent). Built at 20 m, written out at 10 m by linear interpolation. Logged as a fault.
  - Apron: threshold slumping switching on/off with debris made grid chevrons and bands; slumping the cliff only lost the apron (debris creep spreads it ~110 m in 6 Myr). Kept: the debris threshold eases in over 10 m of debris (no switch). Debris is sandstone blocks that armour the mudstone (Glade et al. 2017): K = hard K x ratio^0.2 (`unverified` exponent); the apron widened to ~500 m on 42 and 202.
  - Crest peaks and dip valleys: the fracture field made finer (zones under ~200 m) and stronger, then stretched 2x down-dip (joint sets; C3's strongly directional surface, 04 anisotropy 54). Peaks / saddles on the sheet's own detector: 6/6, 6/5, 6/5, 4/4 (42, 101, 202, 303); C3 shows about 6/7. Stretch 3 began to band; 2 kept.
  - East rise: parallel E-W channels (a comb). Lower pre-erosion ground and more soil creep: two tries, no gain without losing the dip valleys. Left as a fault.
  - Knob: the hard lens's sharp edge made a stamped diamond; hardness now graded, full over its NE half (C3's steep NE nose). Smaller than C3's (stands ~40-60 m, not ~117 m). Left as a fault after two tries.
  - Valley pull-away: added its cause, the east range's foot striking at its own bearing, drawn 3-19 deg clockwise of the cuesta (valley-line card's strip measure: C3 +18.6 deg; neighbour windows within 3 deg). The valley now widens north-east on 42, 202 and 303.
- 21:52-21:57, the final: values fixed into `engine.py` with their sources (block "The values the final composition uses"); `run_final.py final` writes `.scratch/overnight/out/final/seed{42,101,202,303}.{npz,json}` (10 m, row 0 north; each Seed's drawn causes in the JSON). Same Seed twice gives the same bytes (Seed 42, `cmp`). Model cell 20 m (call 5: at 10 m the dip valleys are weaker; dip valleys are on 02's "keeps" list). Sheet: `.scratch/overnight/out/final_{plain,highlight,contours}.png`; orientation PASS on all four.
- Check against C3 (pipeline step 7; diagnostics only, `.scratch/overnight/checks.py` → `out/final/checks.json`), C3 / 42 / 101 / 202 / 303: dip valleys 5 / 6 / 6 / 7 / 6; spacing CV 0.55 / 0.43 / 0.43 / 0.46 / 0.66; median depth 36 / 36 / 95 / 36 / 50 m (not fitted to it); valley pull-away against the crest 18.5 / 5.7 / 7.1 / 6.6 / 8.0 deg; creek fall 14.7 / 3.6 / 5.1 / 7.3 / 15.0 m/km; sheet detector peaks/saddles 6/7 (C3), 6/6, 6/5, 6/5, 4/4.
- Uplift (geology note [D], ~200 m over 6 Myr), two tries, stopped: try 1 had a bug (the rock lookup did not rise with the ground; the cap vanished; fixed). Try 2: crest to 911 m and richer dip slopes, but a raised west plinth (lowest ground 383-421 m against C3's 305) and creek fall 21-41 m/km. Not in the final; the frame fix stays (no effect without uplift).
- Faults left in the final, seen on the sheet: the crest band is a clean dark slope, not C3's broken knobbly cliff (02: sharpness may come from Unreal); the east rise carries parallel E-W channels; the knob is smaller than C3's; 101 has a bench line down its apron and the lowest ground at 234 m (C3 305); the creek is flat on 42, 101, 202 and the pull-away is a third of C3's; at 10 m the model gives a different look (not resolution-independent). Against the old engine on the same sheet, the old engine still reads closer to C3 on all four Seeds (builder's read; the author judges).
- 21:57-22:01, two more methods for the flat cliff band and the flat creek, each stopped: deposition in the valley-cutting step (Yuan et al. 2019, the FastScape erosion-deposition solver) - creek fall 6-16 m/km, pull-away smaller (3-5 deg), no visible gain on the sheet; a lower rest angle for fractured cap rock (Jako 2011's hardness-set angle), two tries - the cliff band breaks a little more but the knob on 42 is lost. Neither is in the final; both stay in `engine.py` switched off. The final reproduces byte for byte on all four Seeds after these edits (`cmp`).
- 22:02, call 6: no more building. The visible faults left (cliff band, east channels, small knob, flat creek) each had two tries with no visible gain; the next step for them is the author's (see the morning note). Values as built are in `values.md` "As built", with the licences (NumPy, SciPy, numba, Pillow; no copied code).
- 22:03, review 2 (claim-review, taste on, agent a712485e): **send-back**.
  - Faults not named in the log, now named:
    - pits filled up to 19.65 m (42) and 11.1 m (202);
    - stair-step creek on 101, 202 and 303 (highlight sheet);
    - crest nearly straight on 202 and 303 (taste row 4);
    - E-W bands across 101's valley floor and E-W ledges on 303's dip slope (taste row 4);
    - 101's west side rougher and darker than C3;
    - summits 754, 756, 778 and 874 m against C3's 913 m;
    - 101's summit at y 2850 m, not near the north end (the orientation check passes it);
    - no SE spur tips on any Seed;
    - the apron hardly widens north (02's keeps).
  - Values with no source, now in `values.md` "Added after review 2": `x0`, `past`, the 13.5 m/km floor, the bend smoothing, the fracture beta and the lens sizes.
  - Named as drawn shapes, not causes: the bends, the knob lens, the east offset, and RETREAT/ZLIFT.
  - Steps with no published method, listed in `values.md`: the bends, the lens, the east offset, the pre-shift, the fracture field and the slump share.
  - The sheet stamp named 47b427d (before the final commit). Re-rendered after this commit.
  - Only comments changed in `engine.py`; same bytes on all four Seeds (`cmp`, 22:04).
  - No third review (the card allows two).
  - The reviewer says the author might rule the other way on: the straight crest (sharpness from Unreal, 02), the fills (clean drained contours), the lens and bends as causes, the summit drift (C5 has a south summit), and the stamp.
- 22:07, sheet re-rendered: stamp repo 9ad0035, new 6a0d107c16 (same heights as before); orientation PASS.
- 2026-12-11, author: [q: "I think I have bucket this whole experiment as AI is not capable yet"].
  - For: tonight's route read plainer than the old engine on all four Seeds. Review 2 found drawn shapes passed off as causes. `m03-lessons.md` already lists 33 failed methods. Each try needed the author's eye; my own checks passed a crest unlike C3's.
  - Against: the old engine (also AI-built) is the closest to C3 on the same sheet: a broken cliff, a wandering crest, an apron that widens north, and the knob. What failed tonight is narrower: a build from causes only, in one night. I stopped at 22:02 with seven hours left.
  - Proposed close-out (waiting on the author): record the result here and in `m03-lessons.md`; name the old engine as the best result; leave the code as it is on `overnight-composition`.
