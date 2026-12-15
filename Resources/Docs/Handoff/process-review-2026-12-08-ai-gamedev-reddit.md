# Process review: "What I've learned making games with AI coding" (r/aigamedev, 2026-12-08)

**Summary.**
- The author pasted a long r/aigamedev post (a studio developer since 2004 who directs AI agents and doesn't read the code), one comment about hooks and delegation levels, and a summary of the other comments. Reddit can't be fetched from here, so these pastes are the only source.
- Most of the post is already in place here: proof over "done", independent review, the Seed as the only randomness, never pushing, licences checked file by file, and rulings kept as a log of rejected ideas.
- It points to five real gaps. Each one matches a cost listed in `Retro/m03-lessons.md`:
  1. a short rolling **status file with open threads** (failures 30, 34),
  2. a **noise floor** measured before trusting a change in a measure (failures 4, 11, 24),
  3. a **usage budget** for unattended runs (worked item 10: form 6 paused for 4 days),
  4. **three options on one sheet** for stuck forms (form 6, rulings 35-38),
  5. **delegation levels with a log of the level Claude claimed** (failure 28, the measures re-based after results).
- The hooks comment ("markdown rules are nudges, hooks enforce") holds for safety rules. M03 had the opposite trouble with method rules: they were followed too rigidly (failure 33). So hooks fit "never do X" rules, not method rules.
- One small finding in code: RNG stream 9 is shared by `_outliers` and the form 5 hill (`macro.py:735`, `macro.py:899`). The stream test only checks macro against quilt. Whether the sharing is intentional is `unverified`.
- Bias note: Ponytail mode was on, and this review grades a harness earlier Claude sessions built. Both pull toward "we already do that". Where the project does worse, this doc says so.

## 1. Where the project stands on each lesson

Legend: **have** = in place and working, **partly** = there but with a known gap, **gap** = not done, **n/a** = doesn't fit terrain work.

| Post lesson | Here | Evidence / note |
|---|---|---|
| You direct; it engineers; judge by looking, not by its report | have | "Methods are mine" memory; the author judges pictures only |
| Files are its memory | have | `CLAUDE.md`, memory, cards, `ARCHITECTURE.md` |
| Rejected ideas with reasons | have | Rulings plus `m03-lessons.md` "What failed" |
| Never accept "done": ask for proof | have | A fresh opus gate; the builder never grades its own test |
| "Find out why before changing anything" | have | The cause-check rule; worked item 4 |
| Don't hand it your theory as fact | have | Same rule |
| Deterministic from day one; one stream per feature | partly | `default_rng((seed, N))` per feature. **Stream 9 is shared**, and the test only checks macro vs quilt (`tests/test_phase1.py:31`) |
| Refactor "fingerprints" (hash final state before and after) | gap? | Not found in `Tools/relief/tests`. Forms 1-4 were re-gated by picture instead, which is slower |
| Noise floor: add one extra random nudge and see how far results move | **gap** | Failures 4 (18→11→15 noisy optimum), 11 (size `unverified`), 24 (a 1° shift flips `block_tilt`) |
| A bench must prove it measured the thing | have | Locality maps; failures 26 and 27 were caught by reviewers |
| Exit test the director checks, plus an out-of-scope list | have | Gates frozen first; one landform per run |
| Prototype the scary part first | n/a | For M03 the scary part *is* the terrain |
| Deepen before adding; grow in rings | have | One landform per run; worked item 7 |
| Handover file with a "what to read when" table | partly | Rules are spread over global and project `CLAUDE.md`, ORCHESTRATION, 18 memories, `ARCHITECTURE.md`, card rulings and lessons. No single read-when table. This is the open question of the clean-rules experiment (`Retro/m03-2026-12-08/06`) |
| A short **status file** (last ~10 items, open threads, delete what's stale) | **gap** | Handoffs summarise only the last task. Failure 34 (the clean-rules advice was dropped) and failure 30 (the crest-peaks ruling was dropped) are both open threads lost between sessions |
| Routines: checklists that update themselves | partly | Skills (`pgen-unreal`, `journal`); the `terrain-measures` draft failed review |
| Prompts have five parts: what's wrong, where, what done looks like, what not to touch, how to prove it | have | Card format and briefs |
| Numbered feedback lists, reported item by item | partly | The "map review to picture" memory covers picture reviews only |
| Unattended runs get a budget ("until done or X % of weekly usage") | **gap** | Worked item 10: gates used up the weekly limit and form 6 paused for 4 days |
| One job per session; short sessions | partly | M03 used long orchestrators that got compacted mid-build (2026-11-24) |
| A review session when a build runs out of room | have | The fresh gate and reviewer pattern |
| **Three options on one sheet; the director picks** | **gap** | Shared-ground forms take 4-7 tries (worked item 7), and form 6 is stuck after 4 single guesses. "Here are three" gets a decision in one round, where a single guess took five |
| Look changes behind a switch, off by default | have | Forms are on by default only after they pass (form 3, E2) |
| Compare like with like | have | "Blurred vs blurred" memory |
| Stage files by name; never push | have | Commit 6ee7dbe "(no push)" |
| Don't commit every check picture | partly | Git LFS is used; repo size not checked (`unverified`) |
| Read the licence in each file | have | `CLAUDE.md` generation rules |
| Write down what didn't help | have | `m03-lessons.md` |

## 2. The comments

| Comment point | Here | Note |
|---|---|---|
| Markdown rules are nudges; enforce real rules with PreToolUse hooks | partly | Hooks already guard assets (`.claude/hooks/asset-guard.cjs`) and spawns (quota and orchestration). But M03's costly rule failures were **over-adherence** (failures 14, 29, 33), not ignoring rules. So use hooks for "never do X" safety rules. Method rules need an exit, not stricter enforcement |
| A hook that catches Claude adding a "rule" (keep as guideline / enforce / drop) | **gap, worth it** | It targets the growth that the clean-rules experiment is about: rules pile up, nobody prunes them, and they go stale |
| Delegation levels: Builder < Engineer < Architect < Director, Builder by default, higher levels on a branch with a decision log | **gap** | The "Methods are mine" memory delegates up to Architect by default. "Decide and log the rest" logs decisions but not the **level Claude claimed**. Failure 28 (measures re-based after results) is a Director call that Claude made as if it were Builder work |
| Delegate execution, not taste; playtest continuously | have | The terrain version of a playtest: the author reviews the side-by-side hillshade |
| Have AI build tools, then craft levels by hand | n/a now | Applies to M06 scatter and level dressing later |
| Parallel agents on isolated worktrees | partly | A hook denies EnterWorktree; ORCHESTRATION splits files by owner instead |
| Clear goals and milestones | have | The Plan and cards |

## 3. Proposals, ranked by cost they'd have saved

| # | Change | Fixes | Effort | Visible to the author? |
|---|---|---|---|---|
| 1 | `Resources/Docs/STATUS.md`: last ~10 items plus **open threads**. Each handoff updates it; a thread is deleted only when it is closed | Failures 30, 34 | Small | Yes: one file to read |
| 2 | Three variants per try on one gate sheet for form 6; the author picks | Form 6 stall, 4-7 tries | Medium (3 runs per try) | Yes: the review changes shape |
| 3 | Delegation level tag in Build notes: each decision marked B/E/A/D; D decisions are asked, not made | Failure 28 | Small | Yes: the author sees what was claimed |
| 4 | Noise-floor check: before calling a measure change real, rerun with one trivial nudge (another Seed stream, a 1° bearing) and report that spread next to it | Failures 4, 11, 24 | Small | No (diagnostic) |
| 5 | Unattended-run budget in the brief: "stop at the plan's end or at X % of the weekly limit" | Worked item 10 | Tiny | Yes: the stop point |
| 6 | Rule-adding hook (guideline / enforce / drop) | Rule pile-up | Small | Yes: a prompt when a rule is added |
| 7 | Widen the stream test to forbid shared streams inside `macro.py`, or comment why stream 9 is shared | Coupled features | Tiny | No |
| 8 | Refactor fingerprint: hash the Seed 42 field before and after a no-change refactor | Re-gate cost | Small | No |

Not proposed: a code-size linter, a save format, a gameplay bot, the GPU bench rules. They fit a shipping game, not the Patch generator yet.

## 4. Open questions for the author

1. Which of proposals 1-6 to adopt (7 and 8 are engineering details Claude can just do).
2. Should delegation levels replace the "Methods are mine" memory, or sit on top of it? With levels, Claude choosing a method stays allowed, but re-basing a measure becomes Director-only.
3. Should the clean-rules experiment (`06-clean-rules-experiment.md`) run before any new rules are added? Proposals 1, 3, 5 and 6 add rules.
