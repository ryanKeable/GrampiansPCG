# Biome reference and layering: what to take from the Aziel Arts island video

Date: 2026-11-16. Source: [transcript](youtube-HXJehWw4bYc-aziel-island-biomes-transcript.md) of "How I Built an Open World Survival Island with Procedural Tools in Unreal Engine 5" (Aziel Arts, 34 min). Timestamps below are from that transcript. Not tied to a card yet; it fits `reference-images` (M02), `pcg-biome-techniques` (M02) and M06.

## Summary (plain language)

- **Who:** an environment artist builds a Hawaii-style volcanic jungle island in Unreal 5. He uses paid plugins we can't use, but the way he plans is plain craft that transfers.
- **Gathering references, in three scales:** *wide* (the whole landform), *medium* (each biome's plants), *close* (texture and small detail). Each scale answers a different question, so you don't end up with 100 photos and no plan.
- **Turning a medium reference into scatter, in three sizes:** *big, medium, small*. Pick about 3 big plants, 3 to 5 medium ones and some ground litter per biome. A few meshes matched to the photo get you "surprisingly close".
- **Other useful ideas:** spawn big things first and dense small things last; mix hand-placed and procedural areas; drive scatter from terrain maps (curvature, erosion) plus simple rules; give each plant its own noise so they clump instead of overlapping.
- **Our folders already match the three scales.** `landscape/`, `biomes/` and `rock-surfaces/` in `Resources/References` are wide, medium and close. What's missing is the big/medium/small split inside each biome.
- **Doesn't transfer:** the Aerant and Oceanology plugins (paid, so against the free-or-open rule), Landscape "stamps", and walk-up spawning (we fly over).
- **Caveat:** one creator, sponsored by the plugin vendor, Hawaii not Grampians, hardware not stated. Treat it as a method, not evidence.

So what for the Patch: use wide/medium/close to collect references and big/medium/small to write each biome's species list. Details and the recommendation are at the end.

## The idea in one picture

```mermaid
flowchart LR
    W["Wide refs<br/>whole landform"] -->|"what shape is the ground, so"| T["Terrain rules (M03)"]
    Md["Medium refs<br/>one biome each"] -->|"which plant communities exist, so"| B["Biome list"]
    B -->|"look at one biome photo, split it into"| L["Big / medium / small<br/>species layers"]
    L -->|"few big, many small, so"| S["Scatter graph per layer"]
    C["Close refs<br/>texture, litter, colour"] -->|"what the surface looks like, so"| M["Materials and ground cover"]
    T --> P["Patch"]
    S --> P
    M --> P
```

Simplified: he works by eye and in the editor; the arrows are my reading of his steps (04:39 to 07:45 and 17:05 to 19:08), not his diagram.

---

## Detail

### 1. Wide, medium, close (04:39 to 07:45)

| Scale | Question it answers | His island | Grampians version | Our folder |
|---|---|---|---|---|
| Wide | What is the overall shape? | Sunken, eroded volcano ring, sea arcing around it. He found this only because he looked at wide shots and asked what he liked | A strip of tilted sandstone ridges, gentle west slope and cliff east face (cuesta; see [topography doc](m02-research-phase-2026-11-11--grampians-topography-biomes.md)) | `landscape/` |
| Medium | Which biomes exist, and what plants are in each? | Beach, outer jungle, inner jungle, volcanic pools, cliffs | The EVC (Ecological Vegetation Class, Victoria's named plant community) groups: heath, heathy woodland, bare-rock plants, riparian, wetland | `biomes/` |
| Close | What do the ground and surface look like, and how much of it? | Dirt, rock, shell colour, how many twigs | Sandstone surface, soil, leaf litter, ripples, joints | `rock-surfaces/` |

- The tip is to sort references **before** collecting more, so every photo has a job.
- He also wrote a short story first (00:31 to 02:03) so later choices had something to follow. The project already has Scope and the Brief for that job, so I'd skip it. It's a possible idea for a one-paragraph mood statement per Review shot, but the look-and-feel call is the author's, so I'm not proposing it.
- He sketched the island and set his style *before* buying marketplace assets, so bought assets bend to the vision (07:45 to 08:47). For us this means choosing the look from references first, then picking Poly Haven (CC0) assets to match, as the [biome techniques doc](m02-research-phase-2026-11-11--pcg-biome-techniques.md) suggests.

### 2. Big, medium, small (17:05 to 19:08)

- You take one medium reference and split what you see into three layers. Nature isn't tidy like this; it's a simplification so a computer can build it.
- Layers: **big** (trees, large rocks; about 3 types), **medium** (shrubs, ferns; 3 to 5 types), **small** (twigs, leaves, ground cover).
- A few meshes per layer, chosen to look like the photo and spread across the world, gets close to the reference.
- For the Patch, each EVC would get this table. The species rows must come from the EVC descriptions, which I have not read for this doc, so they stay blank:

| EVC | Big | Medium | Small |
|---|---|---|---|
| (from EVC card) | `unverified` | `unverified` | `unverified` |

### 3. Other ideas worth keeping

| Idea | What he did | Timestamp | Use for the Patch | Status |
|---|---|---|---|---|
| Two spawn tiers | Big trees and rocks spawn at load. Dense medium and small plants spawn only near the player and un-spawn behind them | 20:11 to 21:45, 26:23 to 26:53 | We fly over and generate at launch with no load limit (Scope), so near-player spawning may not apply. The *order* still helps: place sparse big things first, add dense small things last, and tune small density against the 60 fps benchmark | Inference; PCG's own runtime options not checked here (`unverified`) |
| Biome, sub-biome, species | Nested structure, each level has its own rules | 22:16 to 22:47 | Matches bioregion, EVC, species. One rule table per EVC | Fits the Plan's rule table |
| Layered masks | A big painted area for where each biome goes, plus terrain-derived maps (curvature, erosion) for density, plus simple rules (flat ground only, height, noise) | 23:18 to 25:20 | Same shape as the Plan: EVC class sets the area, M03 erosion data sets density, height/slope rules filter. His own words: too many ways, find one that fits | Fits; whether M03 erosion output can be read by scatter is `unverified` |
| Per-plant noise | One shared noise made all plants land on top of each other. Separate noise per plant made ferns here, flowers there | 31:01 to 32:01 | Give each species layer its own noise seed or offset in the scatter graph | Easy win; exact PCG node `unverified` |
| Mix procedural and hand-placed | Jungle and beach fully procedural; volcanic pools hand-placed; cliffs a blend | 27:24 to 29:28 | Scope says the Patch is seeded and procedural, so hand-placing is out for the Must tier. Not needed | Skip |
| Cliffs as mesh clumps | Sculpted terrain can't hold craggy cliff detail, so rock meshes are scattered over steep ground | 28:27 to 29:28 | Grampians escarpments are the signature look. Plan on scattered sandstone rock meshes along steep slopes in M06 as well as terrain shape. Whether Mesh Terrain holds enough cliff detail alone is `unverified` | Strong fit |
| Auto material by slope, height, erosion | Beach, sand, jungle and rock layers driven by slope and height from the terrain. A slope-only material ignores erosion and baked data | 14:28 to 15:00 | Same input idea for the rock-material card: drive surface layers from M03 data, not just slope | Fits |
| Per-layer debug view | Debug a single mesh, layer or biome when nothing spawns | 29:59 to 30:30 | We'd need to see which rule dropped a point. PCG's own debug view not checked (`unverified`) | Worth checking in M06 |
| Performance anecdote | 45 to 60 fps at 4K with dense jungle plus ocean after cutting texture sizes and some rendering settings | 32:01 to 32:32 | Hardware not stated, plugin vendor sponsored. Not usable as evidence. He also says his density was "more than I'd want" | Ignore as a number |

### 4. Landscape versus Mesh Terrain

| Part of the video | Verdict |
|---|---|
| Wide/medium/close, big/medium/small | Take as is (method only) |
| Layered masks, per-plant noise, rock clumps, material from terrain data | Adapt: same idea, built from PCG nodes |
| Aerant Landscape, Biomes and Paths; Oceanology; SpeedTree; Maui Jungle pack | Ignore: paid, so the free-or-open dependency rule excludes them |
| Landscape patches/stamps, Landscape Grass, world partition streaming | Ignore: tied to Unreal's standard Landscape; we use Mesh Terrain |
| Swap a static mesh for an interactive blueprint when close | Ignore: no interaction in a fly-over |
| His claim that the stamp system can build terrain at runtime and write to a Landscape (15:00 to 16:04) | Vendor statement relayed by the creator, and a paid plugin. Not evidence for our runtime spike |

### 5. How far to trust it

- **One creator, sponsored.** The tools are advertised with a discount code. The method parts (references, layering) are free of that bias; the tool praise isn't.
- **Different place.** Hawaiian jungle is dense and lush; Grampians heath and woodland are sparse and dry, so the same layer counts may not fit.
- **Auto-captions.** Product names are garbled. Nothing here was checked against the audio.
- **No test.** Nothing in this doc was built or run in Unreal.

---

## So what for the Patch (a recommendation for the author)

1. **Reference gathering (M02):** keep the three folders as wide/medium/close. Add a `tier` column to `INDEX.md` only if you want it; no change made.
2. **Biome species lists (M02 into M06):** for each EVC, fill the big/medium/small table from the EVC descriptions, with 3 big, 3 to 5 medium and a ground layer. Start with the two biggest EVCs from the topography doc (sandy heath and heathy woodland), then add the rest.
3. **M06 scatter graph:** one layer per size per EVC, each with its own noise, filtered by height and slope, with density set by an M03 terrain map if M03 provides one.
4. **Escarpments:** plan sandstone rock clumps on steep slopes as a separate scatter, not only terrain shape.

Rule citation check: these are build methods, not terrain numbers, so none needs a data citation. Any species list or elevation band that comes out of them does.

## Open questions

- Which EVCs does the chosen 4 x 4 km window contain? (Window not chosen yet, see the M02 map.)
- Can scatter read M03's erosion or curvature output, and as what (attribute, weight channel, texture)?
- Does PCG offer a distance-based spawn option worth using for a fly-over, or is launch-time generation fine at the target density?
- Does the author want a `tier` column in the reference INDEX, or a species-table card?
