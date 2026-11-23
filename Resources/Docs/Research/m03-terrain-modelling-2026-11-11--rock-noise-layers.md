# Can layered noise place hard and weak rock better? Two options tested

Research card: `m03-terrain-modelling-2026-11-11` (hardness map). Written 2026-11-20, Seed 42 only. Follows the explainer the author accepted, `Resources/Docs/Explainers/m03-rock-placement-noise.md`. Method: sources I could open are marked as read; the rest are `unverified`. Numbers below are scratch runs (scripts in the session scratchpad, not in the repo), not tuned.

## Summary

- **Option 1 (rock thickness drifting along the ridge) adds nothing you would see, on top of the cliff-share drift already agreed.** Today the generator slides the rock so the hard/soft contact (where hard sandstone meets soft Silverband) always sits at the cliff foot (`cap_shift`). So when cliff share drifts 0.27-0.61, the contact drifts with it for free. Thickness and cliff share are the same noise under two names.
- **Cut loose from the cliff (contact allowed above or below the foot), it still barely shows.** I drifted the contact by a noise 5 to 21 m (standard deviation) up and down. After the erosion pass, the cliff-face width variation went 0.157 to 0.154 (ours) and about 3 % of cells moved more than 5 m. That is below what you can see on a 4 km Patch.
- **The cited thicknesses cannot explain C3's cliff swing anyway.** Formation thickness ranges in the Grampians table are roughly +-18 to +-43 % (Serra 350-500 m); C3's cliff swing is -33 % to +53 %. Also a 124 m cliff is a small part of a 350 m+ formation, so thickness is a loose stand-in, not a cause we can cite.
- **Option 2 (soft joints inside the hard cap) is half built already.** The weak zones (`joints()`) already make 35 % of the crest band soft, and they reach the cliff face. Adding Worley (cell) noise cracks made 1.9 % more of the Patch soft; after erosion those cells sank 1.6 m more than the rest. Bays did not appear (cliff line peaks 11 against 11-13).
- **Why so small:** the erosion pass is a compressed clock (10,000 model years, placeholders). Hard rock barely erodes in it (mean lowering 6 m everywhere), so a 4x faster soft crack gains a metre or two. Real bays take much longer. Making them show would mean a new retreat rule or a longer clock; that is a design call for the author (open question 1).
- **Real joints are not polygons.** The one Grampians source I opened lists four joint sets (north-north-west, east-north-east, west-north-west master joints, north-north-west again), which is directional, not mud-crack cells. Whether C3's bays follow them is still `unverified` (the earlier test scored -0.43).
- **Recommendation:** build the agreed cliff-share drift once and let the rock follow. Leave option 1 as a separate noise out. Leave option 2's cell cracks out; keep the existing weak zones.
- **So what for the Patch:** hard and weak rock only matter where they change a landform you can see. Here the cliff already carries that, and the cracks are too small for this erosion clock to show.

## How each option's layers and masks combine

Option 1, as I tested it (contact decoupled from the cliff foot):

```mermaid
flowchart LR
  N1["1-D smooth noise, 2 octaves, about 1.3 km bumps"] -->|"moves contact height up or down"| C["Hard/soft contact height"]
  S["Tilted stack: hard / soft / hard (Tools/forces)"] -->|"hard or soft per cell, read at its height"| C
  C -->|"hardness map"| H["Hardness (1.0 hard, 0.25 soft)"]
  W["Existing weak zones (ridged noise)"] -->|"mask: set soft near the crest"| H
  U["East upland mask"] -->|"set hard"| H
  H -->|"erosion speed K divided by hardness; steeper talus where hard"| E["Erosion pass"]
  CS["Cliff share noise (agreed change)"] -->|"cap_shift already puts the contact at the cliff foot"| C
```

Option 2, as I tested it (cell-noise cracks soft inside the cap):

```mermaid
flowchart LR
  S["Tilted stack"] -->|"hard cap cells"| M["Cap mask: 300 m west to 100 m past the cliff foot"]
  K["Cell (Worley) noise, 150 m blocks"] -->|"cracks where block value is under 0.5"| M
  M -->|"cracks set soft"| H["Hardness map"]
  W["Existing weak zones"] -->|"set soft"| H
  H -->|"soft cracks cut 4x faster, slump at 32 degrees"| E["Erosion pass: bays?"]
```

Simplified: the weak zones and the east upland are drawn as one box each; the real functions are `joints()` and `upland_mask()`. The sign of the contact move (up or down) is not tracked in the picture.

## The two options side by side

| Attribute | 1. Thickness drifts along the ridge | 2. Soft cracks inside the cap |
|---|---|---|
| Noise | smooth 1-D (Perlin row, `smooth1d`) | cell (Worley), plain or stretched 2x along strike |
| What it changes in the map | where hard meets soft, along the ridge | which cap cells are soft (1.9 % of the Patch) |
| Already in the generator? | yes, through `cap_shift` slaved to cliff height | partly: weak zones already soft |
| Size of effect after erosion (Seed 42) | rms 2.4 to 3.0 m against base; face-width variation 0.157 to 0.154 | rms 1.1 m; crack cells sink 1.6 m more; cliff-line peaks 11 to 11-13 |
| Landform element it could change | E1 cuesta ridge: cliff height along the ridge (crest height range, scarp slope) | E1: bays and buttresses on the scarp; E7 scree (more blocks) |
| Source support | tool practice [read, no tool doc says it]; Grampians thickness ranges [read] | Grampians joint sets [read]; scarp-retreat idea [read, CC BY-SA 4.0] |
| Verdict | leave out as a separate noise; fold into cliff share | leave out; cells do not match the joint sets |

## Option 1: layer thickness drifting along the ridge

### Plain picture of the idea
Stack of three beds, tilted west. Hard cap on top, soft Silverband under it. Where the cap is thicker the cliff is taller. Slowly changing thickness along the ridge would make the cliff taller then shorter as you walk north.

### What the generator does today (read from code, then measured)
- The stack is one east-west slice. Hard Red Man Bluff 1925 m, soft Silverband 750 m, hard Mount Difficult 1025 m (Cameron 2013 Table 3.1 after Cayley and Taylor 1997; midpoints), dip 25 degrees [PH, forces default].
- `cap_shift(r, Z)` moves the rock east so the Mount Difficult / Silverband contact meets the cliff foot. So the contact is not free; it is slaved to cliff height. Measured on Seed 42: the contact sits 80 to 360 m east of the crest, sd 70 m. That already changes along the ridge, because cliff = cliff_share x relief and relief falls south (cliff height sd 49 m over the Patch). The missing piece is the local, non-trend drift, which is the agreed cliff-share noise.
- Where the three beds outcrop (centre row): Mount Difficult from the west edge to 223 m east of the crest, Silverband to 1663 m, then Red Man Bluff. Shares of the Patch: Red Man Bluff 26 %, Silverband 37 %, Mount Difficult 37 %. A 1025 m bed at 25 degrees is about 2.4 km wide on flat ground (1025 / sin 25), wider than the 1.24 km of Patch west of the crest. So **Mount Difficult's thickness cannot show at all in the Patch**; only the contact and the Silverband / Red Man Bluff contact (1.66 km east of the crest, on the floor side) can.

### Do the two ways of driving the cliff match?
Yes in effect. If cliff height is set from cap thickness, `cliff = thickness(v)`, with `thickness` the same two-octave noise, then `cap_shift` puts the contact at the foot as now. Same picture, different dial name. What it would need to be different:
1. Change `zones()` so cliff comes from a thickness in metres, not a share of relief. Then the cliff does not shrink when relief shrinks (open question 2).
2. Keep `cap_shift` as is (it already follows `Z["cliff"]`).
3. Own Seed stream for the noise. Nothing else changes.

### Scratch results (Seed 42; drift noise 1.3 km, 2 octaves; amplitude is the noise scale, standard deviation of the contact move is about a quarter of it)
| Run | Contact move (sd) | Cells whose hard/soft class changes (stack only, no erosion) | Face-width variation after erosion | Eroded height vs base: rms; cells over 5 m |
|---|---|---|---|---|
| base | 0 | 0 | 0.157 | 0; 0 |
| amplitude 40 m | 10 m | 0.3 % | 0.156 | 2.4 m; 2.5 % |
| amplitude 130 m | about 34 m | not run alone | 0.154 | 3.0 m; 4.0 % |
Erosion run time: 20 to 23 s per run on one core (five runs in parallel took about 30 s). Face-width variation = sd of the east face's width (crest to half-way down), detrended along y, over its mean. Simplified: this is my own measure, not a schema row; C3 under the same measure was not usable (my crest tracer on C3 jumps; sd 74 m, range 507 m), so no C3 comparison is claimed.

The 34 m move equals the C3 cliff swing size (84 to 189 m about 124 m, so about +-35 m), so the larger run is the fair test. Result: the erosion pass hardly reacts.

### Sources
| Claim | Source | Status, licence |
|---|---|---|
| Tools use hardness by place and depth to make cliffs and layered rock | Houdini Hydro strata erodability, World Machine Hardness Mask, Jako and Toth 2011 local hardness factor: see `m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` (read there) | read earlier; commercial docs, paper licence not checked |
| Gaea Stratify: "broken rock layers ... in confined local zones, such as between two broken plates"; Strength, Substrata, Filtered | https://docs.quadspinner.com/Reference/Erosion/Stratify.html | read 2026-11-20. Commercial documentation. The page does not say strata change erosion hardness or vary by position along a ridge. So no tool source says "vary bed thickness along strike by noise" |
| Grampians formation thicknesses: Serra 350-500 m, Moora-Moora 200-500 m, Major Mitchell 300-450 m, Wartook 250+ m, Silverband 750 m; "members (beds) easily traceable along strike, mostly uninterrupted" | Cameron 2013, Honours thesis, Univ. of Ballarat, https://www.cerdi.edu.au/resources/Landslide_Mapping_and_Processes_in_the_Grampians_Victoria_James_Cameron.pdf, Table 3.1 and s3.2 | read (text extracted from the PDF). Licence not stated; used for facts only, nothing copied. Single ranges per unit; no map of thickness along strike |
| Thin caprock gives low cliffs that retreat fast; strong caprock gives higher cliffs; jointing, dip and caprock thickness control failure | Wikipedia "Scarp retreat" https://en.wikipedia.org/wiki/Scarp_retreat | read; secondary source; CC BY-SA 4.0. Pointer only |
| Retreat rate depends on caprock thickness (about 1.3 km/Ma thin conglomerate, 0.5 km/Ma thick limestone, southern Morocco); amphitheatre scarp size proportional to limestone caprock thickness (South Carpathians) | search snippets of "Escarpment retreat in sedimentary tablelands and cuesta landscapes" and a Carpathian scarp paper (ResearchGate) | `unverified`: pages returned 403, only search summaries read |

The kind of process is cited (caprock thickness controls cliff height and retreat). Numbers stay placeholders; I stopped researching there as the project rule says.

### Rule design (if the author wants it despite the verdict)
In plain words: one slow 1-D noise along the ridge sets how thick the hard cap is where it meets the cliff; the cliff height follows it; `cap_shift` keeps the contact at the cliff foot.
| Dial | Value | Tag |
|---|---|---|
| Bump spacing along the ridge | 1300 m | [C3] (agreed fix, cliff-share bumps about 1.3 km) |
| Octaves | 2, second at half spacing and half height | [C3] (same agreed fix) |
| Cliff height range | 84 to 189 m about 124 m (share 0.27 to 0.61 of 310 m relief) | [C3] |
| Contact kept at cliff foot | yes | existing rule (`cap_shift`) |
| Dip of the contact | 25 degrees | [PH] (forces default, sweep 10/25/40) |
| Bed thickness ranges (for comparison only) | +-18 to +-43 % | [cite] Cameron Table 3.1 |
| Seed stream for the noise | own stream (seed, n) | [PH] |
Landform element changed: E1 cuesta ridge (crest height range, scarp slope along the ridge). Same element as the cliff-share drift; **no extra visible change**, so I recommend not adding it separately.

## Option 2: soft joints inside the hard cap

### Plain picture of the idea
Hard sandstone cracks into blocks along joints (straight fractures with no movement). Water and frost work along the cracks, so a cliff retreats unevenly: bays where cracks run, buttresses (standing ribs) between. The generator's cell noise already draws joint blocks for the tors, but only moves the surface. The option also makes the cracks soft in the hardness map so erosion cuts them.

### What the generator does today
- `joints()` (ridged Perlin, stretched 2x across the crest) makes weak zones: soft, 20 m low, fading 1.2 km west and 0.5 km east of the crest. On Seed 42 they already make 35 % of a +-300 m band around the crest soft (sd 0.27 along the ridge). So hardness already varies strongly along the ridge by joints. They reach the cliff face (the face is about 200 m wide).
- `blocks()` (cell noise, 150 m [PH]) lowers the surface only: tors.

### Scratch results (Seed 42)
- Cell-noise cracks in the cap (300 m west of the crest edge to 100 m past the cliff foot), blocks under 0.5, 150 m spacing: 1.9 % of the Patch turned soft. Stretched 2x along strike gave a similar result.
- After erosion those cells sank 1.57 m more than base on average, other cap cells 0.17 m. Mean lowering anywhere in base was 6 m, the 95th percentile 27 m.
- Cliff half-way line (detrended sd): base 40.5 m, 11 peaks over 4 km; with cracks 39.4 and 38.8 m, 13 and 11 peaks. No bays emerged. Eroded height differed from base by rms 1.1 m.
- Reason: with the compressed clock (10,000 model years [PH]) and hard-rock K 1e-5 [PH], even a 4x faster crack has little time. The result depends on the clock, which is a placeholder; I did not change it (would be fitting a dial).
- Also, 150 m blocks are about 7 cells. Real Sydney sandstone joints are 2 to 20 m apart (Bertuzzi and Pells 2002, snippet only, `unverified`), so the Patch cannot show real joint blocks at 20 m cells; any cell noise here is a coarse stand-in (the project rule on approximating applies).

### Is joint control of cliffs cited for the Grampians?
| Claim | Source | Status |
|---|---|---|
| Four joint sets: NNW (about parallel to the eastern margin fault), ENE, WNW (master joints), NNW again; jointing post-dates the rocks | Cameron 2013 s2 "Jointing" (cites Spencer-Jones 1965) | read |
| "strongly developed jointing controls the positions of smaller streams and valleys" | Cameron 2013 s2, citing Joyce et al. 2003 | read (via Cameron; Joyce not opened) |
| Rock falls "likely associated with the structural features such as that extensive jointing"; rock-fall source has "a very strong connection with the parallel to sub-parallel major joint sets" NNW and WNW; joints "least supported along the high cliffs" | Cameron 2013 s3.5 and later | read; hedged ("likely", "probably") |
| Joint spacing, bay shape, whether bays follow joints | none found | `unverified` |
| Joint-spaced sandstone cliffs: grooves and buttresses along joint planes; closer-spaced joints give recessed sections (Stolowe Mountains, Poland; Jervis Bay, NSW) | search snippets only (ResearchGate, a coastal geomorphology text) | `unverified`, pages not opened |
| Embayments along escarpments from drainage-divide migration and waterfall retreat (a different cause) | Earth Surface Processes and Landforms, https://onlinelibrary.wiley.com/doi/10.1002/esp.70346 | `unverified`: 403; title only |
| Bedding and jointing control cliff failure; rockfall is the usual retreat mode | Wikipedia "Scarp retreat" (CC BY-SA 4.0) | read; secondary |
So the kind of process (joint-controlled rockfall retreat) is cited for the Grampians by one hedged thesis. That is enough to stop researching; numbers stay placeholders.

### Rule design (if wanted)
In plain words: inside the hard cap near the cliff, cracks along two directions (along the ridge and across it) are soft; erosion would then cut them. Needs a retreat step to show up, not only hardness.
| Dial | Value | Tag |
|---|---|---|
| Noise | cell (Worley) noise, stretched along strike | [PH] (Cameron says directional sets, not cells) |
| Block spacing | 150 m | [PH] (same as `tor_spacing_m`) |
| Crack threshold | block value under 0.5 | [PH] |
| Stretch along strike | 2 | [PH] (weak zones use 2 across, [C3]) |
| Cap mask | 300 m west of crest edge to 100 m past cliff foot | [PH] |
| Crack hardness | soft_ratio 0.25 | [PH] (soft_ratio itself has no cited number) |
| Joint directions | NNW and WNW | [cite] Cameron 2013 |
| Real joint spacing | 2-20 m | [cite] `unverified` snippet, Sydney sandstone, not Grampians |
Landform element changed: E1 scarp (bays and buttresses on the east face), E7 scree. On Seed 42 and this erosion clock, it changes nothing the author would see; I recommend leaving it out.

## Open questions for the author
1. **Do you want bays at all in this pass?** Hardness alone cannot make them with the 10,000-year placeholder clock. Options: leave out (recommended); add a retreat rule that pulls the cliff top back along cracks (needs a source for rates); or test a longer clock as a sensitivity run (not tuning, but it is a different card).
2. **Cliff from share or from thickness?** If cliff height is a share of relief it shrinks with the crest; if it is a bed thickness it does not. C3 data in the trace (cliff share 0.27-0.61, `cliff_drop_ns_ratio` row) could settle it; I did not check which fits better. Which meaning do you want for the dial?
3. **Silverband thickness and the floor.** Silverband's thickness sets where Red Man Bluff (hard) outcrops, 1.66 km east of the crest at the centre row, on the floor side. The floor belt only planes soft ground, so thickness there could narrow the floor. Untested lead (`unverified`); worth a look only if floor width still fails.

## What I did not do
- No pictures, no C3 or other Seeds. No edits to Tools, cards, Source or Content.
- The earlier session question about z-axis scales was not in this brief; I did not look at it.
