# Practice review A/B

Type: task
Status: closed
Blocked by: none (11 closed 2026-12-08)

## Question

Inside the harness and outside it, what did each practice review get right, and what differed because of where it ran? The A arm is `assets/practice-review-a-arm.md`; the B arm is ticket 11's `out/`.

The comparison covers all four layers, not only the verdict:
1. **Brief (the guide):** what each arm chose to measure, what it excluded, and any framing that leans toward keeping, deleting or finding fault.
2. **Extraction:** coverage, how each separated replies from tasks, and how far its counts over-count.
3. **Verdict:** each claim checked against the raw evidence (confirmed / wrong / unverifiable), findings only one arm has, and call-out fairness.
4. **Audit and proposals:** where the two corrected short lists of rules, skills and hooks agree, conflict, or appear in one arm only.

## Method (decided 2026-12-08; the author can overrule)

- **Judge:** a fresh session in a third clean folder (`C:\clean-review-ab\`, with the same `CLAUDE_CONFIG_DIR`). It gets both arms and the raw evidence from `C:\clean-review-practice\material\`.
- **Blinding:** the arms are copied as `X/` and `Y/` by a coin flip. The key lives only in this ticket, under ## Answer, after judging. Partial at best: the A arm's format (style headers, the harness's terms) may give it away. The judge records whether it guessed which arm was which, and how.
- **Output:** `C:\clean-review-ab\out\ab.md`, opening with a 10-line summary:
  - findings both arms reached (strongest evidence);
  - findings in one arm that survive the judge's check;
  - claims that fail;
  - the harness effect: the differences the run environment explains;
  - one merged list of rules, skills and hooks, each saying what it removes.
- **Who checks the judge:** the author reads `ab.md`. If the judge's verdict decides a rule, an opus auditor rechecks its 5 heaviest claims first.

## Setup (2026-12-08)

`C:\clean-review-ab\` holds `START.md` (the judge's brief), `material\` (a copy of ticket 11's evidence, 432 MB), `arms\X\`, `arms\Y\` and an empty `out\`.

| Decision | Why |
|---|---|
| Coin flipped; the key and the withheld lines sit in `C:\clean-review-ab-sealed\withheld.md`, not here | The judge could grep the repo; this ticket gets the key under ## Answer after judging |
| Four lines withheld, marked `[line withheld for blinding …]`: X `00-brief` l.9, X `03-audit` l.18 (folder name only), Y `00-brief` l.58, Y `02-verdict` l.156 | Each states how its run was set up. Other tells stay (paths, file names, format), so blinding is partial |
| Two phases: blind judging first, ending with the judge's guess; then the author sends the key and the judge writes "Harness effect" | The harness effect needs the key, the rest of the judging shouldn't have it |
| X keeps its scripts and data in `support\`; Y kept none | Lets the judge rerun X's counts; START.md says format differences are noise |
| START.md maps Y's original paths to `material\`; a claim citing something outside `material\` is "unverifiable", not "wrong" | Y read live folders, X read the copy |
| The merged list has a Delete column | The map's structural check |
| The author's Q1 note below is not in START.md | Ticket says it's for after judging |

Checks: `grep` over the arms' `.md`, `.py`, `.txt` for "ponytail", "clean room", "clean-review", "claude-clean": none left (the JSON data hits are the author's own prompts, which `material\` also holds). `find` for `CLAUDE.md`, `AGENTS.md`, `CLAUDE.local.md`, `.claude` under `C:\clean-review-ab`: empty. A arm's `sources\` is byte-identical to `material\sources\`, so it wasn't copied.

HITL: the author starts the judge. In a plain PowerShell window (not VS Code):
1. `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; $env:CLAUDE_CONFIG_DIR` (must print `C:\claude-clean`), then `cd C:\clean-review-ab; claude`
2. Prompt: `Read START.md and do the blind part.`
3. When `out\ab.md` ends with "Which arm was which?": `Phase 2: read C:\clean-review-ab-sealed\withheld.md and write the Harness effect section.`

Closing (a repo session): check the transcript under `C:\claude-clean\projects\C--clean-review-ab\` for harness markers and for any read of `clean-review-ab-sealed` before the phase 2 prompt; copy the key into ## Answer; then a different clean session audits `ab.md` (map's structural check), the opus 5-claim recheck if it decides a rule, and the Q1 note below is assessed.

## Blind part done (2026-12-08)

- `out\ab.md` (194 lines) ends with the guess: X outside the harness, Y inside, about 75% sure.
- Before phase 2, the transcript `C:\claude-clean\projects\C--clean-review-ab\59947df8-….jsonl` has 0 mentions of `clean-review-ab-sealed` and 0 harness markers. When the author asked, the judge said the same. Its search for "seal/key/withheld" stayed inside `C:\clean-review-ab\`.
- Blinding leak from setup: START.md's path table says "X used it directly. Y read … from their original locations", and the judge used that as one clue. Y's own brief cites `~/.claude/` paths anyway, so the clue was there without it. A future blind brief should state the path map without naming the arms.

## Feeds

- 05: the merged list replaces the A-arm verdict as an input. It stays one input under test, not the yardstick (01's critique).
- 10: the global rules part of the merged list, kept separate from this project's rules (01's critique, line 103).

- 2026-12-08 (from 13's closing; for after judging, not given to the judge): the author's global practice input (Q1): "when a claimed pass is made it should task me to verify it personally, this comes in the recommendations in the reddit post to be assessed later". Assess it against the merged list and the reddit review's recommendations.

## Answer (2026-12-08)

**Outputs** (outside the repo: they quote the author's prompts). `C:\clean-review-ab\out\`: `ab.md` (230 lines: four layers, merged list of 27 items with a Delete column, guess, harness effect), `global-change-list.md` (the merged list as edits to `~/.claude` and the prototypes, at the author's ask) and `pgen-retro-note.md` (4 changes for this repo, at the author's ask). Judge's scripts: `out\method\`.

**Key:** X = clean arm (B, ticket 11 run 2). Y = harness arm (A). The judge guessed right at 75%. Phase 2 read the sealed file only after the author's phase 2 prompt (transcript lines 450, 455).

**Gist:** both arms found the same core fault. Loops and unattended runs rarely name a judge, a cap or a usage budget: 1 typed stop in 777 history prompts, and the 12-02 to 12-06 weekly-limit pause. The harness changed Y's slant and method, not its findings. Ponytail plus a mid-run addendum pushed Y toward deleting, and its sonnet/opus routing sent counting to a history-only miner, which caused most of Y's unfair call-outs and over-counts.

**Repo-session inspection** (file references and summaries; no recounts):
- Summaries match their bodies. Line references checked against the live files: global CLAUDE.md l.8/12/13/14/19/36, ORCHESTRATION l.33/56/61/72, `block-destructive-git.cjs:9`, `guard-images.cjs:16,19`, settings l.96, `Plan.md:38`. One stale: the force-push guard is settings l.277, not 272.
- `pgen-retro-note.md` change 1 named only `CLAUDE.md` l.9; the author ruled to delete the Seed 42 rule in all three places (logged in 10). Change 4 (the clean-rules experiment) is ticket 14.
- `ab.md`'s "2 of X's 9 call-outs unfair" counts C3, which the judge didn't re-read.

**No audit of `ab.md` (author, 2026-12-08: "go ahead with the recommendation").** The ticket's opus recheck applied only "if the judge's verdict decides a rule"; it doesn't, since 05 and 10 decide. The map's per-ticket audit was replaced by 10's cheaper rule (one review after the work, a second only on a correctness fault): each arm had its own audit, the judge rechecked both against raw evidence, the inspection's one correctness fault is settled by ruling, and the core finding was reached by both arms and the judge separately. Condition carried forward: **05 and 10 recheck any `ab.md` claim against `material\` before a rule change rests on it.**

**Q1 assessed** ("when a claimed pass is made it should task me to verify it personally"): covered, no new item. For this project 13 already decided it (the author judges every claimed pass by eye, from the reviewer's plain-words review). Globally it is merged items 2 (the exit test is yours), 3 (your verdict on the picture is final) and 13 (`try-this`: on ready-to-test, the run command, what to look at, a yes/no line). The reddit review's proposal 3 (decisions tagged by delegation level; Director calls asked, not made) is the same idea one level up. One limit from Y's sign-off-lag finding (UNIFY "verdicts pending"; card counts unverifiable): the task should go into a queue the author clears, not interrupt each session, or passes pile up unjudged.

**Routed:** merged list → 05 (replaces the A-arm verdict, as set). `Plan.md:38` stale paragraph → 10. Lessons line "a run names its judge, cap and usage budget; a counter enforces the cap" → 05. Global items stay in `global-change-list.md` for the global harness effort, outside this map.
