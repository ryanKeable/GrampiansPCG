# Go-ahead: habit carriers from the M04 review

**Your words:** "how do we modify the habits for future sessions?" · "A"

**What gets built:** an editor lock (a second session's editor calls are refused while another holds it); `wait_idle.py`, which waits until the editor's terrain builds go quiet before play or read-back; the go-ahead page check gains two facts ("proven" needs "tested at", and a Tries line for the whole goal); one CLAUDE.md line, "say before skipping a recipe step", for you to apply.

**Who judges:** a check: each hook's tests, the full hook suite, and `wait_idle.py` on a saved log. Try this: open a second session and ask it for an editor action; it should be refused.

**Not touched:** CLAUDE.md (you apply the line), the two hooks already built, any Unreal asset. Weak point: subagents share their session's lock.

**Tries:** 2 for the goal (the card's count, added after review 1).

**Detail:** `Resources/Docs/Kanban/backlog-habit-carriers-2026-12-14.md`, "Plan detail".

**Answer:** yes, no or change.
