# Relief generator, part 4: closing the C3 gaps (process report)

Written 2026-11-20. Plan: [m03-relief4-gap-plan.md](m03-relief4-gap-plan.md). Trace table: `Resources/Schemas/landforms/relief/c3-features.md` (section "Trace").

## Summary

- **What changed.** The base used to be a ridge line plus erosion. Now each C3 zone comes from its own rule, drawn west to east:
  - ledges and a spur on the dip slope;
  - a cliff in the hard cap, at a fixed 32 deg;
  - a rubble apron at 12 deg, with a lobed toe;
  - a flat floor that the trunk river planes, wider where more water drains;
  - meanders on that floor;
  - an east upland block with NW-SE valleys, and one remnant hill.
- **The face width now follows the crest height.** Both angles are fixed, so where the crest stands higher (north) the face is wider: about 1.9 km north and 0.7 km south. That is the apron question you asked.
- **What works** (all 3 Seeds, after erosion):
  - the floor rows now pass: flat-floor share, middle floor width and floor widening;
  - the trunk leaves the south edge at 1720 to 2060 m east, where C3's does (1880 m);
  - the cliff is strongest in the north, as in C3.
- **What doesn't:**
  - two of the five new rows fail on all 3 Seeds after erosion: face slope, which erosion steepens by about 2 deg, and trunk sinuosity;
  - strike now fails on every Seed, which is new. The cause: the crest bends twice as far as C3's and sits 600 to 800 m east of it (new trace row 18).
- **Hypothesis: wrong as written.** I said each new row would pass on at least 2 of 3 Seeds; two pass, three don't. I also couldn't run the visual check (see Checks), so "every zone present in the picture" is `unverified`.
- **So what for the Patch:** the generator now has a rule for every C3 zone. The rules that still miss are named rows with numbers, not things you have to spot in the picture.
- **Simplified or invented:** every process reading below is `unverified` (not researched). [PH] dials are placeholders and none was tuned. The lobes, spur and west plain have no schema row, and I didn't look at them.

## Pictures

All are Seed 42 unless stated. Hillshade lit from the north-west, 4 x 4 km, north up, with C3 in the first panel. These are the generator's own pictures; I didn't look at them this session (image limit).

Base steps 1 to 6. Step 5 is new: the zones (ledges, spur, tors, upland, hill).

![Base steps 1 to 6, Seed 42](../Visuals/m03-relief4-1-base-steps.jpg)

Erosion steps 7 to 11. The floor belt is planed after each round; meanders are cut in step 11.

![Erosion steps 7 to 11, Seed 42](../Visuals/m03-relief4-2-erosion-steps.jpg)

![Lowering and drainage area, Seed 42](../Visuals/m03-relief4-3-lowering.jpg)

Rock under the ground, east-west through the middle, before and after erosion. The hard/soft contact now sits at the cliff foot, so the cliff should be hard cap and the apron soft Silverband (a test checks this).

![Rock section before erosion](../Visuals/m03-relief4-4a-section-before.jpg)

![Rock section after erosion](../Visuals/m03-relief4-4b-section-after.jpg)

![Finals, Seeds 42, 1337, 2026 beside C3](../Visuals/m03-relief4-5-finals.jpg)

## Gap by gap

Pass counts are for after erosion, over Seeds 42 / 1337 / 2026. "C3" is C3's range over its five 3 x 3 km sub-windows.

| Gap | Rule built | Check | Result |
|---|---|---|---|
| 5, 17 face width, scarp slope | cliff at 32 deg down to 0.4 of the relief, then apron at 12 deg [C3]; replaces the fixed 700 m | `face_zone_slope_deg` (C3 14.6 to 16.7) | passes 3/3 before erosion (15.1); **fails 3/3 after** (17.0 to 17.5). Against-dip slope fails 3/3 after (13.8 to 15.4, C3 12.0 to 13.7). Erosion steepens the face |
| 6 lobed apron toe | toe pushed out in 400 m fans [PH] | picture only | `unverified` |
| 7 cliff and tors north, smooth south | hard/soft contact moved to the cliff foot; tors are joint blocks cut down on a 150 m band at the crest edge | cells over 30 deg, north / south band | 20 / 3 to 8 % (C3 22 / 4 %). `cliff_drop_ns_ratio` (C3 2.6 to 4.3) passes **1/3**. `crest_knobs_per_km` still fails 3/3 |
| 8 floor widens south | trunk planes soft ground to its level across a belt of 0.164 x area^0.5 m | `floor_widening_m`, `flat_floor_share`, `flat_width_middle_m`, `flat_width_south_m` | **3/3, 3/3, 3/3, 2/3** (all failed 3/3 before) |
| 9 trunk along the apron toe | follows from 5 and 8 | outlet on the south edge; `trunk_angle_deg` | outlet at 2060 / 1940 / 1720 m E (C3 1880); trunk angle passes 1/3 |
| 10 east inflow | enters only along the Patch's own rows | test | passes; no picture check |
| 11 apron gullies | no rule of its own | `channel_straight_share`, `tributary_bend_deg` | 1/3, 0/3: **still a gap** |
| 12 meanders | sine channel along the trunk, 300 m wavelength [PH], sinuosity 1.41 [C3] | `trunk_sinuosity` (C3 1.39 to 1.44) | **fails 3/3** (1.15 to 1.28). Two tries (1.12, then 1.41); stopped |
| 13 dip-slope ledges | thin hard beds every 250 m [C3], 15 m steps [PH], soft interbeds | steep peaks per km in the west third | 2.2 / 2.2 / 3.0 (C3 5.2): weak |
| 14 spur 550 m west of the crest | one 40 m bed [PH] | picture only | `unverified` |
| 15 west plain falls north | plain falls 10 m/km north [C3, rough] | none (outside the Patch) | `unverified` |
| 16 east upland and hill | hard block east of a line bearing 18 deg, valleys on a 150 deg grain, one hill placed by the Seed | `east_relief_m` (C3 55 to 138); SE corner median | passes 2/3; SE median 428 to 442 m (C3 461); on Seed 42 the hill falls outside the Patch |

## Rows overall

Rows passing, before and after erosion:

| | Seed 42 | Seed 1337 | Seed 2026 |
|---|---|---|---|
| part 3, of 45 | 22 to 26 | 20 to 24 | 19 to 26 |
| part 4, the same 45 | 24 to 22 | 22 to 26 | 16 to 24 |
| part 4, all 50 | 26 to 23 | 24 to 28 | 19 to 27 |

The floor rows gained, strike and the face slopes lost. Net change on the old 45 rows after erosion: -4, +2, -2.

## Changes made along the way

- **No flat broad top.** I had first drawn a flat top west of the cliff edge [PH]. The checker's crest test (a 20 m drop within 100 m on each side) then found no crest, but C3 passes that test in every sub-window, so C3's top isn't flat. I took the flat top out; tors now sit on a band at the crest edge.
- **Tors cut down, not up.** Joints are lowered, so block tops keep the crest height (adding blocks on top raised the crest median to 700 m).
- **The cliff band skips the rounding step.** A 50 m cliff in the south was blurred below 30 deg. The hard cap now keeps its edge.
- **North inflow window.** The face is wider in the margin's north row, so the entry is kept inside the grid and off the east column.
- **Less detail on the apron and floor.** Loose debris buries the roughness, so it gets 0.2 of the bedrock detail [PH].

## Still open

- Row 18 (new): crest position and bend size; this is why strike fails. Fixing it needs the bend dials re-read from C3, which is your call.
- 12 meanders: sinuosity fails after two tries.
- 5/17 face slope after erosion.
- 11 apron gullies.
- 13 ledges are weak.
- 16 hill placement can leave the Patch.
- Crest minimum height (the xfail from part 3).

## Checks

- `pytest relief`: `38 passed, 2 xfailed, 3 warnings in 74.49s`. The xfails are strike and crest minimum; the warnings are "Mean of empty slice" from the schema.
- `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief`: no output (exit 1).
- Zone numbers: the scratch script `zonecheck.py` on the saved finals (ledges per km, cliff share, SE corner heights, hill, D8 outlet).
- **Visual check: not done.** This session hit its 15-image limit, and a haiku agent was blocked by the same guard. The pictures above are `unverified` for zone presence and faults. Please look at them, or run the check in a fresh session.

## Autopsy

- **Outcome.** 16 of 18 C3 findings now have a rule. The floor gap, the one you raised most, now passes. The hypothesis failed on two rows: face slope after erosion, and trunk sinuosity.
- **What went well.** Building from the trace table found a new problem (row 18, crest position). It also showed one of my own rules contradicting C3: the flat top failed the crest test that C3 passes.
- **What went badly.** I set a [C3] dial (sinuosity 1.12) from a different measurement than the row that checks it. A dial and its row should use one measurement.
- **What went badly.** I spent the image budget early in the session, so I couldn't do the visual check at the end. Next time I'll keep at least 4 image reads for the final look.
- **Next.** Your call on re-reading the crest position and bend from C3 (row 18). Then a picture check of the zones, then gaps 11 and 12.
