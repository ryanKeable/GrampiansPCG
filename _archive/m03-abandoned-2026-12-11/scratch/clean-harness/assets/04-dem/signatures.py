"""Read-only signature checks for ticket 04: which procedural process could have made C3?

Usage: python signatures.py <dem.tif> <out_dir>
Reads the DEM, writes pictures and sig_numbers.json. Nothing here generates terrain.
Every threshold below was fixed before the first run. The numbers diagnose; the pictures are
for the author.

(a) Noise (P3). Plane-removed, Hann-windowed 2-D power spectrum of C3 and C5 (10 m).
    Anisotropy = power in the 200-2000 m band in the strongest 30-degree direction sector
    over the weakest, compared with 20 isotropic fBm fields of the same radial slope.
    RULES OUT isotropic noise if the cell's anisotropy is above all 20 fBm values.
(b) Stream power (P2). Ring at 20 m, priority-flood fill (epsilon), D8 on the filled surface,
    drainage area. Channels: A >= 0.05 km^2. Slope-area fit log S = log ks - theta log A
    (binned medians) on C3's west (dip-slope) channels, and chi-z for the streams that leave
    C3's west edge, theta scanned 0.1-0.9 for the straightest pooled chi-z line.
    RULES OUT steady-state stream power if the best pooled chi-z R^2 < 0.8 or the slope-area
    theta lies outside 0.2-0.9 (slope not falling with area like a river profile).
(c) Placement vs rhythm (P1 placed layer; periodic noise). 16 km strip along the ridge
    (DEM rows 2800-4400), crest path as in D1. Along-strike line 600 m west of the crest,
    20 m grid, sigma 40 m, minus a 1 km running mean. Valleys: minima that are the lowest
    point within +-150 m and at least 10 m below the lower of the flanking maxima.
    Spacing CV: < 0.25 = rhythmic (RULES OUT independent placement; supports periodic noise
    or a comb); 0.25-0.8 = placed with a minimum gap; > 0.8 = Poisson-like.
(d) Cliff and apron (P4, talus or debris fan). Each C3 row at 20 m, from the D1 crest east:
    cliff = cells within 800 m east of the crest steeper than 25 deg; foot = the eastmost;
    cliff height = crest z - foot z. Apron = from the foot east until 3 cells in a row are
    under 3 deg (or the row's lowest point within 3 km). Width, mean slope.
    RULES OUT angle-of-repose talus if the median apron slope is < 20 deg;
    RULES OUT a cliff-fed apron if Spearman rho(cliff height, apron width) < 0.2.
(e) Copied texture (P1 texture layer; P5 in part). Detail = z20 - Gaussian(120 m).
    320 m patches (16 x 16 at 20 m), mean removed. C3 patches (stride 160 m) are matched
    against a library from the ring outside C3 plus a 400 m buffer (stride 80 m). Relative
    error = |p - q| / |p|. Control: the same C3 patches after phase randomisation (same
    spectrum, random phase; seed 0). RULES OUT "texture recurs in the neighbours" if the real
    patches' median best error is not lower than the control's.
"""
import heapq
import json
import sys

import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NUM = {}


def blur(a, sigma_px):
    r = int(np.ceil(3 * sigma_px))
    x = np.arange(-r, r + 1)
    k = np.exp(-0.5 * (x / sigma_px) ** 2)
    k /= k.sum()
    p = np.pad(a, r, mode="reflect")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)


def bm(a, k=2):
    h, w = a.shape
    return a[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def running_mean(v, n):
    h = n // 2
    c = np.cumsum(np.pad(v, (h, h), mode="edge"))
    c = np.concatenate([[0], c])
    return (c[n:] - c[:-n]) / n


def spearman(a, b):
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


# ---------------- (a) spectrum and anisotropy ----------------
def spectrum_stats(z, cell=10.0):
    n = z.shape[0]
    yy, xx = np.mgrid[0:n, 0:n]
    A = np.c_[xx.ravel(), yy.ravel(), np.ones(n * n)]
    coef, *_ = np.linalg.lstsq(A, z.ravel(), rcond=None)
    d = z - (A @ coef).reshape(n, n)
    w = np.outer(np.hanning(n), np.hanning(n))
    P = np.abs(np.fft.fftshift(np.fft.fft2(d * w))) ** 2
    f = np.fft.fftshift(np.fft.fftfreq(n, cell))
    FX, FY = np.meshgrid(f, f)
    FR = np.hypot(FX, FY)
    band = (FR >= 1 / 2000) & (FR <= 1 / 200)
    ang = (np.degrees(np.arctan2(FY, FX)) % 180)
    sectors = [P[band & (ang >= s) & (ang < s + 30)].sum() for s in range(0, 180, 30)]
    aniso = max(sectors) / min(sectors)
    # radial slope over 100-2000 m
    fb = np.logspace(np.log10(1 / 2000), np.log10(1 / 100), 15)
    pr, fc = [], []
    for lo, hi in zip(fb[:-1], fb[1:]):
        m = (FR >= lo) & (FR < hi)
        if m.any():
            pr.append(P[m].mean()); fc.append(np.sqrt(lo * hi))
    beta = -np.polyfit(np.log10(fc), np.log10(pr), 1)[0]
    strongest = int(np.argmax(sectors)) * 30 + 15
    return aniso, beta, strongest, (np.array(fc), np.array(pr))


def fbm(n, beta, rng):
    f = np.fft.fftfreq(n)
    FX, FY = np.meshgrid(f, f)
    FR = np.hypot(FX, FY)
    FR[0, 0] = 1
    amp = FR ** (-beta / 2)
    amp[0, 0] = 0
    ph = np.exp(2j * np.pi * rng.random((n, n)))
    return np.real(np.fft.ifft2(amp * ph))


def check_a(dem, out):
    cells = {"c3": dem[3600:4000, 2800:3200], "c5": dem[2800:3200, 2800:3200]}
    res = {}
    fig, ax = plt.subplots(figsize=(6, 4))
    for name, z in cells.items():
        an, beta, sdir, (fc, pr) = spectrum_stats(z)
        rng = np.random.default_rng(0)
        null = [spectrum_stats(fbm(400, beta, rng))[0] for _ in range(20)]
        res[name] = {"anisotropy": an, "radial_beta": beta, "strongest_sector_deg_from_x": sdir,
                     "fbm_anisotropy_min_max": [min(null), max(null)],
                     "isotropic_noise_ruled_out": bool(an > max(null))}
        ax.loglog(1 / fc, pr, "o-", label=f"{name.upper()} (beta {beta:.2f})")
    ax.invert_xaxis(); ax.set_xlabel("wavelength (m)"); ax.set_ylabel("power")
    ax.legend(); ax.set_title("(a) radial spectrum, 10 m DEM")
    fig.tight_layout(); fig.savefig(f"{out}/sig_a_spectrum.png", dpi=110); plt.close(fig)
    NUM["a_noise"] = res


# ---------------- (b) stream power ----------------
def flow(z, cell):
    nr, nc = z.shape
    zf = z.copy()
    seen = np.zeros_like(z, bool)
    h = []
    for r in range(nr):
        for c in (0, nc - 1):
            heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
    for c in range(1, nc - 1):
        for r in (0, nr - 1):
            heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    while h:
        zc, r, c = heapq.heappop(h)
        for dr, dc in nb:
            rr, cc = r + dr, c + dc
            if 0 <= rr < nr and 0 <= cc < nc and not seen[rr, cc]:
                seen[rr, cc] = True
                zf[rr, cc] = max(z[rr, cc], zc + 1e-4)
                heapq.heappush(h, (zf[rr, cc], rr, cc))
    # D8 steepest descent on the filled surface
    pad = np.pad(zf, 1, constant_values=np.inf)
    best = np.zeros_like(zf); rec = -np.ones(zf.shape, int)
    idx = np.arange(nr * nc).reshape(nr, nc)
    for dr, dc in nb:
        d = cell * np.hypot(dr, dc)
        nbz = pad[1 + dr:1 + dr + nr, 1 + dc:1 + dc + nc]
        s = (zf - nbz) / d
        ok = s > best
        best = np.where(ok, s, best)
        rr = np.clip(np.arange(nr)[:, None] + dr, 0, nr - 1)
        cc = np.clip(np.arange(nc)[None, :] + dc, 0, nc - 1)
        rec = np.where(ok, idx[rr, cc], rec)
    order = np.argsort(-zf.ravel())
    A = np.full(nr * nc, cell * cell)
    recf = rec.ravel()
    for i in order:
        j = recf[i]
        if j >= 0:
            A[j] += A[i]
    dist = np.zeros(nr * nc)
    has = recf >= 0
    rr_, cc_ = np.divmod(np.arange(nr * nc), nc)
    rr2, cc2 = np.divmod(np.where(has, recf, 0), nc)
    dist[has] = cell * np.hypot((rr_ - rr2)[has], (cc_ - cc2)[has])
    return zf, recf, A.reshape(nr, nc), dist, order


def check_b(dem, out):
    cell = 20.0
    z = bm(dem[3200:4400, 2400:3600])           # ring at 20 m, 600 x 600
    zf, rec, A, dist, order = flow(z, cell)
    nr, nc = z.shape
    c3 = np.zeros_like(z, bool); c3[200:400, 200:400] = True
    # crest per row in C3 from the large form (as D1): west of crest = dip slope
    L = blur(z, 6.0)
    crest = np.array([200 + 40 + int(np.argmax(L[r, 240:290])) for r in range(nr)])
    west = np.zeros_like(c3)
    for r in range(200, 400):
        west[r, 200:crest[r] - 3] = True
    chan = A >= 0.05e6
    zr = zf.ravel(); Ar = A.ravel()
    S = np.zeros(nr * nc)
    ok = rec >= 0
    S[ok] = (zr[ok] - zr[rec[ok]]) / np.maximum(dist[ok], 1)
    sel = (chan & west).ravel() & (S > 1e-3)
    la, ls = np.log10(Ar[sel]), np.log10(S[sel])
    bins = np.linspace(la.min(), la.max(), 12)
    bc, bmed = [], []
    for lo, hi in zip(bins[:-1], bins[1:]):
        m = (la >= lo) & (la < hi)
        if m.sum() >= 5:
            bc.append((lo + hi) / 2); bmed.append(np.median(ls[m]))
    theta_sa = -np.polyfit(bc, bmed, 1)[0]

    # chi on streams leaving C3's west edge (column 200 of the ring grid, rows 200-400)
    outlets = [r * nc + 200 for r in range(200, 400) if chan[r, 200] and rec[r * nc + 200] >= 0
               and rec[r * nc + 200] % nc < 200]
    basin = -np.ones(nr * nc, int)
    for o in outlets:
        basin[o] = o
    for i in order[::-1]:                       # low to high: receivers first
        j = rec[i]
        if basin[i] < 0 and j >= 0 and basin[j] >= 0 and (i % nc) >= 200:
            basin[i] = basin[j]
    A0 = 1e6
    best = (None, -1, None)
    oset = set(outlets)
    up = [i for i in order[::-1] if basin[i] >= 0 and i not in oset and rec[i] >= 0]
    for th in np.arange(0.1, 0.91, 0.05):
        chi = np.zeros(nr * nc)
        inc = (A0 / Ar) ** th * dist
        for i in up:
            chi[i] = chi[rec[i]] + inc[i]
        m = (basin >= 0) & chan.ravel()
        zz = zr[m] - zr[basin[m]]
        x = chi[m]
        if len(x) < 20:
            continue
        r2 = np.corrcoef(x, zz)[0, 1] ** 2
        if r2 > best[1]:
            best = (th, r2, (x, zz, basin[m], chi))
    th, r2, (x, zz, bid, chi) = best
    # per-stream steepness spread
    ks = []
    for o in np.unique(bid):
        mm = bid == o
        if mm.sum() >= 15:
            ks.append(np.polyfit(x[mm], zz[mm], 1)[0])
    NUM["b_stream_power"] = {
        "slope_area_theta_west_channels": float(theta_sa),
        "chi_best_theta": float(th), "chi_pooled_R2": float(r2),
        "streams_leaving_C3_west_edge": len(outlets), "streams_with_15plus_channel_cells": len(ks),
        "ks_per_stream_m_per_chi_min_median_max": [float(min(ks)), float(np.median(ks)), float(max(ks))] if ks else None,
        "fill_depth_C3_max_m": float((zf - z)[c3].max()),
        "fill_area_C3_over_2m_share": float(((zf - z)[c3] > 2).mean()),
        "steady_state_stream_power_ruled_out": bool(r2 < 0.8 or not (0.2 <= theta_sa <= 0.9)),
    }
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    axs[0].scatter(la, ls, s=2, alpha=0.3); axs[0].plot(bc, bmed, "r-o")
    axs[0].set_xlabel("log10 drainage area (m^2)"); axs[0].set_ylabel("log10 slope")
    axs[0].set_title(f"(b) C3 dip-slope channels: slope-area, theta {theta_sa:.2f}")
    for o in np.unique(bid):
        mm = bid == o
        axs[1].plot(x[mm], zz[mm], ".", ms=2)
    axs[1].set_xlabel(f"chi (m), theta {th:.2f}"); axs[1].set_ylabel("height above outlet (m)")
    axs[1].set_title(f"(b) chi-z, streams leaving C3's west edge, R2 {r2:.2f}")
    fig.tight_layout(); fig.savefig(f"{out}/sig_b_streams.png", dpi=110); plt.close(fig)
    # map of channels on C3
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.imshow(L[200:400, 200:400], cmap="gray", extent=[0, 4000, 0, 4000])
    cm = np.where(chan[200:400, 200:400], np.log10(A[200:400, 200:400]), np.nan)
    ax.imshow(cm, cmap="Blues", extent=[0, 4000, 0, 4000], alpha=0.9)
    ax.plot((crest[200:400] - 200) * 20 + 10, 4000 - (np.arange(200) * 20 + 10), "r-", lw=1)
    ax.set_title("(b) C3 channels (A >= 0.05 km2) and crest"); fig.tight_layout()
    fig.savefig(f"{out}/sig_b_channels.png", dpi=110); plt.close(fig)


# ---------------- crest path for the 16 km strip (as D1) ----------------
def strip_crest(dem):
    R0, C0 = 2800, 2400
    z = bm(dem[2800:4400, 2400:3800])
    L = blur(z, 6.0)
    nr, nc = L.shape
    sr, sc = (3655 - R0) // 2, (2933 - C0) // 2
    crest = np.zeros(nr, int); crest[sr] = sc
    for step in (-1, 1):
        r, c = sr + step, sc
        while 0 <= r < nr:
            lo, hi = max(0, c - 15), min(nc, c + 16)
            c = lo + int(np.argmax(L[r, lo:hi])); crest[r] = c; r += step
    cf = running_mean(np.array([np.median(crest[max(0, i - 7):i + 8]) for i in range(nr)]), 15)
    return z, cf


def check_c(dem, out, z, cf):
    nr = z.shape[0]
    Z = blur(z, 2.0)
    res = {}
    fig, axs = plt.subplots(2, 1, figsize=(11, 6))
    for k, off_m in enumerate((600, 400)):
        line = np.array([np.interp(cf[r] - off_m / 20, np.arange(z.shape[1]), Z[r]) for r in range(nr)])
        det = line - running_mean(line, 51)
        mins = []
        for r in range(7, nr - 7):
            if det[r] == det[r - 7:r + 8].min():
                left = det[max(0, r - 40):r].max() if r > 0 else det[r]
                right = det[r + 1:r + 41].max()
                if min(left, right) - det[r] >= 10:
                    mins.append(r)
        ym = np.array(mins) * 20.0                # metres south of the strip's north edge
        sp = np.diff(ym)
        cv = float(sp.std() / sp.mean()) if len(sp) > 2 else None
        in_c3 = [16000 - y for y in ym]           # metres north of the strip's south edge
        # strip south edge = DEM row 4400; C3 = rows 3600-4000 -> 4-8 km north of the south edge
        c3_y = sorted(round(v - 4000) for v in in_c3 if 4000 <= v < 8000)
        res[f"offset_{off_m}m_west"] = {
            "valleys_found": len(ym), "spacing_m_min_median_max": [float(sp.min()), float(np.median(sp)), float(sp.max())] if len(sp) else None,
            "spacing_cv": cv, "C3_valley_y_m": c3_y,
            "verdict": None if cv is None else ("rhythmic" if cv < 0.25 else "placed with a minimum gap" if cv <= 0.8 else "Poisson-like")}
        axs[k].plot(16000 - np.arange(nr) * 20.0, det, "k-", lw=1)
        axs[k].plot(16000 - ym, det[mins], "rv")
        axs[k].axvspan(4000, 8000, color="orange", alpha=0.15, label="C3")
        axs[k].axvspan(12000, 16000, color="green", alpha=0.1, label="C5")
        axs[k].set_title(f"(c) line {off_m} m west of the crest, detrended; red = valleys; CV {cv:.2f}")
        axs[k].set_xlabel("metres north of the ring's south edge"); axs[k].legend(loc="upper left")
    fig.tight_layout(); fig.savefig(f"{out}/sig_c_spacing.png", dpi=110); plt.close(fig)
    NUM["c_placement"] = res


def check_d(dem, out, z, cf):
    rows = range((3600 - 2800) // 2, (4000 - 2800) // 2)    # C3 rows in the strip
    out_rows = []
    for r in rows:
        prof = z[r]
        c0 = int(round(cf[r]))
        s = np.degrees(np.arctan(np.abs(np.gradient(prof, 20.0))))
        east = s[c0:c0 + 40]
        steep = np.where(east > 25)[0]
        if len(steep) == 0:
            continue
        foot = c0 + steep.max()
        hgt = prof[c0:c0 + 5].max() - prof[foot]
        seg = prof[foot:foot + 150]
        lowest = foot + int(np.argmin(seg))
        end = lowest
        ss = s[foot + 1:lowest]
        for i in range(len(ss) - 2):
            if (ss[i:i + 3] < 3).all():
                end = foot + 1 + i; break
        width = (end - foot) * 20.0
        if width <= 0:
            continue
        slope = np.degrees(np.arctan((prof[foot] - prof[end]) / width))
        y = 4000 - (r - rows.start) * 20 - 10
        out_rows.append((y, hgt, width, slope))
    a = np.array(out_rows)
    rho_w = spearman(a[:, 1], a[:, 2]); rho_s = spearman(a[:, 1], a[:, 3])
    NUM["d_cliff_apron"] = {
        "rows_measured": len(a),
        "cliff_height_m_p10_median_p90": [float(v) for v in np.percentile(a[:, 1], [10, 50, 90])],
        "apron_width_m_p10_median_p90": [float(v) for v in np.percentile(a[:, 2], [10, 50, 90])],
        "apron_slope_deg_p10_median_p90": [float(v) for v in np.percentile(a[:, 3], [10, 50, 90])],
        "spearman_cliff_height_vs_apron_width": rho_w,
        "spearman_cliff_height_vs_apron_slope": rho_s,
        "angle_of_repose_talus_ruled_out": bool(np.median(a[:, 3]) < 20),
        "cliff_fed_apron_ruled_out": bool(rho_w < 0.2),
    }
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
    axs[0].plot(a[:, 0], a[:, 1], "k-", label="cliff height"); axs[0].plot(a[:, 0], a[:, 2] / 5, "b-", label="apron width / 5")
    axs[0].set_xlabel("y in C3 (m)"); axs[0].legend(); axs[0].set_title("(d) along the ridge")
    axs[1].scatter(a[:, 1], a[:, 2], s=6); axs[1].set_xlabel("cliff height (m)"); axs[1].set_ylabel("apron width (m)")
    axs[1].set_title(f"rho {rho_w:.2f}")
    axs[2].scatter(a[:, 1], a[:, 3], s=6); axs[2].set_xlabel("cliff height (m)"); axs[2].set_ylabel("apron slope (deg)")
    axs[2].set_title(f"rho {rho_s:.2f}")
    fig.tight_layout(); fig.savefig(f"{out}/sig_d_cliff_apron.png", dpi=110); plt.close(fig)


def check_e(dem, out):
    z = bm(dem[3200:4400, 2400:3600])           # ring at 20 m
    det = z - blur(z, 6.0)
    n = 16
    def patches(a, rows, cols, stride, mask=None):
        P, pos = [], []
        for r in range(rows[0], rows[1] - n + 1, stride):
            for c in range(cols[0], cols[1] - n + 1, stride):
                if mask is not None and mask[r:r + n, c:c + n].any():
                    continue
                p = a[r:r + n, c:c + n].ravel(); P.append(p - p.mean()); pos.append((r, c))
        return np.array(P), pos
    excl = np.zeros(z.shape, bool); excl[180:420, 180:420] = True   # C3 plus 400 m
    lib, _ = patches(det, (0, 600), (0, 600), 4, excl)
    q, _ = patches(det, (200, 400), (200, 400), 8)
    # control: phase-randomised C3 detail (same spectrum)
    d3 = det[200:400, 200:400]
    F = np.fft.fft2(d3)
    rng = np.random.default_rng(0)
    ph = np.angle(np.fft.fft2(rng.standard_normal(d3.shape)))
    ctrl = np.real(np.fft.ifft2(np.abs(F) * np.exp(1j * ph)))
    qc, _ = patches(ctrl, (0, 200), (0, 200), 8)
    def best_err(Q):
        l2 = (lib ** 2).sum(1)
        e = []
        for i in range(0, len(Q), 64):
            B = Q[i:i + 64]
            d2 = (B ** 2).sum(1)[:, None] + l2[None, :] - 2 * B @ lib.T
            e.extend(np.sqrt(np.maximum(d2.min(1), 0)) / np.sqrt((B ** 2).sum(1)))
        return np.array(e)
    er, ec = best_err(q), best_err(qc)
    NUM["e_texture"] = {
        "library_patches": len(lib), "c3_patches": len(q),
        "best_rel_error_real_p10_median_p90": [float(v) for v in np.percentile(er, [10, 50, 90])],
        "best_rel_error_control_p10_median_p90": [float(v) for v in np.percentile(ec, [10, 50, 90])],
        "texture_recurs_ruled_out": bool(np.median(er) >= np.median(ec)),
    }
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(er, bins=30, alpha=0.6, label="C3 detail"); ax.hist(ec, bins=30, alpha=0.6, label="control: same spectrum, random phase")
    ax.set_xlabel("best match error in the ring (relative)"); ax.legend(); ax.set_title("(e) does C3's detail recur in the ring?")
    fig.tight_layout(); fig.savefig(f"{out}/sig_e_texture.png", dpi=110); plt.close(fig)


def main(dem_path, out):
    dem = np.array(Image.open(dem_path), dtype=np.float64)
    check_a(dem, out)
    check_b(dem, out)
    z, cf = strip_crest(dem)
    check_c(dem, out, z, cf)
    check_d(dem, out, z, cf)
    check_e(dem, out)
    with open(f"{out}/sig_numbers.json", "w") as f:
        json.dump(NUM, f, indent=1)
    print(json.dumps(NUM, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
