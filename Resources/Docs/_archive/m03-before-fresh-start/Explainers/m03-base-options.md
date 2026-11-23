# M03: which base shape for the one-ridge generator? (question for the author)

**Summary.** The current generator base has two straight copied ridges (one thrust repeats the hard layer), so it fails the new direction rows. I sketched three replacements. Each has **one** main ridge that bends (about 15 deg east of north in the north, turning toward SSW) and falls to the south, with no thrust copy. All three are throwaway sketches before erosion, scored on the 12 new direction rows on Seeds 42, 1337 and 2026:

- **A, rock-led:** the single hard layer from `Tools/forces`, swept along a fixed bending line. 5 of 12 rows on all three Seeds.
- **B, shape-led:** A's bend plus a drawn flat valley floor at the scarp foot that widens to the south. 6 of 12 on all three Seeds.
- **C, Seed-led:** the bend comes from Seeded noise, so each Seed bends differently. 3 or 4 of 12.

The current base scores 2 of 12. **My recommendation is A**, but you decide. B scores one row higher, but only because its floor is drawn rather than made by a process. The question is at the bottom.

**So what for the Patch:** whichever you pick, the ridge stops being a copied pair. None of the three makes C3's flat floor before erosion; that job falls to erosion (and probably to water entering at the north and east edges, see `Resources/Schemas/landforms/relief/c3-features.md`).

## Picture

`Resources/Docs/Visuals/m03-base-options.jpg` shows one row per field: C3, the current base, then A, B and C, all Seed 42. Each row has a hillshade (sun from the north-west, north up, 4 x 4 km), five east-west sections stacked north to south, and four north-south sections.

What I checked in the render:
- each option has one ridge, and its crest bends from NNE to SSW;
- B's sections show a flat shelf east of the scarp;
- C's bend is wavy rather than a steady turn.

Simplified or invented in it:
- no erosion has been run on these sketches;
- the bumpy texture is the generator's existing pre-erosion detail;
- A and C put the crest 400-700 m further east than C3's, because that is where the forces stack's one hard-layer edge sits. Placement is a dial, not part of the choice.

## The options

| | A rock-led (recommended) | B shape-led | C Seed-led |
|---|---|---|---|
| What makes the ridge | Forces stack, no thrust: one hard-layer edge | Same ridge, placed to match C3 | Forces stack, no thrust |
| What makes the bend | Fixed turn: bearing 15 deg (north) to 5 deg (south), measured roughly off the C3 ring | Same as A | Seeded wavy line (placeholder: 600 m over 5 km) |
| Flat floor | Left to erosion | Drawn: 500 m wide at the north edge, 1000 m at the south (rough, from C3) | Left to erosion |
| Rows passed (Seeds 42, 1337, 2026) | 5, 5, 5 | 6, 6, 6 | 4, 3, 4 |
| New placeholder dials | 2 bend bearings, dip-slope width, east-upland height | A's dials plus 2 floor widths | Wave size and length |
| Main risk | Erosion has never made a floor (iteration 10: 2%) | The floor is a drawing: it looks right without a process, which is the kind of rule-fitting that stalled direct ridges | Repeat rows fail: a gentle wave keeps sections alike 2-3 km apart |

Rows by option, Seed 42 (C3's range in brackets; **bold** = fails):

| Row | C3 | Current | A | B | C |
|---|---|---|---|---|---|
| anisotropy_100m (2.5-3.8) | 3.0 | **21.5** | **10.1** | **10.9** | **9.1** |
| anisotropy_500m (2.8-14.5) | 8.0 | **41.6** | **25.8** | **23.3** | 13.1 |
| profile_repeat_2000m (0.18-0.79) | 0.48 | **0.80** | 0.56 | 0.65 | **0.82** |
| profile_repeat_3000m (-0.07-0.27) | 0.12 | **0.50** | 0.19 | **0.30** | **0.82** |
| flat_floor_share (0.12-0.28) | 0.25 | **0.02** | **0.06** | **0.10** | **0.06** |
| flat_width_middle_m (209-926) | 700 | **65** | **190** | 321 | **180** |
| flat_width_south_m (885-1118) | 926 | **97** | **181** | **283** | **172** |
| slope_east_deg (2.6-9.1) | 4.0 | **16.6** | 6.3 | 5.7 | 7.3 |
| trunk_angle_deg (18.8-32.7) | 25.2 | **52.8** | **55.2** | **43.3** | **61.5** |
| tributary_bend_deg (9.3-15.3) | 12.7 | **7.8** | **0.1** | 14.0 | **0.4** |
| crest_fall_m_per_km (80-135) | 118 | 94 | 90 | 91 | 94 |
| crest_bend_deg (-24.1-5.9) | -1.8 | 1.3 | 3.0 | 4.0 | 4.4 |

All four bases fail `anisotropy_100m`, the floor rows and `trunk_angle_deg`. Before erosion, a field is smooth along the ridge and has no river, so these fails are expected. Whether erosion fixes them is `unverified`. B's `tributary_bend_deg` pass on Seed 42 is not steady: it fails on Seed 1337 (-3.8).

## Why A first

- **It follows the rock.** A keeps the ridge tied to the forces stack, so the rule "hard layer makes the ridge" still traces to the research. B adds a floor drawn from C3's own numbers. That is the copying the procgen-relief card set out to stop.
- **Its bend is a dial, not noise.** The turn is set by two bearings you can read and change. C's turn depends on the Seed, so a Seed could bend the ridge the wrong way.
- **What A still needs:** the erosion pass has to make the floor. My guess is that needs water entering the Patch at the north and east edges, as the ring survey shows for C3 (about 23 km2 of inflow). That is a second, separate change; it is not part of this choice. If three erosion iterations on A make no floor, B's drawn floor is the fallback.

## Cost of any rebuild

- Rock hardness is looked up by east-west position only (`generator.py`, the `lookup(r.forces, x, ...)` calls), so with a bending ridge the lookup has to follow the bend too, or erosion would see a straight hard layer under a curved ridge.
- `Recipe` defaults to one thrust (`n_thrusts=1`); the new base sets none.
- Sketch code: `Tools/relief/survey_scratch/base_options.py` (throwaway, not the generator). Scores: `Tools/data/relief_out/base_options/scores.json`.

## Question for you

**Which base should the generator rebuild use?**
1. **A, rock-led (recommended):** one hard-layer ridge on a fixed bending line; erosion (plus inflow at the edges, asked separately) makes the floor.
2. **B, shape-led:** A plus a drawn floor that widens south; scores one row higher before erosion.
3. **C, Seed-led:** the bend comes from the Seed.
4. Something else, or a mix.

Nothing has been rebuilt; the generator is unchanged.

**Author's answer (2026-11-19): A.**
