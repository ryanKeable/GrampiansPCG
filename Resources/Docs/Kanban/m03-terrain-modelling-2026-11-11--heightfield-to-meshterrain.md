---
id: "m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "b11"
---
# Spike: heightfield into Mesh Terrain

Blocked by: none (runs in parallel with the Python work)

Answers the open Plan.md question: how does a simulated heightfield become Mesh Terrain in the editor? Known from M02 engine research: the engine can create only a flat terrain, the PCG Write node only moves points of terrain that already exists, and nothing is exposed to Blueprint, Python or MCP. `FHeightmapImporter::Import` (editor module) is the likely route and is untested; four candidate routes are in `Research/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md`, all `unverified`.

This card absorbs [backlog-meshterrain-toolset](backlog-meshterrain-toolset-2026-11-12.md) (M02 decision: left for M03). That card keeps its id and status; this card links to it and is where its work is done or dropped. Do not rename it.

Rules: state the hypothesis first (`~/.claude/PROTOTYPE-PROCESS.md`). Use the `pgen-unreal` skill. Before saying any step is manual or impossible over MCP, run `describe_toolset` on every toolset that could cover it and list which. Check against the installed 5.8 engine, not Epic's 5.9 docs. This is the only M03 card that touches the editor, so it owns `mcp__unreal__*`. Use a fixed test heightfield (a simple ramp plus bump), not simulation output, so it does not wait on the Python work.

Owns: `mcp__unreal__*`, `Source/**` only if a small editor toolset is needed, `Content/` test assets created through MCP. No hand edits to `.uasset` or `.umap`.

## Test & pass requirements

1. **Hypothesis written first.** Check: it is in Build notes before any editor change. Expected: present, naming the route tested first and what would make it wrong.
2. **Route chosen with evidence.** Check: at least the leading route was tried in the 5.8 editor. Expected: result recorded with the exact calls, errors and engine source paths; untried routes stay `unverified`.
3. **Heights land.** Check: after import, read back sample heights at 5 known positions through MCP or a PCG read. Expected: match the test heightfield within a stated tolerance.
4. **Repeatable.** Check: the steps can be repeated by an agent from the notes, or by a tool or skill (the old backlog card's pass criteria). Expected: run twice, same result.
5. **Compile check.** Check: if C++ was edited, `LiveCodingToolset.CompileLiveCoding` returned success. Expected: success; a new `UFUNCTION` needs an editor restart.
6. **Nanite and Lumen note.** Check: whether the imported terrain shows with Nanite and Lumen on. Expected: stated, or `unverified`. Look and feel is the author's call.
7. **Decision for the backlog card.** Check: the old backlog card is marked done, reshaped or dropped, with the reason, after asking the author. Expected: recorded.
8. **Autopsy.** Check: hypothesis verdict and a short process/outcome autopsy. Expected: present.

## Build notes

### 1. Hypothesis (written 2026-11-19, before any editor change)

Question: is there ONE route, using only the existing MCP toolsets (no C++), that puts a fixed 4 x 4 km test heightfield (ramp plus one bump) into Mesh Terrain in the open 5.8 editor, so that heights read back at 5 positions match the file?

Leading route (research route 3, `FHeightmapImporter::Import`, `MeshPartitionEditor/Public/MeshPartitionHeightmapImporter.h`): takes a 16-bit or 8-bit grey `.png` (`MeshPartitionHeightmapImporter.cpp:120-185`), needs World Partition. Source says it is C++ only: its only caller is the interactive Import Heightmap tool (`MeshPartitionModelingToolset/.../MeshPartitionHeightmapImportTool.cpp`, runs at tool Shutdown/Accept) and an automation test. No UFUNCTION. I expect NO described toolset can call it, so it needs a small editor C++ toolset. I will still try what I can in the editor (run its own automation test to prove the importer works in this 5.8 build).

First MCP-only route to try (research routes 1 and 2 combined): duplicate the shipped `L_MeshTerrain_Basic` (already holds a flat Mesh Terrain) into `Content/Spikes/HeightfieldImport/`, import the test heightfield as a 16-bit PNG texture (`TextureTools.import_file`), add a Mesh Partition Texture Patch modifier (height displacement) with `ActorTools.add_component`, set its properties with `ObjectTools.set_properties`, and read heights back with `SceneTools.trace_world` and/or a PCG Mesh Partition Query.

What would make this wrong: (a) the modifier component cannot be added or configured over MCP; (b) the terrain does not rebuild its preview without a UI action or tool call; (c) readback cannot see the displaced preview (no collision or Query returns the flat base); (d) readback heights differ from the file by more than tolerance (displacement scaling or texture sRGB/compression changes values). If (a) or (b) fail twice, stop and report; the fallback is the C++ toolset wrapping `FHeightmapImporter`, which I will not write without author approval.

Test heightfield: 4000 m x 4000 m, 201 x 201 samples (20 m cells, 200 x 200 cells, not 400 x 400). h(x,y) = 200 m * x/4000 m + 100 m * exp(-((x-3000)^2 + (y-1000)^2) / (2 * 400^2)) (metres, x,y from the south-west corner). Stored as 16-bit grey PNG: value = h / 320 m * 65535.

Pass: req 3 (5-point readback within a stated tolerance) and req 4 (repeat gives same result).

### 2. Verdict on the hypothesis

**Partly wrong, and the result is better than expected.** The leading route (`FHeightmapImporter`) is unreachable over MCP, as predicted (no toolset, no UFUNCTION). The first MCP-only route (Texture Patch modifier on a copy of the sample terrain) worked on the first configuration, with no C++. Failure cases (a) to (c) did not happen. (d) happened in a small way: the first readback was off by up to 0.45 m because the patch Coverage must be 402 000 cm (the texture edge to edge), not 400 000 (measured; the header comment says "between centres of the outermost pixels", which does not match what the build did). After that fix every reading was within 0.1 cm.

### 3. Routes tried (exact calls, errors, engine paths)

All engine paths are under `C:/Program Files/UE_5.8/Engine/Plugins/Experimental/MeshPartition/Source/`. All tool names are `mcp__unreal__call_tool` with the toolset named.

| # | Route | Result |
|---|---|---|
| A | `FHeightmapImporter::Import` (`MeshPartitionEditor/Public/MeshPartitionHeightmapImporter.h`; PNG only, `.cpp:120-185`; needs World Partition) | **No MCP caller.** Only callers: `UHeightmapImportTool::Shutdown` (`MeshPartitionModelingToolset/Private/MeshPartitionHeightmapImportTool.cpp`, an interactive tool run from the Mesh Terrain mode UI) and an automation test. Grep of all `UFUNCTION`/`BlueprintCallable` in the plugin: none wraps it. Importer itself works in this 5.8 build: `AutomationTestToolset.DiscoverTests`, then `RunTests ["MeshPartition.HeightmapImport.Verify_HeightmapImport_Creates_Expected_Modifiers_And_PreviewSections"]` returned Success in 1.7 s (it uses the plugin's own PNG in a throwaway world, so it proves the importer, not our heights). Needs a small editor C++ toolset to use it from MCP; **not written** (stop rule). |
| B | **Texture Patch modifier on a duplicated sample level (the route that works)** | **Pass.** Steps below. |
| 2 (research route 2) | `ActorTools.add_component` of a Mesh Partition component | Works: `UTexturePatchModifier` (`MeshPartitionEditor/Public/Modifiers/MeshPartitionTexturePatchModifier.h`, `BlueprintSpawnableComponent`) added with `owner=<plain Actor>`, `component_type={refPath:"/Script/MeshPartitionEditor.TexturePatchModifier"}`. |
| 1 (research route 1) | `AssetTools.duplicate` of `/PCGPrimitives_MeshPartitionInterop/Levels/L_MeshTerrain_Basic` | Works, including its one-file-per-actor files. |
| 4 (hand in Mesh Terrain mode) | Not needed | not tried |
| Other (unverified, not tried) | Static mesh as base via `StaticMeshTools.import_file` plus `MeshProviderModifier.SetStaticMesh`; `ConfigSettingsToolset`; Blueprint/Python in the editor | untried; `ProgrammaticToolset` only allows `json math datetime copy time re` and `execute_tool` (from `get_execution_environment`), so there is no `unreal` Python module through MCP. |

**What the sample level really is.** `L_MeshTerrain_Basic` is not flat: it is a 500 m x 500 m hilly terrain (up to about 50 m high) built from 16 "Actor" holders, each with a `MegaMeshMeshProvider` (class `MeshProviderModifier`, type `Base`, priority 0) on a 125 m tile, plus a `MeshPartition` actor (definition `MPD_Basic`, priority layers `Base_, Rough, Water, Road, Detail`). So the patch must be in a later layer than `Base` (we use `Rough`) and in AlphaBlend mode with `AlphaMode=AlwaysOne`, which overwrites the heights inside the patch rectangle.

**Steps (the repeatable recipe).** Scripts: `Tools/data/spike_heightfield/make_heightfield.py` (makes the PNG), `place_heightfield.py` and `readback_heightfield.py` (both run with `ProgrammaticToolset.execute_tool_script`).
1. `python Tools/data/spike_heightfield/make_heightfield.py` writes `heightfield_201.png` (16-bit grey, 201 x 201 samples = 200 x 200 cells of 20 m) and `heightfield_201.json`.
2. Prep (manual calls, because `SceneTools.load_level` refuses while the open level has unsaved changes, and this often needs two tries): `AssetTools.save_assets {asset_paths:[]}`; `AssetTools.duplicate {path:".../Levels/L_MeshTerrain_Basic", new_path:"/Game/Spikes/HeightfieldImport/<new name>"}`; `SceneTools.load_level` (if refused, `save_assets []` again and retry).
3. Run `place_heightfield.py`. It: imports the PNG as a texture with `TextureTools.import_file` (once), sets `sRGB=false`, `compressionSettings=TC_Displacementmap`, `mipGenSettings=TMGS_NoMipmaps`; scales the 16 provider actors by (8, 8, 1) and their locations by 8 (so the 500 m terrain becomes 4 km; the base mesh gets coarser, see gaps); adds a plain Actor with `TexturePatchModifier`; sets the height entry (`textureAsset`, `encodingScale=32000` cm = 320 m, `zeroInEncoding=0`, `alphaMode=AlwaysOne`, `blendMode=AlphaBlend`, `falloffDistance=0`); sets the patch (`affectedMegaMesh=<MeshPartition actor>`, `type=Rough`, `unscaledPatchCoverage=402000 x 402000`, vertical extents 100000 up and down); saves. Takes about 13 s.
4. Wait about 10 s (the terrain rebuilds on the editor thread; never sleep inside the script), then run `readback_heightfield.py`.

### 4. Readback (req 3)

Method: `SceneTools.trace_world` straight down at 5 positions; height = 200 000 - returned distance (cm). It hits the Mesh Terrain preview, not a compiled section. World position = (heightfield metre - 2000) x 100 cm; heightfield origin is the south-west corner. Expected = the analytic formula (the PNG quantisation step is 0.24 cm). **Tolerance stated before measuring: 100 cm (1 m)**, about 1/20 of a 20 m cell.

| Point | Heightfield (x, y) m | Expected cm | Run 1 (level L_HFSpike), by hand | Run 2 (L_HFSpike_Run2), by script | Error cm |
|---|---|---|---|---|---|
| P1 SW | 200, 200 | 1000.0 | 1000.0 | 1000.0 | 0.0 |
| P2 NW | 200, 3800 | 1000.0 | 1000.0 | 1000.0 | 0.0 |
| P3 centre | 2000, 2000 | 10019.3 | 10019.2 | 10019.2 | -0.1 |
| P4 bump peak | 3000, 1000 | 25000.0 | 24999.9 | 24999.9 | -0.1 |
| P5 east, off-grid | 3730, 2910 | 18650.0 | 18649.9 | 18649.9 | -0.1 |

Pass: all within 0.1 cm (limit 100 cm). Before the Coverage fix (400 000) Run 1 read 955, 955, 10019.2, 25018.7, 18693.2 (errors up to 45 cm), still inside the tolerance, so the fix was a calibration, not a rescue.

### 5. Repeatable (req 4)

Run 2 started from a fresh duplicate of the sample level and used only the scripts and tool calls above (prep step by hand); result identical to Run 1 to the 0.1 cm printed. Three script bugs were fixed on the way (wrong parameter name `exists(path=)`; `T(name=...)` clashing with the `name` argument; `load_level` inside the script failing on a dirty level). None changed the editor except leftover duplicate `L_HFSpike_Run2` which was deleted and re-made. Not tested: a different agent following only these notes (unverified); a second run in the same level (it would add a second patch).

### 6. Compile check (req 5)

No C++ edited; nothing to compile. Not applicable.

### 7. Nanite and Lumen (req 6)

From cvars (`EditorAppToolset.SearchCVars`) and `Config/DefaultEngine.ini`: `r.Nanite.ProjectEnabled=1`, `r.DynamicGlobalIlluminationMethod=1` (Lumen GI), `r.ReflectionMethod=1` (Lumen reflections), `r.GenerateMeshDistanceFields=True`. So the project has Nanite and Lumen switched on. **Whether this terrain itself renders with them is unverified**: I read heights from the editor preview (a dynamic mesh), not a compiled section, and took no screenshot. Source says compiled sections use Nanite and Lumen heightfield (M02 research, `MeshPartitionEditorUtils.cpp:341`, `MeshPartitionStaticMeshComponent.cpp:9`), not re-checked. Look and feel is the author's call.

### 8. Proposal for the backlog card (req 7; not decided)

Backlog card: [backlog-meshterrain-toolset](backlog-meshterrain-toolset-2026-11-12.md). **Proposed: reshape (do not drop, do not mark done).** Reason: its stated need ("a tool call creates a terrain in L_Smoke") is met for authoring without C++ by duplicating a sample level and adding one Texture Patch modifier, so the toolset is no longer needed for that. Still open and possibly worth a reshaped card: (1) a small agent Skill that holds the recipe above (its scope item 2; the Skill is not written); (2) a Terrain size independent of the sample's 500 m tiles (see gaps); (3) the compile-to-runtime-sections step for Shipping (M04); (4) whether the route also works on `L_Smoke`, which I did not try. The C++ toolset around `FHeightmapImporter` stays a fallback if the base-mesh resolution below is not acceptable. The author decides.

### 9. Autopsy

Summary for the author: one MCP-only way puts a 4 km heightfield into Mesh Terrain and we can read it back within a fraction of a centimetre; the route is not the one Epic's importer offers, so what we get is "a displacement layer on top of a coarse base mesh", not a freshly imported terrain.
- Outcome: hypothesis half right. I expected to need C++; the research doc said no tool calls the generator, which is true for the importer but missed that a modifier component can be added and driven with plain property edits.
- Process, good: reading the sample level first (it is not flat, it has 16 mesh providers) saved a wrong plan; writing the hypothesis first made the pivot visible; stating the tolerance before measuring and then seeing a 0.45 m error pointed to the Coverage rule.
- Process, bad: I assumed the sample terrain was flat and 4 km; the scale-up trick (multiply 16 provider transforms by 8) is a hack that works but I did not check the base-mesh vertex spacing, so the "heights land" test is only as fine as that spacing. I lost about four tool calls to schema guesses (required params missing) that `describe_toolset` already told me.
- Surprises: `load_level` refusing on a dirty level was flaky (needed `save_assets []` twice); the open level was an unsaved scratch containing a Landscape, which I moved into the owned folder as `PreservedUntitled_1` rather than discard.
- Single steps over 1 minute: none (longest: moving the Untitled level 16 s, the place script 13 to 15 s).

### 10. Gaps and design choices I stopped on

- **Base mesh resolution.** Heights come from a patch over a base mesh. At 8x scale the base vertices are 8x further apart than the sample's; I did not read the vertex spacing, so the readback proves heights at 5 points, not detail between vertices. A 20 m cell field may need adaptive tessellation (`tessellationMode`, not tried) or a denser base. Decision for the author/card 12.
- **Editor preview vs compiled section.** Readback is from the editor preview. Compiled (runtime/Shipping) sections not built or read. M04.
- **PCG readback** (`Get_MeshTerrain` query) not tried; used `trace_world` only.
- **Patch coverage** rule (edge to edge) is measured at one resolution (201 px), not read from source; recheck if the texture size changes.
- **Files left behind (all mine, safe to delete):** `Content/Spikes/HeightfieldImport/L_HFSpike` (run 1), `L_HFSpike_Run2` (run 2), `T_TestHeightfield`, `PreservedUntitled_1` (the user's unsaved scratch level, saved so it was not lost; the user may want to rename or keep it), plus their `__ExternalActors__`/`__ExternalObjects__` files. The editor is left with `L_HFSpike_Run2` open. `save_assets []` saved every dirty asset in the editor at the time, not only mine (I could not tell what else was dirty).
- Files outside `Content/Spikes` that the engine created: `Content/__ExternalActors__/Spikes/**` and `Content/__ExternalObjects__/Spikes/**` (one-file-per-actor storage for the copied levels).

## Test (orchestrator, 2026-11-19): verified

1. Pass. Hypothesis section 1 written before the routes in section 3, naming the importer as the first route and what would make it wrong.
2. Pass. Leading route (`FHeightmapImporter::Import`) tried: no MCP caller; importer itself proven by Epic's automation test. Working route recorded with exact calls. Untried routes marked `unverified`.
3. Pass. Agent: 5 points within 0.1 cm (tolerance 100 cm, stated first). Independent check by me at a sixth point (heightfield x 1000 m, y 3000 m; world -100000, 100000): `SceneTools.trace_world` distance 194999.92 cm, so height 5000.08 cm against 5000.0 expected.
4. Pass. Run twice from fresh duplicates, same readback (agent; I did not re-run the scripts).
5. Not applicable: no C++ written.
6. Pass as stated: project settings show Nanite and Lumen on; rendering on this terrain `unverified`.
7. Pass. Author decision 2026-11-19: reshape the backlog card (four open points, recorded on that card).
8. Pass. Verdict (half right) and autopsy present.

Also checked: `git status` shows no tracked file changed under `Content/` or `Source/`; `Content/PCG/` file times are outside the spike window. Open for card 12: base-mesh vertex spacing after the 8x scale (detail between points `unverified`).
