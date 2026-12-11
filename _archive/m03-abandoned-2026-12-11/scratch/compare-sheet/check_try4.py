"""Go-ahead check 3: the new sheet's plain panels equal the crest card's try 4 sheet.

Renders C3, C5 and the four try 4 Seeds with Tools/compare/sheet.py at the crest sheet's panel size
(560 px) and compares them with the panels cut from .scratch/crest-line/out/try4_plain.png.
Run from Tools/: .venv/Scripts/python.exe ../.scratch/compare-sheet/check_try4.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Tools"))
from compare import sheet  # noqa: E402

CREST = Path(__file__).resolve().parents[1] / "crest-line" / "out"
sheet.W = 560
ref = np.asarray(Image.open(CREST / "try4_plain.png").convert("RGB"), dtype=np.int16)
panels = sheet.load_real() | {f"Seed {s}": z for s, z in zip(sheet.SEEDS, sheet.load_new(CREST / "try4_saved").values())}
worst, lines = 0, []
for i, (name, z) in enumerate(panels.items()):
    ox, oy = 10 + (i % 3) * 570, 40 + (i // 3) * 590 + 18   # crest sheet.py's layout
    mine = np.asarray(sheet.panel(z, "plain"), dtype=np.int16)
    theirs = ref[oy:oy + 560, ox:ox + 560]
    d = np.abs(mine - theirs)
    worst = max(worst, int(d.max()))
    lines.append(f"{name:9s} max pixel difference {int(d.max())}, mean {d.mean():.3f}")
lines.append("PASS" if worst == 0 else f"DIFFERENT (worst {worst})")
lines.append("Compared at 560 px, the crest sheet's panel size; the delivered sheet draws the same "
             "panel() at 520 px, so this stands in for the 520 px panels, which have no 520 px reference.")
text = "\n".join(lines) + "\n"
print(text, end="")
(Path(__file__).with_name("check_try4.txt")).write_text(text)
