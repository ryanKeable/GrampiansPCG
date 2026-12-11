# Go-ahead: install 08's harness (2026-12-10)

Author's ask: "run 08 and install the harness". Source: `C:\clean-review-08\out\08-harness.md` "How each global piece takes effect"; Q1 "All at once".

**Backup taken:** `C:\Users\minion\.claude\backups\pre-08-2026-12-10\` (settings, CLAUDE.md, the three process docs, hooks, skills, `.claude.json`, PGen settings and memory; 411 files). Rollback = one script that copies it back (written in step 1).

## Method

Build every new piece in a staging folder (`~/.claude/staging-08/`), test each hook on recorded tool-call payloads (should fire / should pass), a fresh reviewer tries to break the hook tests, then swap in, in 08's order. Nothing live changes until the swap. The common route: Claude Code hooks are small node scripts reading the tool call as JSON on stdin; that's what the current ones are, so the new ones follow the same shape.

Split: (A) hooks + tests, one sonnet builder; (B) global skills, `reviewer` agent and their scripts, one sonnet builder; (C) config, CLAUDE.md, deletions and moves, this session. A and B touch disjoint folders; C waits for both.

## What changes, in install order

| # | Change | Where |
|---|---|---|
| 1 | **Delete 10 hooks:** image guard, `Owns:` brief, model nudge, parallel guard, rules-guard, session-age, GitNexus hook, prompt re-inject (G40), `clean-audit` trigger, retired v1 | `~/.claude/settings.json`; scripts moved to `~/.claude/hooks/_retired/` |
| 2 | **Delete GitNexus:** MCP entry, 6 `gitnexus-*` skills | `~/.claude.json`, `~/.claude/skills/` |
| 3 | **Delete output style** (Explanatory) | settings |
| 4 | **Move Unity pieces** (4 hooks, Unity skills, Unity pointer) to the three Unity projects with sessions: ExploreAndDefend, overworld-atlas-unity, IncrementalFogOfWar | their `.claude/settings.json`, `.claude/skills/`, CLAUDE.md |
| 5 | **Move other unused skills** out of global: Blender set, `milestone-build-loop`, `prototype-fast`, `graphify` | `~/.claude/skills-moved/` (installed per project when a project needs them) |
| 6 | **Retire** ORCHESTRATION.md and PROTOTYPE-PROCESS.md (their kept parts are now in `go-ahead`) | moved to the backup folder |
| 7 | **New global CLAUDE.md**, 19 lines (from 37), exactly `08-global-CLAUDE.md` | `~/.claude/CLAUDE.md` |
| 8 | **Ponytail off by default** (`lite` → `off`); PGen's local "ponytail off" removed so a build can switch it on | settings `env`; PGen `settings.local.json` |
| 9 | **Auto-mode:** drop the `.uasset` soft-deny line (asset rule moves to PGen's deny rule); keep force-push | settings |
| 10 | **Hooks, new or narrowed:** git guard (narrowed + no `--no-verify`, no amend after push), prompt check (D13, classify-then-check, ≥12 words), no "(Recommended)" label | `~/.claude/hooks/` + settings |
| 11 | **Global skills + agent (every project):** `go-ahead` (generic: goal in your words, method and usual route, hypothesis, tries and the stall stop, who judges with a "Try this:" line, out of scope, files per builder, Ponytail on/off), `claim-review`, `brief-check`, `rule-carrier`, `close-check`, `new-session` (rewritten), `new-project-kickoff`; `reviewer` agent (read-only, `omitClaudeMd`) | `~/.claude/skills/`, `~/.claude/agents/` |
| 11b | **PGen's extra go-ahead lines (optional per project):** DEM reading check, `judge:` on the card, the four Seeds, m03-lessons check. `go-ahead` adds them only where the file exists; a prototype project needs none | PGen `.claude/go-ahead.md` |
| 12 | **PGen asset rule:** settings `deny` on `.uasset/.umap/.ubulk/.uexp` edits replaces the asset-guard hook; snapshot hook stays | PGen `.claude/settings.json` |
| 13 | **`terrain-measures`** (Q2 "Install now"): Part B's adapted draft, as is | PGen `.claude/skills/` |
| 14 | **Last: `rule-gate`, `push-ask`, `verified-gate`** + `rule-apply` script (your `! rule-apply n`) | `~/.claude/hooks/` + settings |

After 14, Claude can't edit any CLAUDE.md; changes queue for `rule-carrier`.

## Tries, judge, out of scope

- **Tries:** 2 per hook against its test payloads; a hook still failing after 2 is left out and listed, the rest go in.
- **Judge:** checks for the hooks (test payloads, reviewer). **You** for the result: open a fresh session in PGen and in a plain folder. Try this: check `/hooks` lists 7 hooks, ask Claude to edit CLAUDE.md (should be refused with "! rule-apply"), ask it to `git push` (should ask you).
- **Out of scope (go on the board as cards, per 08):** `ticket.py`, run and render scripts, pre-commit, PGen project CLAUDE.md rewrite, memory pruning (17 of 18 notes), `claimed-pass`, STATUS.md writer, trials P12 and P13.
- **Trials end** at the next milestone close (backstop 2027-03-09).
