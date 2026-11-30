"""Numbered by-eye reading of C3 (Patch metres) and its ring (km from C3 SW). Positions +-200 m, unverified.
Run from Tools/: .venv/Scripts/python.exe ../Resources/Docs/Visuals/m03-reading/annotate.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import matplotlib.pyplot as plt
from pictures import cut, shade, save

# number: (box x0,y0,x1,y1 in Patch m, label point)
SHAPES = {
    1: ((900, 0, 2100, 4000), (1250, 1500)), 2: ((1000, 3200, 1700, 3900), (1400, 3450)),
    3: ((1050, 0, 2100, 4000), (1450, 2600)), 4: ((1300, 0, 3000, 4000), (2150, 3000)),
    5: ((1700, 0, 3300, 4000), (2600, 1200)), 6: ((1800, 0, 3200, 4000), (1950, 450)),
    7: ((0, 0, 1300, 4000), (300, 2700)), 8: ((0, 0, 1200, 3700), (550, 1650)),
    9: ((550, 2300, 1050, 3600), (720, 3350)), 10: ((0, 0, 350, 2300), (150, 700)),
    11: ((3400, 1700, 3850, 2200), (3620, 2020)), 12: ((3000, 2300, 4000, 4000), (3500, 3400)),
    13: ((3000, 0, 4000, 1700), (3550, 900)),
}

if __name__ == "__main__":
    z = cut("C3", 0, 0, 4, 4)
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.imshow(shade(z, 10), cmap="gray", extent=(0, 4000, 0, 4000))
    box = dict(boxstyle="circle", fc="yellow", alpha=0.9, lw=0)
    for n, ((a, b, c, d), (px, py)) in SHAPES.items():
        ax.add_patch(plt.Rectangle((a, b), c - a, d - b, fill=False, ec="orange", lw=0.6, ls="--"))
        ax.text(px, py, str(n), fontsize=11, ha="center", va="center", bbox=box)
    ax.set_title("C3 reading: numbers = shapes in m03-c3-reading.md; dashed = +-200 m boxes; Patch metres", fontsize=8)
    fig.tight_layout(); save(fig, "c3_annotated.jpg")

    ring = cut("C3", -4, -4, 8, 8)[::2, ::2]
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.imshow(shade(ring, 20), cmap="gray", extent=(-4, 8, -4, 8))
    ax.add_patch(plt.Rectangle((0, 0), 4, 4, fill=False, ec="yellow", lw=2))
    lab = dict(boxstyle="round", fc="white", alpha=0.85, lw=0)
    for (x, y), t in {(1.6, 6.5): "A main ridge + east cliff\ncontinue N (crest ~800 m)", (0.2, -2.8): "A continues S\n(crest ~510-600 m)",
                      (2.4, -3.3): "B valley floor continues N and S", (6.6, 1.6): "C eastern range body\n(rises E to ~1100 m)",
                      (5.0, 0.0): "C spurs run W/WSW;\ntips = shape 13", (4.6, 3.6): "D next hill (552 m),\n1.5 km NNE of shape 11",
                      (3.4, -1.3): "C southern lobe", (-2.6, 5.5): "E western plain\n(230-300 m)", (-2.6, -0.2): "F SW hill massif\n(does not touch C3)"}.items():
        ax.text(x, y, t, fontsize=7, bbox=lab, ha="center")
    ax.set_title("C3 ring 12x12 km, km from C3 SW corner; yellow = C3; letters = neighbour structures (by eye, unverified)", fontsize=8)
    fig.tight_layout(); save(fig, "ring_3x3_annotated.jpg")
