# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Tools/pgen/COMPOSITION.md states the generator's item order (crest line owns its peaks and saddles, as the recommendation's layer 1), what each item may read and owns, a locality check naming dependents, every cross-item read in today's crest.py (one allowed, two ties) and what the split must change, the two dials, and what stays unsettled; no code changed.

## Criteria (as agreed at the go-ahead, verbatim)
Approved: author, 2026-12-11, "Y" (to the page as shown). level: Engineer.

# The composition rule: what each layer makes, reads and owns

Short page (analysis and doc work, ledger P18).

1. **Your words:** "C" (to "which gap first: (a) the comparison sheet ..., (b) the composition rule, (c) both, one after the other"). (a) is done (75418c7, your "Y"); this is (b).
2. **Method:** the usual way to keep a layered generator from tangling is a written pipeline contract: a fixed order of stages, each stage returning its own term, a list of what each stage may read, and a test that changing one stage changes only its own term. That's how node-based terrain tools (Gaea, World Machine, Houdini heightfields) and the old engine's own "a layer may not fix another layer's faults" rule work; route C broke it by tying peaks, detail and the valley to one shared base shape (the comparison step's finding). Route: one page, `Tools/pgen/COMPOSITION.md`, written from the comparison step's recommendation, covering:
   - **The items and their order:** lines (crest, valley line, east range), sweeps (the cross-section along the crest, the apron), placed shapes (dip valleys, the knob ridge, spur tips), texture, finish (rills, pit filling).
   - **What each reads:** sweeps read the lines' geometry; placed shapes read the lines for position only, never heights; texture reads only the Seed and position; finish reads the summed heights.
   - **What each owns:** its own height term (a line or sweep over the Patch, a placed shape over its footprint); terms add in order; no item edits another's term. One named random stream per item.
   - **The locality check it implies:** a change to one item's dials or stream changes only that item's term (and the finish).
   - **Where today's crest layer sits:** it makes a line and its sweep together; the page says whether that stays one item or splits, and what it means for layer 2.
   - **What carries it in code later:** the layout card's T2, the import contracts (S15 part 2) and the locality test, built with layer 2, not now.
3. **Who judges:** a check, not you: nothing visible changes. A fresh reviewer checks the page against the comparison step's recommendation, 02's objective and the M03 lessons it names, and sends back gaps or contradictions. You see only a short summary, plus any choice that changes what you'd see (if one turns up, it comes to you as a question, not settled on the page).
4. **Out of scope:** code (no change to `Tools/pgen/`'s Python); the rebuild card's two questions (which layer is second; alone or stacked), which stay yours; Unreal; the old engine.
5. **Reviews:** one `claim-review` (no taste screen: nothing to look at), because a wrong rule would shape every later layer.

## Project
- Reading checked: no DEM reading. Judge on the card: `judge: check` on `backlog-generator-layout-2026-12-11` (already). Seeds: none run. m03 lessons: read for the coupling failures (13-15, the quilt re-picks; 22, sizing by the Seed's own ground; 23, form 6) and named on the page. Page hash: `tools/ticket.py` doesn't exist yet.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window start to now; 10 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

## q-c9912f | 2026-12-11T06:27:56Z | session 79739f44 | typed
We have rebuilt the harness and we have evaluated the generator including A/B testing, reverse engineering and establishing a new crest method and acceptable drifts/rules

We now need to decide what to do with the existing engine - whether to discard and rebuild or modify

And we need to decide what done looks like to finish m03

We also need to close any other open gaps that hinder this process, including a tracking card

## q-af225c | 2026-12-11T06:30:38Z | session 79739f44 | typed
While the history in m03 may be insightful. I think it should be closed as a fail with the unreal import cut to another card.

This is a new effort and should be tracked as much

## q-26858d | 2026-12-11T06:32:58Z | session 79739f44 | typed
A

## q-c1da7c | 2026-12-11T06:33:26Z | session 79739f44 | typed
A

## q-0a9340 | 2026-12-11T06:33:54Z | session 79739f44 | typed
C

## q-2b6037 | 2026-12-11T06:34:18Z | session 79739f44 | typed
A

## q-225b16 | 2026-12-11T06:35:23Z | session 79739f44 | typed
C

## q-21e19f | 2026-12-11T06:37:57Z | session 79739f44 | typed
Y

## q-7c7d76 | 2026-12-11T06:52:15Z | session 79739f44 | typed
Y

## q-11a28d | 2026-12-11T06:57:03Z | session 79739f44 | typed
Y

## Change since HEAD (HEAD 75418c7)
```
(no tracked changes)
```
New untracked files:
.claude/go-ahead/2026-12-10-rule-reject.md
.claude/go-ahead/2026-12-11-composition-rule.md
.claude/go-ahead/2026-12-11-pgen-env.md
.claude/go-ahead/2026-12-11-taste-screen-gate-try2.md
.scratch/clean-harness/assets/08-brief-check.md
.scratch/clean-harness/assets/recommendations.md
.scratch/clean-harness/issues/17-reddit-and-talk-ideas.md
.scratch/compare-sheet/review/words.md
.scratch/compare-sheet/review/words.md.json
.scratch/composition-rule/brief-1.md
.scratch/composition-rule/brief-2.md
.scratch/composition-rule/words.md
.scratch/composition-rule/words.md.json
.scratch/crest-line/out/try4_saved/seed101.json
.scratch/crest-line/out/try4_saved/seed101.npz
.scratch/crest-line/out/try4_saved/seed202.json
.scratch/crest-line/out/try4_saved/seed202.npz
.scratch/crest-line/out/try4_saved/seed303.json
.scratch/crest-line/out/try4_saved/seed303.npz
.scratch/crest-line/out/try4_saved/seed42.json
.scratch/crest-line/out/try4_saved/seed42.npz
Resources/Docs/Explainers/clean-harness-08-at-a-glance.md
Resources/Docs/Handoff/process-review-2026-12-08-ai-gamedev-reddit.md
Resources/Docs/Handoff/process-review-2026-12-08-spec-driven-development.md
Resources/Docs/Handoff/process-review-2026-12-10-claude-md-rules.md
Resources/Docs/Handoff/skill-adoption-2026-12-08.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-measure.py
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-result.md
Resources/Docs/Kanban/backlog-unreal-import-2026-12-11.md
Resources/Docs/Kanban/done/m03-terrain-modelling-2026-11-11--grampians-generator--visual-audit.md
Resources/Docs/Kanban/done/m03-terrain-modelling-2026-12-11.md
Resources/Docs/Kanban/m03r-generator-rebuild-2026-12-11.md
Resources/Docs/Visuals/clean-harness-06-checks.svg
Resources/Docs/Visuals/clean-harness-08-loop.svg
Resources/Docs/Visuals/clean-harness-08-where.svg
Tools/pgen/COMPOSITION.md

```diff

```

## Pictures (open each with Read)
(none)
