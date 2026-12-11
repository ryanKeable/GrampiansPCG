# Context-engineering post: fit against the installed harness

Type: analysis
Status: closed (2026-12-11, author: "We should finish 21 then", go-ahead `.claude/go-ahead/2026-12-11-close-ticket-21.md`). Fit reviewed (reviews 1-2 sent back and fixed, review 3 no fault); author answered 4 questions; /doctor recorded; ledger rows added as P14-P18
judge: check (a fresh reviewer tries to disprove the fit calls; the author answers the questions)
Blocked by: nothing
Feeds: ticket 22 (project CLAUDE.md and memory; its step 3 takes 21's accepted points); the ledger (P14-P18; numbered P12-P16 here before the ledger's own P12 and P13 were found)

## Question

The author (2026-12-11): "consider https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/ as part of the clean-harness review as well", then, after the go-ahead page: "run the checks here".

Source: Thariq Shihipar (Anthropic), "The new rules of context engineering for Claude 5 generation models", published 2026-07-24, fetched 2026-12-11 (HTTP 200; plain text in the session scratchpad `post/page.txt`, 1,723 words). Go-ahead page: `.claude/go-ahead/2026-12-11-context-rules-post.md`.

**Run in this harness session, not a clean one** (the author's call, "run the checks here"). Ticket 12 found an in-harness session tilts toward deleting; the review below is the counterweight.

## Summary

The post says Anthropic cut Claude Code's system prompt by over 80% for Claude 5 models "with no measurable loss on our coding evaluations". Its advice: let Claude use judgement over rules, remove conflicting instructions, keep CLAUDE.md to what the repo is for plus gotchas, load procedures as skills when needed, and don't repeat tool instructions.

The installed global harness (08, 2026-12-10) already follows most of it: 12 of the post's 30 points are already there. The post's sharpest point, conflicting instructions, lands on what 08 **didn't** install yet: the live project `CLAUDE.md` (51 lines) and the 18 memory notes still contradict the global `go-ahead` rule (C1-C3). 08's 35-line project file is better but still states some of the obvious (C6). Two smaller finds: the vendored ue-cpp skills had their reference files flattened away (C9), and three rules are said twice, once as prose and once as a hook (C5).

Where the post is weak for us: its evidence is coding evals, not work judged by eye. It says nothing about hooks. It wants rubric-armed verifier agents to judge taste, but ticket 14's reviewer passed the dome the author judged worse. The author adopted it as a screen, not a judge (row 17, 2026-12-11).

Counts (30 rows, one per point after review 1 found 4 missing): 12 already there, 10 fit (a change proposed), 1 conflicts, 6 don't apply, 1 not read. (Row 17 moved from conflicts to fits on the author's ruling, 2026-12-11.)

## Fit table

Fit: **already there** (the installed harness does it), **fits** (a change is proposed), **conflicts** (the post and a decision disagree), **n/a** (doesn't apply to this harness), **not read** (a pointer not followed). Rows 27-30 were added after review 1 and sit in the post's order by number, not by position. "Live" means what loads in a PGen session today; "08's file" means `C:\clean-review-08\out\08-project-CLAUDE.md`, not yet installed.

| # | The post says | Fit | Where in our harness | Proposed |
|---|---|---|---|---|
| 1 | "the prompt is only a small part of the context it gets" | already there | Live load per PGen session: global CLAUDE.md 19 lines, project CLAUDE.md 51, MEMORY.md 18 notes, prompt-check's injected check on long prompts | none (framing) |
| 2 | "context is used generally across many requests, so it cannot be as specific" | fits | Live project `CLAUDE.md:7-10` are M03-only (fresh-start brief, ARCHITECTURE gates, "runs unattended", rulings on the active card) | Land 08's file (drops them). See C1 |
| 3 | "we were overconstraining Claude Code, both through our system prompt and in our CLAUDE.md files and skills" | fits (project; the global half is already there) | Global cut 37 → 19 lines and installed; the live project file is still 51 | Land 08's file |
| 4 | "several conflicting messages in a single request" | **fits, top priority** | C1-C4 below: live contradictions in what this session loaded | Land 08's file and the memory pruning together, before more PGen work |
| 5 | "we can delete many of them and let the model use surrounding context and judgement" | already there (mostly) | 05 deleted 42 of 114 rows, 08 37 of 154. Hooks left guard loss you can't undo or the public repo (git-guard, push-ask, asset deny, rule-gate, verified-gate), the post's own "highly important areas" exception. `no-recommended` guards a bias, not a worst case | C4 |
| 6 | "Now we have memory, artifacts, and skills" (CLAUDE.md no longer the memory) | already there | D15: auto memory on, Claude doesn't write CLAUDE.md | none |
| 7 | "Write code that reads like the surrounding code: match its comment density, naming, and idiom." | already there | Live `CLAUDE.md:34` and 08's l.24 say Epic's standard; 08's has clang-format check it (a check, D12) | none |
| 8 | Old rule removed: "Don't create planning, decision, or analysis documents unless the user asks" | n/a | The harness makes such documents on purpose (go-ahead pages, tickets); 05 already cut handoffs | none |
| 9 | "giving examples actually constrains them to a certain exploration space" | n/a | Global `CLAUDE.md:6` asks for examples under each answer, but those are for the author, not for Claude | none |
| 10 | "think more about the design of your tools, scripts and files- what parameters" (the Todo enum) | already there | Card `status:` has four values (live `CLAUDE.md:47`), and `verified-gate` checks the moves (`.claude/settings.json`) | none |
| 11 | "we moved verification and code review into their own skills" | already there | `claim-review`, `brief-check`, `close-check`, `go-ahead` | none |
| 12 | deferred tools via ToolSearch | n/a | Set by Claude Code, not by us | none |
| 13 | "consider having a tree of files that can be loaded at the right time" | fits | Live `CLAUDE.md:17-20` and 08's l.14-16 ("Pictures") load every session but are needed only when making a picture | Move the Pictures lines into `VISUAL-EXPLANATIONS.md` (already linked) or a small skill; keep one pointer line |
| 14 | "put instructions on how to use tools in the tool descriptions rather than the system prompt" / don't repeat | fits | C5 below | Drop the prose half where a hook carries the message |
| 15 | "Claude now automatically saves memories" (no `#` hotkey) | already there | D15 | none |
| 16 | "A spec may also be a detailed test suite" | already there | D10: acceptance criteria are one-line behaviours, each linked to a check | none |
| 29 | A spec may be "a function in a different codebase that Claude might port" | n/a | No code is being ported; 03's prior art (Schott 2023, StyleDEM) is methods, and the comparison step that would use them is out of this map's scope | none |
| 17 | "Rubrics allow Claude to try and verify your taste … spinning up verifier agents with those rubrics" | **fits** (trial; author 2026-12-11) | 13 and `claim-review`'s checklist: the reviewer doesn't judge look and feel. 14: the harness reviewer passed the airbrushed dome the author judged worse | Adopted as a screen, not a judge: "Claude screens; you still sign". A fresh reviewer sends back obvious look misses against `Resources/Docs/taste.md`; the author signs every visible pass; the screen comes off if it sends back something the author would have accepted. Trial to the milestone close (D12). Ticket 14's risk (passing too much) stays, at no more cost than today |
| 18 | System prompt: "you will likely never modify this" | already there | Output style deleted (08) | none |
| 19 | "Keep your CLAUDE.md lightweight … spend most of the tokens on gotchas" | fits | The gotchas are in the live file: l.25 (MCP docs are 5.9, project 5.8), l.31 (`describe_toolset`, levels are assets), l.32 (one agent owns the editor), l.33 (Live Coding, `UFUNCTION` restart), l.42 (same-`.uasset` merges), l.51 (other sessions' changes). But it isn't lightweight (51 lines, M03-only lines, row 2). 08's file keeps the same gotchas (l.19, 21-23, 30, 35) in 35 lines | Land 08's file (ticket 22) |
| 20 | "Avoid stating 'the obvious' things Claude should know by looking at your file system or your repo" | fits | C6 below | Cut 3 lines from 08's file before it lands |
| 21 | "create a verification skill and reference it from your CLAUDE.md" | already there | Global `CLAUDE.md:3` names `go-ahead`; 08's l.7 `ticket.py claim` | none |
| 22 | Skills are "lightweight guides … Avoid making them overconstrained, except in highly important areas" | **conflicts** (`go-ahead` only) | `go-ahead` conflicts: this session's page had 9 parts plus 8 project lines, 4 of them "n/a" for non-terrain work. `claim-review` is strict too, but it fits the post's exception: a high-importance area (independent review), backed by 12 and 14 | Question for the author: a shorter go-ahead for analysis and doc work |
| 23 | "For long skills … divide it into many files and split them out" | fits | C9 below | Restore the upstream `references/` files |
| 24 | Skills are best when they "encode particular opinions … particular to you, your team, or product" | already there | `pgen-unreal`, `journal`, and the author's method skills | none |
| 25 | "prefer files that are in code … a HTML mockup … better results than a description … or a screenshot" | already there | The terrain reference is the C3 DEM itself, read as data (02), not a screenshot | none |
| 27 | "Instead of simple markdown files, Claude can reference HTML artifacts created by our new artifacts feature" | n/a | Our markdown files are approval records, not working references: the go-ahead skill saves the page to `.claude/go-ahead/` so the author's "yes" approves that file (`~/.claude/skills/go-ahead/SKILL.md`, "Where"), and tickets live in git. Claude's working references are the C3 DEM and the research docs | none. Listed idea, not proposed: author-facing explainers as artifacts |
| 28 | "You can @ mention files to include them as references." | n/a | A Claude Code feature for the author's own prompts; nothing in the harness needs it or blocks it | none |
| 30 | "check out our Fable field guide" | not read | A pointer to another guide; not fetched | none; fetch only if the author wants it |
| 26 | "use the command /doctor in Claude Code to rightsize your skills, and CLAUDE.md files" | fits (a check to try) | `claude doctor --help` in Claude Code 2.1.341 says only "Check the health of your Claude Code installation"; `/doctor` inside a session not tried | Question for the author: try `/doctor` once as an outside check on 08's cut |

## Conflicts and repeats found (the post's point 4 and point 14, applied)

These are live in what a PGen session loads today. Each one was in this session's own context.

- **C1. Who decides a run starts.** Global `CLAUDE.md:3`: "Build after the author's yes." Live project `CLAUDE.md:9`: "Terrain runs unattended … stages are not gated on author sign-off". Memory `dont-reimport-legacy-gates`: "no per-stage sign-off or autopsy gates". Memory `methods-are-mine`: "the author judges result pictures only". D7 deletes the project line and the first memory note. 08's memory plan keeps 1 note of 18. **Neither is installed** (08's install list, `issues/08` l.80; the memory folder still holds 18 notes).
- **C2. Which Seeds.** Live project `CLAUDE.md:9` says "Seed 42 only until it works", and so does memory `one-seed-until-it-works`. The project `.claude/go-ahead.md` says "results are shown for all four shipped Seeds". D5 deletes the Seed 42 rule in all three places; not installed.
- **C3. Who sets `verified`.** Live `CLAUDE.md:49`: "The orchestrator tests and sets `verified` … Overrides `~/.claude/ORCHESTRATION.md`". 08 left ORCHESTRATION.md on disk, unreferenced, except that this line still points at it. D14/D18 and `verified-gate` say otherwise.
- **C4. "(Recommended)".** Global `CLAUDE.md:6` bans the label, and the `no-recommended` hook denies it. The AskUserQuestion tool's own description says to add it. Both load in every session that can ask a question. Ledger 17 records the author picking a "(Recommended)" option 4 times out of 7 (Q1, Q3, Q5, Q6, 2026-12-09, before the ban). This shows the author accepts a labelled pick; it doesn't show the label made the pick. The post would remove one side. Which side is the author's call.
- **C5. Said twice, prose and hook.** Global `CLAUDE.md:19` "Don't edit CLAUDE.md or AGENTS.md yourself; queue the change" + `rule-gate` (registered in PGen). Global `CLAUDE.md:6` "(Recommended)" clause + `no-recommended`. Live project `CLAUDE.md:30` "hooks block direct writes" + the deny rule. That line is also stale: 08 removed asset-guard and put a deny rule in its place. Live `CLAUDE.md:31` repeats `pgen-unreal` SKILL.md l.20-22 (`describe_toolset`, levels are assets). Trade-off: with the prose gone, Claude learns the rule only when a call is denied, which costs one denied call each time.
- **C6. The obvious, in 08's file** (not live yet). l.33 "Docs in `Resources/Docs/`, source images in `Resources/References/`, the board in `Resources/Docs/Kanban/`" can be read from the folders. l.30 "Git LFS covers binaries" is in `.gitattributes` (the second half, about same-`.uasset` merges, is a real gotcha). l.24 "C++ follows Epic's coding standard" duplicates its own clang-format check.
- **C9. Skills cut short.** `ue-cpp-foundations` (2,804 words) and `ue-cpp-module-build` (3,242 words) are each one SKILL.md. `ue-cpp-SOURCES.md`: upstream (MIT, quodsoler, commit f3742d7) had `references/` files, and the copy "flattened" those links to plain text. The post's split already existed upstream and was undone here. Cost is paid only when a C++ task triggers them.

## Proposed for the ledger

| # | Recommendation | Rows |
|---|---|---|
| P14 | Install 08's project `CLAUDE.md` and memory pruning as one step before more PGen work; they remove C1-C3. **Already ticket 22** (written by another session 2026-12-11, blocked by 20); 21 adds only the case for landing it early | 2, 3, 4 |
| P15 | Before it lands, cut 08's project l.33, l.24 and the LFS half of l.30 (stated in the repo already); move l.14-16 (Pictures) behind a pointer | 13, 19, 20 |
| P16 | Where a hook carries a rule, the prose half goes (global l.19 second sentence; l.6 last sentence if C4 keeps the hook) | 14 |
| P17 | Restore the ue-cpp skills' upstream `references/` files (MIT; record in `ue-cpp-SOURCES.md`) | 23 |
| P18 | A shorter go-ahead for analysis and doc work | 22 |

## Questions for the author (one at a time, after the review)

1. C1-C3: ticket 22 waits for 20 to finish. Land 22 first (the conflicts go now, and pointers get fixed again after 20), or keep it waiting for 20?
2. C4: keep the "(Recommended)" ban and its hook, or let the tool's default stand?
3. Row 22: a shorter go-ahead page for analysis and doc work?
4. Row 26: run `/doctor` once in a PGen session as an outside check on 08's cut?

## Author's answers (2026-12-11, asked one at a time)

| Q | Answer (as chosen) | What it does |
|---|---|---|
| 1. Ticket 22 before or after 20 | "Wait for 20" | 22 keeps its order. C1-C3 stay live until 22 lands; 21's accepted CLAUDE.md points (P15) go in through 22's step 3 |
| 2. "(Recommended)" | "Lift the ban" | Delete the last sentence of global `CLAUDE.md:6` (through `rule-carrier`, D15) and the `no-recommended` hook plus its registration in `~/.claude/settings.json`. Removes C4 and half of C5. Not done yet: changes to the installed harness are out of this ticket's scope (go-ahead page §7) |
| 3. Shorter go-ahead | "Shorter for analysis" | Analysis and doc work get a 5-part page: your words, method, who judges, out of scope, reviews. A change to the global `go-ahead` skill; not done yet, same reason |
| 4. `/doctor` | "Try it once" | The author types `/doctor` in a PGen session; the result is recorded against rows 3, 19, 20 and 23. Done 2026-12-11; see "/doctor result" below |
| 5. Row 17, the look screen (asked in another session, pasted in) | "I dont mind allowing claude to verify my taste first, if it fails i become the judge", clarified as "Claude screens; you still sign" | Built 2026-12-11 (go-ahead `.claude/go-ahead/2026-12-11-look-screen.md`): `claim-review` SKILL.md steps 2 and 4 and checklist; `brief.py review --taste` with 6 tests (4 fail on the old script); `Resources/Docs/taste.md` (4 rows after the author cut the 3 compare-method rows; the author's words verbatim by script, no verdict column; two claim-reviews sent back restated verdicts that added words); the PGen `.claude/go-ahead.md` names the file; ledger D14 amended |

Ledger rows, added 2026-12-11 at the close. The ledger already held a P12 (rule probe) and a P13 (load budget) from 08, so this ticket's rows are **P14-P18** there: **P14** is ticket 22 (Decided, Q1; 20 has closed). **P15** goes to 22's step 3 (Proposed). **P16** is Decided for the "(Recommended)" half (Q2 lifts the ban and deletes the hook); the `CLAUDE.md:19` half stays Proposed. **P17** stays Proposed. **P18** is Decided (Q3).

## /doctor result (Q4)

The author ran `/doctor` in a PGen session on 2026-12-11 at 10:05 local time, then cleared the session. The report was read back from that session's transcript (`~/.claude/projects/D--Unreal-Projects-PGenAusLandscape/d9ad4eaf-3437-420e-a114-d6c60e154135.jsonl`, entries 217-269).

| Row | 08's call | What `/doctor` said |
|---|---|---|
| 3 (overconstraining) | Cut the project file from 51 to 35 lines | Live 51-line file "already lean", about 1.2k est. tokens; nothing to cut |
| 19 (lightweight, gotchas) | Same cut | Same. Two optional moves only: "Pictures" to `Resources/Docs/CLAUDE.md`, Live Coding and C++ lines to `Source/CLAUDE.md` (about 250 est. tokens) |
| 20 (don't state the obvious) | Cut 3 lines (C6) | Found nothing a session could work out for itself |
| 23 (split long skills) | Restore the upstream `references/` files | Not covered; `/doctor` doesn't check skill length |

**So what.** The outside check doesn't back 08's cut, and it doesn't refute it. `/doctor` checks for duplication, contradiction and what a session could derive. It doesn't check whether a line is out of date or M03-only, and those were 08's grounds (row 2, 20's survey). Ticket 22's case for the cut rests on 08 and 20 alone, and the ticket notes this.

Changes it made, on the author's answer "keep all unreal skills, the rest as recommended":
- 15 `skillOverrides` set to `"off"` in `~/.claude/settings.json` (backup `settings.json.bak-2026-12-11-doctor`).
- Quotes around the `description:` value in `go-ahead`, `rule-carrier` and `new-project-kickoff`.

Its "Try this" result, as seen in the next session's skill list (2026-12-11):
- The 3 user skills (game-feel, wayfinder-ticket, wayfinder-frontier-prompt) are gone.
- The 12 plugin skills switched off by `plugin:name` (8 mattpocock-skills, 4 ponytail) still load, so the override did not apply to them. Turning them off in `/skills` hasn't been tried.

Not checked by `/doctor`: which prompt hook adds about 300 est. tokens to every message. It also timed `git-guard` and `push-ask` once each without asking first; both only read input.

## Checks

- Every point in the post has a row: the post's sections (Unhobbling, five "Then/Now" pairs, CLAUDE.md, Skills, References, Try simplifying) were read in full from `page.txt`.
- Quotes: checked by script against `page.txt` (see Review).
- Line numbers: `cat -n` on the live project and global `CLAUDE.md`, 08's file, and `pgen-unreal` SKILL.md, 2026-12-11.
- `/doctor`: read back from the cleared session's transcript; the plugin-skill override was checked against the next session's skill list (see "/doctor result").
- Not checked: the Fable field guide and the "Unhobbling agent harnesses" post (2026-12-08) the page links (not fetched); whether the ue-cpp upstream `references/` still exist at that commit.

## Review

- **Review 1 (2026-12-11, `reviewer` on sonnet, brief from `brief.py review`): send-back.**
  1. Four points had no row: HTML artifacts in place of markdown plans, @-mentions, "a function … to port" (merged into 16), and the Fable field guide pointer.
  2. Rows 3, 10 and 19 were "already there" on 08's uninstalled file or the unbuilt `ticket.py`.
  3. Row 22 didn't say which skill conflicts.
  4. Row 2 called `CLAUDE.md:14` M03-only.
  All fixed: rows 27-30 added; 3 and 19 are now "fits"; 10 cites the live file and `verified-gate`; 22 names `go-ahead`; row 2's l.14 claim dropped. Recount by script: 30 rows, 12 / 9 / 2 / 6 / 1, every quote found in `page.txt`. The reviewer could not disprove the quotes, the line numbers, C1-C6, C9 or the memory quotes.
  One deviation from the skill: the brief's list of untracked files was cut by hand to the ticket's own file and named neighbours.
- **Review 2 (2026-12-11, fresh `reviewer` on sonnet): send-back, one fault.** C6 and P13 (now P15) cited 08's l.32, which is the heading `## Files and board`; the docs line is l.33. Fixed. A script listed every 08-file line the ticket cites next to that line's text, and all match. Nothing else disproved: the 30 rows, the 12 / 9 / 2 / 6 / 1 counts, the live and global `CLAUDE.md` lines, C1, C2 and C5.
  It noted these as possible author rulings, not faults: row 9 (examples in skills, not only `CLAUDE.md:6`), row 25 (the DEM is an analogy for the post's mockup), row 10 (a loose match), row 17 (could be n/a, since rubric reviewers aren't installed).
- **Review 3 (2026-12-11, fresh `reviewer` on sonnet): no fault found.** Every 08-file citation matches its line; recount 30 rows, 12 / 9 / 2 / 6 / 1. Scope was the fix only: the live `CLAUDE.md` lines, quotes and fit calls were last checked in review 2.
- **Look screen claim-reviews (2026-12-11, fresh `reviewer` on sonnet each).**
  - Review 1, send-back: verdict labels were Claude's reading; taste pictures resolved only from the repo root; "reviewer only" is prose. The first two were fixed (2 new tests, 8 of 8 pass, 5 fail on the old script); the third is left to the author.
  - Review 2, send-back: the restatement column added words ("than Y", "sharper") and the notes steered row 1. Fixed by removing the column and cutting the notes to provenance.
  - Review 3: **no fault found**. Open for the author: whether rows 5-7 (how to compare) count as taste; forms 1-5 sign-off before they enter the record.
  - Answered 2026-12-11. Rows 5-7: the author cut them ("cut"; see `Resources/Docs/taste.md`). Forms 1-5, the author: "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". Forms 1-5 stay out of the taste record as accepted shapes; a signed pass means no discrepancy seen (ledger D14 note).

## Log

- 2026-12-11: **closed** (author: "We should finish 21 then"; go-ahead `.claude/go-ahead/2026-12-11-close-ticket-21.md`, author: "Yes"). Ledger rows P14-P18 added, renumbered past the ledger's P12 and P13; D14 note added; taste record and comparison-step card updated.
- 2026-12-11: **close review (`claim-review`, fresh `reviewer` on sonnet): no fault found.** It checked P14-P18 against the page, every P number in 21, 22 and the map, the quotes against the prompt log, and the scope. Noted for the author, not faults: `.claude/go-ahead/2026-12-11-ticket-22.md` still uses 21's old numbers (P12-P16); `map.md`'s ticket 22 line and 22's own "Blocked by" still say blocked by 20. Both are left to ticket 22's session.
