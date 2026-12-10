# Go-ahead: ticket 21, the context-engineering post against the installed harness

1. **Your words:** "consider https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/ as part of the clean-harness review as well"

2. **Method:** The usual way to handle this is to check each idea in the outside source against what has already been decided. Ticket 17 did this for the reddit post and the talk. This ticket repeats it: each of the post's points is marked "already there", "fits", "conflicts" or "doesn't fit". Each point is checked against the harness as installed on 2026-12-10, plus the ledger (D1-D19, P1-P11) and 17's table. Each point gets a proposed verdict and its lightest carrier (D12). The post has about 26 points, against 17's 171, so this is a short run.
   - What's different from 17: the target is the **installed** harness, not 05's verdict. The project `CLAUDE.md` is still the old 51 lines, because 08's 35-line version hasn't landed. Points about CLAUDE.md therefore go into that rewrite and don't reopen it.

3. **Hypothesis:** The post's main claim is that Claude 5 models are over-constrained. Its advice: let Claude use judgement, keep CLAUDE.md to gotchas, move procedures into skills that load when needed, and remove instructions that conflict. If the claim holds here, the run finds rules in the installed harness to delete or move.
   It is shown wrong for us if every point comes out "already there" or "doesn't apply".
   - **Weak spots, stated up front:** the post is vendor guidance, measured on coding evals ("no measurable loss"). It was not measured on work judged by eye, like the terrain. It says nothing about hooks, and the harness relies on them. Ticket 14's result (the clean arm beat the harness arm) points the same way as the post. Still, it is one form on one Seed.
   - **Example of the post's point 4, conflicting instructions:** the global CLAUDE.md says no "(Recommended)" label, while the AskUserQuestion tool's own description says to add one. The `no-recommended` hook papers over that conflict.

4. **Tries:** 1 run, then 1 review. A second audit runs only if the review finds a correctness fault (D2). The new outside check: a quote-check script run against the fetched page.

5. **Who judges:** `judge: check` for the fit calls: the review in a fresh clean session tries to disprove each one. The author answers the questions at the end, one at a time, each with an example under every option. It's an analysis ticket, so there is no Delete-column table (D4).
   - `Try this:` open `C:\clean-review-21\out\21-points.md`, read the rows marked "conflicts", and check that each one names a real line in your harness.

6. **`level:` Engineer.** ~~The work happens in `C:\clean-review-21\`, in a clean session.~~ **Changed by the author (2026-12-11, "run the checks here"):** the run happens in this harness session, and the review is a `reviewer` subagent on another model, with a brief built by `claim-review`'s script. The ticket changes on the `clean-harness` branch, and nothing is pushed.

7. **Out of scope:**
   - Changing the installed harness. Accepted changes go to the ledger as Proposed or Decided, and the next install applies them.
   - Ticket 20's docs survey.
   - The article the post links on subagents (not fetched).
   - Pushing.

8. **Looks open?** No. The output is a table, laid out like 17's.

9. **Reviews:**
   - `brief-check` on `START-21.md` before launch (D1, D2), so the brief matches your words and not my reading.
   - One review afterwards in a fresh clean session, because the builder never grades its own fit calls.

## Project
- Reading checked: n/a (no DEM read).
- Judge on the card: `judge: check` goes on ticket 21.
- Criteria linked: (a) every point in the post has a row; (b) every quote is found on the page (quote-check script); (c) every "conflicts" row names the file and line in the installed harness. There is no map JSON yet, so these are listed here as "no check" in the map JSON.
- Seeds, m03 lessons, common route: n/a (no terrain work).
- Page hash: `tools/ticket.py` doesn't exist yet, so the page lives in `.claude/go-ahead/`.
