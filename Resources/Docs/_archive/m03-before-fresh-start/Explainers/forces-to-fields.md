# Geological forces as fields (picture version)

Facts and sources are in `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--forces-to-fields.md`. Nothing here adds to it.

A **field** is one number or arrow for every spot on the Patch grid. The Grampians were built mainly by a sideways squeeze: slabs of rock were shoved west, stacked and tilted. Hard sandstone and soft mudstone then wore away at different speeds, which gives the ridges. Granite (rock from cooled magma) rose after the squeeze in small bodies and mostly makes low, rounded ground. Nothing significant erupted in the ranges during the squeeze. The land was later lifted (uplift), so rivers cut deeper. The squeeze direction is disputed (east-west in regional summaries, north-west to south-east in one thesis), so the squeeze **bearing** (its compass direction) is a **parameter**: a setting the author controls in an editor data asset, with a default range taken from those two sources. Settings are inputs, not randomness, so the Seed is still the only random source for terrain. An optional magma dome (a creative layer, default off, not seen in the Grampians) is another parameter set.

## Side view (west to east)

Panel A is the real Grampians; panel B is the optional dome.

![Forces in side view](../Visuals/forces-cross-section.svg)

## Plan view (from above)

Panel 1 shows the bearing as a fan, not one arrow; panel 2 shows ridges following it.

![Forces from above](../Visuals/forces-plan-view.svg)

## Parameters you can set

Each parameter is **pinned** (one value, used as is), **value plus range** (the Seed picks inside the range), or **unset** (the Seed picks inside the researched default range; if the research has no range, it cannot run unset until M05 supplies one).

| Parameter | What it changes | Pinned / value plus range / unset |
|---|---|---|
| Squeeze bearing | Squeeze direction, slab slip, ridge trend, dip direction | Pinned, or value plus range. Unset: Seed picks inside the default range, east-west to NW-SE (numeric ends `unmeasured`) |
| Squeeze intensity | Dip angle, ridge spacing | Pinned, or value plus range. Unset: no researched range yet (`unmeasured`) |
| Dome count | How many optional domes | Default 0 (off). Pinned, or value plus range |
| Dome position | Where each dome sits on the Patch | Pinned, or the Seed places it |
| Dome radius | Footprint of the bump | Pinned, or value plus range (`unmeasured`) |
| Dome height | Size of the uplift bump | Pinned, or value plus range (`unmeasured`) |

More candidate parameters are listed in the research doc under "Candidates (the author picks which become real parameters)".

```mermaid
flowchart LR
  A["Editor data asset"] -->|"holds the author's settings"| B["Parameters"]
  B -->|"pinned values pass through; ranged or unset go to the Seed"| C["Seed fills unset or range"]
  C -->|"every value is now settled"| D["Fields"]
  D -->|"read by the uplift, hardness and erosion steps"| E["Terrain pipeline"]
```

## Cause chain

```mermaid
flowchart LR
  A["Sideways squeeze from the east<br/>(~410-400 Ma)"] -->|"so slabs slide west and stack"| B["Stacked, folded, tilted slabs<br/>(hard sandstone + soft mudstone)"]
  B -->|"because soft rock wears faster"| C["North-south ridges: steep east face, gentle west slope"]
  C -->|"so cliffs shed rock"| D["Scree at cliff feet, sand apron beyond"]
  E["Granite rises (~400 Ma), small"] -->|"because granite weathers faster"| F["Low rounded patches"]
  G["Land lifts ~6 Ma"] -->|"so rivers cut deeper"| C
```

## Rock moves where

| Rock | Direction | Mechanism | Timescale |
|---|---|---|---|
| Sandstone/mudstone slabs | West, horizontal | Thrust faulting | Millions of years, ~410-400 Ma |
| Same slabs | Tilt down to west | Stacking and folding | Same |
| Granite magma | Up, then sideways into cracks | Buoyant intrusion | Short on geological scale, ~404-400 Ma |
| Cliff blocks | Down, to scarp foot | Rockfall | Seconds per event, ongoing |
| Sand and gravel | Down and away from range | Streams, sheet wash | Thousands of years |
| Whole land | Up | Regional uplift | Millions of years, ~12-3 Ma |
| Plains sand | East (dunes) | Westerly wind | Last 500,000 years |

## So what for the Patch

Feature to rule: north-south ridges, steep on the east and gentle on the west, become a strike (ridge direction) field and a west dip field feeding the uplift map; the rock-hardness layer makes the cliffs; a small granite mask lowers hardness locally. The ridge pattern rotates with the squeeze bearing, which is author-set. All numbers, including the bearing range, stay `unmeasured` until M05 (Vicmap 10 m DEM).

## Simplified or invented

Angles, layer thickness, heights, ridge spacing and the granite size in both pictures are invented for clarity. The plan view shows the Patch as a plain rectangle with three equal ridges. "Streams run west" is read from the west dip, not from a source that states drainage direction (`unverified`). The fan angles in the plan view are invented; only "east-west to NW-SE" comes from the sources. The dome is a wide, low lens with layers bending over it, after laccolith descriptions seen only as search snippets; its width-to-height ratio is an unverified placeholder. Checked through a render for overlapping text; how it looks is the author's call.
