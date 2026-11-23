# Reviewer 2 brief: try to disprove reviewer 1 (M03 vision review, revising round 2, fix9_face)

Run as a fresh-context opus agent. **Owns: none.** Do not edit project files; scratch scripts and any pictures go in `Tools/data/vision_fix9_face/r2/`. Return your verdict as your final report. Hidden from reviewer 1: do not pass this file to it.

Standing ruling from the author (word for word): "we should always be independently reviewing anything that requires validation"

## Your job
Reviewer 1 looked at paired hillshade crops (C3, a real 4 x 4 km piece of the Grampians, left; a procedural output, right) and listed the visible differences, worst first. Its report is pasted into your prompt. Try to **disprove** each item against the height arrays. Only the items that survive become the revising queue, so a false item wastes a round and a missed one stays in the terrain.

## Data
Run Python from `D:\Unreal\Projects\PGenAusLandscape\Tools` with `PYTHONPATH=. .venv/Scripts/python.exe` (Git Bash).
- Output: `numpy.load("gen/out/fix9_face_z.npy")`
- The previous round's output, for "what changed": `numpy.load("gen/out/fix6_hill_z.npy")`
- C3: `from relief import steps; z3 = steps.c3()`
- All are 200 x 200, 20 m cells, north up: row 0 = the north edge, column 0 = the west edge. A cell's place: m E = (col + 0.5) * 20, m N of the south edge = 4000 - (row + 0.5) * 20.
- Hillshade used in the crops: `gen.common.hillshade(z, 20.0)`. Judge from the arrays. If you must look at a picture, make a JPEG under 58,000 bytes in your scratch folder with a fresh name; at most 6 image reads.

## Steps
1. Reviewer 1's crest heights at the S end, middle and N end: check each against the arrays (row top west of 2.2 km E).
2. For **every** item on reviewer 1's list (not only the top 10): check place, what C3 shows and what the output shows against the arrays (heights, slopes, profiles, contour shape, whatever settles it). Mark **confirmed** (real and well named), **real but misnamed or misplaced** (say what it really is, with the place), or **false**. Give the numbers.
3. **Still present?** For each fault on the previous queue below, say whether it is still visible in the output, gone, or partly fixed, with the numbers:
   1. North cliff a straight N-S wall at about 1450 E; C3's cliff top swings NE to about 1990 E at the N edge.
   2. North-end peak too sharp (871-900 m); C3's top is broad, 700-762 m, across 1000-2000 E.
   3. Dip slope about 66 m too high at E 120-1240, N 2100-3200; about 81 m too low at N 3360-4000 (C3's second western ridge, 600-700 m closed contours at about 500-900 E, 3200-3600 N).
   4. Middle face (1000-2100 N) over 30 deg too wide: 160 m against C3's 100 m.
   5. East hill: saddle to the SE upland 413 against 440 m; hill 1.3 times C3's size; a smooth dome where C3 has knolls at (3700, 2400) and (3900, 2800).
   6. SE upland a plain ramp: C3 has two N-trending ridges with a valley between, a south-facing scarp at 700-900 N, top 590 m (ours 521).
   7. West-side lobes are smooth bulges; C3's are knobbly spurs and gullies (gullies at the N edge at about 600 and 800 E, one 35 m deep).
   8. Crest edge straight and speckled at 2000-3000 N (cliff-top sd 32 against C3's 57 m).
   9. Straight E-W creases on the face and cliff foot at about 280, 800 and 1290 N, 1170-1500 E.
   10. South end has no knob-saddle-knob: C3 knobs at (1025, 275) 576 m and (1125, 850) 519 m, saddle at (1050, 600) 459 m.
   11. Apron 40-60 m too high, with a fan bulge at (2100-2400, 3000-4000).
4. Check reviewer 1's hint marks where the arrays settle them; list the ones you disagree with.

## Method sanity check (not the main output)
At least 8 of reviewer 1's top 10 should be confirmed. If fewer, say so: it means the queue needs your corrections more than usual.

## Report
- A table of every reviewer 1 item: rank, your mark, the numbers that settle it, and the corrected wording where needed.
- A table for the 11 previous faults: still present / partly / gone, with numbers.
- **The confirmed fault list, ranked worst first** (merge reviewer 1's confirmed items, your corrections and the still-present previous faults; drop the false ones). One line each: where, C3, output, the numbers.
- Hint marks you disagree with.
- Top-10 count.
