# Review: M03 finish-and-import plan (2026-11-25)

Reviewer: fresh opus agent, asked to disprove `m03-finish-and-import-2026-11-25.md`. Judged from code, exports, my own runs and pictures only.

**Summary.**
- **Verdict: FAIL as written.** The import can still happen today, and Form A's east half (A2) is cheap. But the plan has 4 faults that would waste the day or ship a wrong terrain.
- **1. The import may come in mirrored.** The verified route puts the PNG's south row on Unreal's −Y edge. Unreal's axes are left-handed, so with east on +X, north on +Y is likely a mirror image of the real map (`unverified`; one editor check settles it).
- **2. The import check can't see lost cliffs.** The spike tested a smooth ramp and bump at 5 points. U1 repeats that. Base-mesh spacing is still unknown, so the cliffs could be smoothed away and U1 would still pass.
- **3. A1 needs new code and author sign-off, not 3 dial tries.** The existing dial (`dip_slope_power` 1.3 → 2.5) closes only a third of the gap at 300 m. The west top is set by a formula that is never steeper than about 15° at the crest, then a 120 m blur.
- **4. A1's target and guard are off.** C3's west top averages 22–28° (north, middle) and 19–21° (south) over the first 200 m, not "about 30°". Its guard (Part A 12/12) already fails on Seed 202 and does not measure the west slope.
- **Keep vs revert:** keep almost all of it. Drop one piece: the flank ease (`FLANK_EASE_MIN`). It is why the 30° face dial builds a 24° face, and it costs 3 Part B rows on Seeds 42 and 101.
- The profile-band test is useful, but it is not enough alone. A plain, even ridge copied from C3's median profile passes it in two thirds of the range. Flat ground crashes it instead of failing.

## Ranked issues

| # | Severity | Plan line | What is wrong | Evidence (method) | Fix |
|---|---|---|---|---|---|
| 1 | High | L7, L84 (U1/U2 orientation check) | The verified route maps PNG row 0 (south) to world −Y. Unreal is left-handed: in the top view with +X to the right, +Y points down the screen. So north = +Y gives a mirror image, not a turned one. A mirrored range has its strike bend the wrong way. | Spike scripts: `make_heightfield.py` writes row 0 = y 0; the readback mapped world Y = (y − 2000) × 100 and passed. Mirror claim is from Unreal's axis handedness: `unverified` in this editor. | In U1, place a marker at heightfield (1000 m, 3500 m) and take a top view with +X right. If it shows low on the screen, flip the rows on export or set the patch's Y scale to −1. Decide which way is north in Unreal and write it on the card. |
| 2 | High | L80 (U1 "5-point readback within 1 m") | This test passes whatever the base-mesh spacing is. The spike's field was a ramp plus a bump 400 m wide, with no cliffs. Scaling the 16 providers by 8× made the base vertices 8× sparser, and nobody has measured the spacing. Cliffs are what a coarse mesh loses first. | Card `--heightfield-to-meshterrain` §9–10: "the readback proves heights at 5 points, not detail between vertices". Epic's talk (`Research/youtube-QJwTTmNez3k…`, 19:30–20:00, 29:00) says the texture modifier can tessellate itself, and a Remesh modifier sets edge length. Neither was tried. | Add a cliff transect to U1: 40 readbacks at 4 m along one row across Seed 42's main face, compared with `heightfield_16bit.png`. Pass if the 30–40° band survives within 1 m. If not, try the texture modifier's tessellation option, then a Remesh modifier, before the import counts as done. |
| 3 | High | L81 (A1 "up to 3 tries × ~5 min") | A1 can't be done with existing dials. Near the crest, the west slope is `dip = ak·(1 − w/wd)^dip_slope_power`, with `wd` about 1,495 m (`macro.py:363-364`). That is about 12–16° at the crest, and it eases from there. The 120 m blur (`MACRO_SIGMA_M`, `:380`) then rounds any break within ±240 m of the crest. Only the first ~80–120 m west of the lip escapes, because it is inside the 25 m crisp-blur band. | `dip_slope_power` 2.5 on Seed 42: west drop at 300 m goes 58 → 77 m (C3 122). The drop at 100 m only goes 26 → 29 m (C3 42). High-ground west width 930 → 700 m (C3 370). Method: scratch copy of live `macro.py` + frozen quilt, 10 m, crest per row. | Treat A1 as a new named form below 250 m (a crest shoulder kept crisp on the west, inside the `wc` band). ARCHITECTURE §2.1 says that needs author sign-off and a table line. Ask before building. Budget it as design work, not dial tries. |
| 4 | High | L44, L81 (A1 target, "inside C3's band in all three thirds") | The target overstates C3. On the median line, C3's west slope is 22–26° / 26–28° (north/middle, 0–100 / 100–200 m) and 19–21° in the south. The 31° is a single peak at 70–80 m. After 300 m it is 16–17° in the north and middle, but 10.5° in the south. | My per-third profiles (picture 1; table in Q1). | Take the target from the band picture per third, not from the sentence. In the south, the target is gentler. |
| 5 | Medium | L81 ("Part A 12/12") | Part A is already 11/12 on Seed 202 in the live code (`stream_bearing_vs_strike_deg`). Its 12 rows measure orientation-free texture, so none of them sees the west crest slope. All 5 real windows pass it. | `form2_try2/validation_summary.md`; my rerun of the frozen `gate.check`. | Guard A1 with Part B, closed west rings and the smoothness test. State Seed 202's starting Part A row as known. |
| 6 | Medium | L77 (T1 done-when) | "C3 against itself = 100 %" proves nothing: the median always sits inside its own quartiles. Flat ground and a tilted plane crash the crest finder instead of failing. A plain ridge built from C3's middle-third median, with no peaks and no gullies, scores 0.78–1.0 in the north and middle. Other real Grampians windows score 0–0.68. | `refs.py`: band share = share of 10 m steps, 10–600 m, where the median is inside C3's quartiles. | Count "no crest" as a fail. Always show crest rise-and-fall, closed west rings and the contour picture next to the band. Fix the crest pick (issue 7). |
| 7 | Medium | L77, L8 | The crest picked per row is the row's highest point. On live Seed 42's south third it jumps about 300 m west onto higher ground beyond a deep saddle. That makes the east drop at 300 m read 8 m (C3 134). Any single toggle moves the crest back. | Picture 5 (tracked crest drawn on the hillshade). | T1 should pick the crest as the top of the steep east face (or the macro's own crest line), not the row maximum. |
| 8 | Medium | L50 (Q9 "keep the live state") | Keeping all of it also keeps the flank ease. On 44 % of the upper face it eases the riser to its floor of 23.4°, and the median riser is 24.5°. This explains the code review's "30° dial builds a 24° face" better than its blur guess. | `_scarp_widths` re-evaluated on Seed 42: riser angle p10/50/90 = 23.4/24.5/29.8°. | Set `FLANK_EASE_MIN = 1.0` (off) in the baseline commit. See Q5. |
| 9 | Medium | Plan flow (A1 → A2 → one review) | ARCHITECTURE §5: one landform per run, a reviewer per run, then stop for author sign-off. The plan runs A1 and A2 back to back and reviews both at the end. | ARCHITECTURE.md §3.6–3.7, §5 steps 4–5. | Run A2 first (a dial, about 1 try). Send its picture, then import, then A1 after sign-off on the new form. |
| 10 | Low | L50, L90 ("noting the failing smoothness test") | The smoothness failure comes from scarp try 3. It is not new noise: the test masks only ground over 35°, and the new face is 30°. With the mask at 28°, every variant passes (0.040–0.047 < 0.05). | `test_quilt._hp_ratio`, re-run on Seed 42 skeletons: head 0.0427 → +scarp3 0.0608 at 35°; at 28°: 0.0382 / 0.0472 / live 0.0398. | Changing a check needs the reviewer and the author. Log it as known, and propose tying the mask to `scarp_steepness_deg − 2°`. |
| 11 | Low | L78 (T2, 45 min) | Language clean-up does not affect today's import. | — | Defer to after U2. |
| 12 | Low | L80 | The unreal MCP refused connection when this review started (ECONNREFUSED). | Session start notice. | Open the editor and reconnect before Wave 1. Otherwise U1 can't run in parallel. |

## Q1. Is A1's target right?

Method: C3 = Vicmap 10 m window. Seeds = `form2_try2` exports (which match the live code: my scratch run reproduces them to 0.06 m median). They are blurred slightly and resampled to 10 m. Each row is treated as an across-strike line. The crest is the tracked row maximum (`visual_audit.crest`). Thirds are by row. Slopes are of the median "height below crest" line.

![Profile bands](../Visuals/m03-review-finish-plan-profile-bands.png)
*Picture 1. Top: height below the crest; C3 median in black with its quartiles in grey; live Seeds in colour. Bottom: slope of each median line. West is to the left.*

| Field, third | West slope 0–100 / 100–200 / 200–300 / 300–600 m (°) | West drop at 300 m, median [quartiles] (m) | Ground > 30° within 200 m west |
|---|---|---|---|
| C3 north | 22 / 26 / 19 / 17 | 125 [98–144] | 51 % |
| C3 middle | 25 / 28 / 18 / 16 | 133 [113–149] | 53 % |
| C3 south | 19 / 21 / 19 / 10.5 | 108 [84–125] | 21 % |
| Seed 42 N / M / S | 17,17,18,18 / 16,10,6,10 / 9,9,3,3 | 94 / 58 / 37 | 34 / 19 / 7 % |
| Seed 101 N / M / S | 20,23,23,18 / 21,20,23,13 / 15,11,3,9 | 122 / 119 / 51 | 49 / 46 / 22 % |
| Seed 202 N / M / S | 14,9,7,15 / 16,2,3,6 / 5,1,4,5 | 53 / 37 / 17 | 18 / 14 / 7 % |
| Seed 303 N / M / S | 20,18,14,16 / 18,20,8,12 / 14,13,11,5 | 93 / 84 / 67 | 25 / 30 / 15 % |

- The plan's sentence is partly right. North and middle have a steep top for about 200 m, then about 16–17°. But the median line is 22–28°, not 30°. The south third is gentler: about 20°, then 10.5°.
- Seed 101 already matches C3 in the north and middle. Seed 42 is short by 30–70 m at 300 m in the middle and south. Seed 202 is short everywhere, with a near-flat shoulder (2–3°) 100–300 m west of the crest in its middle third.

## Q2. What sets the west slope near the crest, and can dials do A1?

- `macro_parts` (`macro.py:363-364`): `wd = ak · DIP_SLOPE_SHARE (0.65) · ridge_spacing_m (2300)`, and `dip = ak · (1 − w/wd)^dip_slope_power`. Its steepest point is at the crest: `relief · power / wd`, which is about 12–16° for 250–310 m of relief (from the formula; `unverified` per Seed).
- The blur (`:378-381`): within about 80–120 m of the east cliff mask (`CLIFF_PAD_M`, `CLIFF_FADE_M`) the surface is blurred at 25 m. Everywhere else it is blurred at 120 m. A slope break 150–200 m west of the crest therefore sits in the 120 m blur zone and is smoothed away.
- West gullies (`_post`, `:329`) are 0 at the crest and reach full depth only at 60 % of the dip slope, so they do not touch the top 300 m. Quilt (frozen) adds real detail scaled by the macro slope, so a gentle top also gets little detail.
- Existing dials: `dip_slope_power` 2.5 (Seed 42) moves the west drop at 300 m from 58 to 77 m (C3 122). At 100 m it moves only from 26 to 29 m (C3 42). It also shortens the west high ground (930 → 700 m; C3 370). Part A stays 12/12 and Part B goes 9 → 10. An earlier test at 4.0 was "still 1.7× too wide" (claims review). **So A1 needs new code:** a crest-shoulder term kept inside the crisp band. That is a new form below 250 m. It is allowed only as a named, deterministic form with author sign-off (ARCHITECTURE §2.1, §3.3). It does not touch the frozen hashes (`gate.json`, `reference_stats.json`), because those cover measures, not `macro.py`.

## Q3. What sets the east face (A2)? Are A1 and A2 coupled?

- The face is `_scarp_widths` + `_scarp` (`macro.py:176-198`). The upper riser is built at `scarp_steepness_deg` over the top `1 − bench_height_share` = 50 % of the relief. Below that, a concave slope runs from 26° down to 8° at the toe. So even with no easing, the average over 300 m is below 30°.
- Since Form 2, `FLANK_EASE_MIN` (`:98`, `:182`) eases the riser wherever the lip slopes along strike. On Seed 42, 44 % of the upper face sits at the 23.4° floor, and the median is 24.5°. **This is the main reason "30° builds about 24°".**
- Turning the ease off moves Seed 42's east drop at 300 m from 88 to 124 m (C3 154) and narrows the east high ground from 570 to 360 m (C3 290). Raising the dial to 40° gives 141 m and 290 m, with Part B at 11. **A2 is a dial job:** ease off, then possibly `scarp_steepness_deg` about 35–40°.
- Coupling: they are weak in the numbers. Raising the face to 40° changes the west drop at 300 m by −3 m. But they are strongly coupled in the code: A1's shoulder would sit inside the crisp band whose width comes from the east cliff mask. So A2 changes what A1 builds on. Do A2 first.

## Q4. Is the profile-band test fair?

| Field | Share inside C3's band, W/E (north · middle · south) |
|---|---|
| C3 itself | 1.0 everywhere (true by construction, so it proves nothing) |
| C2, C4, C6 (real Grampians) | 0.0–0.5, mostly under 0.05 |
| C5 (real) | 0.05–0.68 |
| Flat ground, tilted plane | crash: no crest found |
| Plain ridge from C3's middle median, no peaks or gullies | 0.78/0.88 · 1.0/1.0 · 0.12/0.18 |
| Live Seed 42 | 0.65/0.90 · 0.07/0.07 · 0.07/0.03 |
| Live Seed 101 | 0.83/0.90 · 0.57/0.82 · 0.25/0.67 |

Method: share of 10 m steps (10–600 m from the crest) where the Seed's median height below the crest sits inside C3's quartile band, per third.

- It does fail clearly wrong shapes: other real windows score near 0. Flat ground does not fail; it crashes, so code that case as a fail.
- It can pass a terrain that looks wrong: the even ridge passes in two thirds. The band measures height below the crest, so peaks, gullies and rings are invisible to it.
- It depends on the crest pick (issue 7).
- It is very strict. C3's quartiles at 300 m are only ±20–25 m wide, and Grampians windows other than C3 fail. That fits the "be guided by C3" ruling, but expect many fails until the large shapes are close.

## Q5. What each uncommitted change does

The ablation covered all 4 Seeds for the separate changes; the two dial checks (A1, A2) ran on Seed 42 only. Each run is a scratch copy of `macro.py` (HEAD or live) plus the frozen quilt, at 10 m. The steps the generator runs after that (upsample, rills, pit breaching) are skipped; they touch only the valley floor and pits. My runs reproduce the two exports to 0.06 m median.

How to read the toggles: "live − X" is the live code with X undone, so X's effect is live minus that row. Values are listed as 42/101/202/303. For reference, C3 is: west drop at 300 m 122, east 154; high-ground width W 370 / E 290; crest rise-and-fall 55 (my method: standard deviation of crest height after removing the trend; the plan's 42 m came from a different method); closed west rings 0; Part A 12; Part B 14.

| Change (lines in diff) | Verdict | Effect (4 Seeds) |
|---|---|---|
| 1. Scarp try 3 dials: face 52→30°, bench off (strength 0.8→0, width 100→0), face share `bench_height_share` 0.70→0.50 | **KEEP-WITH-FIX** | East drop +7/+10/+24/−5 m (toward C3). East width −5/−40/−40/−40 m (toward C3). West rings 57/23/55/46 → 41/30/38/36. Part A 12 everywhere. Part B +2/−1/+2/−1. Causes the smoothness fail (0.0427 → 0.0608), but that is a mask artefact (issue 10). Fix: log the test mask. |
| 2. `GORGE_DEPTH_SHARE` 0.30 | **KEEP** | No change vs HEAD: HEAD used `1 − bench_height_share` = 0.30. Needed once change 1 moves that share to 0.5, otherwise gorges grow. |
| 3. Form 2 saddle generator (`_lobes`: Seed-drawn gaps 280–920 m, `SADDLE_POWER` 4→1, `SADDLE_DEPTH`) | **KEEP** | This is the chain of peaks: crest rise-and-fall 20/38/33/41 → 40/46/47/40 (with change 4 off). Can't be toggled alone. |
| 4. `FLANK_EASE_MIN` 0.75 (riser eased on saddle flanks) | **DROP** (set 1.0) | With it: east drop 124/146/108/142 → 88/138/124/135 and east width 360/320/380/335 → 570/310/390/385 (away from C3 on 3 of 4). Part B 12/12/8/7 → 9/9/9/6. Part A on 202: 12 → 11. Builds the 24° face. |
| 5. `SADDLE_LIFT` 0.25 | **KEEP** | Holds crest height: Seed 42's crest median is 635 m without it, 689 m with it. Smoothness without it is 0.074, with it 0.0595. Part B is mixed (−1/+2/0/+2 without it). |
| 6. `ridge_pinch_strength` 0.35→0.40 | **KEEP** | Crest rise-and-fall +4/+4/+3/+5. At 0.35, Part A fails on 101 and 202 (`block_tilt_contrast`); at 0.40 they pass. Costs about 1–3 Part B rows on 42/101 and adds west rings (35/17/31/13 → 43/26/35/30). It is a close call; keep it for the author's peaks ruling. |
| 7. West gullies follow the saddles (`_post`, `(seed, 15)` retired) | **KEEP** | Fewer west rings on 202/303 (48/47 → 35/30). Part A on 202 improves (2 fails → 1). Other numbers barely move. |
| 8. Docstring and comments | KEEP | none |

Smallest set to commit today as the Form A baseline: **all of the live diff, with `FLANK_EASE_MIN = 1.0`** (the "live − flank" row). That gives Part A 12/12 on all 4 Seeds and Part B 12/12/8/7 (live 9/9/9/6; c41975e 9/11/10/10). East drop at 300 m is 124/146/108/142, closest to C3's 154 of all variants. The peaks stay (crest rise-and-fall 40–47). The smoothness test still fails at the 35° mask (0.0622); it is the known artefact. West drop is unchanged (60/96/32/83), so that is still A1's job. Per §3.7, the author rules on the picture before the commit.

![Ablation hillshades, Seed 42](../Visuals/m03-review-finish-plan-ablation-42.png)
*Picture 2. Seed 42, every variant. North up, 25 m contours.*

![Flank ease off vs on, north half](../Visuals/m03-review-finish-plan-flank-ease-42.png)
*Picture 3. North half, x 0.5–2.5 km. C3; live; live with the ease off; committed c41975e. With the ease on, the face band is wider and its contours further apart. With it off, the face is tighter, closer to c41975e's spacing. That is my reading at this size; the numbers in the table carry the claim.*

![Ablation profiles, Seed 42](../Visuals/m03-review-finish-plan-ablation-profiles-42.png)
*Picture 4. Seed 42's median profiles per third for the main variants against C3's band. Only `dip_slope_power` 2.5 moves the west side much, and it is still well short in the middle and south.*

![South crest pick](../Visuals/m03-review-finish-plan-south-crest-42.png)
*Picture 5. South 1.5 km of Seed 42. Cyan = the crest picked per row. In "live" it jumps about 300 m west, onto ground behind a deep saddle.*

![Keep vs revert](../Visuals/m03-review-finish-plan-keep-vs-revert.png)
*Picture 6. C3, Seed 42 at c41975e, Seed 42 live. Whole Patch, 25 m contours.*

## Q6. Will the verified route handle today's bundle?

- **Coverage:** `heightfield.json` gives 400,400 cm (1001 × 4 m), the spike's edge-to-edge rule. That rule was measured only at 201 px. If the rule is wrong at this size, the error is at most half a cell (2 m) per edge. Low risk; U1's readback will show it.
- **Z:** encoding scale 100,000 cm = `hmax_m` 1000 m, zero at 0. Heights are 294–949 m, inside the spike's ±100,000 cm patch extents. The 16-bit step is 1.5 cm. The spike's 0.1 cm readback at a 320 m scale shows the texture kept 16 bits. The non-power-of-two 1001 px texture is untested (`unverified`).
- **Orientation:** row 0 = south lands on −Y, column 0 = west on −X (spike, verified). Whether that shows as a mirror image is issue 1 (`unverified`, one check).
- **Cliffs:** the open base-mesh gap is the main risk (issue 2). The scaled sample mesh's vertex spacing has never been read. Epic describes a texture-modifier tessellation option and a Remesh modifier as the usual fix; both are untried in 5.8 here. Risk that cliffs come in softened: **high until a transect is read back**.

## Q7. Is the day plausible?

- Wave 1 (T1, T3, U1) in parallel fits about 45 min, if the editor is up. Cut T2 for today.
- Recommended order:
  1. Author rules on the baseline: live minus flank ease (picture 3, numbers in Q5).
  2. A2 as one dial run (`scarp_steepness_deg` ~35–40) with reviewer and picture.
  3. U1 with the mirror check and a cliff transect.
  4. Import.
  5. A1 only after the author signs off a new crest-shoulder form.
- A1 is the item most likely to run over. It is a new form, its south target differs from the north, and the generator needs about 20 s per Seed at 10 m plus the full sheet, so each try takes 10–15 min end to end.
- Missing from the plan: the mirror check, the cliff transect, the crest-pick fix in T1, "no crest" counted as a fail, and a per-run author stop.

## Checks run
- Reproduction: scratch live and HEAD `macro.py` + quilt vs `form2_try2` / `baseline_c41975e` Seed 42 exports: median absolute difference 0.06 m, 99th percentile 1.2 m.
- Ablation: 10 variants on Seed 42 and 8 on Seeds 101/202/303. Frozen `gate.check` (Part A and B), the `test_quilt` smoothness measure, closed 25 m west rings, high-ground width (run above the midpoint between crest and row minimum), crest rise-and-fall. Scripts are in the session scratchpad (`review_finish/ablate.py`, `prof.py`, `refs.py`, `plots.py`).
- Not run: the full pipeline export or sheet for the variants, and any Unreal check (MCP down; also out of scope). Mirror and cliff loss stay `unverified`.
