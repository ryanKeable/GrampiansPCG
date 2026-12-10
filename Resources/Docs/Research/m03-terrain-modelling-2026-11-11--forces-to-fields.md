# Geological forces as fields

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Research for card `m03-terrain-modelling-2026-11-11--forces-to-fields`. Written 2026-11-13. Builds on `m02-research-phase-2026-11-11--grampians-geology.md` (called M02-geo here). Picture version comes later in `Resources/Docs/Explainers/forces-to-fields.md`.

## Summary

- A **field** here means one number or one arrow for every spot on the Patch's 4x4 km grid (for example "which way does the rock dip here").
- The Grampians were made mainly by a **sideways squeeze**: slabs of rock were shoved west, stacked like cards, and tilted. Hard sandstone and soft mudstone then wore away at different speeds. That is the whole spine of the terrain.
- **Magma is a small side story.** Granite rose about 400 Ma (millions of years ago), after the squeeze, in bodies too small to build mountains. Its effect on the Patch is low, rounded ground where the granite is.
- **Nothing significant erupted during the squeeze.** The old volcanic rocks (about 500 Ma) and the young basalt (a few Ma) sit beside the ranges, not in them.
- The "domes" (Wonderland, Mt Difficult) are **folds from the squeeze**, not bulges from magma.
- **Sources disagree on the squeeze direction.** Regional summaries say east-west; one thesis summarising the Grampians survey says north-west to south-east. So the compass bearing is a **default range** (about E-W to NW-SE), not a fixed fact.
- **The author sets parameters** (squeeze bearing and intensity, optional magma domes, more to come) in an editor data asset. Each is pinned, or "value plus range" where the Seed picks inside the range. Settings are inputs, not randomness. Domes are a creative layer, default off, "not seen in the Grampians".
- Few numbers are cited. Dip is "less than 45 degrees west" in general, with one 60 degrees west reading and some near-vertical blocks. Everything else is `unmeasured` and should come from the Vicmap 10 m DEM (CC BY 4.0, M05).
- Proposed axes: north = +X, east = +Y, up = +Z. West tilt is then toward -Y (at the default bearing).
- For the Patch: the fields feed the first two M03 pipeline steps (uplift/tilt map and rock-hardness layer). Granite and outwash are small add-ons.

```mermaid
flowchart LR
  A["Sideways squeeze from the east<br/>(~410-400 Ma)"] -->|"so slabs slide west and stack"| B["Stacked, folded, tilted slabs<br/>(hard sandstone + soft mudstone)"]
  B -->|"because soft rock wears faster"| C["North-south ridges: steep east face, gentle west slope"]
  C -->|"so cliffs shed rock"| D["Scree at cliff feet, sand apron beyond"]
  E["Granite rises (~400 Ma), small"] -->|"because granite weathers faster"| F["Low rounded patches"]
  G["Land lifts ~6 Ma, 120-250 m regionally"] -->|"so rivers cut deeper"| C
```

Simplified: ages are rounded and the squeeze direction is the disputed part (see Open questions).

## The three questions

### 1. What does rising magma push, and in which directions?

- Textbook: hot magma is lighter than the rock around it, so it pushes **up and outward**, and can lift its roof (dome it) or crack it open as sheets (dykes) that open at right angles to the direction the crust is squeezed least. See the short section below.
- In the Grampians this effect is **small and local**. The granite (Victoria Valley granite, Mafeking granodiorite, about 404-403 Ma) came after the folding and is "not large enough to create their own mountains" [V1, pointer only]. A survey summary lists the Mafeking Granodiorite and Epacris Hills Granite as mapped bodies [T], and a journal-abstract search result dates Mafeking and Mirranatwa at about 404 and 403 Ma [S1].
- Effect on the land is **lowering**, not lifting: granite rots faster than sandstone, so its ground is low and rolling [V1][B]. Dykes and sills (sheets of cooled magma in cracks) weather into ledges and crumbly ground [T].
- Doming by magma does **not** apply here. The domes in the ranges are squeeze folds [V1].

### 2. What does the tectonic squeeze do, and what erupts?

- The squeeze was horizontal. Layers were broken by thrust faults (low-angle cracks where one slab rides over another), stacked, then folded [T][G]. The stack thickened the pile; the foreland thrust-and-fold belt is dated Late Silurian to Early Devonian, about 410-400 Ma [G][S2].
- Direction of squeeze: regional summary says east-west [G]; the Grampians thesis, citing Cayley and Taylor 1997, says north-west / south-east [T]. Which way the slabs moved (west) comes from M02-geo [D] and the video [V1], not from an open source I could read. `unverified`.
- **Nothing significant erupted during the squeeze.** The Stavely volcanics (~500 Ma) are older and lie beside the ranges; the Newer Volcanics basalt is millions of years younger and lies on the plains [B][T]. Textbook squeezes can feed volcanic arcs, but that does not apply to the Grampians pile.

### 3. Which rock moves which way, and why?

- **Slabs of sandstone and mudstone (deep, ~400 Ma):** pushed west along thrusts because the squeeze came from the east [D][V1]. They ended up tilted down to the west.
- **Granite magma:** moved up and into cracks, then stopped and cooled underground [B][C].
- **Eroded rock (now):** moves down and out. Cliff rock falls to the foot of the east scarps as scree; streams carry sand off the dip slope; sand spreads as an apron [A][B][T].
- **Whole land surface (~6 Ma):** lifted up about 120 m regionally (up to about 250 m on the Western Highlands axis), so rivers cut deeper [R1][S3].

## Force table

| Force | Direction | Rock moved | Why | When | Source |
|---|---|---|---|---|---|
| West-directed thrust squeeze | Horizontal; slabs go west (squeeze axis E-W or NW-SE, disputed) | Sandstone and mudstone slabs | Plate-margin compression from the east | ~410-400 Ma | [G][T][D]; west direction [V1] pointer |
| Folding and doming by squeeze | Up and sideways; fold axes roughly N-S | Same slabs, bent into arches/synclines | Layers buckle under the same squeeze; hard sandstone flexes, mudstone smears | ~410-400 Ma | [T] (Wartook Syncline axis NW to NE), [V1] domes |
| Granite intrusion | Up and outward, into cracks | Magma, then crystalline granite; country rock nudged aside | Light hot magma rises after the squeeze relaxes | ~404-400 Ma | [S1][B][V1] |
| Uplift of the land | Up (no sideways part) | Whole region incl. plains | Regional lift; cause not settled (a mantle/magma link is argued for the volcanic province) | ~12-6 Ma, then Pliocene-Quaternary | [R1][S3] |
| Differential erosion | Down and out (water, gravity) | Soft mudstone and granite first; hard sandstone last | Different resistance to weathering | ~400 Ma to now | [T][B][A] |
| Outwash and scree | Down the slope, away from the range | Loose sand, gravel, cliff blocks | Gravity and streams | Now (Holocene) | [A][T] |

## Field table

All fields live on the Patch grid. "Unmeasured" values are filled in M05 from the Vicmap 10 m elevation model (CC BY 4.0) unless stated.

| Field | From force | Shape | Units | Value |
|---|---|---|---|---|
| Squeeze azimuth | Thrust squeeze | One direction (constant over the Patch) | degrees clockwise from north | `unmeasured`. Sources conflict (E-W vs NW-SE), so the default is a range; author parameter (see Parameters) |
| Slab slip direction | Thrust squeeze | Vector per fault block | degrees | "West" qualitatively [D][V1]; number `unmeasured` |
| Strike (ridge line direction) | Thrust + fold | Scalar per block | degrees | Range strike ~015 degrees at one site [T]; one reading strike 340 [S4]. Rest `unmeasured`; measure from the DEM |
| Dip angle | Tilt | Scalar per fault block | degrees from horizontal | General: under 45 [T][S4]; one reading 60 west [S4] (location unchecked); low-dip areas and near-vertical hogbacks exist [S4][V1]. Per-block `unmeasured` |
| Dip direction | Tilt | Scalar per block (compass) | degrees | West (270 area; 340 strike with west dip implies ~250) [T][S4]; per block `unmeasured` |
| Fold axis trend and plunge | Folding | Vector per fold | degrees | Wartook Syncline: sinuous, NW to NE heading south, gentle south plunge [T]. Others `unmeasured` |
| Rock hardness | Differential erosion | Scalar per rock type, relative scale only | rank | Order from sources: quartz sandstone hardest; mudstone/siltstone soft; granite weaker than sandstone [B][V1]; basalt rots to clay [B]. No numbers exist; ranking is a placeholder |
| Granite footprint | Granite | Mask (inside / outside) | yes/no | Mapped bodies exist (Mafeking, Victoria Valley, Epacris Hills) [T][S1]; Patch outline `unmeasured` (needs geology map, M05) |
| Uplift amount | Land uplift | Scalar | metres | 120 m regional; up to ~250 m on the axis [R1][S3]; at the Patch `unmeasured` |
| Erosion rate | Differential erosion | Scalar per rock type | metres per year | `unmeasured`; tune against the DEM (M05) |
| Scree / outwash zone | Outwash | Mask + slope cap | yes/no; percent | Outwash gradient up to ~5% [A]; fan thickness 20-50 m [B]; scree at scarp feet [T]. Zone widths `unmeasured` |

Not fields: eruption and magma pressure. Nothing erupted in the ranges, and no source gives a pressure; both are left out on purpose.

One optional creative field, not in the Grampians: **dome uplift bump** (metres, scalar, from the dome parameters below). Shape source [D1]; numbers `unmeasured` for the Patch.

## Parameters (author-set)

The author can steer the terrain through **parameters**. Squeeze bearing, squeeze intensity and magma doming are the two examples the author named; more will follow, so this is a scheme, not a fixed list.

### How a parameter works (one scheme)

Every parameter is one row with these columns:

| Column | Meaning |
|---|---|
| Name | What the author sees in the data asset |
| Group | The geological process it belongs to |
| Type / units | e.g. degrees, metres, count, 0-1 |
| Default | From the research, or `unmeasured`. Never invented |
| Mode | Pinned, value plus range, or unset |
| Drives | The field (from the field table) it changes |
| Read by | The pipeline step that uses it |

Rules, stated once; new parameters follow the same row format:
- **Pinned:** one value, used as is. The Seed does not touch it.
- **Value plus range:** the author gives a value and a range (for example 90 plus or minus 20); the Seed picks a number inside the range.
- **Unset:** the Seed picks inside the **researched default range**. If the research has no range (`unmeasured`), the parameter cannot run unset until M05 supplies one. Open question.
- **Inputs, not randomness:** the author's settings are inputs, like the Seed itself. The only random source for terrain is still the Seed, so the Scope / CLAUDE.md rule holds. Same Seed plus same settings is the intended same input.
- **Where set:** an editor data asset. The Must-tier HUD stays seed entry plus quit; HUD sliders are a Nice-tier item.

### The two named examples

| Name | Group | Type / units | Default | Mode | What the Seed does | Drives | Read by |
|---|---|---|---|---|---|---|---|
| Squeeze bearing | Thrust squeeze | Compass degrees clockwise from north | Range between east-west and north-west to south-east (sources conflict [G][T]); the numeric range and which NW-SE end are `unmeasured` | Pinned, or value plus range | Picks inside the range when ranged or unset | Shortening vector, slab slip direction, ridge trend, dip direction | Step 1 (uplift map), 5 (gully orientation) |
| Squeeze intensity | Thrust squeeze | 0-1 (relative) | `unmeasured`; dip "under 45 degrees" is a cap hint [T][S4] | Pinned, or value plus range | Picks inside the range | Dip angle, ridge spacing (stronger squeeze: steeper dip, closer ridges, `unverified` as a rule) | Steps 1, 2 |
| Dome count | Magma doming (creative) | Whole number | 0 (off). Not seen in the Grampians | Pinned, or value plus range | Picks count; positions inside the Patch | Uplift bump, granite-exposure mask | Steps 1, 2 |
| Dome position | Magma doming (creative) | Patch x, y | None (off) | Pinned, or Seed places | Places each dome unless pinned | Where the bump sits | Step 1 |
| Dome radius | Magma doming (creative) | Metres | `unmeasured` | Pinned, or value plus range | Picks inside range | Footprint of bump, tilt change ring | Steps 1, 2 |
| Dome height | Magma doming (creative) | Metres | `unmeasured` | Pinned, or value plus range | Picks inside range | Uplift bump, dip change around it | Step 1 |

Dome controls are a **creative layer, default off, labelled "not seen in the Grampians"**. A dome adds three things: an uplift bump, a change in dip around it (layers tilt away from the centre), and a mask where the granite core shows through the worn-off top.

### Worked example (plain words)

- Bearing **pinned at 90 degrees**: the squeeze is exactly east-west. Ridges run north-south, slabs tilt down to the west. Every run uses this.
- Bearing **90 plus or minus 20**: the Seed picks, say, 74. The squeeze comes from a little north of east. Ridges swing to follow it, and the tilt direction swings with them.
- Bearing **unset**: the Seed picks inside the default range from the sources, not anywhere on the compass.

### How the bearing rotates the coordinate convention

- The N=+X, E=+Y, up=+Z proposal **stays**. It fixes the world axes, not the geology.
- Ridge trend and tilt direction are **functions of the bearing**: the ridges run at right angles to the squeeze, and the slabs tilt down toward the side the slabs moved to.
- At the default (squeeze from the east, bearing 90, ridges north-south) this gives the old picture: ridges along +X, tilt toward -Y. Rotate the bearing and the whole ridge pattern rotates with it.
- Because a compass bearing equals Unreal yaw (checked in Rotator.h, see below), the bearing can be applied as a rotation of the ridge pattern around Z without a separate conversion.

### Candidates (the author picks which become real parameters)

Derived from the field table. Not all will be built. Defaults are `unmeasured` unless a source gives one. Terrain-shaping only (no vegetation or lighting). The two bold groups are the ones the author named.

| Group | Candidate parameter | Type / units | Default | Drives | Read by |
|---|---|---|---|---|---|
| **Thrust squeeze** | **Squeeze bearing** | degrees | range E-W to NW-SE | squeeze azimuth, slip, strike, dip direction | 1, 5 |
| **Thrust squeeze** | **Squeeze intensity** | 0-1 | `unmeasured` | dip angle, ridge spacing | 1, 2 |
| Tilt | Dip spread between blocks | degrees | general "under 45" [T][S4] | dip angle per block | 1 |
| Tilt | Share of near-vertical hogback blocks | 0-1 | `unmeasured` (such blocks exist [S4][V1]) | dip angle per block | 1 |
| Faulting | Fault / notch frequency | per km | `unmeasured` | fault blocks, slab slip | 1 |
| Land uplift | Uplift amount | metres | 120 regional, to ~250 on the axis [R1][S3]; Patch `unmeasured` | uplift amount | 1, 3 |
| Rock hardness | Hard-vs-soft erodibility ratio | ratio | `unmeasured` (ranking only) | rock hardness | 2, 3 |
| Rock hardness | Layer thickness (hard and soft bands) | metres | `unmeasured` | rock hardness, ridge width | 2 |
| Granite | Footprint size | metres or area | `unmeasured` | granite footprint | 2 |
| Granite | Count | whole number | `unmeasured` | granite footprint | 2 |
| **Magma doming (creative)** | **Dome count, position, radius, height** | as above | off | uplift bump, dip change, granite mask | 1, 2 |
| Erosion | Erosion strength | metres per year | `unmeasured` | erosion rate | 3 |
| Outwash and scree | Outwash gradient cap | percent | up to ~5% [A] | scree / outwash zone | 4 |
| Outwash and scree | Scree amount | 0-1 | `unmeasured` | scree / outwash zone | 4, 7 |

### Dome shape source (the cited shape for the dome field)

- A **laccolith** is a lens-shaped body of magma that pushes up its roof layers into a dome while staying parallel to the layers. It is the closest real model for "magma doming".
- Real source [D1]: Jackson and Pollard, Henry Mountains laccoliths (Utah), via USGS Bulletin 2158 chapters (B2158-8, "Processes of Laccolithic Emplacement in the Southern Henry Mountains"; B2158-10) and Pollard and Johnson 1973 (*Tectonophysics* 18). Only search-result summaries were read; the USGS pages returned 403.
- Numbers seen in summaries: roof rock 3 to 4 km thick; large bodies about 14 km across; thickness about 200 m for the equilibrium form (Pollard and Johnson 1973); sills up to about 10 m. These give a height-to-width ratio of roughly 0.015 for the largest body (my arithmetic, not a stated source number). Another model gives T/D below about 0.02 for shallow thin-plate laccoliths, and a trapdoor example (Pampa Amarilla) about 0.13. All `unverified` (snippets only).
- Shape in words: a flat-topped or gently domed lens, much wider than tall; the roof layers **bend** over it and tilt away from the centre, and may crack at the edges [Pollard and Johnson 1973 abstract, snippet].
- Use for the dome field: a wide, low bump (height small against radius) with dip tilting outward around it. The numeric ratio is a placeholder range until a primary source is read.
- Licence: USGS publications are normally US-government works in the public domain, but the pages were not readable and Tectonophysics is publisher-copyright. Treat as `unverified`; facts only, nothing copied.
- McCaffrey and Petford were searched for and not found. Gap: no open, fully read source gives a dome shape. Open question.

## Textbook, small here: magma forces

Generic, from standard geology, not a Grampians measurement (`unverified` here, no source fetched):
- A rising magma body pushes **up and out**; the roof rock can arch over it.
- A dyke opens **perpendicular to the least compressive stress**, so dykes line up with the squeeze axis. The Grampians area has dykes in north- to north-west-trending zones [S1] and felsic dykes on the Halls Gap eastern flank [T].
- Size of effect here: bodies named above, small compared with the ~85-90 km sandstone ridge system [B]. Footprint `unmeasured`. Do not add a lift field for them.

## Coordinate convention (proposal)

| Real direction | Proposed Unreal axis | Note |
|---|---|---|
| North | +X (forward) | Ridges run along X |
| East | +Y (right) | Steep scarp faces +Y |
| West | -Y | Slabs tilt down toward -Y; dip direction 270 |
| Up | +Z | Uplift and height |

- Why this choice: Unreal is left-handed and Z-up, so +X forward and +Y right looks from above like a map with north up and east right. A compass bearing then equals yaw, which Unreal measures clockwise as seen from above (checked in `Engine/Source/Runtime/Core/Public/Math/Rotator.h`, UE 5.8 install).
- Units: 1 Unreal unit = 1 cm (`WorldSettings.h` line 61, UE 5.8 install). The Patch is 400,000 x 400,000 units.
- Left-handed, +X forward, +Y right: stated in Epic's docs via search result; I did not read the 5.8 install's own text for those exact axis words. `unverified` in the install. A search result also reports Epic moving some products to a right-handed system; for UE 5.8 this is `unverified`.
- Whether the real Patch has any north offset is not decided. It is a placeholder: "north = +X" is a project choice, not an Unreal rule.

## Rock moves where

| Rock | Direction | Mechanism | Timescale |
|---|---|---|---|
| Sandstone/mudstone slabs | West, horizontal | Thrust faulting | Millions of years, ~410-400 Ma |
| Same slabs | Tilt down to west | Stacking and folding | Same |
| Granite magma | Up, then sideways into cracks | Buoyant intrusion | Short on geological scale, ~404-400 Ma |
| Cliff blocks | Down, to scarp foot | Rockfall | Seconds per event, ongoing |
| Sand and gravel | Down and away from range | Streams, sheet wash | Thousands of years |
| Whole land | Up | Regional uplift | Millions of years, ~12-3 Ma |
| Plains sand | East (dunes) | Westerly wind [B] | Last 500,000 years |

## How the fields feed the candidate M03 pipeline

Steps are numbered as in `m02-research-phase-2026-11-11--terrain-generation-techniques.md` ("Candidate M03 pipeline").

| Pipeline step | Fields it uses |
|---|---|
| 1. Seed makes the uplift map (range direction, spacing, heights) | Strike, dip angle, dip direction, uplift amount, squeeze azimuth. **Parameters read:** squeeze bearing, squeeze intensity, dome count/position/radius/height, uplift amount, dip spread, fault frequency |
| 2. Rock-hardness layer so cliffs form | Rock hardness, granite footprint (low-hardness patch), dip per block. **Parameters read:** squeeze intensity, dome radius/height (granite-exposure mask), erodibility ratio, layer thickness, granite size and count |
| 3. Stream power on a coarse grid | Uplift amount, erosion rate, rock hardness. **Parameters read:** uplift amount, erosion strength |
| 4. Thermal erosion | Scree/outwash zone (slope cap, ~5% apron). **Parameters read:** outwash gradient cap, scree amount |
| 5. Upsample + erosion filter | Dip direction (gully orientation); hardness for detail. **Parameters read:** squeeze bearing |
| 6. Write heights to Mesh Terrain | Final height field (consumes all of the above indirectly) |
| 7. Export slope and flow for scatter | Scree/outwash mask, rock type |

## Open questions (placeholders, none guessed)

- Squeeze bearing default range: E-W (regional [G]) to NW-SE (thesis citing Cayley and Taylor [T]). Not a blocker now (it is the default range), but the numeric ends need GSV Report 107, not read.
- Which candidate parameters become real ones? The author picks (Candidates table).
- Unset parameters with no researched range (`unmeasured`) cannot run until M05 supplies a range, or the author pins them. Which parameters need a default range first?
- Dome shape: no fully read open source; the height-to-width ratio is a placeholder. Find a primary laccolith paper (USGS B2158 page was blocked; McCaffrey and Petford not found).
- Does a pinned parameter ever need a "locked even when the Seed changes" label in the data asset?
- Which way did the slabs move, and is "west" the right one for this block? Open source needed.
- Per-block dip angle and strike: which blocks does the Patch contain? Needs the Patch location and the DEM.
- Do plutons or dykes fall inside the Patch? Needs the Patch location and a geology map.
- How much of the ~120-250 m Pliocene-Quaternary uplift applies at the Patch, and does the author want any uplift field at all if the Patch is only a few km wide?
- Do the old volcanics or the basalt edge fall inside the Patch? Unknown until the location is chosen.
- Is a relative hardness ranking enough, or does the stream power step need real erodibility numbers?
- Whether north = +X is acceptable to the author.

---

## Detail

### Sources and licences

Continues the M02-geo IDs (A, B, C, D, H=V1). New IDs below.

| ID | Source | Kind | Licence / status |
|---|---|---|---|
| A, B, C, D | As in M02-geo | Government surveys, club report | Not stated; see M02-geo. Facts only |
| V1 | OzGeology, "How Rivers Became Mountains: The Grampians" (M02-geo [H]) | YouTube video | Standard YouTube licence presumed. **Pointer only**, cannot back a rule |
| T | Cameron, J.G. 2013, "Landslide mapping and processes in the Grampians, Victoria", Univ. of Ballarat honours thesis (`cerdi.edu.au/resources/Landslide_Mapping_and_Processes_in_the_Grampians_Victoria_James_Cameron.pdf`). Read in full for the structure chapter via text extraction. Secondary summary of Cayley and Taylor 1997 (GSV Report 107), not the original | Honours thesis | Licence not stated, `unverified`. Facts only, nothing copied |
| G | GSA Victoria, "Victorian geology" page (`gsavic.org/vic-geology.html`) | Geological Society page | Not stated, `unverified`. Quoted E-W shortening, N-S thrust grain, Late Silurian thrust-and-fold belt, Devonian granites |
| S1 | Search result summary of an Australian Journal of Earth Sciences paper on Devonian plutons (Mafeking 404 Ma, Mirranatwa 403 Ma; two-interval post-tectonic magmatism; dykes in N to NW zones) and a 2025 paper on central Victoria batholiths (doi 10.1080/08120099.2025.2505030). Full text blocked (403) | Peer-reviewed | Publisher copyright. Abstract-level only, `unverified` |
| S2 | Search results for Cayley and Taylor 1997 / Miller et al. 2001 (Variable hangingwall palaeotransport..., Aust. J. Earth Sci. 48(6)): Bindian Orogeny, foreland thrust-and-fold belt, Moyston Fault. Full text blocked | Peer-reviewed | Publisher copyright, `unverified` |
| S3 | Search result for Nature Scientific Reports 2023, Newer Volcanics Province magnetotelluric paper (`nature.com/articles/s41598-023-32403-z`); uplift >120 m up to ~240 m. Snippet only | Peer-reviewed | Scientific Reports is normally CC BY 4.0, not checked for this paper, `unverified` |
| S4 | Search result summaries for VIMP Report 4 (60 west dip, strike 340), landslide study (dip under 45) and "Geological history of Victoria" chapter | Government report / chapter | Licence not stated, `unverified`. Dip 60 west location not checked |
| R1 | Search result for CRC LEME Open File Report 235 and Wallace et al. 2005 (Late Neogene strandlines) for 250 m max uplift; Quinn 1997 via "Geological history of Victoria" for 120 m Dundas Tableland | Report / chapter | Licence not stated, `unverified` |
| D1 | Jackson and Pollard, Henry Mountains laccoliths, USGS Bulletin 2158 chapters B2158-8 and B2158-10 (`pubs.usgs.gov/bul/b2158/`); Pollard and Johnson 1973, "Mechanics of growth of some laccolithic intrusions in the Henry Mountains, Utah, II", *Tectonophysics* 18:311. Search-result snippets only; pages 403 | USGS report; journal paper | USGS works are normally US public domain, not confirmed for these pages, `unverified`. Tectonophysics is publisher copyright. Facts only |
| E1 | UE 5.8 install headers `Rotator.h`, `WorldSettings.h` (`c:\Program Files\UE_5.8\Engine\Source\Runtime\...`) | Engine source | Epic EULA; read locally for axis facts only |
| E2 | Epic, "Coordinate System and Spaces in Unreal Engine" (`dev.epicgames.com`), seen via search snippet only | Docs | Epic docs terms; this site documents the latest release, not necessarily 5.8, `unverified` |

### Conflicts

- **Squeeze direction.** E-W [G] against NW-SE [T] against a fragment saying NE-SW shortening and top-to-the-southwest transport in the Tabberabberan, which may relate to other terranes [S2]. The video says squeezed from the east and moved west [V1]. Not settled. This is now handled as the **default range** of the squeeze bearing parameter, not a blocker; the author can pin or range it.
- **Timing of folding.** Late Silurian start [G]; Bindian Orogeny [S2]; 410-400 Ma [V1][D]; Tabberabberan (385-380 Ma) is Middle Devonian [G]. These are different named events. I treat the Grampians thrust belt as about 410-400 Ma and stop there.
- **Granite after the folding.** The thesis says the Epacris Hills Granite intrudes the Grampians Group [S1], consistent with the video. Dyke emplacement along thrusts [T] also agrees: porphyry dykes used the broken zones.
- **Uplift age.** M02-geo [D] says about 200 m at about 6 Ma; the chapter [R1] says 120 m (Pliocene shoreline) with a larger Late Miocene event at 8-6 Ma. I keep both and treat the number as a range.
- **Magma and uplift.** The 2023 paper [S3] argues part of the regional uplift is due to magma in the mantle under the Newer Volcanics province. That is a regional, young effect, not a Grampians granite effect, and I did not read it. `unverified`.

### What I did not verify

- Any value from Cayley and Taylor 1997 or GSV Report 107 directly (both unread). Squeeze azimuth, per-block dip, and fold trends are therefore not primary-sourced.
- The 60 degrees west dip location and that "strike 340" refers to the Grampians.
- The Epic doc wording for +Y right and left-handed; 5.8 behaviour of any recent coordinate change.
- Licences of all fetched or snippet sources except the Epic EULA headers.
- That dykes align with the squeeze axis at the Patch (textbook only).
- Granite size: no area or volume number found. `unmeasured`.
- Cause chain claims such as "granite rots faster than sandstone" rest on [V1] and the thesis's local dyke observation; no open measurement.
