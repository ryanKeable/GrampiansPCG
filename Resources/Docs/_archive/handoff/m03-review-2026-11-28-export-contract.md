# Review: export contract (audit rank 5), 2026-11-28

Fresh-context reviewer, told to try to disprove the pass. Card: `Kanban/m03-terrain-modelling-2026-11-11--grampians-generator--export-contract.md` (Design, steps 1-5).

## Summary

**Verdict: FAIL on step 4; steps 1, 2, 3 and 5 pass, with conditions.** The fix is small: rewrite one paragraph and two contract lines. No code changes are needed for the main issue.

- Step 5 holds. The three Seed 42 PNGs hash the same in `rank5_before`, `rank5_after` and `l1_try3`. I hashed them myself.
- Tests pass: `pytest relief/tests/test_contract.py relief/tests/test_phase1.py -q` gives 10 passed.
- The marker is where the contract says. A flipped, mirrored, transposed or turned marker fails the test's checks (I ran all four).
- The 4004 m coverage is right. Run 1's wrong readings (955 cm at P1 and P2) are exactly what pixel registration predicts.
- **Main fault:** the in-editor mirror check would pass a mirrored import. It tells the author to judge by world axes, but north = +Y is itself the mirror, because Unreal's axes are left-handed. On screen, a correct-by-contract import shows the L upside down, and the paragraph calls that fine.
- The tracked importer cannot run on its original spike inputs as it stands. It also silently reuses an old texture.
- Not checked in the editor (editor down): every in-editor fact below is `unverified`.

## Issues, ranked

### 1. High: the mirror check cannot catch the mirror (step 4)

- **What is wrong.** The real map has east, north and up. Unreal's X, Y, Z are left-handed. So if east goes to +X and north to +Y, the terrain is a mirror image of the map. Turning the camera cannot fix this. The finish-plan review (issue 1) already said so.
- **Evidence.** `contract.py` sets `north_axis` to north = +Y. The ARCHITECTURE §6 paragraph says "Expected: long arm toward +Y", "A mirror shows as the arm toward -Y", and "judge by the world axes, not by screen up". The spike readback already proves that PNG row 0 lands on -Y and column 0 on -X (issue 4 below). So the world-axis check can only repeat the spike. It never compares against the real map.
- **What the author would see.** In a top view (looking down) with +X to the right, left-handed axes put +Y down the screen. This is standard for Unreal but `unverified` in 5.8. The arm would point down and the foot right, an upside-down L. That is the map's mirror, and the paragraph passes it.
- **The `handedness_note` is also wrong.** It says a top view with +X right shows north up "only if +Y is up". Looking down on left-handed axes with +X right, +Y cannot point up.
- **Fix.**
  1. Rewrite the paragraph to use screen terms. First, read the axis widget and note which screen way +X and +Y point. Then, with east (+X) to the right, the long arm must point up the screen and the foot right, an upright L. If the arm points down, the import is mirrored.
  2. Change `north_axis` and `handedness_note` to say plainly: under the current route, north = +Y gives a mirrored map (`unverified` on screen).
  3. The way out is an author choice. Either flip on import (patch Y scale -1, `unverified` that the Texture Patch takes it), or flip the PNG rows on export (that changes the PNG bytes, so it is a later card). The other option is to accept a mirrored Patch. Geo tools commonly map north to -Y for this reason (Cesium for Unreal's east = +X, south = +Y; `unverified` here).

### 2. Medium: the tracked importer changed behaviour and has no working pair (step 3)

- **Cannot run on its original inputs.** `place_heightfield.py` now reads `heightfield.json` and `heightfield_16bit.png` from `EXPORT`. The spike's files are `heightfield_201.json` and `heightfield_201.png`. So it cannot load the spike input without edits. The tracked `readback_heightfield.py` checks only that spike field. `make_heightfield.py`, which makes that field, is still gitignored. So the tracked placer and the tracked readback cannot be run together.
- **Silent reuse of an old texture.** Step 1 imports the texture only if `T_TestHeightfield` does not exist. Once one export is in, importing the L-marker or a new Seed keeps the old picture with no warning, while the height scale comes from the new JSON. In the spike there was one PNG, so this did not matter. Now it does.
- **Unverified.** `open()` inside the editor script sandbox is unverified (the README says so).
- **Fix.**
  1. Track `make_heightfield.py` next to the readback.
  2. Delete and re-import the texture each run, or name the texture per export folder.
  3. Say in the README that pointing `EXPORT` at the spike folder needs the file names changed.

### 3. Medium: the coverage readback as written may not settle it (step 2)

- **What is wrong.** The status line says: trace at x = 0 and x = size_m and expect heights within 1 cm of the PNG.
  - With 4 m cells, the wrong coverage (400 000 cm) moves an edge sample by only 2 m. On flat ground that changes nothing.
  - On real Seed 42 ground, the coarse base mesh (spike gap: providers scaled 8x) can miss by more than 1 cm for other reasons.
  - There is no script for this readback.
- **Fix.** Use a 1001 px, 4 m version of the spike field (the east ramp is 5 cm per m, so a 2 m shift shows as 10 cm). Read near the west and east edges, plus the bump. Keep the spike tolerance style, stated before measuring. Until that runs, "4004 m at 1001 px" stays `unverified`, as the contract already says.

### 4. Low: the contract under-states what the spike already proves (good news)

- **The spike pins orientation.** P4 (3000, 1000) read 24 999.9 cm against 25 000. A flipped Y would read about 15 000. P1 and P5 follow the east ramp, so a flipped X would show. So "row 0 south -> -Y, column 0 west -> -X" is verified at 201 px, in world axes.
- **The spike confirms pixel registration.** I re-derived Run 1 (coverage 400 000). The texel spacing is 1990 cm, so P1 samples x = 191 m and reads 9.55 m. That matches the 955 cm measured. P4 predicts about 25 023 cm against 25 018.7 measured. So the 4004 m reasoning holds at 201 px.
- **Fix.** Add one line to `texture_patch_coverage_status` citing the Run 1 numbers, so the next reader trusts it.

### 5. Low: two copies of the mask and orientation text (step 1)

- **What is wrong.** `heightfield.json` keeps the old top-level `masks`, `png_value` and `row0`, worded differently from `contract`. That is two sources that can drift apart. Only the test reads the top-level keys. The old `erosion/outputs.py` and `legacy_generator.py` write their own.
- **Fix.** Build the top-level keys from `CONTRACT`, or point them at it.

### 6. Low: wording in the mask meanings

- **Ramp widths.** "2 deg soft ramps": the code's ramps are 4 degrees wide, centred on the thresholds (R 38-42, B 10-14). Say "±2 deg".
- **Channel sum.** "R+G+B = 1" holds: the uint8 sum is 255 everywhere on the marker export.

## Checks run

| Check | Result |
|---|---|
| sha256 of the 3 PNGs: before, after, l1_try3 | identical: f2da3b… height, ac9e8f… splat, 2cade9… flow |
| `rank5_before` is pre-change code | yes: no `contract` key, git dirty False at 992222d |
| pytest contract + phase1 | 10 passed (41 s) |
| L-marker at 4 m, 1001 px (scratch export) | rows 875-975, cols 250-300 = x 1000-1200 m, y 3500-3900 m; world X -1000..-800 m, Y +1500..+1900 m |
| Same checks on a flipped-rows, flipped-columns, transposed or 180°-turned PNG | all four fail (the test catches mirrors in Python) |
| Contract vs `export`/`masks` code | Z encoding, node registration, coverage n × cell and mask channels match the code |
| Run 1 readings re-derived from pixel registration | P1 and P2 955 cm (exact), P4 ~25 023 vs 25 018.7 |
| Spike `readback_heightfield.py` vs tracked copy | byte-identical |
| `place_heightfield.py` vs spike | the same steps; only the inputs are now read from the JSON (issue 2) |
| `Tools/unreal/` not gitignored | `git check-ignore` exit 1 (tracked once added) |

`Unverified` (editor down): which way +Y points on screen in the 5.8 top view; whether `open()` works in the script sandbox; 4004 m coverage at 1001 px; whether the Texture Patch takes a Y scale of -1.

## Re-check 2026-11-28

**Verdict: PASS WITH CONDITIONS.** All four issues are fixed in the files. Two small follow-ups remain, and the in-editor steps are still `unverified`.

| Issue | Checked in | Result |
|---|---|---|
| 1. Mirror check | ARCH §6 paragraph; `contract.handedness_note`, `north_axis` | Fixed. The check is judged on screen: an upright L passes; arm down or foot left is a mirror. The note says north = +Y is a mirror and +Y should draw down (`unverified`). The open author choice is listed: flip on export, Y scale −1, or accept. Nothing is flipped. |
| 2. Importer | `Tools/unreal/` | Fixed. Step 1 now deletes and re-imports `T_TestHeightfield`; the delete tool name is marked `unverified`. `make_heightfield.py` is copied (identical to the spike). README and the `EXPORT` comment give the spike file names. `readback_heightfield.py` is unchanged. |
| 3. Coverage readback | `contract.texture_patch_coverage_status` | Fixed. It names a 1001 px, 4 m ramp field, edge points x = 4, 8, 3992, 3996 m, the bump peak, and a 1 cm pass. The wrong coverage would shift readings by about 10 cm. Run 1's numbers are cited. |
| 4. Single copy | `generator.export`; repo grep | Fixed. Top-level `png_value`, `row0` and `masks` are gone. The test asserts they are absent. The only readers of `heightfield.json` (the importer and the tests) read only `size_m`, `samples`, `hmax_m`, `contract` and `unreal`. Those keys are not in docs or other code; the same key names in `erosion/outputs.py`, `legacy_generator.py` and `make_heightfield.py` are their own files. |
| 6. Wording | `contract.masks` | Now "±2 deg". |
| sha256 | `rank5_after2/seed_42` vs `rank5_before` | All three PNGs are identical (f2da3b…, ac9e8f…, 2cade9…). |
| pytest | contract + phase1 | 10 passed. |

Still open (low):
- **Readback points.** `readback_heightfield.py` still holds the 5 spike points. The 1001 px check needs the new points added by hand; say so in the README or add them.
- **Spike file overwrite.** `make_heightfield.py` with `N = 1001` writes to `data/spike_heightfield/heightfield_201.png/json`. That overwrites the 201 px spike evidence under a misleading name. Name the files by `N`.
- **Editor checks.** All in-editor steps (mirror check, coverage at 1001 px, the delete tool, `open()` in the sandbox) stay `unverified` until the editor is up.
