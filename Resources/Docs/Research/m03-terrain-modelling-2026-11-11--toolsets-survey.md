# Survey of the other Unreal MCP toolsets

Card `m03-terrain-modelling-2026-11-11--toolsets-survey`. Written 2026-11-13, UE 5.8 install, read-only. Paths below are under `c:\Program Files\UE_5.8\Engine\` unless stated.

## Summary

- **Yes, an agent can use an editor Data Asset for the terrain parameters, with no new tooling for the basics.** `DataAssetTools.create` makes one, `ObjectTools.get_properties` / `set_properties` read and write it, and `ObjectTools.list_properties` returns a JSON schema of its fields.
- **One catch: the Data Asset needs a C++ class first.** `create` only accepts a class that derives from `UDataAsset`, and the project has no such class yet (`Source/PGenAusLandscape` holds only the module files). Writing that class is a normal C++ job, not an MCP job.
- **The schema Unreal gives you is thin.** It carries the field's doc comment (as `description`), its type, `ClampMin` as `minimum` and `ClampMax` as `maximum`. It does not carry units, `EditCondition`, `UIMin`/`UIMax` or defaults. Our hand-written schemas in `Resources/Schemas/terrain/` still hold everything else (units, source, pinned/range/unset).
- **So the two layers fit together:** the C++ properties give a checked, typed home for the numbers (with min and max); our JSON schemas give the meaning and the rules that compare fields.
- **New toolsets are easy to add.** A Project toolset is a C++ class derived from `UToolsetDefinition` whose static functions carry `meta = (AICallable)`. The input and output schemas come from the C++ signature and doc comments, so we write no schema by hand for a tool (the planned MeshTerrain toolset follows that).
- **Nothing was written.** Only `list_toolsets` and `describe_toolset` were called, plus file reads.

```mermaid
flowchart LR
  C["C++ UDataAsset class<br/>(to be written)"] -->|"asset_type"| CR["DataAssetTools.create"]
  CR -->|"makes"| DA["Terrain parameters<br/>Data Asset"]
  C -->|"list_properties: description, min, max"| LP["ObjectTools"]
  LP -->|"agent reads fields"| A["Agent"]
  A -->|"get / set_properties (JSON)"| DA
  S["Our JSON schemas<br/>units, source, mode, rules"] -.->|"agent reads for meaning"| A
```

Simplified: the C++ class does not exist yet; "set" writes in memory and `AssetTools.save_assets` saves it.

## Toolsets present

`list_toolsets` returned 21 toolsets. "Opened" = `describe_toolset` called. Tool names for toolsets I did not open come from the 5.8 Python source (`Plugins/Experimental/Toolsets/EditorToolset/Content/Python/editor_toolset/toolsets/*.py`) and so are verified from source, not from the live schema.

| Toolset | Tools (count) | Schema facility | Relevance to us | Status |
|---|---|---|---|---|
| **DataAssetTools** | `create` (1) | None. Takes `asset_type` class ref; output is a ref to the new asset | High: makes the parameter Data Asset | **opened**, verified |
| **ObjectTools** | `list_properties`, `get_properties`, `set_properties`, `reset_properties`, `get_class`, `search_subclasses` (6) | `list_properties` returns a JSON schema of a class's properties; `get`/`set` use JSON | High: reads the schema and values, writes values | **opened**, verified |
| **AssetTools** | 20: find/load/save/delete/move/duplicate assets, `read_file`, `write_file`, tags, referencers, dependencies | None for properties. `get_asset_tags` gives registry tags only | Medium: find, load and save the Data Asset | **opened**, verified |
| **ProgrammaticToolset** | `execute_tool_script`, `get_execution_environment` (2) | None; its `get_execution_environment` returns instructions and allowed modules (not called, see open questions) | Medium: batch many calls in one Python script | **opened**, verified (schema); environment text `unverified` |
| **EditorAppToolset** | 19: cvars, selection, camera, PIE start/stop, `CaptureViewport`, `CaptureAssetImage` | None | Low: PIE and captures for later checks | **opened**, verified |
| **AgentSkillToolset** (ToolsetRegistry) | `ListSkills`, `GetSkills`, `CreateSkill`, `UpdateSkill` (4) | None | Low now; the backlog MeshTerrain skill uses it | **opened**, verified |
| PCGToolset / PCGSpatialToolset | see parameter-schemas doc | `GetGraphSchema`, `GetNativeNodeSchema` | High (already surveyed) | opened earlier |
| DataTableTools | `search_row_structs`, `create`, `get_schema`, `add_rows`, `get_rows`, `set_rows`, ... (10) | `get_schema` returns the column schema as JSON (`data_table.py:83`) | Medium: alternative store for parameters (one row per parameter group) | listed; tool names from source; `unverified` live |
| CurveTableTools | `create`, `add_row`, `add_key`, `set_keys`, ... (9) | None seen | Low (curves such as falloff profiles, later) | listed; from source |
| BlueprintTools | 44 tools (graphs, variables, nodes) | None for parameters | Low | listed; from source |
| ActorTools / SceneTools | actor transforms, tags, components / level load, place, trace | None | Low now; needed to place actors | listed; from source |
| MaterialTools / MaterialInstanceTools | expressions and parameters / scalar, vector, texture params | `list_parameters` on a material instance | Low now; relevant at the materials milestone | listed; from source |
| PrimitiveTools, StaticMeshTools, SkeletalMeshTools, StringTableTools, TextureTools | mesh and texture edits | None | None | listed; from source |
| LiveCodingToolset | `CompileLiveCoding` | None | Needed after we write the C++ class | listed (project CLAUDE.md) |
| AutomationTestToolset | discover, run, results | None | Possible for tests | listed |
| LogsToolset | read log, set verbosity | None | Low | listed |

Installed in 5.8 but **not in `list_toolsets`** (plugin not enabled here): `ConfigSettingsToolset` ("listing, inspecting, and editing Config Settings sections"), `DataRegistryToolset`, `GameplayTagsToolset`, `PluginToolset`, `SemanticSearchToolset`, and others under `Plugins/Experimental/Toolsets/` (their `.uplugin` files). No `MeshTerrain` or `MeshPartition` toolset exists in that folder (directory listing).

## Answers

### 1. What each toolset does, and does it accept or return a schema?

See the table. Only three give a schema of *data*: `ObjectTools.list_properties`, `DataTableTools.get_schema`, and the two PCG schema tools. Every tool also publishes an `inputSchema` / `outputSchema` of its own call, generated from its signature (visible in the `describe_toolset` output; for example `ObjectTools.set_properties` takes `instance` as `{refPath}` and `values` as a JSON string).

### 2. Create and read a Data Asset and its schema?

Yes, in three steps (all verified in source; I did **not** run them, see Build notes):

1. **Create:** `DataAssetTools.create(folder_path, asset_name, asset_type)` returns `{returnValue: {refPath}}` of the new asset (`describe_toolset` output; `data_asset.py:16-35`). It asserts `asset_type` derives from `UDataAsset` (`data_asset.py:27`).
2. **Read schema:** `ObjectTools.list_properties(instance)` returns a string: the `properties` object of a JSON Schema for the object's class (`object.py:51-62`; `ToolsetLibrary.cpp:49-72`). By default only user-visible properties are included (`ToolsetLibrary.h:26-31`).
3. **Read / write values:** `get_properties(instance, [names])` returns a JSON string of values (`ToolsetLibrary.cpp:74-115`). `set_properties(instance, values)` takes a JSON string; it is **not all-or-nothing**: good keys are written even if another key fails (`ToolsetLibrary.h:48-65`).

Then `AssetTools.save_assets([...])` saves it (`describe_toolset` output).

Needs a class first: a C++ `UCLASS()` deriving from `UDataAsset`. `ObjectTools.search_subclasses` can then find it. Whether a Python- or Blueprint-defined class also works is `unverified`.

"User-visible" filter: `CPF_BlueprintVisible | CPF_BlueprintAssignable`, plus `CPF_Edit` when the editor is open (`ToolsetRegistry/Private/ToolsetRegistry/ToolsetJson.cpp:38-50`). Whether an `EditAnywhere` property *without* `BlueprintReadWrite` is included depends on how the flag test combines them; `unverified`. Safe choice: mark parameters `EditAnywhere, BlueprintReadWrite`.

### 3. Do property tools expose metadata (ClampMin, EditCondition, units)?

Only a little. The schema generator that `list_properties` uses (via `FJsonSchemaGenerator`, `ToolsetJson.cpp:202-212`) takes, per property, from `Source/Editor/JsonUtilitiesEditor/Private/JsonSchema/JsonSchemaGeneratorEditor.cpp` (about lines 480-510):

| Unreal metadata | In the schema? | Our field |
|---|---|---|
| Doc comment / tooltip | Yes, as `description` | `description` |
| `ClampMin`, `ClampMax` (numeric only) | Yes, as `minimum`, `maximum` | `minimum`, `maximum` |
| Function parameter defaults | Yes, but only for function parameters, not for properties | `default` (properties have none in the schema) |
| `EditCondition` | **No** (no match in the generator) | `if`/`then` dependencies |
| `UIMin`, `UIMax`, `Units`, `Category` | **No** (no match) | units text, none |

Reading that file did not search for every metadata key; I grepped `ClampMin|UIMin|Units|EditCondition|ToolTip` in `JsonUtilities` and the `JsonUtilitiesEditor` source folder. This matches what the PCG schema output showed earlier. Not covered by Unreal: pinned/range/unset, source, read-by, drives, unmeasured. Those stay ours.

Two follow-ons for the Data Asset class: put the doc comment and `ClampMin`/`ClampMax` on each property, and keep them in step with our schema's `description`, `minimum`, `maximum` by hand (no tool checks they agree).

### 4. Does ToolsetRegistry define how toolsets declare schemas?

Yes. Conventions for a C++ Project toolset (all from `Plugins/Experimental/ToolsetRegistry/` and `PCGToolset`):

- **Class:** derive from `UToolsetDefinition` (abstract `UCLASS`). Tools are **static** `UFUNCTION`s marked `meta = (AICallable)`; `meta = (AIIgnore)` silences the check for helpers (`Public/ToolsetRegistry/ToolsetDefinition.h:12-17`; check in `Private/.../ToolsetDefinition.cpp:11-25`). Example: `PCGToolset.h:29-78` (`UFUNCTION(meta = (AICallable), Category = "PCG|GraphParams")`).
- **Schema is derived, not declared:** `ToolsetJson::StructToJsonSchema(InFunction)` builds the tool's input/output schema from the function's parameters (`ObjectFunctionToolCall.cpp:295`). Doc comments become `description` (the `@param` text for parameters). So: comment every parameter, and use `ClampMin`/`ClampMax` on numeric struct members you want bounded.
- **Return values** are wrapped as `{returnValue: ...}` (seen in every `describe_toolset` output; `ObjectFunctionToolCall.cpp:516`). Structs come out as JSON objects with `required` keys (see `GetGraphSchema` → `FPCGGraphSchema`).
- **Object and class parameters** are references `{refPath}` (`ReferenceConverter.cpp`; visible in every schema above).
- **Errors:** raise a script error / return an error string; calls run on the game thread (`tool_call` docstring, `ToolsetRegistry/Content/Python/toolset_registry/__init__.py:46-70`).
- **Module setup:** the PCGToolset `Build.cs` depends on `ToolsetRegistry` and `EditorScriptingUtilities`; its `.uplugin` lists `ToolsetRegistry` as a plugin dependency (`PCGToolset.Build.cs`, `PCGToolset.uplugin:27-35`). Toolsets are editor-only (`ToolsetRegistry.uplugin`: `"EditorOnly": true`, module type `Editor`), which fits "authoring only" in project CLAUDE.md.
- Python route also exists: `@toolset_registry.tool_call` on a static method of a `unreal.ToolsetDefinition` subclass (`object.py:8-14`). The project plans C++ (backlog MeshTerrain card), so the C++ convention applies.

How registration happens at startup (`RegisterToolsetClass`, `UToolsetRegistry.cpp:22`) I did not trace; `unverified`. The `create-toolset` skill is the working guide for this.

### 5. Recommendations (none applied)

1. **Schema dictionary (`Resources/Schemas/terrain/`):** no key changes. Add a note to its README that Unreal's own schema carries only `description`, `minimum`, `maximum` (and `required`, `enum`, `type`), so `units`, `x-*`, `mode` and cross-field rules stay in our files.
2. **Plan: add a small task** "write the terrain parameters `UDataAsset` class" (C++, `Source/`), before any task that needs `DataAssetTools.create`. Give each property a doc comment and `ClampMin`/`ClampMax` matching our schema, `EditAnywhere, BlueprintReadWrite`. Needs a Live Coding compile; a new class needs an editor restart only if it adds a `UFUNCTION` (project CLAUDE.md), not obviously for a plain data class (`unverified`).
3. **Check agreement between the C++ class and our schemas** with a short test: call `list_properties` on the Data Asset and compare `minimum` and `maximum` with the JSON schema. Could be a step in the card that builds the class.
4. **Backlog MeshTerrain toolset card:** follow the conventions in answer 4 (static `AICallable` functions, doc comments on every parameter, struct inputs with `ClampMin`/`ClampMax`, depend on `ToolsetRegistry`). No schema file needed per tool.
5. **Keep the Data Asset vs graph parameters choice with the author.** Both are readable by agents (graph params via `GetGraphSchema`, the Data Asset via `list_properties`). `DataTableTools.get_schema` is a third home, noted but not recommended: parameters here are single values, not rows.

## Open questions (placeholders, none guessed)

- Which properties does `list_properties` return for `EditAnywhere` without `BlueprintReadWrite`? Needs a read-only call on a real Data Asset once the class exists.
- Does a Data Asset class defined in Blueprint or Python work with `create` (`UDataAsset` check at `data_asset.py:27` suggests yes for any subclass)? `unverified`.
- `get_properties` output shape for nested structs, arrays, enums: `unverified` until run.
- What does `ProgrammaticToolset.get_execution_environment` say (allowed modules)? I did not call it: the card limits calls to `list_toolsets` and `describe_toolset`, and I could not confirm it is free of side effects beyond its description.
- Does the experimental `ConfigSettingsToolset` or `DataRegistryToolset` matter (project settings as the parameter store)? Not enabled here; not examined.
- Does the author want a check that the C++ class and the JSON schemas agree, and who runs it?

## Sources

All local, read in the 5.8 install on 2026-11-13; licence: Epic EULA, nothing copied beyond short identifiers.

| Ref | Path |
|---|---|
| T1 | Live `describe_toolset` output for DataAssetTools, ObjectTools, AssetTools, ProgrammaticToolset, EditorAppToolset, AgentSkillToolset |
| T2 | `Plugins/Experimental/Toolsets/EditorToolset/Content/Python/editor_toolset/toolsets/data_asset.py`, `object.py`, `data_table.py` and the other `*.py` for tool names |
| T3 | `Plugins/Experimental/ToolsetRegistry/Source/ToolsetRegistry/Public/ToolsetRegistry/ToolsetLibrary.h`, `ToolsetDefinition.h`; `Private/ToolsetRegistry/ToolsetLibrary.cpp`, `ToolsetJson.cpp`, `ObjectFunctionToolCall.cpp`, `ToolsetDefinition.cpp` |
| T4 | `Source/Editor/JsonUtilitiesEditor/Private/JsonSchema/JsonSchemaGeneratorEditor.cpp`; `Source/Runtime/JsonUtilities/Public/JsonSchema/JsonSchemaGenerator.h` |
| T5 | `Plugins/Experimental/Toolsets/PCGToolset/Source/PCGToolset/Public/PCGToolset.h`, `PCGToolset.Build.cs`, `PCGToolset.uplugin` |
| T6 | Related: `m03-terrain-modelling-2026-11-11--parameter-schemas.md` (Learning from Unreal) |
