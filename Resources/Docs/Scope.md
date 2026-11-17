# Scope

What "done" means for the project's deliverable: a seeded, procedurally generated, Grampians-based Patch, flown through in a Windows app.

## Area

- The Patch is a **4×4 km square (16 km²)** with a visible bounded diorama edge and no content beyond it.
- **Flag:** `Resources/ProjectBrief.md` and the plan-milestones card still say "10 km²". That figure is stale and needs a separate edit; this doc is the authority for area.

## Generator

- The Patch is **seeded and procedural**. Its rules derive from real Grampians data.
- **Decided (2026-11-17):** terrain is generated offline in the editor from a recipe (Seed plus author-set dials) and baked into the app. The app loads baked terrain at launch. Generating a new Patch at launch is Nice tier. The simulation behind it is calibrated against the Vicmap DEM.
- **Decided (2026-11-12):** deterministic Seeds are demoted to **Nice**. The target is still "the same recipe gives the same terrain" when re-baked, but it does not block "done". Vegetation scatter may vary between runs (whether it is baked or generated at launch is open).

## Tiers

Only Must items block "done".

| Tier | Features |
|------|----------|
| Must | Terrain, vegetation, sky and lighting, free-flight camera, minimal HUD (pick a baked recipe, quit) |
| Should | Water |
| Nice | Fauna/FX, audio, walk mode, deterministic Seeds (same recipe, same terrain), launch-time generation from a typed Seed |

## Performance

- Shipping Windows build on the dev PC at 1440p.
- Average ≥60 fps and 1% lows ≥45 fps over a fixed benchmark flight.
- Measured after loading, not during generation.

## Review seeds

Three fixed Seeds are used for every review: **42, 1337 and 2026.** The same three are used for every review. Terrain is baked per recipe, so the Review shots are repeatable.

## "AAA" acceptance

Two parts:

1. **Metrics gate (AI-verifiable):** Nanite and Lumen enabled, and the performance rule met.
2. **User sign-off** on fixed Review shots. The AI never judges look and feel.

## Real-data rule

- Every generation rule cites a free or open-source data source.
- The user compares the Review shots against photos in `Resources/References`.
- The DEM is the calibration target for the terrain simulation; every dial range cites the calibration report.

## Out of scope

- Multiplayer
- Save/load
- Platforms other than Windows
