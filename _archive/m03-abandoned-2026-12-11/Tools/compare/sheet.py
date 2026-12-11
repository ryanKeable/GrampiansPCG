"""The comparison sheet: C3 and C5 (real), the old engine's Seeds and the new engine's Seeds.

All panels: 4 x 4 km, north up, 20 m block mean, light from the NW at 45 degrees. Three sheets:
plain hillshade; highlighted (red line = crest, red dots = peaks, blue dots = saddles, cyan line =
valley low line, each found on the panel's own heights); contours (20 m, every 100 m darker).
Nothing is scored.

Run from `Tools/` with NumPy and Pillow (the old engine's `.venv` has both):
  .venv/Scripts/python.exe -m compare.sheet --old data/yardstick/run1 --new <folder>
      --tag <name> --out <folder>
`--old` holds the yardstick (`seed<N>.npz`, key `z`, 4 m nodes, row 0 = south). `--new` holds the
new engine's heights (`seed<N>.npz`, key `z`, 10 m cells, row 0 = north). Also writes
`<tag>_orientation.json`.
"""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray
from PIL import Image, ImageDraw, ImageFont  # type: ignore[import-not-found]

F = NDArray[np.float64]
TOOLS = Path(__file__).resolve().parents[1]
DEM = TOOLS / "data" / "grampians_clip_dem10m.tif"
SEEDS = (42, 101, 202, 303)
CELL = 20.0
N = 200  # panel side in 20 m cells
W = 520  # panel side in pixels
# The 16 km strip (04): DEM rows 2800-4400, cols 2400-3800 at 10 m. The two reference cells, in
# 20 m strip cells from the strip's NW corner (the crest card's positions,
# `.scratch/crest-line/scripts/common.py`).
STRIP = (2800, 4400, 2400, 3800)
CELLS = {"C3": (400, 200), "C5": (0, 200)}


def bm(a: F, k: int) -> F:
    """Block mean, k x k cells to one."""
    h, w = a.shape[0] // k * k, a.shape[1] // k * k
    return np.asarray(a[:h, :w].reshape(h // k, k, w // k, k).mean(axis=(1, 3)), dtype=np.float64)


def blur(a: F, sigma_px: float) -> F:
    r = int(np.ceil(3 * sigma_px))
    x = np.arange(-r, r + 1)
    k = np.exp(-0.5 * (x / sigma_px) ** 2)
    k /= k.sum()
    p = np.pad(a, r, mode="reflect")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    return np.asarray(
        np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p), dtype=np.float64
    )


def running_mean(v: F, n: int) -> F:
    h = n // 2
    c = np.concatenate([[0.0], np.cumsum(np.pad(v, (h, h), mode="edge"))])
    return np.asarray((c[n:] - c[:-n]) / n, dtype=np.float64)


def hillshade(z: F, az: float = 315.0, alt: float = 45.0) -> F:
    gy, gx = np.gradient(z, CELL)  # row 0 is north, so gy is -dz/dnorth
    dzdx, dzdy = gx, -gy
    slope = np.arctan(np.hypot(dzdx, dzdy))
    aspect = np.arctan2(-dzdx, -dzdy)
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.asarray(np.clip(hs, 0, 1), dtype=np.float64)


def crest_line(z: F) -> F:
    """04's crest tracker on the panel's own heights: the ridge of the 120 m blurred surface,
    started at its highest point and followed row by row within 300 m, then smoothed. Returns a
    column per row."""
    smooth = blur(z, 6.0)
    sr, sc = np.unravel_index(int(np.argmax(smooth)), smooth.shape)
    crest = np.zeros(N, int)
    crest[sr] = sc
    for step in (-1, 1):
        r, c = int(sr) + step, int(sc)
        while 0 <= r < N:
            lo, hi = max(0, c - 15), min(N, c + 16)
            c = lo + int(np.argmax(smooth[r, lo:hi]))
            crest[r] = c
            r += step
    med = np.array([np.median(crest[max(0, i - 7) : i + 8]) for i in range(N)], dtype=np.float64)
    return running_mean(med, 15)


def extremes(z: F, cf: F) -> tuple[F, list[int], F]:
    """04 step 4c: crest height = highest within 100 m of the line, per row, minus its 2 km
    running mean; extremes within 200 m kept if they differ from a neighbouring extreme by at
    least 20 m."""
    ch = np.array(
        [z[r, max(0, int(cf[r]) - 5) : int(cf[r]) + 6].max() for r in range(N)], dtype=np.float64
    )
    det = ch - running_mean(ch, 101)
    ext = [
        r
        for r in range(10, N - 10)
        if det[r] in (det[r - 10 : r + 11].max(), det[r - 10 : r + 11].min())
    ]
    keep = []
    for i, r in enumerate(ext):
        nb = [det[q] for q in ext[max(0, i - 1) : i + 2] if q != r]
        if nb and min(abs(det[r] - v) for v in nb) >= 20:
            keep.append(r)
    return ch, keep, det


def valley_line(z: F, cf: F) -> list[list[tuple[int, float]]]:
    """The lowest ground east of the crest (from 200 m past it to the east edge), per row, on the
    60 m blurred surface, smoothed by a 300 m running median. A detector, not a reading of C3.
    Rows whose lowest ground is at the crop's east edge (within 100 m) have no valley inside the
    panel and are left out, as are pieces shorter than 300 m, so the line comes back in pieces."""
    smooth = blur(z, 3.0)
    raw = [
        (r, int(cf[r]) + 10 + int(np.argmin(smooth[r, int(cf[r]) + 10 :])))
        for r in range(N)
        if int(cf[r]) + 10 < N - 1
    ]
    cols = np.array([c for _, c in raw], dtype=np.float64)
    med = [float(np.median(cols[max(0, i - 7) : i + 8])) for i in range(len(raw))]
    pieces: list[list[tuple[int, float]]] = [[]]
    for (r, c_raw), c in zip(raw, med, strict=True):
        if c_raw >= N - 5:
            pieces.append([])
        else:
            pieces[-1].append((r, c))
    return [p for p in pieces if len(p) >= 15]


# Panels the orientation check applies to: C3 and every Seed. C5 is reported only: its real summit
# is in its south half and its crest east of the middle, and it is cut from the same DEM array as
# C3, so C3 passing shows C5 is north up too.
REPORT_ONLY = {"C5"}


def orientation(z: F, cf: F, ch: F) -> dict[str, Any]:
    """The check that no panel is mirrored or flipped (the go-ahead's): the crest's summit lies in
    the north half, and the crest in the west half. Its north and south thirds are reported too."""
    north, south = float(ch[: N // 3].mean()), float(ch[-N // 3 :].mean())
    summit_y = (N - int(np.argmax(ch)) - 0.5) * CELL  # metres north of the south edge
    west = float(cf.mean()) < N / 2
    return {
        "summit_y_m": round(summit_y),
        "summit_m": round(float(ch.max())),
        "crest_north_third_m": round(north),
        "crest_south_third_m": round(south),
        "crest_mean_x_m": round(float(cf.mean()) * CELL),
        "summit_in_north": summit_y > 2000,
        "crest_in_west_half": west,
        "ok": summit_y > 2000 and west,
    }


def load_real() -> dict[str, F]:
    r0, r1, c0, c1 = STRIP
    strip = bm(np.array(Image.open(DEM), dtype=np.float64)[r0:r1, c0:c1], 2)
    return {n: strip[r : r + N, c : c + N] for n, (r, c) in CELLS.items()}


def load_old(folder: Path) -> dict[str, F]:
    """4 m nodes, row 0 = south: flip to north-up, then 5 x 5 nodes to one 20 m cell."""
    return {
        f"Old {s}": bm(
            np.flipud(np.load(folder / f"seed{s}.npz")["z"]).astype(np.float64)[: N * 5, : N * 5], 5
        )
        for s in SEEDS
    }


def load_new(folder: Path) -> dict[str, F]:
    """10 m cells, row 0 = north."""
    return {
        f"New {s}": bm(np.load(folder / f"seed{s}.npz")["z"].astype(np.float64), 2) for s in SEEDS
    }


def panel(z: F, kind: str) -> Any:
    k = W / N
    if kind == "contours":
        big = np.asarray(
            Image.fromarray(z.astype(np.float32), mode="F").resize((W, W), Image.BILINEAR),
            dtype=np.float64,
        )
        band = np.floor(big / 20.0)
        edge = np.zeros_like(big, dtype=bool)
        edge[:, 1:] |= band[:, 1:] != band[:, :-1]
        edge[1:, :] |= band[1:, :] != band[:-1, :]
        index = np.zeros_like(edge)
        idx = np.floor(big / 100.0)
        index[:, 1:] |= idx[:, 1:] != idx[:, :-1]
        index[1:, :] |= idx[1:, :] != idx[:-1, :]
        px = np.full((W, W), 255, np.uint8)
        px[edge] = 150
        px[index] = 20
        return Image.fromarray(px).convert("RGB")
    im = (
        Image.fromarray((hillshade(z) * 255).astype(np.uint8))
        .resize((W, W), Image.BILINEAR)
        .convert("RGB")
    )
    if kind == "highlight":
        d = ImageDraw.Draw(im)
        cf = crest_line(z)
        _, keep, det = extremes(z, cf)
        for piece in valley_line(z, cf):
            d.line([((c + 0.5) * k, (r + 0.5) * k) for r, c in piece], fill=(0, 190, 220), width=3)
        d.line([((cf[r] + 0.5) * k, (r + 0.5) * k) for r in range(N)], fill=(220, 30, 30), width=3)
        for r in keep:
            cx, cy = (cf[r] + 0.5) * k, (r + 0.5) * k
            d.ellipse(
                [cx - 7, cy - 7, cx + 7, cy + 7],
                fill=(220, 30, 30) if det[r] > 0 else (30, 60, 230),
                outline="white",
            )
    return im


def stamp(old: Path, new: Path) -> str:
    rev = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], cwd=TOOLS, capture_output=True, text=True
    ).stdout.strip()

    def h(folder: Path) -> str:
        d = hashlib.sha256()
        for s in SEEDS:
            d.update((folder / f"seed{s}.npz").read_bytes())
        return d.hexdigest()[:10]

    return f"repo {rev}; old {old.name} {h(old)}; new {h(new)}; 20 m block mean, light NW 45 deg"


def draw(rows: list[tuple[str, dict[str, F]]], kind: str, title: str, path: Path) -> None:
    font, big = ImageFont.load_default(size=18), ImageFont.load_default(size=22)
    gap, head = 14, 30
    img = Image.new("RGB", (4 * W + 5 * gap, 46 + len(rows) * (W + head + gap)), "white")
    dr = ImageDraw.Draw(img)
    dr.text((gap, 10), title, fill="black", font=big)
    for i, (label, panels) in enumerate(rows):
        oy = 46 + i * (W + head + gap)
        for j, (name, z) in enumerate(panels.items()):
            ox = gap + j * (W + gap)
            dr.text((ox, oy + 4), f"{name}  ({label})", fill="black", font=font)
            img.paste(panel(z, kind), (ox, oy + head))
    img.save(path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", type=Path, required=True)
    ap.add_argument("--new", type=Path, required=True)
    ap.add_argument("--new-label", default="new engine")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    rows = [("real", load_real()), ("old engine", load_old(a.old)), (a.new_label, load_new(a.new))]
    st = stamp(a.old, a.new)
    names = {
        "plain": "Plain",
        "highlight": "Highlighted: crest red, peaks red, saddles blue, valley low line cyan",
        "contours": "Contours 20 m, 100 m dark",
    }
    for kind, what in names.items():
        draw(rows, kind, f"{what}. 4 x 4 km, north up. {st}", a.out / f"{a.tag}_{kind}.png")
    report = {}
    for _, panels in rows:
        for name, z in panels.items():
            cf = crest_line(z)
            ch, keep, det = extremes(z, cf)
            report[name] = orientation(z, cf, ch) | {
                "peaks": int(sum(det[r] > 0 for r in keep)),
                "saddles": int(sum(det[r] <= 0 for r in keep)),
            }
            if name in REPORT_ONLY:
                report[name]["ok"] = "report only: real ground from the same DEM array as C3"
    checked = [v["ok"] for n, v in report.items() if n not in REPORT_ONLY]
    all_ok = all(v is True for v in checked)
    (a.out / f"{a.tag}_orientation.json").write_text(
        json.dumps({"stamp": st, "orientation_ok": all_ok, "panels": report}, indent=1) + "\n"
    )
    for name, v in report.items():
        print(
            f"{name:9s} ok={v['ok']}  summit {v['summit_m']} m at y {v['summit_y_m']} m, "
            f"crest x {v['crest_mean_x_m']} m, {v['peaks']} peaks, {v['saddles']} saddles"
        )
    print("orientation (C3 and every Seed):", "PASS" if all_ok else "FAIL")


if __name__ == "__main__":
    main()
