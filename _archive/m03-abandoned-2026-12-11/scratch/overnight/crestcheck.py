"""Crest after the run against the drawn crest: per 800 m band, the highest ground and its x."""
import json, sys
import numpy as np
for p in sys.argv[1:]:
    z = np.load(p)["z"]; info = json.load(open(p.replace(".npz", ".json")))
    c = info["causes"]
    out = []
    for r0 in range(0, 400, 80):
        band = z[r0:r0 + 80, :300]
        rr, cc = np.unravel_index(band.argmax(), band.shape)
        y = 4000 - (r0 + rr) * 10
        drawn = c["zmid"] + c["plunge"] * (y - 2000) / 1000
        out.append(f"y{y}: {band.max():.0f} (drawn {drawn:.0f}) x{cc*10}")
    print(p, "x0", round(c["x0"]), " | ".join(out))
