"""R1 ravine pictures: C3 | a2_final | an R1 run, same crops as the A2 census (m03-forms-a2/forms_a2.py). Usage: r1_pictures.py <run name>"""
import sys
from pathlib import Path
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
sys.argv += [] if len(sys.argv) > 1 else ["r1_try2"]
import importlib.util
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from relief import visual_audit as va
from relief.tracers import marks
spec = importlib.util.spec_from_file_location("fa", r"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-forms-a2/forms_a2.py")
src = Path(spec.origin).read_text().replace("\nmain()", "\n")            # reuse panel(), not the census run
fa = {}; exec(compile(src, spec.origin, "exec"), fa)
OUT = Path(__file__).parent
RUNS = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/"
CROPS = [("floor", (1200, 4000, 0, 4000), {"flat", "trunk"}, "Valley floor: flat < 3 deg (blue tint), trunk river (blue)"),
         ("meanders", (1500, 3000, 0, 1600), {"trunk", "flat"}, "South trunk close-up"),
         ("whole", (0, 4000, 0, 4000), {"crest", "steep", "trunk", "edge"}, "Whole window: crest (red), cliff (orange), trunk, floor edge")]

zs = [("C3", va.windows20(("C3",))["C3"]), ("a2_final (before)", va.to20(va.load_seed(RUNS + "a2_final", 42))),
      (f"{sys.argv[1]} (R1)", va.to20(va.load_seed(RUNS + sys.argv[1], 42)))]
ms = [marks(z) for _, z in zs]
for name, box, show, cap in CROPS:
    w, h = box[1] - box[0], box[3] - box[2]
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 10.5 / 3 * h / w + 0.35), dpi=100)
    for ax, (t, z), m in zip(axs, zs, ms):
        fa["panel"](ax, z, m, box, show, t)
    fig.suptitle(cap, fontsize=8, y=0.995); fig.subplots_adjust(0.01, 0.01, 0.99, 0.92, 0.03)
    fig.savefig(OUT / f"{name}.jpg", pil_kwargs={"quality": 80}); plt.close(fig)
    print(OUT / f"{name}.jpg")
