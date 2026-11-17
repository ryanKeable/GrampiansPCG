# EVC species tiers: big, medium, small

Research for card `m02-research-phase-2026-11-11--evc-species-tiers`. Method from the [Aziel Arts video research](youtube-HXJehWw4bYc-biome-layering-research.md) (section 2). EVC rows from the [topography and biomes doc](m02-research-phase-2026-11-11--grampians-topography-biomes.md); rock rows from the [geology doc](m02-research-phase-2026-11-11--grampians-geology.md).

## Summary

- Every plant in the Grampians plant communities (EVCs, Ecological Vegetation Classes, Victoria's named plant communities) now sits in one of three size layers: **big**, **medium** or **small**. The layers tell M06 scatter what to place first and what to fill in last.
- I covered all 19 EVCs in the topography doc's table: 19 tables, 522 species rows. Each row comes from the 2004 government benchmark for the Greater Grampians bioregion (a region Victoria uses to group similar landscapes). Nothing was guessed.
- One rule sorts every row: it follows the benchmark's own plant-form label (tree, medium shrub, grass-tree, and so on). No heights in metres, because the benchmark gives none.
- Heathy woodland (48) has only 2 big plants (two stringybark gums), 7 medium and 21 small. The video suggests about 3 big; this EVC simply has fewer.
- Rock plant communities (28, 192, 193), heaths (6, 8, 184, 710) and riparian shrubland (19) list **no** big plant. For them the big layer is rock, handled in the rock section below.
- The 4 x 4 km window was not chosen when this was written (now chosen: A, Mount William ridge, 2026-11-17), so I did not trim the list. About 30 plains and wetland EVCs are left as gaps.
- Biggest problem: the benchmark is **not open licence** (non-commercial use only). Names and plant forms are facts, and the author accepted it on 2026-11-17 (personal research project, nothing ships).
- Where a species sits (elevation, slope) is **not stated** at species level in anything I could read. Only each EVC's soil and landform is stated.
- So what for the Patch: M06 gets a ready species list per EVC; the author has since chosen window A and accepted the licence; size cut-offs are still to fix.

## The idea in one picture

EVC 48 (Heathy Woodland), the largest EVC, split into layers. Species are from the benchmark [B]; the grouping is my rule below.

```mermaid
flowchart LR
    E["EVC 48 Heathy Woodland"] -->|"tallest plants, so"| B["Big layer"]
    E -->|"woody and tussock middle, so"| M["Medium layer"]
    E -->|"low and fine, so"| S["Small layer"]
    B --> B1["Messmate Stringybark<br/>Brown Stringybark"]
    M --> M1["Shrubs: Heath Tea-tree, Silver Banksia,<br/>Common Correa, Common Heath"]
    M --> M2["Austral Grass-tree, Supple Spear-grass,<br/>Thatch Saw-sedge"]
    S --> S1["Small and prostrate shrubs: Pink-bells,<br/>Flame Heath, Honey-pots, Golden Heath, 3 more"]
    S --> S2["Herbs: Milkmaids, Common Raspwort,<br/>Tall Sundew, Bent Goodenia, 2 more"]
    S --> S3["Small grasses and climbers: Small Mat-rush,<br/>Dwarf Mat-rush, Tassel Rope-rush, 5 more"]
```

Simplified: the three small groups collapse 21 species into 3 boxes; the full list is in the EVC 48 table. The arrow labels are reasons for the layer, not benchmark text.

---

## Detail

### 1. The layer rule (one rule, every row)

The benchmark tags each species with a plant-form label (a "life form" code). My rule reads only that label.

| Layer | Which labels | Plain meaning |
|---|---|---|
| Big | Canopy tree (the benchmark's tree list), T (understorey tree or large shrub), MT, IT (young canopy tree), TRF (tree fern) | Trees and tree-like plants |
| Medium | MS (medium shrub), LTG (large tufted grass or sedge; grass-trees are here), LNG (large non-tufted grass or sedge), GF (ground fern; bracken is here) | Shrubs, grass-trees, big tussocks, ferns |
| Small | SS, PS (small and prostrate shrubs), LH, MH, SH (herbs), MTG, MNG, TTG (small grasses, sedges, rushes), SC (scramblers, climbers), EP (epiphytes) | Everything lower or finer |

- The benchmark also gives moss, lichen, soil crust and leaf litter as cover figures, but names no species. They belong in the small layer; M06 ground texture covers them. Not tabulated.
- Quirk kept as printed: Oyster Bay Pine (*Callitris rhomboidea*) carries the medium-shrub label in EVCs 28 and 193, so it is medium there even though it is a conifer. The card's "large shrub" idea might put it in big. Author's call.
- The video's "about 3 big, 3 to 5 medium" are targets, not rules. The benchmark lists every species typical of any part of an EVC, so medium and small lists run longer. Choosing which 3 to 5 become meshes is M06's call and is not made here.
- Height cut-offs in metres: `unverified`. I did not find the benchmark's height definitions for its labels.

### 2. EVCs covered and gaps

| Group | EVCs | Done |
|---|---|---|
| Two largest first | 48 Heathy Woodland, 6 Sand Heathland | yes |
| Rest of the topography doc's table | 20, 28, 192, 193, 22, 709, 8, 184, 19, 285, 3, 882, 704, 710, 30, 23, 37 | yes |
| Plains, wetland and floodplain EVCs (about 30, for example 55, 647) | not covered | Gap: the topography doc says they matter for flat land around the ranges, not a ridge Patch. Add once a window is chosen |
| EVCs in the benchmark but not in the topography table (for example 191 Riparian Scrub, 45 Shrubby Foothill Forest, 278 Herb-rich Heathy Forest) | not covered | Gap: no link to the Patch yet |

At writing the window was not chosen. The author chose A (Mount William ridge) on 2026-11-17; drop the EVCs outside it (not yet done).

### 3. Sources and licences

| Tag | Source | Licence | Used for |
|---|---|---|---|
| B | State of Victoria (DSE), EVC/Bioregion Benchmark, Greater Grampians bioregion, 2004 (Wayback copy of `GGr_EVCs_combined.pdf`) | **Not open.** Text on the file: reproduction "for personal, in-house or non-commercial purposes" with the owner acknowledged. Not CC BY | Every species row (names, plant-form label, EVC soil and landform) |
| V | VicFlora, Grampians region page (Royal Botanic Gardens Victoria) | Text is CC BY 4.0, images CC BY-NC-SA 4.0, per VicFlora's copyright page. Data terms not stated there | Cross-check only (section 7) |
| A | Topography doc (itself from Victorian Resources Online) | CC BY 4.0 AU, per that doc | EVC order and landform |
| G | Geology doc | Mixed; see that doc, most are `unverified` | Rock section |
| ALA | Atlas of Living Australia | Not used. Its licence is per record (not checked), so `unverified` | Nothing |
| DataVic | EVC benchmark tables on DataVic | Not found. DataVic's EVC *map* layer is CC BY 4.0 (data-sources doc), but I found no benchmark tables on DataVic (`unverified`) | Nothing |

Honest note on [B]: the card asks for free or open sources only. Plant names and form labels are facts about plants. The table layout is mine and no benchmark prose is copied, but the 2004 file's terms still apply to it as a source. The topography doc took the same position. Decide in the open questions.

### 4. Reading the tables

Columns: **Layer** (rule above), **Common name** and **Scientific name** (as printed in [B]; a few common names look mismatched in the source and I kept them as printed), **Form** (the benchmark's label, spelled out; "flag r/R/v" is a rarity mark in the source whose meaning I did not confirm, `unverified`), **Where** and **Src**.

- **Where** says "as EVC": the benchmark gives soil and landform for the whole EVC (the "Sits" line under each heading), and nothing at species level. Elevation band and slope are **not stated** for any species or EVC.
- **Src** B is the benchmark in section 3.
- Rows are sorted big, then medium, then small, in the order the source lists them.

### 5. Rock layer (cliffs and scree)

Rock follows the same three-layer idea with its own rule: **big** is rock still in place (cliff face, slab, outcrop, ledge); **medium** is loose blocks and boulders that fell from it; **small** is gravel and sand. Sizes in metres: not stated in any source, placeholder.

| Rock kind (from the geology doc's table) | Cliff and scree role | Layer | Source |
|---|---|---|---|
| Quartz sandstone (Mt Difficult Subgroup) | Forms the cliffs, scarps and bare slabs; cracks along joints and drops blocks, which become scree | big (in place), medium (fallen blocks) | Geology doc table [A][B]; "small sandstone boulders" on scree in EVC 709 [B] |
| Granite, dykes and sills | Dykes and sills weather into ledges along escarpments; granite rots to sand on low ground | big (ledges), small (sand) | Geology doc table [B][C] |
| Loose sand and gravel | Washed off the ranges into the apron below the cliffs | small | Geology doc table [A][B] |
| Red mudstone and siltstone | Soft; wears away in valleys between ridges. No cliff or scree role stated | gap: no cliff or scree role stated | Geology doc table [A][B] |
| Feldspar/mica sandstone, conglomerate | Weathering behaviour `unverified` in the geology doc | gap | Geology doc table |

The rock-materials card will add surface detail (colour, texture, veins); this table only sets the size layer.

### 6. Species tables

One table per EVC. "Sits" is the EVC-wide soil and landform from [B]. Row counts per layer are shown.

### EVC 48: Heathy Woodland

Sits: Nutrient-poor deep sand or quartzite gravel; low woodland to 10 m. Rows: 2 big, 7 medium, 21 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Messmate Stringybark | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Brown Stringybark | *Eucalyptus baxteri s.l.* | canopy tree | as EVC | B |
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Common Correa | *Correa reflexa* | medium shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Supple Spear-grass | *Austrostipa mollis* | large tufted grass/sedge | as EVC | B |
| medium | Thatch Saw-sedge | *Gahnia radula* | large non-tufted grass/sedge | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Flame Heath | *Astroloma conostephioides* | small shrub | as EVC | B |
| small | Common Beard-heath | *Leucopogon virgatus* | small shrub | as EVC | B |
| small | Horny Cone-bush | *Isopogon ceratophyllus* | small shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Milkmaids | *Burchardia umbellata* | medium herb | as EVC | B |
| small | Bent Goodenia | *Goodenia geniculata* | medium herb | as EVC | B |
| small | Tall Sundew | *Drosera peltata ssp. auriculata* | medium herb | as EVC | B |
| small | Scented Sundew | *Drosera whittakeri ssp. aberrans* | small herb | as EVC | B |
| small | Variable Stinkweed | *Opercularia varia* | small herb | as EVC | B |
| small | Small Mat-rush | *Lomandra sororia* | medium tufted grass/sedge | as EVC | B |
| small | Wire Rapier-sedge | *Lepidosperma semiteres* | medium tufted grass/sedge | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Dwarf Mat-rush | *Lomandra nana* | medium tufted grass/sedge | as EVC | B |
| small | Tassel Rope-rush | *Hypolaena fastigiata* | medium non-tufted grass/sedge | as EVC | B |
| small | Downy Dodder-laurel | *Cassytha pubescens s.s.* | scrambler/climber | as EVC | B |
| small | Slender Dodder-laurel | *Cassytha glabella* | scrambler/climber | as EVC | B |
| small | Variable Prickly Grevillea | *Grevillea aquifolium* | scrambler/climber | as EVC | B |

### EVC 6: Sand Heathland

Sits: Deep infertile sand; treeless heath. Rows: 0 big, 7 medium, 18 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Prickly Tea-tree | *Leptospermum continentale* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Supple Spear-grass | *Austrostipa mollis* | large tufted grass/sedge | as EVC | B |
| medium | Thatch Saw-sedge | *Gahnia radula* | large non-tufted grass/sedge | as EVC | B |
| small | Smooth Parrot-pea | *Dillwynia glaberrima* | small shrub | as EVC | B |
| small | Common Beard-heath | *Leucopogon virgatus* | small shrub | as EVC | B |
| small | Common Rice-flower | *Pimelea humilis* | small shrub | as EVC | B |
| small | Flame Heath | *Astroloma conostephioides* | small shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Bent Goodenia | *Goodenia geniculata* | medium herb | as EVC | B |
| small | Pale Sundew | *Drosera peltata ssp. peltata* | medium herb | as EVC | B |
| small | Black Rapier-sedge | *Lepidosperma carphoides* | medium tufted grass/sedge | as EVC | B |
| small | Grey-beard Grass | *Amphipogon strictus var. setifer* | medium tufted grass/sedge | as EVC | B |
| small | Small Mat-rush | *Lomandra sororia* | medium tufted grass/sedge | as EVC | B |
| small | Bristly Wallaby-grass | *Austrodanthonia setacea* | medium tufted grass/sedge | as EVC | B |
| small | Tassel Rope-rush | *Hypolaena fastigiata* | medium non-tufted grass/sedge | as EVC | B |
| small | Slender Twine-rush | *Leptocarpus tenax* | medium non-tufted grass/sedge | as EVC | B |
| small | Common Scale-rush | *Lepyrodia muelleri* | medium non-tufted grass/sedge | as EVC | B |
| small | Matted Bog-sedge | *Schoenus breviculmis* | tiny tufted grass/sedge | as EVC | B |
| small | Slender Dodder-laurel | *Cassytha glabella* | scrambler/climber | as EVC | B |
| small | Variable Prickly Grevillea | *Grevillea aquifolium* | scrambler/climber | as EVC | B |

### EVC 20: Heathy Dry Forest

Sits: Shallow rocky skeletal soil; hills to ridge tops and steep slopes. Rows: 3 big, 8 medium, 26 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Brown Stringybark | *Eucalyptus baxteri s.l.* | canopy tree | as EVC | B |
| big | Messmate Stringybark | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Cherry Ballart | *Exocarpos cupressiformis* | understorey tree/large shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Common Correa | *Correa reflexa* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Thatch Saw-sedge | *Gahnia radula* | large non-tufted grass/sedge | as EVC | B |
| medium | Wiry Spear-grass | *Austrostipa muelleri* | large non-tufted grass/sedge | as EVC | B |
| medium | Austral Bracken | *Pteridium esculentum* | ground fern | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Common Flat-pea | *Platylobium obtusangulum* | small shrub | as EVC | B |
| small | Common Beard-heath | *Leucopogon virgatus* | small shrub | as EVC | B |
| small | Common Hovea | *Hovea heterophylla* | small shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Heath Xanthosia | *Xanthosia pusilla spp. agg.* | prostrate shrub | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Button Everlasting | *Helichrysum scorpioides* | medium herb | as EVC | B |
| small | Tall Sundew | *Drosera peltata ssp. auriculata* | medium herb | as EVC | B |
| small | Common Billy-buttons | *Craspedia glauca spp. agg.* | medium herb | as EVC | B |
| small | Scented Sundew | *Drosera whittakeri ssp. aberrans* | small herb | as EVC | B |
| small | Variable Stinkweed | *Opercularia varia* | small herb | as EVC | B |
| small | Hidden Violet | *Viola cleistogamoides* | small herb | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Wire Rapier-sedge | *Lepidosperma semiteres* | medium tufted grass/sedge | as EVC | B |
| small | Wattle Mat-rush | *Lomandra filiformis* | medium tufted grass/sedge | as EVC | B |
| small | Small-flower Mat-rush | *Lomandra micrantha s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Tassel Rope-rush | *Hypolaena fastigiata* | medium non-tufted grass/sedge | as EVC | B |
| small | Downy Dodder-laurel | *Cassytha pubescens s.s.* | scrambler/climber | as EVC | B |
| small | Slender Dodder-laurel | *Cassytha glabella* | scrambler/climber | as EVC | B |
| small | Variable Prickly Grevillea | *Grevillea aquifolium* | scrambler/climber | as EVC | B |
| small | Love Creeper | *Comesperma volubile* | scrambler/climber | as EVC | B |
| small | Common Apple-berry | *Billardiera scandens* | scrambler/climber | as EVC | B |

### EVC 28: Rocky Outcrop Shrubland

Sits: Exposed rock outcrops; soil shallow or absent. Rows: 0 big, 6 medium, 20 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Oyster Bay Pine | *Callitris rhomboidea* | medium shrub | as EVC | B |
| medium | Common Correa | *Correa reflexa* | medium shrub | as EVC | B |
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Cat's Claw Grevillea | *Grevillea alpina* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia sieberiana* | large tufted grass/sedge | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Rock Rose Guinea-flower | *Hibbertia cistiflora ssp. rostrata* | small shrub (flag r) | as EVC | B |
| small | Twisted Beard-heath | *Leucopogon glacialis* | small shrub | as EVC | B |
| small | Common Beard-heath | *Leucopogon virgatus* | small shrub | as EVC | B |
| small | Pine Heath | *Astroloma pinifolium* | prostrate shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Tall Sundew | *Drosera peltata ssp. auriculata* | medium herb | as EVC | B |
| small | Germander Raspwort | *Gonocarpus teucrioides s.l.* | medium herb | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Milkmaids | *Burchardia umbellata* | medium herb | as EVC | B |
| small | Grampians Trigger-plant | *Stylidium soboliferum* | small herb (flag r) | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Wire Rapier-sedge | *Lepidosperma semiteres* | medium tufted grass/sedge | as EVC | B |
| small | Variable Sword-sedge | *Lepidosperma laterale* | medium tufted grass/sedge | as EVC | B |
| small | Small Mat-rush | *Lomandra sororia* | medium tufted grass/sedge | as EVC | B |
| small | Curly Wig | *Caustis flexuosa* | medium non-tufted grass/sedge | as EVC | B |
| small | Hairy Rice-grass | *Tetrarrhena distichophylla* | medium non-tufted grass/sedge | as EVC | B |
| small | Tassel Rope-rush | *Hypolaena fastigiata* | medium non-tufted grass/sedge | as EVC | B |
| small | Variable Prickly Grevillea | *Grevillea aquifolium* | scrambler/climber | as EVC | B |

### EVC 192: Montane Rocky Shrubland

Sits: Rocky high peaks; well-drained skeletal sandy loam. Rows: 0 big, 5 medium, 12 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Rock Banksia | *Banksia saxicola* | medium shrub | as EVC | B |
| medium | Mountain Hickory Wattle | *Acacia obliquinervia* | medium shrub (flag r) | as EVC | B |
| medium | Snow Myrtle | *Calytrix alpestris* | medium shrub | as EVC | B |
| medium | Spike Wattle | *Acacia oxycedrus* | medium shrub | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia sieberiana* | large tufted grass/sedge | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Rosy Bush-pea | *Pultenaea subalpina* | small shrub (flag R r) | as EVC | B |
| small | Showy Parrot-pea | *Dillwynia sericea s.l.* | small shrub | as EVC | B |
| small | Hairy Boronia | *Boronia pilosa* | small shrub | as EVC | B |
| small | Pine Heath | *Astroloma pinifolium* | prostrate shrub | as EVC | B |
| small | Shade Raspwort | *Gonocarpus humilis* | medium herb | as EVC | B |
| small | Tall Sundew | *Drosera peltata ssp. auriculata* | medium herb | as EVC | B |
| small | Flat Cord-rush | *Eurychorda complanata* | medium tufted grass/sedge | as EVC | B |
| small | Grey Tussock-grass | *Poa sieberiana var. hirtella* | medium tufted grass/sedge | as EVC | B |
| small | Noah's Ark | *Poa clelandii* | medium tufted grass/sedge | as EVC | B |
| small | Grass Trigger-plant | *Stylidium graminifolium s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Downy Dodder-laurel | *Cassytha pubescens s.s.* | epiphyte | as EVC | B |

### EVC 193: Rocky Outcrop Herbland

Sits: Rock outcrops, damp winter and dry summer; mosaic with 28. Rows: 0 big, 7 medium, 14 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Oyster Bay Pine | *Callitris rhomboidea* | medium shrub | as EVC | B |
| medium | Wedge-leaf Hop-bush | *Dodonaea viscosa ssp. cuneata* | medium shrub | as EVC | B |
| medium | Spike Wattle | *Acacia oxycedrus* | medium shrub | as EVC | B |
| medium | Common Fringe-myrtle | *Calytrix tetragona* | medium shrub | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia sieberiana* | large tufted grass/sedge | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Austral Bracken | *Pteridium esculentum* | ground fern | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Common Rice-flower | *Pimelea humilis* | small shrub | as EVC | B |
| small | Smooth Parrot-pea | *Dillwynia glaberrima* | small shrub | as EVC | B |
| small | Twisted Beard-heath | *Leucopogon glacialis* | small shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Slender Platysace | *Platysace heterophylla* | medium herb | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Variable Sword-sedge | *Lepidosperma laterale* | medium tufted grass/sedge | as EVC | B |
| small | Wattle Mat-rush | *Lomandra filiformis* | medium tufted grass/sedge | as EVC | B |
| small | Wire Rapier-sedge | *Lepidosperma semiteres* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Downy Dodder-laurel | *Cassytha pubescens s.s.* | scrambler/climber | as EVC | B |
| small | Variable Prickly Grevillea | *Grevillea aquifolium* | scrambler/climber | as EVC | B |

### EVC 22: Grassy Dry Forest

Sits: Upper scree and scarp slopes of the range. Rows: 4 big, 10 medium, 29 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Red Stringybark | *Eucalyptus macrorhyncha* | canopy tree | as EVC | B |
| big | Messmate Stringybark | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Black Wattle | *Acacia mearnsii* | understorey tree/large shrub | as EVC | B |
| big | Blackwood | *Acacia melanoxylon* | understorey tree/large shrub | as EVC | B |
| medium | Prickly Broom-heath | *Monotoca scoparia* | medium shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Grey Everlasting | *Ozothamnus obcordatus* | medium shrub | as EVC | B |
| medium | Cat's Claw Grevillea | *Grevillea alpina* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Reed Bent-grass | *Deyeuxia quadriseta* | large tufted grass/sedge | as EVC | B |
| medium | Supple Spear-grass | *Austrostipa mollis* | large tufted grass/sedge | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia sieberiana* | large tufted grass/sedge | as EVC | B |
| medium | Green Rock-fern | *Cheilanthes austrotenuifolia* | ground fern | as EVC | B |
| medium | Austral Bracken | *Pteridium esculentum* | ground fern | as EVC | B |
| small | Common Rice-flower | *Pimelea humilis* | small shrub | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Common Hovea | *Hovea heterophylla* | small shrub | as EVC | B |
| small | Showy Parrot-pea | *Dillwynia sericea s.l.* | small shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Creeping Bossiaea | *Bossiaea prostrata* | prostrate shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Tall Bluebell | *Wahlenbergia stricta* | large herb | as EVC | B |
| small | Chocolate Lily | *Arthropodium strictum s.l.* | large herb | as EVC | B |
| small | Spotted Sun-orchid | *Thelymitra ixioides s.l.* | large herb | as EVC | B |
| small | Cinnamon Bells | *Gastrodia sesamoides s.l.* | large herb | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Tall Sundew | *Drosera peltata ssp. auriculata* | medium herb | as EVC | B |
| small | Milkmaids | *Burchardia umbellata* | medium herb | as EVC | B |
| small | Small St John's Wort | *Hypericum gramineum* | medium herb | as EVC | B |
| small | Stinking Pennywort | *Hydrocotyle laxiflora* | small herb | as EVC | B |
| small | Hidden Violet | *Viola cleistogamoides* | small herb | as EVC | B |
| small | Variable Stinkweed | *Opercularia varia* | small herb | as EVC | B |
| small | Shady Wood-sorrel | *Oxalis exilis* | small herb | as EVC | B |
| small | Grey Tussock-grass | *Poa sieberiana var. sieberiana* | medium tufted grass/sedge | as EVC | B |
| small | Wattle Mat-rush | *Lomandra filiformis* | medium tufted grass/sedge | as EVC | B |
| small | Common Plume-grass | *Dichelachne rara* | medium tufted grass/sedge | as EVC | B |
| small | Dwarf Mat-rush | *Lomandra nana* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Curly Wig | *Caustis flexuosa* | medium non-tufted grass/sedge | as EVC | B |
| small | Twining Fringe-lily | *Thysanotus patersonii* | scrambler/climber | as EVC | B |
| small | Common Apple-berry | *Billardiera scandens* | scrambler/climber | as EVC | B |
| small | Love Creeper | *Comesperma volubile* | scrambler/climber | as EVC | B |

### EVC 709: Scree-slope Woodland

Sits: Scree at cliff foot; shallow dry soil, small sandstone boulders. Rows: 1 big, 2 medium, 11 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Slender Cypress-pine | *Callitris gracilis ssp. murrayensis* | canopy tree | as EVC | B |
| medium | Sticky Hop-bush | *Dodonaea viscosa* | medium shrub | as EVC | B |
| medium | Supple Spear-grass | *Austrostipa mollis* | large tufted grass/sedge | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Sprawling Bluebell | *Wahlenbergia gracilis s.l.* | large herb | as EVC | B |
| small | Tall Bluebell | *Walenbergia stricta s.l.* | large herb | as EVC | B |
| small | Hairy plantain | *Plantago hispida* | medium herb | as EVC | B |
| small | Tall Raspwort | *Gonocarpus elatus* | medium herb | as EVC | B |
| small | Rough Bedstraw | *Galium gaudichaudii* | medium herb | as EVC | B |
| small | Austral Carrot | *Daucus glochidiatus* | medium herb | as EVC | B |
| small | Kangaroo Grass | *Themeda triandra* | medium tufted grass/sedge | as EVC | B |
| small | Rough Spear-grass | *Austrostipa scabra* | medium tufted grass/sedge | as EVC | B |
| small | Bristly Wallaby-grass | *Austrodanthonia setacea* | medium tufted grass/sedge | as EVC | B |
| small | Twining Glycine | *Glycine clandestina* | scrambler/climber | as EVC | B |

### EVC 8: Wet Heathland

Sits: Lower slopes, flats, hollows; poor soil, long waterlogging. Rows: 0 big, 9 medium, 20 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Prickly Tea-tree | *Leptospermum continentale* | medium shrub | as EVC | B |
| medium | Scented Paperbark | *Melaleuca squarrosa* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Pink Swamp-heath | *Sprengelia incarnata* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Button Grass | *Gymnoschoenus sphaerocephalus* | large tufted grass/sedge | as EVC | B |
| medium | Small Grass-tree | *Xanthorrhoea minor ssp. lutea* | large tufted grass/sedge | as EVC | B |
| medium | Thatch Saw-sedge | *Gahnia radula* | large non-tufted grass/sedge | as EVC | B |
| medium | Screw Fern | *Lindsaea linearis* | ground fern | as EVC | B |
| small | Smooth Parrot-pea | *Dillwynia glaberrima* | small shrub | as EVC | B |
| small | Showy Parrot-pea | *Dillwynia sericea s.l.* | small shrub | as EVC | B |
| small | Thready Bush-pea | *Pultenaea luehmannii* | small shrub (flag R r) | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Tall Yellow-eye | *Xyris operculata* | large herb | as EVC | B |
| small | Swamp Selaginella | *Selaginella uliginosa* | medium herb | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Pale Sundew | *Drosera peltata ssp. peltata* | medium herb | as EVC | B |
| small | Forked Sundew | *Drosera binata* | medium herb | as EVC | B |
| small | Scented Sundew | *Drosera whittakeri ssp. aberrans* | small herb | as EVC | B |
| small | Tiny Sundew | *Drosera pygmaea* | small herb | as EVC | B |
| small | Flat Cord-rush | *Eurychorda complanata* | medium tufted grass/sedge | as EVC | B |
| small | Long Purple-flag | *Patersonia occidentalis* | medium tufted grass/sedge | as EVC | B |
| small | Grass Trigger-plant | *Stylidium graminifolium s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Hair Sedge | *Tetraria capillaris* | medium tufted grass/sedge | as EVC | B |
| small | Slender Twine-rush | *Leptocarpus tenax* | medium non-tufted grass/sedge | as EVC | B |
| small | Spreading Rope-rush | *Empodisma minus* | medium non-tufted grass/sedge | as EVC | B |
| small | Branching Scale-rush | *Sporadanthus tasmanicus* | medium non-tufted grass/sedge | as EVC | B |
| small | Common Scale-rush | *Lepyrodia muelleri* | medium non-tufted grass/sedge | as EVC | B |
| small | Slender Dodder-laurel | *Cassytha glabella* | scrambler/climber | as EVC | B |

### EVC 184: Montane Wet Heathland

Sits: Wet soaks, narrow gullies, creek heads on the Major Mitchell Plateau. Rows: 0 big, 5 medium, 10 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Shiny Tea-tree | *Leptospermum turbinatum* | medium shrub (flag r) | as EVC | B |
| medium | Swamp Honey-myrtle | *Melaleuca squamea* | medium shrub | as EVC | B |
| medium | Prickly Tea-tree | *Leptospermum continentale* | medium shrub | as EVC | B |
| medium | Pink Swamp-heath | *Sprengelia incarnata* | medium shrub | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia sieberiana* | large tufted grass/sedge | as EVC | B |
| small | Showy Parrot-pea | *Dillwynia sericea s.l.* | small shrub | as EVC | B |
| small | Rosy Bush-pea | *Pultenaea subalpina* | small shrub (flag R r) | as EVC | B |
| small | Hairy Boronia | *Boronia pilosa* | small shrub | as EVC | B |
| small | Fairies' Aprons | *Utricularia dichotoma s.l.* | medium herb | as EVC | B |
| small | Flat Cord-rush | *Eurychorda complanata* | medium tufted grass/sedge | as EVC | B |
| small | Noah's Ark | *Poa clelandii* | medium tufted grass/sedge | as EVC | B |
| small | Common Rapier-sedge | *Lepidosperma filiforme* | medium tufted grass/sedge | as EVC | B |
| small | Grey-beard Grass | *Amphipogon strictus var. setifer* | medium tufted grass/sedge | as EVC | B |
| small | Branching Scale-rush | *Sporadanthus tasmanicus* | medium non-tufted grass/sedge | as EVC | B |
| small | Spreading Rope-rush | *Empodisma minus* | medium non-tufted grass/sedge | as EVC | B |

### EVC 19: Riparian Shrubland

Sits: Rocky stream beds, banks and gorges. Rows: 0 big, 6 medium, 9 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Woolly Tea-tree | *Leptospermum lanigerum* | medium shrub | as EVC | B |
| medium | Tree Violet | *Hymenanthera dentata s.l.* | medium shrub | as EVC | B |
| medium | Tall Sedge | *Carex appressa* | large tufted grass/sedge | as EVC | B |
| medium | Common Tussock-grass | *Poa labillardierei* | large tufted grass/sedge | as EVC | B |
| medium | Spiny-headed Mat-rush | *Lomandra longifolia* | large tufted grass/sedge | as EVC | B |
| medium | Fishbone Water-fern | *Blechnum nudum* | ground fern | as EVC | B |
| small | Slender Knotweed | *Persicaria decipiens* | large herb | as EVC | B |
| small | Hairy Pennywort | *Hydrocotyle hirta* | medium herb | as EVC | B |
| small | Small Poranthera | *Poranthera microphylla* | medium herb | as EVC | B |
| small | Grassland Wood-sorrel | *Oxalis perennans* | medium herb | as EVC | B |
| small | Kidney-weed | *Dichondra repens* | small herb | as EVC | B |
| small | Variable Sword-sedge | *Lepidosperma laterale* | medium tufted grass/sedge | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Small-leaved Clematis | *Clematis microphylla* | scrambler/climber | as EVC | B |

### EVC 285: Dry Creekline Woodland

Sits: Small dry creeks running north and west from the range; coarse sand. Rows: 3 big, 5 medium, 16 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Messmate Stringybark | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Bundy | *Eucalyptus goniocalyx s.l.* | canopy tree | as EVC | B |
| big | Rough-barked Manna Gum | *Eucalyptus viminalis ssp. cygnetensis* | canopy tree | as EVC | B |
| medium | Totem Poles | *Melaleuca decussata* | medium shrub | as EVC | B |
| medium | Prickly Tea-tree | *Leptospermum continentale* | medium shrub | as EVC | B |
| medium | Sticky Hop-bush | *Dodonaea viscosa* | medium shrub | as EVC | B |
| medium | Common Fringe-myrtle | *Calytrix tetragona* | medium shrub | as EVC | B |
| medium | Pale Rush | *Juncus pallidus* | large tufted grass/sedge | as EVC | B |
| small | Slender Fireweed | *Senecio tenuiflorus* | large herb | as EVC | B |
| small | Ivy-leaf Violet | *Viola hederacea sensu Entwisle (1996)* | medium herb | as EVC | B |
| small | Tall Raspwort | *Gonocarpus elatus* | medium herb | as EVC | B |
| small | Rough Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Bidgee-widgee | *Acaena novae-zelandiae* | medium herb | as EVC | B |
| small | Stinking Pennywort | *Hydrocotyle laxiflora* | small herb | as EVC | B |
| small | Small Pennywort | *Hydrocotyle callicarpa* | small herb | as EVC | B |
| small | Swamp Goodenia | *Goodenia humilis* | small herb | as EVC | B |
| small | Variable Sword-sedge | *Lepidosperma laterale* | medium tufted grass/sedge | as EVC | B |
| small | Soft Tussock-grass | *Poa morrisii* | medium tufted grass/sedge | as EVC | B |
| small | Broad-leaf Rush | *Juncus planifolius* | medium tufted grass/sedge | as EVC | B |
| small | Loose-flower Rush | *Juncus pauciflorus* | medium tufted grass/sedge | as EVC | B |
| small | Slender Tussock-grass | *Poa tenera* | medium non-tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Hairy Centrolepis | *Centrolepis strigosa ssp. strigosa* | tiny tufted grass/sedge | as EVC | B |
| small | Pointed Centrolepis | *Centrolepis aristata* | tiny tufted grass/sedge | as EVC | B |

### EVC 3: Damp Sands Herb-rich Woodland

Sits: Flat or undulating; deep sand or loam over heavier subsoil. Rows: 6 big, 8 medium, 15 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Wimmera Scentbark | *Eucalyptus sabulosa* | canopy tree | as EVC | B |
| big | Messmate Stringybark | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Swamp Gum | *Eucalyptus ovata* | canopy tree | as EVC | B |
| big | Black Wattle | *Acacia mearnsii* | understorey tree/large shrub | as EVC | B |
| big | Blackwood | *Acacia melanoxylon* | understorey tree/large shrub | as EVC | B |
| big | Wirilda | *Acacia retinodes var. retinodes* | understorey tree/large shrub | as EVC | B |
| medium | Prickly Tea-tree | *Leptospermum continentale* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Prickly Coprosma | *Coprosma quadrifida* | medium shrub | as EVC | B |
| medium | Manuka | *Leptospermum scoparium* | medium shrub | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia sieberiana* | large tufted grass/sedge | as EVC | B |
| medium | Tall Sedge | *Carex appressa* | large tufted grass/sedge | as EVC | B |
| medium | Austral Bracken | *Pteridium esculentum* | ground fern | as EVC | B |
| medium | Necklace Fern | *Asplenium flabellifolium* | ground fern | as EVC | B |
| small | Flame Heath | *Astroloma conostephioides* | small shrub | as EVC | B |
| small | Erect Guinea-flower | *Hibbertia riparia* | small shrub | as EVC | B |
| small | Broom Spurge | *Amperea xiphoclada var. xiphoclada* | small shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Common Lagenifera | *Lagenophora stipitata* | medium herb | as EVC | B |
| small | Ivy-leaf Violet | *Viola hederacea sensu Willis (1972)* | medium herb | as EVC | B |
| small | Small St John's Wort | *Hypericum gramineum* | medium herb | as EVC | B |
| small | Small Poranthera | *Poranthera microphylla* | medium herb | as EVC | B |
| small | Kidney-weed | *Dichondra repens* | small herb | as EVC | B |
| small | Common Woodruff | *Asperula conferta* | small herb | as EVC | B |
| small | Yellow Pennywort | *Hydrocotyle foveolata* | small herb | as EVC | B |
| small | Common Woodrush | *Luzula meridionalis var. flaccida* | medium tufted grass/sedge | as EVC | B |
| small | Spiny-headed Mat-rush | *Lomandra longifolia* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |

### EVC 882: Shallow Sands Woodland

Sits: Between plains and sand dunes; sand over clay. Rows: 3 big, 6 medium, 26 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Yellow Gum | *Eucalyptus leucoxylon* | canopy tree | as EVC | B |
| big | Swamp Gum | *Eucalyptus ovata* | canopy tree | as EVC | B |
| big | Drooping Sheoke | *Allocasuarina verticillata* | understorey tree/large shrub | as EVC | B |
| medium | Common Fringe-myrtle | *Calytrix tetragona* | medium shrub | as EVC | B |
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Prickly Moses | *Acacia verticillata* | medium shrub | as EVC | B |
| medium | Supple Spear-grass | *Austrostipa mollis* | large tufted grass/sedge | as EVC | B |
| medium | Tufted Grass-tree | *Xanthorrhoea caespitosa* | large tufted grass/sedge (flag r) | as EVC | B |
| small | Upright Guinea-flower | *Hibbertia stricta s.l.* | small shrub | as EVC | B |
| small | Flame Heath | *Astroloma conostephioides* | small shrub | as EVC | B |
| small | Horny Cone-bush | *Isopogon ceratophyllus* | small shrub | as EVC | B |
| small | Common Beard-heath | *Leucopogon virgatus* | small shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Creeping Bossiaea | *Bossiaea prostrata* | prostrate shrub | as EVC | B |
| small | Slender Fireweed | *Senecio tenuiflorus* | large herb | as EVC | B |
| small | Cotton Fireweed | *Senecio quadridentatus* | large herb | as EVC | B |
| small | Pale Sundew | *Drosera peltata ssp. peltata* | medium herb | as EVC | B |
| small | Sheep's Burr | *Acaena echinata* | medium herb | as EVC | B |
| small | Stinking Pennywort | *Hydrocotyle laxiflora* | small herb | as EVC | B |
| small | Small Wrinklewort | *Siloxerus multiflorus* | small herb | as EVC | B |
| small | Wiry Mitrewort | *Phyllangium divergens* | small herb | as EVC | B |
| small | Running Postman | *Kennedia prostrata* | small herb | as EVC | B |
| small | Common Bog-sedge | *Schoenus apogon* | medium tufted grass/sedge | as EVC | B |
| small | Kneed Wallaby-grass | *Austrodanthonia geniculata* | medium tufted grass/sedge | as EVC | B |
| small | Black Rapier-sedge | *Lepidosperma carphoides* | medium tufted grass/sedge | as EVC | B |
| small | Fox-tail Mulga-grass | *Neurachne alopecuroidea* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Common Onion-orchid | *Microtis unifolia* | medium non-tufted grass/sedge | as EVC | B |
| small | Pointed Centrolepis | *Centrolepis aristata* | tiny tufted grass/sedge | as EVC | B |
| small | Hairy Centrolepis | *Centrolepis strigosa ssp. strigosa* | tiny tufted grass/sedge | as EVC | B |
| small | Dwarf Aphelia | *Aphelia pumilio* | tiny tufted grass/sedge | as EVC | B |
| small | Matted Bog-sedge | *Schoenus breviculmis* | tiny tufted grass/sedge | as EVC | B |
| small | Twining Fringe-lily | *Thysanotus patersonii* | scrambler/climber | as EVC | B |

### EVC 704: Lateritic Woodland

Sits: Gently undulating to flat; shallow poor iron-rich soil. Rows: 5 big, 8 medium, 33 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Yellow Gum | *Eucalyptus leucoxylon* | canopy tree | as EVC | B |
| big | Shining Peppermint | *Eucalyptus willisii* | canopy tree | as EVC | B |
| big | Rough-barked Manna-gum | *Eucalyptus viminalis ssp. cygnetensis* | canopy tree | as EVC | B |
| big | Yellow Box | *Eucalyptus melliodora* | canopy tree | as EVC | B |
| big | Desert Stringybark | *Eucalyptus arenacea* | canopy tree | as EVC | B |
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Cat's Claw Grevillea | *Grevillea alpina* | medium shrub | as EVC | B |
| medium | Daphne Heath | *Brachyloma daphnoides* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Austral Grass-tree | *Xanthorrhoea australis* | large tufted grass/sedge | as EVC | B |
| medium | Supple Spear-grass | *Austrostipa mollis* | large tufted grass/sedge | as EVC | B |
| medium | Thatch Saw-sedge | *Gahnia radula* | large tufted grass/sedge | as EVC | B |
| medium | Small Grass-tree | *Xanthorrhoea minor ssp. lutea* | large tufted grass/sedge | as EVC | B |
| small | Common Rice-flower | *Pimelea humilis* | small shrub | as EVC | B |
| small | Flame Heath | *Astroloma conostephioides* | small shrub | as EVC | B |
| small | Upright Guinea-flower | *Hibbertia stricta s.l.* | small shrub | as EVC | B |
| small | Showy Parrot-pea | *Dillwynia sericea s.l.* | small shrub | as EVC | B |
| small | Cranberry Heath | *Astroloma humifusum* | prostrate shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Creeping Bossiaea | *Bossiaea prostrata* | prostrate shrub | as EVC | B |
| small | Ixodia | *Ixodia achillaeoides ssp. alata* | large herb | as EVC | B |
| small | Pale Sundew | *Drosera peltata ssp. peltata* | medium herb | as EVC | B |
| small | Blue Stars | *Chamaescilla corymbosa var. corymbosa* | medium herb | as EVC | B |
| small | Milkmaids | *Burchardia umbellata* | medium herb | as EVC | B |
| small | Stinking Pennywort | *Hydrocotyle laxiflora* | small herb | as EVC | B |
| small | Scarlet Sundew | *Drosera glanduligera* | small herb | as EVC | B |
| small | Small Wrinklewort | *Siloxerus multiflorus* | small herb | as EVC | B |
| small | Hidden Violet | *Viola cleistogamoides* | small herb | as EVC | B |
| small | Long-hair Plume-grass | *Dichelachne crinita* | medium tufted grass/sedge | as EVC | B |
| small | Five-awned Spear-grass | *Pentapogon quadrifidus* | medium tufted grass/sedge | as EVC | B |
| small | Fox-tail Mulga-grass | *Neurachne alopecuroidea* | medium tufted grass/sedge | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Scale Shedder | *Lepidobolus drapetocoleus* | medium non-tufted grass/sedge | as EVC | B |
| small | Tassel Rope-rush | *Hypolaena fastigiata* | medium non-tufted grass/sedge | as EVC | B |
| small | Hairy Centrolepis | *Centrolepis strigosa ssp. strigosa* | tiny tufted grass/sedge | as EVC | B |
| small | Pointed Centrolepis | *Centrolepis aristata* | tiny tufted grass/sedge | as EVC | B |
| small | Matted Bog-sedge | *Schoenus breviculmis* | tiny tufted grass/sedge | as EVC | B |
| small | Little Club-sedge | *Isolepis marginata* | tiny tufted grass/sedge | as EVC | B |
| small | Box Mistletoe | *Amyema miquelii* | epiphyte | as EVC | B |
| small | Twining Fringe-lily | *Thysanotus patersonii* | scrambler/climber | as EVC | B |
| small | Variable Prickly Grevillea | *Grevillea aquifolium* | scrambler/climber | as EVC | B |
| small | Climbing Sundew | *Drosera macrantha* | scrambler/climber | as EVC | B |
| small | Downy Dodder-laurel | *Cassytha pubescens s.s.* | scrambler/climber | as EVC | B |
| small | Slender Dodder-laurel | *Cassytha glabella* | scrambler/climber | as EVC | B |

### EVC 710: Damp Heathland

Sits: Seasonally waterlogged, low nutrients. Rows: 0 big, 5 medium, 17 small. **No big species listed (see rule note).**

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| medium | Prickly Tea-tree | *Leptospermum continentale* | medium shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Silver Banksia | *Banksia marginata* | medium shrub | as EVC | B |
| medium | Heath Tea-tree | *Leptospermum myrsinoides* | medium shrub | as EVC | B |
| medium | Red-fruit Saw-sedge | *Gahnia siberiana* | large tufted grass/sedge | as EVC | B |
| small | Rigid Bush-pea | *Pultenaea stricta* | small shrub | as EVC | B |
| small | Bundled Guinea-flower | *Hibbertia fasciculata var. prostrata* | small shrub | as EVC | B |
| small | Smooth Parrot-pea | *Dillwynia glaberrima* | small shrub | as EVC | B |
| small | Twisted Beard-heath | *Leucopogon glacialis* | small shrub | as EVC | B |
| small | Cut-leaf Xanthosia | *Xanthosia dissecta s.l.* | prostrate shrub | as EVC | B |
| small | Common Raspwort | *Gonocarpus tetragynus* | medium herb | as EVC | B |
| small | Blunt Everlasting | *Argentipallium obtusifolium* | medium herb | as EVC | B |
| small | Tall Sundew | *Drosera peltata ssp. auriculata* | medium herb | as EVC | B |
| small | Swamp Selaginella | *Selaginella uliginosa* | medium herb | as EVC | B |
| small | Tiny Sundew | *Drosera pygmaea* | small herb | as EVC | B |
| small | Short Purple-flag | *Patersonia fragilis* | medium tufted grass/sedge | as EVC | B |
| small | Common Bog-sedge | *Schoenus apogon* | medium tufted grass/sedge | as EVC | B |
| small | Tassel Rope-rush | *Hypolaena fastigiata* | medium non-tufted grass/sedge | as EVC | B |
| small | Slender Twine-rush | *Leptocarpus tenax* | medium non-tufted grass/sedge | as EVC | B |
| small | Square Twig-sedge | *Baumea tetragona* | medium non-tufted grass/sedge | as EVC | B |
| small | Downy Dodder-laurel | *Cassytha pubescens s.s.* | scrambler/climber | as EVC | B |
| small | Slender Dodder-laurel | *Cassytha glabella* | scrambler/climber | as EVC | B |

### EVC 30: Wet Forest

Sits: South-facing steep narrow gullies; wet, shaded. Rows: 7 big, 10 medium, 12 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Messmate | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Mountain Grey-gum | *Eucalyptus cypellocarpa* | canopy tree | as EVC | B |
| big | Swamp Gum | *Eucalyptus ovata* | canopy tree | as EVC | B |
| big | Grampians Pomaderris | *Pomaderris apetala ssp. apetala* | understorey tree/large shrub | as EVC | B |
| big | Blackwood | *Acacia melanoxylon* | understorey tree/large shrub | as EVC | B |
| big | Soft Tree-fern | *Dicksonia antarctica* | tree fern | as EVC | B |
| big | Austral King-fern | *Todea barbara* | tree fern | as EVC | B |
| medium | Prickly Currant-bush | *Coprosma quadrifida* | medium shrub | as EVC | B |
| medium | Narrow-leaf Wattle | *Acacia mucronata ssp. longifolia* | medium shrub | as EVC | B |
| medium | Rough Coprosma | *Coprosma hirtella* | medium shrub | as EVC | B |
| medium | Glossy Hovea | *Hovea corricikae* | medium shrub | as EVC | B |
| medium | Tall Sedge | *Carex appressa* | large tufted grass/sedge | as EVC | B |
| medium | Forest Wire-grass | *Tetrarrhena juncea* | large non-tufted grass/sedge | as EVC | B |
| medium | Fishbone Water-fern | *Blechnum nudum* | ground fern | as EVC | B |
| medium | Mother Shield-fern | *Polystichum proliferum* | ground fern | as EVC | B |
| medium | Hard Water-fern | *Blechnum wattsii* | ground fern | as EVC | B |
| medium | Bat's Wing Fern | *Histiopteris incisa* | ground fern | as EVC | B |
| small | Small-leaf Bramble | *Rubus parvifolius* | small shrub | as EVC | B |
| small | White Elderberry | *Sambucus gaudichaudiana* | large herb | as EVC | B |
| small | Indian Weed | *Sigesbeckia orientalis ssp. orientalis* | large herb | as EVC | B |
| small | Forest Starwort | *Stellaria flaccida* | medium herb | as EVC | B |
| small | Bidgee-widgee | *Acaena novae-zelandiae* | medium herb | as EVC | B |
| small | Common Cudweed | *Euchiton involucratus s.l.* | medium herb | as EVC | B |
| small | Hairy Pennywort | *Hydrocotyle hirta* | medium herb | as EVC | B |
| small | Common Tussock-grass | *Poa labillardierei* | medium tufted grass/sedge | as EVC | B |
| small | Slender Tussock-grass | *Poa tenera* | medium non-tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Kangaroo Fern | *Microsorum pustulatum ssp. pustulatum* | epiphyte | as EVC | B |
| small | Mountain Clematis | *Clematis aristata* | scrambler/climber | as EVC | B |

### EVC 23: Herb-rich Foothill Forest

Sits: Lower slopes and gullies facing east or south; fertile, well drained. Rows: 4 big, 11 medium, 25 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Messmate Stringybark | *Eucalyptus obliqua* | canopy tree | as EVC | B |
| big | Mountain Grey-gum | *Eucalyptus cypellocarpa* | canopy tree | as EVC | B |
| big | Swamp Gum | *Eucalyptus ovata* | canopy tree | as EVC | B |
| big | Blackwood | *Acacia melanoxylon* | understorey tree/large shrub | as EVC | B |
| medium | Rough Coprosma | *Coprosma hirtella* | medium shrub | as EVC | B |
| medium | Manuka | *Leptospermum scoparium* | medium shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Hairy Correa | *Correa aemula* | medium shrub (flag r) | as EVC | B |
| medium | Common Tussock-grass | *Poa labillardierei* | large tufted grass/sedge | as EVC | B |
| medium | Spiny-headed Mat-rush | *Lomandra longifolia* | large tufted grass/sedge | as EVC | B |
| medium | Thatch Saw-sedge | *Gahnia radula* | large non-tufted grass/sedge | as EVC | B |
| medium | Austral Bracken | *Pteridium esculentum* | ground fern | as EVC | B |
| medium | Mother Shield-fern | *Polystichum proliferum* | ground fern | as EVC | B |
| medium | Necklace Fern | *Asplenium flabellifolium* | ground fern | as EVC | B |
| medium | Common Maidenhair | *Adiantum aethiopicum* | ground fern | as EVC | B |
| small | Pink-bells | *Tetratheca ciliata* | small shrub | as EVC | B |
| small | Curved Rice-flower | *Pimelea curviflora s.l.* | small shrub | as EVC | B |
| small | Silky Daisy-bush | *Olearia myrsinoides* | small shrub | as EVC | B |
| small | Golden Heath | *Styphelia adscendens* | prostrate shrub | as EVC | B |
| small | Creeping Bossiaea | *Bossiaea prostrata* | prostrate shrub | as EVC | B |
| small | Forest Mint | *Mentha laxiflora* | large herb | as EVC | B |
| small | Cotton Fireweed | *Senecio quadridentatus* | large herb | as EVC | B |
| small | Tall Bluebell | *Wahlenbergia stricta* | large herb | as EVC | B |
| small | Slender Fireweed | *Senecio tenuiflorus* | large herb | as EVC | B |
| small | Prickly Starwort | *Stellaria pungens* | medium herb | as EVC | B |
| small | Cinquefoil Cranesbill | *Geranium potentilloides* | medium herb | as EVC | B |
| small | Ivy-leaf Violet | *Viola hederacea sensu Willis (1972)* | medium herb | as EVC | B |
| small | Kidney-weed | *Dichondra repens* | small herb | as EVC | B |
| small | Shining Pennywort | *Hydrocotyle sibthorpioides* | small herb | as EVC | B |
| small | Slender Swainson-pea | *Swainsona brachycarpa* | small herb (flag v) | as EVC | B |
| small | Common Bird-orchid | *Chiloglottis gunnii s.l.* | small herb | as EVC | B |
| small | Wattle Mat-rush | *Lomandra filiformis ssp. coriacea* | medium tufted grass/sedge | as EVC | B |
| small | Grass Trigger-plant | *Stylidium graminifolium s.l.* | medium tufted grass/sedge | as EVC | B |
| small | Common Woodrush | *Luzula meridionalis var. flaccida* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Slender Tussock-grass | *Poa tenera* | medium non-tufted grass/sedge | as EVC | B |
| small | Coarse Dodder-laurel | *Cassytha melantha* | scrambler/climber | as EVC | B |
| small | Mountain Clematis | *Clematis aristata* | scrambler/climber | as EVC | B |
| small | Love Creeper | *Comesperma volubile* | scrambler/climber | as EVC | B |
| small | Common Apple-berry | *Billardiera scandens* | scrambler/climber | as EVC | B |

### EVC 37: Montane Grassy Woodland

Sits: Montane heights; moderately fertile soil. Rows: 2 big, 5 medium, 18 small.

| Layer | Common name | Scientific name | Form (source label) | Where | Src |
|---|---|---|---|---|---|
| big | Grampians Sally | *Eucalyptus pauciflora ssp. parvifructa* | canopy tree | as EVC | B |
| big | Brown Stringybark | *Eucalyptus baxteri s.l.* | canopy tree | as EVC | B |
| medium | Blackwood | *Acacia melanoxylon* | medium shrub | as EVC | B |
| medium | Hedge Wattle | *Acacia paradoxa* | medium shrub | as EVC | B |
| medium | Common Heath | *Epacris impressa* | medium shrub | as EVC | B |
| medium | Manuka | *Leptospermum scoparium* | medium shrub | as EVC | B |
| medium | Spiny-headed Mat-rush | *Lomandra longifolia* | large tufted grass/sedge | as EVC | B |
| small | Thin-leaf Wattle | *Acacia aculeatissima* | small shrub | as EVC | B |
| small | Showy Parrot-pea | *Dillwynia sericea s.l.* | small shrub | as EVC | B |
| small | Common Rice-flower | *Pimelea humilis* | small shrub | as EVC | B |
| small | Honey-pots | *Acrotriche serrulata* | prostrate shrub | as EVC | B |
| small | Pine Heath | *Astroloma pinifolium* | prostrate shrub | as EVC | B |
| small | Common Everlasting | *Chrysocephalum apiculatum s.l.* | large herb | as EVC | B |
| small | Blue Pincushion | *Brunonia australis* | medium herb | as EVC | B |
| small | Austral Carrot | *Daucus glochidiatus* | medium herb | as EVC | B |
| small | Pale Sundew | *Drosera peltata* | medium herb | as EVC | B |
| small | Hairy Pennywort | *Hydrocotyle hirta* | medium herb | as EVC | B |
| small | Kidney-weed | *Dichondra repens* | small herb | as EVC | B |
| small | Scented Sundew | *Drosera whittakerii ssp. aberrans* | small herb | as EVC | B |
| small | Common Tussock-grass | *Poa labillardierei* | medium tufted grass/sedge | as EVC | B |
| small | Wattle Mat-rush | *Lomadra filiformis* | medium tufted grass/sedge | as EVC | B |
| small | Kangaroo Grass | *Themeda triandra* | medium tufted grass/sedge | as EVC | B |
| small | Black-anther Flax-lily | *Dianella revoluta* | medium tufted grass/sedge | as EVC | B |
| small | Weeping Grass | *Microlaena stipoides var. stipoides* | medium non-tufted grass/sedge | as EVC | B |
| small | Hairy Centrolepis | *Centrolepis strigosa ssp. strigosa* | tiny tufted grass/sedge | as EVC | B |

---

### 7. Cross-check against VicFlora [V]

VicFlora's Grampians page lists plant groups by community, not by EVC number, and gives no heights. It agrees with [B] on the main trees (Brown Stringybark *Eucalyptus baxteri*, Messmate *E. obliqua*), on Austral Grass-tree and on Silver Banksia. It also names trees [B] does not list for EVC 48: *E. aromaphloia*, *E. goniocalyx* and *E. willisii* for heath woodland. I did not add them: the page does not tie them to EVC 48. Conflict recorded, not resolved.

### 8. Hand-off: how M06 would use this (recommendation; `Plan.md` not edited)

- **One row, one scatter entry.** Each (EVC, layer) pair becomes one scatter layer; each species row in it is one weighted choice for a mesh. 19 EVCs by 3 layers gives at most 57 layers, fewer where an EVC has no big plants.
- **Order:** place big first, medium next, small last (video method). Give each layer its own noise so they clump apart.
- **Rock:** the big layer of rock EVCs (28, 192, 193) and of cliff and scree uses the rock rows in section 5, not trees.
- **Picking species:** M06 chooses about 3 big and 3 to 5 medium meshes per EVC from these rows. The benchmark gives a cover percentage per plant form (in the source PDF, not copied here); it could set how many to pick. Flagged for the author.
- **What the `Plan.md` rule table still needs** (the author approves any edit):
  1. an elevation band and slope range per EVC (not stated in [B]; would come from intersecting the EVC map with the Vicmap height map);
  2. trim the list to window A (chosen 2026-11-17);
  3. [B] licence: non-commercial-only accepted by the author 2026-11-17;
  4. size cut-offs in metres for the three layers and for rock;
  5. a credits line for any open source used.

### 9. Open questions (placeholders, nothing guessed)

- Licence (accepted by the author 2026-11-17, personal research project, nothing ships; original question kept): is it acceptable to use the names and plant forms from [B] (non-commercial only) as research facts, with no table or text shipped? If not, is there an open source of species lists per EVC? I found no benchmark tables on DataVic (`unverified`).
- Which 4 x 4 km window? Answered 2026-11-17: A (Mount William ridge). Was needed to trim the EVC list and to cover the plains EVCs if the window includes them.
- Should Oyster Bay Pine (medium by label in EVCs 28 and 193) count as big instead?
- Where does each species sit by elevation and slope? Not stated in any source read. Needs the EVC map and height map.
- Should *E. aromaphloia*, *E. goniocalyx* and *E. willisii* (VicFlora) be added to the big layer of EVC 48? Needs a source tying them to that EVC.
- Sizes in metres for big, medium and small and for rock: not stated.
- Meaning of the r, R and v marks in [B]: `unverified`.
- Does the benchmark's list of typical species match what the Patch should show (before 1750, or today)? Author's call, as in the data-sources doc.
