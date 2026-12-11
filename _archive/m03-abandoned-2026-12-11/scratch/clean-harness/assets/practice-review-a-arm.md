# Practice review, A arm (made inside the harness, 2026-12-08)

The global practice review, run by session pgenauslandscape-bd under the full harness. Its files stay in `~/.claude/plans/` (not this repo: they quote the author's prompts, and the repo is public).

| File | What | Made by |
|---|---|---|
| `~/.claude/plans/practice-review-2026-12-08/00-brief.md` | Request (verbatim), scope, evidence map, decisions | Coordinating session |
| `.../01-prompts.md` | 785 typed prompts tagged against the post's §6; keyword counts over-count | Sonnet subagent |
| `.../02-verdict.md` | Scorecard; 10 prompt call-outs; 10 behaviour findings; 6 rules, 4 skills, 6 hooks; deletions | Fresh opus reviewer. A mid-run addendum said: rules are claims under test, deleting is allowed, case for change first, ignore Ponytail |
| `.../03-audit.md` | "Agree with changes" | Second fresh opus auditor |
| `.../sources/` | The post and two comment pastes | Author's pastes |

The audit's main corrections:
- 4 of the 10 call-outs are unfair: they were replies to Claude, or corrections after a clear report.
- Several counts are wrong (for example "grill me" 12, not 39).
- The rule cut showed a bias toward deletion. It restores 3 rules.
- The prompt call-out hook was redesigned to skip replies and to pass a replay test before going live.

Corrected short list (headline only; detail in `03-audit.md` §4):
- **Rules (8):** you own done and gates; bugs cause-first; proof for done, cheap gate first; budget for unattended work; every ban names its exit; one job per session; common route first; standing rulings travel word for word.
- **Skills (4):** try-this, picture-check, diagnosing-bugs (installed), close-session.
- **Hooks (6):** prompt call-out, Done and Budget lines in briefs, a gate on new rule lines, sign-off queue, screenshot cleanup, every deny names its exit (plus lift the 15-image cap).
- **Delete:** ORCHESTRATION.md, the per-prompt rule echo, session-age-check, duplicate CLAUDE.md and AGENTS.md pairs.

Known contamination: `C:\clean-review\material\harness\global\practice-review-verdict\` holds 00-02 (copied before the audit existed), so ticket 01's session may have read them. Ticket 11 uses a separate folder without them.
