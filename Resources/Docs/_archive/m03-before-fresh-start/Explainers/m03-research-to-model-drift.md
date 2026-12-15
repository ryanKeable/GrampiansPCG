# How the model drifted from the research

**Summary.** The research did record the process. Layers were laid down flat, then thrust faults pushed slabs west and stacked them, then they were folded and tilted west ([forces-to-fields] l.40, [grampians-geology] l.22). The drift happened in two translation steps, each reasonable on its own. First, the M02 geology doc's "For the Patch" line shrank the history to its **end state**: "tilted hard and soft layers, then differential erosion" (l.13). Second, the terrain-rules doc copied a **modelling paper's setup** (Ward 2019: a pre-tilted stack plus even uplift) as the template (l.11). Thrust stacking got no rule at all. Folding got a rule but no numbers, so it defaulted to off, which made the no-fudge-dials rule switch a researched feature off. Every later check tested a card against its **own** requirements (format, citations, statistics), and none asked "does each stage of the research have a rule?". The grills asked about choices *inside* the end-state framing, never "model the process, or only its result?". That question should have been put to the author and wasn't.

**So what for the Patch:** the next rules doc needs a trace check: every research stage maps to a rule, or to a named, author-approved omission.

```mermaid
flowchart TB
  A["Research: flat layers, then thrust + stack, then fold + tilt west, then erosion"] -->|"'For the Patch' line keeps only the result"| B["M02 summary: tilted layers, then differential erosion"]
  B -->|"template taken from Ward 2019"| C["Terrain rules: pre-tilted stack, even uplift"]
  C -->|"no numbers, so default off"| D["Folding off; thrusts never a rule"]
  D -->|"checks test format and citations, not trace to research"| E["Rules verified 7/7"]
  E -->|"tuning targets statistics, blind to shape"| F["12 rounds of fitting heights and slopes"]
  F -->|"author compares to the research story"| G["Mismatch found 2026-11-19"]
```

Simplified: one chain; other cards (schemas, python-sim) passed the same framing along without changing it.

## Evidence

| Step | Where | What it says |
|---|---|---|
| Process recorded | `Research/m03-...--forces-to-fields.md` l.40 | "Layers were broken by thrust faults ..., stacked, then folded" |
| Process recorded | `Research/m02-...--grampians-geology.md` l.22 | "Giant faults push slabs sideways and stack them like cards. The stack is folded and tilts west" |
| Compressed to end state | same doc, l.13 | "the main idea is 'tilted hard and soft layers, then differential erosion'" |
| Template from a paper | `Research/m03-...--terrain-rules.md` l.11 | "the land rises evenly and the tilted hard layers stand up ... (the setup in Ward 2019)" |
| Thrusts dropped | same doc, rule table | No thrust or stacking row; S1 "Squeeze" builds the stack directly |
| Folding off | same doc, S2 row | "Default off", "numbers none" |
| Checks | `Kanban/m03-...--terrain-rules.md` Verification | 7 requirements, all format and citation; none trace to the research stages |

## A nuance the research adds (`unverified`, needs the research run)

`forces-to-fields` also records that today's land uplift is **late and small**: about 120 m regionally, up to about 250 m on the axis, around 12 to 6 million years ago ([R1][S3], l.58 and l.76). The mountain belt raised about 400 million years ago would have been worn away long before that. If that holds, the part of the forces stage that shapes today's Patch is the **geometry of the layers** (thrust repeats, folds, west tilt), more than the ground raised back then. So my earlier wording in `m03-two-stages.md`, "raise the ground before erosion", may be wrong. The research run should settle it from citable sources.
