Approved: author, 2026-12-11, "Y" (to the page as shown). level: Engineer.

# Layer 2: the valley line

1. **Your words:** "I want to keep moving the code forward" (after the crest split; your marks: 42, 101, 202 ticked; 303 "lack[s] as many peaks in general. No matter.").
2. **Which layer, and stacked:** not asked; both follow from what you accepted. The engine plan ("As is", q-a9e672) puts the valley line in layer 1 with the crest ("a separate valley line at its own bearing, pulling away from the crest northward, with S-bends"), and `COMPOSITION.md` names it as the item that removes the last tie. It is stacked on the crest: the sweep needs both lines, so it can't be seen alone.
3. **Method:** the usual way is the one the crest used: a line drawn per Seed (start, bearing, a few long bends) from ranges measured on real ground, then swept. Route:
   - New item `valley.py`: the creek's line (x per row) and its long profile (the two dials, 372 m to 318 m, move here from the sweep). It reads only the Seed (new stream `valley.line`) and its dials, never the crest.
   - Ranges, measured on the 16 km strip's low line (`04-dem/steps4_lines.npz`, 4 km windows): C3's valley runs 24° east of north against its crest's 5°; the valid neighbour windows run parallel to their crests (within 3°), so the pull-away is fitted to C3 (`fit:`, bearing 15-25°). Bends: 75-139 m about a straight line across the windows; wavelengths long (2.5-6 km), so it can't become a seismograph (taste row 3) or a straight ravine (row 2).
   - The sweep reads the valley line in place of the fixed floor width (`ue`): the ground east of the apron falls to the creek and rises east of it (the east rise). Where the creek's line would run onto the apron, the sweep holds it at the apron's foot: in C3 that is the south, where "the creek follows the apron foot".
4. **Hypothesis:** a line at its own bearing, swept with the crest, gives C3's valley: pitching south, one bending creek pulling away from the crest northward, wide low ground south and narrow north. Wrong if the creek runs straight, hugs the cliff the whole way, or the low ground doesn't narrow north on most Seeds.
5. **Tries:** at most 3. Each is judged by the sheet's cyan low line on the four Seeds (bearing against the crest, bends, fall about 15 m/km), the locality test (a new valley stream moves the valley and the sweep only, never the peaks), the lint, then the sheet. Stop after 2 tries with no visible change.
6. **Who judges:** you, on the whole Patch. Try this: open `.scratch/valley-line/out/valley_plain.png` (rows: C3 and C5, the old engine, the new) and look east of the cliff: does a valley pitch south with one bending creek pulling away from the crest northward?
7. **level: Engineer** (on `crest-line`; no push).
8. **Out of scope:** the knob ridge, dip valleys, spur tips, texture, finish (layers 3-5); the east range; 303's few peaks; `Tools/relief/`, `Tools/compare/`; Unreal.
9. **Reviews:** one `claim-review` with the taste screen, then you. Departure: the project wants the DEM reading checked before this page; here the reviewer checks the strip measure at the claim review instead, to keep moving.
10. **Code:** this session, no subagent. Owns `Tools/pgen/valley.py` (new), `sweep.py`, `streams.py`, `__init__.py`, `test_items.py`, `COMPOSITION.md`, `.scratch/valley-line/` (new), the M03R card. Ponytail: on. Commits by path.

## Project
- Judge on the card: `judge: author` (M03R). Seeds: all four.
- m03 lessons: worked 7 warns against this step: forms that reshape shared ground took 4-7 tries, and the valley reshapes all the ground east of the cliff; 3 tries may not be enough (the stop then comes to you). The author's "go on, with the diagonal valley as its own item" (04) is the basis. Failed 13-15 (coupling): the valley line reads nothing, only the sweep joins it to the crest; 22: no height read from the ground.
- Page hash: `tools/ticket.py` doesn't exist yet; approved by your reply.
