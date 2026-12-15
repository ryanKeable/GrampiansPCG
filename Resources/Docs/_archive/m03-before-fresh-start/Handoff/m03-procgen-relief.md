# Handoff: procedural relief that passes C3's feature schema (2026-11-19)

## Goal
Generate a 4 x 4 km relief (20 m cells, Seed plus dials) with **tested proc-gen techniques**, and check it against a **schema of C3's features**, not C3's pixels. C3 sets the goal and validates the technique. Done when the schema passes on Seeds 42, 1337 and 2026 and the author signs off the pictures.

Card: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief.md` and its 5 sub-task cards.

## Why (two days, nothing usable)
- **Round 1 (direct ridges):** iteration 10 passed all 12 checker numbers but didn't look like C3. So the checker can't see structure.
- **Round 2 (traced ridges):** we copied C3's lines and profile. The shape got closer, but the surface was too smooth to drive erosion. Landlab then cut straight comb channels. Fixes to routing and roughness moved the numbers, not the look.
- **Author's diagnosis:** the relief lacks the detail and shape in its elevation that drive erosion. Stop tweaking; use proven techniques.
- **Evidence:** `Tools/data/ridges_out/log.md`, plus `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--network-first-terrain.md`.

## Order
1. **Research** (`--research`) first, with a sonnet background agent. Find how studios, terrain tools and papers do this, and how they validate it.
2. **Schema** (`--schema`) and **generator** (`--generator`) in parallel.
3. **Erosion** (`--erosion`).
4. **Tune** (`--tune`).

Read `~/.claude/ORCHESTRATION.md` before spawning build agents.

## Gaps already known (the research adds to these)
1. **The schema is blind.** It needs rows for:
   - detail by feature size;
   - crest notches and knobs;
   - branching against comb channels;
   - the cliff band and plateau;
   - how cut the lowland is.

   Each row must be shown to tell C3 apart from iteration 10 (`ridges_out/best`).
2. **Cliffs come from layered rock** (a hard cap over soft), not a drawn profile. `Tools/forces` already has a layer stack. It might serve as the hardness map: research decides.
3. **Scale.** Game erosion is usually tuned for small cells. Ours are 20 m over 4 km, so check how methods behave at that size.
4. **Overfitting.** Tuning on Seed 42 alone proves nothing. Seeds 1337 and 2026 must pass untouched. Held-out windows are scored once, at the end of M03, not here.
5. **Portability.** The generator later moves to C++ and PCG in an editor module. Prefer noise and erosion methods that port; not Landlab.
6. **Unreal import is already proven** (`--heightfield-to-meshterrain`, verified, 16-bit PNG). It is out of scope here, but every output should also be written as that PNG.

## Ask the author first (one question)
- **Tuning dials to pass the schema:** is that allowed, with the citation rule waived for tuned values, as on direct ridges? Or must every dial cite a source and stay a flagged placeholder? The memory "no fudge dials" says the latter. Don't start `--tune` without the answer.

## Rules
- **Seed is the only terrain randomness.** Review Seeds are 42, 1337 and 2026.
- **Don't open the held-out windows:** `check.json`, A, C2, C4, C5 and C6.
- **Don't commit.** Leave other sessions' files alone; the git tree has many changes that aren't yours.
- **Announce long work.** Any run over 1 minute gets an announcement. Stop after 2 failed fixes of the same problem.
- **Stall rule:** if 3 iterations in a row don't visibly improve the side-by-side, stop and recommend a change.
- **Licences:** cite each technique and its licence. Reuse no GPL code.
- **Pictures:** JPEG at most 480 px wide and under 60 KB, with the PNG beside it, hillshade beside C3 at the same scale and sun. Look and feel is the author's call.
- **Cards:** an agent that finishes a card writes its Build notes and sets `ready-to-test`, never `verified`.

## Where things are
- C3 loader: `Tools/ridges/c3ref.py` (`load_c3`, north-up, 200 x 200 at 20 m).
- Checker: `Tools/landforms/check.py` and `measure.py`.
- Ranges: `Resources/Schemas/landforms/c3-ranges.schema.json`.
- Elements: `Resources/Schemas/landforms/elements.md`.
- Texture bands: `Tools/dem_stats.py` (`texture_bands`).
- Picture helpers: `Tools/ridges/pictures.py`.
- Channel and spacing measures (first try): `Tools/ridges/spacing_check.py`.
- Layer stack: `Tools/forces/`.
- Python: `Tools/.venv/Scripts/python.exe` (numpy, scipy, Landlab, matplotlib).
- New code goes in `Tools/relief/`, outputs in `Tools/data/relief_out/`.

## Report to the author
Keep reports short and lead with the picture. Give:
- the paths to the side-by-side pictures;
- the schema table;
- what changed;
- what is `unverified`.
