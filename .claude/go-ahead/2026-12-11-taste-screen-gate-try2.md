# Go-ahead: taste screen gate, try 2 (read the reviewer's own transcript)

Card: `Resources/Docs/Kanban/backlog-taste-screen-gate-2026-12-11.md` (reopened by the author, 2026-12-11). Try 1's page: `2026-12-11-taste-screen-gate.md`; its record hook can't work (the hook fires at launch, before the verdict).

1. **Your words:** "I want the agent to be able to check against my taste before presenting to catch anything obvious" … "Rules are also often not read so how do we make sure the skill is used?" … "Do it before 22".

2. **Method:** the usual pattern is CI's required status check: a system the change's author can't fake writes pass or fail, and the merge reads it. Here the system is Claude Code itself, which writes every subagent's transcript (`<session>/subagents/agent-<id>.jsonl` and `.meta.json`).
   - **Checked today on 35 real runs:** each transcript holds `agentType`, `finished`, the reviewer's reads (the "Taste record (the author's past rulings, verbatim)" section that `brief.py --taste` adds shows up there) and the verdict (the `SubagentHandback` message). Two runs have taste + "no fault found", several have taste + send-back, several have no taste.
   - **Gate (`verified-gate.cjs`):** a `judge: author` card moves to `ready-to-test` only if
     (a) `review: agent-<id>` names a run in **this session** that is a `reviewer`, finished, whose verdict starts "no fault found", whose reads include the taste section (when the project names a taste file), and whose id is on no other card; or
     (b) `skipped:` quotes at least 5 words you typed in this session (read from the session's own transcript).
     Other cards keep today's rule. The gate also refuses Edit/Write into `~/.claude/projects/**/subagents/`.
   - **claim-review skill, step 4:** one line: put `review: agent-<id>` on the card.

3. **Hypothesis:** an agent can't show you a visible card without a real, taste-armed, passing review or your own words. Wrong if any of these passes in a test: `review: done`; a no-taste run; a send-back run; an unfinished run; a non-reviewer run; a run from another session; an id already on another card; a skip quoting words you didn't type; a Write that fakes a transcript.

4. **Tries:** 2. Try 2 checks: tests on copies of the real transcripts above (new: real data, not made-up input), each failing on today's hook. Try 3, if needed, adds the live demo as its new check. Two tries with nothing new: stop.

5. **Who judges:** you. `Try this:` in chat I set a test card to `ready-to-test` with `review: done` (you see the refusal), then with a send-back run's id (refused), then with a real passing taste review (it goes through), then `skipped:` quoting your words (goes through).

6. **`level:`** Engineer. Local commits, never pushed.

7. **Out of scope:** `taste.md`, `brief.py`, other hooks, `~/.claude/staging-08/`, the `ticket.py` card, ticket 22. Still open, said plainly: shell writes (as for every gate; the ticket 18 card); a hand-written brief that copies the taste heading passes; a run isn't tied to the card's content, only used once.

8. **Looks open?** n/a.

9. **Reviews:** one `claim-review` of the build, on sonnet. Its own run id is what moves this card, so the review is also the first live use.

10. **Code build:**
   - One builder (this session) owns `~/.claude/hooks/verified-gate.cjs`, `~/.claude/hooks/tests/verified-gate.test.cjs`, a fixtures folder `~/.claude/hooks/tests/fixtures/subagents/`, and step 4 of `~/.claude/skills/claim-review/SKILL.md`. No settings change (the gate is already registered).
   - Ponytail: off for this effort (as try 1); switch on?
   - No subagent builders.

**Project lines:** judge on the card: `judge: author` (already). Reading checked, Seeds, m03 lessons, common route: n/a (no terrain). Criteria linked: no map JSON for harness work; each criterion is a named hook test. Taste file: this build is what makes it bite. Page hash: `tools/ticket.py` isn't built.
