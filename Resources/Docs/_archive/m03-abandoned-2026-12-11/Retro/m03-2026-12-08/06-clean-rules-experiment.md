# M03 retro, 06: the clean-rules experiment (recovered advice)

**Summary.**
- The retro session's second reply, on 2026-12-07 at 23:58, advised a test: set the rules aside on a branch, give a plain session form 6, and compare it with the harness. The author meant to act on that.
- The handoff of 2026-12-08 dropped it. The handoff summarised the last task, the retro and trim, and lost an open recommendation made earlier in the session. The crest-peaks ruling was lost the same way.
- The next session (the 2026-12-08 follow-up) then proposed its own version of the test from memory and drifted from the original in 6 places (§3).
- This doc quotes the original advice and the reasoning behind it, lists what was dropped, and lists the questions the record doesn't answer (§5).
- Source: the transcript of the retro session (`3c609e5d…`, in the local Claude Code project folder, not in the repo). Quotes are verbatim.

## 1. The advice, verbatim (retro session, 2026-12-07 23:58)

> **What I'd do: test it instead of auditing it again.** Another opinion from me won't settle this. An experiment will, and it's cheap and reversible:
> - Set the rule files aside on a branch, including the global CLAUDE.md additions, ORCHESTRATION and memory. Keep only the safety hooks.
> - Give a plain session form 6 with one paragraph of goal, the C3 picture, and you judging the result.
> - Compare it with what the heavy harness produced over the same time.
>
> That would answer "native vs scaffolding" for this project with evidence instead of argument.

The author's reply was the retro task, so the experiment was never started.

## 2. The reasoning behind it (dropped from the handoff)

The faults the session found in the harness, verbatim:

| Fault | Evidence |
|---|---|
| Rules don't bind. They're text I read, and under task pressure I don't act on them. | The handoffs say "stalled" about 40 times. The stall rule says "stop, recommend a different method". What happened each time was another try on the same route. |
| The fix for every failure is "add a rule", and the model writes the rules. | The memory notes say they're "mostly written by Claude". Rule text is now ~9k words, plus a 23.7k-word card. Each promise to behave better became more text to follow. |
| The work is split so finely that no agent can see the run isn't converging. | Each builder and gate starts fresh and only sees "make form 6 pass". No agent's job is "is this route working?". 38 rulings went through without anyone asking it. |
| Your eye was taken out of the loop. | "Runs unattended" plus vision-agent gates stand in for "looks like C3 to the author", so the judge you trust only sees the result at the end. |
| The harness audits itself. | Every audit has been run by the system being audited, and that includes this one. |

Other points from that session that still stand:
- **The rules that did bind are hooks** (no direct `.uasset` writes, snapshots before MCP writes). The ones that failed (stall, time-box, common route first) are prose.
- **Scaffolding that pays:** mechanical checks a script enforces (tests, hooks, a frozen reference), and "a short, stable goal with one picture of what 'done' looks like". Prose rules added after each failure "grow, start to conflict, and push the model toward following process instead of solving the problem."
- **Size at the time:** ~8,900 words of standing rules, a 23,700-word generator card, 18 memory notes, 5 project skills, 5 hooks, 93 handoff, review and gate docs against 33 commits since 11-23.
- **Rules that contradict each other:** "Seed 42 only" vs 4-Seed gates; "runs unattended" vs "author signs off each landform"; "looks like C3 to the author" vs "I should not be required to make granular judgements".
- **Stamped forms:** each form "is a new piece added onto the existing shape, so each one risks seams", and the form 6 summit "looks dropped on … because it is placed on". The same turn's claim that the route was chosen without a ruling was **retracted**: the author asked for the hybrid route on 11-23 (`Kanban/...grampians-generator.md:94`). The stamping point itself was not retracted. It matches the author's 12-08 words: "repeatedly applying stamped fixes on top of existing layers".

From the retro docs, relevant to a clean-rules test:
- Review 4's verdict: checks and enforcement helped (fresh reviewer, one form per run, plain hillshade). Standing rules about *method* hurt (the frozen file, a single Seed, a prescribed route). `04-other.md` §6 has the rule-by-rule table; `05-audit.md` §4 corrects it.
- Review 1: "No commit shows the hooks affecting terrain" (the asset hooks).
- The audit: in each of the three costly cases, a rule had an exit that agents never used (`05-audit.md` §4).
- The auditor is the same model family as the reviewers (retro session, last report).

## 3. Where the 12-08 follow-up session drifted from the advice

| The advice said | The follow-up proposed | Effect |
|---|---|---|
| The author judges the result | The author, or a blind fresh reviewer | Brings back the stand-in judge that the advice named as a fault |
| One paragraph of goal plus the C3 picture | About 10 lines plus the standing rulings | Brings back part of the rule set the test is meant to remove |
| Global CLAUDE.md, ORCHESTRATION and memory set aside; only safety hooks kept | Said they would still load and called it `unverified` | Weakens the test; the advice had already said what to remove |
| Compare over the same time | A fixed budget of 3 runs | A different unit; the record doesn't fix one |
| No start point given | Branch from `9d5747e` | An assumption, not from the record |
| The session builds it with the author | No orchestrator, no gates, the session judges its own pictures | Self-grading, which the record shows doesn't work |

## 4. What the handoff dropped (and why it matters)

1. The experiment itself (§1).
2. The harness-fault table (§2), including "no agent's job is 'is this route working?'", which is the wheel-spinning the author describes.
3. "The rules that bound are hooks; prose failed."
4. The contradictions and size counts.
5. The stamping observation, as separate from the retracted route-choice claim.

**Why it matters:** the handoff kept the author's three messages verbatim but summarised only the last task. A recommendation made earlier in the session and still open had nowhere to go. The cause is the same as the dropped crest-peaks ruling: a copy step that keeps the latest item and loses an open one.

## 5. Questions the record doesn't answer (for the author)

1. **Start point.** Which commit does the clean branch fork from: `9d5747e` (forms 1-5 in, before form 6), `6ee7dbe` (everything so far), or before the macro layers?
   - Why it matters: if the problem is stamping fixes onto existing layers, a session that starts on top of those layers may stamp too.
2. **How you judge.** Does "you judging the result" mean every run, or the final one?
   - Why it matters: every run is closer to "your eye back in the loop" but costs your time ("I should not be required to make granular judgements").
3. **"Same time".** Measured as wall-clock, as usage, or as runs?
4. **Safety hooks.** Which ones count? The `.uasset` and `.umap` guard and the snapshot hook look like safety hooks. The 60 KB image cap is not one, so the advice implies it is off for the test.
