# Terrain parameter dictionary

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

Agent contract only. The editor data asset stays the runtime source; nothing here is loaded by the game. Research and verdict: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--parameter-schemas.md`. Facts (defaults, ranges, source IDs, pipeline steps): `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--forces-to-fields.md`, section Parameters.

Draft: JSON Schema 2020-12.

## Files

| File | Job |
|---|---|
| `terrain-parameters.schema.json` | Registry. One `$ref` line per group. An instance has one key per group. |
| `parameter.meta.schema.json` | Meta-schema. Checks a group file gives every parameter the required annotations. |
| `common.defs.schema.json` | Shared `setting` shape: mode plus value, min, max. |
| `squeeze.schema.json` | S1: bearing, intensity, layerThickness. |
| `folding.schema.json` | S2: foldAmplitude, foldWavelength. Default off. |
| `granite.schema.json` | S3: graniteShare. Default 0. |
| `dome.schema.json` | S3: count, position, radius, height. Creative layer. |
| `startsurface.schema.json` | S4: noiseAmplitude, ringWidth. |
| `erosion.schema.json` | L1 to L3: rainfall, kCap, kBase, diffusivity. |
| `uplift.schema.json` | L4: upliftRate, alongRidgeNoise. |
| `finish.schema.json` | F1: criticalSlope, outwashGradientCap, screeAmount. |
| `run.schema.json` | Loop settings: loopCount, timeStep. Pinned only. |
| `examples/valid.example.json` | Passes. One entry per group. |
| `examples/invalid.example.json` | Rejected on purpose: bearing 450, range intensity with no max, dome radius while count is 0. |
| `examples/invalid-new-dials.example.json` | Rejected on purpose: graniteShare 1.5, rainfall 0, loopCount as a range. |

Rule IDs (S1 to F1) are the steps in `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md`. Pinned simulation settings that are not dials: exponents m = 0.5 and n = 1, step order.

## How to read a parameter

One parameter = one entry under `properties` in a group file. Annotation keys (a validator ignores unknown keys; agents read them):

| Key | Meaning |
|---|---|
| `description` | Plain-words meaning. |
| `x-group` | Geological process group. |
| `x-units` | Units. |
| `default` | Researched default, when one exists. |
| `x-unmeasured: true` | No researched default. Never fill a number in. Instead of `default`. Note in `x-default-note`. |
| `x-source` | Source IDs from the forces-to-fields Sources table, or a Research doc name (`terrain-rules`, `sandstone-erodibility-k`) or short name (`Ward2019`, `Roering1999`) where no ID exists. |
| `x-read-by` | Rule IDs from terrain-rules (S1-S4 setup, L1-L4 loop, F1 finish). Replaces the pilot's pipeline step numbers 1-7. |
| `x-unverified: true` | A default is given but is a placeholder not backed by a read primary source. Used with `x-default-note`. |
| `x-drives` | Fields (field table) the parameter changes. |
| `x-modes` | Modes the parameter accepts. |
| `x-unset` | What "unset" does: `researched-range` (Seed picks inside a researched range), `blocked-until-range` (no range yet, cannot run unset until M05 or the author gives one), `default-off`, `seed-places`. |
| `x-layer` / `x-seen-in-grampians` | `creative` and `false` for dome entries. The meta-schema forces `false` for creative ones. |

## Pinned, range, unset

A numeric setting is an object with `mode`:

- `{"mode":"pinned","value":90}` one value, Seed does not touch it.
- `{"mode":"range","value":90,"min":70,"max":110}` Seed picks inside min..max.
- `{"mode":"unset"}` Seed picks inside the researched range (see `x-unset`).

The schema enforces which keys each mode needs and the hard limits of the unit (bearing 0 to under 360, intensity 0 to 1). It does NOT enforce min <= value <= max (not expressible in JSON Schema). Tools must check that themselves.

"Dome parts only when count > 0" is enforced only when count is pinned to 0. For a ranged count, tools must check.

## Mapping to Unreal (UE 5.8, read in the install; no tool or runtime format decided)

Details and sources: research doc, section "Learning from Unreal".

| Ours | Nearest Unreal mechanism | Fit | Status |
|---|---|---|---|
| `minimum` / `maximum` hard limits | `ClampMin` / `ClampMax` metadata (appears as `minimum`/`maximum` in `GetNativeNodeSchema`) | Same job | verified |
| Dependencies via `if`/`then` ("dome radius only when count > 0") | `EditCondition` metadata (UI show/hide; not in the schema output) | Same intent, different place | verified |
| `pinned` (Seed does not touch it) | A node setting left at its value, not marked `PCG_Overridable` | Loose analogy: Unreal has no "pinned" word | `unverified` |
| `range` (Seed picks inside min..max) | No equivalent found in the PCG headers I read; `Seed` plus a noise node would do the picking | Not matched | `unverified` |
| `unset` and `x-unset` values (`researched-range`, `blocked-until-range`, `default-off`, `seed-places`) | `PCG_Overridable` (a param may replace the node's value) and graph parameters (per-instance overrides of a named default) say who can supply a value; none says "no value yet" | Partial: supply route yes, "unmeasured" no | definition of `PCG_Overridable` verified (`PCGCommon.h:411`); override precedence `unverified` |
| Randomness only from the Seed | `UseSeed()`: nodes have a `Seed` only if they opt in (`PCGSettings.h:346`) | Fits | verified |
| `x-source`, `x-read-by`, `x-drives`, `x-unmeasured`, `x-units` | Nothing in `GetNativeNodeSchema` / `GetGraphSchema` output | Ours fills a gap | verified (live output) |

The real node schema has no `default` key and no mode, so our schemas stay the place where defaults and modes live.

## Add a parameter

1. Copy an entry in the right group file (or start a new `<group>.schema.json` and add one `$ref` line to the registry).
2. Take default, range and source from the research doc. Unknown stays `x-unmeasured: true`. Do not invent numbers.
3. Fill every annotation in the table. The meta-schema catches missing ones.
4. Name: lowercase, one word where possible, `camelCase` if not; file `<group>.schema.json`.
5. Run the checks below.

## Check (free validator: check-jsonschema, Apache-2.0, built on python jsonschema, MIT)

Install outside the repo, for example `python -m venv <dir>; <dir>/Scripts/pip install check-jsonschema`. Run from this folder:

```
check-jsonschema --check-metaschema common.defs.schema.json parameter.meta.schema.json squeeze.schema.json folding.schema.json granite.schema.json dome.schema.json startsurface.schema.json erosion.schema.json uplift.schema.json finish.schema.json run.schema.json terrain-parameters.schema.json
check-jsonschema --schemafile parameter.meta.schema.json squeeze.schema.json folding.schema.json granite.schema.json dome.schema.json startsurface.schema.json erosion.schema.json uplift.schema.json finish.schema.json run.schema.json
check-jsonschema --schemafile terrain-parameters.schema.json examples/valid.example.json
check-jsonschema --schemafile terrain-parameters.schema.json examples/invalid.example.json
check-jsonschema --schemafile terrain-parameters.schema.json examples/invalid-new-dials.example.json
```

The first three print `ok -- validation done`. The last two must fail (exit 1).
