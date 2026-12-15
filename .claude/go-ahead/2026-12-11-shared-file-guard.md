# Go-ahead: shared-file guard (hook)

**Your words:** "enforce" (rule-carrier, 2026-12-11), for: before committing a file another session may share, check it for uncommitted changes this session didn't make; ask before committing them.

**Method.** The usual fix is one working tree per session (git worktrees); rule-carrier ruled it out because the editor session needs an exception. Route: a global hook that checks results, not commands (the lesson of the gate reviews: shell parsing failed 4 times). Before and after each Edit, Write, Bash and PowerShell call, it notes the hashes of the repo's uncommitted files.
- A file this session changes for the first time is **shared** if it already had uncommitted changes before that call.
- A file this session changed is also **shared** if it changes between this session's calls.
- On a command containing `git commit`, if a shared file is staged or named in the command, the hook **asks**: "`<file>` has changes this session didn't make. Review `git diff <file>`; commit by path only what is yours, or leave it for its owner."

**Hypothesis.** Replaying today's case (another writer's lines in `map.md` before my edit) makes the hook ask. A commit of files only this session touched passes silently. Shown wrong if either fails, or if the hook adds more than about 0.3 s per tool call in PGen (it runs `git status` on every call).

**Tries:** 2. Try 1: unit tests with two simulated sessions in a temporary repo (today's case, a change between calls, a clean own-file commit, a commit not touching the shared file). Try 2 adds the timing in PGen (246 uncommitted files) and a replay over this session's transcript. Two tries with nothing new: stop.

**Who judges:** a check (`judge: check`): the tests and the timing, then claim-review. `Try this:` in a second terminal, edit a file this session also edits; then ask this session to commit it: it should ask instead of committing.

**`level:`** Engineer. Global files in `~/.claude/`, plus registration in global settings.

**Out of scope:** ticket 18's restores of rule files and card status (that card may reuse the snapshot code later); worktrees; existing hooks.

**Looks open?** No.

**Reviews:** claim-review after try 1 or 2, because the gates' reviews found false blocks the builder missed.

**Code build**
- One builder (this session): `~/.claude/hooks/shared-file-guard.cjs`, its test in `~/.claude/hooks/tests/`, and the hook entries in `~/.claude/settings.json`.
- Ponytail: on, switch off?
- No repo commit needed (the files are global); the go-ahead page and the map line are committed by path.

**Project**
- Judge on the card: `judge: check`. Criteria link to the named tests. No DEM, no Seeds.
