# Grampians data sources and licences

Researched 2026-11-13. Only the owners' own pages (DataVic, Victoria's Vicmap metadata, Geoscience Australia, OSMF, creativecommons.org) count as evidence here. I am not a lawyer; nothing below is legal advice.

## Summary

- Every Victorian dataset we want is listed as **CC BY 4.0** (a licence that lets you reuse and adapt the data, even commercially, if you credit the owner, link the licence and say what you changed).
- The two we already planned on are fine: **Vicmap 10 m height map** and the **EVC vegetation layer**. Both are CC BY 4.0 on DataVic.
- **Geology maps:** DataVic says CC BY 4.0, but the Victorian metadata record for the same layer says "interested parties are required to enter into a licence agreement". The two disagree. Ask the Geological Survey of Victoria before relying on it.
- **Geoscience Australia 5 m height map:** CC BY 4.0 (GA's own record). It has no Grampians coverage: NoData at every tested point (2026-11-17, per Plan.md; test method not recorded).
- **ELVIS LiDAR** (very detailed laser-scanned height data): licence is per tile. Victoria says some are non-commercial only. The 2022 "Grampians LiDAR" record states no licence. Treat as look-at-only.
- **OpenStreetMap:** my answer is **avoid** in anything we ship. The Patch is made-up terrain, so it gains almost nothing from OSM and risks share-alike rules.
- For the Patch: ship only rule numbers plus a credits screen. No raw data ships. Every source below gets a credit line anyway; it costs nothing.

## Which source feeds what

```mermaid
flowchart LR
    DEM10[Vicmap 10 m height map<br/>CC BY 4.0] -->|slope and height stats| RN[Rule numbers]
    EVC[EVC vegetation layer<br/>CC BY 4.0] -->|plant mix per band| RN
    GEO[Victorian geology 1:250,000<br/>licence unclear] -->|rock types, M03 check| RN
    GA5[GA 5 m height map<br/>CC BY 4.0, no Grampians coverage] -.->|optional cross-check| RN
    LIDAR[ELVIS LiDAR<br/>per-tile licence] -.->|look at only| REF[Reference only]
    OSM[OpenStreetMap<br/>ODbL] -.->|avoid| REF
    RN -->|ship in app| APP[Patch generator]
    CR[Credits screen] -->|ship in app| APP
    DEM10 --> CR
    EVC --> CR
    GEO --> CR
```

Solid arrows ship. Dotted arrows are reference only. Simplified: the offline step that makes rule numbers is not built yet.

## Sources

"Ship" means the rule numbers made from it ship, never the raw data (Plan.md, Real-data pipeline).

| Source | Format | Grampians coverage | Licence (owner's page) | Attribution string | Ship or reference |
|--------|--------|--------------------|------------------------|--------------------|-------------------|
| Vicmap Elevation DEM 10 m (a DEM is a grid of ground heights) | GeoTIFF, ECW, TIFF, JPEG, JPEG 2000 on DataVic; ESRI Grid in the metadata | Whole of Victoria | CC BY 4.0 [DataVic](https://discover.data.vic.gov.au/dataset/e28c6ecb-b2f7-4fe1-99df-e1d7e89d0dc0) | None on DataVic. Metadata record proposes: "Vicmap Help (Department of Transport and Planning) (2022)", Vicmap Elevation DEM 10m ([record](https://metashare.maps.vic.gov.au/geonetwork/srv/api/records/2fd9d712-5407-51df-bc75-bb13d37499af); auto-generated) | Ship rule numbers |
| EVC layer: Native Vegetation Modelled 2005 EVCs with Bioregional Conservation Status (EVC is Ecological Vegetation Class, Victoria's plant community types) | SHP, GDB, TAB, DWG, DXF, MIF; WMS/WFS | Whole of Victoria. Modelled "before 1750" plant types, not today's | CC BY 4.0 [DataVic](https://discover.data.vic.gov.au/dataset/native-vegetation-modelled-2005-ecological-vegetation-classes-with-bioregional-conservation-sta) | None on the page. Publisher: Department of Energy, Environment and Climate Action (DEECA). Wording below is **proposed** | Ship rule numbers |
| Victorian geology maps, Seamless Geology 1:250,000 (rock-unit polygons) | SHP, GDB, DXF, MIF, TAB; WMS/WFS | Footprint roughly 141 to 150 E, 34 to 39 S on the overview image, so it includes the Grampians (inferred from a map URL parameter; **unverified**) | DataVic: CC BY 4.0. Metadata record: CC BY 4.0 **and** "subject to Crown copyright (State of Victoria)... required to enter into a licence agreement" [DataVic](https://discover.data.vic.gov.au/dataset/geological-units-represented-as-two-dimensional-polygons-1-250000), [record](https://metashare.maps.vic.gov.au/geonetwork/srv/api/records/d6f410a9-57a4-5414-9c22-0360328a02ef). **Conflict, unresolved** | "Department of Energy, Environment and Climate Action (2014)", Geological units represented as two dimensional polygons (1:250,000) (suggested citation in the record) | Reference only until the conflict is settled |
| Geoscience Australia 5 m DEM (from LiDAR) | ZIP of 5 m grids by UTM zone; WMS, WCS | Zones 54 and 55 are labelled VIC. The Grampians sit in zone 54 (my geography). Not covered: NoData at every tested point (2026-11-17, per Plan.md; test method not recorded). Source surveys are "populated coastal zone, floodplain" focus per Google's catalogue page | CC BY 4.0 [GA record](https://ecat.ga.gov.au/geonetwork/eng/api/records/22be4b55-2465-4320-e053-10a3070a5236) | "Geoscience Australia, 2015. Digital Elevation Model (DEM) of Australia derived from LiDAR 5 Metre Grid. Geoscience Australia, Canberra." DOI https://doi.org/10.4225/25/5652419862E23. This string is from the [Google Earth Engine catalogue page](https://developers.google.com/earth-engine/datasets/catalog/AU_GA_AUSTRALIA_5M_DEM) (not the owner); GA's own record gives DOI https://doi.org/10.26186/89644. **unverified against GA** | Reference only (optional cross-check) |
| ELVIS LiDAR tiles (ELVIS is Geoscience Australia's download portal for elevation data) | LiDAR points and DEMs | "Grampians LiDAR", flown 2022-08-17, 8 points per m2, MGA zone 54 ([record](https://metashare.maps.vic.gov.au/geonetwork/srv/api/records/ed245d3f-8274-5dbb-b381-dd523967dbf4)) | Per tile. Record states **no licence**. Vicmap says some project LiDAR is CC BY-NC 4.0 (non-commercial) ([Land Victoria](https://www.land.vic.gov.au/maps-and-spatial/spatial-data/vicmap-catalogue/vicmap-elevation), page returned 403 to me; text via search snippet, **unverified**). GA: "Most of the data available in ELVIS is licensed under Creative Commons Attribution" ([GA](https://www.ga.gov.au/scientific-topics/national-location-information/digital-elevation-data)) | Citation proposal only: "Grampians LiDAR", Department of Transport and Planning. No licence, so no attribution wording | Reference only |
| OpenStreetMap | Vector extracts (roads, tracks, water) | Yes in general, not checked tile by tile | ODbL: "OpenStreetMap is open data, licensed under the Open Data Commons Open Database License (ODbL)" ([OSM copyright](https://www.openstreetmap.org/copyright)) | "OpenStreetMap" plus the licence; historical form "(c) OpenStreetMap contributors" is accepted ([OSMF attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines)) | Avoid (see below) |

Page returned an error to me: `www.land.vic.gov.au` (403), `elevation.fsdf.org.au` (empty), `geoscience.gov.au/about/copyright` (403), `data.gov.au` GA record (blocked by my permissions). I did not download any data.

## Can a shipped app use OSM under ODbL? Avoid.

Not legal advice. This is a plain reading of the OSMF pages.

- OSMF's [Produced Work guideline](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Produced_Work_-_Guideline) says output is a Produced Work (can carry other terms) unless it is "intended for the extraction of the original data". Its examples are images and printed maps. It says nothing about games or apps. Its examples section is "None".
- The same page notes the underlying database must still be made available under ODbL section 4.6 when a Produced Work is published. That is an extra duty for us.
- The OSM copyright page says "If you alter or build upon our data, you may distribute the result only under the same license." Rules or a generated heightmap built from OSM could count as that. I cannot tell from these pages.
- The guideline never defines "Substantial" and does not say where a game sits. So there is no clear yes.
- Why avoid: the Patch is invented terrain. OSM roads and tracks add little. Dropping OSM removes the whole question. If water or tracks are wanted later, ask OSMF or a lawyer first.
- If OSM is ever used, credit rules for games exist: the attribution can sit on a splash screen, credits page or menu, with the licence link easy to find.

## What ships: credit text (draft)

CC BY 4.0 asks us to "give appropriate credit, provide a link to the license, and indicate if changes were made" ([creativecommons.org](https://creativecommons.org/licenses/by/4.0/)). Rule numbers are a change of the data, so say so.

Copied from owner records (but see the notes above for which are auto-generated):

- "Vicmap Help (Department of Transport and Planning) (2022)", Vicmap Elevation DEM 10m. CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- If geology is cleared to ship: "Department of Energy, Environment and Climate Action (2014)", Geological units represented as two dimensional polygons (1:250,000). CC BY 4.0.

Proposed, no owner wording exists (do not treat as quoted):

- "Native Vegetation Modelled 2005 EVCs with Bioregional Conservation Status, Department of Energy, Environment and Climate Action. CC BY 4.0. Summarised into generation rules."
- Add a line to all: "Data summarised into rule numbers; no original data included."

## Proposed Plan.md edits (not made)

New rows for the Real-data table:

| Source | Licence (per research) | Feeds |
|--------|------------------------|-------|
| Seamless Geology 1:250,000 (Geological Survey of Victoria, DataVic) | CC BY 4.0 on DataVic, but the metadata record also asks for a licence agreement. Unresolved | M03 check: rock types and where they sit. Reference only until cleared |
| Geoscience Australia 5 m DEM | CC BY 4.0 (GA record) | Optional cross-check of Vicmap 10 m. **no Grampians coverage**: NoData at every tested point (2026-11-17) |
| ELVIS LiDAR (Grampians LiDAR 2022) | Per tile. Not stated on the record; some Victorian LiDAR is CC BY-NC | Reference only (look at, never ship) |

Change the OSM row to: "Avoid for shipped data. ODbL share-alike and Produced Work rules are unclear for an app."

Proposed answers to the open questions:

- "Can OpenStreetMap data be used in a shipped app under ODbL?" Answer: avoid; the guidance does not cover apps. Not legal advice.
- "Geoscience Australia 5 m DEM: licence and Grampians coverage." Answer: CC BY 4.0 per GA; no Grampians coverage (NoData at every tested point, 2026-11-17, per Plan.md; test method not recorded).

GLOSSARY.md rows to propose: **CC BY** ("A Creative Commons licence that allows reuse and adaptation, including commercially, if you credit the owner, link the licence and say what changed"), **DEM** ("Digital elevation model: a grid of ground heights"), **EVC** ("Ecological Vegetation Class: Victoria's plant community type"), **ODbL** ("OpenStreetMap's licence; adapted databases must stay open under the same terms"), **LiDAR** ("Height data measured by laser from an aircraft").

## Open questions (placeholders, nothing guessed)

- Does the Seamless Geology layer need a licence agreement, or is CC BY 4.0 enough? Ask gsv_info@deeca.vic.gov.au.
- What is the licence of the 2022 Grampians LiDAR tiles on ELVIS? Needs the ELVIS download page.
- ~~Does the GA 5 m DEM cover the Grampians?~~ Answered: no (see line 81).
- Does a rule number derived from CC BY data need a credit at all? I propose crediting anyway.
- The EVC layer is modelled before-1750 vegetation. Is that what the Patch should look like, or current vegetation? Author's call.
- OSM: ask a lawyer or OSMF only if OSM is wanted later.
- DataVic shows "last updated 10/11/2026" on every record; I did not interpret that date.

## Differences from the first pass (`pcg-landscape-5.8.md` Q4)

- Added: geology layer, the licence conflict, Grampians LiDAR record, GA 5 m citation, OSMF produced-work reading.
- Confirmed: Vicmap 10 m and EVC are CC BY 4.0 on DataVic. Q4 said older pages show CC BY 3.0 AU for EVC; I did not recheck that.
- Corrected: the Q4 note that DataVic gives no attribution string stands; the Vicmap metadata record does offer a citation.
