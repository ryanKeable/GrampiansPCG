---
id: "m03-terrain-modelling-2026-11-11--late-uplift"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:research"]
order: "b11s"
---
# Research: cause and size of the late uplift (rule E3)

Source: reshape grill, 2026-11-19 (author yes). Starting point: `Resources/Docs/Explainers/m03-late-uplift.md` (search summaries only).

Owns: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--late-uplift.md`, new files under `Resources/References/late-uplift/`, this card.

## Test & pass requirements

1. **Summary first.** About 10 plain lines plus a picture (cause chain or timeline). Expected: present.
2. **Read in full.** Holford et al. 2011 (open copy) and the archived Victorian Resources Online landform pages are read, not summarised from search. Expected: each claim in the explainer confirmed, corrected or marked `unverified`.
3. **Numbers for E3.** Uplift amount near the Grampians, timing, shape (even, tilted or domed), and whether faults were reactivated near the Patch, each cited with licence or `unmeasured`. Expected: table.
4. **Trace.** Each process found maps to a rule (E3 or a candidate new rule) or a proposed omission for the author. Expected: none missing.

## Build notes

- Research doc: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--late-uplift.md`; sources list: `Resources/References/late-uplift/SOURCES.md`.
- Read in full: Holford 2011, the three VRO pages. Read in part: Quigley 2010, Paine 2003. Not read: Paine 2004 (search summary only), Robson and Webb 2011 (not found).
- Req 1 summary and Mermaid chain present. Req 2 verdict table covers every explainer claim. Req 3 numbers table with licences or `unverified`/`unmeasured`. Req 4 trace table.
- Key corrections: shape is a broad warp not an even raise; the 300 m / 180 m figures are not on the VRO pages.
- Check run: rg for unverified|unmeasured on the doc (see report). Not verified by the author.

## Verification

Orchestrator test, 2026-11-19. Read the research doc in full.

1. Pass. Summary of 7 bullets plus a Mermaid cause chain with labelled arrows; simplifications stated.
2. Pass. Holford 2011 and the three VRO pages marked read in full; the verdict table covers every claim in the explainer (confirmed, corrected or `unverified`). Two corrections found (shape; 300 m / 180 m citation).
3. Pass. Numbers table gives amount, timing, shape and fault reactivation, each with source and licence status or `unverified`/`unmeasured`. Grampians-specific uplift and reactivation are `unmeasured`.
4. Pass. Trace table maps each process to E3, candidate E3b, stage 3 or a proposed omission.
