# Process review: "CLAUDE.md / AGENTS.md rules that made a difference?" (reddit, 2026-12-10)

**Summary.**
- The author pasted one reddit answer: "They all suck". Keep CLAUDE.md lean, but Claude misses rules in CLAUDE.md, skills and memory all the time. What worked: (1) keep project and task state outside Claude, and run as much as possible on tools outside it; (2) deterministic gates (tests, linters, probes, CI), with new rules made from each miss.
- Current opinion (blogs, Anthropic's docs, four 2026 papers) mostly agrees with the commenter. Anthropic's docs call CLAUDE.md "context, not enforced configuration" and point to hooks for hard blocks.
- The papers add two things. **Context files barely change task success** (ETH: no gain, about 20 % more cost; repo overviews don't help). **Adherence is all or nothing**: about 54 % of rules are always followed and 37 % never; management and security rules are followed least (about 48 %).
- This harness already takes the commenter's line, and goes further: D12 "lightest that holds" (design the risk out, then a test, then a hook, prose last).
- Where the project differs: M03's costly rule failures were **over-adherence** (failures 14, 29, 33), not misses. Neither the commenter nor the blogs mention that failure.
- One new idea: **probe each prose rule once.** Because adherence is all or nothing, one test shows whether a rule works. A rule that is never followed becomes a check or gets deleted.
- Bias note: this review grades a harness earlier Claude sessions built, so it leans toward "we already do that". Reddit itself can't be fetched; the community view comes from blog summaries.

## 1. Commenter vs current opinion vs this harness

Legend: **have** = in place, **partly** = there with a known gap, **gap** = not done.

| Claim | Commenter | Opinion and evidence | Here | Note |
|---|---|---|---|---|
| Rule files are advisory; Claude misses them | yes, "all the time" | Agrees. Official docs: context, not config. Adherence study: mean about 60 %, all or nothing | have | Ledger D12, D15 |
| Keep CLAUDE.md lean | yes | Official: under 200 lines. Blogs: 60-150 | partly | Global 37 + project 51 lines. But 19 memories, the hook-injected text and the skill list also load every session; that total wasn't measured (`unverified`) |
| Hard rules go to gates (tests, lint, CI, hooks) | yes | The main consensus point | have | D9 (blocking checks), D11 (lints), D17 (push hook), asset-guard hooks |
| Make new rules from each miss | yes, as gates | Blogs: "the file is a failure log, not a wishlist" | have | D11: a correction can become a lint, with the author's OK; D15: Claude doesn't write CLAUDE.md itself |
| State lives outside Claude (files, trackers, tools) | yes, the main point | Growing: Beads (task graph in git; Thoughtworks Radar "Trial"); handoff files | partly | Kanban `status:` and map JSON are outside Claude. **But open threads were lost between sessions twice** (failures 30, 34). The status file with open threads (12-08 review gap 1) is still open |
| Run functions outside Claude | yes | Same as gates | have | Run scripts, try counter (05 Q2), checker scripts |
| Bigger files make adherence worse | implied | Official: yes. One test found no drop at 323 lines when the rules were concrete | have | Concrete beats short: most rules here say what a pass looks like |
| Repo overviews help | no | ETH study: they don't; non-standard practices do | partly | Project CLAUDE.md l.3 is an overview; most lines are non-standard practice, which is the useful kind |
| Rules followed **too** rigidly | not mentioned | Not mentioned | **lesson here** | Failures 14, 29, 33: stale rules obeyed until the author stepped in. D12 gives each prose rule one line with its exit |

## 2. What the papers measured

| Study | Finding | So what here |
|---|---|---|
| Gloaguen et al., ETH 2026 (arXiv 2602.11988) | Context files don't raise task success; cost up about 20 %; overviews don't help | Keep only rules that change behaviour |
| Voria et al. (arXiv 2611.13709) | About 60 % adherence; 54 % of rules always followed, 37 % never; management and security rules lowest | **Probe each rule once** (idea N1) |
| arXiv 2607.27250 (ablation, 3 repos) | No correctness gain, but fewer wasted full-suite test runs | Process rules ("run only touched tests") may pay off even when task results don't change |
| arXiv 2610.21421 (5 categories, 31 combinations) | Relevance beats the number of categories | Same as above |

Figures come from search summaries of the abstracts; the full papers weren't read (`unverified` beyond the abstracts).

## 3. New ideas, held until 08 closes

08 was already past step 2 when this was written (2026-12-10). **N1 and N2 go to 08's review** (author, 2026-12-10), via `C:\clean-review-08\review-inputs\08-late-ideas.md` and the review prompt in ticket 08. It runs on frozen copies in `C:\clean-review-08\material\` with a coverage check over every routed row ID, so nothing here is added to it mid-run. Checked against 08's outputs so far (grep of `C:\clean-review-08\out\`):

| # | Idea | Carrier | Already in 08? |
|---|---|---|---|
| N1 | **Rule probe:** at milestone close, test each prose rule once in a fresh session. If it is never followed, move it to a check (D12 order) or delete it | script plus the milestone-close prune | **No.** 08's draft (l.24) reads Gloaguen as "instructions ARE followed". Voria's 37 % never-followed is evidence it doesn't cite. Hand to 08's review, or add as a ledger row after 08 closes |
| N2 | **Measure the always-loaded total** (CLAUDE.md files, memory index, hook text, skill list) and keep it under one stated budget | script | **Partly.** 08 uses the 200-lines-per-file target; no total across all always-loaded text was found |
| N3 | **Status file with open threads** | `ticket.py status` | **Yes.** 08-carriers l.46 and l.276: no handoff file; a new session reads `ticket.py status` (board, map JSON, `git log`). That is the commenter's "state outside Claude" |

Not taken: the commenter's "auto-compact at 300k". It depends on the model's context size, and the setting wasn't checked (`unverified`).

## Sources

- [Claude Code memory docs](https://code.claude.com/docs/en/memory)
- [Gloaguen et al., Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)
- [Voria et al., Do They Do as They Are Told?](https://arxiv.org/abs/2611.13709)
- [Do Context Files Help Coding Agents?](https://arxiv.org/abs/2607.27250)
- [Agentic Instruction Categories](https://arxiv.org/abs/2610.21421)
- [Thoughtworks Radar: Beads](https://www.thoughtworks.com/en-us/radar/tools/beads)
- Blogs: [Boucle](https://blog.boucle.sh/posts/why-claude-code-ignores-your-rules/), [dev.to hook test](https://dev.to/devreceiptsai/i-told-claude-code-to-ignore-my-claudemd-rule-a-hook-didnt-let-it-1l1e), [futureagi](https://futureagi.com/blog/claude-md-instruction-governance/), [builtbyzac](https://dev.to/builtbyzac/the-claudemd-rules-that-actually-changed-how-my-sessions-go-dh9)
