---
id: "m03-terrain-modelling-2026-11-11--toolsets-survey"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-17T22:47:17.918Z"
completedAt: null
labels: ["m03", "wayfinder:research"]
order: "a08"
---
# Survey the other Unreal MCP toolsets for schema and parameter facilities

Blocked by: none (follows `m03-terrain-modelling-2026-11-11--parameter-schemas`)

Why: the schemas follow-up only opened PCGToolset and PCGSpatialToolset. Five toolsets were listed but not examined: AssetTools, ObjectTools, ProgrammaticToolset, EditorAppToolset, DataAssetTools. They may offer schema, parameter, data-asset or property-reading facilities that decide how agents build the PCG and Mesh Terrain tools and where the author-set parameters live (editor data asset vs graph parameters). Also list any other toolset present that could plausibly matter (for example a MeshTerrain or MeshPartition toolset, ToolsetRegistry itself).

Scope: READ-ONLY. `list_toolsets` and `describe_toolset` only, plus header reads in the 5.8 install (`c:\Program Files\UE_5.8\Engine\Plugins\Experimental\Toolsets\` and `ToolsetRegistry`). Calling a tool that writes, saves, creates or deletes is out of scope. This card can run in parallel with `m03-terrain-modelling-2026-11-11--graph-params-test` only because it never writes; if a read call would change editor state, skip it and say so.

Questions to answer, each with a source (tool schema or header path:line) or marked `unverified`:
1. For each toolset: what it does, which tools it exposes, and whether any returns or accepts a schema (JSON schema of a struct, data asset, object properties).
2. Can an agent create and read a Data Asset (the editor data asset the author chose as the runtime source of terrain parameters) and read its property schema through these tools? Which tool, what output shape?
3. Does anything read or write an object's properties in a way that exposes metadata (ClampMin, EditCondition, units)? Compare with our schema fields.
4. Does `ToolsetRegistry` itself define how toolsets declare parameter schemas (so new Project toolsets, such as the MeshTerrain one in `backlog-meshterrain-toolset-2026-11-12`, can follow it)? Cite the conventions.
5. What would change in `Resources/Schemas/terrain/` or the plan because of what you find? Recommendation only.

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--toolsets-survey.md`, starting with a ~10-line plain-language summary, a table (toolset, tools, schema facility, relevance, verified or `unverified`), the answers to questions 1-5 and open questions. Note: Epic's MCP docs describe UE 5.9; this project is on 5.8, so verify against the install.

## Test & pass requirements

1. **Summary.** Check: ~10-line plain summary at the top. Expected: present.
2. **Coverage.** Check: all toolsets from `list_toolsets` appear in the table; the five named ones have been opened with `describe_toolset`. Expected: none left "listed only"; the table names which toolsets were opened.
3. **Questions 1-5 answered.** Expected: each with a cited source or `unverified`.
4. **Read-only.** Check: no write call was made. Expected: stated in the Build notes with the list of calls made.
5. **Recommendation.** Check: a short list of proposed changes to the schema dictionary or plan, none applied. Expected: present.
6. **Open questions.** Expected: placeholders, none guessed.

## Build notes

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--toolsets-survey.md` (summary, table, answers 1-5, open questions, sources).

**Read-only. MCP calls made (all of them):**
1. `mcp__unreal__list_toolsets`
2. `describe_toolset` x6: `editor_toolset.toolsets.data_asset.DataAssetTools`, `...object.ObjectTools`, `...asset.AssetTools`, `...programmatic.ProgrammaticToolset`, `EditorToolset.EditorAppToolset`, `ToolsetRegistry.AgentSkillToolset`.

No other tool was called (`get_execution_environment`, `list_properties` etc. skipped: outside the card's scope). Everything else was file reads under the 5.8 install (`Plugins/Experimental/Toolsets`, `ToolsetRegistry`, `Source/Editor/JsonUtilitiesEditor`) and the project docs.

**Coverage:** the five named toolsets plus AgentSkillToolset were opened. The other toolsets (DataTable, CurveTable, Blueprint, Actor, Scene, Material, MaterialInstance, Primitive, StaticMesh, SkeletalMesh, StringTable, Texture, LiveCoding, AutomationTest, Logs) are in the table with tool names taken from the 5.8 Python source, marked "from source", not opened live.

**Unverified:** what `list_properties` returns on a real Data Asset (no class exists yet); `EditAnywhere`-only visibility; `get_execution_environment` text; how toolsets register at startup.

Status set to `ready-to-test`; not verified.