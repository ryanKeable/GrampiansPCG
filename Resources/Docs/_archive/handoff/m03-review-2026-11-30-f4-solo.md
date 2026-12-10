# M03 form 4 visual gate: f4_solo vs base_2a (fresh reviewer, 2026-11-30)

**Plain summary**
- Verdict: **PASS, with one condition.** On all four Seeds the flat apron along the west edge is gone, and the dip slope (the gentle west-facing side of the main ridge) now runs down to the west edge.
- Shape 7, the west dip slope: present on 42, 101, 202 and 303.
- Shape 10, the south lowland strip: present on 42 and 101. It is absent on 202 and 303. On both, the south crest sits 360-860 m from the west edge, so by ruling 17 this goes to the crest-position form and does not fail here.
- The condition: soft, evenly spaced E-W swells (about 600-900 m apart) now run across the new west slope. They are clear on 101 and 303 and faint on 42 and 202. They are the old gully field, now carried to the edge. The brief rules its regularity out of form 4's scope. Re-check them when form 3 (dip valleys) is switched on with form 4. If the orchestrator does not accept that ruling, this run **fails criterion 3**.
- Nothing outside the form's area changed. 400 m east of the crest the change is at most 0.33 m on every Seed. The cliff, apron, floor, hill and spurs look the same.
- Data-gate note: Seed 202's `with_dip_area_percent` drop is **not** mainly the strike shift. Measured at base_2a's strike, f4_solo still reads 33.07 (band 36.57-49.27). The slope change by itself loses the row. On 202 the loss is on the mid dip slope, x 400-2000.
- **Biggest gap from C3:** on C3, valleys and texture run right off the west edge (strongest in the north). On the Seeds, the outer 500-700 m is a smooth ramp with only soft, even swells, and 101's north edge sits about 60 m below C3's.

## Verdicts

| Shape | 42 | 101 | 202 | 303 (held out) |
|---|---|---|---|---|
| 7 West dip slope | present | present (outer strip too smooth) | present | present |
| 10 West edge lowland | present | present (runs north to y≈3000, C3 ≈2300-2500) | absent: ruling 17 (crest x≈360 at y 200, 860 at y 1000) | absent: ruling 17 case (crest x≈620 at y 200, 860 at y 1000) |

| Criterion | Result |
|---|---|
| 1. Shapes on ≥ 2 of 42/101/202, not wrong on the third | PASS: 7 on 3/3. 10 on 42 and 101; absent (not wrong) on 202 |
| 2. Same kind on 303 | PASS: 7 the same kind. 10 absent for the same reason as 202 |
| 3. No new artefact | PASS under the brief's ruling: the even E-W swells are the old gully field. Otherwise FAIL. No terraces, pits, knife edges or seams at the slope foot. |
| 4. Nothing outside the area changed vs base_2a | PASS |

## By-eye differences (written before any numbers)

- **C3:** the dip slope carries its valleys all the way to the west edge, clearest in the north (shape 8). In the south-west, the outer ~300 m is a smoother, slightly flatter-toned strip. It is subtle at 20 m but there.
- **base_2a, all Seeds:** a flat grey apron runs along the whole west edge, 300-700 m wide. This is the fault form 4 must fix.
- **f4_solo, all Seeds:** the apron is gone. The ground west of the gully field is lit like a west-facing slope right to the edge.
  - 42: the south-west keeps a flatter strip; the north is a slope to the edge. Closest to C3.
  - 101: the outer 500-700 m is a smooth, untextured ramp. It is crossed by 5-6 soft E-W light/dark bands, evenly spaced. The texture of the gully field ends at x≈600-700 in a soft line.
  - 202: slope to the edge everywhere. Faint bands. No strip in the south (crest very close to the edge).
  - 303: like 101. Strong, evenly spaced E-W swells across the west third, the most visible artefact in the run. A thin diagonal line in the west strip (x≈200-650, y 1600-2600) is in base_2a too (zoom picture), so it is not new.
- East of the crest: no difference I can see on any Seed.

## Pictures

All are plain hillshade, 315°/45°, ×2, 20 m grids (`relief.tests.gate_sheet`), in `Tools/data/relief_out/f4_solo/review/`. I read every one.

- Form box x 0-2200: `west.jpg` (C3 | 42 | 101 | 202), `west_holdout.jpg` (C3 | 303). Baseline: `base_west.jpg`, `base_west_holdout.jpg`.
- Whole Patch: `patch.jpg`, `patch_holdout.jpg`. Baseline: `base_patch.jpg`, `base_patch_holdout.jpg`.
- Close-ups x 0-1200: `sw.jpg` / `nw.jpg` (+ `_holdout`), `base_sw.jpg`.
- `diff_f4_minus_base.png`: f4_solo minus base_2a for 42 | 101 | 202 | 303 (sqrt-scaled, grey = 0). It shows the E-W bands as the change itself on 101 and 303.
- `z303_base_vs_f4.png`: the 303 west strip, base | f4, showing the diagonal line in both.

## Numbers (opened after the picture verdict)

West edge, x 0-300, median height (m) / slope (°) per 500 m band of y, south first:

| | 0-500 | 500-1000 | 1000-1500 | 1500-2000 | 2000-2500 | 2500-3000 | 3000-3500 | 3500-4000 |
|---|---|---|---|---|---|---|---|---|
| C3 | 330/5 | 322/5 | 322/6 | 329/7 | 345/6 | 370/9 | 397/17 | 437/26 |
| 42 base → f4 | 338/8 → 285/4 | 349/9 → 293/3 | 364/13 → 303/6 | 365/16 → 329/8 | 335/12 → 374/13 | 320/2 → 414/18 | 324/1 → 442/13 | 331/1 → 452/16 |
| 101 | 284/2 → 284/2 | 288/1 → 296/5 | 295/1 → 302/4 | 303/1 → 308/4 | 311/1 → 321/6 | 317/1 → 340/6 | 324/1 → 362/13 | 331/1 → 366/9 |
| 202 | 411/16 → 405/14 | 387/16 → 392/10 | 356/18 → 390/12 | 338/16 → 380/11 | 317/6 → 386/10 | 317/1 → 350/9 | 323/1 → 372/13 | 332/1 → 364/10 |
| 303 | 318/11 → 323/12 | 299/6 → 336/11 | 298/3 → 360/14 | 304/1 → 366/14 | 311/1 → 372/10 | 318/1 → 393/13 | 325/1 → 376/10 | 332/1 → 374/10 |

- Base's north edge sits at 320-332 m and 1° on every Seed, which is the apron. f4's north edge slopes on every Seed.
- 42's profile is closest to C3. 101 stays a lowland (≤ 6°) up to y 3000. 202 and 303 have no strip.
- Fine texture, std of z − gauss(1 cell / 3 cells), at x 0-400 and 400-700: C3 0.60/2.19 and 1.06/4.59. 101 f4: 0.21/1.27 and 0.41/2.14 (too smooth). 42, 202 and 303 are near C3.
- Regularity along y at x 100-400 (autocorrelation peak after removing trends over 300 m): C3 0.28. f4: 42 0.56, 101 0.22, 202 0.52, 303 0.70; base 0.05-0.67. Against D5's "≤ C3 + 0.15" (0.43), three of four Seeds are over. This is a diagnostic only, not the frozen D5 box.
- Outside the area: max |f4 − base| at the crest, +100, +200 and +400 m east of it is 42 22/7.9/0.12/0.05 m, 101 15/0.16/0.13/0.13, 202 27/14/1.4/0.10, 303 41/27/12/0.33. Crest heights shift by −21 to +15 m (p5-p95), and crest positions move by ≤ 100 m. That is the form's own edge, inside the macro blur, which the code's test allows (crest + 5σ).

## The strike-shift test (Seed 202, Part B `with_dip_area_percent`)

I used the gate's own code path: `landforms/gate.py` `measure` → `measure.subwindows` → `facing_stats` per sub-window, then the median. Each sub-window was measured at its own `across_bearing`, then at the other run's bearing. Grids came from the exports (`measures.seed_grid`). My own-strike values match `validation.json` to 0.01.

| Seed | base_2a own | f4_solo own | f4_solo at base strike | base_2a at f4 strike | band |
|---|---|---|---|---|---|
| 202 | 37.71 | **32.72** | **33.07** | 37.36 | 36.57-49.27 |
| 42 | 36.30 (fail) | 37.76 | 34.78 | 38.54 | |
| 101 | 44.65 | 39.25 | 40.28 | 41.85 | |

- **The slope change by itself loses the row on 202.** The strike shift (29.8° → 32.3°) accounts for about 0.35 of the 5-point drop.
- Where the loss is on 202 (with-dip share at base's strike, by x band, base → f4):
  - x 0-400: 62 → 70
  - x 400-800: 66 → 47
  - x 800-1200: 47 → 36
  - x 1200-2000: 26 → 22
  - x > 2000: 36 → 36

  The new edge gains cells; the mid dip slope loses them. My guess is that the reach varies along strike, so the slope now faces more due W/WSW than the measured dip (WNW). This guess is `unverified`.
- 42 goes the other way: its row was failing in base_2a and now passes. That gain is mostly its strike shift (10.8° → −0.4°).

## Ruling 17

I judged with it and mostly agree. In the 20 m C3 picture the south strip is faint: a smoother, flatter tone, not an edge you see at once. Its absence where the crest is 360-860 m from the edge belongs to crest position, not to the reach rule. Two cautions:
- It now excuses two of four Seeds (202 and held-out 303), so shape 10 rests on 42 and 101 alone.
- The reading says "at 20 m: visible". Ruling 17 overrides the reader's checklist, which by VALIDATION §1 only a reader re-run should change. Record that the crest-position form inherits this.

## Code and test (read after the verdict)

- The diff matches the brief:
  - `_west_reach` sets the reach from (crest height − base) / tan(`west_dip_deg`), in real metres converted to strata metres.
  - `_dip_width` uses it as the main dip width.
  - `macro_parts` eases to the base over the reach.
  - `hybrid_parts`' old pick fixes `west_dip_deg=0.0`.
- Why the bands appear (my reading, `unverified` beyond the code): `_post`'s old gully field is masked by `w < wd` and deepens westward (`t / GULLY_FULL_SHARE`). With wd now reaching the edge, the gullies reach the edge too. With `dip_valleys=True`, form 3 replaces this field on k = 0.
- Why the outer strip is smooth: the quilt's detail comes from the old pick, which still sees the flat apron there. So the new slope gets apron-flat detail. This is the 101 smoothness; it is a form 4 consequence.
- `test_west_lowland.py`: 8 passed (64 s). It tests the dial-off hash, nothing east of the crest, the north running to the edge, and the quilt pick east of the crest. **Nothing tests that a south lowland strip exists**, so shape 10 has no scripted check.

## How I checked

- Rendered and read every picture listed above before opening any number.
- Ran four scratch scripts on the exports: diff extent and crest positions; west-edge height and slope bands; texture and regularity; the strike swap through `gate.py` / `measure.py`.
- Ran `pytest relief/tests/test_west_lowland.py`.
- `unverified`: the cause of the 202 facing loss; the D5-style regularity numbers (my own profile, not `form_bands.py`); whether the bands survive with form 3 on.
