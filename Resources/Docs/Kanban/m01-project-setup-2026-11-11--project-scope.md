---
id: "m01-project-setup-2026-11-11--project-scope"
status: "verified"
priority: "medium"
assignee: null
epic: "m01-project-setup-2026-11-11"
dueDate: null
created: "2026-11-11T00:00:00.000Z"
modified: "2026-11-12T04:59:39.350Z"
completedAt: null
labels: ["m01", "wayfinder:grilling"]
order: "a0"
---
# Detail project scope

Settle and write down the project's deliverable as `Resources/Docs/Scope.md`, plus any glossary terms it introduces. The scope covers what "done" means for the seeded, procedurally generated Grampians-based patch, the priority tiers, and how each part is checked.

## Test & pass requirements

1. **Scope doc exists.** Check that `Resources/Docs/Scope.md` is present and covers every item below. Expected: no item is missing or contradicts the brief, except the area (item 2).
2. **Area.** Check the stated patch size. Expected: 4×4 km square (16 km²) with a visible bounded diorama edge and no content beyond it. The doc flags that the brief's "10 km²" is stale and needs a separate edit.
3. **Generator definition.** Check that the doc defines the patch as seeded and procedural, with rules derived from real Grampians data. Expected: same seed gives the same terrain, vegetation scatter may vary, and generation runs at app launch with no load-time limit.
4. **Tiers.** Check that every feature is assigned a tier. Expected:
   - Must: terrain, vegetation, sky and lighting, free-flight camera, minimal HUD (seed entry, quit).
   - Should: water.
   - Nice: fauna/FX, audio, walk mode.
   - Only Must items block "done".
5. **Performance rule.** Check the stated target. Expected: Shipping Windows build on the dev PC at 1440p, average ≥60fps and 1% lows ≥45fps over a fixed benchmark flight, measured after loading.
6. **Seed coverage.** Expected: 3 fixed seeds are named, and the same 3 are used for every review.
7. **"AAA" acceptance.** Expected: two parts. A metrics gate the AI can verify (Nanite and Lumen enabled, fps rule met) and the user's sign-off on fixed review shots. The AI never judges look and feel.
8. **Real-data rule.** Expected: every generation rule cites a free or open-source data source, and the user compares the review shots against photos in `Resources/References`.
9. **Out of scope.** Expected: multiplayer, save/load, and platforms other than Windows.
10. **Glossary.** Expected: any new terms (for example Patch, Seed, Tier, Review shots) are added to `Resources/Docs/GLOSSARY.md` with no implementation detail.