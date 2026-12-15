# Skill adoption proposals (2026-12-08)

**Summary.** I searched the open skills registry (`npx skills find`) for five gaps: Python terrain tools, image comparison,
contour-map comparison, reverse-engineering a heightfield, and procedural terrain. Two outside skills are worth taking, and only in part:
`ue-procedural-generation` (whole, after a full read) and the rules from `terrain-hydrology` (folded into a new project skill).
A third, `geomaster`, gives three rules and nothing else. Most of what these skills teach already exists as code in `Tools/`.
The real gap is a map of that code, so the main proposal is a project-written skill, `terrain-measures`. Its first draft
was tested by a fresh agent and failed an independent review (5 of 7 criteria pass). The fixes are listed below.
Contour comparison and heightfield reverse-engineering have no usable published skill.
Nothing is installed yet; no repo file outside this report and its folder was changed.

## Proposals

| # | Skill | Source / licence / reach | Proposal | Status |
|---|---|---|---|---|
| 1 | `terrain-measures` (new, project-written) | this repo; one function adapted from geomaster (MIT) | Fix the draft, retest, then install in `.claude/skills/terrain-measures/` | Draft **failed review** (5/7). Fix list below |
| 2 | `ue-procedural-generation` | quodsoler/unreal-engine-skills, MIT, 1.7K installs, 500 stars; written for UE 5.8 | Import by copy, as `ue-cpp-*` were (provenance in `.claude/skills/ue-cpp-SOURCES.md`) | Not read in full. `ue-cpp-SOURCES.md` records it as rejected unread, so this reverses that: read it fully first |
| 3 | `terrain-hydrology` | muend/geoai-skills, MIT, 112 installs, 64 stars | Don't import whole. Fold its rules into #1: report cell size with every slope; aspect is circular; plan vs profile curvature; TPI radius | First ~70 lines read |
| 4 | `geomaster` | k-dense-ai/scientific-agent-skills, MIT, 2.3K installs, 60K stars | Don't import. Three rules taken into #1: input checks (metres, north-up, nodata to NaN), resampling, variogram fit. Drop its "cite our paper" instruction | Skill file, terrain script and terrain references read |

Install method for all: copy into `.claude/skills/` and record source, commit and licence in a SOURCES file.
Don't use `npx skills add -g` (installs into every project on the machine).

## Rejected

| Skill | Why |
|---|---|
| `dkyazzentwatwa/chatgpt-skills@image-comparison-tool` | No licence; its skill file is not in the repo |
| `yahyabedirhan/topographic` | Decorative WebGL contour backgrounds, not analysis; tells the agent to open a URL that reports agent use |
| Reverse-engineering hits (wshobson, etc.) | All about software or malware reverse engineering |
| Procedural-terrain hits (Godot, Three.js, Roblox, Unity) | Other engines, or under 10 installs |
| `mindrally/skills@numpy-best-practices` | Generic numpy; not read |
| TPI as a new measure | Geomorphons (`score.geomorphon_hist`) already classify landforms with named classes; add TPI only if a visible feature needs it |

## Gaps with no published skill

- **Contour-map comparison** and **reverse-engineering a heightfield.** If wanted, write them as project skills from the
  existing method: plain hillshade and contour pairs side by side with C3, blurred against blurred.

## `terrain-measures`: what it is and what must change

It maps each measure to the helper that already computes it (`Tools/relief/measures.py`, `relief/c3_features.py`, `gen/score.py`,
`dem_stats.py`, `relief/visual_audit.py`, `gen/common.py`) and names the traps a fresh session falls into. Drafting found four:
two `to20()` (`gen/common.to20` turns a Seed export upside down), three slope methods, two geomorphon versions (L=15 live, L=20 old review copy),
and `gen/score` functions that assume a 20 m grid.

**Test (2026-12-08).** A fresh agent used only the draft to compare Seed 42 of `Tools/data/relief_out/f6_try13` with C3.
A fresh reviewer (opus) then tried to disprove the pass.

| # | Criterion (fixed before the run) | Verdict |
|---|---|---|
| 1 | Uses existing helpers, rewrites nothing | PASS |
| 2 | Both fields north-up, 200 x 200 at 20 m (Seed vs C3 correlation 0.945; flipped -0.02) | PASS |
| 3 | Every number states cell size and blur | **FAIL** (only curvature stated blur; no units) |
| 4 | Rerun gives identical bytes | PASS |
| 5 | No repo file changed (sha256 before/after) | PASS |
| 6 | Range past the largest lag reported as "> max lag" | PASS |
| 7 | Every claim in the skill matches the code | **FAIL** (7 wrong or missing claims) |

**Fixes before the retest** (reviewer's ranking, most misleading first):
1. Variogram recipe can never give a feature size on a 4 km Patch (one escarpment, no plateau). Subtract a ~500 m Gaussian regional surface,
   fit across and along strike separately, lags log-spaced to ~1800 m, report a range only under ~2/3 of the largest lag.
   With detrending both fields level off at ~700-1000 m. Cross-check with `score.spectral_wavelength(*ds.psd_radial(z, 20))`.
2. Return no sill when the range is None; report measured gamma at the largest lag instead (Seed/C3 1.14x, not the fitted 5.6x).
3. Plan curvature explodes on flat cells: mask slope under 2 deg, report median or percentiles, unit 1/m.
   (The test's top-ranked difference reversed once trimmed: an artefact.)
4. `test_gate.py` hash-checks only `gate.json` and `reference_stats.json`; the `.py` measure code is frozen by convention only.
5. `score.flow` returns flat Landlab arrays with row 0 = south: `np.flipud(a.reshape(200, 200))`.
6. `cf.directional_variogram` trims lag/cell + 1 cells per edge; usable maximum lag ~1800 m at 20 m (2000 m gives NaN).
7. Add `cf.png_field` to the loader trap: it crops a 4 m export to the south-west 800 m.
8. Minor: `seed_grid` also needs `heightfield.json`; geomorphons drop a 15-cell edge; `ridge_spacing` carries no information at 20 m.
9. Add: what `geomorphon_hist` returns (array in `score.GEO` order), standard slope-histogram bins (use `score.texture`'s), and how to rank differences across measure types.

## Next steps for the receiving session

1. Apply fixes 1-9 to the draft (`skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md`).
2. Rerun the same test with a fresh agent, then a fresh opus reviewer against the same 7 criteria (`test-design-and-verdicts.md`).
   Add a small test that checks every function the skill names still exists, so it can't drift from the code.
3. On a pass: install to `.claude/skills/terrain-measures/`, credit geomaster and terrain-hydrology in a SOURCES file.
4. Separately: read `ue-procedural-generation` in full, then import or reject it, recorded in `ue-cpp-SOURCES.md`.

## Files

Folder `Resources/Docs/Handoff/skill-adoption-2026-12-08/`:
- `terrain-measures-draft-SKILL.md`: the draft that failed review
- `test-design-and-verdicts.md`: design, the 7 criteria, all three verdicts
- `test-run-measure.py`, `test-run-result.md`: the test agent's script and output (result.md rank 1 is the curvature artefact)

The reviewer's scratch scripts (detrended variogram, orientation check) were in the session scratchpad and are not kept.

User's last message, verbatim: "generate a report listing proposed skill adoptions so I can share it to another session"
