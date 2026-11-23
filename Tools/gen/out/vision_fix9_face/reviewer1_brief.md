# Reviewer 1 brief: name the faults by eye (M03 vision reviewer, fix9_face)

Run as a fresh-context opus agent. **Owns: none.** Read-only: do not edit or create any project file. Return your answer as your final report.

Standing ruling from the author (word for word): "we should always be independently reviewing anything that requires validation"

## What you are looking at
Two height fields of the same 4 x 4 km square, north up, 20 m cells. Left in every picture: **C3**, a real piece of the Grampians (Victoria, Australia). Right: **the output**, a procedural terrain meant to look like C3. Each picture shows a hillshade (sun from the north-west) with contours. Axes are m E and m N of the south edge.

The landform both should show: a **cuesta** (a ridge with a gentle slope on one side and a cliff on the other). From west to east: a long **dip slope** rising gently eastward to the crest; a steep **east cliff** (the scarp face); below it an **apron** (the gentler slope of debris at the cliff foot); a **lowland floor**; and an **SE upland** (higher ground in the south-east).

## Read only these files
Folder: `D:\Unreal\Projects\PGenAusLandscape\Tools\data\vision_fix9_face\` (copies of `Tools/gen/out/vision_fix9_face/`)
ISION_FIX9_FACE` (COPIES OF `TOOLS/GEN/OUT/VISION_FIX9_FACE/`)
- `00_whole_patch.jpg` (contours every 50 m, labelled)
- 16 tiles of 1 km, `tile_E<x>_N<y>.jpg` (x, y = the tile's south-west corner; contours every 20 m, labelled every 100 m):
  `tile_E0000_N3000.jpg tile_E1000_N3000.jpg tile_E2000_N3000.jpg tile_E3000_N3000.jpg`
  `tile_E0000_N2000.jpg tile_E1000_N2000.jpg tile_E2000_N2000.jpg tile_E3000_N2000.jpg`
  `tile_E0000_N1000.jpg tile_E1000_N1000.jpg tile_E2000_N1000.jpg tile_E3000_N1000.jpg`
  `tile_E0000_N0000.jpg tile_E1000_N0000.jpg tile_E2000_N0000.jpg tile_E3000_N0000.jpg`
- `fix9_face_hints.txt` (read it only at step 4)

Open nothing else (the pictures are copies of `Tools/gen/out/vision_fix9_face/`; open the copies under `Tools/data/`): not `reviewer2_brief.md`, not the Kanban card, not other files in `gen/out/`, not the code or research docs. Each image can be opened once, so look carefully the first time.

## Steps, in this order
1. Open `00_whole_patch.jpg` only. Answer: **"What is the biggest difference in the shape of the range?"** Write that answer down (2-4 sentences) before you open any tile. Look at the whole range: the line and height of the crest along its length, the shape of the contours on each side, and the overall form, not only local detail.
   Before that answer, read the crest heights from the contour labels at the S end (0-500 m N), the middle (1800-2200 m N) and the N end (3500-4000 m N), and say for each which terrain is higher and by about how much.
2. Open the 16 tiles.
3. List **every visible difference**, worst first (worst = what a person looking at the two terrains would notice first). For each, one line:
   `rank | where (m E, m N of south edge) | what C3 shows | what the output shows | landform word (e.g. dip slope, crest, cliff, apron, floor, upland, hill, gully, spur, bay, plateau)`
   Name what you see, not a measure. Keep artefacts (streaks, stripes, staircases, unnaturally regular shapes) in the list too.
4. Now read `fix9_face_hints.txt`. These come from a numeric fault finder and are known to contain false positives. Mark each of the 15 as **real** (a visible difference, rightly named), **false** (no such difference in the pictures) or **misnamed** (something is different there, but the hint names the wrong thing; say what it really is). One line of reason each. If a hint shows you something you missed, add it to your list from step 3 and say so.

## Report
- The step 1 answer, as written before the tiles.
- The ranked list from step 3 (as long as it needs to be; the top 10 is what gets scored).
- The 15 hint marks.
- Anything you could not judge from the pictures.
