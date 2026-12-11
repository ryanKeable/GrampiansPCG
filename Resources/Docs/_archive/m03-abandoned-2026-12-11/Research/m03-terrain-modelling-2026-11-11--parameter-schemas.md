# JSON schemas for terrain parameters

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Research and pilot for card `m03-terrain-modelling-2026-11-11--parameter-schemas`. Written 2026-11-13. Pilot files: `Resources/Schemas/terrain/`. Facts about the parameters come from `m03-terrain-modelling-2026-11-11--forces-to-fields.md` (called F2F here).

## Summary

- A **JSON Schema** is a JSON file that describes what a settings file may contain (types, limits, required keys). A **validator** is a free program that checks a file against it.
- **Verdict on "fruitful?": yes, as an agent contract; modest, not magic.** The pilot (squeeze bearing and intensity, dome count, position, radius, height) works: a real validator accepts the good example and rejects the bad one.
- What it does well: one file per parameter group that an agent can read for meaning, units, source, which pipeline step reads it and what it drives, plus hard limits and the pinned / range / unset rule.
- What it cannot do: "min <= value <= max", and any rule that compares two numbers. A tool must check those. Annotations like `x-source` are only labels; a separate meta-schema is what forces every parameter to have them.
- Unreal 5.8 can write JSON schemas from its own types (a generator exists) but I found no JSON schema validator in the engine. So the schemas guide agents; they are not a runtime check.
- Biomes and materials: the scheme mostly carries over; first schema needs a different "what does this drive" idea (see below).
- Nothing here chooses which of the 14 candidate parameters get built, and nothing is loaded at runtime. That stays the author's call.

```mermaid
flowchart LR
  S["Schema files<br/>Resources/Schemas/terrain"] -->|"agent reads meaning, units, source, step"| A["Agent session"]
  A -->|"builds"| T["PCG / Mesh Terrain tools"]
  T -->|"read and write"| D["Editor data asset<br/>(runtime source of truth)"]
  S -.->|"validator checks example settings"| V["check-jsonschema"]
  D -.->|"runtime JSON load: open question"| S
```

Solid arrows are the plan; dotted ones are a check and an open question. Simplified: the tools do not exist yet.

## What JSON Schema can and cannot express

Draft used: **2020-12** (the current published draft; the validator supports it and older ones).

| Need | Verdict | How, and source |
|---|---|---|
| Types, units text, bounds (`minimum`, `exclusiveMaximum`) | Supported | Validation vocabulary sec. 6.2 [J2]. Units are text in an annotation; the standard has no unit type |
| Pinned / range / unset | Supported with a convention | `mode` field plus `if`/`then` (core sec. 10.2.2 [J1]) to say which keys each mode needs |
| Defaults | Supported with a convention | `default` is an annotation only: a mismatch never makes a file invalid (validation sec. 9.2 [J2]). Tools must apply defaults themselves |
| `unmeasured` default | Supported with a convention | No standard way to say "no default yet". Pilot uses `x-unmeasured: true` and the meta-schema demands either `default` or that flag |
| Dependencies (radius only when count > 0) | Supported, partly | `if`/`then`, `dependentSchemas`, `dependentRequired` [J1][J2]. Works on a pinned count; on a ranged count the value is unknown, so a tool must check |
| One of several shapes | Supported | `oneOf` (core sec. 10.2.1.3 [J1]) |
| Reuse | Supported | `$ref`, `$defs` (core sec. 8.2 [J1]) |
| Provenance (source ID), read-by step, field driven, process group | Supported with a convention | Unknown keywords are treated as annotations (core sec. 4.3.1 [J1]). Pilot uses `x-` keys. A formal "vocabulary" ($vocabulary, core sec. 8.1.2) would let a validator know them; not needed yet, `unverified` how well tools support it |
| Forcing every parameter to carry those annotations | Supported with a convention | A meta-schema: a schema that validates the group schemas (tested in the pilot) |
| Licence per parameter | Supported with a convention | Same `x-` route (put licence beside `x-source`). Not in the pilot; the licence sits in F2F's Sources table |
| **Range must contain default / min <= value <= max** | **Not expressible** | The spec compares an instance only to constants in the schema, never to another instance value [J2]. Pilot test: `min 90, max 20, value 10` passes the validator. Needs a tool-side check |
| **Any cross-field arithmetic** (e.g. dome height under 0.02 x radius) | **Not expressible** | Same reason |
| **"Ranged count > 0" dependency** | **Not expressible** | Needs the number, which only exists after the Seed picks. Tool-side |
| **Does `x-read-by` name a real step?** | **Not expressible** | Pilot limits it to integers 1 to 7, but the schema cannot check the list in the pipeline doc |

## Design shapes

| Shape | Good | Bad |
|---|---|---|
| One big schema | One file to read | Grows to 14+ parameters, then biomes and materials; every edit touches one file; hard to carry over |
| Meta-schema plus one schema per group | Small files, the meta-schema enforces the annotations, groups map to geological processes | Needs a file that ties groups together |
| Registry file indexing per-group schemas | Agents find groups in one place | Alone it checks nothing |

**Recommendation: meta-schema plus one schema per group, tied by a thin registry** (what the pilot does: `terrain-parameters.schema.json` is one `$ref` line per group). Reasons: a new parameter is a new entry in one small file, the meta-schema catches missing annotations, and the same shape can host biome or material groups later.

Author decides: whether to keep this shape when more groups arrive; and whether `x-` keys stay informal or become a formal vocabulary.

## Unreal fit

Checked in `c:\Program Files\UE_5.8\Engine\Source` and `Plugins\PCG`. Epic's online docs describe 5.9 and were not used.

Verified in the 5.8 install:
- `Json` module has `Dom/JsonObject.h`, `Dom/JsonValue.h`, `JsonUtils/JsonPointer.h`. `JsonUtilities` has `JsonObjectConverter.h` (turns structs into JSON and back, with a strict mode and a failure-reason output).
- `JsonUtilities/Public/JsonSchema/` holds `JsonSchemaGenerator.h`, `JsonSchemaEditorMetadata.h`, `JsonSchemaMemberPath.h`, `JsonSchemaPropertyFilter.h`. The generator header says it derives a JSON Schema from a `UStruct`, and that JSON matching it can be loaded with the converter. That is the other direction from ours: Unreal writes a schema from a data type; we wrote the schema by hand first.
- I found **no JSON schema validator** in `Json` or `JsonUtilities` (those folders only have the generator files above). A search for the word "schema" in those two modules found only the generator.
- PCG: `Helpers/IO/PCGJsonHelpers.h` and `Data/DataView/PCGDataViewNativeJsonConverters.h` convert PCG data to JSON. `PCGParamData.h` is the attribute-set data PCG uses to pass parameters (UCLASS `UPCGParamData`).
- `Plugins/Experimental/AIAssistant` mentions JSON schema in its headers; I did not read it.

`unverified`: which draft the generator's output follows (no `$schema` string found in the generator source); whether the unreal MCP toolsets (or the experimental AIAssistant) read schema files; how PCG graph parameters would be fed from a JSON file. No tool is designed here.

How an agent would use it: read the group schema before building a tool, so the tool's inputs, units and read-by step match the dictionary. If a runtime JSON file is ever wanted, the generator and `FJsonObjectConverter` are the likely route (`unverified`).

## Learning from Unreal

Unreal already describes its own parameters, so it is a free worked example. Paths are under `c:\Program Files\UE_5.8\Engine\`; "verified" means I read the header or saw the live MCP output on 5.8.

**Direction difference.** Unreal writes the schema from code (a `UPROPERTY` and its metadata become JSON). Ours is a hand-written contract that exists before any code. Putting the two side by side finds gaps in ours: anything Unreal can say that we cannot, and the reverse.

| Unreal system | What it does | What we copy | Status | Source |
|---|---|---|---|---|
| Property metadata `ClampMin` / `ClampMax` | A number's limits, written on the property | Same idea as our hard limits (`minimum`). Live output shows `ClampMin="0"` arriving as `"minimum": 0` | verified | `Plugins/PCG/Source/PCG/Public/Elements/PCGSurfaceSampler.h:134`; MCP output in Detail |
| `EditCondition` (plus `EditConditionHides`) | Shows or greys a field depending on another field or function, for example `EditCondition="bScaleMeshToBounds"` | Our "dome radius only when count > 0". Unreal keeps the rule in the editor UI; JSON Schema can only do it with `if`/`then`. The live schema output does not carry it (below) | verified (header); not in output | `PCGSettings.h:480`; `Elements/PCGSplineMeshParams.h:29` |
| `PCG_Overridable` | Marks a node setting that a parameter (data from outside the node) may replace. Header: "overridable by params on the CPU"; variants for GPU, `PCG_NotOverridable`, `PCG_OverridableChildProperties`, `PCG_OverrideAliases` | Our "pinned" vs "range" vs "unset" is a different idea (who picks the value), but both mark which values can come from outside the default | definition verified; exact runtime precedence of an override over the node value `unverified` | `Plugins/PCG/Source/PCG/Public/PCGCommon.h:411-430`; about 784 uses in 166 PCG headers (orchestrator count, not re-counted) |
| Graph parameters | Named, typed, described values added to a graph so each instance can override them. `SetGraphParams` takes name, type, description, container type, default as JSON | Closest match to one of our parameters: name, type, description, default | verified (tool schema); how they relate to our JSON `unverified` | MCP `describe_toolset PCGToolset.PCGToolset` (SetGraphParams, SpawnGraphInstance `jsonParams`) |
| `UseSeed()` and `Seed` | A node has a `Seed` setting only if its class opts in: "By default, settings do not use a seed" | Our rule "terrain randomness comes only from the Seed" fits: randomness is opt-in per node, and the Seed field hides itself when unused | verified | `PCGSettings.h:344-346`, `:480` (Seed with `EditCondition="UseSeed()"`, `PCG_Overridable`) |
| JSON schema generator | Builds a JSON Schema from a `UStruct`: doc comment becomes `description`, `ClampMin` becomes `minimum`, required keys listed. Optional per-property extra metadata keyed by member path | Same output keys as ours (`description`, `type`, `minimum`, `maximum`, `enum`, `required`). Its per-property metadata map is the nearest thing to our `x-` annotations | verified (header, example at lines 90-140) | `Source/Runtime/JsonUtilities/Public/JsonSchema/JsonSchemaGenerator.h`; `JsonSchemaEditorMetadata.h:14-45` |
| PCGToolset schema tools | `GetGraphSchema` (graph parameters as JSON plus pins) and `GetNativeNodeSchema` (settings as JSON plus pins): the likely way an agent reads a node's inputs | An agent tool author would read Unreal's schema for a node and ours for the terrain parameter that feeds it | verified (live calls); whether the output comes from the generator above `unverified` (I did not read the `.cpp`) | `Plugins/Experimental/Toolsets/PCGToolset/Source/PCGToolset/Public/PCGToolset.h:70, :180` |

**What the real output tells us** (compare Detail below):
- Unreal gives `type`, `description`, `minimum`, `maximum`, `enum`, `required`. Those are the keys we already use for the same job, so our basic shape matches.
- Unreal output has **no `default`**, **no `mode`**, **no units, source, read-by or drives**. Our extra keys cover real gaps: they are the part Unreal does not offer, not duplicates.
- `EditCondition` and `PCG_Overridable` do not appear in the output I saw, so an agent reading Unreal's schema cannot tell which fields depend on others. Our `if`/`then` dependencies are worth keeping.
- Suggested changes: none to the schema files. The shape is compatible; I found no reason to rename keys.

Not decided here: whether our schemas should ever be generated or cross-checked against Unreal's (the card keeps runtime JSON loading open).

## Carries over to biomes and materials?

| Part of the scheme | Biomes | Materials |
|---|---|---|
| Meta-schema forcing annotations | Yes | Yes |
| Units, bounds, `unmeasured`, source ID | Yes (species mix, density, slope limits) | Yes (colour, roughness ranges, texture scale) |
| Pinned / range / unset | Yes for numbers | Partly: many material settings are choices from a list or a texture, not a number |
| `x-read-by` (pipeline step) | Needs the scatter pipeline's steps, not terrain steps 1-7 | Needs the material layer or shader stage |
| `x-drives` (a field) | Drives a scatter mask or species weight, a different kind of target | Drives a material input, not a terrain field |
| Cross-field limits (e.g. climate vs species) | Many, and not expressible | Few |

A first biome or material schema would need: its own "read-by" list, a decided target for "drives", licences per asset (textures carry CC BY attributions), and the author's choice of parameters. No schemas written.

## Open questions

- Runtime format: should the game ever load JSON? Out of scope for now. Needs a Shipping-build check.
- Which of the 14 candidate parameters become real ones? Author picks.
- Are `x-` keys enough, or does the author want a formal vocabulary?
- Who runs the "min <= value <= max" and ranged-count checks: the tool, or a small checker script?
- `blocked-until-range` parameters (bearing, intensity, radius, height) cannot run unset until M05 or the author supplies a range.
- Numeric bearing ends, dome shape numbers: still `unmeasured` (F2F open questions).

---

## Detail

### Pilot validation run

Validator in a venv outside the repo (scratchpad). Commands from `Resources/Schemas/terrain/`:

```
check-jsonschema --check-metaschema common.defs.schema.json parameter.meta.schema.json squeeze.schema.json dome.schema.json terrain-parameters.schema.json
  ok -- validation done
check-jsonschema --schemafile parameter.meta.schema.json squeeze.schema.json dome.schema.json
  ok -- validation done
check-jsonschema --schemafile terrain-parameters.schema.json examples/valid.example.json
  ok -- validation done
check-jsonschema --schemafile terrain-parameters.schema.json examples/invalid.example.json
  $.squeeze.bearing.value: 450 is greater than or equal to the maximum of 360
  $.squeeze.intensity: 'max' is a required property
  $.squeeze.intensity: Unevaluated properties are not allowed ('mode' was unexpected)
  $.dome: False schema does not allow {'mode': 'pinned', 'value': 600}
  (exit 1)
```

Extra checks (not shipped as files): a group missing `description` and `x-source` is rejected by the meta-schema; `{"mode":"range","value":10,"min":90,"max":20}` passes (the not-expressible gap). The "Unevaluated ... 'mode'" line is a side effect of a failed branch, not a second real fault.

### Real PCGToolset schema output (read-only MCP calls, UE 5.8 editor)

Toolsets checked with `describe_toolset`: PCGToolset.PCGToolset, PCGToolset.PCGSpatialToolset (only RunPCGInstantGraph; no schema tools). Listed but not opened: AssetTools, ObjectTools, ProgrammaticToolset, EditorAppToolset, DataAssetTools (none obviously return parameter schemas; not checked in depth).

`GetGraphSchema` on `/Game/PCG/PCG_MCPSmokeTest` (the only graph in `Content/PCG`). Returned keys: `name`, `graphParamsSchema`, `inputPins`, `outputPins`. The graph has no graph parameters, so `graphParamsSchema` was an empty string, so no parameter shape was seen for graphs:

```
{"name":"PCG_MCPSmokeTest","graphParamsSchema":"",
 "inputPins":[{"name":"In","type":"Spatial","description":"Default input pin."}],
 "outputPins":[{"name":"Out","type":"Any","description":""}]}
```

`GetNativeNodeSchema "Surface Sampler"`. Returned keys: `name`, `description`, `propertiesSchema` (a JSON string), `inputPins`, `outputPins`. `propertiesSchema`, trimmed:

```
"pointsPerSquaredMeter": {"type":"number","description":"Controls the grid cell size, ...","minimum":0},
"pointExtents": {"title":"Vector","type":"object","properties":{"x":..,"y":..,"z":..},"required":["x","y","z"]},
"bUnbounded": {"type":"boolean","description":"..."},
"pointSteepness": {"type":"number","description":"...","minimum":0,"maximum":1}
```

`GetNativeNodeSchema "Spatial Noise"`, trimmed:

```
"mode": {"type":"string","title":"PCGSpatialNoiseMode","enum":["Perlin2D","Caustic2D","Voronoi2D","FractionalBrownian2D","EdgeMask2D"],"description":"The noise method used"},
"iterations": {"type":"integer","description":"How many times the fractal method recurses...","minimum":1,"maximum":100},
"voronoiCellRandomness": {"type":"number","description":"...","minimum":0,"maximum":1}
```

Comparison with our entries:

| Field | Unreal output | Ours |
|---|---|---|
| `type`, `description` | yes | yes |
| `minimum` / `maximum` | yes (from `ClampMin`/`ClampMax`; header check: `PCGSurfaceSampler.h:134`) | yes |
| `enum` | yes | not used in the pilot |
| `required` | yes, on structs | yes |
| `default` | no (header defaults such as `PointsPerSquaredMeter = 0.1f` are not in the output) | yes, or `x-unmeasured` |
| mode (pinned/range/unset) | no | yes |
| units, `x-source`, `x-read-by`, `x-drives`, `x-unmeasured` | no | yes |
| `EditCondition`, `PCG_Overridable` | not in output | `if`/`then` for dependencies; overrides not modelled |
| Seed field | not shown for either node (so whether they use a seed is not visible here) | not applicable |

Camel-case keys: Unreal turns `PointsPerSquaredMeter` into `pointsPerSquaredMeter`, matching our camelCase naming rule.

### Real graph-parameter schema (test graph with 4 parameters, UE 5.8 editor)

Test graph `/Game/PCG/PCG_ParamSchemaTest` (throwaway), made with PCGToolset `CreateGraph` then `SetGraphParams` (name, type, description, containerType, defaultValueJson). Defaults passed: 315.0, 0.5, 2, 500.0. Then `GetGraphSchema`. Raw `graphParamsSchema`:

```
{"squeezeBearing":{"type":"number","description":"Compass direction the squeeze came from, degrees clockwise from north."},
 "squeezeIntensity":{"type":"number","description":"How hard the squeeze was, relative 0 to 1."},
 "domeCount":{"type":"integer","description":"How many magma domes to add. 0 means off."},
 "domeRadius":{"type":"number","description":"Footprint radius of a dome, metres."}}
```

Shape: a flat map of name to `{type, description}`. No wrapping `properties`/`required`. Names are lower-camel-cased (`SqueezeBearing` to `squeezeBearing`). `Float` and `Integer32` became `number` and `integer`.

| Field | Unreal output | Ours | Change to `Resources/Schemas/terrain/`? |
|---|---|---|---|
| `type`, `description` | present | present | none |
| `default` | **absent**, though we passed defaults | present (`default` or `x-default-note`) | none; keep ours. Unreal's defaults live in the graph asset but this tool does not show them (where they are stored: unverified) |
| `minimum` / `maximum` | absent (none could be passed to `SetGraphParams`; only seen on node properties) | present | none; ranges stay ours |
| `enum` | absent (not tested; no enum param in the test) | `x-modes` only | none |
| `required` | absent | present | none |
| mode, units, provenance, dependencies | absent | present | none; stay ours |

`GetGraphStructure` does not list the parameters either (nodes and edges only). `ObjectTools.get_properties` for `UserParametersStruct` failed (property not readable by that name), so stored defaults were not confirmed.

### Sources and licences

| ID | Source | Licence / status |
|---|---|---|
| J1 | JSON Schema 2020-12 Core (`json-schema.org/draft/2020-12/json-schema-core`), sec. 4.3.1, 8.1.2, 8.2, 10.2.1, 10.2.2. Read via page fetch (first 100,000 characters plus a later section) | Internet-Draft by the JSON Schema project; licence of the text not checked, `unverified`. Facts only, nothing copied |
| J2 | JSON Schema 2020-12 Validation (`.../json-schema-validation`), sec. 6.2, 6.5.4, 9.1-9.5 | Same |
| V1 | `jsonschema` (python-jsonschema, github.com/python-jsonschema/jsonschema), v4.26.0, supports 2020-12 | MIT (README and installed package metadata) |
| V2 | `check-jsonschema` v0.39.0, the command-line front end used | Apache-2.0 (PyPI classifier; licence text not read) |
| E1 | UE 5.8 install headers named in Unreal fit | Epic EULA; read locally |
| F | F2F doc and its sources G, T, S4, D1 | As listed there; D1 is `unverified` |

Claims not read in the spec: the unknown-keyword rule (sec. 4.3.1) came through a fetch summary of the document's first half; `if/then/else`, `dependentSchemas`, `oneOf` definitions were confirmed in a second fetch; `dependentRequired` sec. 6.5.4 came through the validation spec fetch. All via summarising fetches, not a full read: `unverified` to that extent. Behaviour of every keyword used in the pilot was confirmed by the validator run.
