# Practice review A/B

Type: task
Status: open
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

## Feeds

- 05: the merged list replaces the A-arm verdict as an input. It stays one input under test, not the yardstick (01's critique).
- 10: the global rules part of the merged list, kept separate from this project's rules (01's critique, line 103).

- 2026-12-08 (from 13's closing; for after judging, not given to the judge): the author's global practice input (Q1): "when a claimed pass is made it should task me to verify it personally, this comes in the recommendations in the reddit post to be assessed later". Assess it against the merged list and the reddit review's recommendations.
