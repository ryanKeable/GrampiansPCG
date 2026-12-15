import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
from relief import visual_audit as va, measures
from matplotlib.colors import LightSource
from PIL import Image, ImageDraw
run = Path(r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out") / sys.argv[1]
g = {"C3": va.windows20(("C3",))["C3"]}
for s in (42, 101, 202): g[str(s)] = measures.seed_grid(run, s)
ls = LightSource(315, 45)
big = sys.argv[2] == "whole"
tiles = []
for k, z in g.items():
    z = np.flipud(z) if False else z
    if not big: z = z[75:200, 125:200]          # SE box, north-up rows as in se_census
    h = ls.hillshade(z, vert_exag=2, dx=20, dy=20)
    im = Image.fromarray((h * 255).astype(np.uint8)).resize((int(sys.argv[3]), int(sys.argv[3]) * z.shape[0] // z.shape[1]))
    ImageDraw.Draw(im).text((4, 4), k, fill=255)
    tiles.append(im)
w, hh = tiles[0].size
o = Image.new("L", (2 * w + 4, 2 * hh + 4), 255)
for i, t in enumerate(tiles): o.paste(t, ((i % 2) * (w + 4), (i // 2) * (hh + 4)))
o.save(sys.argv[4], quality=80)
