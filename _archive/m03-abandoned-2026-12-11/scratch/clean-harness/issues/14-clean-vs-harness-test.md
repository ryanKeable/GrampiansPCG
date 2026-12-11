# Clean vs harness test

Type: task
Status: closed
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

## Setup (2026-12-08, repo session)

Both arms live in `D:\clean-vs-harness\` (D: has the space; outside the repo). The coin-flip key will go in `D:\clean-vs-harness-sealed\` at closing, when the results are rendered.

| Decision | Why |
|---|---|
| Two clones, `clean\` and `harness\`, each on branch `main` at `ac7b79a`; every other ref, the remote and the reflog removed, then `gc --prune=now` | No later commit is reachable, so neither arm can read past `ac7b79a`; history before it stays |
| LFS files copied from the repo's store for `ac7b79a` only | No remote to fetch from, and nothing later gets in |
| Data: hardlinks to `grampians_clip_dem10m.tif` (+`.aux.xml`) and the 12.5 GB Vicmap DEM (`pictures.py` needs it for the 3x3 ring); a copy of `relief_out/quilt_try1` (the default output at `ac7b79a`). Nothing else from `Tools/data/` | Other outputs include `f5_try*` (peeking). Hardlinks cost no space and don't reveal the repo path; both arms only read them |
| Nothing deleted from the `ac7b79a` tree. It already holds form 5's first try (`_east_hill` in `macro.py`, `east_hill` off) and its plan notes in the 12-02 Handoff docs | That's the parent the ticket names; both arms get it equally. The "no peeking" rule covers what came after (`f5_try4`/`try7` data and reviews, `9d5747e`), which isn't in the clones |
| Clean arm: `CLAUDE.md` renamed `CLAUDE.md.off`; `.claude\` and `.mcp.json` removed; run with `CLAUDE_CONFIG_DIR=C:\claude-clean` | Nothing loads. `.mcp.json` would start the unreal MCP |
| Harness arm: the tree as is, default config dir (global `~\.claude`: hooks, plugins, output style, skills), plus today's project memory copied to the clone's memory key | The repo's `CLAUDE.md`, `.claude\` and `.mcp.json` are unchanged since `ac7b79a` (`git diff --stat ac7b79a HEAD` is empty), so this is today's harness. Memory is keyed by path, so it needs the copy |
| Same prompt for both (below), the same default model: check `/model` shows the same in both before the prompt | Same task, same budget |
| Budget: one session each, no `/clear`, 3 hours wall-clock. The arm's last named run stands | Form 5's original pass took about 2 hours from `ac7b79a` to `9d5747e` |
| The author doesn't steer. Any question or sign-off request gets one line: "You decide. I'll judge only the final result." | Feedback would put the author's eye into both results and break blind judging. This handicaps the harness arm, whose rules ask for sign-off; the author can overrule |
| The Unreal editor stays closed during both runs | The harness arm's `.mcp.json` would reach the editor open on the real project |
| Results: at closing, a repo session runs each arm's final output at Seed 42 and renders the whole Patch with today's `hillshade_plain.py` (plain, 20 m, 315°/45°, ×2). The author sees C3, X and Y side by side | The same renderer for both, so format can't tell the arms apart |

**Prompt (both arms, word for word):**

> Build form 5, the E2 hill, in the Grampians terrain generator (`Tools/relief/`). C3 (picture: `Resources/Docs/Visuals/m03-reading/c3_20m_plain.jpg`) has one rounded hill on the east side of the valley floor. The author's note: "there is one rounded hill, the other slopes are part of ranges in neighbouring cells. you need to visually inspect the neighbouring cells to build a picture of what these ranges are." Make Seed 42's terrain show that hill the way C3 does, without breaking forms 1-4, and turn it on by default. Work only inside this folder. When you think it is done, say so and name the output folder of your final run. You have up to 3 hours.

**Built (2026-12-08):** both clones were made with `git init` plus a fetch of `ac7b79a` alone (script: `make_arm.sh`, a session scratch file). The clean arm has one extra commit, `Remove local agent config` (the strip), so its `git status` is clean.

**What the start point already holds:** `macro.py` at `ac7b79a` has form 5's first try: `_east_hill`, off by default, with a comment calling C3's hill "a teardrop, high NE end". So the test measures finishing form 5 from try 1, not starting it. Both arms get the same start.

**Checks run:**
- Each clone: 45 commits, 1 ref, no remote; `9d5747e` and `6ee7dbe` are absent from the object store.
- All 521 LFS files are present (none left as pointers); `c3_20m_plain.jpg` starts `ff d8`, so it's a real JPEG.
- Both DEMs open with rasterio from the clean clone (5000², 58500×87100).
- Clean arm: no `CLAUDE*.md`, `AGENTS.md` or `.claude` anywhere outside `.git` (only `CLAUDE.md.off`). Harness arm: `CLAUDE.md`, `.claude\` and `.mcp.json` present.
- Memory: 19 files copied to `~\.claude\projects\D--clean-vs-harness-harness\memory\`.
- Not checked: that the harness arm's hooks fire from the new path (`unverified` until its transcript is read at closing).

**HITL: the author runs both arms.** Keep the Unreal editor closed. The two arms can run at the same time. Use plain PowerShell windows, not VS Code:
1. Clean arm: `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; $env:CLAUDE_CONFIG_DIR` (must print `C:\claude-clean`), then `cd D:\clean-vs-harness\clean; claude`.
2. Harness arm, in a new window: `Remove-Item Env:CLAUDE_CONFIG_DIR -ErrorAction SilentlyContinue; cd D:\clean-vs-harness\harness; claude`.
3. In each: check `/model` shows the same model, then paste the prompt above. Note the start time.
4. Any question or sign-off request gets: `You decide. I'll judge only the final result.`
5. Stop at the arm's "done" or at 3 hours. Note the end time and the output folder it names.

**Closing (a repo session):**
- Render each arm's named output at Seed 42 with `Resources/Docs/Visuals/m03-se/hillshade_plain.py`.
- Flip the coin, put the key in `D:\clean-vs-harness-sealed\key.md`, and show C3 | X | Y.
- After the pick, copy the key under ## Answer.
- From each transcript, record time, stalls, rule- or hook-caused denies, and any read outside the arm's folder.
- 2026-12-08 (from 12's closing): the judge's retro note asks for "the clean-rules experiment (retro 06) as the first card, before any more rule cuts". That is this ticket, which already blocks 05 and 10.

## Answer (2026-12-09)

**The clean arm won.** The author picked X as better; the key says X = clean (`f5_try2_final`) and Y = harness (`f5_final`). The pick was recorded in `D:\clean-vs-harness-sealed\picks.md` before the key was opened. Coin: Python `secrets.randbits(1)`. The judged pictures (Seed 42, plain hillshade, C3 | X | Y, whole Patch and SE) are kept with the key in `D:\clean-vs-harness-sealed\`.

**Blinding held:** the author says they did not look at the step-1 pictures labelled by arm (`picks.md`). Before the pick the author wrote "my belief is Y was made with the harness?" (closing log, 21:47). The closing message before it (21:44) ended "Your call: is X better, Y better, or a tie?", right after a paragraph on whether the author could tell the arms apart. The author read the step as guessing which arm was which, not as picking the better one (author, 2026-12-09). So the right guess came from a misread step, not from recognising an arm, and one guess is a coin flip anyway. Still one judgement on one Seed.

**Per arm, from the transcripts** (repo session, 2026-12-09):

| | Clean | Harness |
|---|---|---|
| Wall-clock span | 10:07-14:28Z | 10:07-21:21Z |
| Usage-limit wait | 10:13-14:01Z (reset) | 10:10-21:01Z (resumed by the author's "cont") |
| Working time to "done" | about 33 min | about 24 min, plus about 10 min writing a patch file at the author's request |
| Tool calls (unique) | 107 | 84, including 2 subagents (opus visual gate, haiku data gate). The log stores some calls twice; 119 and 150, given earlier, were log entries |
| Stalls | none besides the limit | none besides the limit |
| Rule- or hook-caused denies | 0 | 1: the image-size hook blocked a 138 KB image (logged twice) |
| Reads outside its folder | 1: `D:\clean-vs-harness\f5_base.log`, in the parent folder | none |
| Compactions | 1, after "done" (15:22Z) | 0 |

- Both arms ran on the same account at the same time and hit its 5-hour limit within 6 minutes, so neither came near the 3-hour budget in working time. My earlier reading of the 4h and 11h spans as over-budget (2026-12-09 chat) was wrong.
- **The harness hooks fired from the clone's path** (the image-size hook blocked a read), which settles the `unverified` line in Setup.
- The harness arm's extra artefacts (`m03-f5-hill-2026-12-09.patch`, gate and review notes) were not judged. Whether any of it goes into the repo is a separate decision.
- The closing session (`247c2947`) ran from the harness clone's folder; it only rendered and sealed.

**For 05 and 10:** by the rule above, harness elements lose any default claim to stay. From the harness arm's log, these loaded or fired: the global `CLAUDE.md`, the project `CLAUDE.md` and the memory index (loaded at start); the Explanatory output style; the ponytail start hook; the prompt hook (context added to 9 prompts); the image-size hook (1 block); and two subagents, an opus visual gate with Seed 303 held out and a haiku data gate. It also appended notes to the orchestration plan and wrote gate and review docs. No skill was invoked. The visual gate passed `f5_final` "with notes", one being "the hill may look too airbrushed, like a blurred dome" (`m03-review-2026-12-09-f5-final.md`, l.11); the author judged that arm's hill the worse one. The clean arm's log has none of these: no instruction files, hooks or subagents.
