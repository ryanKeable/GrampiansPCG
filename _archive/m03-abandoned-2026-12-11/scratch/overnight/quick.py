"""Quick look: C3 and C5 beside one or more runs' Patch heights (20 m, hillshade NW 45)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Tools"))
from compare.sheet import load_real, hillshade, bm  # noqa: E402

real = load_real()
panels = [("C3", real["C3"]), ("C5", real["C5"])]
for p in sys.argv[2:]:
    z = np.load(p)["z"].astype(float)
    panels.append((Path(p).parent.name + "/" + Path(p).stem, bm(z, 2)))
W = 400
img = Image.new("RGB", (len(panels) * (W + 10), W + 24), "white")
d = ImageDraw.Draw(img)
for i, (n, z) in enumerate(panels):
    im = Image.fromarray((hillshade(z) * 255).astype(np.uint8)).resize((W, W)).convert("RGB")
    img.paste(im, (i * (W + 10), 22))
    d.text((i * (W + 10) + 4, 4), f"{n}  {z.min():.0f}-{z.max():.0f} m", fill="black")
img.save(sys.argv[1])
