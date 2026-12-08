# Clean review environment

Type: task
Status: open
Blocked by: none

## Question

Set up a session that is outside the harness, and record what still loads.

1. Turn Ponytail off for this effort (author, 2026-12-08: "remove ponytail for now"; it biases planning toward "not needed").
2. Try, in this order: (a) `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; claude`, started in a folder outside any repo, after one `/login`; (b) `claude --bare` (needs an API key); (c) a normal session with every rule framed as "a claim under test" and the remaining bias written on each verdict.
3. Check that no parent folder of the working folder holds a CLAUDE.md. Copy in only the files under review, as material, not instructions.
4. Record what loaded: `/memory`, `/hooks`, output style, plugins, skills listing.
5. The clean session's first job: critique this map's ticket questions (02-10) for status-quo bias. They were charted from inside the harness. Record its edits under ## Answer.

HITL: the author runs `/login` and starts the session.
