# Handoff: M03 after the reshape, stage 3 cards and the Mesh Terrain spike

You are a fresh session in D:\Unreal\Projects\PGenAusLandscape. Read CLAUDE.md first (project and user), then ~/.claude/ORCHESTRATION.md before spawning agents.

## Plain summary (for the author)

The old model only built the finished landscape; the research describes three stages (flat river-laid layers, then thrust, fold and west tilt, then erosion after a modest late uplift). On 2026-11-19 M03 was reshaped around those stages. The Landlab sim and its statistics calibration are frozen as a reference. Stage 1 and 2 now exist as a Python geometric model (`Tools/forces/`), and the author signed off its pictures: each thrust repeats a hard-soft pair of rock packages, and west tilt gives the lopsided ridges. A landform list (9 elements, all ranges `unmeasured`) is the pass/fail list the terrain will be checked against. Two new standing rules sit in CLAUDE.md: trace every research stage to a rule, and don't chase precision beyond what a visible landform needs. Still to do: the erosion stage, the landform checker, and getting heights into Mesh Terrain in Unreal.

## Read before you start (in full)

- `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11.md`: the M03 card, especially "Reshape grill decisions" rounds 1-4, "Decisions after the first pictures", the cards table and waves.
- `Resources/Docs/Explainers/m03-research-to-model-drift.md` and `m03-late-uplift.md`: why the reshape, and what the late uplift was.
- `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md` (includes the thickness correction) and `--late-uplift.md`.
- `Resources/Schemas/landforms/elements.md`: the 9 landform elements and trace.
- Cards (prefix `m03-terrain-modelling-2026-11-11--`): `forces-slice` (Build notes, trace, placeholders), `landform-list`, `heightfield-to-meshterrain`, `editor-module`.

## Author decisions (already answered; do not re-ask)

- Three-stage model with rules B1, F1-F3 (F2 fold default off), E1-E4 (E3 plain late uplift about 100-250 m; E3b fault steps default off). F4 granite and F5 notches deferred.
- Python first; Unreal port only after the pictures (now signed off). How rock layers are stored in Unreal is decided at port time.
- Thicknesses 1925 / 750 / 1025 m (midpoints, Cameron 2013 Table 3.1). Slip, ramp, fold and thrust heights are flagged placeholders, pictures only, never recipe defaults.
- Landform list: E9 broad high ground added; rock-fall ledges omitted ("too fine for 10 m"); fan thickness dropped.
- Landform ranges come from tuning window C3 only; held-out windows A, C2, C4, C5 (= window B), C6 are scored once at the end. Never read `check.json` numbers before scoring.
- Aim is approximation and emulation, not geological precision (CLAUDE.md rule, 2026-11-19).

## Next, in order

1. **Grill, then create two cards:** stage 3 erosion (method not chosen: the author picks it; frozen Landlab is one candidate) and the landform checker (Python, measures the elements on a heightfield; the "new" measurements in elements.md are unbuilt). Use `mattpocock-skills:grilling`.
2. **Spike card 11** (`--heightfield-to-meshterrain`) when the author has the editor open (`PGenAusLandscape.uproject`; the MCP gave ECONNREFUSED while closed). One agent owns `mcp__unreal__*`. Run `describe_toolset` on every plausible toolset before calling anything manual.
3. Card 12 (`--editor-module`) is blocked only by card 11 now.

## Standing constraints

- Agents never set `verified`; the orchestrator verifies after testing. Look-and-feel cards wait for the author.
- Agent briefs need a literal `Owns:` line, a proxy/test and a narrow test command (hook-enforced), and an explicit model.
- Announce runs over about 1 minute; stop after 2 failed fixes. No fudge dials. Images read at 480 px or less; the image hook blocks re-reading the same path (copy to the scratchpad to view a re-render).
- Python: `Tools/.venv/Scripts/python.exe`. Forces tests: `pytest Tools/forces/tests -q` (14 pass).
- Nothing from this session is committed. Commit only when the author asks. Leave other sessions' uncommitted changes alone.
- Ask, don't guess. Visual-first explainers in `Resources/Docs/Explainers/`.
