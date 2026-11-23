"""Vision reviewer inputs (M03, 2026-11-23): paired crops, C3 left and the output right, for a fresh reviewer to name faults by eye.
The numeric finder (gen.faults) is only a hint here. Run from Tools/: python -m gen.vision <tag>   (reads gen/out/<tag>_z.npy)

Writes gen/out/vision_<tag>/:
  00_whole_patch.jpg      the whole Patch, 50 m labelled contours (the reviewer's first image: the shape of the range)
  tile_E<x>_N<y>.jpg      1 km tiles (x, y = the tile's south-west corner, m E / m N of the south edge), 20 m contours, labelled every 100 m
  <tag>_hints.txt         the finder's top 15, marked as hints that contain false positives
Tile size: 1 km as the brief asks (16 tiles); at 20 m cells a tile is 50 x 50 cells, drawn with bilinear smoothing."""
import io
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from gen import common as cm

SIZE = 4000.0
TILE = 1000
MAX_W, MAX_BYTES = 1000, 58000  # the image hook blocks files over 60,000 bytes; keep a margin


def panel(ax, z, box, step, label_step, title):
    """Hillshade plus contours for the part of a north-up 20 m field inside box = (x0, x1, y0, y1) in m E / m N of the south edge."""
    x0, x1, y0, y1 = box
    c = slice(int(x0 / cm.CELL20), int(x1 / cm.CELL20))
    r = slice(int((SIZE - y1) / cm.CELL20), int((SIZE - y0) / cm.CELL20))   # row 0 = north edge
    hs = cm.hillshade(z, cm.CELL20)[r, c]
    sub = z[r, c]
    ax.imshow(hs, cmap="gray", vmin=0, vmax=1, extent=(x0, x1, y0, y1), interpolation="bilinear")
    xs = np.linspace(x0 + cm.CELL20 / 2, x1 - cm.CELL20 / 2, sub.shape[1])
    ys = np.linspace(y1 - cm.CELL20 / 2, y0 + cm.CELL20 / 2, sub.shape[0])
    lv = np.arange(np.floor(sub.min() / step) * step, sub.max() + step, step)
    ax.contour(xs, ys, sub, levels=lv, colors="#c0392b", linewidths=0.45)
    big = lv[np.isclose(lv % label_step, 0)]
    if len(big):
        cs = ax.contour(xs, ys, sub, levels=big, colors="#7b1010", linewidths=0.9)
        ax.clabel(cs, fmt="%d", fontsize=6.5, inline_spacing=1)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal")
    ax.set_xlabel("m E", fontsize=7); ax.set_ylabel("m N of south edge", fontsize=7)
    ax.tick_params(labelsize=6.5)
    ax.set_title(f"{title}   peak {sub.max():.0f} m, low {sub.min():.0f} m", fontsize=8)


def save_jpeg(fig, path):
    """Largest JPEG quality that keeps the file under MAX_BYTES; figures are sized to at most MAX_W px."""
    for q in range(90, 20, -5):
        buf = io.BytesIO()
        fig.savefig(buf, format="jpg", dpi=100, pil_kwargs={"quality": q, "optimize": True})
        if buf.tell() < MAX_BYTES:
            break
    plt.close(fig)
    path.write_bytes(buf.getvalue())
    return buf.tell(), q


def pair(z3, zo, box, step, label_step, note, path):
    fig, ax = plt.subplots(1, 2, figsize=(MAX_W / 100, 5.4))
    panel(ax[0], z3, box, step, label_step, "C3 (real)")
    panel(ax[1], zo, box, step, label_step, "Output")
    fig.suptitle(note, fontsize=8.5)
    fig.tight_layout()
    return save_jpeg(fig, path)


def hints(faults, tag):
    from gen.faults import where
    lines = [f"Hints for {tag}: the numeric fault finder's top 15 (gen.faults, version 4).",
             "These are HINTS ONLY. In past reviews about 4 of every 10 were false or misnamed. Judge each against the pictures.",
             "Place: north/middle/south and west/centre/east thirds, then the box in m N of the south edge and m E.", ""]
    for i, f in enumerate(faults[:15]):
        later = "  [erosion stage]" if f.get("later") else ""
        also = f"  (also: {'; '.join(dict.fromkeys(f['also']))})" if f.get("also") else ""
        lines.append(f"{i + 1:2d}. {f['what']}: output {f['out']:.1f}, C3 {f['c3']:.1f} {f['unit']}; {where(f['box_m'])}{later}{also}")
    return "\n".join(lines) + "\n"


def main(tag):
    from relief import steps
    out = cm.GEN / "out"
    zo = np.load(out / f"{tag}_z.npy").astype(float)
    z3 = steps.c3()
    assert z3.shape == zo.shape == (cm.N20, cm.N20), (z3.shape, zo.shape)
    d = out / f"vision_{tag}"; d.mkdir(exist_ok=True)
    made = [("00_whole_patch.jpg", *pair(z3, zo, (0, SIZE, 0, SIZE), 50, 50,
                                         "The whole Patch, 4 x 4 km, north up. Hillshade (sun from the NW), contours every 50 m, labelled.",
                                         d / "00_whole_patch.jpg"))]
    for y in range(0, int(SIZE), TILE)[::-1]:
        for x in range(0, int(SIZE), TILE):
            name = f"tile_E{x:04d}_N{y:04d}.jpg"
            made.append((name, *pair(z3, zo, (x, x + TILE, y, y + TILE), 20, 100,
                                     f"1 km tile {x}-{x + TILE} m E, {y}-{y + TILE} m N. Contours every 20 m, labelled every 100 m.",
                                     d / name)))
    faults = json.loads((out / f"{tag}_faults.json").read_text())["faults"]
    (d / f"{tag}_hints.txt").write_text(hints(faults, tag), encoding="utf-8")
    for name, nbytes, q in made:
        assert nbytes < MAX_BYTES, name
        print(f"{name:26s} {nbytes / 1024:5.1f} KB  quality {q}")
    print(d)


if __name__ == "__main__":
    main(*sys.argv[1:])
