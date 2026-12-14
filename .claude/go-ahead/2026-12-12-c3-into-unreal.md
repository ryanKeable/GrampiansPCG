# Go-ahead: real C3 into Unreal now, as stand-in terrain

**Superseded 2026-12-14, never approved:** the milestone card `Resources/Docs/Kanban/m04-compare-in-editor-2026-12-14.md` takes over this page's method and check, and adds the Seeds.

**Your words:** "I really would like a valley patch similar to C3 - we can open that real patch in unreal now and run the generator based on it?" This page covers "open that real patch in unreal now". The generator is `2026-12-12-c3-valley.md`.

**Method.**
- Real DEM usually goes into an engine as a 16-bit heightmap.
- This project has a proven route, verified 2026-11-19 (`Resources/Docs/Plan.md`): a 16-bit PNG through a Texture Patch modifier on Mesh Terrain, over MCP, accurate to 0.1 cm. Its spike level is `Content/Spikes/HeightfieldImport`.
- The steps are in one archived card (`m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain`). Your yes allows reading that card only.
- C3 is DEM rows 3600-4000 and columns 2800-3200, at 10 m cells, 304-913 m high. It goes in as a stand-in to look at, not as the Patch.

**Hypothesis.** The proven route still works in today's editor. Shown wrong if the heights read back at 5 points are off by more than 0.1 cm, or if the ground comes out mirrored or with a step at an edge.

**Tries.** One. A second only with a new check not used before, such as a screenshot laid over the hillshade. Then stop.

**Who judges.** You (`judge: author`).
Try this: open `Content/Spikes/HeightfieldImport` and fly over C3. The ridge should be on the west, highest at the north end, and the wide valley on the east, with no step at the edges. Compare it with `Tools/m03n/out/ref_c3_c5.png`.
Check: the heights read back at 5 points are within 0.1 cm.

**level:** Engineer: works on this branch, no commits unless asked.

**Out of scope:**
- the generator;
- baking and Shipping (M04);
- materials and PCG scatter;
- other sessions' files;
- the archive, apart from the one card.

**Reviews.** A claim-review runs before you see the result, as the project rule asks.

**Code builds only:**
- One builder. It owns `Tools/c3patch/export_c3.py` (new).
- Editor changes go only through the unreal MCP. The editor must be open: the MCP refused connections at the end of 2026-12-12's session.
- Ponytail: on, switch off?

**Project lines (`.claude/go-ahead.md`):**
- **Reading checked:** C3 is cut by the same slicing as M03N's `window(z, "C3")`. The "keeps" list is a stale line.
- **Judge on the card:** `judge: author` goes on `backlog-unreal-import-2026-12-11`.
- **Criteria linked to the map JSON:** there is no map JSON, so "no check".
- **Seeds:** none here, because this is one real window.
- **Method:** this is not a form; the stand-in is for looking.
- **Page hash:** `tools/ticket.py` doesn't exist, so there is no hash.

**Answer:** yes, no or change.
