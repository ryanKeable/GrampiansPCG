# A 1 km Patch that keeps C3's forms (2026-12-14)

Visible feature it explains: whether a 1 x 1 km Patch can show the ridge, apron, valley and east mountains, at what height and steepness.

The author's words (2026-12-14): "after playing the walkable level, 4x4km is too massive to effectively iterate over for a Demo, I am happy to drop this down to a 1km x 1km patch that condenses the overall shape of c3 or the seeds into (riddhe, apron, valley, east mountains) but keeps the fidelity of what remains."

Pictures (made by the scripts beside them, from the 10 m Vicmap DEM; sketches, not built methods):
- `Tools/c3patch/out/km1/c3_profile.png`: C3 plus 8 km east, with four east-west profiles.
- `Tools/c3patch/out/km1/squeeze_sketch.png`: C3's north kilometre squeezed five ways.
- `Tools/c3patch/out/km1/south_sketch.png`: C3's south kilometre squeezed 2.5x.
- `Tools/c3patch/out/km1/real_km_scan.png`: the real 1 km windows that hold all four zones.

## Q1. How wide are the four zones in real ground?
Measured on C3's north kilometre (DEM rows 3600-3700), metres east of C3's west edge:
- ridge crest at 1.3 km (910 m high); the east face drops to about 560 m by 1.7 km;
- apron from 1.7 to 3.0 km, falling to about 370 m;
- valley floor 3.0 to 3.7 km (about 370 m);
- east mountains: the rise starts at about 4 km, inside C3 only as a foot; the range tops out at 1000-1160 m 7-9 km east of C3's west edge. Which range this is: `unverified` (Mount William, 1167 m, is a guess from its height).
- C3's south kilometre is much lower: crest 480 m, floor 320 m, crest to floor about 0.6 km.
So ridge to east-mountain top spans about 7 km; ridge to the start of the east rise about 3 km.

## Q2. Is there a real 1 km square that already holds all four?
Scan of the whole 50 x 50 km DEM clip, 1 km windows every 250 m (`scan.py`): crest in the west third, a falling apron, a flat low floor in the middle, rising ground at the east edge. 4 windows pass; their crests stand 90-150 m over their floors and none reads like C3 (`real_km_scan.png`). The test is the builder's own heuristic and could be too strict.
- So what: a plain real crop can't carry C3's forms at C3's size.

## Q3. What are the usual ways to shrink a picture or terrain but keep its features?
- **Uniform resample:** shrink every axis or one axis. Loses detail or distorts slope.
- **Seam carving** (Avidan and Shamir 2007, "Seam carving for content-aware image resizing"): remove the least busy lines first, so busy features survive. Applied to DEMs by Yang et al. 2014 (IJEECS 12(5), https://ijeecs.iaescore.com/index.php/IJEECS/article/download/3474/1708; read from the search summary only, not the paper). A 2010 retargeting study ranked seam carving low among eight image methods (Wikipedia summary, https://en.wikipedia.org/wiki/Seam_carving; primary study not read).
- **Quilting / splicing real pieces** (Efros and Freeman 2001), joined on a least-mismatch cut and levelled in the gradient domain: what `Tools/c3patch/c3patch.py` already does north-south. Here it would run east-west, one real strip per zone.

## Q4. What happens when each is tried on C3's north kilometre?
From `squeeze_sketch.png` (source 0.4-6.4 km east, crop to 1 km, 10 m cells). Real ground there: 95th-percentile east-west slope 34 degrees.

| Sketch | Ridge over floor | Steep slopes (95th pct) | What it looks like |
|---|---|---|---|
| 1 Uniform squeeze, heights kept | 550 m | 75 deg | walls; detail smeared north-south |
| 2 Miniature, heights squeezed too | 92 m | 31 deg | gentle hills, no drama |
| 3 Seam carve, heights kept | 550 m | 77 deg | busy detail kept; valley a trench; jagged seams |
| 4a Splice, slopes kept | 314 m | 41 deg | ridge sinks; floor never gets low |
| 4b Splice, heights kept | 552 m | 72 deg | straight walls at each join |

South kilometre squeezed 2.5x, heights kept (`south_sketch.png`): ridge 160 m over the floor, 52 degrees at the 95th percentile.

## So what for the Patch
- Real C3 puts about 540 m of drop between crest and floor over about 1.7 km. In 1 km, something gives: the heights (lower ridge), the steepness (walls), or how much of the range shows (east mountains as a foot only).
- The squeeze gets smaller where the ridge is lower (C3's south kilometre: 2.5x, not 6x).
- 1 km at 10 m cells is 100 x 100 points. Finer detail needs either finer data or made detail. Vicmap has a 1 m DEM from LiDAR; a "2021-22 DTV LiDAR - Grampians" survey exists, but whether its tiles cover C3 is `unverified`, and the 1 m DEM is under licensed use (terms not read). Sources: https://metashare.maps.vic.gov.au/geonetwork/srv/api/records/97b599d1-cd54-55b2-8197-2939a060eabe, https://land.vic.gov.au/maps-and-spatial/spatial-data/vicmap-catalogue/vicmap-elevation/1m-dem.

## Q5. Is there 1 m LiDAR over C3 to train a generator on?
Checked 2026-12-14 on the Vicmap Elevation 1m DEM footprints layer (WFS `open-data-platform:vicmap_elevation_1m_dem_footprints`, layer_update 20250610; the footprints layer itself is CC BY 4.0):
- No tile over C3 (lon 142.485-142.53 E, lat 37.315-37.352 S) or the east range to 142.62 E.
- Nearest tiles: Dunkeld 2016 (bbox 142.30-142.37 E, 37.59-37.68 S; the south end of the ranges, what it covers inside that box is unchecked), Glenthompson 2016, Hamilton 2022. All "Licensed"; the only "Open" tile nearby is Ararat 2019.
- The "2021-22 DTV LiDAR - Grampians" survey exists (metadata record 97b599d1-...; project code cep15e-2021-22_dtv_lidar_grampians). Its purpose is a statewide 1 m bare-earth DEM. The record as read shows no extent, licence, cost or download route; it is not in the footprints layer above. Contact listed: DTP Coordinated Imagery Program.
- ELVIS (Geoscience Australia's download portal) was not checked: its index query returned nothing to a script.
- So what: 1 m ground over C3 is `unverified`; if the 2021-22 survey covers it, getting it means asking DTP or checking ELVIS by hand, and its licence must be read before use (research-only is allowed for this project, recorded per use).
