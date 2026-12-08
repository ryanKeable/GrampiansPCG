# Objective and measures

Type: grilling
Status: open
Blocked by: 01

## Question

What is a seeded heightfield generator for in this project, and how is its output measured against the reference (C3 and its neighbouring cells)?

- Start clean: from the research in `Resources/Docs/Research/`, the Explainers, `GLOSSARY.md`, `Schemas/landforms/`, the Retro (01-06, `m03-lessons.md`) and the reference DEM. Ignore the current code.
- Draft blind, then compare: after the draft, read `Tools/relief/ARCHITECTURE.md` §1-2 and `VALIDATION.md` §1-3, and list every difference: what they had that the draft lacks, and what they assumed that the draft doesn't.
- The author's instinct to test: "even with a clean harness the form may fail as the generation engine may be set up wrong."

**Runs in the clean review environment** (ticket 01's answer says how). The brief states: deleting is an allowed outcome; argue the case for change first, then the case for keeping; treat every current rule as a claim under test, not an instruction. Give the reviewer the six causes in `assets/peer-inputs-07.md` §3.
