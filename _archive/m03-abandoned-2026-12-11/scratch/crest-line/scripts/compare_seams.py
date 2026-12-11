"""Seam scores and detector counts, try 3 against try 4 (diagnosis only).

Usage: python compare_seams.py
Rebuilds try 3's heights in memory from out/crest_try3.py.txt (nothing on disk is overwritten),
loads try 4's from out/seed<N>.npz, and scores both with seams.py's measure. Writes
out/seams_try3_vs_try4.md: per Seed and side, the strongest edge, the edge at each row marked in
either try, the side's median, and the 2.5x-median mark threshold; plus peak/saddle counts from
try3_numbers.json and try4_numbers.json, and the placed peak positions.
"""
import json
import types

import numpy as np

from common import CELL, OUT, bm, hillshade

SEEDS = [42, 101, 202, 303]


def scores(z10, xc10):
    z20 = bm(z10)
    xc = xc10.reshape(200, 2).mean(1) / CELL - 0.5
    hs = hillshade(z20, CELL)
    dy = np.gradient(hs, axis=0)
    cols = np.arange(200)[None, :]
    out = {}
    for side, m in (("west", cols < xc[:, None] - 8), ("east", cols > xc[:, None] + 20)):
        out[side] = np.array([abs(dy[r][m[r]].mean()) if m[r].sum() > 30 else 0 for r in range(200)])
    return out


def try3_module():
    mod = types.ModuleType("crest_try3")
    mod.__file__ = str(OUT.parent / "scripts" / "crest_try3.py")
    exec((OUT / "crest_try3.py.txt").read_text(encoding="utf-8"), mod.__dict__)
    return mod


def main():
    t3 = try3_module()
    n3 = json.loads((OUT / "try3_numbers.json").read_text())["panels"]
    n4 = json.loads((OUT / "try4_numbers.json").read_text())["panels"]
    row = lambda y: int(round((4000 - y) / CELL - 0.5))
    ylab = lambda r: round(4000 - (r + 0.5) * CELL)
    lines = ["# Seam scores and counts: try 3 against try 4", "",
             "Score = how strongly the shading changes in step across that side of the slope, per row "
             "(`seams.py`). A row is marked when it is in the side's top 1.5 % and over 2.5x the side's "
             "median, so some rows are always marked; the score is what to compare.", "",
             "| Seed | Side | Strongest row, try 3 | Strongest row, try 4 | Median, try 3 / try 4 |",
             "|---|---|---|---|---|"]
    detail = ["", "## Scores at each marked row", "", "| Seed | Side | Row y (m) | Try 3 | Try 4 |", "|---|---|---|---|---|"]
    for s in SEEDS:
        z3, xc3, _, _ = t3.build(s)
        d4 = np.load(OUT / f"seed{s}.npz")
        a, b = scores(z3, xc3), scores(d4["z"], d4["xc"])
        for side in ("west", "east"):
            r3, r4 = int(np.argmax(a[side])), int(np.argmax(b[side]))
            lines.append(f"| {s} | {side} | y {ylab(r3)}: {a[side][r3]:.4f} | y {ylab(r4)}: {b[side][r4]:.4f} | "
                         f"{np.median(a[side]):.4f} / {np.median(b[side]):.4f} |")
            marked = set()
            for arr in (a[side], b[side]):
                thr = max(2.5 * np.median(arr[arr > 0]), np.percentile(arr, 98.5))
                order = [r for r in np.argsort(arr)[::-1] if arr[r] >= thr]
                keep = []
                for r in order:
                    if all(abs(r - q) >= 8 for q in keep):
                        keep.append(int(r))
                marked |= set(keep)
            for r in sorted(marked):
                detail.append(f"| {s} | {side} | {ylab(r)} | {a[side][r]:.4f} | {b[side][r]:.4f} |")
    lines += detail
    lines += ["", "## Detector counts (04 step 4c) and placed peaks", "",
              "| Seed | Peaks / saddles, try 3 | Peaks / saddles, try 4 | Summit try 3 | Summit try 4 | Placed peaks (y, m) |",
              "|---|---|---|---|---|---|"]
    for s in SEEDS:
        k = f"Seed {s}"
        pk = json.loads((OUT / f"seed{s}.json").read_text())["peaks_y"]
        lines.append(f"| {s} | {n3[k]['peaks']} / {n3[k]['saddles']} | {n4[k]['peaks']} / {n4[k]['saddles']} | "
                     f"{n3[k]['summit_y']} m, {n3[k]['summit_z']} m | {n4[k]['summit_y']} m, {n4[k]['summit_z']} m | "
                     f"{', '.join(str(round(v)) for v in pk)} |")
    (OUT / "seams_try3_vs_try4.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
