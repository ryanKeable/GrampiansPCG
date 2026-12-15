---
id: "backlog-km-ridges-gullies-2026-12-15"
status: "done"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-12-15T00:00:00.000Z"
modified: "2026-12-15T00:00:00.000Z"
completedAt: "2026-12-15T00:00:00.000Z"
labels: ["m05", "test"]
judge: "author"
order: "b1b"
---
# 1 km to explore: ridges, gullies, crevices


## Author's words
"I want gullies, crevices, ridges to explore in. if this doesn't provide dramatic cliffs thats ok, we can still find and choose places to expose rock" (2026-12-15, after walking the plan for real window 4 in `L_WalkRealKm4`: "not quite right yet. maybe we are focusing on the wrong elements").

Reference picture: a hypsometric map (blue low, green, yellow-brown high) of many finger spurs and gullies running from high ground (bottom right) down to low ground (top left). Source: the author's zoom of the full DEM map (Vicmap 10 m, terrain colours) at about km east 10, km north 17. By eye it matches the west flank at km east ~8-12, km north ~14-19 (render: out/km1/near_10_17.png, checked); a height-match search did not lock on (best 0.65). Width about 3-4 km.

## Five parts (proposed; the author steered by picks rather than confirming them)
- **Goal:** a 1 km walk with many ridges, gullies and crevices to explore; cliffs optional, rock exposed later where chosen.
- **Done:** the author walks it in Unreal and says there is enough to explore.
- **Don't touch:** the condensed C3 (`condense.py`, `L_WalkKm1`), `L_WalkRealKm4`, the 4 km generator.
- **Proof:** 1 km windows cut from that area (finger spurs and the gullies between them), shown side by side in the picture's colours; the author picks one, it is walked.
- **Where you saw it:** the author's picture, DEM km east ~8-12, km north ~14-19.

## Results (closed by the author 2026-12-15: "this was a test ... we have now found something we think is usable and know that we need to modify it. The next step is to generate seeded versions again.")
Applied in the next phase (seeded versions); nothing here changes the generator yet.

- **Usable ground:** the central range's west face, where spurs and gullies run down onto the valley floor (the author's second picture, km east 26-32, km north 16-24). Face pick 1 (DEM r2875 c2745, 260-425 m, slope off the floor ~13 deg) is the walked example: `L_WalkFace1`.
- **Too steep:** rugged mountain kilometres (`L_WalkExplore2`, `L_WalkExplore3`, 333-1167 m): "feel like i am scaling the side of a mountain".
- **Too shallow:** foothill kilometres onto a floor (`L_WalkValley2`, `L_WalkValley4`): gullies read as gentle folds at 10 m cells (the author agreed).
- **Modify with a gully-depth dial:** folds (ground minus its ~80 m smoothing) x2.5 where the smooth slope is over 8 deg, none on the floor, then pit fill (`out/km1/gully_dial.py`, `L_WalkFace1Dial`): "this is better". Fault to fix when applied: a flat-bottomed gully gets two channels with a ridge between (the dial digs hardest at each wall's foot). Fix proposed, not built: raise only the spurs with the dial and cut gullies along the drainage lines (one V-bottom, deeper with more ground draining in).
- **Cliffs:** optional; exposed rock gets placed by choice later.
- **Not taken further:** the condensed C3 (`L_WalkKm1`) and real window 4 (`L_WalkRealKm4`).
- **Unverified:** every threshold in the scans (ridge/gully 2.5 m, floor under 4 deg, cliff over 45 deg) is my own choice; the twin-channel claim about real gullies has no source.
- **Kept as the example:** `Tools/c3patch/gully_dial.py` (writes the walk OBJ and `out/km1/gully_dial.png`) and the walk `/Game/PatchCompare/Measure/Walk/L_WalkFace1Dial` with `SM_Face1DialWalk`. The other walk levels and meshes named below were deleted at close (the author: "clear up the walk tests that failed and only keep the last as an example"), as were the one-off scan scripts; their pictures stay in `Tools/c3patch/out/km1/` (`scan_explore.png`, `scan_valley.png`, `scan_face.png`, `gully_look.png`, `near_10_17.png`).

## Log
- 2026-12-15: author: "find 6 samples to cut from, 1 from that area and the rest elsewhere. bonuses for small cliffs". `Tools/c3patch/out/km1/scan_explore.py` -> `scan_explore.png` (render checked). Score = the smaller of ridge share and gully share (cells 2.5 m+ above/below the 40 m smoothed ground on slopes over 10 deg) + 0.5 x cliff share (over 45 deg) capped at 5%, minus cliff share above 10%; relief at least 100 m; picks 4 km apart. Thresholds are my own, unverified. Try 1 used 40 deg and no penalty: picked a 36% cliff wall; changed.
  Picks (DEM row, col; km east, km north; relief; cliff): 1 r3225 c1050 (11.0, 17.2) 282 m 3.8% [picture area]; 2 r3850 c3650 (37.0, 11.0) 583 m 5.3%; 3 r4700 c2625 (26.8, 2.5) 462 m 10.0%; 4 r3375 c3750 (38.0, 15.8) 371 m 9.4%; 5 r3650 c2875 (29.2, 13.0) 439 m 10.3% [overlaps C3's north km]; 6 r4125 c425 (4.8, 8.2) 486 m 9.8%.
- 2026-12-15: author: picks 2 and 3 worth a look. Built `SM_Explore2Walk`/`L_WalkExplore2` (DEM r3850 c3650, 584-1167 m) and `SM_Explore3Walk`/`L_WalkExplore3` (r4700 c2625, 333-795 m) under /Game/PatchCompare/Measure/Walk: 100 x 100 grid OBJ, collision complex as simple, copies of L_WalkRealKm4, PlayerStart at the centre facing east. Centre trace vs DEM: 225.5 vs 225.4 m; 231.8 vs 231.9 m. PIE: walker stood at the start in both. Not checked: the author's walk.
- 2026-12-15: author walked Explore2/3: "extremely steep and feel like i am scaling the side of a mountain"; wants "1/2 samples where the ridges/gullys meet the valley floor with a variety of spurs". `out/km1/scan_valley.py` -> `scan_valley.png` (render checked): relief 60-300 m, floor (flat <4 deg, lowest quarter) 20-60%, 90th-pct slope <=30 deg; ranked by spur noses crossing the band 30-150 m above the floor edge, plus ridge/gully share and cliff (>45 deg) up to 3%. Try 1 counted whole ridge networks (1-2 each, useless); changed. My read of the picture: spurs show weakly; pick 4 (range front with gullies onto a floor) and pick 2 (the author's picture area, small cliff) read best, so those were built.
  Built `SM_Valley4Walk`/`L_WalkValley4` (r4150 c3750, km 38.0 E 8.0 N, 339-499 m, start on the floor at (-30500, -19500) facing north) and `SM_Valley2Walk`/`L_WalkValley2` (r3075 c875, km 9.2 E 18.8 N, 229-404 m, start on the floor at (4500, -9500) facing south). Traces at start 19.2 m and 6.7 m above window low, matching the DEM. PIE: walker stood in both. Not checked: the author's walk.
- 2026-12-15: author agrees with the weak point: the valley windows' gullies are shallow, gentle folds at 10 m. Options offered: in-between relief window, deepen gullies with a dial, finer elevation data.
- 2026-12-15: author's second picture ("here must have some better results?"). Colour-matched against the rendered map (out/km1/findpic3.py, NCC on RGB over scales): picture 2 = km east 26.1-31.6, km north 16.2-23.6 (DEM rows 2635-3380, cols 2605-3165), score 0.945. Same method on picture 1 gives km east 7.5-9.4, km north 24.4-26.6 (0.73), not the 8-12 E, 14-19 N I guessed by eye earlier; the eye guess was wrong or weak.
  `out/km1/scan_face.py` -> `scan_face.png` (render checked): 1 km windows in that area, step 100 m, relief 100-450 m, floor 10-50%, 90th-pct slope <=40 deg, score as scan_valley plus mean fold depth (|z - 40 m smoothed| off the floor). Picks: 1 r2875 c2745 (27.9 E, 20.8 N) 260-425 m, 4 spurs, folds 2.3 m, 13 deg; 2 r2735 c2615 (26.6, 22.1) 253-520 m, 2 spurs, 16 deg, cliff 1.0%; 3 r3025 c2795 (28.4, 19.2) 1 spur; 4 r3145 c2825 (28.8, 18.1) 0 spurs. By eye the spurs on this face sit roughly 400-600 m apart and run 1.5-2.5 km from crest to floor (not measured), so a 1 km window holds only 2-4 spur toes.
- 2026-12-15: author chose A: face pick 1. Built `SM_Face1Walk`/`L_WalkFace1` (r2875 c2745, 260-425 m; copy of L_WalkRealKm4, mesh swapped, PlayerStart on the floor at (-15500, -34500, 1250) facing east to the spurs). Trace at the start 10.8 m above window low, DEM 10-13 m nearby. PIE: walker stood. Not checked: the author's walk.
- 2026-12-15: author: "try the gully-depth dial on face 1". `out/km1/gully_dial.py` -> `gully_dial.png` (render checked): smooth shape = gaussian over ~80 m; folds = DEM minus it; folds x2.5 where the smooth slope is over 8 deg, blended to x1 under 3 deg (floor untouched). First run left 324 closed pit cells up to 14.9 m deep where deepened gullies met the floor (checked by priority-flood fill); added a pit fill (raise to spill level + 1 cm/cell). Result: 260-468 m (was 260-425), mean fold depth at the 80 m scale 6.0 -> 12.8 m; cross-section: gully 295 -> 275 m, spurs 342 -> 365 and 370 -> 398 m. Built `SM_Face1DialWalk`/`L_WalkFace1Dial` (same start as L_WalkFace1, trace 9.9 m above window low; PIE: walker stood). Weak points: 10 m grain on the high ground is amplified too (blocky look); filled pits leave short flat gully bottoms. Not checked: the author's walk.
- 2026-12-15: author walked L_WalkFace1Dial: "this is better", but circled a spur in the middle of the gully, unsure it should exist. Checked (out/km1/gully_look.png, gully_look.py, cross-sections at 500/650/800 m east): the DEM gully has one smooth low line; the dial splits it into two troughs with a 5-10 m ridge between (650 and 800 m east). Cause: folds = ground minus its 80 m smoothing is most negative at the foot of each gully wall and near zero in the flat middle, so x2.5 digs twin channels (an unsharp-mask artefact, not the DEM). A ridge along the axis of a single small gully is not typical (unverified against a source). Fix offered: carve along drainage lines.
- 2026-12-15 (close): deleted over MCP L_WalkKm1, L_WalkRealKm4, L_WalkExplore2/3, L_WalkValley2/4, L_WalkFace1 and their SM_ meshes (L_WalkFace1Dial depends only on SM_Face1DialWalk, GM_PatchWalk and engine assets, checked with get_dependencies). `gully_dial.py` moved from out/km1 to Tools/c3patch (ruff and strict mypy clean); its OBJ matches the imported SM_Face1DialWalk source to 0.0 cm. Scan scripts (scan_forms, scan_explore, scan_valley, scan_face, findpic3, gully_look, side_by_side) deleted; the planning session's sketch scripts in out/km1 stay uncommitted (they fail lint; the condense card calls them throwaway).
