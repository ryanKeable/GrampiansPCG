"""Base-step gate (card --procgen-relief--generator, Test & pass 4 and 5): the measures for steps 1 to 4 and the plausible-draw band.
Rules: Resources/Docs/Explainers/m03-relief9-step-gates.md, "Approved rules" (author 2026-11-20). Everything is measured over 0.2 to 3.2 km north,
because C3's crest tracer jumps outside it. Fields are north up (row 0 = north) and 200 x 200, as C3 and as parts 6 to 8 measured them.
The tracers are the part 6 to 8 scratch scripts' (m6_measure, m6_crest, m7_crest_height2, m8_measure, m8_stripe), moved here unchanged.
C3's numbers are measured here with the same functions, not copied from the docs.
"""
import functools
import json
import sys
from dataclasses import replace

import numpy as np
from scipy import ndimage as ndi
from scipy.signal import find_peaks, hilbert

from . import generator as g

C = g.CELL
N = 200                                   # C3's rows and columns
NORTH = np.arange(N)[::-1] * C            # m north of the Patch's south edge, per row
W = (NORTH > 200) & (NORTH < 3200)        # the window
WAVE_SPLIT = 5                            # [PH] cells (100 m): Gaussian that splits the crest's slow wave from its bumps; my pick, not from C3
FACE_U = (150, 300, 500, 800)             # m east of the crest where the face slope's repeat is read
DRAWS = 400                               # draws of the step's noise that size the band (Seeds 1000 to 1399, never judged)


def north_up(r, z):
    """Padded generator array (row 0 = south) to C3's frame: the Patch, north up, 200 x 200."""
    return np.flipud(g.crop(r, z))[:N, :N]


@functools.lru_cache
def c3():
    sys.path.insert(0, str(g.TOOLS))
    from ridges.c3ref import load_c3
    return load_c3()


def stages(r):
    """Steps 2 and 3 (bend, fall) as base() draws them, without the zones and detail: cheap enough for 400 draws. A test checks they equal generate()'s."""
    x, y = g._grid(r)
    v = y[:, 0] - 2000.0
    zz = g.zones(r, v)
    Z, Z0 = g._col(zz), g._col(zz, len(zz["cl"]))
    u, vz = g.frame(r, x, y, Z["cl"][:, 0])
    return {"bend": g.profile(r, u, g.along({**Z0, "cl": Z["cl"]}, v, vz)), "fall": g.profile(r, u, g.along(Z, v, vz))}


# ---- tracers (part 6 to 8)
def crest(z):
    """Crest column per row: highest point of the lightly smoothed field between 400 and 2600 m east, then median and Gaussian smoothed (m6_measure)."""
    zs = ndi.gaussian_filter(z, 2)
    lo, hi = int(400 / C), int(2600 / C)
    cols = ndi.median_filter(lo + zs[:, lo:hi].argmax(1), 15)
    return np.round(ndi.gaussian_filter1d(cols.astype(float), 5)).astype(int)


def crest_height(z, cols):
    """Highest cell within 3 cells of the crest column (m7_crest_height2)."""
    return np.array([z[i, max(c - 3, 0):c + 4].max() for i, c in enumerate(cols)])


def cliff_top(z):
    """x (m) of the cliff top per row: the first east-facing cell steeper than 30 deg (m6_crest)."""
    gy, gx = np.gradient(ndi.gaussian_filter(z, 1.5), C)
    m = (np.degrees(np.arctan(np.hypot(gx, gy))) > 30) & (gx < 0)
    m[:, :20] = False; m[:, 130:] = False
    c = np.where(m.any(1), m.argmax(1), -1).astype(float)
    c[c < 0] = np.nan
    ok = np.isfinite(c)
    return ndi.median_filter(np.interp(np.arange(len(c)), np.arange(len(c))[ok], c[ok]), 15) * C


def line_off(a):
    """The window's values minus their straight-line fit along north."""
    a = np.asarray(a, float)[W]
    return a - np.polyval(np.polyfit(NORTH[W], a, 1), NORTH[W])


def bearing(x, lo=200, hi=3200):
    """Bearing (deg east of north) of a line fitted to x (m east per row) from lo to hi m north."""
    m = W & (NORTH >= lo) & (NORTH < hi)
    return float(np.degrees(np.arctan(np.polyfit(NORTH[m], np.asarray(x, float)[m], 1)[0])))


def slope_deg(z, smooth=0.0):
    gy, gx = np.gradient(ndi.gaussian_filter(z, smooth) if smooth else z, C)
    return np.degrees(np.arctan(np.hypot(gx, gy)))


def period(a):
    """Strongest along-ridge repeat (m) of a series in the window, after a 1 km Gaussian high-pass (m6_measure.period)."""
    a = a[W] - ndi.gaussian_filter1d(a[W], 50)
    f = np.abs(np.fft.rfft(a)) ** 2
    return float(1 / np.fft.rfftfreq(len(a), C)[1 + np.argmax(f[1:])])


def row_change(z, cols):
    """Row-to-row change (detrended std over mean) of face width (to half the relief) and of crest height above the floor (m6_measure.analyse B)."""
    fw, rel = [], []
    for i, c in enumerate(cols):
        row = ndi.gaussian_filter1d(z[i], 1)
        east = row[c:min(c + 125, len(row))]
        rel.append(row[c] - east.min())
        fw.append(np.argmax(east < row[c] - 0.5 * rel[-1]) * C)
    return {k: float(line_off(v).std() / np.mean(np.asarray(v)[W])) for k, v in (("face_width", fw), ("relief", rel))}


# ---- measures per step
def step1(row, i=None):
    """Step 1, one east-west section (heights west to east, 20 m): crest place and height, and the slopes of its bands.
    Cliff: the segments east of the crest steeper than 30 deg, drop over width (as C3's bands were measured). Apron: the segments after the cliff
    down to 1 m above the floor (lowest point east), median. Dip slope: the segments west of the crest above 1 m over the plain, median.
    i: the crest's index (default the highest point)."""
    i = int(row.argmax()) if i is None else int(i)
    d = np.degrees(np.arctan(np.abs(np.diff(row)) / C))          # segment k joins nodes k and k + 1
    k = np.arange(i, len(row) - 1)
    cl = k[d[k] > 30]                                            # cliff segments; the band runs from the first to the last of them
    toe = i + np.argmax(row[i:] <= row[i:].min() + 1.0)
    ap = np.arange(cl.max() + 1, toe) if cl.size else np.arange(0)
    w = np.arange(np.argmax(row[:i] > row[:i].min() + 1.0), i)
    return {"crest_x_m": i * C, "crest_m": float(row[i]),
            "cliff_deg": float(np.degrees(np.arctan((row[cl.min()] - row[cl.max() + 1]) / ((cl.max() + 1 - cl.min()) * C)))) if cl.size else float("nan"),
            "apron_deg": float(np.median(d[ap])) if ap.size else float("nan"), "dip_deg": float(np.median(d[w]))}


def step2(z):
    """Step 2: where the crest runs, read as a bearing + a slow wave + small bumps (author 2026-11-20, part 10; replaced place and bearing per third).
    Bearing: straight-line fit over the window. Wiggle: std off that line. Slow wave: the line-off crest smoothed by WAVE_SPLIT; its repeat
    length is the strongest period of the line-off crest, its swing the largest distance off the line. Bumps: std of what the wave leaves."""
    x = crest(z) * C
    off = line_off(x)
    slow = ndi.gaussian_filter1d(off, WAVE_SPLIT, mode="nearest")
    f = np.abs(np.fft.rfft(off - off.mean()))
    return {"bearing_m": bearing(x), "wiggle_m": float(off.std()), "wave_len_m": float(len(off) * C / (1 + np.argmax(f[1:]))),
            "swing_m": float(np.abs(slow).max()), "bump_m": float((off - slow).std()), "swing_var": swing_var(slow)}


def swing_var(slow, trim=10):
    """How much the slow wave's swing size grows and shrinks along the crest: std over mean of its amplitude (Hilbert envelope), trim rows
    off each end. 0 = every swing the same size. Replaces biggest / smallest swing, which 2 to 4 swings in the window made fragile (author 2026-11-20)."""
    a = np.abs(hilbert(slow))[trim:-trim]
    return float(a.std() / a.mean())


def step3(z):
    """Step 3: how the section changes along the ridge (all part 8 measures, in the window)."""
    cols = crest(z)
    h = crest_height(z, cols)
    hd = line_off(h)
    ct = cliff_top(z)
    gap = ct - cols * C
    hp = gap - ndi.gaussian_filter1d(gap, 40)
    pk, _ = find_peaks(-hp[W], prominence=40, distance=5)
    s = slope_deg(z, 1)
    rows = np.arange(len(cols))
    ctd = line_off(ct)
    return {**row_change(z, cols),
            "slow_drift_m": float(ndi.gaussian_filter1d(hd, 1000 / C / 2.5, mode="nearest").std()),
            "face_repeat_m": [period(s[rows, np.clip(cols + u // 20, 0, z.shape[1] - 1)]) for u in FACE_U],
            "cliff_gap_m": float(np.median(gap[W])), "cliff_gap_p5_p95_m": [float(np.percentile(gap[W], q)) for q in (5, 95)],
            "cliff_wiggle_m": float((np.percentile(ctd, 95) - np.percentile(ctd, 5)) / 2),
            "bays": int(len(pk)),
            "link_600w": float(np.corrcoef(hd, line_off(z[rows, np.clip(cols - 30, 0, None)]))[0, 1])}


def step4(z3, z4):
    """Step 4: rounding. Crest move and height drop from step 3 (window medians); median slope, after rounding, of step 3's cliff cells
    (steeper than 30 deg, east-facing, within 800 m east of the crest)."""
    c3_, c4_ = crest(z3), crest(z4)
    s3, s4 = slope_deg(z3), slope_deg(z4)
    u = np.arange(z3.shape[1])[None, :] - c3_[:, None]
    m = (s3 > 30) & (np.gradient(z3, axis=1) < 0) & (u >= 0) & (u <= 40) & W[:, None]
    return {"move_m": float(np.median(np.abs(c4_ - c3_)[W]) * C),
            "drop_m": float(np.median((crest_height(z3, c3_) - crest_height(z4, c4_))[W])),
            "cliff_deg": float(np.median(s4[m]))}


def schema(r, z, keys):
    """Schema rows (Tools/landforms check) on the Patch crop of a padded array: {key: (value, pass)}."""
    sys.path.insert(0, str(g.TOOLS))
    import ridges.c3ref  # noqa: F401  puts Tools/landforms on the path
    import check
    summary, ok = check.check_field(np.flipud(g.crop(r, z)), f"relief_step_seed{r.seed}")
    flat = {k: v for d in summary["attributes"].values() for k, v in d.items()}
    return {k: (flat[k], ok[k]) for k in keys}


# ---- C3 and the band
@functools.lru_cache
def c3_numbers():
    return {**step2(c3()), **step3(c3())}


@functools.lru_cache
def draws(step, n=DRAWS):
    """The step's measures for n redraws of its noise (Seeds 1000 on, the recipe's own dials). step 2: the wander; step 3: all step-3 noise."""
    f = {2: step2, 3: step3}[step]
    # swing_tips=(): the bands keep the spread of Seed-drawn swings; only the recipe follows C3's tips
    out = [f(north_up(rr, stages(rr)["bend" if step == 2 else "fall"])) for rr in (replace(g.Recipe(), seed=1000 + k, swing_tips=()) for k in range(n))]
    return {k: np.array([o[k] for o in out]) for k in out[0]}


def band(c3_value, values, kind):
    """Plausible-draw band (Q1): the 5th to 95th percentile spread of the draws moved onto C3's number.
    kind 'size' (spreads, percentages): multiplicative; 'shift' (angles, links, counts): additive."""
    p5, p95, m = np.percentile(values, 5), np.percentile(values, 95), np.mean(values)
    return (c3_value * p5 / m, c3_value * p95 / m) if kind == "size" else (c3_value + p5 - m, c3_value + p95 - m)


# ---- the gate: one entry per approved rule, each a list of (label, value, lo, hi); a rule passes when every value is inside
INF = float("inf")


@functools.lru_cache
def fields(seed=42):
    r = replace(g.C3_PRESET, seed=seed)       # the gate judges the C3 preset beside C3 (methods plan Q2)
    st = {}
    g.generate(r, st)
    return r, st


@functools.lru_cache
def _ranges():
    return json.loads((g.TOOLS.parent / "Resources" / "Schemas" / "landforms" / "c3-ranges.schema.json").read_text())


def schema_range(key):
    """C3's range for a schema row, from Resources/Schemas/landforms/c3-ranges.schema.json."""
    def find(d):
        if isinstance(d, dict):
            if key in d and isinstance(d[key], dict) and "minimum" in d[key]:
                return d[key]["minimum"], d[key]["maximum"]
            for v in d.values():
                if (f := find(v)) is not None:
                    return f
        return None
    return find(_ranges())


@functools.lru_cache
def c3_band_slopes():
    """C3's cliff and apron slopes: step1() on every row in the window (crest from the tracer), the middle 50 % (p25 to p75) of the rows
    (author 2026-11-20, part 10: the project's per-instance rule, narrowed from p10-p90; the part 4 numbers 29-34 / 9-17 could not be reproduced)."""
    z = c3()
    cols = crest(z)
    m = [step1(z[i, :min(cols[i] + 125, N)], cols[i]) for i in range(N)]
    out = {}
    for k in ("cliff_deg", "apron_deg"):
        v = np.array([q[k] for q in m])[W]
        out[k] = tuple(float(p) for p in np.nanpercentile(v, (25, 75)))
    return out


@functools.lru_cache
def gate(step):
    r, st = fields()
    up = {k: north_up(r, v) for k, v in st.items()}
    c = c3_numbers()
    if step == 1:
        m, b = step1(up["ramp"][N // 2]), c3_band_slopes()
        return {"crest place and height": [("crest x (m E)", m["crest_x_m"], r.crest_x_m - C, r.crest_x_m + C),
                                           ("crest height (m)", m["crest_m"], r.crest_m - 1, r.crest_m + 1)],
                "band slopes": [("cliff (deg)", m["cliff_deg"], *b["cliff_deg"]), ("apron (deg)", m["apron_deg"], *b["apron_deg"]),
                                ("dip-slope median (deg)", m["dip_deg"], *schema_range("with_dip_median_slope_deg"))]}
    if step == 2:
        m, d = step2(up["bend"]), draws(2)
        size = lambda k: band(c[k], d[k], "size")
        return {"master bearing": [("whole window (deg)", m["bearing_m"], *band(c["bearing_m"], d["bearing_m"], "shift"))],
                "crest wiggle": [("std off the line (m)", m["wiggle_m"], *size("wiggle_m"))],
                "wave repeat length": [("strongest period (m)", m["wave_len_m"], *size("wave_len_m"))],
                "biggest swing": [("slow wave, most off the line (m)", m["swing_m"], *size("swing_m"))],
                "swing size variation": [("std / mean of swing size", m["swing_var"], *size("swing_var"))],
                # author 2026-11-21: sizes matched but places did not (0.08). 0.7 is [PH], my pick
                "follows C3's crest": [("point-by-point match (1 = same line)", float(np.corrcoef(line_off(crest(up["bend"]) * C), line_off(crest(c3()) * C))[0, 1]), 0.7, 1.0)]}   # bumps: measured (bump_m) but judged on the final field, not here (author 2026-11-20: step 2's bumps are tracer snapping)
    if step == 3:
        m, d = step3(up["fall"]), draws(3)
        rows = schema(r, st["fall"], ("strike_deg", "crest_height_median_m", "crest_height_max_m"))
        return {"strike": [("strike (deg)", rows["strike_deg"][0], *schema_range("strike_deg"))],
                "crest median and max": [(f"{k} (m)", rows[f"crest_height_{k}_m"][0], *schema_range(f"crest_height_{k}_m")) for k in ("median", "max")],
                "face width change": [("row to row (share)", m["face_width"], *band(c["face_width"], d["face_width"], "size"))],
                "crest height change": [("row to row (share)", m["relief"], *band(c["relief"], d["relief"], "size"))],
                "slow crest-height drift": [("std (m)", m["slow_drift_m"], *band(c["slow_drift_m"], d["slow_drift_m"], "size"))],
                "face-slope repeat": [(f"{u} m east (m)", m["face_repeat_m"][i], 1000.0, INF) for i, u in enumerate(FACE_U)],
                "cliff top median": [("m east of the crest", m["cliff_gap_m"], *c["cliff_gap_p5_p95_m"])],
                "cliff-top wiggle": [("half p5-p95 spread (m)", m["cliff_wiggle_m"], *band(c["cliff_wiggle_m"], d["cliff_wiggle_m"], "size"))],
                "bays deeper than 40 m": [("count", m["bays"], *band(c["bays"], d["bays"], "shift"))],
                "link 600 m west": [("line off", m["link_600w"], -INF, band(c["link_600w"], d["link_600w"], "shift")[1])]}
    if step == 4:
        m = step4(up["fall"], up["round"])
        return {"crest sharpness": [("E3 (m)", schema(r, st["round"], ("crest_sharpness_m",))["crest_sharpness_m"][0], *schema_range("crest_sharpness_m"))],
                "crest stays put": [("move, median (m)", m["move_m"], 0.0, C), ("height drop, median (m)", m["drop_m"], -INF, 20.0)],
                "cliff band slope": [("median (deg)", m["cliff_deg"], *c3_band_slopes()["cliff_deg"])]}
    raise ValueError(step)


def failed(step, rule):
    """The rule's values outside their range (nan counts as outside)."""
    return [(k, v, lo, hi) for k, v, lo, hi in gate(step)[rule] if not (v is not None and lo <= v <= hi)]


def report(step):
    """Prints every number for a step: value, range, pass or FAIL."""
    for rule, rows in gate(step).items():
        for k, v, lo, hi in rows:
            ok = v is not None and lo <= v <= hi
            print(f"step {step} | {rule:34s} | {k:26s} | {v:9.3f} | {lo:9.3f} to {hi:9.3f} | {'pass' if ok else 'FAIL'}")


if __name__ == "__main__":
    for st_ in map(int, sys.argv[1:] or ["1"]):
        report(st_)
