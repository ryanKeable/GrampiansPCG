# Go-ahead: taste gate, "visible only" (`look: none`)

Card: `Resources/Docs/Kanban/backlog-taste-screen-gate-2026-12-11.md`.

1. **Your words:** "Visible only", then "A" (a line Claude writes on the card, set when the plan is approved).
2. **Method:** a card marks itself as having nothing to look at; the gate then asks for a passing review but not the taste record. Route: the frontmatter line `look: none`. To make "set when the plan is approved" bite, the gate refuses `look: none` added in the same edit that moves the card to `ready-to-test`; it has to be there first.
3. **Hypothesis:** cards with nothing to see pass on a plain review; visible cards still need the taste record. Wrong if a test shows a `look: none` card refused for lack of taste, a card without it let through without taste, or `look: none` added in the moving edit let through.
4. **Tries:** 1. New check: tests that fail on today's gate.
5. **Who judges:** you. `Try this:` open the card's new "look: none" line in its log; read the weak point: a `look: none` on a visible card is caught only by your eye.
6. **`level:`** Engineer. Local commit of the card only (`~/.claude` isn't in git).
7. **Out of scope:** `taste.md`, `brief.py`, the project's `.claude/go-ahead.md` (it could list `look: none` beside "Judge on the card"; listed, not built), other hooks.
8. **Looks open?** n/a.
9. **Reviews:** one `claim-review`, no `--taste` (nothing to see), on sonnet.
10. **Code build:** this session owns `~/.claude/hooks/verified-gate.cjs`, its test file, and one clause in `~/.claude/skills/claim-review/SKILL.md` step 4. Ponytail: off; switch on? No subagent builders.
