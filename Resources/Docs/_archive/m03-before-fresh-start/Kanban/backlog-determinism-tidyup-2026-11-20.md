---
id: "backlog-determinism-tidyup-2026-11-20"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-11-20T00:00:00.000Z"
modified: "2026-11-20T00:00:00.000Z"
completedAt: null
labels: ["backlog", "wayfinder:task"]
order: "c3"
---
# Determinism tidy-up for the Python generators

Raised from the 2026-11-20 review of the `procedural-gen` skill ([source](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/procedural-gen/SKILL.md), Apache-2.0; not installed). The C++ side stays item 7 of [Unreal tooling backlog](backlog-unreal-future-skills-tools-2026-11-12.md).

## Summary

A Seed should keep giving the same terrain, so Review shots can be repeated. Three things work against that today:

- **One random stream per generator.** Every stage draws from one stream in a fixed order (`relief/generator.py:133-136`: base, then warp, then detail). Adding or reordering one draw quietly changes everything after it, so Seed 42 changes shape.
- **numpy may change its random sequence between versions.** numpy's design note NEP 19 drops the old promise. The venv has `numpy==2.5.5`, but no file records that.
- **Nothing records which code made a picture.** An output folder can't be traced back to a commit or library version.

Checked 2026-11-20: `relief.generator` gave identical hashes for Seeds 42, 1337 and 2026 in two separate runs on this PC. Other machines are `unverified`.

## Scope

1. **One stream per stage.** Each random stage draws from its own stream, `np.random.default_rng([seed, n])`, with a fixed `n` per stage. This follows the existing convention in `ridges/traced_erode.py:46`. It covers `relief/generator.py`, `relief/noise.py` callers, `erosion/model.py`, `ridges/model.py` and `ridges/traced.py`. Update each module's "Seed draws, in order" docstring to name the stage numbers. Leave `Tools/sim` alone: it is frozen as a reference (Plan.md, 2026-11-19).
2. **Pin libraries.** Add `Tools/requirements.txt` with the venv's current versions, from `pip freeze`.
3. **Record the source of each output.** Every script that writes a heightfield or Review pictures also writes `provenance.json` into the output folder: the recipe, the git commit (plus whether the tree was dirty) and the numpy version.
4. **Two-run test.** Add a pytest that generates Seeds 42, 1337 and 2026 in two separate Python processes and checks that the height hashes match, and that different Seeds give different hashes.

## Note for the editor-module card

When the simulation is ported to C++ (`m03-terrain-modelling-2026-11-11--editor-module`), draw randomness only from an `FRandomStream` seeded from the recipe Seed. Never use `FMath::Rand`, `FMath::FRand` or `FMath::RandRange`, which draw from one global generator. In 5.8, `FRandomStream` is a 32-bit integer formula (`Engine/Source/Runtime/Core/Public/Math/RandomStream.h:364`) and PCG mixes seeds with fixed integer arithmetic (`Engine/Plugins/PCG/Source/PCG/Private/Helpers/PCGHelpers.cpp:35-48`). Kept here because that card is uncommitted work.

## Open (author)

- **When to run it.** Scope 1 changes the terrain for every Seed once, so pictures waiting for review (for example `procgen-relief--generator`) would need regenerating. Run it between tuning rounds, not during a review.

## Test & pass requirements

1. `rg -n "default_rng\((p|r)\.seed\)" Tools/relief Tools/erosion Tools/ridges` finds no single-stream calls.
2. `Tools/requirements.txt` matches `Tools/.venv/Scripts/python -m pip freeze` for numpy, scipy and landlab.
3. Running `python -m relief.generator` from `Tools/` writes `provenance.json` with recipe, commit and numpy version.
4. The new two-run pytest passes, and all existing tests under `Tools/` still pass.
5. The author has seen the regenerated Seed 42, 1337 and 2026 pictures. Look and feel is the author's call, so the card stays `ready-to-test` until then.
