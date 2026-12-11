---
id: "m04-seeded-terrain-2026-11-11"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-12T00:00:00.000Z"
completedAt: null
labels: ["m04"]
order: "b2"
---
# M04 - Seeded runtime terrain

Blocked by: [M03R generator rebuild](m03r-generator-rebuild-2026-12-11.md) and [Unreal import](backlog-unreal-import-2026-12-11.md). M03 closed as a fail (`done/m03-terrain-modelling-2026-12-11.md`).

Prove the baked terrain loads in a Shipping build and generate the 4x4 km Patch from a Seed with a visible bounded edge. Source: Plan.md Stage 0-1; DoD gap: 4x4 km bounded diorama.

Proposed, not from the brief. Added during M01 planning; goal only, to be mapped when the milestone starts.

## Reading (2026-11-20, `unverified`)

From the [`unreal-packaging`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/unreal/unreal-packaging/SKILL.md) skill (targets UE 5.8; not installed). These bear on the Shipping-load spike:

- Content that nothing references isn't cooked. Baked Mesh Terrain sections must be referenced by the level or listed under "Additional Asset Directories to Cook".
- In 5.8 the cook output goes into the Zen store, so `Saved/Cooked` holds only a marker. Package with `-pak`, or the build can't be shipped.
- Shipping builds strip logging. Smoke-test a Development build first and check its log for the `LoadMap` line.
- Use `RunUAT BuildCookRun` so the build can be repeated from the command line.
