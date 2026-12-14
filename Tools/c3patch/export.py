"""Patch Compare export: real C3 or a Seed as a 16-bit heightmap PNG for Unreal Mesh Terrain.

Plan: .claude/go-ahead/2026-12-14-m04-patch-compare.md; card M04 Patch Compare.

Each export writes three files to out/export/<name>/:
  height.png     16-bit greyscale, row 0 north, column 0 west; 0 = lowest, 65535 = highest
  height.json    size, cells, lowest and highest height (m), height step, source, code hash
  hillshade.png  8-bit hillshade (sun from the north-west), for a side-by-side look

Run with Tools/.venv/Scripts/python.exe:
  export.py c3                  export real C3 (DEM rows 3600-4000, columns 2800-3200)
  export.py seed <n>            export Seed n from the c3patch generator
  export.py check               export C3 and Seeds 42, 101, 202, 303; read them back; picture
  export.py verify <n>          add Seed n to the verified list
  export.py verified            print the verified list
  export.py clear --yes         empty the verified list (the window asks first)

Data: Vicmap Elevation 10 m DEM, CC BY 4.0 (Resources/Docs/Plan.md).
"""

from __future__ import annotations

import datetime
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

import c3patch as cp
import numpy as np
import numpy.typing as npt
from dem import CELL_M, hillshade
from PIL import Image  # type: ignore[import-not-found]

Arr = npt.NDArray[np.float64]

HERE = Path(__file__).resolve().parent
EXPORT = HERE / "out" / "export"
VERIFIED = HERE / "verified_seeds.json"
SHIPPED = (42, 101, 202, 303)
FULL = 65535


def code_hash() -> str:
    """Short sha1 of the generator and this file, so an export names the code that made it."""
    h = hashlib.sha1()
    for f in ("c3patch.py", "export.py"):
        h.update((HERE / f).read_bytes())
    return h.hexdigest()[:12]


def heights(name: str, src: cp.Source) -> Arr:
    """400 x 400 heights in metres, row 0 north: 'c3' or a Seed number as text."""
    if name == "c3":
        r, c = cp.C3
        return np.asarray(src.dem[r : r + cp.N, c : c + cp.N], dtype=np.float64)
    return np.asarray(cp.generate(int(name), src)["z"], dtype=np.float64)


def export(name: str, z: Arr) -> Path:
    """Write height.png, height.json and hillshade.png for one Patch; return its folder."""
    if not np.isfinite(z).all():
        raise ValueError(f"{name}: heights hold NaN or infinity")
    lo, hi = float(z.min()), float(z.max())
    if hi - lo < 0.01:
        raise ValueError(f"{name}: flat Patch ({lo:.3f}-{hi:.3f} m), nothing to stretch")
    q = np.rint((z - lo) / (hi - lo) * FULL).astype(np.uint16)
    out = EXPORT / (f"seed_{name}" if name != "c3" else "c3")
    out.mkdir(parents=True, exist_ok=True)
    Image.fromarray(q).save(out / "height.png")
    Image.fromarray(np.rint(hillshade(z) * 255).astype(np.uint8)).save(out / "hillshade.png")
    meta: dict[str, Any] = {
        "name": name,
        "source": "DEM rows 3600-4000, columns 2800-3200"
        if name == "c3"
        else f"c3patch.generate({name})",
        "samples": int(z.shape[0]),
        "cell_m": CELL_M,
        "size_m": z.shape[0] * CELL_M,
        "low_m": lo,
        "high_m": hi,
        "step_cm": (hi - lo) / FULL * 100.0,
        "rows": "row 0 north, column 0 west",
        "code": code_hash(),
    }
    (out / "height.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    return out


def read_back(out: Path) -> Arr:
    """Heights in metres decoded from an export folder's height.png and height.json."""
    meta = json.loads((out / "height.json").read_text(encoding="utf-8"))
    q = np.asarray(Image.open(out / "height.png"), dtype=np.float64)
    return np.asarray(meta["low_m"] + q / FULL * (meta["high_m"] - meta["low_m"]))


def corr(a: Arr, b: Arr) -> float:
    return float(np.corrcoef(a.ravel(), b.ravel())[0, 1])


def approved(name: str) -> Arr | None:
    """The Seed heights the author closed as ready to import (c3-valley card), if any."""
    f = HERE / "out" / "r2" / f"seed_{name}.npy"
    return np.asarray(np.load(f), dtype=np.float64) if name != "c3" and f.exists() else None


def assess(z: Arr, back: Arr, half_m: float, ref: Arr | None) -> tuple[list[str], str]:
    """Faults in a read-back against its source (and the approved Seed), and a summary line."""
    faults = []
    err = float(np.abs(back - z).max())
    if err > half_m + 1e-9:
        faults.append(f"read-back off by {err * 100:.3f} cm")
    hs, hb = hillshade(z), hillshade(back)
    same = corr(hs, hb)
    if same < 0.99:
        faults.append(f"hillshade r {same:.4f}")
    turned = {"N-S flip": back[::-1], "E-W mirror": back[:, ::-1], "transpose": back.T}
    rs = {k: corr(hs, hillshade(v)) for k, v in turned.items()}
    faults += [f"matches its {k} (r {r:.2f})" for k, r in rs.items() if r > 0.5]
    line = f"max error {err * 100:.3f} cm (limit {half_m * 100:.3f}), hillshade r {same:.4f}, "
    line += ", ".join(f"{k} r {r:.2f}" for k, r in rs.items())
    if ref is not None:
        e2 = float(np.abs(back - ref).max())
        if e2 > half_m + 1e-4:  # the .npy files are float32: about 0.01 cm at 900 m
            faults.append(f"differs from the approved Seed by {e2 * 100:.3f} cm")
        line += f", vs approved {e2 * 100:.3f} cm"
    return faults, line


def check_verified(path: Path) -> list[str]:
    """Round trip on a scratch list: add, add again, refuse a clear without --yes, clear."""
    faults = []
    save_verified([], path)
    verify(42, path)
    verify(42, path)
    verify(7, path)
    if [s["seed"] for s in load_verified(path)] != [42, 7]:
        faults.append(f"add gave {load_verified(path)}")
    if main(["clear"], path) != 2 or len(load_verified(path)) != 2:
        faults.append("clear without --yes did not refuse")
    if main(["clear", "--yes"], path) != 0 or load_verified(path):
        faults.append("clear --yes did not empty the list")
    path.unlink()
    return faults


def check() -> int:
    """Export C3 and the shipped Seeds, read each back, test Seed 42 twice; one picture."""
    import matplotlib  # type: ignore[import-not-found]

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]

    src = cp.Source()
    names = ["c3", *[str(s) for s in SHIPPED]]
    fig, ax = plt.subplots(2, len(names), figsize=(4 * len(names), 8.6))
    fails = 0
    for i, name in enumerate(names):
        z = heights(name, src)
        out = export(name, z)
        back = read_back(out)
        meta = json.loads((out / "height.json").read_text(encoding="utf-8"))
        faults, line = assess(z, back, meta["step_cm"] / 200.0, approved(name))
        fails += bool(faults)
        print(
            f"{name:>4}: {meta['low_m']:.1f}-{meta['high_m']:.1f} m, step {meta['step_cm']:.2f} cm"
        )
        print(f"      {line}  {'ok' if not faults else 'FAIL: ' + '; '.join(faults)}")
        hs, hb = hillshade(z), hillshade(back)
        ext = (0, 4, 0, 4)
        label = "C3 (real)" if name == "c3" else f"Seed {name}"
        for row, (img, what) in enumerate(((hs, "source"), (hb, "from height.png"))):
            ax[row, i].imshow(img, cmap="gray", vmin=0, vmax=1, extent=ext, origin="upper")
            ax[row, i].set_title(f"{label}: {what}", fontsize=11)
            ax[row, i].set_xlabel("km east")
        ax[0, i].set_ylabel("km north")
        ax[1, i].set_ylabel("km north")
    fig.suptitle("Patch Compare export: top, the heights as made; bottom, read back from the PNG")
    fig.tight_layout()
    fig.savefig(EXPORT / "compare_2d.png", dpi=100)
    plt.close(fig)

    a = (EXPORT / "seed_42" / "height.png").read_bytes()
    export("42", heights("42", src))
    b = (EXPORT / "seed_42" / "height.png").read_bytes()
    print(f"Seed 42 exported twice: {'byte-identical' if a == b else 'DIFFERENT'}")
    fails += a != b
    vf = check_verified(EXPORT / "verified_test.json")
    print(f"verified list round trip: {'ok' if not vf else 'FAIL: ' + '; '.join(vf)}")
    fails += bool(vf)
    print(f"picture: {EXPORT / 'compare_2d.png'}")
    return fails


def load_verified(path: Path = VERIFIED) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return list(json.loads(path.read_text(encoding="utf-8"))["seeds"])


def save_verified(seeds: list[dict[str, Any]], path: Path = VERIFIED) -> None:
    path.write_text(json.dumps({"seeds": seeds}, indent=2) + "\n", encoding="utf-8")


def verify(seed: int, path: Path = VERIFIED) -> None:
    seeds = [s for s in load_verified(path) if s["seed"] != seed]
    seeds.append({"seed": seed, "date": datetime.date.today().isoformat()})
    save_verified(seeds, path)


def main(argv: list[str], verified: Path = VERIFIED) -> int:
    cmd = argv[0] if argv else ""
    if cmd == "c3":
        print(export("c3", heights("c3", cp.Source())))
    elif cmd == "seed" and len(argv) == 2:
        print(export(argv[1], heights(str(int(argv[1])), cp.Source())))
    elif cmd == "check":
        return 1 if check() else 0
    elif cmd == "verify" and len(argv) == 2:
        verify(int(argv[1]), verified)
    elif cmd == "verified":
        print(json.dumps(load_verified(verified)))
    elif cmd == "clear" and argv[1:] == ["--yes"]:
        save_verified([], verified)
    elif cmd in ("", "-h", "--help"):
        print(__doc__)
        return 2
    else:
        print(f"export.py: refused {' '.join(argv)!r}; run with -h for the commands")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
