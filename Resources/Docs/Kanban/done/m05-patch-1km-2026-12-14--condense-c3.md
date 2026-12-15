---
id: "m05-patch-1km-2026-12-14--condense-c3"
status: "done"
priority: "high"
assignee: null
epic: "m05-patch-1km-2026-12-14"
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-15T00:00:00.000Z"
completedAt: "2026-12-15T00:00:00.000Z"
labels: ["m05", "wayfinder:grilling"]
judge: "author"
order: "b1a"
---
# M05 step 1 - Condensed C3: the four forms in 1 km, real look kept

**Closed 2026-12-15 as replaced:** the west-face ground replaced the condensed C3 as the reference (map fog item 10); M05 closed (the author: "A").

Blocked by: none

**Status: five parts confirmed; next, the go-ahead plan.** Step 1 of [M05 - 1 km Patch](m05-patch-1km-2026-12-14.md). Research: `Resources/Docs/Research/patch-1km-2026-12-14--condensing-c3.md`. Sketches: `Tools/c3patch/out/km1/`.

## The author's words (2026-12-14)
"after playing the walkable level, 4x4km is too massive to effectively iterate over for a Demo, I am happy to drop this down to a 1km x 1km patch that condenses the overall shape of c3 or the seeds into (riddhe, apron, valley, east mountains) but keeps the fidelity of what remains. query me further if my intent is ambigious. research and develop plan(s) of how best to acheive this"

## What was found
- The four forms span about 7 km of real ground (ridge crest to east-mountain top); about 3 km to the start of the east rise. No real 1 km square in the DEM clip holds all four at C3's size.
- Plans offered: seam carve, zone splice, a lower stretch of ridge. Rejected: plain crop (no real km holds all four), uniform squeeze (walls, smeared detail), miniature (92 m of relief, flat).

## Grill log
- Question numbers follow the chat; Q5 (made-detail five parts), Q7 and Q8 (M05 map placement and destination, logged on the map) were for other cards.
- 2026-12-14, Q1 what gives, offered A keep heights (steeper slopes), B keep steepness (lower ridge), C shrink evenly. The author: "Can we blend A and B?" Answered yes, read as: one blend dial, 0 = real steepness and a lower ridge, 1 = C3's real heights and a steeper face. Sketch: `Tools/c3patch/out/km1/blend_sketch.png` (ridge over floor 199 / 360 / 522 m at 0 / 0.5 / 1).
- 2026-12-14, Q1b where the extra drop goes: "A". Into the ridge's east face (the scarp) only; apron and valley keep real slopes. Weak point, accepted: above 0.5 the face is over 70 degrees, a cliff band. The sketch's straight edges come from fixed columns; a build follows the real scarp line.
- 2026-12-14, Q2 east mountains: the author asked to "sketch first". Sketch: `Tools/c3patch/out/km1/east_sketch.png` (ridge at blend 0.5; render checked; the small profile titles overlap). East 250 m above the floor / 95th-pct slope: A foot only 9 m / 6 deg; B range face at blend 0.5 344 m (edge ~700 m) / 72 deg; C whole range 664 m (edge ~1000 m) / 80 deg.
  - Correction: the 50-100 m rise estimated for A was wrong; the real foot here climbs 9 m in 250 m.
  - Sketch artefacts in B and C (method, not idea): a pit at the floor's east end (~330 m, below the real floor) and the floor at 14 deg against A's 7 deg. A build holds the floor's own heights. Fixed-column steepening gives straight edges, as on the ridge.
  - The author: "B". The range's west face, steepened by the blend dial, top cut off at the east edge. Weak point, accepted: a ~72 deg face across a ~300 m valley from the ridge's cliff band.
- 2026-12-14, Q3 what "keeps the fidelity" means, offered A real-scale forms on the 10 m DEM, B 1 m LiDAR, C made detail on top of 10 m. The author (verbatim): "Ultimately we need to generate our own patches based of our condensed c3. if the lidar data exists, that can help train our generator". Read as: new Patches are generated from the condensed C3 (which settles "c3 or the seeds" in the first ask); LiDAR, if it exists, can help train that generator. Checked: no 1 m DEM tile over C3 in the Vicmap footprints layer; the 2021-22 Grampians survey's extent and access are unknown (research note, Q5).
- 2026-12-14, Q4 (verbatim): "We will have to invent detail now. This will have to go into a new card prior to working on m05". Detail below 10 m moved to `m05-patch-1km-2026-12-14--made-detail`; this card works on the 10 m DEM.

- 2026-12-14, Q6 milestone (verbatim): "no this should be a new milestone as we are revisting generation. we haven't solved condensing seeds yet and that must come first prior to inventing detail"; placement "A": new M05, old M05-M12 became M06-M13. M04 continues (see the M05 card).
- 2026-12-14, Q9 which kilometre, offered A north (crest 910 m, 540 m over the floor), B middle (crest 560-680 m, 220-320 m over the floor), C south (480 m, 160 m). The author asked "Which section between A and B will provide the most dramatic cliffs?" Measured on real C3, 10 m DEM (`Tools/c3patch/out/km1/cliffs.py`), per 1 km band from the north: cells over 45 deg 3.7% (0-1 km), 3.0% (0.5-1.5), 0.6% (1-2), 0.3% (1.5-2.5), 0.0% (2-3); tallest steep face (a run over 35 deg along a row) 288, 288, 134, 96, 76 m. The north kilometre has the real cliffs; the middle has few. A 10 m grid understates true cliff steepness.
  - The author: "A". The condensed C3 uses C3's north kilometre (DEM rows 3600-3700).
- 2026-12-14, Q10 widths (each a dial; this sets the default): offered A even 250 m each, B real proportions (ridge 300, apron 230, floor 120, east 350 m), C ridge-weighted (400/250/200/150). The author: "B". Weak point, said before the pick and accepted: a 120 m floor may be too narrow to read as a valley; the floor-width dial can widen it.

- 2026-12-14, Q11 five parts: the author (verbatim): "go - this is still the card?" Answered: yes, this card (the backlog card `backlog-patch-1km-2026-12-14`, renamed as M05 step 1).
- 2026-12-14, Q12 where step 1 is built, offered A a fresh session started from this card, B the planning session. The author: "A".

## Five parts (confirmed by the author 2026-12-14: "go")
- **Goal:** a 1 km condensed C3 at 10 m cells from C3's north kilometre: ridge, apron, valley and east face west to east, with the widths and blend-dial decisions above.
- **Done:** the author signs that it reads as C3's four forms, beside real C3 and walked in Unreal.
- **Don't touch:** the 4 km generator and Seeds (`Tools/c3patch/c3patch.py`, `out/r2/`), M04's window, detail below 10 m (step 3).
- **Proof:** hillshade and profile beside real C3; a walk in a plain mesh level like `L_WalkC3`.
- **Where seen:** C3 itself (`Tools/c3patch/out/km1/c3_profile.png`) and the sketches `blend_sketch.png`, `east_sketch.png`.

## Plan detail (go-ahead page: `.claude/go-ahead/2026-12-14-m05-condense-c3.md`)
- **Forms and grading (method-objective.md):** four forms, west to east: ridge with its scarp (the cliffs), apron, valley floor, east face. Each is graded on its own beside the same form in real C3's north kilometre (hillshade crop, an east-west profile, height over the floor, 95th-percentile slope), as a loose benchmark; then the whole 1 km beside real C3 and walked.
- **Reading (DEM rows 3600-3700, cols 2800-4000, smoothed per row, median of 100 rows):** crest 1.34 km east of C3's west edge (847 m; 910 m max); floor 2.94-3.63 km (368 m); range top 9.3 km (1032 m). Matches the research note (Q1) except the scarp. The widths 300/230/120/350 m are ridge 0-1.7 km, apron 1.7-3.0, floor 3.0-3.7, east 3.7-5.7 km, each scaled by 0.175.
- **Reading checked by a fresh reviewer (2026-12-14, own script on the DEM):** crest, apron, floor and range top confirmed; the crest wanders 0.99-2.00 km across the 100 rows. **Correction:** the scarp is at 693 m at 1.7 km and reaches 560 m at about 1.9 km (research note Q1 says 1.7 km). The 3.7-5.7 km ground is a knoll (about 497 m at 4.5 km) and a saddle (about 455 m at 4.8 km), not the range face; the range's climb starts at about 5.7 km (519 m) and reaches about 1000 m by 8 km. C3's west edge is at 370 m, so the ridge strip carries a 480 m west flank as well as the crest. Over 45 degrees: 3.73% / 0.64% / 0.02% for rows 3600-3700 / 3700-3800 / 3800-3900, confirmed.
- **Method:** the usual way to shrink terrain and keep its features is to splice real pieces and level the joins in the gradient domain (quilting, Efros and Freeman 2001; Poisson levelling), as `c3patch.py` already does north-south. Here it runs east-west: one real strip per form, each row's strip anchored on that row's own feature line (crest, scarp foot, floor, foot of the range face), not fixed columns, so the joins follow the real scarp instead of straight lines (the sketches' fault). Joins take a least-mismatch cut inside a short overlap. The blend dial adds the missing crest-to-floor drop into the scarp's gradients only; the east strip is cut from the range's real west face (from about 5.7 km, as in `east_sketch.png` B), so the knoll and saddle are left out; the same dial lifts the east face toward the floor + dial x (range top - floor). The floor keeps its own heights (fixes the sketch's pit and 14 deg floor). Seam carving rejected: sketch 3 made the valley a trench with jagged seams.
- **Dials (defaults):** blend 0.5, set by eye; ridge 300, apron 230, floor 120, east 350 m.
- **Output:** `Tools/c3patch/condense.py` (new; the sketches in `out/km1/` are throwaway and `c3patch.py` is not touched). Writes `out/km1/c3/` in `export.py`'s format (height.png, height.json, hillshade.png), and `out/km1/compare.png`: real C3 north kilometre (to 6 km east) above the condensed 1 km, per-form crops and profiles side by side.
- **Walk:** the 100 x 100 heights as a grid mesh file, imported with StaticMeshTools.import_file into a copy of `L_WalkC3`'s setup (`/Game/PatchCompare/Measure/Walk/L_WalkKm1`, GM_PatchWalk, PlayerStart on the crest), as `L_WalkC3` was made. The unreal MCP failed to connect at session start; the walk waits for the editor.
- **Hypothesis:** splicing real strips on per-row feature lines, with the drop put into the scarp, gives a 1 km that reads as C3's four forms. Shown wrong if the author sees straight seams, a valley that doesn't read at 120 m, or forms that don't look like C3's beside it.
- **Tries:** 2 per idea, 3 for the goal. Each try brings a new outside check: try 1 the compare picture; try 2 the reviewer's screen and the author's look; try 3 the walk. At 3 with no pass: stop, offer the fixed-column splice from the sketches (already seen) as the simpler route.
- **level:** Engineer: works on branch `m05-condense-c3` from this branch's HEAD; commits by path, only this card's files.
- **Reviews:** (1) the reading above checked on the DEM by a fresh reviewer before the page is shown (project rule); (2) `claim-review` on the compare picture before the author sees it, because the author's look is the gate and a fresh eye catches seams the builder stops seeing; (3) the author signs after the walk.
- **Builders:** one, the main session; owns `Tools/c3patch/condense.py`, `Tools/c3patch/out/km1/c3/`, `Tools/c3patch/out/km1/compare.png`, the walk mesh and `L_WalkKm1`. Ponytail: on, switch off?
- **Project:** Seeds 42/101/202/303: not shown, this card is C3 only (Seeds are step 2). Criteria to map-JSON checks: M05 has no map JSON; each criterion is "no check", judged by the author. `ticket.py goahead`: not in the repo; the page is saved in `.claude/go-ahead/`. `judge: author` is already on the card.

## Log
- 2026-12-14: the author approved the go-ahead page ("yes") after asking for it shorter ("this go ahead is way too detailed, simplify"). Branch `m05-condense-c3` from `m04-patch-compare` HEAD 0661671.
- 2026-12-14: built `Tools/c3patch/condense.py` (ruff and mypy clean). Builder's own runs before review: per-row integration made east-west streaks, so the gradients are now levelled with the Poisson solve; Poisson dug pits in the floor, so the added drop and rise are now height ramps outside the floor.
- 2026-12-14, try 1 (reviewer): send-back. (1) joins still near-straight; (2) floor 95th-pct slope 19 deg against 10 real; (3) the face line sat on the knoll/saddle with a stub at 5.2 km; (4) ridge 71 and east 59 deg against 48 and 36 real; (5) legend colours, title, no per-form crops.
- 2026-12-14, try 2 fixes: each join follows its real line's wander at half scale (spread across rows 4.5 / 2.1 / 5.4 cells); the floor strip starts at each row's lowest ground (it had started on the last of the apron's slope: spliced east-west slope 1.7 m per 10 m on the floor); the face line is the steepest 350 m of the range between 5.6 and 7.2 km, smoothed; the picture has colours, joins dotted and per-form crops. Now: floor 13 deg against 4 real (95th pct, the joins included), ridge 72 / 47, east 63 / 39. The steeper ridge and east face are the blend dial at 0.5 (Q1b, Q2 accepted a ~72 deg face).
- Walk mesh written (`SM_C3Km1Walk.obj`, session scratchpad, same OBJ recipe as `SM_C3Walk`); not imported: the unreal MCP refuses connection (editor not running).
- 2026-12-14, try 2 (reviewer): send-back. (1) floor 13 deg against 4 real, a green wedge in the floor crop's south-west; (2) horizontal steps in the east crop (~0.45 km north) and floor crop (~0.4 km), apron-to-floor join near-straight from 0 to 0.6 km; (3) apron mostly low ground, no mid-slope band; ridge crest 721 against 913 m (blend); (4) east 63 deg against 39, its low end at floor level; (5-6) crops wider than the widths and real crops not like for like. Author might rule the other way: floor reads flat in the profile; the steps are real gullies; crest and east slope are the blend 0.5 trade-offs. Idea (per-row anchored splice) at its 2-try limit; stopped for the author.
- 2026-12-14: the author asked "Can I see a full side by side relief comparison": `Tools/c3patch/out/km1/side_by_side.png` (real C3 4 x 4 km with the north km marked, the condensed 1 km at the same size, and both at true scale).
- 2026-12-14: the author: "load the 1x1 patch as a walk in unreal". Editor started (pid 8992). Over MCP: `SM_C3Km1Walk` imported from the OBJ (bounds +-495 m, 0-376 m; collision complex as simple, as `SM_C3Walk`); `L_WalkC3` duplicated to `/Game/PatchCompare/Measure/Walk/L_WalkKm1`, its terrain actor's mesh swapped; PlayerStart on the crest (row 500 m, 100 m from the west edge, 1.6 m above ground) facing east. Traces: crest 375.4 m above the Patch's low point, matching height.png; x is north, y is east (ridge west, no mirror). PIE: GM_PatchWalk, `BP_PatchWalker_C_0` standing at 37 628 cm (ground + capsule); picture `Tools/c3patch/out/unreal/km1_walk_pie.jpg`. PIE stopped. No research note covers a plain static-mesh walk; the closest read was `m04-compare-in-editor-2026-12-14--meshterrain-build-play-memory.md`. Not yet walked by the author.
- 2026-12-14: the author: "are there any 1x1 km patches in the whole DEM that have cliffs, gullies and a valley floor". Scan: `Resources/Docs/Research/patch-1km-2026-12-14--real-km-forms-scan.md` (17 windows, 7 places; none with the east range).
- 2026-12-15: low–high of the scan's 7 windows (m): 1 218–478 (260), 2 344–714 (370), 3 254–583 (329), 4 312–594 (282), 5 207–545 (338), 6 542–734 (192), 7 280–574 (294). Condensed C3 344–721 (377); real C3 north km crest-to-floor about 540. The author notes play may not need C3's full height or slopes; option offered: walk real window 4 as it is.
- 2026-12-15: author chose A: walk the real window 4 (DEM rows 3950-4050, cols 2900-3000, 312-594 m) as it is. Built `/Game/PatchCompare/Measure/Walk/SM_RealKm4Walk` (100 x 100 grid OBJ, heights from the window low, collision complex as simple) and `L_WalkRealKm4` (copy of L_WalkKm1, mesh swapped, PlayerStart on the west ridge at (-500, -39500, 24420), facing east). Trace at the start hit 242.5 m vs DEM 245.4 m. PIE: walker stood at z 24351 (no fall). Not checked: the author's walk.
- 2026-12-15: author: window 4 'not quite right yet'; wants gullies, crevices and ridges to explore, cliffs optional. New card: backlog-km-ridges-gullies-2026-12-15.md.
- 2026-12-15: the author ran a 1 km walk test beside this card ([km ridges and gullies](backlog-km-ridges-gullies-2026-12-15.md), closed): usable ground is the range's west face (spurs onto a floor) plus a gully-depth dial; next step per the author: generate seeded versions again. This card's condensed C3 was not taken further; status left for the author.
