# Clean vs harness test

Type: task
Status: open
Blocked by: 01
Blocks: 05, 10

## Question

Does the full harness beat a plain session on build work? Run the same task twice with the same budget: once with the full harness, once in the clean environment. The author judges the two results blind.

- **Task: a form that already passed**, not form 6. The engine is known to manage it, so a difference between the arms comes from the harness, not the engine (author's concern, 2026-12-08: form 6 may fail because the engine is set up wrong). Default: form 5's NE hill (ruling 34, f5_try7, commit `9d5747e`). Both arms start from its parent `ac7b79a`.
- **Harness arm:** the repo as it is, every hook, rule and skill on.
- **Clean arm:** `CLAUDE_CONFIG_DIR=C:\claude-clean`, started from a plain terminal, in a separate clone checked out at `ac7b79a`. Rename the clone's `CLAUDE.md` and remove `.claude/` so nothing loads. It gets one paragraph of goal and the C3 picture.
- **No peeking:** neither arm reads git history after `ac7b79a`, nor form 5's Handoff or Kanban notes. In the clone, delete the later refs.
- **Same budget:** one session per arm and the same usage cap (decided here; the author can overrule).
- **Judging:** the author sees both results as X and Y, assigned by coin flip, and picks the better one or calls a tie. The key is written here only after the pick.
- **Recorded per arm:** time taken, stalls, and rule- or hook-caused denies.
- **What the result means for 05 and 10:** a clean arm that ties or wins means harness elements lose any default claim to stay. A clear harness win credits the elements that fired.

Complements ticket 12, which tests the harness's effect on review work; this ticket tests it on build work. Proposed in 01's critique (Map §Missing tickets 1); added by the author 2026-12-08.

- 2026-12-08 (from 13's closing): The author judges both arms' results.
