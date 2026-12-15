"""M05 step 1: C3's north kilometre condensed into a 1 km Patch.

Forms west to east: ridge, apron, valley floor, east face. Each row takes one real strip per form,
anchored on that row's own feature line (crest, floor start, foot of the range face), joins on a
least-mismatch cut, and levels the spliced slopes in the gradient domain on the real floor.
The blend dial puts the missing crest-to-floor drop into the scarp and lifts the
east face toward the range top.

Writes out/km1/c3/ (height.png, height.json, hillshade.png) and out/km1/compare.png.
Data: Vicmap Elevation 10 m DEM, CC BY 4.0 (Resources/Docs/Plan.md).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import numpy.typing as npt
from c3patch import crest_track, min_cut_rows, poisson
from dem import CELL_M, hillshade, load_dem, shaded_relief
from PIL import Image  # type: ignore[import-not-found]
from scipy.ndimage import gaussian_filter1d, median_filter  # type: ignore[import-untyped]

Arr = npt.NDArray[np.float64]
IArr = npt.NDArray[np.int64]

OUT = Path(__file__).resolve().parent / "out" / "km1"
ROWS = (3600, 3700)  # C3's north kilometre
COLS = (2800, 4000)  # C3's west edge to 12 km east
N = 100
OVERLAP = 2  # cells each strip reaches past its edge, for the cut

BLEND = 0.5
"""0 = real steepness and a lower ridge; 1 = C3's real heights and a steeper scarp and east face."""
RIDGE_M, APRON_M, FLOOR_M, EAST_M = 300, 230, 120, 350
"""Form widths west to east; they must sum to 1000 m."""


def smooth_line(x: npt.NDArray[np.number], sigma: float = 3.0) -> IArr:
    s = gaussian_filter1d(x.astype(np.float64), sigma, mode="nearest")
    return np.asarray(np.rint(s), dtype=np.int64)


def feature_lines(w: Arr) -> dict[str, IArr]:
    """Per-row source columns of the crest, the floor start and the foot of the range face."""
    s = gaussian_filter1d(w, 2, axis=1)
    xc = crest_track(w, 50, 300)
    fl0 = np.zeros(N)
    face = np.zeros(N)
    for r in range(N):
        p = s[r]
        lo = xc[r] + int(np.argmin(p[xc[r] : 450]))
        fl0[r] = lo - 2
        rise = p[560 + 35 : 720 + 35] - p[560:720]
        face[r] = 560 + int(np.argmax(rise))  # steepest 350 m of the range's west face
    face = median_filter(face, 21, mode="nearest")
    face = np.clip(face, np.median(face) - 25, np.median(face) + 25)
    return {"crest": smooth_line(xc), "floor": smooth_line(fl0), "face": smooth_line(face, 10)}


def splice(w: Arr, lines: dict[str, IArr]) -> tuple[IArr, IArr, IArr]:
    """Source column per output cell, output crest column per row, form edges per row."""
    ridge, apron, floor_w, east = (m // int(CELL_M) for m in (RIDGE_M, APRON_M, FLOOR_M, EAST_M))
    xc, fl0, fc = lines["crest"], lines["floor"], lines["face"]

    # each join follows its real feature line's wander, at half scale
    def wander(line: IArr, lim: int) -> IArr:
        return np.clip(np.rint((line - np.median(line)) * 0.5), -lim, lim).astype(np.int64)

    oc = 12 + wander(xc, 8)
    edges = np.tile(np.cumsum([0, ridge, apron, floor_w, east]), (N, 1))
    edges[:, 1] = oc + ridge - 12
    edges[:, 2] += wander(fl0, 6)
    edges[:, 3] += wander(fl0, 6) + wander(fc, 4)
    starts = np.stack([xc - oc, fl0 - (edges[:, 2] - edges[:, 1]), fl0, fc], axis=1)
    src = np.zeros((N, N), dtype=np.int64)
    for r in range(N):
        for k in range(4):
            a, b = edges[r, k], edges[r, k + 1]
            src[r, a:b] = starts[r, k] + np.arange(b - a)
    gx = np.diff(w, axis=1)
    rows = np.arange(N)
    offs = np.arange(-OVERLAP, OVERLAP + 1)
    for k in range(1, 4):
        at_a = starts[:, k - 1] + edges[:, k] - edges[:, k - 1]
        a = np.stack([gx[rows, at_a + o] for o in offs])
        b = np.stack([gx[rows, starts[:, k] + o] for o in offs])
        cut = min_cut_rows((a - b) ** 2) - OVERLAP
        for r in range(N):
            j, c = edges[r, k], cut[r]
            if c < 0:
                src[r, j + c : j] = starts[r, k] + np.arange(c, 0)
            elif c > 0:
                src[r, j : j + c] = at_a[r] + np.arange(c)
    return src, oc, edges


def ramp(g: Arr, mask: npt.NDArray[np.bool_]) -> Arr:
    """Per row, 0 to 1 across the masked slopes, rising where the ground is already steep."""
    wgt = gaussian_filter1d(np.where(mask, np.abs(g) + 0.5, 0.0), 2, axis=0) * mask
    wgt /= wgt.sum(axis=1, keepdims=True)
    out = np.zeros((g.shape[0], g.shape[1] + 1))
    out[:, 1:] = np.cumsum(wgt, axis=1)
    return out


def condense(blend: float = BLEND) -> tuple[Arr, dict[str, IArr], Arr, IArr]:
    """Condensed 1 km heights (m, row 0 north), source feature lines, real window, form edges."""
    w = load_dem()[ROWS[0] : ROWS[1], COLS[0] : COLS[1]].astype(np.float64)
    lines = feature_lines(w)
    src, oc, edges = splice(w, lines)
    rows = np.arange(N)
    at = np.take_along_axis(w, src, axis=1)
    gx = (np.take_along_axis(w, src + 1, axis=1) - at)[:, : N - 1]
    gy = np.take_along_axis(w[1:], src[:-1], axis=1) - at[:-1]
    floor_z = w[rows, lines["floor"] + 5]
    crest_z = w[rows, lines["crest"]]
    top_z = np.max(w[:, 700:1000], axis=1)
    f0, f1 = edges[:, 2], edges[:, 3]
    h = poisson(gx, gy)
    h += gaussian_filter1d(floor_z - h[rows, f0 + 5], 5, mode="nearest")[:, None]
    # added drop and rise are ramps outside the floor, so the floor keeps the real slopes' heights
    cols = np.arange(N - 1)
    scarp = (cols[None, :] >= oc[:, None]) & (cols[None, :] < edges[:, 1:2])
    extra = blend * ((crest_z - floor_z) - (h[rows, oc] - h[rows, f0 + 5]))
    h += (1 - ramp(gx, scarp)) * np.clip(extra, 0, None)[:, None]
    more = floor_z + blend * (top_z - floor_z) - h[:, -1]
    h += ramp(gx, cols[None, :] >= f1[:, None]) * np.clip(more, 0, None)[:, None]
    return h, lines, w, edges


def write_patch(z: Arr, folder: Path) -> None:
    """height.png (16-bit, row 0 north, col 0 west), height.json, hillshade.png, as export.py."""
    folder.mkdir(parents=True, exist_ok=True)
    lo, hi = float(z.min()), float(z.max())
    q = np.rint((z - lo) / (hi - lo) * 65535).astype(np.uint16)
    Image.fromarray(q).save(folder / "height.png")
    Image.fromarray(np.rint(hillshade(z) * 255).astype(np.uint8)).save(folder / "hillshade.png")
    meta = {
        "name": "c3_km1",
        "source": f"condense.py, DEM rows {ROWS[0]}-{ROWS[1]}, columns {COLS[0]}-{COLS[1]}",
        "blend": BLEND,
        "widths_m": [RIDGE_M, APRON_M, FLOOR_M, EAST_M],
        "samples": N,
        "cell_m": CELL_M,
        "size_m": N * CELL_M,
        "low_m": lo,
        "high_m": hi,
        "step_cm": (hi - lo) / 65535 * 100.0,
        "rows": "row 0 north, column 0 west",
    }
    (folder / "height.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")


def slope_deg(z: Arr) -> Arr:
    gy, gx = np.gradient(z, CELL_M)
    return np.asarray(np.degrees(np.arctan(np.hypot(gx, gy))))


FORMS = ("ridge", "apron", "floor", "east")


def real_zones(lines: dict[str, IArr]) -> list[tuple[IArr, IArr]]:
    """Per-row source columns where each form lies in real C3, west to east."""
    xc, fl0, fc = lines["crest"], lines["floor"], lines["face"]
    return [(np.zeros(N, np.int64), xc + 40), (xc + 40, fl0), (fl0, fl0 + 66), (fc, fc + 35)]


def compare(h: Arr, lines: dict[str, IArr], w: Arr, edges: IArr, path: Path) -> None:
    """Real C3 north km (0-8 km east of its west edge) above; the condensed 1 km, form by form."""
    import matplotlib  # type: ignore[import-not-found]

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]

    real = w[:, :800]
    rows = np.arange(N)
    zones = real_zones(lines)
    fig = plt.figure(figsize=(20, 17))
    gs = fig.add_gridspec(4, 8, height_ratios=[2.2, 3, 2.4, 2])
    ax = fig.add_subplot(gs[0, :])
    shaded_relief(ax, real, vmin=300, vmax=1050)
    ax.set_title(
        "Real: C3 north km, 0-8 km east of C3's west edge, with the lines each form is cut on"
    )
    for line, c in (("crest", "red"), ("floor", "blue"), ("face", "magenta")):
        ax.plot(lines[line] / 100, (N - rows) / 100, color=c, lw=1.5, label=line)
    ax.legend(loc="upper right", fontsize=9)
    ax = fig.add_subplot(gs[1, :3])
    shaded_relief(ax, h, vmin=300, vmax=1050)
    ax.set_title(f"Condensed 1 km, blend {BLEND}; dotted: the joins")
    for k in (1, 2, 3):
        ax.plot(edges[:, k] / 100, (N - rows) / 100, ":", color="white", lw=1)
    s_h, s_r = slope_deg(h), slope_deg(real)
    text = [
        "form     height range (m)       95th pct slope (deg)",
        "         real      condensed    real   condensed",
    ]
    for k, name in enumerate(FORMS):
        zr = np.concatenate([real[r, a:b] for r, (a, b) in enumerate(zip(*zones[k], strict=True))])
        sr = np.concatenate([s_r[r, a:b] for r, (a, b) in enumerate(zip(*zones[k], strict=True))])
        zh = np.concatenate([h[r, edges[r, k] : edges[r, k + 1]] for r in rows])
        sh = np.concatenate([s_h[r, edges[r, k] : edges[r, k + 1]] for r in rows])
        text.append(
            f"{name:6s} {zr.min():4.0f}-{zr.max():4.0f}   {zh.min():4.0f}-{zh.max():4.0f}"
            f"      {np.percentile(sr, 95):4.0f}    {np.percentile(sh, 95):4.0f}"
        )
        a, b = int(np.median(zones[k][0])), int(np.median(zones[k][1]))
        ea, eb = int(edges[:, k].min()), int(edges[:, k + 1].max())
        for j, (z, t) in enumerate(((real[:, a:b], "real"), (h[:, ea:eb], "condensed"))):
            ax = fig.add_subplot(gs[2, 2 * k + j])
            shaded_relief(ax, z, vmin=300, vmax=1050)
            ax.set_title(f"{name}, {t} ({z.shape[1] * 10} m wide)", fontsize=10)
    ax = fig.add_subplot(gs[1, 3:])
    ax.axis("off")
    ax.text(0, 0.9, "\n".join(text), family="monospace", fontsize=13, va="top")
    ax = fig.add_subplot(gs[3, :3])
    for r, c in ((25, "0.6"), (50, "k"), (75, "0.3")):
        ax.plot(np.arange(N) * CELL_M, h[r], color=c, lw=1, label=f"row {r * 10} m")
    ax.set_ylim(300, 1050)
    ax.grid()
    ax.legend(fontsize=8)
    ax.set_title("Condensed: east-west profiles (m east)", fontsize=10)
    ax = fig.add_subplot(gs[3, 3:])
    ax.plot(np.arange(800) * CELL_M / 1000, real[50], "k", lw=1)
    ax.set_ylim(300, 1050)
    ax.grid()
    ax.set_title("Real: east-west profile, row 500 m (km east)", fontsize=10)
    plt.tight_layout()
    fig.savefig(path, dpi=60)


def main() -> int:
    h, lines, w, edges = condense()
    write_patch(h, OUT / "c3")
    compare(h, lines, w, edges, OUT / "compare.png")
    print(f"heights {h.min():.0f}-{h.max():.0f} m; picture {OUT / 'compare.png'}")
    print(
        "join column spread across rows (cells, std):",
        [round(float(edges[:, k].std()), 1) for k in (1, 2, 3)],
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
