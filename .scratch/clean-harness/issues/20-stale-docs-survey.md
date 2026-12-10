# Stale docs survey

Type: analysis
Status: applied 2026-12-11 on the author's call ("apply the recommendations"); no fresh review yet; memory pruning and stale cards open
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

- One table, `assets/20-doc-survey.md`:
  - every in-scope doc has a row;
  - Tier 1 adds one sub-row per stale line;
  - each row has its verdict and cited source.
- A plain summary of about 10 lines on top: how many docs keep, rewrite, supersede or archive, and the five changes that matter most for the comparison step.
- `04-differences.md` and 02's differences table are settled inside it: each of their rows is folded into a Tier 1 verdict or marked as not needed.
- After the author signs off, the edits are applied in one commit per tier:
  - the rewrites and deletions;
  - the banners;
  - the moves to `_archive/`, with `git mv` so history follows.

## Don't touch

- `Resources/Docs/_archive/` (83 docs, history by definition), images in `Visuals/` and `Evidence/`, `Tools/**` and `Source/**` code, and `.uasset`/`.umap` files.
- The bodies of Research, Retro and Journal docs: they record what was known when written. Only a banner is added.
- `m03-lessons.md`'s failed ideas: they stay as memory (author, 08's carry-forward).
- The project `CLAUDE.md` and the memory notes: [22](22-project-claude-md-and-memory.md) owns them, after 20's Tier 1. This survey lists in its table every `CLAUDE.md` line that points to a doc it rewrites or archives, so 22's file points to no archived doc.
- No new rules, hooks or skills come out of this ticket. If one seems needed, it goes in the ledger as Proposed.

## Proof

- **Coverage by script:** the docs found on disk are listed against the table's rows, with no doc missing and none extra. The counts above are rechecked at the start.
- **Quotes by script:** each cited source line exists at the file and line given.
- **Fresh reviewer** (`claim-review`, never the builder): tries to disprove every Tier 1 stale call and a sample of 20 Tier 2 rows. It also checks the ones marked keep for missed staleness. Pass, or send back.
- **The author** reads the 10-line summary and the Tier 1 rewrites, then signs off the outcome (D4: not asked to rule on each row).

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
