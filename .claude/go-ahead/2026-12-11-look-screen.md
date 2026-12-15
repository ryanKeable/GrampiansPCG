# Go-ahead: the look screen ("Claude screens; you still sign")

1. **Your words:** "I dont mind allowing claude to verify my taste first, if it fails i become the judge", clarified as "Claude screens; you still sign". Your brief continues: "Treat it as a trial to the milestone close (D12). Propose where it lands before changing anything."

2. **Method:** This is the usual pre-screen. A cheap first reader rejects obvious misses against a written record, and the owner signs what's left. It differs from a plain pre-screen in one way: what the reviewer sends back must reach you too, or the fail trigger can never fire (see 3).

3. **Hypothesis:** with a written taste record, a fresh reviewer can send back obvious look misses without rejecting work you'd accept.
   - **Shown wrong:** you see a sent-back try on the sheet and say you'd have accepted it. The screen then comes off and you see every try again.
   - **Weak spots:**
     - *The trigger needs you to see send-backs.* If you only see passes, a wrong reject just looks like more tries. So every claimed-pass sheet lists the look send-backs, with picture and reason. That is a small extra glance.
     - *Ticket 14's risk, passing too much, isn't removed.* It costs no more than today, because you still sign every pass.
     - *Past rulings come back.* D7 deleted the VALIDATION rulings as rules; here they return as reference only.
     - *Examples constrain whoever reads them* (post row 9). So the taste record goes to the reviewer only, never into a builder's brief.
     - *No look claims are coming soon.* Ruling 39 means no form 6 tries now, so the trial may not fire before the next build effort.

4. **Tries:** 1 build of the pieces below, then claim-review. Later fixes must each bring a new check.

5. **Who judges:** `judge: check` for the pieces, where claim-review checks the skill text and the `brief.py` test. You judge the taste record's seed list once, since it is your taste.
   - `Try this:` open `Resources/Docs/taste.md` and check that each accepted or rejected row is something you said, with the right picture.

6. **`level:` Engineer**, on the `clean-harness` branch. Nothing pushed.

7. **Where it lands** (nothing is changed until you say yes):

| # | Piece | Change |
|---|---|---|
| 1 | Ticket 21 row 17 | "conflicts, keep ours" becomes **fits (trial)**, with your ruling quoted. Counts become 12 / 10 / 1 / 6 / 1 |
| 2 | Ledger D14 | Amended, not replaced: "Amended 2026-12-11: a fresh reviewer screens the look first against `taste.md` and sends back obvious misses; the author still signs every visible pass. Trial to the milestone close; it ends early if the author would have accepted a sent-back try." The ledger is untracked and another session edited it today, so I'll check it's quiet first |
| 3 | `~/.claude/skills/claim-review/SKILL.md` l.30 | Replace "the reviewer does not judge look and feel; the author does" with: "Anything seen or played: if the project's taste file says `screen: on`, the reviewer may send back on look, naming the taste row or reference picture it breaks; the author still signs every pass. If it says `screen: off`, or there is no file, the reviewer doesn't judge the look." Step 4 adds: "the sheet lists every look send-back with its picture and reason" |
| 4 | `~/.claude/bin/brief.py` | New `--taste FILE`, which puts the taste rows verbatim and their pictures into the brief, so the brief stays script-built. Test: a brief with `--taste` carries every row, and one without it has no taste section |
| 5 | New `Resources/Docs/taste.md` (PGen) | Header `screen: on (trial to milestone close)`. Rows: date, picture, accepted/rejected, your words verbatim, found by script from your prompts. Seeded from ticket 14's pick (the airbrushed dome rejected, the clean hill accepted), the passed shapes of forms 1-5, and the four taste memory notes (`by-eye-not-exact-c3`, `plain-hillshade-not-numbers`, `compare-blurred-vs-blurred`, `look-before-verifying-terrain`) **before ticket 22 deletes them** |
| 6 | Global `CLAUDE.md` | No change. Its rule "done when the author has seen or played it" is on line 2 (line 1 is the heading) and stays true |
| 7 | Ticket 13 | No change. The screen runs only at a claimed pass, so "During tries: no AI gate" holds |

8. **Out of scope:** the reviewer agent file (`agents/reviewer.md` already reads every picture), ticket 22, ticket 20, any terrain run, pushing.

9. **Reviews:** claim-review on pieces 3-5, run by a fresh reviewer, because the builder doesn't grade its own change.

10. **Code build (piece 4):** one builder, this session, owns `brief.py` and its test. Ponytail: off for this effort (map Notes). No commit without your say.

## Project
- Reading checked: the seed rows cite pictures of C3 and the forms but don't re-read the DEM, so n/a.
- Judge on the card: `judge: author` for `taste.md`'s seed list; `judge: check` for the rest.
- Criteria linked: (a) every taste row quotes the author verbatim, checked by script against the prompt log; (b) the `brief.py --taste` test; (c) the claim-review text says the author signs every pass. No map JSON yet, so these are "no check" there.
- Seeds, m03 lessons, common route: n/a.
