# Why C3's ridge-to-floor zone is wide in the north and thin in the south

Written 2026-11-20, from the author's drawing on C3 (the zone between the crest and the floor, wide north, thin south).

## Summary

- **What the zone is.** The C3 survey (`Resources/Schemas/landforms/relief/c3-features.md`) already splits C3 into five zones going east: dip slope, crest and scarp, **apron**, flat floor, next range. An apron is a sloping skirt of loose rubble below the cliff. The zone you outlined is the scarp plus its apron. The stripes you drew match the apron's short, straight, parallel gullies.
- **What the numbers say.** I measured the crest-to-floor width in ten bands from north to south. Width follows the ridge's height above the floor closely (correlation 0.89). It goes from about 2,000 m wide where the crest stands about 420 m above the floor (north) to about 600 m where it stands about 150 to 180 m above it (south). The average slope across the zone stays at roughly 12 to 20 deg the whole way.
- **The likely geology** (`unverified`, not researched): loose rubble rests at a roughly fixed angle, so a taller cliff sheds more rubble and needs a wider skirt. In the south, the bigger river with its wider floor also trims the apron's toe.
- **What our model gets wrong.** The base draws the scarp at a fixed 700 m width (`scarp_w_m`) all along, so as the crest falls south the face just gets gentler. And nothing builds an apron: erosion moves very little material, and "deposition" was left out in the reshape grill (Q2).
- **So what for the Patch:** the zone's width should come from the ridge's height (a fixed angle), and an apron should come from a rubble step. Both are your call.

![C3 profiles north and south, and zone width against ridge height](../Visuals/m03-apron-width.jpg)

Left: two real C3 east-west profiles. Blue is near the north edge, red near the south; the shading runs from crest to floor. Right: all ten bands. The dots sit between the 12 deg and 18 deg lines (width rising with height), while our model is the flat green line at 700 m. Nothing in the picture is invented. Simplified: each band averages 20 rows (400 m), and "floor" means the first point east of the crest where the slope stays under 5 deg.

## Cause and effect (`unverified` reading, not researched)

```mermaid
flowchart LR
  H[Taller ridge in the north] -->|"so a taller cliff"| C[More rubble falls]
  C -->|"rests at a fixed angle"| A[Wide apron north]
  R[Bigger river south] -->|"so a wider floor"| F[Floor widens south]
  F -->|"trims the toe"| N[Thin apron south]
```

## Candidate reasons

| # | Reason | Evidence in hand | Status |
|---|---|---|---|
| 1 | The zone's width follows the ridge's height, because rubble rests at a roughly fixed angle | C3: correlation 0.89, slope across the zone 12 to 20 deg in every band | measured; the angle-of-rest reading is `unverified` |
| 2 | The apron is loose debris lying on the soft rock, not a layer of the bedrock | c3-features.md: "smooth apron (the sloping skirt of debris below the cliff)"; M02 rock-materials research: scree at cliff feet, sand aprons | survey reading, `unverified` |
| 3 | The river trims the apron's toe where the floor widens (south) | c3-features.md: floor flat width about 700 to 750 m north, about 970 m south; trunk river follows the apron toe | survey reading, `unverified` |
| 4 | The rock itself changes along the ridge (dip angle or Silverband thickness), so the soft band shows wider or thinner | none measured. The approved geometry (Q3) allows "per-block dip varying along strike"; nothing has been built | `unverified`, not measured |

## What this means for the generator

- **Now:** `profile()` in `Tools/relief/generator.py` uses fixed widths, `scarp_w_m` 700 m and `dip_w_m` 1500 m, whatever the crest height. So the ramp looks even from north to south.
- **Possible rules** (none built):
  - set the face by an **angle**, so its width = height above the floor / tan(angle), using C3's roughly 12 to 18 deg as a [C3] number;
  - add an **apron step** that sheds rubble from the scarp and leaves it at a resting angle. That reopens "deposition", which was left out in the reshape grill (Q2), but Q2 also says an omission returns if the Patch window includes it, and C3 does.
