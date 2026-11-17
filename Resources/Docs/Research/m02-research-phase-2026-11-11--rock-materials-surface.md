# Grampians rock materials and surface looks

Research for card `m02-research-phase-2026-11-11--rock-materials-surface`. Rock list comes from the geology card's table (`m02-research-phase-2026-11-11--grampians-geology.md`), not repeated here. Written 2026-11-17.

## Summary

- The main rock, quartz sandstone, is almost pure quartz (90-95%+) and **white when fresh**. [L] The orange, red, yellow, black and grey you see on cliffs is a thin skin on top: iron and manganese stain, plus lichen. [L]
- So the base look of the Patch's cliffs is "pale rock under a coloured skin". One source (an expert reply, not a paper) says this. It needs a second source before it is a rule.
- Red siltstone is the soft partner: thin, red, mica-flecked beds between the hard sandstone. [M][K] Its mud cracks and ripples come from one video only. `unverified`
- Granite and granodiorite are coarse-grained and rot to sand and rounded low hills. [P][B][H] No open source gave their colour. `unverified`
- Veins are tiny. Gold-bearing quartz veins are a few cm thick and invisible at 4 km. [I][Q] Iron staining, lichen and bedding stripes are what show from the ground.
- Almost nothing open gives **dry versus wet colour** for any rock. Every such cell is marked `unverified`.
- Open photos exist for sandstone, iron stains, lichen, bedding and crevices. Ripples, mud cracks, burrows, granite, shale and quartz veins only have photos from other countries. Red siltstone, conglomerate, andesite and basalt have only a Commons category to browse.
- Catch: I could not read GSV Report 107 (the best source), only its catalogue entry. Several rows lean on one expert email [L] and on the OzGeology videos [H][I], which are pointers only.
- For the Patch: build one **sandstone material** first (pale base, stain and lichen layers, bedding stripes). The other rocks follow later.

## Rocks at a glance

Same eight rows as the geology card. Colour is the rock's own colour unless noted. "Dry/wet" is blank because no source gives it. `unverified` means no open source read.

| Rock | Minerals | Grain size | Colour (dry / wet) | Surface textures | How it weathers | Joints and bedding |
|------|----------|-----------|--------------------|------------------|-----------------|--------------------|
| Quartz sandstone (Mt Difficult Subgroup) | Quartz 90-95%+, feldspar up to ~5%, almost no carbonate; silica cement [L] | Medium to coarse, with beds of small rounded pebbles [L] | Fresh: nearly white. Seen: stained red, brown, yellow, black streaks, grey with lichen [L]. Dry / wet: `unverified` | Bedding, cross-bedding, channel scours [L]; pockmarks where the stain skin hardens [L]; ripples [H] `unverified` | Very hard; sheds blocks and slabs, rockfall rare and mostly on south and east scarps [K]; thin to no soil on east cliffs [K] | Few persistent joints at Mt Stapylton; beds dip 30-40 degrees NE there only [L]. Dissected slopes break into buttresses and chasms; smooth slopes are bare dipping rock [A][K] |
| Feldspar/mica sandstone (Red Man Bluff Subgroup) | "Quartzo-feldspathic to micaceous" [K]; 1963 table says quartzose with red micaceous beds [M] | Coarse to medium (lowest unit) [M] | Red micaceous beds [M]. Others `unverified` | Animal burrows and crustacean tracks, Fyans Creek [M] | `unverified` (rate and look) | `unverified` |
| Red mudstone and siltstone (Silverband Formation) | Micaceous (mica flecks) [M][K] | Silt and clay: finer than sand. Exact size `unverified` | Red [M][K]. Dry / wet: `unverified` | Mud cracks and ripples [H] only; burrows, worm trails [M]; fine lamination [F] | Soft, wears away fast; sits in valleys [A][J] | Thin beds between hard sandstone [A]. Joints `unverified` |
| Conglomerate (pebbly rock) | Quartz pebbles in sandstone [B][L] (Stapylton pebble beds) | Pebbles in sand | `unverified` | `unverified` | `unverified` | Basal unit of the group [B]. Rest `unverified` |
| Granite, granodiorite, dykes | Quartz, feldspar, mica flecks [H]; Mafeking is an I-type pluton [Q]; Victoria Valley is A-type [O] | Coarse crystals [H] (a number `unverified`) | `unverified` | Dykes and sills as ledges [geology card]; tors and boulders on granite of the wider region [B] | Rots to deep sand; low, rounded hills; soil is deep sandy Tenosol [P][B] | `unverified` |
| Old volcanic rock (andesite, dacite) | Andesitic and dacitic lava, fine volcanic sediment [B] | `unverified` | `unverified` | Iron-rich crust (ironstone) on slopes of Mt Dryden Hills [B] | Hard hills 60-100 m above plain [B] | `unverified` |
| Young basalt (Newer Volcanics) | `unverified` | `unverified` | `unverified` | Stony rises [B] | Deeply weathered [B] | `unverified` |
| Loose sand and gravel | Quartz sand [J][S] | Sand and gravel | Bleached grey-white top soil layer, mottled below [S]; white or yellow soils on the plains [A] | Dunes, aprons, fans [geology card] | Already loose; gullies if bare [A] | None |

## What gives sandstone its colour

```mermaid
flowchart LR
  A["Fresh quartz sandstone<br/>nearly white"] -->|"iron-rich clay dust washes on"| B["Red, brown, yellow film"]
  A -->|"manganese oxide, in places"| C["Black streaks"]
  A -->|"lichen grows between grains of rock that is washed often"| D["Grey surface"]
  B -->|"silica cements the film"| E["Tough skin; pockmarks where it hardens soft rock"]
```

Simplified: from one geologist's reply about Mt Stapylton only [L]. Other cliffs may differ.

## Veins and extras

How visible at 4 km (distance) versus up close. "Up close" means standing next to the rock.

| Feature | Where | Seen at 4 km | Up close | Source |
|---------|-------|--------------|----------|--------|
| Gold-bearing quartz veinlets | Mt William granodiorite and dykes; few cm thick, too small to mine [I] | Not visible | Thin pale lines in grey rock `unverified` look | [I][Q]; open photo: analogue only |
| Iron stain | Cliffs and slabs; Hollow Mountain photo | Shows as warm orange, red and yellow bands; extent `unverified` | Streaks and films | [L]; photo `iron-stains-hollow-mountain` |
| Manganese black streaks | Mt Stapylton, "occasional" | Probably not visible `unverified` | Dark streaks | [L] |
| Lichen grey | Regularly washed rock | Grey tone on cliffs `unverified` | Patches between grains | [L]; photo `lichen-victoria-range` |
| Pebble beds, cross-bedding, channel scours | Mt Stapylton sandstone | Cliff stripes and ledges (bedding) | Pebbles and curved lines | [L][A][H] |
| Burrows, trace fossils | Red Man Bluff unit 4 (Fyans Creek), Silverband beds, Major Mitchell Sandstone | Not visible | Cm-scale marks on slabs | [M][N]; photo: analogue only |
| Iron-rich crust (ironstone) | Mt Dryden Hills, plains edge | `unverified` | Dark crusted stones | [B] |
| Tertiary stream gravels | Plateau and gully floors near Mt William, 9-21 m for the oldest | Flat caps, `unverified` | Rounded gravel | [I] only: video, not a rule |
| Silica cement | Throughout the sandstone | Not visible | Not visible | [L] |

Not found in any open source: gold in the sandstone itself, and true quartz reefs in the sandstone (one video says they are very rare [I]).

## Reference images

All in `Resources/References/`; sources and licences are in `Resources/References/INDEX.md`. "Analogue" means the right kind of feature from another place. I did not view the photos (a viewing limit blocked me), so match to the rock is by caption.

| Rock or feature | Grampians open photo | Analogue or pointer |
|-----------------|----------------------|---------------------|
| Quartz sandstone | `sandstone-rock-colours-mt-william-walk`, `sandstone-contour-patterns`, `boulders-chatauqua-peak`, `cliff-ruined-castle-bedding` | |
| Feldspar/mica sandstone | gap | Commons `Category:Arkose` (pointer, look-match `unverified`) |
| Red siltstone | gap | Commons `Category:Siltstone`, `Category:Red_sandstone`; `analogue-mud-cracks-argillite` |
| Conglomerate | gap | Commons `Category:Conglomerate` |
| Granite, granodiorite | gap | `analogue-granodiorite-fine-grained`; Commons `Category:Granodiorite` |
| Andesite | gap | Commons `Category:Andesite` |
| Basalt | gap | Commons `Category:Basalt_in_Australia` |
| Sand, gravel, scree | gap | Commons `Category:Scree`, `Category:Colluvium` |
| Ripples, burrows, shale cleavage, quartz veins | gap | `analogue-ripples-torridonian`, `analogue-burrows-skolithos`, `analogue-shale-slaty-cleavage`, `analogue-quartz-veins-millook` |
| Iron stain, lichen, crevice | `iron-stains-hollow-mountain`, `lichen-victoria-range`, `crevice-hollow-mountain` | |

Commons category pages hold files with mixed licences. Read each file's own licence before keeping one.

## What matters from the ground

The author decides what counts as "matters" for look and feel. This is my sort, not a ruling.

Likely visible from the ground:
- Pale rock under an orange, red or grey skin.
- Cliff stripes and ledges (bedding).
- Bare smooth slabs next to broken buttresses. [A][K]
- Scree at cliff feet. [A][K]
- Rounded, sandy ground on granite. [P][B]

Likely too fine to show:
- Grain size, mineral flecks, silica cement.
- Gold veins.
- Burrows and trace fossils.
- Ripples and mud cracks (maybe a close-up detail layer; author's call).

## So what for the Patch

Material properties are what a material would need to show. Candidate rules are not decided. No number appears unless a source gives it.

| Rock | Material properties it suggests | Candidate rule or parameter |
|------|--------------------------------|-----------------------------|
| Quartz sandstone | Pale base. Stain layer in orange, red, yellow. Black streak layer. Grey lichen layer. Bedding stripes. | One base material with stain, streak and lichen masks. Mask strength is a tuning parameter. Source: [L], one reply. Need a second. |
| Feldspar/mica sandstone | Likely redder; `unverified` | Reuse the sandstone material with a red tint only if a source confirms. |
| Red siltstone | Red, soft, fine, thin beds | Place in valley floors. Red base, no stain layer. Optional mud-crack detail, needs an open source for the pattern. |
| Conglomerate | Pebbles in sand | Skip until a source shows it. |
| Granite | Coarse speckle, rounded, sandy | Separate material on low ground where granite is mapped. Colour `unverified`. |
| Andesite and basalt | Unknown | Skip unless the Patch includes the ranges' edge. |
| Loose sand and gravel | Pale, bleached, loose | Pale sand blend at cliff feet and on aprons. |

Parameters I would expose (no values yet): stain strength, lichen cover, bedding stripe scale, wet-darkening amount. Wet colour has no source yet.

## Open questions (placeholders, nothing guessed)

- What is the dry and wet colour of each rock? Needs photos with a date or weather, or a field source.
- Is the pale-base-with-stain description true across the Grampians, or only at Mt Stapylton? [L] covers one place.
- Which subgroup is the Kalymna Falls Sandstone (the unit [L] names)? `unverified`
- Are ripples, mud cracks and slaty cleavage really in the Grampians rocks? Only the OzGeology video says so [H]. Needs GSV Report 107 or a paper.
- Do the 1963 unit descriptions [M] still hold after the revised stratigraphy [R]? Not read.
- What do Victoria Valley granite and Mafeking granodiorite look like (colour, grain size)? No open source found.
- Is any part of the Patch on basalt, andesite or conglomerate? Depends on which 4x4 km the author picks.
- Is the one-reply source [L] acceptable as the basis for a rule, or does the author want a second?

---

## Detail

### Sources and licences

| ID | Source | Licence |
|----|--------|---------|
| A | Land-systems survey PDF in `Resources/Docs/GrampiansGeology/` (see the geology doc) | Not stated. Local reading copy |
| B | Robinson et al. 2005, Wimmera Land Resource Assessment, DPI Victoria (PDF, `soilhealth.ccmaknowledgebase.vic.gov.au`) | Not stated, `unverified`. Read this session with pdftotext |
| F | Wikipedia, Grampians National Park, `en.wikipedia.org/wiki/Grampians_National_Park` | CC BY-SA 4.0. Cross-check only; the sentence on fine lamination is uncited there |
| H | OzGeology V1, `youtu.be/42Vnu6BAE90` | Standard YouTube licence presumed, `unverified`. Pointer only |
| I | OzGeology V2, `youtu.be/pwMcAlhPivI` | Same. Pointer only |
| J | Victorian Resources Online (archived), "Grampians Ranges" soil-landform page, `soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/soil_landform_grampians_ranges.html` | CC BY 4.0 AU |
| K | VRO (archived), "Geomorphology" page `.../wimregn_clean/pages/wlra_geo2.2.html` | CC BY 4.0 AU |
| L | Ross Cayley, Senior Geologist, Geological Survey of Victoria, email reply 13 June 2020, published on `savegrampiansclimbing.org/sandinista-wall-geology-the-experts-opinion`. About Mt Stapylton. The site is a climbers' campaign group, so the email may be quoted selectively. | Not stated. Facts only, nothing copied |
| M | Talent and Spencer-Jones 1963, "The Devono-Carboniferous fauna of the Silverband Formation, Victoria", `archive.org/details/biostor-259195`; Table 1 | Archive.org record states CC BY-NC 3.0 (non-commercial; reference use only) |
| N | Gouramanis, Webb and Warren 2003, Australian Journal of Earth Sciences 50:811-825, abstract on `openresearch-repository.anu.edu.au` (Major Mitchell Sandstone, Mt Bepcha) | Publisher copyright; the ANU record states none. Abstract only |
| O | Hergt, Woodhead and Schofield 2007, Lithos, abstract via `findanexpert.unimelb.edu.au` and a search summary | Publisher copyright. Abstract only |
| P | VRO (archived), Glenelg "Grampians granite" page, `.../glenregn_clean/pages/glenelg_lra_lud_grampians_granite.html` | CC BY 4.0 AU |
| Q | Wikipedia, "Mafeking, Victoria" (search result summary; the article cites Birch 2003) | CC BY-SA 4.0. Cross-check only |
| R | GSV Report 107, Cayley and Taylor, Grampians special map area; catalogue record on Geoscience Australia ecat (`ecat.ga.gov.au`) | Record only; **report not read**. Licence `unverified` |
| S | VRO (archived), Glenelg "Grampians sandstone" page, `.../glenregn_clean/pages/glenelg_lra_lud_grampians_sandstone.html` | CC BY 4.0 AU |

### What each source gave

- [L] has the best rock description I found: 90-95%+ quartz, up to 5% feldspar, near-white fresh, iron oxide stain, black manganese streaks, grey from lichen, medium to coarse grain, pebble beds, silica cement, cross-bedding, few persistent joints, local 30-40 degree NE dip, pockmarks where the varnish case-hardens.
- [M] gives the unit-by-unit rock list. Silverband top unit is soft red micaceous siltstone and sandstone with Lingula, ostracods and fish remains. Red Man Bluff has animal burrows and crustacean tracks (unit 4) and red micaceous siltstones. Thicknesses are in feet; I used none.
- [N] says one facies is a "periodically sheet-flooded, subaerially exposed delta plain" with arthropod trackways and a Skolithos (vertical burrow) facies below. That is consistent with mud flats drying out but does not mention mud cracks.
- [K] and [A] give the three dip-slope kinds (dissected, smooth, colluvial) and rockfall behaviour.
- [B] gives the granite weathering behaviour (tors and boulders to deep kaolin) but for granites in the wider region such as Ararat, not confirmed for Victoria Valley or Mafeking.

### Conflicts

- Red Man Bluff: the geology card says feldspar/mica sandstone [K]; the 1963 table [M] says quartzose with red micaceous beds. The names may have been revised [R]. Not settled.
- Age: geology doc already lists disagreements. Not repeated.
- Mafeking is called I-type [Q]; Victoria Valley is A-type [O]. Different bodies, not a conflict.

### What I did not verify

- GSV Report 107 was not read. Nothing from it is used.
- Dry and wet colour of any rock.
- That the captions of the existing open photos match the rock described.
- Everything in the video-only cells (ripples, mud cracks, slaty cleavage, rush gravels).
- The "visible at 4 km" cells marked `unverified`; no source speaks of distance.
- Geoscience Australia's stratigraphic database and Parks Victoria pages: not found in a readable form.

### Proposed edits to other files (not made)

- `GLOSSARY.md`: add **Bedding** (layers a sedimentary rock was laid down in) and **Desert varnish** (thin skin of clay and iron or manganese oxide on rock) if the author wants them.
- Geology doc rock table: add a pointer to this doc under "Red Man Bluff" noting the conflict above.
