---
id: "m03-terrain-modelling-2026-11-11--python-sim--recipe"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--python-sim"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "c1"
---
# Recipe: validate and resolve dials

Wave 1. Blocked by: none. Parent: [python-sim](m03-terrain-modelling-2026-11-11--python-sim.md); read its section "Split into sub-cards" first (module contract, known pitfalls).

Move the recipe checking out of the first draft `Tools/sim/sim.py` (functions `validate`, `resolve`, `RecipeError`) into `Tools/sim/recipe.py`, add `load(path)`, and tidy. The draft already validates against `Resources/Schemas/terrain/terrain-parameters.schema.json` with `jsonschema` (installed in `Tools/.venv`). Do not edit `sim.py`.

Owns: `Tools/sim/recipe.py`, `Tools/sim/tests/test_recipe.py`, `Tools/sim/recipes/seed42.json`, `seed1337.json`, `seed2026.json`, `bad.json` (already exist; keep placeholders, change only if a test shows they are wrong)
May read, not edit: `Resources/Schemas/terrain/**`, `Tools/sim/sim.py`, `Tools/sim/consts.py`

## Test & pass requirements

1. **Accepts the good recipes.** Check: `validate` on the three seed recipes. Expected: no error.
2. **Rejects the bad one.** Check: `validate` on `bad.json` (bearing 450). Expected: `RecipeError` whose text names `dials/squeeze/bearing`. Also rejects a non-integer or negative seed, and extra top-level keys.
3. **Resolve modes.** Check: pinned gives its value; range gives a value inside min..max and the same Seed gives the same value; unset with a schema default gives the default; unset with no default raises `RecipeError` naming the dial; a range with min > value raises.
4. **Flat dials.** Check: `resolve` on a seed recipe returns exactly the 20 dial names in the contract, all floats, none missing.
5. **Random only from the rng.** Check: `resolve` uses no other random source (grep `random` in `recipe.py`). Expected: only the passed `rng`.

Run with: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_recipe.py`

## Build notes

Done 2026-11-18 by the recipe agent (haiku). Narrow test: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_recipe.py`, exit 0.

**Made:** `Tools/sim/recipe.py` (new, from the draft's validate/resolve; adds `load`, `DIAL_NAMES`, `GROUPS`), `Tools/sim/tests/test_recipe.py` (new, plain asserts). Fixtures `recipes/seed42.json`, `seed1337.json`, `seed2026.json`, `bad.json` unchanged. `sim.py` not edited.

**Changes from the draft (tidy, same contract):**
- `resolve` now goes through one `_one` path for recipe dials and for omitted dials. Dome was missing from the omitted-dials list, so `dome.count` was never filled; it is now.
- An unset dial whose schema default is itself `unset` (dome.position) now raises `RecipeError`; the draft raised a KeyError.
- Removed the dict-valued `value` branch: no schema setting has a dict value (`setting` requires a number).
- `validate` maps schema refs back to `SCHEMA_DIR` by prefix instead of `removeprefix("file:///")`, which only worked on Windows paths.

**Requirements (real output of the narrow test):**
1. Good recipes accepted: `ok: validate accepts seed42.json, seed1337.json, seed2026.json`.
2. Bad recipe: `dials/squeeze/bearing/value: 450 is greater than or equal to the maximum of 360`. Non-integer, negative, bool and string seeds rejected; extra top-level key rejected (`exactly the keys`).
3. Resolve modes: pinned kept (layerThickness 450.0); range bearing 65.902 inside [53.4, 73.4], same Seed same value, different Seed different value; unset kCap takes default 1e-8; unset bearing (no default) raises naming `squeeze.bearing`; range with value below min raises.
4. Each seed recipe resolves to exactly the 20 contract dials, all `float`. Omitted dome/granite filled from defaults.
5. `rg random` equivalent: the test asserts `"random" not in recipe.py`, and resolve runs against a stand-in rng whose only allowed method is `uniform` (1 call, the one range dial in seed42). Passed.

**Gap for the orchestrator (not guessed):** `folding.foldWavelength` has no schema default, so a recipe that omits the whole `folding` group is refused. Seed recipes pin it, so they are fine. If the author wants omitted folding to mean "off", the schema needs a default; I did not change the schema.

**Unverified:** none in this card's scope. Not checked: the sim's own use of `recipe.py` (assemble card).

