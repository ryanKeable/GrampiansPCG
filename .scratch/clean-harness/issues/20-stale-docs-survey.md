# Stale docs survey

Type: analysis
Status: applied 2026-12-11; reviews 1-3 sent back and fixed (author: "archive and continue" after the third); review 4 sent back and fixed; review 5 no fault found; waits on the author's sign-off and commit; memory and `CLAUDE.md` are ticket 22
judge: author (signs off the outcome; doesn't rule row by row, ledger D4)
Blocked by: nothing
Feeds: the comparison step and the build effort (both read these docs as instructions)

## Question

The author (2026-12-11): "as part of the clean-harness passw I am not sure if we have surveyed other stale design documents in full yet", then, offered steering docs only or all docs: "all docs, write ticket 19" (19 was already the lint base, so this is 20).

Why: the map scoped the harness review to rules, hooks, skills and the process parts of `ARCHITECTURE.md` and `VALIDATION.md` (`map.md:23`), and told every ticket that "the gathered research stands" (`map.md:22`). So no ticket checked whether the design docs are still true. Stale lines were found only in passing: `Plan.md` l.38 (P6), `ARCHITECTURE.md` l.71 and §2.1 (D5, 13's table), 02's differences table on ARCHITECTURE, VALIDATION and `elements.md` (P7, unaudited), and `04-differences.md` (21 rows, never ruled; `C:\clean-review-04\out\`).

Is each doc in the repo still true against what the map has since decided? Where it isn't, what replaces it?

## Scope (counted 2026-12-11, `.md` files)

**Tier 1, steering docs: line by line.** These are the docs that sessions load or follow as instructions:
- `Resources/Docs/` top level: `Plan.md`, `Scope.md`, `geology-spec.md`, `GLOSSARY.md`, `VISUAL-EXPLANATIONS.md`, `VSCODE-SETUP.md` (6);
- `Resources/Schemas/` (4): `landforms/elements.md`, `landforms/relief/c3-features.md`, `landforms/relief/rows.md`, `terrain/README.md`;
- `Tools/relief/ARCHITECTURE.md`, `VALIDATION.md` (2; the design parts too, not only the process parts 05 judged);
- docs the project `CLAUDE.md` points to: `Handoff/m03-fresh-start-brief.md` and `Explainers/m03-terrain-approaches.md`;
- open Kanban cards: 26 `backlog`, 2 `in-progress` and 6 `ready-to-test` (34).

Each stale line gets **keep**, **rewrite** (with the new line written out) or **delete**. Each also gets the newer source that makes it stale, with file and line.

**Tier 2, history docs: one line per doc.** Research (42), Handoff (94, plus 31 other files), Explainers (the other 9), Journal (7), Retro (7), `verified` Kanban cards (25), Visuals' one `.md`. Each doc gets:
- **keep**: still current;
- **supersede**: a one-line banner at the top naming the newer source; the body is left alone;
- **archive**: moved to `Resources/Docs/_archive/`.

About 232 docs in all: roughly 50 in Tier 1 and 180 in Tier 2.

## Yardstick (what is true now; the newest source wins)

1. The author's words since 2026-12-08, and the Decided rows in [assets/recommendations.md](../assets/recommendations.md).
2. The closed tickets' answers:
   - 02's objective ([assets/02-objective.md](../assets/02-objective.md)): Seeds 42/101/202/303; reference C3 + ring + C5;
   - 04's plan ([assets/04-plan.md](../assets/04-plan.md));
   - 13 (who judges);
   - 05 and 06's verdicts;
   - 08's installed harness;
   - 19's lint base.
3. `Retro/m03-lessons.md` (failed ideas are kept as memory; a doc that recommends a failed idea is stale unless it says so).

A doc that disagrees with a newer source is stale. A doc on a matter no newer source touches is kept. Unaudited sources (02's differences table, `04-differences.md`, 12's `ab.md`) are rechecked against their raw material before a row rests on them.

## Done

**Revised 2026-12-11** (author: "do what matches best practices and" the context-engineering post, ticket 21). The post: judgement over rules, no conflicting instructions, and a spec can be a test suite. So the hand table of about 232 rows is replaced by checks that fail when the claim is false. Git history is the record of each change.
- `assets/20-doc-survey.md`: a plain summary of each disposition and what was left open.
- `assets/20-checks.py` passes:
  - **coverage:** every live doc in scope is banner, fixed, keep or history, exactly once;
  - **stale:** no steering doc states a superseded decision unmarked (Seeds 1337, Seed 42 only, unattended, dead `Handoff/m03-` paths, the image hook, GitNexus, the contact-sheet loop). On the pre-fix versions it finds 10 such lines in Scope, Plan, ProjectBrief and VISUAL-EXPLANATIONS, plus 4 in the two open cards later archived. Kanban cards are placed by `status:`: `verified` is history, any other status is an open card and is scanned;
  - **archive:** no deleted file is named outside the archive.
  - **moved paths:** no tracked live text (code and `CLAUDE.md` excepted) names the old `Kanban/` or `Handoff/` path of a file moved to `_archive/`. Untracked files from another session are listed, not failed or edited.
- `assets/20-archive-links.md` lists every archived file with who names it.
- `04-differences.md` and 02's differences table are covered by outcome, not row by row. Their substance (the C3 reading, the Seeds, who judges) is what the stale check and the banners cover.
- Commits by explicit paths. Another session shares this working copy, so a commit names its files rather than taking what's staged.

## Don't touch

- `Resources/Docs/_archive/` (history by definition; 203 files before this ticket's pruning), images in `Visuals/` and `Evidence/`, `Tools/**` and `Source/**` code, and `.uasset`/`.umap` files.
- The bodies of Research, Retro and Journal docs: they record what was known when written. Only a banner is added. Exception (revised 2026-12-11): link paths in them are rewritten to the moved files, so the links keep working; the words stay.
- Code comments in `Tools/**` that name old `Handoff/` paths stay as they are (code is out of scope); the link table resolves them.
- `m03-lessons.md`'s failed ideas: they stay as memory (author, 08's carry-forward).
- The project `CLAUDE.md` and the memory notes: [22](22-project-claude-md-and-memory.md) owns them, after 20's Tier 1. This survey lists in its table every `CLAUDE.md` line that points to a doc it rewrites or archives, so 22's file points to no archived doc.
- No new rules, hooks or skills come out of this ticket. If one seems needed, it goes in the ledger as Proposed.

## Proof

- **`20-checks.py` exits 0** (revised 2026-12-11; it replaces the coverage and quote scripts over a table).
- **Fresh reviewer** (`claim-review`, never the builder): tries to disprove the claim. It looks for steering lines the stale patterns miss and for named files on the delete list. Pass, or send back.
- **The author** reads the summary and the rewrites in `Scope.md`, `Plan.md` and `ProjectBrief.md`, then signs off the outcome (D4: not asked to rule on each row).

## Where it runs

In the repo, not the clean environment. The clean environment is for judging the harness itself (10's note, 2026-12-08). This ticket judges design docs against decisions the map has already made, and it needs the live files.

Builder's choice, for the go-ahead: the context budget won't take 232 docs in one session. Tier 1 runs in one session. Tier 2 is split by folder into read-only passes that each return rows, and one session merges them.

## Open questions for the go-ahead

- Banner wording for **supersede**: one fixed line, e.g. `> Superseded 2026-12-xx by <file>: <one clause>. History, not instructions.`
- Whether gate-data handoffs (`m03-gate-*-data.md`, about 20) go to `_archive/` as a block or row by row.
- Try budget: proposed 2 send-backs from the reviewer. A third stops the ticket and goes to the author.

## Log

- 2026-12-11: **ticket written** (author: "all docs"). The map had named 19 the last effort; the author added this one.
- 2026-12-11: **project `CLAUDE.md` and memory pruning merged in** (author: "yes"). 08's install listed them out of scope, "go on the board as cards", but no card was written. The earlier "Don't touch" line wrongly said both were queued; the rule queue held neither. Now 20's last step, after Tier 1.
- 2026-12-11: **checks run and applied** (author: "run these checks, and anythign else that was missed in other docs. be thorough / then apply the recommendations"). Record: [assets/20-doc-survey.md](../assets/20-doc-survey.md). The checks overturned "delete by default": ProjectBrief, Scope and Plan hold product decisions found nowhere else (kept, stale lines fixed); old-engine docs are linked from code, research and open cards and feed the comparison step (banner, kept in place). 93 M03 handoffs and `GeminiReview/` moved to `_archive/` with `git mv`; links rewritten in 21 docs (code comments left). Doc lint on the 37 edited docs: 0 errors. Project `CLAUDE.md` queued as rule #4 (08's file, its nonexistent `ticket.py` commands dropped, plus a Terrain section). Not done: memory pruning, 11 stale open cards (no closed status exists), `Visuals/` trim, the fresh review. Not committed.
- 2026-12-11: **archive pruned** (author: "delete whatever nothing links to and keep only the handoffs that links or records point at. Before deleting, a script would list every link target"). Script and full table: `assets/20-archive-links.py`, [assets/20-archive-links.md](../assets/20-archive-links.md). The rule: a file is kept if any text file outside `_archive/` names it, by name, by ID or by a folder with a README. Links between archived files don't count. 203 files: 142 kept (handoffs 111 of 117, `m03-before-fresh-start` 28 of 83 plus its README, `GeminiReview` 3 of 3), 61 deleted with `git rm`. Restore list: `Resources/Docs/_archive/DELETED.md`. Two match bugs were found and fixed before deleting: the bare word "handoff" and the `Explainers/` folder counted as links, and short names matched inside longer ones. Live-doc lint: 1 broken link, from before this work (`calibration-windows` card → `calibration-method`, archived 11-23). Not committed.
- 2026-12-11: **split out again as ticket 22** (author: "yes"): install work, not survey; 20 is already over one session's budget. 22 is blocked by 20.
- 2026-12-11: **fresh review (claim-review, sonnet): send-back.** (1) Deleted archive files still named outside the archive: the script missed a name ending a sentence, brace lists, names shortened with `…`, and card suffixes. Confirmed and fixed: all 61 restored, script fixed, re-judged: 154 kept, 49 deleted (12 come back); a loose text search of the 49 finds no missed mention. While restoring, a bare folder path in the restore list moved the other session's untracked `Handoff/` process reviews into the archive; they were moved back unchanged within minutes and the duplicate copies removed. (2) No per-doc survey table, (3) proof scripts and one commit per tier skipped, (4) link rewrites inside Retro/Journal/Research bodies against Don't touch, (5) code comments still name old `Handoff/` paths: these wait on the author. Not committed.
- 2026-12-11: **review 2 (sonnet): send-back**, fixed. (1) Check 3 only re-read the link script's verdicts, so a miss there was a miss here too. It now searches the text of every non-archive file (and memory) itself, in the forms the reviewer named: whole name, ID at a sentence's end, card suffix, brace lists, `…`. (2) The `CLAUDE.md` pointers are now listed for ticket 22 in `20-doc-survey.md`. (3) Header and archive count corrected. (4) The history markers were too loose (`was `, `failed`); they are explicit words now. Proof: a planted probe file fails all three checks (coverage, a stale "Seed 42 only" line, three deleted names in three forms), and they pass again once it is removed. The pre-fix docs show 10 unmarked stale lines under the tighter markers.
- 2026-12-11: **review 3 (sonnet): send-back; stopped for the author** (third send-back, the ticket's proposed try budget). (1) Check 2 treats all Kanban as history, so it never scans open cards; confirmed: the in-progress M03 epic (l.42, l.280) and the ready-to-test generator card (l.995, l.1253) still say "Seed 42 only" / "unattended … top-20 contact sheet". These two cards join the stale-card question. (2) Done says 8 pre-fix stale lines, the review-2 log says 10 (10 is right under the tighter markers). (3) The `CLAUDE.md` pointer list misses l.19 (`VISUAL-EXPLANATIONS.md`, edited here). Not fixed yet; round 2 not committed.
- 2026-12-11: **author: "archive and continue"** (after review 3). The 13 stale open cards moved to `_archive/kanban/` with `git mv` and a one-line "Archived" banner each, status left as it was: the M03 epic, the grampians-generator card and 8 of its sub-cards (f6-f9, pit-sweep, quilt-roughness, cleanup, milestone-review), and calibration-windows, dem-stats, phase1-measures. One link fixed (M04's "Blocked by"). Review 3's points fixed: check 2 now scans every card not `verified` (a planted "Seed 42 only" card fails it); one count (10 + 4); the `CLAUDE.md` table adds lines 3, 19 and 46. Left on the board: generator sub-cards `export-contract` and `visual-audit` (ready-to-test) whose parent is now archived; they have no stale lines.
- 2026-12-11: **review 4 (sonnet): send-back**, fixed. (1) `Tools/relief/ARCHITECTURE.md` l.89 and l.147 named the archived phase1-measures and generator cards: repointed to `_archive/kanban/`. Check 4 added (moved paths); a planted old card path fails it. (2) `export-contract` and `visual-audit` keep `epic:` (no tooling reads it), and each now says its parent card is archived and where. (3) Links inside archived cards now miss from their new folder; they are history, and "live doc links resolve" means docs outside `_archive/`. Check 4 also lists 2 old `Handoff/m03-independent-review/` paths in another session's untracked skill-adoption files, left alone. Review 4's note that ARCHITECTURE l.73 says "Seed 42 is the focus": that file has the old-engine banner, so the stale scan skips it by design.
- 2026-12-11: **review 5 (sonnet): no fault found.** Its proof step run by the builder: checks exit 0; a planted `Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md` line fails check 4 (exit 1); exit 0 after removal. Its "might rule the other way": check 4 skips `.scratch/` and bare ids without `.md`; the two child cards keep `epic:` naming an archived parent.
