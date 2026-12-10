---
id: "m03-terrain-modelling-2026-11-11--graph-params-test"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-17T22:48:42.480Z"
completedAt: null
labels: ["m03", "wayfinder:prototype"]
order: "a04"
---
# Test PCG graph with graph parameters (schema shape check)

Blocked by: none (follows `m03-terrain-modelling-2026-11-11--parameter-schemas`)

Why: `GetGraphSchema` on `/Game/PCG/PCG_MCPSmokeTest` returned an empty `graphParamsSchema` because that graph has no graph parameters. We have not seen the real JSON shape for graph parameters, which is the likely runtime home for the author-set terrain parameters (squeeze bearing, dome count). Learn the shape, then compare it with `Resources/Schemas/terrain/`.

Hypothesis (state it before building, per `~/.claude/PROTOTYPE-PROCESS.md`): a PCG graph with a few typed graph parameters returns a `graphParamsSchema` that carries name, type, description and default, but not mode, units, provenance or dependencies (our `x-` keys and `if/then` stay ours). Wrong if the output carries more (then drop our duplicates) or less (for example no defaults or ranges).

Scope: a throwaway test graph with 3 to 4 graph parameters: squeeze bearing (float), squeeze intensity (float), dome count (int), optionally dome radius (float). No terrain generation, no nodes beyond what the parameters need.

Rules:
- Step 1, before touching the editor: write the plan (asset name, path, parameters, types, defaults) into this card and get the author's OK. Do NOT create anything until the author confirms the name and location.
- Create the asset only through the unreal MCP (`SetGraphParams`, per the earlier finding that it takes name, type, description, container type and default). Use the `pgen-unreal` skill. Put it under `/Game/PCG/` with a clearly throwaway name (for example `PCG_ParamSchemaTest`). `asset-snapshot.cjs` backs assets up; do not edit .uasset files any other way.
- Only one agent touches the editor. Use `describe_toolset` on every toolset that could cover the step before saying a step is manual.
- Call `GetGraphSchema` on it and save the raw JSON excerpt in a new Detail block of `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--parameter-schemas.md`, with a comparison table against our schema fields.
- Do not decide the runtime format. Do not delete the asset; ask the author whether to keep or remove it.
- Closes with a short process/outcome autopsy (what was learned, what the hypothesis got right).

## Test & pass requirements

1. **Plan confirmed.** Check: the card holds the asset name, path, parameters, types and defaults, and records the author's OK before any editor call that writes. Expected: present.
2. **Asset created via MCP.** Check: `GetGraphSchema` (or an asset read) shows the asset with the planned parameters. Expected: names, types and defaults match the plan.
3. **Shape recorded.** Check: the raw `graphParamsSchema` JSON excerpt is saved in the schemas doc. Expected: trimmed to relevant keys, source tool named.
4. **Comparison.** Check: a table of Unreal's keys against ours (description, type, default, min/max, enum, mode, units, provenance, dependencies). Expected: each row says present, absent, or differs; a plain recommendation on what to change in `Resources/Schemas/terrain/`, with changes applied only if clearly needed and the validator re-run.
5. **Hypothesis verdict.** Check: states right/wrong and why. Expected: present.
6. **Cleanup question.** Check: the author is asked whether to keep or remove the test asset. Expected: recorded.

## Build notes

### Plan (step 1, awaiting author's OK; nothing created yet)

Asset: `/Game/PCG/PCG_ParamSchemaTest` (throwaway PCG graph, no nodes, graph parameters only). Tool: PCGToolset `SetGraphParams` via unreal MCP (toolset list to be re-checked with `describe_toolset` first).

| Name | Type | Default (placeholder) | Description (text we pass) |
|---|---|---|---|
| `SqueezeBearing` | float | 315.0 | Compass direction the squeeze came from, degrees clockwise from north. |
| `SqueezeIntensity` | float | 0.5 | How hard the squeeze was, relative 0 to 1. |
| `DomeCount` | int | 2 | How many magma domes to add. 0 means off. |
| `DomeRadius` | float | 500.0 | Footprint radius of a dome, metres. |

Defaults are placeholders chosen only so a default shows up in the output (our real schema default for `DomeCount` is 0, and bearing/intensity are unmeasured). Rule of the test: no min/max, enum or units are passed, so we see what Unreal adds by itself.

Hypothesis: the output carries name, type, description, default only; not mode, units, provenance, dependencies.

Author confirmed the plan (name, path, parameters, defaults) via AskUserQuestion before any write.

### Build notes

Plain summary: we made a throwaway graph with four parameters and asked Unreal to describe it. Unreal gives back only each parameter's name, type and description. It does not give back the default we set, nor any range, units, mode or source. So our schemas keep all of those; Unreal's output cannot replace them.

- Created `/Game/PCG/PCG_ParamSchemaTest` with PCGToolset `CreateGraph` + `SetGraphParams` (both returned success). Toolsets checked: PCGToolset.PCGToolset (covers it), ObjectTools (tried to read stored defaults; failed).
- `GetGraphSchema` output and the comparison table are in the schemas doc, Detail block "Real graph-parameter schema".
- No changes made to `Resources/Schemas/terrain/`, so the validator was not re-run.
- Not verified: where the defaults are stored, and whether ranges/enums can be attached to graph parameters at all (`SetGraphParams` has no field for them).

Hypothesis verdict: **partly wrong.** Right that mode, units, provenance and dependencies are absent (they stay ours). Wrong that it carries defaults: it carries only name, type, description. Practical meaning: at runtime Unreal will not tell an agent a parameter's default or range, so our schema files remain the only place for them.

Autopsy: the plan-first step cost one question and was quick. Passing a non-zero default was worth it, because it is what exposed that defaults are dropped. Missed: I did not test an enum or range parameter, so "can Unreal ever show min/max for graph parameters" is still open. Asset kept pending the author's answer on cleanup (below).

Cleanup question: asked the author whether to keep or remove `PCG_ParamSchemaTest` Answer: **keep for now.**