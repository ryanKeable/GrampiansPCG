---
id: "m03-terrain-modelling-2026-11-11--schemas-extend"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b08"
---
# Extend the terrain parameter schemas to the dial list

Blocked by: [terrain-rules](m03-terrain-modelling-2026-11-11--terrain-rules.md) (its dial list)

The pilot in `Resources/Schemas/terrain/` covers only squeeze and dome. Add schemas for the other dials that `terrain-rules` names (for example erosion amount, rock hardness ratio, uplift), following the pilot's conventions (README, meta-schema, Draft 2020-12). The schemas stay a design-time contract for agents; the editor data asset stays the runtime source (decision of 2026-11-13). Finding from `graph-params-test`: Unreal reports only name, type and description for graph parameters, so ranges, defaults, units and sources live only in these files.

Owns: `Resources/Schemas/terrain/**`, `Tools/` validator runs only.

## Test & pass requirements

1. **One schema per dial group.** Check: each dial from the `terrain-rules` list appears in a schema file, registered in the registry file. Expected: none missing, none extra.
2. **Validates.** Check: run `check-jsonschema` on every new schema and on an updated valid example (same command as the pilot README). Expected: pass.
3. **Invalid example rejected.** Check: the invalid example still fails, plus one new invalid case for a new dial. Expected: exit 1 with the reason.
4. **No invented defaults.** Check: each default comes from `terrain-rules` or is flagged `unmeasured`. Expected: no number without a source ID.
5. **README updated.** Check: the agent README lists the new groups and the Unreal mapping table is still true. Expected: present.

## Build notes

Built 2026-11-18. Picture: none (schema files, no concept to draw).

**Files** (all in `Resources/Schemas/terrain/`): new groups `folding`, `granite`, `startsurface`, `erosion`, `uplift`, `finish`, `run`; `squeeze` gained `layerThickness`; all nine registered in `terrain-parameters.schema.json`. New `examples/invalid-new-dials.example.json`; `valid.example.json` now has every group; README updated.

**Dials (terrain-rules "Handed on" list, 17 new):** layerThickness, foldAmplitude, foldWavelength, graniteShare, noiseAmplitude, ringWidth, rainfall, kCap, kBase, diffusivity, upliftRate, alongRidgeNoise, criticalSlope, outwashGradientCap, screeAmount, loopCount, timeStep. K is kept as cap and base (not the ratio option).

**Changes beyond adding dials:**
- `x-read-by` is now rule IDs (S1..F1) instead of pipeline steps 1-7, as the dial list asked. Meta-schema pattern `^[SLF][0-9]$`; pilot dials remapped (bearing, intensity to S1; dome parts to S3, my mapping from the rule table).
- Meta-schema allows a new `x-unverified: true` for a default that is a placeholder.
- `run` dials accept only mode `pinned` (enforced), since terrain-rules pins them.

**Defaults:** only numbers from terrain-rules, each flagged. Real defaults: rainfall 860 mm/yr [A]; graniteShare 0, foldAmplitude 0, alongRidgeNoise 0 (default-off decisions). Placeholders marked `x-unverified`: kCap 1e-8, kBase 3e-7, upliftRate 2e-5, outwashGradientCap 0.05. `x-unmeasured`, no number: layerThickness, foldWavelength, noiseAmplitude, ringWidth, diffusivity (range noted only), criticalSlope (range noted only), screeAmount, loopCount, timeStep.

**Squeeze bearing:** calibration-method (Q11) says set it from window A's ridge bearing (63.4 deg). I left it `x-unmeasured` and recorded the input in its note, because the conversion is not settled: ridges run at right angles to the bearing, so it could be 153.4 or 333.4 (which side the slabs moved to). Author to decide; `calibration-run` sets it.

### Test run 2026-11-18 (author asked)
Reqs 1-5 re-run by script: no missing or extra dials, all groups registered and in README, defaults all sourced or flagged, valid exit 0, both invalid examples exit 1. Four default-off/sourced defaults were exempt from the unverified-flag check. Unreal mapping table not re-checked.

### Checks run
check-jsonschema 0.39 in a scratchpad venv (not in the repo), run from the schemas folder:
- Req 2: `--check-metaschema` on all 12 schemas, group files against the meta-schema, valid example: all exit 0, "ok -- validation done".
- Req 3: `invalid.example.json` exit 1 (bearing 450, intensity max missing, dome radius with count 0). `invalid-new-dials.example.json` exit 1 (graniteShare 1.5 over max 1; rainfall 0 not above 0; loopCount mode 'pinned' expected).
- Req 1, 4, 5: checked by reading against the dial list and README, not by a script. Not tested: that min <= value <= max (not expressible, as before).
- Not verified: the Unreal mapping table was not re-checked against the engine; no new rows were added.
