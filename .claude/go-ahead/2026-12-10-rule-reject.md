# Go-ahead: a reject command for queued rules

1. **Your words:** "add a reject command"
2. **Method:** the usual pattern is the one `rule-apply` already uses for accept: a subcommand that moves the entry out of the queue and keeps it as a record. Route: `rule-apply.cjs reject <n> [reason]` moves `NNN.json` to `rule-queue/rejected/`, adding the time and your reason. `list` also shows how many were rejected. `rule-gate` counts the rejected folder when numbering, so a number is never reused.
3. **Hypothesis:** reject removes an entry from the queue without touching any rule file. Wrong if a rule file changes, the entry is lost, or a later rule gets a used number.
4. **Tries:** one. The outside check is new tests in the hook suite: reject moves the file, records the reason, leaves CLAUDE.md byte-identical, refuses a number that isn't queued, and the next queued rule takes a fresh number. Fail: stop and report.
5. **Who judges:** you, with **Try this:** `! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 1 "no instruction, costs context"`. Look for "Rejected rule #1", an empty `list`, and an unchanged CLAUDE.md. The tests check the rest.
6. **level:** Engineer (no branch needed: the files are in `~/.claude/`, outside git).
7. **Out of scope:** accepting or rejecting rule #1 yourself (that stays your call); `rule-apply`'s own path check; ticket 18; committing anything.
8. **Looks open?** No.
9. **Reviews:** none beyond the tests. It's a small, local script that you run by hand and that touches only the queue folder. Say if you want a fresh reviewer.
10. **Code build:** one builder (this session) owns `~/.claude/bin/rule-apply.cjs`, `~/.claude/hooks/rule-gate.cjs` (numbering only), and `~/.claude/hooks/tests/rule-gate.test.cjs`, plus copies to `staging-08`. No commit. Ponytail: off (a ~20-line change), switch on?

## Project
- Reading checked, Seeds, m03 lessons, common route: n/a (no DEM or terrain work).
- Judge on the card: no card. This is harness work, logged in ticket 08 "Install".
- Criteria linked: there is no map JSON yet; the criteria are the tests in try 4.
- Page hash: `ticket.py` doesn't exist yet, so this page is saved in `.claude/go-ahead/`.

## Change (2026-12-10): "no thanks" fires the reject

Approved by the author's "B" to the question that described it ("yes, but i want to make sure when i say things like no thanks, it firres the command").

- **Method:** a new UserPromptSubmit hook, `rule-decline.cjs`, registered with rule-gate (PGen and the 3 Unity projects). `rule-gate` records the session id in each queue entry. When the author's whole message is a decline phrase (no / no thanks / no thank you / nope / don't add it / leave it out / reject it, with or without punctuation) and exactly one rule queued by this session is pending, the hook runs `rule-apply reject <n> "author: <message>"` before Claude replies, then tells Claude to confirm it in one line. With 2+ pending: no reject; Claude is told to ask which one. Other wordings do nothing.
- **Hypothesis:** a fixed-phrase decline always rejects the session's single pending rule and nothing else. It's wrong if a non-decline message rejects something, or a rule from another session is touched.
- **Tries:** one; new tests: each phrase fires; "nah, skip that" and "no thanks, but shorter" don't; other session's entry untouched; 2 pending → no reject; malformed input passes.
- **Try this:** in a new PGen session, ask it to add a line to CLAUDE.md, then answer "no thanks". It should say rule #n was rejected; `rule-apply list` should show no pending changes.
- **Weak (accepted):** "no thanks" answering a different question in the same turn still rejects the rule (kept in rejected/, recoverable by hand).
