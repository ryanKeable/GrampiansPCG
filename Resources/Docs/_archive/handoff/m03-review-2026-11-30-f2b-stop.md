# M03 review 2026-11-30: form 2b (creek along the apron toe) already met?

**Verdict: CONFIRMED.** On run `base_2a` (commit 807c333) the main creek runs along the apron toe, on the west side of the valley floor, on Seeds 42, 101, 202 and held-out Seed 303, as it does in C3. No code change is needed for shape 6.

- By eye (20 m and 4 m plain hillshade): on every Seed the creek is the line where the textured apron meets the smooth floor, never mid-floor or on the east side.
- My own measure, same rule for C3 and Seeds (lowest cell per row on the exported grid, floor = ground within 15 m of it): mean position across the floor C3 0.27, 42 0.27, 101 0.32, 202 0.32, 303 0.30. This matches the builder's 0.28-0.34 without using the generator's trunk.
- No script bug forces the numbers together. One asymmetry (Seeds use the generator's trunk, C3 uses the lowest cell) does not matter: removing it gives the same result.
- Caveats, none of them shape 6: (a) in the north the creek runs further east than C3's (x 3240-3480 at y 3200-3900 vs C3 3020-3140; Seed 303 reaches 3660-3980) because the apron is wider there, which is a form 4/5 matter; (b) the Seed creek is a crisp line at 20 m where C3's boundary is soft (Seed channel ~3 m deep, so not deep incision); (c) the builder's `within_025` figure is lower on Seeds (0.05-0.25) than C3 (0.40), so don't quote it as a pass.

## Per Seed (judged by eye, number for support)

| Seed | Creek line | Share (reviewer measure) | Holds |
|---|---|---|---|
| C3 | at the apron toe, SW to NE, about 80 m out from where the apron steepens | 0.27 | reference |
| 42 | on the apron/floor boundary the full length | 0.27 | yes |
| 101 | on the apron/floor boundary the full length | 0.32 | yes |
| 202 | on the apron/floor boundary; in the south it hugs the box's west edge | 0.32 | yes |
| 303 (held out) | on the apron/floor boundary; in the north it swings NE toward the east edge (apron wider) | 0.30 | yes |

Rule: 2 of 3 on 42/101/202 plus 303. Result: 3 of 3, and 303 holds.

## Script check

- `Tools/data/relief_out/f2b_measure/creek_share.py`: the Seed trunk is taken by wrapping `generator._trunk` during `hybrid_parts`, then averaging the stem's x per row. Stem and height use the same array, so rows line up. Floor edges use the same 15 m rule for C3 and Seeds; C3's lowest point is searched in box 1700-3300, the Seeds' inside the macro valley-floor mask. C3's trunk is its lowest cell, so it always sits inside its own floor run. That is by construction, not a bug. The toe/thalweg columns come from `macro._structure` at 20 m and are for information only; they don't feed the share.
- `slope_share.py`: export rows are read with row 0 = south (matches the heightfield.json registration note), and C3 is flipped the same way. The `_slope15` / `_slope8` files are the DZ variant (walk while within DZ m), not slope angles. That's a naming quirk, not a bug.
- Neither script can force Seeds toward C3. My independent measure gives the same numbers.

## What I ran (output above)

- `python -m relief.tests.gate_sheet data/relief_out/base_2a --seeds 42 101 202 --hold 303 --box 1700 0 3300 4000 --px 200`: floor box, 20 m, same blur for all.
- Same without box: whole Patch, to see where the creek goes in the north.
- `review/zoom4m.py` for y 0, 1200, 2400: 4 m plain hillshade of each Seed's `heightfield_16bit.png`, box x 1700-3300.
- `review/argmin_share.py`: same-rule lowest-line share for C3 and all four Seeds.
- An inline channel-depth check at 4 m: median 2.8-3.3 m, p90 about 4 m.

## Pictures (all read)

- `Tools/data/relief_out/f2b_measure/review/floor20.jpg`: C3, 42, 101, 202, floor box, 20 m
- `Tools/data/relief_out/f2b_measure/review/floor20_holdout.jpg`: C3 and 303
- `Tools/data/relief_out/f2b_measure/review/whole20.jpg`, `whole20_holdout.jpg`: whole Patch
- `Tools/data/relief_out/f2b_measure/review/zoom4m_y0.jpg`, `zoom4m_y1200.jpg`, `zoom4m_y2400.jpg`: 4 m Seeds 42/101/202/303

Not checked: Seeds other than 42/101/202/303. Whether the northern eastward drift reads as wrong to the author is a form 4/5 question and is `unverified`.
