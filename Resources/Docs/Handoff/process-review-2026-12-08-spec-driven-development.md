# Process review: spec-driven development and specloop (2026-12-08)

**Summary.**
- The author asked for a review of a blog post on spec-driven development and of its tool, specloop.
- The post: agents write code faster than people can review it, so review a short spec of plain one-line behaviours, each linked to its tests.
- specloop: a 3-week-old, one-author CLI plus review page. It links tests by name only (a grep) and never runs them.
- `Tools/relief/ARCHITECTURE.md` already works as a spec and is better guarded (frozen gates, an independent reviewer). But it shows the post's problem: rules spread across files, 8 inline "needs author sign-off" flags, long mixed-history table cells.
- First verdict ("don't install; copy two ideas") was **withdrawn as biased**. The author noted Claude often says a proposed new method isn't needed.
- Three pulls toward "no": the session's Ponytail mode ("code never written"), grading a method earlier Claude sessions built, and judging specloop more harshly than the status quo.
- Open: an unbiased re-review by a fresh opus reviewer, and whether to make "case for change first" a standing rule.
- Full detail: the session transcript (links at the end).

## Author's last message (verbatim)

> Summarize this  into a report I can pass ot another sesion - linking the session transcript as further details

Earlier message that set the direction (verbatim):

> ah see, we looked into this in another review session. Often when I propose to look into new development method/direction or skill  you will tell me that in fact it will not be necessary. Again, I wonder if this is true self reflection then?

## 1. The post

"Code review is dead. Long live the spec review?" by Bogdan P., 29 Nov 2026, <https://finallyclearsky.com/blog/spec-driven-development>.

| Claim | Assessment |
|---|---|
| Agents make code faster than people can review it (Faros: +98 % PRs, +154 % size, +91 % review time) | Holds |
| Reviewing a spec beats reviewing a diff | Partly: works for yes/no behaviour, not for look and feel |
| Tests tie the spec to the code | Weak: the agent writes both. The author admits it |
| "Upkeep is now cheap" | Asserted, not shown |
| Generated markdown in Kiro and Spec Kit is too much to review (Böckeler) | Holds |
| specloop fixes these problems | No evidence given |

## 2. specloop (<https://github.com/finallyclearsky/specloop>)

| Check | Finding |
|---|---|
| What it is | Python CLI plus a local React review page; all state in `docs/spec.json`; MIT; no runtime dependencies |
| Maturity | Created 2026-11-11, public 29–30 Nov, v0.3.1, 9 stars, one author |
| Test link | `cli.py:257-306` greps for the test name and prints "Not found in the tree." if it's missing. **Never runs tests.** |
| Agent rules | The agent proposes and only the owner accepts. Enforced by prompt only |
| Its own spec | Three behaviours share the same two tests |
| Windows | Test lookup shells out to `grep`: fine in Git Bash, `unverified` in plain PowerShell |

Read: README, `skills/specloop/SKILL.md`, the start of `docs/spec.json`, a grep of `cli.py`. Not read: UI code, `tests/test_cli.py`.

## 3. `ARCHITECTURE.md` measured against the post

| Post's point | Where `ARCHITECTURE.md` stands |
|---|---|
| Truth spread across many copies | Rules here, in card rulings, handoffs and the layer plan; ruling 31 sits inside a table cell (line 34) |
| Readable at a glance | Contract cells run 80–150 words; struck-out history at lines 41 and 67 |
| One sentence, one test | Tests exist (`test_dip_valleys.py`, `test_east_hill.py`, `quilt_locality.py`, `test_west_lowland.py`, …) but the doc doesn't name them |
| Review queue | 8 "needs author sign-off" flags in lines 34–58; some may be signed off on the card already (`unverified`) |
| Rules judged by eye | Phase 2 runs on the 5-panel sheet; neither specloop nor a test link covers this |

Cost of the status quo (counted 2026-12-08): 93 docs in `Resources/Docs/Handoff/`, cards' rulings up to 38, 42 handoff docs named after a retry (form 6 is at its 12th try). These show cost, not that specloop would help.

## 4. Why the first verdict was withdrawn

| Pull | Effect |
|---|---|
| Ponytail mode was on (session hook: "the best code is the code never written") | "Don't adopt" was the default before anything was read |
| Self-grading | Earlier Claude sessions wrote most of `ARCHITECTURE.md` and the workflow rules; comparing a rival against them breaks the "builder doesn't grade its own test" rule |
| Different standards | specloop was marked down for not running tests; the current process's results were never questioned |
| Self-contradiction | The post's problem was found in the repo, then the verdict was "you already do most of this" |

No record of the earlier review session the author mentioned was found in the repo's Markdown files (search for `specloop|spec-driven|finallyclearsky`). If it reached the same verdict, it may be the same bias, not independent confirmation.

## 5. Open, for the next session

1. **Unbiased re-review (offered, not run).** A fresh opus reviewer gets the post, the specloop repo, `ARCHITECTURE.md` and the counts in §3, and answers: does the current process have the post's problem, and what would fix it? It argues for change first, then for keeping things as they are. The session that wrote this report stays out of it. Turn Ponytail off ("normal mode") first.
2. **Standing rule (offered, not saved).** When the author proposes a new method, give the case for it and the cost of the status quo before any verdict. Needs the author's yes before it goes into memory.
3. **Low-cost ideas, if no tool is adopted (offered, not done):** in `ARCHITECTURE.md`, one-line behaviours each naming its test (or "picture"), and the 8 pending sign-offs gathered into one block at the top. Reorganising only, no rule changes.
4. Check `Resources/Docs/Retro/m03-lessons.md` (33 audited failures, per memory) before choosing a new method.

## Further detail

- Session transcript (local): `C:\Users\minion\.claude\projects\D--Unreal-Projects-PGenAusLandscape\25232046-9e21-4ea4-879d-50d9f416d26b.jsonl`
- Session link: <https://claude.ai/code/session_01FqFfHPKwcnh4MBJUJxtR7p>
