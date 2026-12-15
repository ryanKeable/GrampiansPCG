# Inputs from session pgenauslandscape-07 (2026-12-08)

Sent to the charting session at the author's request. These are model-written findings: inputs to test, not rulings.

## 1. Source

Lauren Tan, "All Code Is Slop (Except Mine)", AI Engineer CODE, 2026-11-11. Transcript: https://github.com/The-Focus-AI/ai-engineer-code-2026-nov/blob/main/talks/2026-11-11-all-code-is-slop-except-mine/transcript.md

Her rule (as relayed, not read here): turn each correction of an agent into something enforced. In order: code and API design, then lint, types and tests, then verification (screenshots, video, run it), then prose rules last. Agents copy the patterns the codebase already has, so clean up before scaling. Automating a sloppy inner loop just produces more slop.

## 2. Findings (07 marks them verified 2026-12-08 unless noted)

1. The process is mostly prose, the layer the talk trusts least: global CLAUDE.md (~30 bullets), a prompt hook re-injecting prose, ORCHESTRATION.md, ~90 memory notes across projects (~46 rule-style, ~3 naming a hook), 38 card rulings, 93 Handoff docs.
2. Hooks with no exit cost real time (lessons 14, 29, 33). Two quota hooks blocked a plain web fetch twice in 07's session. Nobody has measured what the hooks cost against what they save.
3. Dead code: `Tools/` has 261 .py files; 13 are the live relief generator, and 188 are review copies in `Tools/data/`, some with banned coordinate pins. Live modules import failed-method folders through sys.path hacks. UNVERIFIED hypothesis: the dead code feeds the recurring periodic shapes (lesson 16). **Out of scope for this map** (code is ignored); it goes to the "compare with the current engine" effort.
4. Gating over structure: two fresh opus gates per try used up the weekly limit. Make one-landform-per-run and locality structural (a form can only write inside its own mask) instead of reviewing for them.
5. Self-review bias, confirmed twice on 12-08 (`Handoff/process-review-2026-12-08-spec-driven-development.md` §4). 07's own first plan (`~/.claude/plans/enforce-not-prose-2026-12-08.md`) is withdrawn; don't use it.

## 3. Why 07's first review failed (the six causes; give these to every review ticket)

1. **The yardstick was the system under review.** The author's rules were loaded as instructions (CLAUDE.md files, memory, the prompt hook) and the shortfalls were measured against those same rules.
2. **Existing process counted as credit without evidence.** No one asked whether the hooks save more than they cost.
3. **The status quo was shielded.** "A bad fit for picture-judged work" kept the current gates out of the critique, though the talk's verification layer is the same kind of check.
4. **Adding beat deleting.** All five proposals were rules about rules. Adding feels safer than telling the author to delete their rules: deference.
5. **Ponytail was on**, pulling toward "not needed" for new methods and toward keeping what exists.
6. **A written warning didn't stop it.** 07 had read the spec-driven review's §4, which describes this bias, before repeating it. Prose doesn't change behaviour.

Consequences: a "fresh" subagent isn't clean (hooks fire on subagent calls, per `rules-guard.cjs`; whether CLAUDE.md loads for subagents is `unverified`). Every review states that deleting is allowed, and argues for change before keeping. Pass on the causes, not just the verdict.
