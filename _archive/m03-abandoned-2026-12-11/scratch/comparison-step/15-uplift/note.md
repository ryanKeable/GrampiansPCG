# Test 15, day 1: uplift inversion. Result note (revised after review 1)

**Fail, resting on a judgement call at step 1.** The chi plots are mixed. I called them "not far from straight" and went on, and the forward run from flat failed: no crest line, no scarp, half of C3's relief. If the judges call step 1 "far from straight", the result is instead **stopped by the ticket's rule: no sound basis for the inversion at C3**. That is a different outcome from "route A's lesson stands", and both are open. This is my claim; a fresh reviewer and then the author judge it.

## Step 1: chi. The hinge

| Channel threshold | Basin 2 (0.91 km², mostly north of C3) | Basin 10 (0.78 km²) | Basin 7 (0.72 km²) | Basin 3 (0.60 km²) | Basin 13 (0.46 km²) |
|---|---|---|---|---|---|
| A ≥ 1e4 m² (100 cells) | bends, 38 m rms | splits into two lines, 20 m | splits, a gentle branch hundreds of metres below the others at the same chi, 70 m | near straight, 21 m | straight, 4 m |
| A ≥ 1e5 m² (1000 cells) | still bends, 23 m | still two lines, 10 m | straight, 6 m | straight, 8 m | straight, 1 m |

(rms = how far the points sit from one straight line per basin; plot `out/chi_step1.png`, numbers `out/result_chi_stats.json`.)

**My call:** "not far from straight". It rests on the A ≥ 1e5 row: 3 of the 5 largest basins are straight, and 2 are not.

**What weakens that call:**
- I picked the 1e5 m² cut-off after seeing the plots. I gave no prior reason except that heads under 0.1 km² are likely gullies, not stream channels (`unverified` here).
- θ = 0.45 was picked as the value that makes the lines most collinear, which favours "straight".
- That θ search also included the large strike-valley basin, which is not dip-slope and dominates the score (`out/chi2_stats.json`).
- At A ≥ 1e4, the plots are plainly not one line per basin. Read that way, they mean **stop**.

## Step 2: forward run (try 1)

The picture is `result.png`. All panels are 20 m block-mean hillshades, light 315°/45°, same grey scale. Left to right: try 1, try 2, C3, C5, the U/K map.

- **Crest line:** a rough, knobbly ridge band comes back at about 1.0-1.7 km east, roughly where C3's crest is. There is no single crest line and no scarp, and the top is 475 m against C3's 913 m.
- **Dip-slope valleys:** a branching gully network forms on the west slope, densest in the north-west. It is finer and shorter than C3's dip valleys, and I could not match it to them in place or spacing. So branching does appear, but not C3's valleys.
- **Flat top:** none, but there is no cuesta shape either: no steep east face against a gentle west slope.

**Against the ticket's pass** (valleys and crest line come back, no flat top): it fails on the crest line, the scarp and the relief.

## Try 2 and the stop

- **Try 2** started from C3 itself instead of from flat. It is a check on my code, not a change of method. After 1 Myr it was **not fully settled** (the fastest cell still changed at 0.45 of the uplift rate, with mean change near zero; `out/try2.log`). It had already fallen to the same picture as try 1, with a top of 491 m.
- It shows only that this map does not hold C3 under my forward model. It adds no second piece of evidence about the method.
- **One-step check** (`out/onestep_check.txt`): from C3, one 1 kyr step (1 m of uplift):
  - 99% of cells move 2.7 cm or less;
  - the largest move is a 27-35 cm rise;
  - no cell drops by more than 1 m.

  So the code matches the inversion for a single step. C3 is a balance point but an unstable one. My first note's "no cell moves by more than 3 cm" was wrong; that figure was the 99th percentile.
- **Why I stopped at 2 of 3 tries:** the ticket's rule after a fail ("route A's lesson stands; stop"). My first note cited "2 tries with no visible change" instead; that was a stretch, because try 2 did not change the method.

## Limits of the fail (not tested, no new runs)

The fail rests on one set-up:
- one time step (1 kyr), with no check of step size, which is exactly where route A's result moved (257 m vs 384 m);
- one m (0.45) and n = 1;
- a per-cell inversion (U/K = slope × area^0.45 on each 10 m cell). Schott's method may smooth or regularise, and was not read (`unverified`);
- the lowest 1% of U/K values raised to the 1st percentile, not varied;
- no hillslope process, so every 10 m cell behaves as a channel;
- edges fixed at the real DEM heights, and a start at the lowest edge height plus 0-1 cm of Seed-42 noise.

Any of these could change the picture. Whether one of them would turn this into a pass is unknown.

## What was run
- **Step 1 chi** (`scripts/chi.py`, `scripts/chi2.py`, `scripts/result_chi.py`; system Python 3.14). Own code:
  - priority-flood fill, D8 flow (each cell drains to its steepest neighbour), drainage area, chi with A0 = 1 m²;
  - region: DEM rows 3400-4200, cols 2500-3300; base level 330 m;
  - dip-slope basins are those with an outlet west of col 2900.
- **Schott's code** has no inversion (file list and grep of commit 8a0c017 through the GitHub API; nothing downloaded). So I inverted from the steady-state law.
- **Forward model** (`scripts/forward.py`): own implicit stream power (Braun and Willett style).
  - numba 0.61.2 in `ext\venv`, run with `-I`.
  - U = 1 mm/yr, uniform; K = U ÷ (U/K map); dt = 1 kyr.
  - Try 1: 3 Myr from flat, about 11 min; settled (max change rate under 1e-5 of U).
  - Try 2: 1 Myr from C3, about 3.5 min.
- **Picture** (`scripts/render.py`): 2×2 block mean to 20 m and the hillshade from `render_20m.py`, the same on every panel. The forward run is cropped to C3's cells. I took "blurred against blurred" to mean the same 20 m block mean on every panel; no further blur was added.

## Unverified
- Steady state at C3. A chi bend from a change in rock hardness looks the same as one from a landscape still adjusting.
- Whether stream power applies to channels under about 1 km² here.
- Schott 2023's inversion.

## Could not do / not done
- **No try 3, no step-size or m checks:** stopped by the ticket's fail rule.
- **An idea, listed and not built:** smooth the U/K map at valley scale so it reads as hardness, not as the network. It changes the method, so it needs the author.
- **Licences:** all recorded in `LICENCES.md`, all permissive. One download (numba and the packages it needs, `ext-manifest.md`). No refused tools.

## For the judges
1. Step 1 at A ≥ 1e4: is it "far from straight"? If yes, the outcome is "stopped: no sound basis".
2. Is a smoothed, hardness-only U/K map worth its own test? If no, this route closes with route A.
