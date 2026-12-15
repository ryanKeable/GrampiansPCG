# Go-ahead: C3-valley Seeds with C3's floor height

**Withdrawn 2026-12-13, never approved.** The author judged the Seeds' heights fine in grayscale ("Looks fine to me. Close it as ready to import"), so there is no floor dial.

**Your words:**
- "I really would like a valley patch similar to C3" (2026-12-12).
- On C and D: "They appear to lack the same sharper valley floor as no blue is present in their height maps".
- Asked whether C and D, lowered to C3's floor height with shapes unchanged, read like C3: "Yes".

## Method
- **Usual way:** a gradient-domain blend (the join step) sets only slopes. The overall height is a free constant, usually pinned to a reference height.
- **Route chosen:** pin it to C3. Each Seed is raised or lowered as a whole so its valley floor sits at C3's, 337 m. The floor is the 10th percentile of the ground from 300 m east of the crest to the east edge.
  - Today the constant comes from the Seed's first band, so for these four Seeds the floor lands anywhere from 268 to 423 m.
  - This is a dial fitted to C3, which CLAUDE.md allows; it is noted on the card.
- **Why:** checked. C and D's floors sit 63-86 m above C3's. Lowered by that much, you said they read like C3 (`Tools/c3patch/out/r2/floors_lowered.png`).
- **Weak points:**
  - It moves heights only. In Unreal's 3D view no shape changes. It shows in height-coloured pictures like yours, and in anything later tied to height (a water level, plants by height).
  - Seed 101 (H) moves up 69 m. It is bluer than C3 now: 56% of it lies below 350 m, against C3's 18%.
  - C3's floor slopes down to the south, from 360-380 m to 322-340 m. The dial pins the low part; a Seed whose floor slopes another way gets its blue in another place.
  - Unchanged:
    - C, D and E open on the same 1.4 km of ground, so they repeat;
    - band joins show in places as straight lines and 45° diagonals.
  - Listed, not built: a bigger copy square, or a different first band per Seed.

## Flag (carried from the 2026-12-12 page)
Your yes keeps two of your rules set aside, for this work only:
- `method-objective.md` (one known method per form);
- Scope.md's "sources are a guide".

The route copies real ground and makes all forms at once.

## Hypothesis
With each Seed's floor at C3's height, all four Seeds (42, 101, 202, 303) read like C3 to you. Shown wrong if you say any of them doesn't.

## Tries
One. Its new outside check is your look at the four levelled Seeds. If any fails, the work stops and reports; a further change is a new page.

## Who judges
- **You (`judge: author`).** Try this: open `Tools/c3patch/out/level/seeds_levelled.png`. It shows C3 and the four levelled Seeds on the same colour scale as before. For each Seed, say whether it reads like C3. This look is not blind: you've seen which tiles were made.
- **A check (`judge: check`):**
  - each Seed's floor equals C3's, within 1 m;
  - its height differences are unchanged.
- **A claim-review** runs before you see a pass.
- **No reviewer lineup.** It failed as a test twice: each time one real tile drew most picks (round 1: C5s or S2s; round 2: N2s, all 160). Listed, not built: rebuild it with real tiles that pass a calibration first.

**level:** Engineer: works on this branch, no commits unless asked.

## Out of scope
- the repeats and joins (above);
- the lineup rebuild;
- `Tools/m03n/`;
- the Unreal import (its own page);
- M04, PCG, other sessions' files, the archive.

## Looks open?
No. You confirmed the look on C and D lowered.

## Reviews
- **Reading check** (project rule): a fresh agent checked C3's window and floor on the DEM itself. Result: **agrees.**
  - The DEM is north-up (EPSG:3111, y pixel −10 m, no rotation), and C3's corner matches.
  - By its own height profiles across C3, 337 m lies on the valley floor, not on a hillside or in one creek bed. It matches the floor's lower, southern half.
  - Not separated: the creek channel from the flat floor.
- **Claim-review** before you see a pass (project rule).

## Code builds only
- One builder (this session). It owns `Tools/c3patch/`: the floor dial in `c3patch.py`, the picture in `judge.py`.
- Ponytail: on, switch off?
- No commits unless asked; the main session commits by path.

## Project lines (`.claude/go-ahead.md`)
- **Reading checked:** yes, see Reviews.
- **Judge on the card:** `judge: author` (already set).
- **Criteria linked:** there is no map JSON, so "no check".
- **Seeds:** 42, 101, 202 and 303.
- **Method:** the form is the floor, graded by your look against C3.
- **Page hash:** `tools/ticket.py` doesn't exist, so there is no hash.

**Answer:** yes, no or change.
