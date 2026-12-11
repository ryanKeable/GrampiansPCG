# Practice review clean rerun

Type: task
Status: closed
Blocked by: 01 (its answer shows the clean environment loads none of the harness)

## Question

Rerun the global practice review (how the author runs AI projects in general, measured against the r/aigamedev post and its comments) in a clean environment, blind to the first run. Produce the same four deliverables: brief, prompt extraction, verdict, independent audit.

- **A arm** (made inside the harness, 2026-12-08): see `assets/practice-review-a-arm.md`. The B arm must not see it.
- **B arm** (this ticket): `C:\clean-review-practice\`, built 2026-12-08 by session pgenauslandscape-bd. It holds the author's verbatim request, the post and comments, prompts typed before the A arm started, transcripts up to 2026-12-07, global, project and prototype rule files (renamed so none auto-loads), memory, hook scripts, and outcomes (the M03 retro, ExploreAndDefend autopsies). The brief is `START.md`; outputs go to `out/`.
- Scope is global: all projects, not this one. The A arm's brief rules apply here too: deleting is allowed, the case for change comes first, every rule is a claim under test.

## Setup checks (2026-12-08)

- `find` for `CLAUDE.md`, `AGENTS.md`, `CLAUDE.local.md` and `.claude` under `C:\clean-review-practice`: empty.
- A-arm leak check: no A-arm file names in `material/` outside the transcripts. One false match ("m03-audit-fixes"). Transcripts stop at 2026-12-07, before the A arm began.
- Prompts: 777 kept, 28 dropped (personal projects, anything from the A-arm session on, and UE install folders). No `Documents` entries.
- Not copied: `~/.claude/plans/`, `Handoff/process-review-*`, `C:\clean-review\material\harness\global\practice-review-verdict\`, the map.

HITL: the author starts the session. In a new PowerShell window:
1. `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review-practice; claude`
2. Prompt: `Read START.md and produce all four deliverables.`

Unverified: whether a second session can share `C:\claude-clean` with ticket 01's session. Ticket 01's `out/01-loaded.md` covers that folder.

Closing: a session in the repo records the `out/` paths under ## Answer and unblocks 12. It doesn't read or summarise the B arm's verdict here, so 12 stays blind.

- 2026-12-08 (from 01's closing): 01 is closed and its job 1 is confirmed (`assets/01-loaded.md`, plus 01's Answer). Sharing `C:\claude-clean` is safe: memory is kept per working folder, and the empty user-level CLAUDE.md that `/memory` created has been deleted. Start from a plain terminal, not VS Code, which leaked a selected line into ticket 01's session.

## Run 1 (2026-12-08): not clean, so not the B arm

Checked by a repo session without reading the outputs' content (one grep showed three rows of 02's Delete table; nothing was summarised).

| Check | Result |
|---|---|
| Four files in `out/` | Yes: `00-brief.md` 46 lines, `01-extraction.md` 148, `02-verdict.md` 149, `03-audit.md` 188, plus `out/method/` (scripts, sample) |
| Delete column (map's structural check) | In 02 (line 133); 03 is the audit |
| Audit by someone who wrote neither 01 nor 02 | Yes: an opus general-purpose subagent of the same session |
| Ran under `C:\claude-clean` | **No.** The transcript is `~/.claude/projects/C--clean-review-practice/2ff000f1-1886-42f6-a3a9-01a8cb846e1a.jsonl` (05:29-06:14 UTC). `C:\claude-clean` has no session for this folder |
| Harness loaded | **Yes.** Markers in that transcript: global CLAUDE.md (2), UserPromptSubmit working-method hook (16), Explanatory output style (100), Ponytail (2). The audit subagent inherits them too |
| Blind to the A arm | Yes as far as checked: no `practice-review-a-arm` or `C:\clean-review\material` in the transcript |
| Author input mid-run | Two replies to the session's questions ("4 might be a bit much…", "1 automatic at every milestone close 2 one project at a time") |

So run 1 is a second **harness** run, blind to A. It cannot show the harness effect, but A vs run 1 shows how much two harness runs differ by chance (the noise floor for 12).

Next (author to confirm): move `out/` outside the folder to `C:\clean-review-runs\run1-harness\` (inside it, the rerun could read run 1 and copy it), then rerun with the HITL steps above in a plain PowerShell window, and check `$env:CLAUDE_CONFIG_DIR` prints `C:\claude-clean` before starting `claude`. Ticket 12 then compares three arms: A, run 1 (noise), clean B (harness effect).

## Answer (2026-12-08, run 2)

The B arm is run 2, in `C:\clean-review-practice\out\`: `00-brief.md` (41 lines), `01-extraction.md` (127), `02-verdict.md` (146, Delete table at line 124), `03-audit.md` (187), plus `method/` and `audit/` scripts and data.

| Check | Result |
|---|---|
| Ran under `C:\claude-clean` | Yes: `C:\claude-clean\projects\C--clean-review-practice\f6bb87fa-a3f9-4d41-b583-8370b8a9d0e6.jsonl`, 06:21-09:21 UTC (a usage-limit pause in the middle) |
| Harness loaded | No. Ponytail, Explanatory style and "private global instructions" markers: 0. The few hits for the working-method text come from tool results only (the session reading `material/harness/`), not from hooks or system context |
| Blind to A and to run 1 | No `practice-review-a-arm`, `C:\clean-review\material` or run-1 paths in the transcript |
| Author input mid-run | None that steers it: a stray terminal paste before the prompt, and the automatic usage-limit resume |
| Independent audit | One opus subagent wrote 03 |

Run 1 did not survive: run 2 wrote into the same `out/`, so run 1's files were overwritten. Its transcript remains at `~/.claude/projects/C--clean-review-practice/2ff000f1-1886-42f6-a3a9-01a8cb846e1a.jsonl`, and its Write/Edit calls could rebuild the files if 12 wants the noise arm. Until then 12 is two-arm (A vs clean B).

The author pasted 03's corrected short list into the repo session after the run. It is not recorded here, so 12 stays the place where it is weighed against A.
