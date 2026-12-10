# The missing landform: a west lowland (west base level)

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

**Summary.**
- The author asked which new landform the west slope needs. The review said "a steep crest shoulder". Measuring before building points to a **bigger, more basic gap**.
- **C3 falls to the same low ground on both sides of the range.** Its lowest ground west of the crest is within 0–20 m of its lowest ground east, in every third.
- **On all four Seeds, the west side stops on a raised floor 74–156 m above the east floor.** That is a step in the model's base, not a missing detail near the crest.
- Cause, in `macro.py`: the range has one base level, the east valley's thalweg. The model's "floor" rises westward from it and then stays flat as a plinth under the crest and the whole west side. The dip slope can fall only onto that plinth.
- So the west side is short (about 220 m of fall in the middle third, against C3's 300) and gentle. The steep top is missing mostly because the drop is missing.
- **The new landform is a west lowland:** low ground west of the range, at about the east valley's height, reached within about 1.0–1.3 km of the crest. A steep top (20–28°, gentler in the south) then follows from the full height.
- It sits at the macro scale (over 250 m), so it is a structure change, not a §2.1 detail form. It needs the author's sign-off as a landform (ARCHITECTURE gate 2).
- It underpins several other algorithms (see the flow-on diagram), so the plan should do it **before** the final import, not after.

## The evidence

![Cross-sections, C3 vs Seed 42](../Visuals/m03-west-base-sections.png)
*Median across-range line per third, lined up on the crest. Black = C3, orange = Seed 42's export, dotted = Seed 42's model floor. In the north the top 800 m of Seed 42's west side follows C3 closely; then C3 keeps falling and Seed 42 flattens on its floor. In the middle and south, the whole west side is too high.*

![Lowest ground west vs east](../Visuals/m03-west-base-lowest.png)
*Lowest ground on each side of the crest, median over each third's lines. C3: −1, −18 and −11 m (west minus east). Seeds: +74 to +156 m. Macro only, with flank ease off (the proposed baseline).*

![Slope near the crest](../Visuals/m03-west-shoulder-slope-map.png)
*Slope bands. C3 has a steep (orange and red) band on the west side of the crest too, most of all in the north and middle. Seed 42's west side is broken into small steep patches on a gentle surface.*

## Today vs proposed

![Schematic, today vs proposed](../Visuals/m03-west-base-schematic.png)
*Schematic, using Seed 42's middle-third heights and C3's slopes. Simplified: one straight line per segment, no gullies or peaks.*

| | Today | Proposed |
|---|---|---|
| Base levels | One: the east thalweg | Two: the east valley and a west lowland at about the same height |
| West of the range | Raised plinth (`floor` = thalweg + apron + converge slope × width) | Low ground; its height is a recipe dial fitted to C3 (C3: 0–20 m below or level with the east floor) |
| West fall from the crest | Crest to plinth: about 270 / 220 / 100 m (N / M / S, Seed 42) | Crest to lowland: C3 is about 450 / 300 / 210 m |
| West slope shape | One concave curve, from 1 − w/wd to the power `dip_slope_power` | Steep top for 0–200 m, then a straight dip slope down to the west foot |

## Flow-on effects (why it must come first)

```mermaid
flowchart TD
  WB["NEW west lowland<br/>(macro.py _structure: floor and relief)"]
  WB -->|"west fall: about 220 m to about 300 m"| DIP["Dip slope steepness<br/>and steep top"]
  WB -->|"floor west of the crest"| GUL["West gullies<br/>(depth capped by height above floor)"]
  WB -->|"slope and height share"| QU["Quilt detail<br/>(scaled by macro slope; picks real tiles by slope)"]
  DIP -->|"20-28 deg band"| ROCK["Rock blocks and roughness<br/>(ramp in at 25-40 deg)"]
  WB -->|"longer fall, more drainage area"| ERO["Erosion and rills<br/>(stream power)"]
  WB -->|"a low basin needs an outlet"| DR["Pit breaching / drainage:<br/>west creek must leave the Patch"]
  DIP --> GATE["Gate Part B, visual audit,<br/>profile bands"]
  WB --> UE["Unreal import<br/>(height range of the 16-bit PNG)"]
  WB --> M06["M06 scatter<br/>(slope and wetness on the west)"]
```

Simplified: only the links read from the code are drawn; the size of each effect is `unverified` until the form runs.

- **Gullies:** their depth is capped by height above `floor` (`macro.py:328`). A lower floor lets them cut deeper on the west.
- **Quilt:** real detail is scaled by macro slope and matched on slope and height share (`quilt.py`, docstring). A steeper, taller west side picks different real tiles.
- **Rocks:** `generator.py` ramps blocks and roughness in over 25–40° (`ROCK_SLOPE_DEG`). A steep top at 25–28° will start to carry some rock.
- **Drainage:** a west lowland lower than its surroundings becomes one large pit unless a creek drains it off the Patch's edge. The generator breaches only 4–6 m pits, so the form must include its own outlet. Whether C3's west lowland drains north or south is `unverified`.
- **Gate and audit:** these change because the shape changes; no frozen measure is edited.

## So what for the Patch
- The feature: low ground on both sides of the range; the west slope falls the full height.
- The rule: `macro.py` gets a second base level for the west, with its height and distance from the crest as dials fitted to C3 (Build notes record the fit). The steep top is then tuned with `dip_slope_power` (in the north, 2.5 already gave 116 m at 300 m against C3's 124) and, if it is still blurred away, a crisp band on the west of the crest.
- `unverified`: what the west lowland is on the ground (a valley, or the start of a plain); whether the steep top appears without extra code once the fall is right.

## Checks run (2026-11-25)
Scripts: `Tools/relief/sketches/west_base_figs.py` (figures 1, 2 and 4); the slope map and lever checks ran from the session scratchpad.
- Lowest ground west vs east (macro, 10 m → 20 m, ease off): C3 −1 / −18 / −11 m; Seeds 42 +156/+117/+84, 101 +129/+102/+74, 202 +145/+120/+100, 303 +141/+124/+86.
- Seed 42 model floor 1 km west of the crest: 496 / 429 / 384 m; lowest west ground: 504 / 442 / 390 m. The west side bottoms out on the floor.
- Seed 42 west drop (100/200/300/600 m), middle third: baseline 21/33/55/93; `dip_slope_power` 2.5 gives 28/48/72/130; blur at 25 m everywhere gives 17/52/82/102; C3 46/97/131/220. North: power 2.5 gives 35/77/116/225 against C3's 41/90/124/213. Neither lever closes the middle or south, because the fall is capped by the floor.
- C3 numbers from this method match the review's Q1 table (300 m: 124/131/108 against 125/133/108).
- Not checked: any build of the new form, the other Seeds' cross-sections, and C3 outside the window.
