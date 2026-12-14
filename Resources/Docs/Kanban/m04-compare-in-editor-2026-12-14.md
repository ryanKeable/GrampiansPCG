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
