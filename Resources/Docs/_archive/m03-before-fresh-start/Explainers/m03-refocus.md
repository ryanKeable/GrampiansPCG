# M03: where the effort went, against the aim

**Summary.** The aim of M03 is Unreal tools (C++ and PCG feeding Mesh Terrain) that generate Grampians-like terrain from a recipe. The milestone chained those tools behind a fully calibrated Python sim: the editor module (card 12) waits for the calibration run (card 10), and the PCG graph (card 13) waits for card 12. Calibration has taken 12 tuning rounds, a diagnosis, a creep rewrite, a cell-size change and a convergence check, and the sim still gives a different result for each step size. The one Unreal card with no blockers, the Mesh Terrain spike (card 11), has not started. So nothing yet exists in Unreal.

**So what for the Patch:** the open Unreal risk (can a heightfield get into Mesh Terrain at all, in 5.8?) is untested, while the Python reference gets polished.

```mermaid
flowchart LR
  R["5 Terrain rules (verified)"] -->|rules| P["9 Python sim (built)"]
  P -->|heightfield| C["10 Calibration (stuck: 12 rounds, fixes, not converged)"]
  C -->|"calibrated reference (blocks)"| E["12 Editor C++ module (not started)"]
  H["11 Mesh Terrain spike (no blockers, not started)"] -->|import route| E
  E -->|module and recipe asset| G["13 PCG terrain graph (not started)"]
  G -->|recipe gives terrain| D["M03 destination: Mesh Terrain in the editor"]
```

Simplified: done research cards (1 to 4, 6 to 8) and sub-task cards are left out. Card states read from each card's `status:` on 2026-11-19.
