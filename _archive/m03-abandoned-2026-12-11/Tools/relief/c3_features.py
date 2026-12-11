"""C3 feature survey: directional, curvature and drainage pictures of C3 (and later its neighbours).
Read-only on the DEM. Held-out windows are never read (A is masked by bounds when the ring is used)."""
import json, sys, heapq
from pathlib import Path
import numpy as np
import rasterio
from rasterio.windows import from_bounds
from scipy import ndimage as ndi
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TOOLS = Path(__file__).resolve().parents[1]
DEM = TOOLS / "data" / "grampians_clip_dem10m.tif"
OUT = TOOLS / "data" / "relief_out" / "c3_features"
C3 = (2277160.0, 2458130.0, 2281160.0, 2462130.0)
STRIKE = 4.7  # deg east of north, from c3_measure (existing schema)


def read(bounds):
    with rasterio.open(DEM) as f:
        z = f.read(1, window=from_bounds(*bounds, transform=f.transform)).astype(float)
    return z  # row 0 = north, 10 m


def png_field(path):
    from PIL import Image
    a = np.asarray(Image.open(path)).astype(float) / 65535 * 1000.0
    return np.flipud(a)[:200, :200]  # row 0 south in file -> north-up


def hillshade(z, cell, az=315, alt=45):
    gy, gx = np.gradient(z, cell)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    a, b = np.radians(az), np.radians(alt)
    return np.clip(np.sin(b) * np.cos(slope) + np.cos(b) * np.sin(slope) * np.cos(a - aspect - np.pi / 2), 0, 1)


def slope_aspect(z, cell):
    gy, gx = np.gradient(z, cell)  # gy: change per row (southward)
    s = np.degrees(np.arctan(np.hypot(gx, gy)))
    asp = (np.degrees(np.arctan2(-gx, gy)) + 360) % 360  # downslope direction, 0 = north, 90 = east
    return s, asp


def curvatures(z, cell, sigma=1.5):
    zs = ndi.gaussian_filter(z, sigma)
    zy, zx = np.gradient(zs, cell)
    zyy, zyx = np.gradient(zy, cell)
    zxy, zxx = np.gradient(zx, cell)
    p = zx**2 + zy**2 + 1e-12
    prof = -(zxx * zx**2 + 2 * zxy * zx * zy + zyy * zy**2) / (p * np.sqrt(1 + p) ** 3)
    plan = -(zxx * zy**2 - 2 * zxy * zx * zy + zyy * zx**2) / (p ** 1.5)
    return prof, plan


def flow(z, cell):
    """Priority-flood fill then D8 accumulation (area in m2) and receiver direction."""
    h, w = z.shape
    filled = z.copy(); seen = np.zeros_like(z, bool); pq = []
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    gap = np.isnan(z); seen |= gap
    edge = np.zeros_like(seen); edge[[0, -1], :] = True; edge[:, [0, -1]] = True
    edge |= ndi.binary_dilation(gap) & ~gap  # cells next to a masked area drain out there
    for r, c in zip(*np.nonzero(edge & ~gap)):
        heapq.heappush(pq, (z[r, c], r, c)); seen[r, c] = True
    while pq:
        e, r, c = heapq.heappop(pq)
        for dr, dc in nb:
            rr, cc = r + dr, c + dc
            if 0 <= rr < h and 0 <= cc < w and not seen[rr, cc]:
                seen[rr, cc] = True
                filled[rr, cc] = max(z[rr, cc], e + 1e-4)
                heapq.heappush(pq, (filled[rr, cc], rr, cc))
    best = np.zeros_like(z); rec = -np.ones((h, w), int)
    pad = np.pad(filled, 1, constant_values=np.inf)
    for k, (dr, dc) in enumerate(nb):
        drop = (filled - pad[1 + dr:1 + dr + h, 1 + dc:1 + dc + w]) / (cell * np.hypot(dr, dc))
        better = drop > best
        best[better] = drop[better]; rec[better] = k
    acc = np.where(gap, np.nan, cell * cell).ravel()
    filled[gap] = np.nan
    order = np.argsort(-np.nan_to_num(filled, nan=-1e9), axis=None)
    recf = rec.ravel()
    for i in order:
        k = recf[i]
        if k >= 0:
            r, c = divmod(i, w); dr, dc = nb[k]
            acc[(r + dr) * w + c + dc] += acc[i]
    bearing = np.full((h, w), np.nan)
    for k, (dr, dc) in enumerate(nb):
        bearing[rec == k] = (np.degrees(np.arctan2(dc, -dr)) + 360) % 360
    return filled, acc.reshape(h, w), rec, bearing


def directional_variogram(z, cell, lags_m=(20, 40, 100, 200, 500, 1000), dirs=range(0, 180, 15)):
    """Mean squared height difference by direction (deg from north) and lag. Plane removed."""
    yy, xx = np.mgrid[:z.shape[0], :z.shape[1]]
    A = np.c_[xx.ravel(), yy.ravel(), np.ones(z.size)]
    zz = z - (A @ np.linalg.lstsq(A, z.ravel(), rcond=None)[0]).reshape(z.shape)
    out = np.zeros((len(dirs), len(lags_m)))
    for i, d in enumerate(dirs):
        for j, L in enumerate(lags_m):
            dx = L / cell * np.sin(np.radians(d)); dy = -L / cell * np.cos(np.radians(d))
            sh = ndi.shift(zz, (-dy, -dx), order=1, mode="nearest")
            m = int(np.ceil(max(abs(dx), abs(dy)))) + 1
            diff = (sh - zz)[m:-m, m:-m]
            out[i, j] = 0.5 * np.mean(diff**2)
    return list(dirs), list(lags_m), out


def profile_repeat(z, cell, seps_m=(200, 500, 1000, 2000)):
    """Correlation of E-W profiles (detrended) separated north-south by s metres: 1 = copies."""
    zz = z - z.mean(axis=1, keepdims=True)
    res = {}
    for s in seps_m:
        k = int(s / cell)
        a, b = zz[:-k], zz[k:]
        num = (a * b).sum(1); den = np.sqrt((a * a).sum(1) * (b * b).sum(1)) + 1e-9
        res[s] = float(np.median(num / den))
    return res


def crest_along_strike(z, cell):
    """Per row: height and column of the highest cell (main crest), plus its local prominence."""
    cols = np.argmax(z, axis=1)
    return z.max(axis=1), cols * cell


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / f"{name}.png"; fig.savefig(p, dpi=110, bbox_inches="tight"); plt.close(fig)
    sys.path.insert(0, str(TOOLS)); from ridges.pictures import jpeg480
    jpeg480(p)
    return p


def survey_c3():
    z = read(C3); cell = 10.0
    ext = [0, 4000, 0, 4000]
    # 1 directional hillshades
    fig, ax = plt.subplots(2, 2, figsize=(9, 9))
    for a, az in zip(ax.ravel(), (315, 45, 135, 225)):
        a.imshow(hillshade(z, cell, az), cmap="gray", extent=ext); a.set_title(f"C3 hillshade, sun from {az} deg")
    save(fig, "1_hillshade_4sun")
    s, asp = slope_aspect(z, cell)
    prof, plan = curvatures(z, cell)
    filled, acc, rec, bearing = flow(z, cell)
    # 2 slope, aspect, cliff
    fig, ax = plt.subplots(1, 3, figsize=(15, 5))
    im = ax[0].imshow(s, cmap="magma", vmin=0, vmax=50, extent=ext); ax[0].set_title("slope (deg)"); fig.colorbar(im, ax=ax[0], shrink=.7)
    im = ax[1].imshow(asp, cmap="hsv", extent=ext); ax[1].set_title("downslope direction (0 N, 90 E)"); fig.colorbar(im, ax=ax[1], shrink=.7)
    ax[2].imshow(hillshade(z, cell), cmap="gray", extent=ext); ax[2].contour(np.flipud(s > 30), [0.5], colors="r", linewidths=.6, extent=ext, origin="lower")
    ax[2].contour(np.flipud(z), np.arange(300, 950, 50), colors="c", linewidths=.4, extent=ext, origin="lower"); ax[2].set_title("cliff >30 deg (red), 50 m contours")
    save(fig, "2_slope_aspect_cliff")
    # 3 curvature
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.5))
    for a, c, t in zip(ax, (prof, plan), ("profile curvature (+ convex)", "plan curvature (+ spur, - hollow)")):
        v = np.nanpercentile(np.abs(c), 98); im = a.imshow(c, cmap="RdBu_r", vmin=-v, vmax=v, extent=ext); a.set_title(t); fig.colorbar(im, ax=a, shrink=.7)
    save(fig, "3_curvature")
    # 4 drainage
    ch = acc > 2e4
    fig, ax = plt.subplots(1, 2, figsize=(12, 6))
    ax[0].imshow(hillshade(z, cell), cmap="gray", extent=ext)
    rel = (bearing - STRIKE) % 180  # 0/180 = along strike, 90 = across
    disp = np.where(ch, np.minimum(rel, 180 - rel), np.nan)
    im = ax[0].imshow(disp, cmap="viridis", vmin=0, vmax=90, extent=ext); fig.colorbar(im, ax=ax[0], shrink=.7, label="flow angle to strike (0 along, 90 across)")
    ax[0].set_title("channels (area > 0.02 km2) by direction")
    la = np.log10(acc); im = ax[1].imshow(la, cmap="Blues", extent=ext); ax[1].set_title("log10 drainage area (m2)"); fig.colorbar(im, ax=ax[1], shrink=.7)
    save(fig, "4_drainage")
    # 5 directional variogram + profile repeat (C3 vs generator vs iteration 10)
    fields = {"C3": (ndi.zoom(z, 0.5, order=1), 20.0)}
    for k, p in (("generator s42", TOOLS / "data/relief_out/generator/seed_42/heightfield.png"), ("iteration 10", TOOLS / "data/ridges_out/best/heightfield.png")):
        if p.exists(): fields[k] = (png_field(p), 20.0)
    var = {}; rep = {}
    fig, ax = plt.subplots(1, len(fields) + 1, figsize=(5 * (len(fields) + 1), 4.5))
    for a, (k, (f, c)) in zip(ax, fields.items()):
        d, L, v = directional_variogram(f, c, lags_m=(40, 100, 200, 500, 1000))
        var[k] = {"dirs": d, "lags": L, "semivar": v.tolist()}; rep[k] = profile_repeat(f, c)
        anis = v / v.mean(axis=0, keepdims=True)
        im = a.imshow(anis.T, cmap="PuOr", vmin=0, vmax=2, aspect="auto", origin="lower", extent=[-7.5, 172.5, -.5, len(L) - .5])
        a.set_yticks(range(len(L))); a.set_yticklabels([f"{l} m" for l in L]); a.set_xlabel("direction (deg from north)"); a.set_title(f"{k}: height change by direction / mean")
    for k, r in rep.items(): ax[-1].plot(list(r), list(r.values()), "o-", label=k)
    ax[-1].set_xlabel("north-south separation (m)"); ax[-1].set_ylabel("median E-W profile correlation"); ax[-1].set_ylim(-1, 1); ax[-1].legend(); ax[-1].set_title("profile repeat (1 = copies)")
    save(fig, "5_directional")
    # 6 crest along strike and 7 stacked sections
    hmax, ccol = crest_along_strike(z, cell); north = (np.arange(z.shape[0])[::-1]) * cell
    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    ax[0].plot(north, hmax, label="main crest height (m)"); ax2 = ax[0].twinx(); ax2.plot(north, ccol, "r", lw=.8, label="crest east position (m)")
    ax[0].set_xlabel("north (m)"); ax[0].set_ylabel("height (m)"); ax2.set_ylabel("east (m)", color="r"); ax[0].set_title("main crest along strike")
    for i, r in enumerate(range(20, 400, 60)):
        ax[1].plot(np.arange(z.shape[1]) * cell, z[r] + i * 120, lw=.8); ax[1].text(4020, z[r, -1] + i * 120, f"N {int(north[r])}", fontsize=7)
    ax[1].set_title("E-W sections, north at top (offset 120 m each)"); ax[1].set_xlabel("east (m)")
    save(fig, "6_crest_sections")
    # numbers
    floor = z < np.percentile(z, 40)
    chf = ch & floor; chs = ch & ~floor
    def axial(b): r = (b - STRIKE) % 180; return np.minimum(r, 180 - r)
    sinu = {}
    nums = {
        "slope_deg_p10_p50_p90": np.percentile(s, [10, 50, 90]).round(2).tolist(),
        "aspect_share_by_octant_slope_gt5": np.histogram(asp[s > 5], bins=8, range=(-22.5 + 360, 337.5 + 360))[0].tolist() if False else np.bincount(((asp[s > 5] + 22.5) % 360 // 45).astype(int), minlength=8).tolist(),
        "channel_angle_to_strike_deg_median_floor": float(np.median(axial(bearing[chf]))) if chf.any() else None,
        "channel_angle_to_strike_deg_median_slopes": float(np.median(axial(bearing[chs]))) if chs.any() else None,
        "plan_curvature_on_floor_channels_median": float(np.median(plan[chf])) if chf.any() else None,
        "profile_repeat": rep, "directional_semivariance": var,
        "crest_height_along_strike_p10_p50_p90": np.percentile(hmax, [10, 50, 90]).round(1).tolist(),
        "crest_east_position_sd_m": float(np.std(ccol)),
    }
    (OUT / "c3_numbers.json").write_text(json.dumps(nums, indent=1))
    return nums


RING = (C3[0] - 4000, C3[1] - 4000, C3[2] + 4000, C3[3] + 4000)
A_MASK = (2283490.0 - 500, 2461990.0 - 500, 2287490.0 + 500, 2465990.0 + 500)  # held-out window A plus 500 m


def read_ring():
    """The 12 x 12 km ring around C3 at 20 m. Window A (+500 m) is blanked straight after reading, before any use."""
    z = read(RING)
    xs = RING[0] + (np.arange(z.shape[1]) + .5) * 10; ys = RING[3] - (np.arange(z.shape[0]) + .5) * 10
    m = (ys[:, None] > A_MASK[1]) & (ys[:, None] < A_MASK[3]) & (xs[None, :] > A_MASK[0]) & (xs[None, :] < A_MASK[2])
    z[m] = np.nan
    z = z.reshape(z.shape[0] // 2, 2, z.shape[1] // 2, 2).mean(axis=(1, 3))  # nan stays nan
    return z


def survey_ring():
    z = read_ring(); cell = 20.0; ext = [-4000, 8000, -4000, 8000]
    hs = hillshade(np.nan_to_num(z, nan=np.nanmean(z)), cell); hs[np.isnan(z)] = np.nan
    filled, acc, rec, bearing = flow(z, cell)
    s, asp = slope_aspect(np.nan_to_num(z, nan=np.nanmean(z)), cell)
    box = dict(xy=(0, 0), width=4000, height=4000, fill=False, ec="y", lw=1.5)
    fig, ax = plt.subplots(1, 2, figsize=(14, 7))
    ax[0].imshow(hs, cmap="gray", extent=ext); ax[0].contour(np.flipud(z), np.arange(300, 1100, 100), colors="c", linewidths=.4, extent=ext, origin="lower")
    ax[0].add_patch(plt.Rectangle(**box)); ax[0].set_title("12 x 12 km around C3 (yellow); blank = held-out A, 100 m contours")
    la = np.log10(acc); ax[1].imshow(hs, cmap="gray", extent=ext, alpha=.6); ax[1].imshow(np.where(acc > 1e5, la, np.nan), cmap="Blues", extent=ext, vmin=5, vmax=8)
    ax[1].add_patch(plt.Rectangle(**box)); ax[1].set_title("streams (area > 0.1 km2), darker = bigger")
    for a in ax: a.set_xlabel("east of C3 corner (m)"); a.set_ylabel("north (m)")
    save(fig, "7_ring")
    # where does C3's water go, and where does water entering C3 come from
    h, w = z.shape; r0, c0 = 200, 200  # C3 occupies rows 200-399, cols 200-399
    inside = np.zeros_like(z, bool); inside[r0:r0 + 200, c0:c0 + 200] = True
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    exits = {}; inflow = {}
    for r in range(h):
        for c in range(w):
            k = rec[r, c]
            if k < 0: continue
            rr, cc = r + nb[k][0], c + nb[k][1]
            if inside[r, c] and not inside[rr, cc]:
                side = "N" if rr < r0 else "S" if rr >= r0 + 200 else "W" if cc < c0 else "E"
                exits[side] = exits.get(side, 0) + float(acc[r, c])
            if not inside[r, c] and inside[rr, cc]:
                side = "N" if r < r0 else "S" if r >= r0 + 200 else "W" if c < c0 else "E"
                inflow[side] = inflow.get(side, 0) + float(acc[r, c])
    big = {s: round(v / 1e6, 2) for s, v in exits.items()}; inn = {s: round(v / 1e6, 2) for s, v in inflow.items()}
    nums = {"water_leaving_C3_km2_by_side": big, "water_entering_C3_km2_by_side": inn,
            "ring_relief_m": [float(np.nanmin(z)), float(np.nanmax(z))],
            "tile_mean_height_m": [[round(float(np.nanmean(z[i:i + 200, j:j + 200])), 0) for j in (0, 200, 400)] for i in (0, 200, 400)]}
    (OUT / "ring_numbers.json").write_text(json.dumps(nums, indent=1))
    return nums


def sections_compare(fields, name, rows=(10, 40, 70, 100, 130, 160, 190), cols=(20, 60, 100, 140, 180)):
    """Stacked E-W sections (north at top) and N-S sections for each 200 x 200 field at 20 m, same scales."""
    fig, ax = plt.subplots(2, len(fields), figsize=(6 * len(fields), 10), sharey="row")
    for j, (k, f) in enumerate(fields.items()):
        x = np.arange(f.shape[1]) * 20
        for i, r in enumerate(rows):
            ax[0, j].plot(x, f[r] + (len(rows) - 1 - i) * 150, lw=.8); ax[0, j].text(4020, f[r, -1] + (len(rows) - 1 - i) * 150, f"N{4000 - r * 20}", fontsize=7)
        ax[0, j].set_title(f"{k}: E-W sections, north at top (+150 m each)")
        for i, c in enumerate(cols):
            ax[1, j].plot(4000 - np.arange(f.shape[0]) * 20, f[:, c] + i * 150, lw=.8); ax[1, j].text(4020, f[0, c] + i * 150, f"E{c * 20}", fontsize=7)
        ax[1, j].set_title(f"{k}: N-S sections (south left), west at bottom (+150 m each)"); ax[1, j].set_xlabel("m")
    save(fig, name)


if __name__ == "__main__":
    print(json.dumps({k: v for k, v in survey_c3().items() if k not in ("directional_semivariance",)}, indent=1))
    c3 = ndi.zoom(read(C3), 0.5, order=1)
    f = {"C3": c3}
    for k, p in (("generator s42", TOOLS / "data/relief_out/generator/seed_42/heightfield.png"),):
        if p.exists(): f[k] = png_field(p)
    sections_compare(f, "8_sections_compare")
    print(json.dumps(survey_ring(), indent=1))
