# Go-ahead: taste screen gate (before ticket 22)

Card: `Resources/Docs/Kanban/backlog-taste-screen-gate-2026-12-11.md`

1. **Your words:** "I want the agent to be able to check against my taste before presenting to catch anything obvious" … "Rules are also often not read so how do we make sure the skill is used?" … "Do it before 22". On skips: "Skip with my words".

2. **Method:** the usual pattern is CI's required status check. A system the author of the change can't fake writes a pass or fail, and the merge checks for it. Here:
   - **Record (new hook, `review-record.cjs`, after the Agent tool runs):** when a `reviewer` subagent returns, the hook writes `~/.claude/review-records/<id>.json` with the time, session, folder, a hash of the brief, whether the brief held the taste record (and whether the screen was on), and the verdict line. It tells the session the id. Agents can't Edit or Write that folder.
   - **Gate (`verified-gate.cjs`):** a `judge: author` card can move to `ready-to-test` only if (a) `review: <id>` names a record with "no fault found", with the taste record in its brief when the project names a taste file (PGen does, in `.claude/go-ahead.md`), and not already used by another card; or (b) `skipped:` quotes words you typed in this session. Other cards keep today's rule.
   - **claim-review skill:** one line in step 4: put the record id in the card's `review:` line.

3. **Hypothesis:** an agent can no longer show you a visible card without a real, taste-armed review or your own words to skip it. It is wrong if any of these passes the gate in a test: a fake `review: done`, a record without taste, a send-back record, a reused record, a skip quoting words you didn't type.

4. **Tries:** 2. Try 1 starts with a probe: does the hook really receive the reviewer's brief and verdict? If not, stop and report; no workaround. Each try adds new tests that fail on today's hook.

5. **Who judges:** you. Try this: in chat I will set a test card to `ready-to-test` with `review: done` (you'll see the refusal), then with a real review id (it goes through), then a skip quoting your words. The hook tests are the check for the rest.

6. **`level:`** Engineer. Commits are local, never pushed.

7. **Out of scope:** `taste.md`, `brief.py`, other hooks, the `ticket.py` card, ticket 22. Shell writes (as for every gate; the ticket 18 card). A record isn't tied to the card's content, only used once.

8. **Looks open?** n/a.

9. **Reviews:** one `claim-review` of the build, on sonnet. It is also the first real record the new hook writes, which is part of the proof.

10. **Code build:**
   - One builder (this session) owns `~/.claude/hooks/review-record.cjs`, `verified-gate.cjs`, their tests, `~/.claude/skills/claim-review/SKILL.md` step 4, and one hook entry in `~/.claude/settings.json` (global, so records work in every project). The project `.claude/settings.json` holds another session's uncommitted change and isn't touched.
   - Ponytail: off for this effort (map Notes); switch on?
   - No subagent builders.

**Project lines:** judge on the card: `judge: author` (done). Seeds, DEM reading, m03 lessons, common route: n/a. Taste file: this build is what makes it bite. Page hash: `ticket.py` isn't built.
