# Scope

What "done" means for the project's deliverable: a seeded, procedurally generated, Grampians-based Patch, flown through in a Windows app.

## Area

- The Patch is a **4×4 km square (16 km²)** with a visible bounded diorama edge and no content beyond it.
- This doc is the authority for area.

## Generator

- The Patch is **seeded and procedural**. Its rules derive from real Grampians data.
- **Decided (2026-11-17):** terrain is generated offline in the editor from a recipe (Seed plus author-set dials) and baked into the app. The app loads baked terrain at launch. Generating a new Patch at launch is Nice tier. What it must produce: "What the generator makes" in `Kanban/m03n-terrain-by-forms-2026-12-11.md` (2026-12-11; replaces `02-objective.md`): new Patches whose forms match the reference relief's; how: `method-objective.md`. The author judges the result by eye beside C3 and C5; numbers only diagnose, and only correctness checks (tests, same Seed same bytes, locality) block a claim (clean-harness ticket 13).
- **Decided (2026-11-12):** deterministic Seeds are demoted to **Nice**. The target is still "the same recipe gives the same terrain" when re-baked, but it does not block "done". Vegetation scatter may vary between runs (whether it is baked or generated at launch is open). **Revised 2026-12-09 (ticket 13):** the generator's export must be identical for the same Seed on this machine, and that blocks a claim. The same terrain across machines and through PCG stays Nice and `unverified`.

## Tiers

Only Must items block "done".

| Tier | Features |
|------|----------|
| Must | Terrain, vegetation, sky and lighting, free-flight camera, minimal HUD (pick a baked recipe, quit) |
| Should | Water |
| Nice | Fauna/FX, audio, walk mode, deterministic Seeds across machines and PCG re-bakes, launch-time generation from a typed Seed |

## Performance

- Shipping Windows build on the dev PC at 1440p.
- Average ≥60 fps and 1% lows ≥45 fps over a fixed benchmark flight.
- Measured after loading, not during generation.

## Review seeds

Four fixed Seeds are used for every review and ship as the prototype: **42, 101, 202 and 303** (author, 2026-12-09, clean-harness ticket 02; replaces 42, 1337 and 2026, and the Seed-42-only rule). Every review picture shows C3 and C5 beside them. Terrain is baked per recipe, so the Review shots are repeatable.

## "AAA" acceptance

Two parts:

1. **Metrics gate (AI-verifiable):** Nanite and Lumen enabled, and the performance rule met.
2. **User sign-off** on fixed Review shots. The AI never judges look and feel.

## Real-data rule

- Generation rules draw on free or open-source data; sources are a guide, and a dial may be fitted to the reference. Data used is free or open-source with its licence recorded.
- The user compares the Review shots against photos in `Resources/References`.
- The DEM supplies the reference: C3, the ring of cells around it where they shape C3, and C5 (ticket 02). Numbers measured on it diagnose; they don't judge.

## Out of scope

- Multiplayer
- Save/load
- Platforms other than Windows
