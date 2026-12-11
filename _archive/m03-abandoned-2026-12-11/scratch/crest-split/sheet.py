"""Crest split sheet: real (C3, C5), try 4, the split; plain and highlighted, 20 m. And a map of
where the heights moved (split minus try 4, 10 m, red up, blue down, +-10 m full colour; the
black line is the crest).
Run from Tools/: .venv/Scripts/python.exe ../.scratch/crest-split/sheet.py"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path.cwd()))
from compare.sheet import SEEDS, W, draw, load_new, load_real  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"


def named(folder, prefix):
    return {f"{prefix} {s}": z for s, z in zip(SEEDS, load_new(folder).values())}


rows = [("real", load_real()), ("accepted", named(OUT / "try4", "Try 4")), ("this step", named(OUT / "split", "Split"))]
for kind, what in {"plain": "Plain", "highlight": "Highlighted: crest red, peaks red, saddles blue, valley low line cyan"}.items():
    draw(rows, kind, f"Crest split. {what}. 4 x 4 km, north up, 20 m, light NW 45 deg", OUT / f"split_{kind}.png")

font, big = ImageFont.load_default(size=18), ImageFont.load_default(size=22)
gap, head = 14, 30
img = Image.new("RGB", (4 * W + 5 * gap, 46 + W + head + gap), "white")
dr = ImageDraw.Draw(img)
dr.text((gap, 10), "Where the heights moved: split minus try 4. Red up, blue down, full colour at 10 m; black = crest. 4 x 4 km, north up", fill="black", font=big)
for j, s in enumerate(SEEDS):
    a, b = np.load(OUT / "split" / f"seed{s}.npz"), np.load(OUT / "try4" / f"seed{s}.npz")
    d = np.clip((a["z"] - b["z"]) / 10.0, -1, 1)
    rgb = np.full(d.shape + (3,), 255.0)
    rgb[..., 1] -= 255 * np.abs(d)
    rgb[..., 2] -= 255 * np.clip(d, 0, 1)
    rgb[..., 0] -= 255 * np.clip(-d, 0, 1)
    pim = Image.fromarray(rgb.astype(np.uint8)).resize((W, W), Image.NEAREST)
    pd = ImageDraw.Draw(pim)
    k = W / 400
    pd.line([(x / 10 * k, (r + 0.5) * k) for r, x in enumerate(a["xc"])], fill="black", width=1)
    ox = gap + j * (W + gap)
    dr.text((ox, 50), f"Seed {s}: largest move {np.abs(a['z'] - b['z']).max():.1f} m", fill="black", font=font)
    img.paste(pim, (ox, 46 + head))
img.save(OUT / "split_diff.png")
print("written", *sorted(p.name for p in OUT.glob("split_*.png")))
