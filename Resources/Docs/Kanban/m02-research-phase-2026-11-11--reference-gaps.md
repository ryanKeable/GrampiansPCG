---
id: "m02-research-phase-2026-11-11--reference-gaps"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-17T00:00:00.000Z"
modified: "2026-11-17T02:40:20.058Z"
completedAt: null
labels: ["m02", "wayfinder:research", "needs-grill"]
order: "a1"
---
# Reference gaps: fauna and rock features

Blocked by: none. Follows [reference-images](m02-research-phase-2026-11-11--reference-images.md).

## Why this card exists

The author (2026-11-17) found that the reference photos in `Resources/References/` do not include examples of the fauna and rock features that appear in our classification tables. The author compares Review shots against these photos (Scope.md), so every class we name needs something to compare against, or an agreed reason to go without.

Known starting evidence (from the verification of [reference-images](m02-research-phase-2026-11-11--reference-images.md), not yet re-checked):
- 11 of 19 EVCs have no photo.
- Rock kinds with no photo, only Commons category pointers: red siltstone, conglomerate, feldspar/mica sandstone, andesite, basalt, granodiorite. Several features (ripples, mud cracks, slaty cleavage) rest on non-Grampians analogue photos.
- Fauna: no fauna images at all. Whether the project has a fauna classification table is part of the grill.

## Phase 1: grilling (open, runs first, nothing is gathered until it is done)

Run `mattpocock-skills:grilling` with the author. Questions to settle, none pre-answered:

1. Which classification tables count? (rock table in geology, rock-materials veins/inclusions table, EVC species tiers, any fauna list.) Is there a fauna table yet, or does fauna need its own research first?
2. For each table: every row, or only rows that show at 4 km Patch scale? Fauna is Nice tier (Scope.md), so does it get references now or later?
3. Which Plan stage does each reference serve (terrain shape, material look, scatter, fauna)? Gather only what a stage needs.
4. What counts as enough per row (1 photo? ground-level and 4 km view?). Is an analogue photo from outside the Grampians acceptable, and how is it labelled?
5. Licence policy: open only, or `study-only` allowed as in the reference-images card? Same rule for fauna?
6. Sources to try or avoid (Commons, ALA, Parks Victoria, Flickr CC, own field photos).
7. Does this card block closing M02, or move to M03 prep?

Output of phase 1: a short list of what to gather, per row, with the Test & pass requirements filled in below.

### Grill outcome (author, 2026-11-17)

- **Scope: the 8-row rock table only** (geology card). EVCs (11 photo gaps stay listed in `INDEX.md`, deferred to M06), the veins/extras table and fauna are out. Fauna has no list yet; the M11 card carries a note.
- **Rows:** those visible at 4 km, plus red siltstone and granite (valley and low ground). Fine features (ripples, burrows, mud cracks, veins) keep their analogue photos only. Feldspar/mica sandstone, conglomerate, andesite and basalt wait until the author picks the 4x4 km window.
- **Enough per row:** 1 close-up. A second wide shot only for rows that shape the skyline (sandstone cliffs). A labelled `analogue` photo is allowed, but the row stays "no Grampians photo".
- **Licence:** same as reference-images (open first, `study-only` allowed, unknown = `study-only` + `unverified`).
- **Sources, in order:** Wikimedia Commons (slow requests), Parks Victoria, Geoscience Australia, CC Flickr. Avoid tourism and blog photos; if a good photo has unclear licence, record the URL as `study-only` + `unverified` instead of downloading.
- **Timing:** does not block closing M02. M03 prep; done before the M05 Review shots.
- **Builder:** one sonnet agent, no editor access. Photos go in `Resources/References/rock-surfaces/`, rows in the existing `Resources/References/INDEX.md`.

## Phase 2: gather

Style rules as in reference-images: every image has an `INDEX.md` row with source URL and licence, no video files in the repo, web-size images (2000 px or less long edge).

## Test & pass requirements

1. **Index.** Every new image has an `INDEX.md` row with source URL, author, licence, `open`/`study-only`, and a `Grampians` or `analogue` tag. No orphan files, no orphan rows.
2. **Rock coverage.** Each in-scope rock kind has at least 1 close-up, or its gap is listed with the reason (for example "waiting on window choice").
3. **Labels.** Every analogue photo is tagged `analogue`; its row still shows "no Grampians photo".
4. **Licences.** None guessed. Unknown = `study-only` + `unverified`.
5. **Hygiene.** Images 2000 px or less, no video files, folder size reported.
6. **Honesty.** Build notes say how many photos were actually viewed versus captions only, and which sources were tried or blocked.

## Build notes

**Summary for the author (2026-11-17).** I added 7 open photos to `Resources/References/rock-surfaces/`, all from Wikimedia Commons, all with a licence read from Commons itself. Terms: an "analogue" is the right kind of rock photographed somewhere else; "stain skin" is the thin orange/grey coating on cliff rock.
- Quartz sandstone: 2 new Grampians cliff photos (orange stain skin, horizontal bedding stripes). Both are cliff-scale, not tight close-ups.
- Red siltstone: 1 analogue only (Wyoming red layered rock). No Grampians or Silverband photo exists on Commons that I could find.
- Granite/granodiorite: 2 analogues from Victoria, not the Grampians: a close-up of grey granodiorite from Harcourt (cut stone, so it shows grain but not weathering) and granite boulders at Melville Caves (shows outcrop shape).
- Loose sand, gravel, scree: 2 analogues (sandstone scree in South Africa; a decomposed-granite sand path in California, man-made).
- Still missing: any Grampians photo for red siltstone, granite and scree/sand; a tight sandstone close-up. Those four rows stay "no Grampians photo". Whether these photos suit the look you want is your call.

**New files (7)**, all rows in `INDEX.md` (Rock surfaces table, plus attribution lines, summary counts 83 images / 55 open, coverage table rows):
`sandstone-bedding-stain-central-buttress` (CC BY 2.0, Ed Dunens), `sandstone-stain-skin-cliff-face` (CC BY 2.0, Ed Dunens), `analogue-red-siltstone-chugwater-redbeds` (CC BY 2.0, James St. John), `analogue-granodiorite-harcourt-victoria` (CC BY-SA 4.0, Solarence), `granite-outcrops-melville-caves-victoria` (CC BY 3.0, Melburnian), `analogue-scree-below-sandstone-cliff-cedarberg` (CC BY-SA 3.0, JonRichfield), `analogue-loose-decomposed-granite-sand-path` (CC0, Downtowngal).

**Gaps listed (skipped on purpose):** feldspar/mica sandstone, conglomerate, andesite, basalt (waiting on the author's 4x4 km window choice); all EVC, plant, fauna, vein, ripple and burrow photos (out of scope per grill). Wide sandstone cliff shot not added: I did not view the existing cliff images, so I could not call them weak; the new Central Buttress image is also a wide-ish cliff view.

**Done checks (run, output):**
1. Orphans: files in folders vs rows in INDEX: orphan files none, orphan rows none (83 files = 83 rows).
2. Per kind: sandstone 2 added; red siltstone 1 (analogue); granite 2 (analogue); sand/gravel/scree 2 (analogue); the four skipped kinds listed above.
3. Analogue tags: every `analogue-*` row carries `analogue` and "no Grampians photo" in Subject; the Melville Caves row (file name has no prefix) also says analogue in Subject.
4. Rows without URL + licence: none.
5. Max long edge 2000 px; no video files; `References/` total 43.2 MB.
6. Honesty: I viewed exactly 4 small contact sheets (sandstone 16 candidates, red siltstone 8, granite 6, scree/sand 8), 38 thumbnails at about 160 px each, and no full-size image. Two larger sheets were blocked by a size hook and rebuilt smaller. Everything not on those sheets is caption-only. Final saved files were not re-viewed. Rock type of both sandstone photos comes from the Grampians location and caption, not an identification, so it is `unverified`.

**Sources tried:** Wikimedia Commons API (category listing of Grampians National Park plus subcategories, keyword searches, categories Siltstone, Mudstone, Red beds, Granodiorite, Scree, Talus, Colluvium, Granite/Sandstone in Australia). Parks Victoria, Geoscience Australia and Flickr: searched only through two general web searches, which returned no usable outcrop photo or confirmed open licence; I did not browse their sites directly, so they are not exhausted. No study-only entries were recorded. Commons throttled (HTTP 429) full-size downloads; I used standard thumbnail sizes of 1280 or 1920 px instead, so saved images are not resized from the original.
