"""The c3-valley judge: lineups of four shuffled tiles, three real and one under test.

Plan: .claude/go-ahead/2026-12-12-c3-valley.md ("The judge"). Each reviewer sees one test
tile's five lineups: the whole tiles, then four north-south strips placed by each tile's own
crest (west of the crest, the crest and its cliffs, the floor east of it, the east edge).
A test tile fails a kind if 6 or more of 8 reviewers pick it.

Run with Tools/.venv/Scripts/python.exe:
  judge.py pool                    picture of the real tiles (out/pool.png)
  judge.py sets <round> <keys>     lineups for a round; key to <keys>, away from reviewers
  judge.py tally <round> <keys>    counts from out/<round>/answers/
  judge.py author <round> <keys>   the author's lineup: Seeds, C3, S2s, C5s, N3s
  judge.py copies <round>          share of each Seed that is C3's or another Seed's ground
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

import matplotlib  # type: ignore[import-not-found]

matplotlib.use("Agg")
import c3patch as cp
import matplotlib.pyplot as plt  # type: ignore[import-not-found]
import numpy as np
from dem import hillshade, shaded_relief

N = cp.N
REVIEWERS = 8
FAIL_AT = 6
KINDS = ("whole", "west", "crest", "floor", "east")
WHAT = {
    "whole": "whole tiles, 4 x 4 km each",
    "west": "strips 1.3 km wide and 4 km tall, west of each tile's main ridge",
    "crest": "strips 1.4 km wide and 4 km tall, along each tile's main ridge",
    "floor": "strips 1.4 km wide and 4 km tall, east of each tile's main ridge",
    "east": "strips 1.4 km wide and 4 km tall, along each tile's east edge",
}
# Real tiles of C3's kind, outside the copy square (DEM row, col of the north-west corner).
POOL = {
    "S2s": (4500, 2850),  # same ridge, south of the copy square (calibration's held-out window)
    "C5s": (2800, 2900),  # C5, 1 km east so its crest sits where C3's does
    "N3s": (1750, 2900),  # same range, north
    "Nfar": (1000, 2800),  # same range, far north
    "W1": (3150, 1350),  # western range
    "W2": (3500, 1750),  # western range
    "N2s": (2250, 2800),  # same range, between C5 and N3 (added for round 2's new crops)
    "W3": (4150, 650),  # far west: a ridge with a broad plain east (added for round 2)
}
ROUNDS: dict[str, dict[str, Any]] = {
    "calib": {"real": ("C5s", "N3s", "Nfar"), "tests": ("neg:S2s", "pos:m03n101")},
    # Nfar left out after calibration: all 40 picks in the real-window set went to it
    # (smooth survey data).
    "r1": {"real": ("C5s", "N3s", "S2s"), "tests": ("seed:42", "seed:101", "seed:202", "seed:303")},
    # Try 2: new real crops, as the page asks. C5s and S2s drew most round-1 picks (decoys),
    # and N3s is used.
    "r2": {"real": ("N2s", "W3", "W1"), "tests": ("seed:42", "seed:101", "seed:202", "seed:303")},
}


def tile(name: str, src: cp.Source) -> np.ndarray:
    """Heights for a pool window, an M03N try-3 Seed or a c3patch Seed."""
    kind, _, arg = name.partition(":")
    if kind in ("neg", "real"):
        r, c = POOL[arg]
        return np.asarray(src.dem[r : r + N, c : c + N])
    if kind == "pos":  # needs PYTHONPATH=Tools/m03n (the calibration round only)
        from gen import generate, patch  # type: ignore[import-not-found]  # M03N's try 3, read-only

        return np.asarray(patch(generate(int(arg.removeprefix("m03n")))["final"]))
    if kind == "seed":
        return np.asarray(cp.generate(int(arg), src)["z"])
    raise ValueError(name)


def strips(z: np.ndarray) -> dict[str, np.ndarray]:
    """The whole tile's hillshade and four north-south strips placed by the tile's own crest."""
    hs = hillshade(z)
    xc = int(np.clip(np.median(cp.crest_track(z, 40, 260)), 50, N - 230))
    w0 = max(0, xc - 130)
    return {
        "whole": hs,
        "west": hs[:, w0 : w0 + 130],
        "crest": hs[:, xc - 50 : xc + 90],
        "floor": hs[:, xc + 90 : xc + 230],
        "east": hs[:, N - 140 :],
    }


def lineup(images: list[np.ndarray], path: Path, scale: int) -> None:
    """Four grey images side by side, labelled A-D."""
    w = sum(im.shape[1] for im in images) * scale + 3 * 24
    h = images[0].shape[0] * scale + 40
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100)
    x = 0
    for letter, im in zip("ABCD", images, strict=True):
        ax = fig.add_axes((x / w, 0, im.shape[1] * scale / w, (h - 40) / h))
        ax.imshow(im, cmap="gray", vmin=0, vmax=1, interpolation="nearest")
        ax.set_xticks([])
        ax.set_yticks([])
        fig.text(
            (x + im.shape[1] * scale / 2) / w,
            1 - 20 / h,
            letter,
            ha="center",
            va="center",
            fontsize=16,
        )
        x += im.shape[1] * scale + 24
    fig.savefig(path, dpi=100)
    plt.close(fig)


def make_sets(rnd: str, keys: Path) -> None:
    spec = ROUNDS[rnd]
    out = cp.OUT / rnd
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng({"calib": 7, "r1": 11, "r2": 13}[rnd])
    src = cp.Source()
    real = {n: strips(tile(f"real:{n}", src)) for n in spec["real"]}
    key: dict[str, Any] = {}
    for test in spec["tests"]:
        z = tile(test, src)
        if test.startswith("seed:"):
            np.save(out / f"seed_{test[5:]}.npy", z.astype(np.float32))
        parts = strips(z)
        set_id = "".join(rng.choice(list("bcdfghjkmnpqrstvwxz"), 4))
        (out / set_id).mkdir(exist_ok=True)
        letters: dict[str, dict[str, str]] = {}
        for i, kind in enumerate(KINDS, 1):
            names = ["test", *spec["real"]]
            order = [names[j] for j in rng.permutation(4)]
            lineup(
                [parts[kind] if n == "test" else real[n][kind] for n in order],
                out / set_id / f"{i}.png",
                1 if kind == "whole" else 2,
            )
            letters[kind] = dict(zip("ABCD", order, strict=True))
        key[set_id] = {"test": test, "letters": letters}
    keys.write_text(json.dumps(key, indent=1))
    print(f"{len(key)} sets in {out}; key in {keys}")


def tally(rnd: str, keys: Path) -> None:
    key = json.loads(keys.read_text())
    ans_dir = cp.OUT / rnd / "answers"
    rows = []
    for set_id, k in key.items():
        picks = {kind: 0 for kind in KINDS}
        by_tile: dict[str, int] = {}
        n = 0
        for f in sorted(ans_dir.glob(f"{set_id}-*.txt")):
            n += 1
            got = dict(re.findall(r"^\s*([1-5])\s*:\s*([ABCD])\b", f.read_text(), re.M))
            for i, kind in enumerate(KINDS, 1):
                name = k["letters"][kind].get(got.get(str(i), "?"), "none")
                by_tile[name] = by_tile.get(name, 0) + 1
                if name == "test":
                    picks[kind] += 1
        fails = [kind for kind in KINDS if picks[kind] >= FAIL_AT]
        rows.append((k["test"], set_id, n, picks, fails, by_tile))
    for test, set_id, n, picks, fails, by_tile in rows:
        counts = "  ".join(f"{kind} {picks[kind]}/{n}" for kind in KINDS)
        print(
            f"{test:14s} {set_id}  {counts}  -> "
            f"{'fails ' + ', '.join(fails) if fails else 'passes'}"
        )
        print(f"{'':14s} picks over all 5 kinds by tile: {by_tile}")


def author_lineups(rnd: str, keys: Path) -> None:
    """One picture: the round's Seeds and real C3, S2s, C5s and N3s, shuffled, labelled A-H.

    One picture, not one per Seed: with the same real tiles in every per-Seed picture, the
    second picture showed which tile had changed, so only the first pick was blind.
    """
    out = cp.OUT / rnd
    rng = np.random.default_rng({"r1": 21, "r2": 23}[rnd])
    src = cp.Source()
    tiles = {"C3": src.dem[cp.C3[0] : cp.C3[0] + N, cp.C3[1] : cp.C3[1] + N]}
    for n in ("S2s", "C5s", "N3s"):
        r, c = POOL[n]
        tiles[n] = src.dem[r : r + N, c : c + N]
    for f in sorted(out.glob("seed_*.npy")):
        tiles["seed:" + f.stem.removeprefix("seed_")] = np.load(f).astype(np.float64)
    order = [list(tiles)[j] for j in rng.permutation(len(tiles))]
    letters = "ABCDEFGH"[: len(order)]
    rows = -(-len(order) // 4)
    fig, axs = plt.subplots(rows, 4, figsize=(18, 5 * rows))
    for ax, letter, n in zip(axs.flat, letters, order, strict=False):
        shaded_relief(ax, tiles[n], vmin=150, vmax=1150, title=letter)
        ax.title.set_fontsize(16)
    made = sum(n.startswith("seed:") for n in order)
    fig.suptitle(
        f"{made} of these {len(order)} tiles were made by the generator; the rest are real ground "
        "(one of them C3). Which look made?",
        fontsize=15,
    )
    fig.savefig(out / "lineup_author_all.png", dpi=130, bbox_inches="tight")  # ~1 px per 10 m cell
    plt.close(fig)
    keys.write_text(json.dumps(dict(zip(letters, order, strict=True)), indent=1))
    print(f"author lineup {out / 'lineup_author_all.png'}; key in {keys}")


def copied(
    a: np.ndarray, b: np.ndarray, block: int = 50, reach: int = 40, like: float = 0.9
) -> float:
    """Share of a's 500 m blocks whose detail turns up in b within `reach` cells (NCC above `like`).

    Detail is height minus a 200 m blur: a block matches only the same ground, not a like slope.
    """
    from scipy.ndimage import gaussian_filter, uniform_filter  # type: ignore[import-untyped]
    from scipy.signal import fftconvolve  # type: ignore[import-untyped]

    da = a - gaussian_filter(a, 20)
    db = b - gaussian_filter(b, 20)
    found = total = 0
    for r in range(0, N - block + 1, block):
        for c in range(0, N - block + 1, block):
            t = da[r : r + block, c : c + block]
            t = (t - t.mean()) / (t.std() + 1e-9)
            r0, c0 = max(0, r - reach), max(0, c - reach)
            w = db[r0 : min(N, r + block + reach), c0 : min(N, c + block + reach)]
            num = fftconvolve(w, t[::-1, ::-1], mode="valid")
            n = block * block
            mean = uniform_filter(w, block, mode="constant")
            sq = uniform_filter(w * w, block, mode="constant")
            h = block // 2
            mean = mean[h : h + num.shape[0], h : h + num.shape[1]]
            sq = sq[h : h + num.shape[0], h : h + num.shape[1]]
            std = np.sqrt(np.maximum(sq - mean * mean, 1e-12))
            found += bool((num / (n * std)).max() > like)
            total += 1
    return found / total


def copies(rnd: str) -> None:
    """Per Seed of a round: the share that is C3's or another Seed's ground, near the same place."""
    src = cp.Source()
    c3 = src.dem[cp.C3[0] : cp.C3[0] + N, cp.C3[1] : cp.C3[1] + N]
    real = {
        n: src.dem[r : r + N, c : c + N] for n, (r, c) in POOL.items() if n in ("S2s", "C5s", "N3s")
    }
    seeds = {
        f.stem.removeprefix("seed_"): np.load(f).astype(np.float64)
        for f in sorted((cp.OUT / rnd).glob("seed_*.npy"))
    }
    for n, z in real.items():
        print(f"real {n:4s}: in C3 {copied(z, c3):4.0%}  (reference: unrelated real ground)")
    for s, z in seeds.items():
        others = "  ".join(f"in {t} {copied(z, seeds[t]):4.0%}" for t in seeds if t != s)
        print(f"seed {s:4s}: in C3 {copied(z, c3):4.0%}  {others}")


def pool_picture() -> None:
    src = cp.Source()
    names = list(POOL)
    fig, axs = plt.subplots(1, len(names) + 1, figsize=(4 * (len(names) + 1), 4.6))
    c3 = src.dem[cp.C3[0] : cp.C3[0] + N, cp.C3[1] : cp.C3[1] + N]
    shaded_relief(axs[0], c3, vmin=150, vmax=1150, title="C3 (reference, not a lineup tile)")
    for ax, n in zip(axs[1:], names, strict=True):
        r, c = POOL[n]
        shaded_relief(
            ax,
            src.dem[r : r + N, c : c + N],
            vmin=150,
            vmax=1150,
            title=f"{n}: DEM row {r}, col {c}",
        )
    fig.suptitle(
        "Real tiles for the lineups: windows of C3's kind outside the copy square "
        "(same colours and light)"
    )
    fig.savefig(cp.OUT / "pool.png", dpi=80, bbox_inches="tight")
    print(cp.OUT / "pool.png")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pool":
        pool_picture()
    elif cmd == "sets":
        make_sets(sys.argv[2], Path(sys.argv[3]))
    elif cmd == "tally":
        tally(sys.argv[2], Path(sys.argv[3]))
    elif cmd == "author":
        author_lineups(sys.argv[2], Path(sys.argv[3]))
    elif cmd == "copies":
        copies(sys.argv[2])
