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
