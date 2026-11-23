---
id: "m03-terrain-modelling-2026-11-11--parameter-schemas"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-17T22:48:58.698Z"
completedAt: null
labels: ["m03", "wayfinder:research"]
order: "Zy"
---
# JSON schemas for terrain parameters

Blocked by: none (reads `m03-terrain-modelling-2026-11-11--forces-to-fields`)

Investigate turning the author-set terrain parameters (squeeze direction and intensity, magma doming, and later others) into a dictionary of JSON schemas that future agent sessions read when building the tools that drive PCG and Mesh Terrain. If fruitful, the same approach could define how biomes are populated and how materials/textures are defined.

Decided with the author (2026-11-13):
- **Role: agent contract only.** The schemas are a design-time contract for agents. The editor data asset stays the runtime source. Runtime JSON loading is NOT in scope; list it as an open question.
- **Depth: doc plus pilot schemas.** An investigation doc plus a working pilot, so "fruitful?" rests on an artefact.
- The 14 candidate parameters in the forces-to-fields doc are NOT chosen yet (depends on the tools). The pilot covers only the two the author named: squeeze (direction, intensity) and magma dome. Axes convention N=+X, E=+Y, up=+Z is accepted.
- Biome and material schemas are NOT written now; the doc gives a verdict on whether the approach carries over.

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--parameter-schemas.md` and pilot files in `Resources/Schemas/terrain/`.

## Test & pass requirements

1. **Summary.** Check: the doc opens with a plain-language summary of about 10 lines (what we found, what it means for the Patch, a verdict on "fruitful?"). Expected: present, no C++, one picture (Mermaid) of how schema, agent and tools connect.
2. **What JSON Schema can and cannot express here.** Check: a table of the needs (pinned / value plus range / unset, units, bounds, defaults, `unmeasured` defaults, cross-field rules such as "range must contain default", dependencies such as "dome radius only when dome count > 0", provenance: source ID and licence per parameter, which pipeline step reads it) against what the standard supports, naming the draft version used and the source for each claim. Expected: each row says supported, supported with a convention, or not expressible; sources cited with licences.
3. **Design choice.** Check: a short comparison of 2 or more shapes (one big schema vs a meta-schema plus one schema per parameter group vs a registry file indexing per-group schemas), with a recommendation. Expected: a table, one recommendation, reasons, and what the author decides.
4. **Pilot files.** Check: `Resources/Schemas/terrain/` has a parameter meta-schema, schemas for squeeze and dome, one example instance, and an index/README for agents saying how to read and extend the dictionary. Expected: files exist; the schemas and example validate with a real validator (run it, show the command and output); one deliberately invalid example is rejected. Defaults taken from the research doc only; `unmeasured` stays `unmeasured` (no invented numbers). Dome controls marked "creative layer, not seen in the Grampians".
5. **Agent-readability.** Check: each parameter carries machine-readable fields for description (plain words), geological process group, units, default or unmeasured flag, source ID, read-by pipeline step, and the field it drives. Expected: present on every pilot parameter.
6. **Unreal fit.** Check: a short section on how an agent would consume the schemas when building PCG and Mesh Terrain tools (what Unreal 5.8 offers for JSON and for PCG parameters, per the installed engine, not Epic's 5.9 docs). Expected: facts verified against the 5.8 install or marked `unverified`; no tool design decided.
7. **Verdict for biomes and materials.** Check: a section saying which parts of the scheme carry over to biome population and material/texture definitions, which do not, and what the first biome or material schema would need (no schemas written). Expected: reasoned and short; open questions listed.
8. **Citations and licences.** Check: each claim has a source and licence (JSON Schema spec, validator licence). Expected: free/open only; unverified marked.
9. **Open questions.** Check: placeholders, none guessed (includes the runtime-format question).

**Style (author).** Journal style: short headings, plain bullets, terms defined in one clause, main body about one page, detail below.

## Build notes

- Made: research doc `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--parameter-schemas.md`; pilot in `Resources/Schemas/terrain/` (README, registry, meta-schema, common defs, squeeze, dome, valid and invalid examples). Draft 2020-12.
- Validator: `check-jsonschema` 0.39.0 (Apache-2.0) over `jsonschema` 4.26.0 (MIT), venv in the scratchpad, nothing installed in the repo. Commands and output are in the doc Detail and the README. Valid example and group schemas pass; invalid example rejected (exit 1).
- Req 1-3, 5-9: doc sections present. Req 4: files exist, validated, defaults only from the research doc, `unmeasured` kept (bearing, intensity, radius, height), dome marked creative / not seen in the Grampians. Req 5: meta-schema enforces annotations (negative test run).
- Not expressible (stated in doc): min <= value <= max, cross-field arithmetic, ranged-count dependency, checking read-by step names.
- Unverified: spec text was read via summarising fetches, not in full; licence of the spec text; which draft Unreal's schema generator emits; any validator or runtime loading in Unreal (none found); `x-` keys as a formal vocabulary.
- Follow-up (2026-11-13): added "Learning from Unreal" to the doc (table of 7 Unreal systems, verified or `unverified`, with source paths), a "Real PCGToolset schema output" block in Detail (live read-only MCP: GetGraphSchema on PCG_MCPSmokeTest returned an empty `graphParamsSchema`; GetNativeNodeSchema for Surface Sampler and Spatial Noise returned type/description/minimum/maximum/enum/required, no default, mode, units or EditCondition), and a "Mapping to Unreal" table in the schema README. No schema file changed, so the validator was not re-run. Unverified: override precedence of `PCG_Overridable`, whether the toolset output uses the JSON generator, any Unreal equivalent of "range".
- Not verified by author: look and feel not applicable. Status left `ready-to-test` for the author or orchestrator to verify.