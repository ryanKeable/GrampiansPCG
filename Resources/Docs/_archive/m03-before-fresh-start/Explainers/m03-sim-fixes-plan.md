# Plan: sim fixes, steps 1 to 4 (draft, being grilled)

Draft written 2026-11-19 during the grilling of steps 1 to 4 from `m03-sim-diagnosis.md`. Every arrow is a "must finish before" link. Nothing is built until the author confirms the plan.

```mermaid
flowchart LR
  S1["Step 1: remove slope cap, nonlinear creep (build agent)"] -->|"sim code settled"| S2["Step 2: step-size convergence runs"]
  S3["Step 3: texture statistic (build agent, same time as step 1)"] -->|"texture can be compared"| S2
  R["Start-surface research (running now)"] -->|"findings and author decision"| S4["Step 4: reset the start surface"]
  S1 -->|"loop.py free"| PP["Process pictures (build agent)"]
  PP -->|"sim code settled"| S2
  S2 -->|"step length fixed"| S4
  S4 -->|"all four fixes in"| T1["Re-tune round 1, then pause for the author's look"]
  T1 -->|"author says go on"| T["Further re-tune rounds"]
```

Simplified: tests, cards and the report update are left out.
