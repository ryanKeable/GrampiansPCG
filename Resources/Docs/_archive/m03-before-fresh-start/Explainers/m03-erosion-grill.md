# Stage 3 erosion and the landform checker: grill round 1

**Summary.** Two new cards come next. The **erosion card** turns the signed-off rock layers (stage 2) into heights. The **landform checker** measures the 9 landform elements on any heightfield, real or generated. Before either card is written, five choices need the author. The biggest is where the ground's height difference comes from: the late uplift (E3) is only about 100-250 m, but tuning window C3 has about 607 m from lowest to highest point (`Tools/data/tuning.json`, measured at 20 m). Erosion can only carve what is above the valley floor, so something must supply the rest.

**So what for the Patch:** without enough rock above base level, the hard bands cannot stand up as cuesta ridges (element E1), whatever the erosion method.

## Where the relief comes from (cause and effect)

```mermaid
flowchart TB
  S["Stage 2: tilted hard-soft-hard stack"] -->|"so rivers need height above base level to cut"| N["Rock column above the valley floor"]
  U["E3 late uplift: about 100-250 m"] -->|"adds, but too little alone"| N
  L["Long stripping, about 400-170 Ma (M02 stage 5)"] -->|"so the land kept lowering for a long time; total amount unmeasured"| N
  N -->|"because soft mudstone wears fast and quartz sandstone slowly"| R["Relief: C3 about 607 m min to max"]
```

Simplified: the long stripping arrow is my reading of the M02 stage 5 row and the deformation research ("relief is mostly differential erosion of deformed layers"), `unverified` as a mechanism. No source gives how much rock was removed above the Grampians: `unmeasured`.

## Erosion method options

| | A. Frozen Landlab loop, fed by the forces stack | B. Own small solver, same physics | C. Hardness emulation | D. Engine erosion (Mesh Terrain brush, PCG node) |
|---|---|---|---|---|
| Idea | Reuse the tested Landlab parts (river cutting by rock, creep, uplift); swap the old stack for `Tools/forces` | Write river cutting and creep ourselves from the papers (Braun and Willett 2013 idea), numpy only | Lower each point by an amount set by its rock's hardness, then a short river pass for drainage | Run Epic's tools in the editor |
| Knows hard from soft rock | yes | yes | yes | no (no rock input seen in the 5.8 headers) |
| Known problems | Result changed with step size, not settled by 400 steps; creep slow at 10 m, so 20 m cells | Same physics, so the step-size problem may come back (`unverified`) | Not a physical process; ridges are drawn more than grown | Cannot show stage 2's layers |
| Port to C++ later | Hard: reimplement Landlab parts | Easier: our own short code | Easiest | Already in engine |
| Licence | Landlab MIT | own code | own code | Epic EULA |

Facts checked: `Tools/sim/loop.py` already uses Landlab's `FastscapeEroder` (the implicit, large-step river solver) and `TaylorNonLinearDiffuser`; the step-size result is from `--step-convergence`.


## Why the thrust doesn't make today's ridge heights (author's question, 2026-11-19)

**Summary.** Your picture is half right, and it's the half that matters. The squeeze did thrust, fold and stack the layers into a thick pile that stood as mountains [m03-late-uplift: "the video is right that the first one raised mountains"]. Erosion then wore that pile down, and soft rock wore faster. The catch is the time: about 400 million years. That is long enough to wear away kilometres of rock, so the old peaks themselves are gone (Early Devonian volcanic rock already sits on eroded Grampians layers [GSAv]). As rock came off the top, the crust floated back up a little, the way a boat rides higher when you unload it ("isostatic rebound", `unverified` here, textbook idea). That kept feeding rock into the erosion zone. Today's land surface is a **slice cut deep inside the old pile**. Ridges stand where that slice crosses hard sandstone, and valleys sit where it crosses mudstone.

So the thrust gives the ridges two things: **where** the hard layers are (repeated, tilted west) and **the rock to carve** (the thick pile). It does not give their present **height**. That comes from how much faster soft rock wears than hard rock.

```mermaid
flowchart TB
  S1["1. About 420 Ma: flat river-laid layers, hard-soft-hard"] -->|"squeeze from the east"| S2["2. About 410-400 Ma: thrusts stack and fold the layers; a thick pile stands as mountains"]
  S2 -->|"so wear starts at once; soft rock goes faster"| S3["3. 400 to about 10 Ma: kilometres worn off; crust rebounds as weight comes off; old peaks gone"]
  S3 -->|"so the surface is now a deep slice through the pile"| S4["4. Hard sandstone where the slice crosses it stands as ridges, mudstone as valleys"]
  S5["Late uplift from about 10 Ma: 100-250 m"] -->|"gives rivers fresh height to cut"| S4
```

Simplified: one box per long span; rebound is drawn as part of stage 3, not as its own step. How much rock came off above the Grampians is `unmeasured`.

**Scale.** Wearing 1 m every 100,000 years (my placeholder rate, `unverified`) for 400 million years removes 4 km. That is more than the whole 3.7 km Grampians Group stack. The old mountain top is as lost as a sandcastle after a season of tides.

**So what for the Patch:** the model doesn't need the old mountain shape, because it changes no landform you would see today (the approximation rule). It needs one number: how much deformed rock sits above the valley floor when erosion starts. That number stands in for "what is left of the thrust pile, kept topped up by rebound". It is a flagged placeholder, at least about 600 m (C3's relief).


## First erosion run: why it made a table-top, not ridges (2026-11-19)

**Summary.** The first Seed 42 run (`Tools/data/erosion_out/seed42_run_480.jpg`) is a flat-topped block 600-775 m high, with cliffs cut in from all four edges and a strip of Silverband mudstone eaten out on the north-west side. The landform checker fails it on 18 of 21 attributes. The clearest sign of a plateau is the hypsometric integral: 0.79 against C3's 0.20-0.28. (This number is high when most of the ground sits near the top of the height range.) Three placeholders explain it, and none of them is a rule from the research.

```mermaid
flowchart TB
  C["Flat cut placed at mid-depth of the picture window"] -->|"so it lies almost all in Red Man Bluff"| H["Surface about 79% hard rock"]
  H -->|"because hard rock cuts about 28 m in 20 Myr"| P["Most of the top barely lowers"]
  E["All four Patch edges held at the valley floor"] -->|"so the surface drops 600 m at the edge"| R["Rivers cut cliffs inward from every edge"]
  P -->|"and"| M["Table-top with a cliff rim, not cuesta ridges"]
  R -->|"and"| M
```

Simplified: three causes, one picture. The run length (20 Myr) also matters, but the cut level decides which rock the rivers meet first.

**So what for the Patch:** the start cut must sit where hard and soft bands both reach the surface, or erosion has nothing soft to follow. This is a choice about which packages show at the surface, not a tuned number.
