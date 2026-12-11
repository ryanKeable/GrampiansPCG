# Reviewer 2 brief: try to disprove reviewer 1 (M03 vision reviewer, fix4f_hill)

Run as a fresh-context opus agent. **Owns: none.** Do not edit project files; scratch scripts go in your scratchpad. Return your verdict as your final report. Hidden from reviewer 1: do not pass this file to it.

Standing ruling from the author (word for word): "we should always be independently reviewing anything that requires validation"

## Your job
Reviewer 1 looked at paired hillshade crops (C3, a real 4 x 4 km piece of the Grampians, left; a procedural output, right) and listed the visible differences, worst first. Its list is in `reviewer1_result.md` in this folder (or pasted into your prompt). Try to **disprove** it against the height arrays. The method passes only if the list survives.

## Data
Run Python from `D:\Unreal\Projects\PGenAusLandscape\Tools` with `.venv\Scripts\python.exe`.
- Output: `numpy.load("gen/out/fix4f_hill_z.npy")`
- C3: `from relief import steps; z3 = steps.c3()`
- Both are 200 x 200, 20 m cells, north up: row 0 = the north edge, column 0 = the west edge. A cell's place: m E = (col + 0.5) * 20, m N of the south edge = 4000 - (row + 0.5) * 20.
- Hillshade used in the crops: `gen.common.hillshade(z, 20.0)`. The crops are in `gen/out/vision_fix4f_hill/` if you need one, but judge from the arrays; images are capped per session and each can be opened only once.

## Steps
1. For each of reviewer 1's **top 10** items: check place, what C3 shows and what the output shows against the arrays (heights, slopes, profiles, contour shape, whatever settles it). Mark **real and well named**, **real but misnamed or misplaced** (say how), or **false**. Count the real and well named.
2. **Recall.** Check whether reviewer 1's whole list (any rank; note the rank) finds each known fault below. Found = same place and the same thing, in plain words; a vague nearby mention is a miss.
   1. North end: a sharp 865 m peak in the output, where C3 has a broad plateau topped with crags at 730-760 m.
   2. C3's cliff swings NE through a hollowed north face (the output's does not).
   3. Curved grooves across C3's dip slope (the output's dip slope lacks them).
   4. E-W streaks off the output's south cliff foot.
   5. The SE hills are too low in the output (about 166 against 226 m of relief or height above the floor).
   6. The east hill (about 3600 E, 1900 N) is a symmetric ellipse in the output; C3's is topped at its NE end with a SW tail, and a 31 m dip parts the output's hill from the upland.
   7. A southern ridge fade (the output's crest stands low in the south).
   8. **Whole range (must be found):** the output's west-side contours run straight and parallel, like an extruded prism; C3's wander in 300-800 m lobes (sd 123-194 m against 67-98 m). The crest height profile also differs: C3 peaks at about 3500 N and falls south; the output peaks at the north edge and bumps up at 1900 N. Check reviewer 1's step 1 answer here too.
   If any known fault is not true in the arrays, say so and drop it from the count (with the numbers).
3. Check reviewer 1's hint marks (real / false / misnamed) where the arrays settle them; list the ones you disagree with.

## Pass rule (set by the brief; do not change it)
- At least **8 of the top 10** real and well named, **and**
- at least **5 of known faults 1-7** found, **and**
- known fault 8 found. Missing 8 fails the method, whatever the other scores.

## Report
- Verdict: PASS or FAIL, with the three counts.
- A table for the top 10 (rank, your mark, the numbers that settle it).
- A table for the 8 known faults (found at rank N / missed, and why).
- Hint marks you disagree with.
- If FAIL: the one change to the method (the crops, the brief to reviewer 1, or the hints) most likely to fix it.
