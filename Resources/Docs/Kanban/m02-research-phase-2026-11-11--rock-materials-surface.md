---
id: "m02-research-phase-2026-11-11--rock-materials-surface"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vi"
---
# Grampians rock materials and surface looks

Blocked by: none

Research what the Grampians' rocks are made of and what their surfaces look like: minerals, grain size, colour, surface textures (ripples, mud cracks, burrows, joints, bedding stripes, weathering rinds), and the mineral veins found in them (quartz veins, gold-bearing veins). This becomes the reference doc for the material and surface look in M03 and later, so each rock kind needs enough detail to build a material from. Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--rock-materials-surface.md`.

Start from what the OzGeology videos already say (see `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-youtube-ozgeology.md`, flagged `[V1]`/`[V2]`):
- Quartz sandstone, cemented by quartz, with ripples preserved in it [V1]
- Red siltstone with polygonal mud cracks, and fossil burrows and feeding trails [V1]
- Shale with slaty cleavage (mild metamorphism, not schist) [V1]
- Granite and granodiorite with large flecks of quartz, feldspar and mica, rotting to lower, rounder ground [V1]
- Tiny gold-bearing quartz veins (a few cm thick) in the Mt William granodiorite and its dykes [V2]
- Cliff faces showing bedding as stripes and ledges; undercut balcony ledges [V1]

Extend with open sources: Geological Survey of Victoria (GSV) Report 107, Geoscience Australia, Parks Victoria, open-licence photos and rock descriptions. The videos are not open-licence, so they only point the way. Link the existing geology card's rock table (`m02-research-phase-2026-11-11--grampians-geology`) rather than repeating it.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines (what we found, what it means for the Patch's materials). Expected: present, no C++ or equations.
2. **Material table.** Check: one row per rock kind from the geology card's rock table, same columns: minerals, grain size, colours (dry and wet if known), surface textures, how it weathers (rind, staining, lichen `unverified` if not sourced), typical joint/bedding pattern. Expected: every kind present, gaps marked `unverified`, not guessed.
3. **Veins and inclusions.** Check: the doc lists mineral veins and features found in the rocks (quartz veins, gold, iron staining, others), where they occur, and how visible they are at 4 km scale versus close up. Expected: a table, each row sourced.
4. **Reference images.** Check: for each rock kind, at least one open-licence reference image or a pointer to one, with source and licence kept in `Resources/References/`. Expected: free or open only.
5. **Scale of detail.** Check: the doc says which features matter for the Patch's look (seen from the ground) and which are too fine to show. Expected: a short list, marked as the author's call where it is about look and feel.
6. **Citations and licences.** Check: each claim has a source and licence. Expected: no uncited claim; the videos are never the only source for a rule.
7. **So what for the Patch.** Check: closing section. Expected: for each rock kind, the material properties it suggests and the candidate rule or parameter. No numbers without a citation.
8. **Open questions.** Check: listed as placeholders. Expected: none guessed.

**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a table or diagram wherever the topic has shape, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes

Created 2026-11-13 from the author's recollection of material-and-texture notes in the two OzGeology videos (the transcripts hold the ones listed above; anything else the author remembers is not yet found).

Built 2026-11-17. Doc: `Resources/Docs/Research/m02-research-phase-2026-11-11--rock-materials-surface.md`. Reference pointers appended to `Resources/References/INDEX.md` (no images downloaded; the folder already held 13 rock-surface photos from the reference-images card).

Sources read: VRO archived pages (CC BY 4.0 AU), Wimmera Land Resource Assessment PDF, Cayley (GSV) email reply on Mt Stapylton geology, Talent and Spencer-Jones 1963 (archive.org, CC BY-NC 3.0), abstracts of Gouramanis 2003 and Hergt 2007, both transcripts. GSV Report 107 was **not read** (catalogue entry only).

| # | Result | Evidence |
|---|--------|----------|
| 1 Doc and summary | Pass | Doc exists, ~10-line summary first, no C++ or equations |
| 2 Material table | Pass with gaps | 8 rows (every kind in the geology card), 6 columns; dry/wet colour and many cells marked `unverified` |
| 3 Veins and inclusions | Pass | Table of 9 features with where, 4 km vs close-up, source. Several cells `unverified`; gravels and gold veins lean on a video plus Wikipedia |
| 4 Reference images | Partial | Grampians open photos for sandstone, iron stain, lichen, crevice; analogue photos for ripples, burrows, shale, quartz veins, granodiorite. Red siltstone, mica sandstone, conglomerate, andesite, basalt, sand: Commons category pointers only, no Grampians photo (gap) |
| 5 Scale of detail | Pass | Two short lists, marked as the author's call |
| 6 Citations and licences | Partial | Every claim has a source ID and the sources table gives licences. Several licences are "not stated". Ripples, mud cracks, slaty cleavage are video-only and flagged `unverified`, not used as rules. Colour story rests on one expert email |
| 7 So what for the Patch | Pass | Per-rock table; only cited number is quartz 90-95%+ |
| 8 Open questions | Pass | 8 placeholders, none guessed |

Unverified: that the existing photo captions match the rocks (I could not view the images; a hook blocks large images); GSV Report 107 contents; the Kalymna Falls Sandstone's subgroup; all dry/wet colours.

Needs the author: whether the one-email source for the stain/lichen colour story is enough, (Window A, Mount William ridge, was chosen by the author on 2026-11-17; check whether granite, basalt and andesite matter there.)
