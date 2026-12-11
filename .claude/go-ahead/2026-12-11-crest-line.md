Approved: author, 2026-12-11, "Crest" (q-7001c9; then "Crest go", q-8b09ed) (read as `crest go`, to the option "start it as its own session once the taste fix is done"), on card `Resources/Docs/Kanban/backlog-crest-line-layer-2026-12-11.md`, whose five parts "stand as proposed". This page writes the card's method out; it changes no method, try count or scope. level: Director.

# Crest line: the first layer, tested on its own

1. **Your words:** "Crest" (2026-12-11), to the set `crest yes, engine layers (decided after the crest test)` (q-a9e672: "As is").
2. **Method.** The usual route (`Resources/Docs/Explainers/m03-terrain-approaches.md`, families 1 and 4): a feature curve with a profile swept along it, plus placed shapes. This is that route, narrowed to one line:
   - a Seeded crest polyline running N to NNE, with gentle bends;
   - peaks and saddles placed along it with a minimum gap, spacings drawn from the real 16 km strip's measured spacings;
   - each peak sized by its drop to the neighbouring saddle (prominence above the col, lesson 22), on a trend that rises to a summit in the north third;
   - a cuesta cross-section (dip slope west, cliff and apron east) swept along the line. The peak-and-saddle part fades down the dip slope within a few hundred metres, so a peak doesn't become an E-W band.
   - Work folder `.scratch/crest-line/`. Python, numpy only; nothing downloaded.
3. **Hypothesis:** a fresh set-up makes the crest break into several peaks and saddles, summit near the north, on most Seeds. Wrong if, on 2 or more of the 4 Seeds, the crest reads as a ramp, stripes, a mesa, a ring wall or one dome, or the summit is dropped on.
4. **Tries:** at most 3; stop after 2 with no visible change. Each try is judged on the 20 m picture first; the measures (crest height along the line, peak spacing) only diagnose.
5. **Who judges:** the author (`judge: author`). A fresh `claim-review` screens a claimed pass first.
   `Try this:` open `.scratch/crest-line/sheet.md`; look at the four Seeds beside C3 and C5 and ask: does each crest break into several peaks and saddles, with the highest near the north?
6. **level: Director.** Runs to one sheet; questions go on the sheet.
7. **Out of scope:** `Tools/relief/` (read only); the rest of the Patch (only the crest line and its swept cross-section are built); other cards; Unreal; CLAUDE.md, memory, the ledger; no push.
8. **Looks open?** No: the look target is C3's crest, judged by the author.
9. **Reviews:** one `claim-review` at the claimed pass (reviewer on a different model), with `--taste Resources/Docs/taste.md` if the wildcard card has landed; otherwise the sheet says it ran without the taste screen. A send-back: fix once, review again; a second send-back stops the card.
10. **Code:** one builder (this session) owns `.scratch/crest-line/`. Ponytail: on. The session commits by path; no subagent builders.

## Project
- **Reading checked:** the crest reading (saddles about 477, 500-535 and 573 m; summit 913 m at (1330, 3440)) was checked on the DEM by 02 (`out/02-dem-check/`) and again by 04's step 4c (saddles 462, 525/487 and 567 m, within about 15 m).
- **Criteria linked:** "reads as C3's kind" has no check (the author's eye). The measures are diagnostics only.
- **Seeds:** 42, 101, 202, 303.
- **m03 lessons that match:** failure 23 (per-row crest shift, crest as the face's lip, radial dome, ringed mesa): here there is no shared macro for a shift to move, the line is its own item, and peaks are swept profiles, not a dome or plateau. Failure 16 (row-wise shapes, E-W bars): the peak part fades down the dip slope. Failure 22: heights by prominence. Worked 5 and 6: one item, soft single placed shapes. Failures 13-15 (quilt re-picks): no quilt here.
- **Page hash:** `tools/ticket.py` doesn't exist yet, so the page sits in `.claude/go-ahead/`.
