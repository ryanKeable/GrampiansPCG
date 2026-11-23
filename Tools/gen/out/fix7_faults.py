"""Write gen/out/<tag>_faults.json for an existing <tag>_z.npy (gen.vision needs it for the finder hints). Usage: fix7_faults.py tag"""
import json, sys
import numpy as np
from gen import faults as f, common as cm
from relief import steps
tag = sys.argv[1]
z3, zo = steps.c3(), np.load(cm.GEN / "out" / f"{tag}_z.npy").astype(float)
found, rose = f.find(z3, zo)
(cm.GEN / "out" / f"{tag}_faults.json").write_text(json.dumps({"self_check_faults": len(f.find(z3, z3)[0]), "faults": found, "rose": rose}, indent=1))
print(tag, "non-LATER fault total", round(sum(x["size"] for x in found if not x["later"]), 1))
