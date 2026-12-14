---
id: "m04-compare-in-editor-2026-12-14"
status: "backlog"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-14T00:00:00.000Z"
modified: "2026-12-14T00:00:00.000Z"
completedAt: null
labels: ["m04"]
judge: "author"
order: "a2"
---
# M04 - Patch Compare: real C3 and the Seeds in the editor

**Status: phase 1 (files only) built, in review.** Go-ahead approved 2026-12-14. Phase 2 (editor) waits for the terminal-dock session to commit its module.

## The author's words (2026-12-14)
"continue planning/building the seeds into Unreal. I want an import path for both the real c3 patch and the seeds in order to compare and contrast in the editor. This is the next milestone so write it up as such and grill me on what the process should be and what done looks like. if there are existing cards for this, lets audit them first"

## What it takes in
- **Real C3:** DEM rows 3600-4000, columns 2800-3200 of `Tools/data/grampians_clip_dem10m.tif`, 10 m cells, 304-913 m, north up (the same cut as M03N's `window(z, "C3")`).
- **The Seeds:** `Tools/c3patch/out/r2/seed_{42,101,202,303}.npy`, 400 x 400 float32 metres, 10 m cells, row 0 north. Closed by the author as "ready to import" on 2026-12-13 (`c3-valley-2026-12-12.md`).
- **Proven route** (verified 2026-11-19, `Resources/Docs/Plan.md`): 16-bit PNG through a Texture Patch modifier on a copy of `L_MeshTerrain_Basic`, over MCP, within 0.1 cm. Tracked scripts in `Tools/unreal/`; steps in the archived card `m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain` (reading it needs the author's yes).

## Audit of existing cards (2026-12-14)
| Card or file | State | What happens to it |
|---|---|---|
| `backlog-unreal-import-2026-12-11` | backlog; its goal names M03N's generator, which failed | **done 2026-12-14:** marked replaced, moved to `done/` |
| `.claude/go-ahead/2026-12-12-c3-into-unreal.md` | never approved; real C3 only | its method and check carry into this milestone's page; **done:** marked superseded |
| `c3-valley-2026-12-12` | verified (on the board, 2026-12-14) | input to this milestone |
| `m04-seeded-terrain-2026-11-11` | backlog; Shipping, baking, bounded edge | **done:** its blocker points here; renumbered M05 (M05-M11 became M06-M12) |
| `backlog-meshterrain-toolset-2026-11-12` | backlog | open points 2 (size without scaling the sample's 500 m tiles) and 3 (vertex spacing: now 10 m, was 20 m) are risks here; point 1 (a skill holding the recipe) is optional; point 4 is M04's; **done:** a note says so |
| `backlog-pcg-sample-unbuildable-2026-11-12` item 1 | backlog | answered by the copy-a-level route; **done:** a note says so |
| `Tools/unreal/*.py` | tracked, not run since copied | read the old engine's export format (`relief/contract.py`, archived) and paths; need a new exporter from `.npy` and the DEM |

Faults and clashes that touch this milestone:
- Another session is building an editor module, `Source/PGenAusLandscapeEditor/` (untracked, for the terminal dock card). This window would likely live in the same module, and only one agent may drive the editor at a time.
- CLAUDE.md points to the M03N card at its old path; it is now in `Kanban/done/`.

## Five parts (proposed; the grill settles each)
- **Goal:** an editor window that loads real C3 and one or two Seeds as Mesh Terrain, side by side in one level, to compare by eye; Seeds can be loaded by number, rerolled and saved as verified.
- **Done:** _to settle after the mock_ (`Resources/Docs/Visuals/m04-patch-compare-window-mock.svg`). The author's list: the window, a separate C3 toggle, import tools, a reroll button per slot, a Seed number input, save as verified.
- **Don't touch:** the generator's shapes (`Tools/c3patch/`; the window only calls it); Shipping and baking (M04's old goal); materials beyond what comparison needs; PCG scatter.
- **Proof:** _to settle._ Proposed: heights read back at 5 points per Patch within 0.1 cm; an editor screenshot per Patch beside its hillshade.
- **Where seen:** the 2026-11-19 spike (`Content/Spikes/HeightfieldImport`); the author's grayscale lineup `Tools/c3patch/out/r2/lineup_author_gray.png`.

## Grill log
- 2026-12-14, Q1 layout: "One level, in a row". All five 4x4 km Patches (C3, Seeds 42, 101, 202, 303) in one level, gaps between, a label over each. Weak point accepted: five Mesh Terrains in one level is untested.
- 2026-12-14, Q2 done (verbatim): "- Editor Window that supports loading c3 and 1-2 seeds to compare against / - loading c3 is a seperate toggle / - tools to support the import process / - reroll seed button for it's patch / - load specific seed input / - save seed as verified / i'd like to see a mock of the window first / there are several cards that look like they support this milestone so cleaning the cards up would be good".
  - Changes Q1: the row is now C3 plus one or two Seed slots, not all five.
  - Measured for the reroll button: the generator builds a Seed in 0.1 s after a 2.7 s load of the source DEM (Seed 7, `Tools/.venv`). The Unreal import time per Patch is not measured.
  - Mock drawn: `Resources/Docs/Visuals/m04-patch-compare-window-mock.svg` (render checked for overlaps and cut-off labels).
  - Cards cleaned (see the audit table).
- 2026-12-14, Q3 mock: "As drawn".
- 2026-12-14, Q4 proof: all four. (1) Walkthrough works: Show C3, Load 42 into A, Reroll B, Save B as verified, Same view on C3/A/B. (2) Check heights: 5 of 5 points within 0.1 cm on C3 and both slots. (3) Each Patch matches its flat hillshade: ridge west, high end north, no mirror, no edge step. (4) Same after restart: Seed 42 loaded twice gives identical ground; the verified list survives an editor restart.
- 2026-12-14, Q5 verified (verbatim): "1 number only, but if we cahnge the generator later we shoudl have a clear seeds button that triggers a confirmation on press foe safety". So: the verified list keeps the Seed number and date; a "Clear verified Seeds" button asks for confirmation before it empties the list. Weak point, accepted: nothing warns that the generator changed, so a listed Seed can quietly show different ground until the list is cleared.
- 2026-12-14, Q6 ground look: "Clay + toggle colours". Plain grey clay and a fixed low sun from the north-west by default; a window toggle turns on one shared height-colour ramp over all shown Patches.
- 2026-12-14, Q7 numbering: "New is M04, shift rest". Done: old M04-M11 renamed M05-M12 (file, id, label, title, blocker), with forward references updated in Plan.md, the Mesh Terrain toolset card and the tooling backlog. Left as written, being history: Journals, done cards, M01/M02 child cards, go-ahead pages, `Resources/ProjectBrief.md` (its milestone list still reads 04 Seeded runtime terrain), and the terminal-dock card (another session's).
- 2026-12-14, Q8 timing: "Files now, editor later". Work outside the editor (exporter, 2D checks, verified-list file) can start now; editor and module work waits until the terminal-dock session has committed `Source/PGenAusLandscapeEditor/`.
- 2026-12-14: go-ahead page written, `.claude/go-ahead/2026-12-14-m04-patch-compare.md`, waiting for the author's yes.
- 2026-12-14: the author: "this plan is too detailed for my consumption". Page cut to about 15 lines; the full text moved below under "Plan detail". Queued for `rule-carrier`: a length check on go-ahead pages (detail goes to the card).

## Plan detail (moved from the go-ahead page, 2026-12-14: the author found the page "too detailed for my consumption")


**Your words:** "continue planning/building the seeds into Unreal. I want an import path for both the real c3 patch and the seeds in order to compare and contrast in the editor." Settled in the grill (card `Resources/Docs/Kanban/m04-compare-in-editor-2026-12-14.md`, Q1-Q8): an editor window as in the mock `Resources/Docs/Visuals/m04-patch-compare-window-mock.svg` ("As drawn"), plus a "Clear verified Seeds" button that asks first.

**Method.**
- The usual way: real DEM goes into an engine as a 16-bit heightmap, and an editor tool is a docked tab.
- Import route: this project's proven one (verified 2026-11-19). A 16-bit PNG goes through a Texture Patch modifier on a copy of `L_MeshTerrain_Basic`, over MCP, and reads back within 0.1 cm. Your yes allows reading its archived card (`m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain`) and nothing else in the archive.
- Window: a C++ dock tab in the editor module, not a Blueprint widget. Why: it is text, so it can be reviewed and diffed, and clang-format checks it.
- Seeds: the window runs the existing Python generator (`Tools/.venv`, 0.1 s per Seed) to write a PNG, then imports that PNG. Weak point: the editor depends on the Python venv. Moving generation into C++ is later work (M05).
- **Phase 1, now (files only):**
  - `Tools/c3patch/export.py` writes C3 (cut from the DEM) or any Seed as a 16-bit PNG, a JSON (size, cells, lowest and highest height, height step, source, code commit) and a hillshade;
  - `Tools/c3patch/verified_seeds.json` holds the list (Seed number and date).
- **Phase 2, after the terminal-dock session commits its module:** the level `Content/PatchCompare/L_PatchCompare` holds three terrain spots in a row (C3, A, B; 1 km gaps), plain clay, a fixed low north-west sun and a height-colour toggle. The window's controls are those in the mock, plus Clear.

**Hypotheses.**
1. The proven route still works for a 4 km Patch at 10 m cells. Shown wrong if: the heights read back are more than 0.1 cm off the PNG's heights; the ground is mirrored or steps at an edge; or 10 m detail is lost. The 2026-11-19 test used 20 m cells. The toolset card's point 3 says the vertex spacing is untried.
2. Three Mesh Terrains can sit in one level and be re-imported one at a time.

Where your 0.1 cm criterion is weak: a 16-bit PNG over C3's 609 m range steps every 0.93 cm. So heights can match the PNG within 0.1 cm, but no closer than about 0.5 cm to the source file. The check measures both, and it passes on the PNG figure.

**Tries.** Phase 1: two. Phase 2: two, each bringing a new outside check (for example, screenshots laid over the hillshade). Then I stop, and a reviewer confirms any fresh restart.

**Who judges.** You (`judge: author`), using the four proofs from the grill.
- Try this (phase 1): open `Tools/c3patch/out/export/compare_2d.png`. It shows C3 and Seeds 42, 101, 202 and 303, each as its source hillshade beside its PNG's hillshade. Each pair should match: ridge west, high end north.
- Try this (phase 2): run the walkthrough (Show C3, Load 42 into A, Reroll B, Save B as verified, Same view on C3/A/B, Clear and confirm). Fly the row. Restart the editor, check the list, and load 42 again.
- Checks (named):
  - read back 5 points per Patch for C3 and all four shipped Seeds;
  - exporting Seed 42 twice gives byte-identical PNGs;
  - the verified list survives a restart.

**level:** Engineer. I work on this branch and don't commit unless asked.

**Out of scope:**
- the generator's shapes;
- Shipping and baking (M05);
- PCG and scatter;
- materials beyond clay and the height colours;
- the terminal dock's files;
- the archive, apart from the one card;
- `Resources/ProjectBrief.md`.

**Looks open?** No. The mock is "As drawn", and the ground look is "Clay + toggle colours".

**Reviews.**
- A fresh reviewer screens each visible pass before you see it. CLAUDE.md asks for this.
- A claim-review runs at each claimed pass, so the builder's word isn't the evidence.
- A brief-check runs before any builder brief.

**Code builds only:**
- Phase 1, one builder (this session): `Tools/c3patch/export.py` (new), `Tools/c3patch/verified_seeds.json` (new), `Tools/c3patch/out/export/` (new).
- Phase 2, one builder: `Source/PGenAusLandscapeEditor/Private/PatchCompare*` (new), `Content/PatchCompare/` (new), `Tools/unreal/` (rewritten for the new export). `PGenAusLandscapeEditor.Build.cs` is shared with the dock: I edit it only after the dock commits, and the change is shown in the diff.
- Ponytail: on, switch off?
- Builders don't commit. Briefs carry facts and say "report even if unfinished".

**Project lines (`.claude/go-ahead.md`):**
- **Reading checked:** C3 is DEM rows 3600-4000 and columns 2800-3200, north up. A fresh agent checked this on the DEM on 2026-12-13 (logged in `c3-valley-2026-12-12.md`). The exporter reuses that cut and doesn't change it.
- **Judge on the card:** `judge: author` is already on the card.
- **Criteria linked:** there is no map JSON, so every criterion is "no check".
- **Seeds:** all four shipped Seeds (42, 101, 202, 303) go through the 2D and height checks. The window shows two at a time.
- **Method objective:** this is not a form. It is the tool you grade the forms with, by eye, against C3.
- **Page hash:** `tools/ticket.py` doesn't exist, so there is no hash.


- 2026-12-14: the author approved the short page ("yes"). Phase 1 started.
- 2026-12-14: phase 1, try 1 built: `Tools/c3patch/export.py`, `verified_seeds.json` (empty), output in `Tools/c3patch/out/export/`.
  - `export.py check`: C3 and Seeds 42, 101, 202, 303 written as 16-bit PNGs (mode I;16, 400 x 400), each stretched from its own lowest to highest height. Read back, max error 0.35-0.46 cm, each within half its height step (0.71-0.93 cm steps). Hillshade of the read-back against the source r = 1.0000; against the read-back flipped north-south r = 0.11-0.30, so not mirrored.
  - The exported Seeds match the approved files `out/r2/seed_*.npy` within half a step (0.36-0.44 cm), so the generator still makes the ground the author closed.
  - Seed 42 exported twice: byte-identical PNG.
  - Verified list: `verify 42` added `{"seed": 42, "date": "2026-12-14"}`; `clear` without `--yes` refused (exit 2); `clear --yes` emptied it.
  - Lint: ruff format, ruff check and mypy clean (PIL has no type stubs here: `type: ignore[import-not-found]`, as the other modules do for rasterio and matplotlib).
  - Picture: `Tools/c3patch/out/export/compare_2d.png`, opened at 480 px: five columns, ridge on the west in every tile, top and bottom rows alike.
  - Claim-review launched (fresh `reviewer`, Sonnet). Brief built by `brief.py review` from `Tools/c3patch/`; then cut by hand to fit: the criteria section points to this card instead of quoting it, and one line names the related files (`c3patch.py`, `dem.py`, `out/r2/seed_*.npy`). No builder notes on results.
- 2026-12-14: claim-review of try 1: **send-back** (fresh `reviewer`, Sonnet). Reasons:
  1. nothing runs the verified list's add or clear;
  2. the export is not compared with the approved `out/r2/seed_*.npy`;
  3. only a north-south flip is tested, not an east-west mirror or a transpose;
  4. a flat Patch divides by zero unguarded.
  - What the author might rule the other way: the list is trivial JSON; the generator defines the Seeds; the same-array test is enough; a flat Patch can't occur.
- 2026-12-14: phase 1, try 2 (the last try for phase 1): `check` now tests all three turns (N-S flip, E-W mirror, transpose), compares each Seed with its approved `.npy` (within half a step), raises on a flat Patch, and runs a verified-list round trip on a scratch file (add, add again, refuse `clear`, `clear --yes`). All five Patches pass; the real list is left empty.
  - Each check broken on purpose and shown failing (a PNG flipped, mirrored or transposed; a Seed changed by 1 cm; a flat Patch; a clear that doesn't clear; a clear without `--yes` that clears): `Tools/c3patch/out/export/check_log.txt`; the script is in the session scratchpad (`sabotage.py`), not kept.
  - Not tested: that a Seed's row 0 is north in the generator itself. The Seeds are cut from the north-up DEM, and the author's eye on `compare_2d.png` is the check.
  - New claim-review launched (another fresh `reviewer`).
- 2026-12-14: claim-review of try 2: **send-back** (second fresh `reviewer`, Sonnet). Reasons:
  1. the "adds wrongly" break is never shown failing;
  2. the approved-Seed limit allows half a step plus 0.01 cm (for float32 storage), and no break near the edge (0.1-0.5 cm) is shown;
  3. breaks go straight into `assess()` and `check_verified()`, not through `export.py check`; a flat Patch inside `check` would end in a traceback, not a FAIL line; the break script is not in the repo;
  4. the card had no try 2 entry. The reviewer read the card before the entry was written, so this one is stale.
  - What the author might rule the other way: the slack is fair for float32; calling the checks directly is proof enough; a traceback is a fail (non-zero exit); the exact [42, 7] compare covers add.
  - Both phase 1 tries are used, so phase 1 stops here, by the page. The author decides: accept as is, allow a third try, or stop.
- 2026-12-14: the author, second time: "again, too much detail in the response, I want clear actionable items to make deicisons on". Queued for `rule-carrier` with the first one: a decision reply is the choice and its options only; the evidence stays on the card.
- 2026-12-14: the author: "accept phase 1 as is". Phase 1 closed with the three check gaps from the second send-back left open (add break unshown, near-edge Seed shift untested, flat Patch crashes inside `check`). Phase 2 waits for the editor module.
- 2026-12-14: rule-carrier, kept by the author: the decision-reply hook (`~/.claude/hooks/decision-length.cjs`) keeps its 10-line check; its fix message now names the confirmed shape (one result line; per decision a bold numbered heading, one or two plain sentences of context, one-line options; one reply example) instead of "in 3 lines". Test updated; 23/23 pass. The author: "this is about session responses, not plan pages".
- 2026-12-14: the author: "branch" (A: new branch) and "editor is now free too". Committed as `554e65e` on `m04-patch-compare`. Phase 2 started.
- 2026-12-14: phase 2, step 1 hypothesis (before any editor change): the proven recipe (archived card read, as the yes allowed) puts C3 into a new level `/Game/PatchCompare/L_PatchCompare` at 10 m detail if the Texture Patch uses adaptive tessellation with a 10 m longest edge (`TessellationMode=Adaptive`, `MaximumEdgeLength=1000`; engine header `MeshPartitionTexturePatchModifier.h:504-530`). Layout: north = world +X, east = world +Y (Unreal's top view, not mirrored); the patch actor is turned 90° so PNG columns (west to east) run along +Y; the spike showed texture columns follow local +X and rows local +Y, and checked only that the texture matched itself, not compass directions. Coverage = 400 px x 10 m = 400 000 cm (the spike's edge-to-edge rule). Shown wrong if: any of 5 asymmetric points reads back more than 0.1 cm off the PNG's height; or a 10 m profile across C3's scarp is off by more than 30 cm RMS (tolerance set now: tessellation error 10 cm plus margin).
- 2026-12-14: step 1 stopped before any terrain change. `AssetTools.duplicate` copied `L_MeshTerrain_Basic` to `/Game/PatchCompare/L_PatchCompare` in memory only (nothing on disk). `load_level` refused: the open `/Temp/Untitled_1` (Unreal's open-world starter level, unsaved) had changes. The author closed it with File > Open Level, picked the new level, and the editor froze, then crashed: "Old world /Game/PatchCompare/L_PatchCompare not cleaned up by garbage collection while loading new map ... World Memory Leaks: 2 leaks" (`EditorServer.cpp:2544`, log 00:36:14). Cause, read from the log: my unsaved in-memory copy of the level clashed with loading the same level. The spike's recipe saves straight after duplicating; I skipped that step to avoid saving the author's Untitled level. Fix for the next attempt: save only the new level (`save_assets` with its path) straight after duplicating, then load it. Nothing was lost on disk; `Content/PatchCompare/` does not exist.
- 2026-12-14: step 1, try 1 (after the editor restart): level duplicated, saved at once (`save_assets` with its path only), then loaded; no crash. `Tools/unreal/patch_compare_place.py` stretched the 16 base tiles to X -2..2 km, Y -2..12 km (Z x0.01, flat), imported `T_Height_c3`, added `Patch_C3` (yaw 90, Z = 303.92 m, scale = 608.79 m, coverage 400 000 cm, adaptive tessellation, error 10 cm, longest edge 10 m). Readback (`Tools/unreal/patch_compare_readback_c3.py`): traces missed for the first ~3 minutes (collision builds late; the picture showed the ground), then hit:
  - 5 points: +9.67, +0.77, -2.99, +0.65, +1.93 cm. **Fails the 0.1 cm test.** Orientation is right: a turned or mirrored C3 would be tens of metres off.
  - 10 m profile, row 200, columns 40-140 (101 points over the scarp): RMS 14.3 cm, worst 41 cm. **Passes the 30 cm test.**
  - Cause, by reading the settings: adaptive tessellation stops at 10 cm error, so vertices don't sit on pixel centres. The spike's 0.1 cm came from a smooth test field.
- 2026-12-14: step 1, try 2 (the last for this step): tessellation error 10 cm -> 1 cm; new check: a top-down screenshot beside C3's hillshade.
- 2026-12-14: step 1, try 2 result: with tessellation error 1 cm the 5 points read +9.67, +0.74, -2.38, +0.58, +1.06 cm; profile RMS 13.7 cm, worst 41 cm. Almost no change, so tessellation error was not the cause.
  - Offset check (new): profiles every 2.5 m along row 200 (1 km) and column 200 (400 m) fitted against the PNG with bilinear sampling (`Tools/unreal/patch_compare_fit_offset.py`): best shift 0.00 px east, 0.01 px north; RMS 10.5 and 4.7 cm either way. So C3 sits exactly where it should; the cm-scale error is the terrain mesh smoothing the 10 m grid, worst on steep ground.
  - Screenshot check (new): top-down capture beside C3's hillshade, `Tools/c3patch/out/unreal/c3_topdown_vs_hillshade.jpg` (crop scale approximate: perspective camera; lighting differs). Ridge and dark scarp on the west, valley east, same order north to south. Not mirrored or turned.
  - **Step 1, by the page:** orientation, placement and 10 m detail pass; the 0.1 cm height test fails (cm-scale mesh error, up to 41 cm on cliffs). Both tries used: stopped for the author.
- 2026-12-14: the author asked for a first-person walker in C3 ("set up the first person character for me"). There is no MCP tool to add the First Person feature pack, so the walker was built over MCP: `/Game/PatchCompare/BP_PatchWalker` (Character; Tick polls W/A/S/D, mouse and Space; no input assets), `/Game/PatchCompare/GM_PatchWalk` (DefaultPawnClass = walker), set as the GameMode Override in `L_PatchCompare`'s World Settings, and `PlayerStart_C3Centre` at (0, 0, 391.2 m) facing west. BP compiled with warnings as errors: clean.
  - PIE check: "Game class is 'GM_PatchWalk_C'"; `BP_PatchWalker_C_0` spawned in MOVE_Walking. **Fault:** the Mesh Terrain is neither drawn nor solid in the play world. Moved to (0, 0, 450 m) the walker fell straight through C3; at (0, 3 km, 30 m) it fell through the base too. From 700 m up, looking west, the PIE view shows only sky and haze. The editor world still has C3 (trace at the origin: 390.0 m; viewport capture shows it).
  - Also found: two LevelInstance actors of `L_PatchCompare` inside itself (`LevelInstance_UAID_D45D64D0EE1E3F1E03_2100838599` and `..._401E03_1112696777`), added at 14:20 and 14:22 local with no MCP call in the log just before; MapCheck: "invalid world asset None.None". The "save all dirty" save for the PlayerStart saved them to disk too. Untested whether they cause the PIE fault.
  - Not tested: the keys and mouse look (no way to send input over MCP); the speed of the PIE terrain build (85 s on the first PIE start, about 2 s with the cache).
- 2026-12-14: the author: "A". Both LevelInstance actors removed over MCP and saved (their files under `__ExternalActors__/PatchCompare/L_PatchCompare/A/K2` and `B/8S` are gone). PIE again: the walker still falls through C3 from its PlayerStart (388.6 m -> 203.5 m in 5 s, MOVE_Falling). So the copies were not the cause; the PIE terrain fault stands.
- 2026-12-14: author spot check: Empty Actor at (179500, -169500) dropped with End reads Z 53166.586 cm, matching the trace read-back (53166.6) and 9.65 cm above the file (53156.94). End drops an Empty Actor by its pivot (now checked).
- 2026-12-14, author decision on step 1 (verbatim "A"): accept a 10 cm limit (50 cm on cliffs) in place of 0.1 cm for proof (2) Check heights; go on to the Seeds and the window. Options shown: A accept 10 cm (50 on cliffs), B one more try at 0.1 cm. Placement keeps tessellation error 10 cm (1 cm changed nothing).
- 2026-12-14: the author: "lets drop the walker in the default scene while it is open and test it". In the open unsaved `/Temp/Untitled_1` (the open-world starter, with a Landscape), GameMode Override set to `GM_PatchWalk` (not saved). PIE: the walker spawned at the starter's PlayerStart, MOVE_Walking, Z held at 90.1 cm for 4 s; the PIE view is at eye height over the floor, with the starter's hills behind. So the walker and game mode work; the fault is the Mesh Terrain in `L_PatchCompare`'s play world. Keys and mouse are left for the author to try.
- 2026-12-14: the author, after walking in the starter level: "its working fine". Walker signed off (keys, mouse, jump). Open: the Mesh Terrain missing from `L_PatchCompare`'s play world.
- 2026-12-14: paused by the author ("we need to pause this to solve perf issues"). Next on resume: place Seeds 42 and 101 in slots A and B (an unlogged `T_Height_seed_42` already exists from 14:36; another session also used this level for the walker).
- 2026-12-14: **priority on resume, from the editor-memory card** (`backlog-editor-memory-2026-12-14.md`, full figures there). The author: "Make a note on the card for m04 and we will take it up in a new session as a priority".
  - Opening `L_PatchCompare` as it is on disk (16 base tiles stretched to 4 x 14 km, C3, and Seed 42's `Patch_A`, saved 14:36 by another session) takes the editor from 6.7 GB to 21.6 GB in under a minute and still climbing; my memory guard closed it at 14:57:25 with 2.4 GB of Windows commit left. The 14:38 crash was the same: out of memory at 35 GB right after Patch_A was added.
  - With C3 alone (13:20 report) the editor held 20.7 GB, of which 7.9 GB is untagged engine memory (183 MB on the starter map); the Mesh Terrain build is the likely holder, `unverified` as a tag split.
  - C: is 99% full (11 GB free), so Windows can't grow the page file and the cache refuses terrain builds (rebuilt every open). Freeing C: is the author's.
  - Before anything else on resume: don't open `L_PatchCompare` as is. First pick a cut with the author that keeps the editor well under the machine's 32 GB (for example a smaller base area, or one patch at a time), and measure it with the same guard. The editor's startup level was set back to the starter map so it doesn't open this level by itself.
- 2026-12-14 (new session): the author picked "Measure first" over three cuts (one Patch at a time, three islands, 20 m mesh). Measured with a guard (stops the editor I start if Windows' free commit drops under 4 GB), in new levels under `/Game/PatchCompare/Measure/`, copied from `L_MeshTerrain_Basic`; `L_PatchCompare` not opened. Commit limit 43.4 GB; free commit with the editor idle about 16 GB (C: still 99% full).
  - Sample level as copied (500 m ground): 7.2 GB settled, 8.75 GB peak. Ground stretched to 4x4 km and reopened: 7.8 GB.
  - + C3 with the placement script's settings (adaptive, error 10 cm, longest edge 10 m, **shortest edge 0, the engine default**): 7.8 -> 21.2 GB in about 20 s; the guard stopped the editor. So one Patch alone, not the ground area, is the cost.
  - Cause tested: `MinimumEdgeLength` defaults to 0 (`MeshPartitionTexturePatchModifier.h:520-523`, UE 5.8 installed), so adaptive tessellation may cut edges finer than the 10 m cells. Same C3 with shortest edge 10 m (`minimumEdgeLength 1000`) in a fresh copy (`L_Measure2`): 8.2 GB. Detail kept: 5 points +23.6, +1.7, -2.4, +0.7, +3.6 cm; profile RMS 13.0 cm, worst 42 cm (before: 14.3 / 41).
  - Full layout with the fix, saved and reopened from disk (4x14 km strip, C3 + Seed 42 in slot A): **peak 12.4 GB, settled 11.7 GB**, lowest free commit 11.1 GB. Read back: C3 +33.2, +0.7, -0.5, +0.8, +3.2 cm; Seed 42 -16.7, +0.2, -2.7, +0.4, +11.6 cm; the gap between slots at 0.
  - Not measured: slot B (a third Patch); PIE with the fix (the play-world terrain fault is still open). `L_Measure` on disk still holds the unfixed C3: opening it repeats the climb. Startup level stays the starter map; `L_Measure2` is open in the editor I started (pid 38016).
- 2026-12-14: the author: "apply the fix to L_PatchCompare and delete L_Measure".
  - `L_Measure` deleted over MCP (its `.umap` and 28 actor files gone; an empty folder is left under `__ExternalActors__/PatchCompare/Measure/`). `L_Measure2` kept.
  - Deleting `L_PatchCompare` to rebuild it from `L_Measure2` was refused by the auto-mode check, so it was fixed in place: one script opened it and set `minimumEdgeLength 1000` on `Patch_C3` and `Patch_A` before the editor ticked, then saved. `Tools/unreal/patch_compare_place.py` now sets it too.
  - Found: the saved `Patch_C3` had tessellation error 1 cm (try 2's value), not the 10 cm the decision kept; left as is (with shortest = longest edge = 10 m the mesh is an even grid either way, so it should make no difference; untested).
  - Check, fresh editor (pid 30188, starter map, then `load_level`): peak 8.9 GB, settled 8.0 GB, lowest free commit 14.7 GB (was 21.6 GB and climbing before the guard stopped it). Read back: C3 +33.2, +0.7, -0.5, +0.8, +3.2 cm; Seed 42 -16.7, +0.2, -2.7, +0.4, +11.6 cm; gap 0. Walker game mode and `PlayerStart` still in the level.
  - Not checked: PIE (the play-world terrain fault), slot B.
- 2026-12-14: the author: "test play mode in L_PatchCompare". Hypothesis: the PIE fault came from the over-fine mesh. **Rejected.**
  - PIE in `L_PatchCompare` (fix applied): the walker spawned at 369 m and fell; after the PIE builds settled (4 `MegaMeshBuild` lines in about 20 s) it stood at 1.4 m on the sample's 1 m `Cube` at the origin; dropped again at 420 m over C3, it fell through. PIE view: sky and a blank horizon (`scratchpad/pie.png`, session scratchpad).
  - Epic's untouched `L_MeshTerrain_Basic`, same camera (-450 m X, 200 m up, 20° down): editor shows its terrain; Simulate shows none. So the fault is not this level's.
  - Engine reading (UE 5.8 installed, `MeshPartitionEditorSubsystem.cpp:340-350`, `WorldPartitionMeshPartitionBuilder.h`): play mode doesn't use the editor's preview terrain; it uses "compiled sections", made by the World Partition builder `WorldPartitionMeshPartitionBuilder` (commandlet) or, when missing, as placeholders at PIE start (`MeshPartition.PIE.CreateMissingSections`, on). PIE logs "base modifiers are not supported inside level instances" for neighbouring base tiles in its builder world (`MeshPartitionSeparateWorldBuilder.cpp:498`); whether that matters is untested. World Settings show World Partition streaming off; untested whether that matters.
  - No cache-full (507) line in this editor's log.
- 2026-12-14: the author: "run Epic's build step on L_PatchCompare, this is just a temporary check to see how big the world is from the player's perspective". Run on a throwaway copy, `/Game/PatchCompare/Measure/L_PlayCheck` (32 of 32 actors, walker and PlayerStart kept), so `L_PatchCompare` is unchanged.
  - Builder (`UnrealEditor-Cmd ... -run=WorldPartitionBuilderCommandlet -Builder=WorldPartitionMeshPartitionBuilder`, the editor's own arguments from `WorldPartitionMeshPartitionBuilder.cpp:567-574`): "Built 4, Reused 0, Failed 0", 14 s, 6.5 GB peak, log `Saved/Logs/WPMeshPartitionBuilderLog.txt`.
  - PIE after it: the 4 compiled sections load, but each holds only an empty, hidden far-field component (`staticMesh None`, `bHiddenInGame true`); walker falls to the cube again; PIE view sky only. **The build step alone doesn't fix play mode.**
  - Next lead, untested: World Partition streaming is off; the flag (`bEnableStreaming`) is not editable over MCP (Object set_properties refused; Scene, Asset, EditorApp, Programmatic have no tool). Needs the World Settings tick by hand.
  - Scale picture instead: editor view at eye height (1.9 m) on C3's valley floor looking west at the ridge, `Tools/c3patch/out/unreal/c3_eye_height_west.jpg`.
- 2026-12-14: the author: "how does this usually work? has there been a research pass?" Yes, and I hadn't read it before the play-mode tries: `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md` and the Unreal Fest talk (`youtube-QJwTTmNez3k-...-transcript.md` [36:00-39:30]). Usual route: the Mesh Partition Definition holds transformer pipelines (Nanite/static mesh, collision, far field) grouped into build variants; the editor, a commandlet, or PIE (automatically) builds the play-mode meshes from them.
  - Cause found (read over MCP): `L_PlayCheck` (and so `L_PatchCompare`, copied from Epic's PCG sample) uses `/PCGPrimitives_MeshPartitionInterop/.../MPD_Basic`, whose `compiledSectionBuildVariants` is empty, so every build makes empty sections. The engine's `/MeshPartition/DataAssets/MPD_Default` has three: Common_GameplayData (collision), HighEndPlatform_RenderData, LowEndPlatform_RenderData. The streaming lead is dropped: nothing in the research names it.
- 2026-12-14: the author: "A" (switch `L_PlayCheck` to the engine's `MPD_Default` and play-test). Switched and saved (read back). Editor after reopening: 12.4 GB settled (8.0 GB with `MPD_Basic`).
  - PIE: the guard stopped the editor while play mode was building, at 17.3 GB with 2.9 GB of Windows commit left.
  - Builder with the editor closed (to give it the memory): collision (Common_GameplayData) 4 of 4 and HighEndPlatform_RenderData 4 of 4 built, then the guard stopped it during LowEndPlatform_RenderData at 18.4 GB; nothing saved (results are saved at the end). Free commit with nothing running: 21.7 GB of 43.4 GB.
  - So with C: at 99% full, this machine can't build the engine's full recipe for this 4 x 14 km layout. Not tried: a recipe with only collision and the high-end mesh; freeing C: so Windows can grow the page file. Editor closed; startup level is the starter map.
- 2026-12-14: the author: "run at 2gb for now, we can wait on the builds. I'll try to solve the space issue elsewhere". Builder rerun with `-ini:Engine:[ConsoleVariables]:MegaMesh.Cache.BudgetMB.Builder=2048` (log: "CVar [[MegaMesh.Cache.BudgetMB.Builder:2048]] deferred", applied when the plugin registers it).
  - Collision and high-end sets: "Built 0, Reused 4" each (taken from the cache filled by the last run). The low-end set was building when the guard stopped it at 7.8 GB: free commit was already 12.1 GB at the start (21.7 GB an hour earlier, nothing of mine running), down to 3.3 GB. Nothing saved. Free commit afterwards with nothing of mine running: 14.2 GB; the top processes hold under 5 GB, so what took about 8 GB is not known.
  - Seen in the log: the low-end mesh is not reduced ("not applying mesh reduction. EdgeLength, ErrorTolerance, or MaxTrianglesFraction<1 must be set"; 652 722 triangles kept per section), so it costs as much as the high-end set.
- 2026-12-14: the author freed C: (30.5 GB free) and asked to try again. Guard lowered to 1.5 GB free commit so Windows could grow its page file (auto-managed). Builder (2 GB cache): collision and high-end reused again; low-end set climbed 0.1 -> 10.9 GB in 30 s, free commit 13.1 -> 1.1 GB; Windows grew the commit limit only 43.4 -> 44.4 GB in that time; guard stopped it. Nothing saved.
  - Machine state after: free commit 13.7 GB of 43.4; page file `C:\pagefile.sys` 11 776 MB allocated; all processes' private memory 22.9 GB, so about 7 GB of commit is held outside any process (`unverified` what).
- 2026-12-14: the author asked why the build runs out of memory and whether that is expected. From the builder logs:
  - High-end set: 1.34 to 1.95 M triangles per section; the engine logs "Required Memory Estimate" 1.35 to 1.96 GB per section mesh, with 3 to 4 built at once. Matches the observed growth.
  - Low-end set: up to 5 levels of detail per section (LOD0 to LOD4 seen), each kept at 100 % (652 722 -> 652 722 triangles) because MPD_Default's low-end pipeline sets no reduction (the warning names EdgeLength, ErrorTolerance or MaxTrianglesFraction<1). A setup gap, not shown to be an engine bug.
  - Not explained: the 2 GB builder-cache cap did not slow the low-end climb (the log says the cvar was "deferred - dummy variable created" at start; whether the plugin picked it up is `unverified`); about 7 GB of commit held outside any process.
- 2026-12-14: the author chose B (trim the low-end set) while away from the PC. Copies made: `/Game/PatchCompare/Measure/TP_PlayCheckLowEnd` (from the engine's TP_DefaultLowEndPlatformRenderData) and `/Game/PatchCompare/Measure/MPD_PlayCheck` (from MPD_Default, low-end variant pointed at the copy). L_PlayCheck now uses MPD_PlayCheck (loaded, set and saved in one call; editor stopped at 9 GB before its preview finished).
  - Try 1: LOD1-4 maxTrianglesFraction 0.25 / 0.1 / 0.04 / 0.02. Builder (2 GB cache): collision built 4, high-end built 4 (peak 9.0 GB), low-end 7.6 -> 10.4 GB within 9 s; guard stopped it at 1.2 GB free commit, before any "simplified" log line.
  - Try 2: low-end cut to 2 LODs (LOD1 at 0.1). Collision and high-end "Reused 4"; low-end 3.2 -> 10.4 GB within 10 s; guard stopped it. Nothing saved.
  - Result: the LOD count and fraction are not what fills memory; the jump comes before simplification (which step is `unverified`). Free commit with nothing running is about 13.5 GB of 43.4, so the builder has about 12 GB. Stopped after 2 tries.
- 2026-12-14: the author: "we are just building a working player to test how it feels. Simple solutions are best"; the low-end set is not needed. Removed LowEndPlatform_RenderData from MPD_PlayCheck; its runtime default already lists only Common_GameplayData + HighEndPlatform_RenderData (so the low-end set was never used on PC). Builder: Built 8, Removed 20, peak 8.75 GB, saved.
  - Play test: editor started with preview caches at 1 GB each (both confirmed applied: startup -ini cvars do take effect). L_PlayCheck loaded, PIE started (2.6 s, compiled section meshes loaded), then the editor climbed 5.7 -> 10.9 GB in 7 s and the guard stopped it at 1.4 GB free commit. Terrain in PIE not yet seen.
  - Where the memory is: committed 30.1 of 43.4 GB with no Unreal running; other programs hold 23.2 GB (Chrome 38 processes 5.1 GB, VS Code 4.0 GB, 11 Claude processes 2.7 GB, others), kernel pools 3.7 GB. That leaves about 13 GB for the editor + PIE, which is not enough.
  - The author: "Shouldn't you wait for things to build before running play mode?" Yes: the first play try started PIE 3 s after the level load, on top of the editor's preview build. Retry: loaded L_PlayCheck, waited for the preview build without playing. The editor preview alone climbed to 12.5 GB (still rising, preview caches at 1 GB each) and the guard stopped it at 0.2 GB free commit. So the editor preview of this level does not fit in the ~13 GB free, play or not. Stopped after 2 tries.
  - Listed, not built: play it as a standalone game (`-game`), which loads only the built pieces and has no editor preview.
- 2026-12-14: research (Resources/Docs/Research/m04-compare-in-editor-2026-12-14--meshterrain-build-play-memory.md): no documented fix; forum remedies are a bigger page file, smaller terrain, or Landscape. The author: "L is fine if it just gets us to get a feel of it".
  - No Landscape heightmap import over MCP (list_toolsets has no Landscape toolset; AssetTools and StaticMeshTools have none; SceneTools and ObjectTools not described). Used StaticMeshTools.import_file instead: C3's height.png as a 400 x 400 grid mesh file (10 m cells, heights relative to C3's low point 303.9 m), `/Game/PatchCompare/Measure/Walk/SM_C3Walk` (318 402 triangles, collision = complex as simple, default material), in `/Game/PatchCompare/Measure/Walk/L_WalkC3` (copy of the engine's Template_Default; floor removed; GM_PatchWalk; PlayerStart at 0, 0, 87.6 m facing north).
  - The mesh importer mirrors one axis (faces came out downward, then east-west mirrored); fixed in the file. Check: traced heights at centre and 1.5 km N, S, E, W match height.png within 20 cm.
  - PIE: BP_PatchWalker spawned at 87.6 m and settled at 87.0 m (ground 86.1 m + capsule). Screen shows the terrain and sky (Tools/c3patch/out/unreal/c3_walk_pie.jpg). Editor peak 7.8 GB. Not yet walked by the author.
  - Idea, not built: a world-grid material so distances read; the plain grey hides scale.
- 2026-12-14: the author walked L_WalkC3: "OK tested and works".
- 2026-12-14: the author chose to delete the dead ends. Deleted through the editor: L_PlayCheck, L_Measure2, MPD_PlayCheck, TP_PlayCheckLowEnd and their external actor/object folders. 8 L_PlayCheck actor files the editor no longer listed were deleted from disk with the author's OK (1 needed the editor closed; it had already exited). Left in /Game/PatchCompare: L_PatchCompare, GM_PatchWalk, BP_PatchWalker, T_Height_c3, T_Height_seed_42, Measure/Walk/L_WalkC3, Measure/Walk/SM_C3Walk.
