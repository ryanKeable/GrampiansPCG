# Go-ahead: close ticket 21 (context-engineering post)

1. **Your words:** "We should finish 21 then."

2. **Method:** Close it the way the earlier tickets were closed: copy what was decided into the ledger (`.scratch/clean-harness/assets/recommendations.md`), set the ticket's status, and add one line to the map. One change from 21's own plan: the ledger already has a P12 (rule probe) and a P13 (load budget), both from ticket 08. So 21's five rows become **P14-P18** and keep their wording:

   | 21 called it | Ledger row | Status in the ledger | Lands in |
   |---|---|---|---|
   | P12: install 08's project file and the memory cut early | P14 | Decided: "Wait for 20" (Q1). 20 closed 2026-12-11, so this now only says 22 is unblocked | ticket 22 |
   | P13: cut 08's l.33, l.24 and the LFS half of l.30; move Pictures behind a pointer | P15 | Proposed | ticket 22, step 3 |
   | P14: where a hook carries a rule, drop the prose | P16 | "(Recommended)" half Decided: "Lift the ban" (Q2). `CLAUDE.md:19` half Proposed | install session (through `rule-carrier`) |
   | P15: restore the ue-cpp skills' `references/` files | P17 | Proposed | install session |
   | P16: a shorter go-ahead for analysis and doc work | P18 | Decided: "Shorter for analysis" (Q3) | install session (global `go-ahead` skill) |

   Then in ticket 21: the P numbers updated to P14-P18 everywhere they appear, `Status: closed (2026-12-11)` with the reason, and a Log line. In `map.md`: 21 marked closed, and one line added to the closed-ticket list.

   **Your answer to the open item** (2026-12-11): "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". This gets recorded word for word in two places:
   - Ticket 21's Review section, as the answer to review 3's open point.
   - `Resources/Docs/taste.md`, the "Not added" line on forms 1-5. Its condition "they go in only once the author rules" changes to: forms 1-5 don't go in as accepted shapes, because your sign-off on a picture means "no discrepancy seen", not "correct". The record keeps only the discrepancies you named.

   The ledger's D14 wording ("you still sign") stays as it is. Your words are added to that row as a note on what signing means.

3. **Hypothesis:** Closing 21 needs only bookkeeping: no fit call, quote or count changes. It's wrong if the reviewer finds a row whose ledger status doesn't match your answer, or a P number left pointing at the wrong row.

4. **Tries:** 1. If the review sends it back, I fix it once. A second send-back: I stop and bring it to you.

5. **Who judges:** a check, as the ticket's `judge: check` says. A script lists every P number in tickets 21 and 22, the map and the ledger next to the row it names. Then one fresh reviewer (`claim-review`) tries to disprove the close. Nothing here is seen or played, so there's no `Try this:` line.

6. **`level:`** Engineer. I'm already on the `clean-harness` branch and stay on it.

7. **Out of scope:**
   - Carrying out the decided rows: lifting the "(Recommended)" ban, deleting the `no-recommended` hook, making the go-ahead page shorter, restoring the ue-cpp files. These land in the install session or in 22.
   - Ticket 22 and its go-ahead page `2026-12-11-ticket-22.md` (another session's work).
   - Ledger rows D1-D19 and P1-P13.
   - Changing the comparison step's reference. Forms 1-5 stay its reference. I'll add one line to the card on what "passed" means there, quoting you: "I can only point out perceived discrepancies" and "Which I have done in the past and the changes have reflected that and got us closer to target". So passed = the discrepancies you named were fixed.
   - `taste.md` past the one "Not added" line: no new rows, and nothing changes in the screen itself.
   - The uncommitted changes in tickets 04-10 and 20, which I didn't make.

8. **Looks open?** No.

9. **Reviews:** One `claim-review` after the edits. I wrote the renumbering, so I don't grade it myself (D2: one review after the work).

**Commit:** By path: ticket 21, `map.md`, `Resources/Docs/taste.md`, the comparison-step card, and this page. The ledger is untracked (ticket 19 calls it "untracked, not linked"), so it stays that way. No push.

## Project
- Reading checked: n/a (no DEM read).
- Judge on the card: n/a. This is a clean-harness ticket, and it already says `judge: check`.
- Criteria linked: no map JSON exists yet, so no check is linked.
- Seeds, m03 lessons, common route: n/a (no terrain work).
- Taste file: n/a (nothing seen or played).
- Page hash: `ticket.py` doesn't exist yet. The page is saved in `.claude/go-ahead/`.
