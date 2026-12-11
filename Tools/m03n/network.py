"""Network-first valleys: grow a branching stream tree up a slope, then carve it.

Method (Kelley, Malin and Nielson 1988; Genevaux et al. 2013, river tree grown from the
outlets with grow and branch probabilities and a minimum gap between branches): outlets sit
along the slope's foot; each tip steps upslope with a little wander, sometimes splits, and
stops at the upper boundary or when it would come closer than the gap to another branch.
Each node's channel lies below the start surface by a depth that grows with the number of
nodes upstream (a stand-in for catchment area), and channels never rise downstream. The
surface is then cut down to the steady slope rising from the channels at the valley side
angle (adapted: the papers fill heights by other means; the carve is ours).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from common import Arr


@dataclass
class Tree:
    x: Arr  # metres east
    y: Arr  # metres south
    parent: Arr  # index, -1 for an outlet
    up: Arr  # nodes upstream, itself included


def grow(
    rng: np.random.Generator,
    outlets: list[tuple[float, float]],
    upper_x: Any,
    heading: float,
    step_m: float,
    wander_rad: float,
    p_split: float,
    split_rad: tuple[float, float],
    gap_m: float,
    max_nodes: int = 6000,
) -> Tree:
    """upper_x(y) gives the x each branch must stay west of. heading: radians, 0 = due east
    (upslope on a west-dipping slope), positive turns north."""
    xs = [o[0] for o in outlets]
    ys = [o[1] for o in outlets]
    par = [-1] * len(outlets)
    root = list(range(len(outlets)))
    ang = [heading] * len(outlets)
    tips = list(range(len(outlets)))
    while tips and len(xs) < max_nodes:
        new_tips = []
        ax, ay = np.array(xs), np.array(ys)
        for t in tips:
            dirs = [ang[t] + rng.normal(0, wander_rad)]
            if rng.random() < p_split:
                a = rng.uniform(*split_rad)
                dirs = [ang[t] + a * 0.5, ang[t] - a * 0.5]
            for a in dirs:
                a = heading + np.clip(a - heading, -1.0, 1.0)
                nx = xs[t] + step_m * np.cos(a)
                ny = ys[t] - step_m * np.sin(a)
                if nx >= upper_x(ny):
                    continue
                # Too close to another tree (gap_m), or to a branch of its own tree other
                # than its recent ancestors (gap_m / 2.5, so a split's two arms can part)?
                d = np.hypot(ax - nx, ay - ny)
                own = np.zeros(d.size, bool)
                j = t
                for _ in range(6):
                    if j < 0:
                        break
                    own[j] = True
                    j = par[j]
                same = np.array(root) == root[t]
                if np.any(d[~same] < gap_m) or np.any(d[same & ~own] < gap_m / 2.5):
                    continue
                xs.append(nx)
                ys.append(ny)
                par.append(t)
                root.append(root[t])
                ang.append(a)
                new_tips.append(len(xs) - 1)
                ax = np.append(ax, nx)
                ay = np.append(ay, ny)
        tips = new_tips
    parent = np.array(par)
    up = np.ones(parent.size)
    for i in range(parent.size - 1, -1, -1):
        if parent[i] >= 0:
            up[parent[i]] += up[i]
    return Tree(np.array(xs), np.array(ys), parent, up)


def channels(
    shape: tuple[int, int],
    tree: Tree,
    surface_at: Any,
    low_at: Any,
    depth_m: float,
    depth_tip_m: float,
    up_ref: float,
    cell: float,
    origin_m: tuple[float, float],
) -> Arr:
    """Channel heights on the grid (inf where no channel). surface_at(x, y): the start
    height at node positions; low_at(y): the height the outlets meet (channels stay above
    it). origin_m is the (x, y) in metres of cell (0, 0). The cut itself is the steady
    slope from these channels (slump.repose), so no step appears where two valleys meet."""
    n = tree.parent.size
    frac = np.clip(np.log1p(tree.up) / np.log1p(up_ref), 0, 1)
    depth = depth_tip_m + (depth_m - depth_tip_m) * frac
    zc = np.maximum(surface_at(tree.x, tree.y) - depth, low_at(tree.y))
    for i in range(n - 1, -1, -1):  # children come after parents: downstream never higher
        p = tree.parent[i]
        if p >= 0:
            zc[p] = min(zc[p], zc[i] - 0.5)
    h, w = shape
    chan = np.full((h, w), np.inf)
    for i in range(n):
        p = tree.parent[i]
        if p < 0:
            continue
        seg = max(int(np.hypot(tree.x[i] - tree.x[p], tree.y[i] - tree.y[p]) / (cell / 2)), 1)
        t = np.linspace(0, 1, seg + 1)
        px = tree.x[p] + t * (tree.x[i] - tree.x[p])
        py = tree.y[p] + t * (tree.y[i] - tree.y[p])
        pz = zc[p] + t * (zc[i] - zc[p])
        c = np.round((px - origin_m[0]) / cell).astype(int)
        r = np.round((py - origin_m[1]) / cell).astype(int)
        ok = (r >= 0) & (r < h) & (c >= 0) & (c < w)
        np.minimum.at(chan, (r[ok], c[ok]), pz[ok])
    return chan
