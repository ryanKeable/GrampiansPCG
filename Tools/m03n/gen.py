"""M03N generator, try 3: a Patch (4x4 km, 10 m cells) built form by form from a Seed and dials.

Each form has its own dials (one dataclass), its own random stream (the Seed plus the form's
number), a draw_<form> that takes only the Seed and that form's dials and returns every random
value the form uses, and a build_<form> that turns the draws into the form's own output, given
the outputs of the forms it connects to (CONNECTS below). test_forms.py checks both: a dial
moves no other form's draws, and moves no form's output except its own and those it connects to.

Try 3 methods (one change of method per form after two tries, card gap 5):
- cuesta: the crest line and a bedding surface dipping west (the top of the hard Serra layer);
- cliffs: the hard cap's thickness along strike, broken into joint blocks;
- scarp: rock slumps to the angle its layer holds (slump.py): free face in the cap, a soft slope
  easing to a debris apron, alluvium at the base;
- dip valleys: a branching stream tree grown up the dip slope and carved (network.py);
- creek: river first, a sine-generated meander (Langbein and Leopold 1966) laid at the scarp's
  base, with a bed below the floor;
- floor: alluvium laid around the creek, rising gently away from it (river first);
- eastern hills: ridged noise grained NNE, then cut by stream power on the hills alone;
- western lowland: stopped after two tries (no method in the research); try 2's method kept.

Order and connections follow the reference relief, west to east: western lowland, dip slope
with its valleys, crest, cliffs and scarp, footslope, strike-valley floor with its creek,
eastern hills. Forms that reach in from neighbouring cells (lowland, eastern hills, the
ridge's ends) are built on a 1 km margin around the Patch, and the Patch shows only its part.

Dial notes: "C3 a, C5 b" = measured by forms_ref.py; "fitted" = set so the Seeds' measure
lands in the C3-C5 range; "unsourced" = a modelling choice with no source or measure.

Run: Tools/.venv/Scripts/python.exe Tools/m03n/gen.py 42 101 202 303
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from common import CELL_M, OUT, Arr
from hydro import flow, incise
from network import channels, grow
from scipy.ndimage import distance_transform_edt, gaussian_filter  # type: ignore[import-untyped]
from slump import climb_width, repose, slope_map

PAD = 100  # margin cells (1 km) on every side
SIZE = 400 + 2 * PAD
FORM_IDS = {
    "cuesta": 1,
    "cliffs": 2,
    "dip_valleys": 3,
    "floor": 4,
    "creek": 5,
    "hills": 6,
    "west": 7,
    "scarp": 8,
}
# Which forms each form's output feeds (the reference's connections). A dial may move its own
# form's output and, through these, the outputs downstream; test_forms.py checks no other.
CONNECTS = {
    "cuesta": ["cliffs", "west", "scarp", "hills", "dip_valleys"],
    "cliffs": ["scarp"],
    "west": ["scarp", "dip_valleys"],
    "floor": ["scarp", "creek", "hills"],
    "scarp": ["creek", "dip_valleys"],
    "creek": ["floor", "hills", "scarp"],
    "hills": ["scarp"],
    "dip_valleys": [],
}
R = tuple[float, float]


@dataclass
class WestDials:  # stopped after try 2: unchanged
    level_m: R = (270.0, 330.0)  # lowland height C5 279, C3 323 (try 2 range missed it)
    south_fall_m_per_km: R = (0.0, 25.0)  # fitted: C3/C5 lowland lies in the south half
    west_fall_m_per_km: R = (20.0, 40.0)  # unsourced
    texture_m: float = 15.0  # fitted: lowland share C3 0.017, C5 0.028 (rough foot ground)


@dataclass
class CuestaDials:
    crest_x_km: R = (1.1, 2.5)  # C3 1.16, C5 2.43
    bearing_deg: R = (-4.0, 13.0)  # C3 -3.7, C5 12.7
    wander_m: R = (85.0, 135.0)  # sd: C3 85, C5 134
    wander_wavelength_km: R = (0.5, 1.3)  # fitted: the measure keeps bends under 2 km
    height_m: R = (640.0, 860.0)  # median: C3 622, C5 866; fitted for notches and wear
    trend_m_per_km: R = (-60.0, 60.0)  # fitted: crest range C3 461-913, C5 765-989
    notches: tuple[int, int] = (3, 4)  # C3 3, C5 4
    notch_depth_m: R = (70.0, 130.0)  # fitted: to show as >= 25 m notches
    notch_sigma_km: R = (0.08, 0.15)  # unsourced
    block_offset_m: R = (-60.0, 120.0)  # fitted: high blocks, C3 north, C5 spread
    block_edge_km: float = 0.2  # unsourced
    dip_gradient: R = (0.28, 0.32)  # C3 0.31, C5 0.29


@dataclass
class CliffDials:
    rows_share: R = (0.35, 0.65)  # fitted: rows with cliff C3 0.41, C5 0.76 (the bends add)
    cap_m: R = (35.0, 60.0)  # fitted: over-45 deg share C3 1.1 %, C5 1.9 %
    face_deg: float = 65.0  # fitted: over-45 deg share
    joint_block_m: R = (150.0, 300.0)  # unsourced: blocky cliff runs in C3/C5 pictures
    joint_min: float = 0.25  # unsourced: thinnest cap in a joint block, as a share


@dataclass
class ScarpDials:
    s_hi: R = (0.45, 0.6)  # fitted: scarp gradient C3 0.36, C5 0.42
    s_lo: float = 0.06  # fitted: the apron's foot, just under the 4 deg floor test
    h_apron_m: R = (150.0, 260.0)  # fitted: scarp width C3 740, C5 790
    p_apron: float = 1.0  # unsourced: shape of the waning slope
    face_noise_m: float = 10.0  # unsourced: start roughness for the face gullies
    gully_k: float = 1.5e-5  # fitted: C5 east-face gullies
    gully_steps: int = 25  # fitted with gully_k
    gully_m: float = 0.5  # unsourced: usual stream-power area exponent
    gully_dt: float = 2000.0  # model time per step


@dataclass
class ValleyDials:
    spacing_m: R = (330.0, 500.0)  # fitted: crossings spacing C5 375, C3 556 (branches add)
    step_m: float = 50.0  # unsourced: node spacing along a branch
    wander_deg: float = 12.0  # unsourced
    p_split: R = (0.10, 0.22)  # unsourced (Genevaux 2013 uses grow and split probabilities)
    split_deg: R = (45.0, 80.0)  # unsourced
    trend_deg: R = (-5.0, 35.0)  # fitted: C3 near west, C5 WSW-SW (heading of growth, +N)
    depth_m: R = (45.0, 95.0)  # deepest tenth C3 51, C5 93
    depth_tip_m: float = 6.0  # unsourced
    side_slope: R = (0.4, 0.6)  # fitted: sharp spurs between valleys (C5 pictures)
    floor_half_m: float = 8.0  # unsourced
    crest_gap_m: float = 70.0  # unsourced: valley heads stop short of the crest
    smooth_passes: int = 6  # unsourced: soften the V cut


@dataclass
class FloorDials:
    level_m: R = (340.0, 420.0)  # C3 350, C5 419
    gradient: R = (0.004, 0.012)  # unsourced: along strike; sign drawn per Seed
    alluvium_m: R = (0.0, 6.0)  # fitted: floor width C5 none, C3 860 m (with the apron's foot)
    s_floor: float = 0.015  # unsourced: floor rises away from the creek
    wobble: float = 0.5  # unsourced: alluvium thickness varies along strike


@dataclass
class CreekDials:
    depth_m: R = (1.0, 6.0)  # C3 1.1, C5 6.0
    max_angle_rad: R = (0.8, 1.1)  # sinuosity 1/J0(w) 1.19-1.39 (C5 1.31, C3 1.61 on D8 paths)
    wavelength_km: R = (0.3, 0.6)  # unsourced
    angle_wobble: float = 0.3  # unsourced: meanders not all alike
    bank_slope: float = 0.4  # unsourced: banks under 45 deg
    bed_half_m: float = 4.0  # unsourced


@dataclass
class HillDials:
    relief_m: R = (180.0, 240.0)  # fitted: in-Patch relief C3 167, C5 130
    start_km: R = (3.0, 3.5)  # fitted: hills begin about 3.0-3.5 km east in C3 and C5
    margin_tilt: R = (-0.35, 0.35)  # unsourced: C3's margin runs diagonally
    margin_wobble_km: float = 0.2  # unsourced: irregular west margin
    rise_km: float = 0.6  # unsourced: toe of a range rising east
    grain_deg: float = 20.0  # unsourced: NNE grain (C5 pictures)
    stretch: float = 2.5  # unsourced: how elongate the grain is
    below_crest_m: float = 20.0  # unsourced: hills stay below the crest (C3, C5 pictures)
    k: float = 1.5e-5  # fitted: dissected like C5's north-east, relief C3 167, C5 130
    steps: int = 20  # fitted with k
    creep_passes: int = 4  # fitted: roughness C3 18 m, C5 11 m


@dataclass
class Dials:
    west: WestDials = field(default_factory=WestDials)
    cuesta: CuestaDials = field(default_factory=CuestaDials)
    cliffs: CliffDials = field(default_factory=CliffDials)
    scarp: ScarpDials = field(default_factory=ScarpDials)
    valleys: ValleyDials = field(default_factory=ValleyDials)
    floor: FloorDials = field(default_factory=FloorDials)
    creek: CreekDials = field(default_factory=CreekDials)
    hills: HillDials = field(default_factory=HillDials)


def rng_for(seed: int, form: str) -> np.random.Generator:
    return np.random.default_rng([seed, FORM_IDS[form]])


def u(rng: np.random.Generator, r: R) -> float:
    return float(rng.uniform(r[0], r[1]))


def fbm(
    rng: np.random.Generator,
    beta: float,
    corner_m: float,
    grain_deg: float = 0.0,
    stretch: float = 1.0,
) -> Arr:
    """Spectral fractal noise (Musgrave et al. 1989 style), unit sd, flat below the corner.
    stretch > 1 elongates features along grain_deg (degrees east of north)."""
    ky = np.fft.fftfreq(SIZE, CELL_M)[:, None]
    kx = np.fft.rfftfreq(SIZE, CELL_M)[None, :]
    a = np.radians(grain_deg)
    along = -ky * np.cos(a) + kx * np.sin(a)  # rows run south, so north is -y
    across = ky * np.sin(a) + kx * np.cos(a)
    k = np.hypot(along * stretch, across)
    k0 = 1.0 / corner_m
    amp = np.where(k < k0, 1.0, (np.maximum(k, 1e-9) / k0) ** (-beta / 2))
    amp[0, 0] = 0
    ph = rng.standard_normal((SIZE, kx.size)) + 1j * rng.standard_normal((SIZE, kx.size))
    n = np.fft.irfft2(ph * amp, s=(SIZE, SIZE))
    return np.asarray(n / n.std(), dtype=np.float64)


def axis_km() -> Arr:
    return np.asarray((np.arange(SIZE) - PAD) * CELL_M / 1000, dtype=np.float64)


# ---- draws: each takes only the Seed and its own dials ----


def draw_west(seed: int, d: WestDials) -> dict[str, Any]:
    rng = rng_for(seed, "west")
    return {
        "level": u(rng, d.level_m),
        "south_fall": u(rng, d.south_fall_m_per_km),
        "west_fall": u(rng, d.west_fall_m_per_km),
        "noise": fbm(rng, 2.2, 300),
    }


def draw_cuesta(seed: int, d: CuestaDials) -> dict[str, Any]:
    rng = rng_for(seed, "cuesta")
    n = int(rng.integers(d.notches[0], d.notches[1] + 1))
    edges = np.linspace(0.3, 3.7, n + 1)
    lam = u(rng, d.wander_wavelength_km)
    return {
        "x0": u(rng, d.crest_x_km),
        "bearing": np.radians(u(rng, d.bearing_deg)),
        "bends": rng.standard_normal(SIZE),
        "bend_km": lam,
        "wander": u(rng, d.wander_m),
        "height": u(rng, d.height_m),
        "trend": u(rng, d.trend_m_per_km),
        # One notch in each equal stretch of the Patch, so they do not merge.
        "notch_at": np.array(
            [rng.uniform(a + 0.1, b - 0.1) for a, b in zip(edges[:-1], edges[1:], strict=True)]
        ),
        "notch_depth": [u(rng, d.notch_depth_m) for _ in range(n)],
        "notch_sigma": [u(rng, d.notch_sigma_km) for _ in range(n)],
        "blocks": [u(rng, d.block_offset_m) for _ in range(n + 1)],
        "crest_noise": rng.standard_normal(SIZE),
        "dip_gradient": u(rng, d.dip_gradient),
    }


def draw_cliffs(seed: int, d: CliffDials) -> dict[str, Any]:
    rng = rng_for(seed, "cliffs")
    block = u(rng, d.joint_block_m)
    n = int((SIZE * CELL_M / block) ** 2)
    return {
        "share": u(rng, d.rows_share),
        "cap": u(rng, d.cap_m),
        "joint_xy": rng.uniform(0, SIZE, (n, 2)),
        "joint_f": rng.uniform(d.joint_min, 1.0, n),
    }


def draw_scarp(seed: int, d: ScarpDials) -> dict[str, Any]:
    rng = rng_for(seed, "scarp")
    return {
        "s_hi": u(rng, d.s_hi),
        "h_apron": u(rng, d.h_apron_m),
        "face_noise": fbm(rng, 2.4, 300),
    }


def draw_valleys(seed: int, d: ValleyDials) -> dict[str, Any]:
    rng = rng_for(seed, "dip_valleys")
    return {
        "spacing": u(rng, d.spacing_m),
        "p_split": u(rng, d.p_split),
        "trend": np.radians(u(rng, d.trend_deg)),
        "depth": u(rng, d.depth_m),
        "side_slope": u(rng, d.side_slope),
        "tree_seed": int(rng.integers(2**32)),
    }


def draw_floor(seed: int, d: FloorDials) -> dict[str, Any]:
    rng = rng_for(seed, "floor")
    return {
        "level": u(rng, d.level_m),
        "gradient": (1.0 if rng.random() < 0.5 else -1.0) * u(rng, d.gradient),
        "alluvium": u(rng, d.alluvium_m),
        "wobble": rng.standard_normal(SIZE),
    }


def draw_creek(seed: int, d: CreekDials) -> dict[str, Any]:
    rng = rng_for(seed, "creek")
    return {
        "depth": u(rng, d.depth_m),
        "omega": u(rng, d.max_angle_rad),
        "wavelength": u(rng, d.wavelength_km),
        "phase": rng.uniform(0, 2 * np.pi),
        "wobble": rng.standard_normal(4000),
    }


def draw_hills(seed: int, d: HillDials) -> dict[str, Any]:
    rng = rng_for(seed, "hills")
    return {
        "relief": u(rng, d.relief_m),
        "start": u(rng, d.start_km),
        "tilt": u(rng, d.margin_tilt),
        "margin": rng.standard_normal(SIZE),
        "ridges": fbm(rng, 3.4, 900, d.grain_deg, d.stretch),
        "lumps": fbm(rng, 3.0, 500, d.grain_deg, d.stretch),
    }


def draw_all(seed: int, d: Dials) -> dict[str, dict[str, Any]]:
    return {
        "west": draw_west(seed, d.west),
        "cuesta": draw_cuesta(seed, d.cuesta),
        "cliffs": draw_cliffs(seed, d.cliffs),
        "scarp": draw_scarp(seed, d.scarp),
        "dip_valleys": draw_valleys(seed, d.valleys),
        "floor": draw_floor(seed, d.floor),
        "creek": draw_creek(seed, d.creek),
        "hills": draw_hills(seed, d.hills),
    }


# ---- builds: each turns its draws into its form's output, given the forms it connects to ----


def build_cuesta(dr: dict[str, Any], d: CuestaDials) -> dict[str, Any]:
    """Crest line as a feature curve (Genevaux et al. 2013 style): a straight line at the
    crest's bearing plus its wander (km per row). The ridge is built across the straight
    line, then laid along the bent one (along_crest), so the whole cross-section follows the
    crest's bends. Also the crest height per row and the bedding surface: the top of the hard
    layer, dipping west at the dip gradient through the crest (heights, m)."""
    y = axis_km()
    xc = dr["x0"] + (2.0 - y) * np.tan(dr["bearing"])
    # Bends: smoothed random noise (not sines, so no two bends alike), scaled to the wander sd.
    wander = gaussian_filter(dr["bends"], dr["bend_km"] * 1000 / CELL_M / 4)
    wander = wander - wander[PAD:-PAD].mean()
    wander = wander * dr["wander"] / 1000 / max(float(np.std(wander[PAD:-PAD])), 1e-6)
    smooth = dr["height"] + dr["trend"] * (2.0 - y)
    local = 10 * gaussian_filter(dr["crest_noise"], 4)
    for c, dep, sg in zip(dr["notch_at"], dr["notch_depth"], dr["notch_sigma"], strict=True):
        local = local - dep * np.exp(-0.5 * ((y - c) / sg) ** 2)
    edges = np.r_[-1.0, dr["notch_at"], 5.0]
    blocks = np.zeros_like(y)
    for a, b, off in zip(edges[:-1], edges[1:], dr["blocks"], strict=True):
        blocks += off * ((y >= a) & (y < b))
    blocks = gaussian_filter(blocks, d.block_edge_km * 1000 / CELL_M)
    x = xc
    zc = smooth + local + blocks
    g = dr["dip_gradient"]
    dist = (axis_km()[None, :] - x[:, None]) * 1000
    # Notches and high blocks belong to the crest and fade down the dip slope.
    top = smooth[:, None] + g * dist
    top = top + local[:, None] * np.exp(-np.abs(dist) / 250.0)
    top = top + blocks[:, None] * np.exp(-np.abs(dist) / 700.0)
    return {"x": x, "wander": wander, "z": zc, "g": g, "top": np.asarray(top, dtype=np.float64)}


def along_crest(z: Arr, cu: dict[str, Any]) -> Arr:
    """Lay a grid built across the straight crest line along the bent one: each row moves
    east by the crest's wander, fully within 1.5 km of the crest and fading to none by 3 km
    east (the hills off the Patch do not follow the crest's bends)."""
    x = axis_km()
    out = np.empty_like(z)
    for r in range(z.shape[0]):
        fade = np.clip((3.0 - (x - cu["x"][r])) / 1.5, 0, 1)
        out[r] = np.interp(x, x + cu["wander"][r] * fade, z[r])
    return out


def on_crest(cu: dict[str, Any]) -> dict[str, Any]:
    """The cuesta in the bent frame: true crest line and bedding surface."""
    return dict(cu, x=cu["x"] + cu["wander"], top=along_crest(cu["top"], cu))


def build_cliffs(dr: dict[str, Any], d: CliffDials, cu: dict[str, Any]) -> dict[str, Any]:
    """Hard-cap thickness (m) per cell: thick where the crest is high (cliffs stand on the
    high blocks), thinner in some joint blocks so the cliff runs in pieces."""
    patch_z = cu["z"][PAD:-PAD]
    thr = np.percentile(patch_z, 100 * (1 - dr["share"]))
    t = np.clip((cu["z"] - thr) / 15 + 0.5, 0, 1)
    row = dr["cap"] * t * t * (3 - 2 * t)
    # Joint blocks: each cell takes the factor of its nearest joint centre (a Voronoi map).
    seeds = np.zeros((SIZE, SIZE), bool)
    ij = np.clip(dr["joint_xy"].astype(int), 0, SIZE - 1)
    seeds[ij[:, 0], ij[:, 1]] = True
    fac = np.ones((SIZE, SIZE))
    fac[ij[:, 0], ij[:, 1]] = dr["joint_f"]
    _, (ir, ic) = distance_transform_edt(~seeds, return_indices=True)
    cap = row[:, None] * fac[ir, ic]
    # Where the cap is thin the top of the face is only steep, not a cliff (unsourced 0.8).
    tan = np.where(cap > 5.0, np.tan(np.radians(d.face_deg)), 0.8)
    return {"cap": np.asarray(cap, dtype=np.float64), "row": row, "tan": tan}


def build_west(dr: dict[str, Any], cu: dict[str, Any], d: WestDials) -> dict[str, Arr]:
    """Western lowland (stopped after try 2): a plain at the dip slope's foot, lower to the
    south and west, with rough texture."""
    y = axis_km()[:, None]
    x = axis_km()[None, :]
    level = dr["level"] - dr["south_fall"] * (y - 2.0)
    plain = level - dr["west_fall"] * np.clip(cu["x"][:, None] - x, 0, None)
    plain = plain + d.texture_m * dr["noise"]
    return {"level": level[:, 0], "plain": np.asarray(plain, dtype=np.float64)}


def build_floor_level(dr: dict[str, Any], d: FloorDials) -> dict[str, Arr]:
    """The floor's base level along strike and its alluvium thickness (which sets its width)."""
    y = axis_km()
    level = dr["level"] + dr["gradient"] * (y - 2.0) * 1000
    wob = gaussian_filter(dr["wobble"], 40)
    wob = wob / max(float(np.abs(wob).max()), 1e-6)
    alluv = np.clip(dr["alluvium"] * (1 + d.wobble * wob), 0, None)
    return {"level": level, "alluvium": alluv}


def scarp_rule(
    dr: dict[str, Any],
    d: ScarpDials,
    cu: dict[str, Any],
    cl: dict[str, Any],
    fl: dict[str, Arr],
    fd: FloorDials,
) -> dict[str, Any]:
    """The layer rule's arguments (slump.py) for this Seed, as full grids. West of the crest
    the ground is the bedding surface itself (Wartook Sandstone dip slope), so it counts as
    hard near the surface (at least 15 m, unsourced) even where the cliff cap is thin."""
    base = np.broadcast_to(fl["level"][:, None], (SIZE, SIZE))
    west = axis_km()[None, :] < cu["x"][:, None]
    return {
        "cap": np.where(west, np.maximum(cl["cap"], 15.0), cl["cap"]),
        "base": base,
        "tan_face": np.where(west, np.maximum(cl["tan"], 0.8), cl["tan"]),
        "s_floor": fd.s_floor,
        "h_alluv": np.broadcast_to(fl["alluvium"][:, None], (SIZE, SIZE)),
        "s_lo": d.s_lo,
        "s_hi": dr["s_hi"],
        "h_apron": np.full((SIZE, SIZE), dr["h_apron"]),
        "p_apron": d.p_apron,
    }


def build_scarp_base(cu: dict[str, Any], cl: dict[str, Any], rule: dict[str, Any]) -> Arr:
    """Where, per row, the slumped scarp reaches the base level (km east): the creek's line."""
    w = climb_width(
        cu["z"],
        cu["g"],
        cl["row"],
        rule["base"][:, 0],
        np.where(cl["row"] > 5.0, float(np.max(cl["tan"])), 0.8),
        rule["s_floor"],
        rule["h_alluv"][:, 0],
        rule["s_lo"],
        rule["s_hi"],
        rule["h_apron"][:, 0],
        rule["p_apron"],
    )
    return np.asarray(cu["x"] + gaussian_filter(w, 10) / 1000, dtype=np.float64)


def build_creek(
    dr: dict[str, Any], d: CreekDials, base_x: Arr, fl: dict[str, Arr]
) -> dict[str, Any]:
    """River first: a sine-generated meander (direction angle a sine of distance along the
    channel, Langbein and Leopold 1966), its amplitude and wavelength wobbling a little, laid
    east of the scarp's base line so it does not cut back into the scarp. Bed below the floor."""
    s = np.linspace(0, 8.0, dr["wobble"].size)
    ds = s[1] - s[0]
    wob = gaussian_filter(dr["wobble"], 0.5 / ds)
    wob = wob / max(float(np.abs(wob).max()), 1e-6)
    omega = dr["omega"] * (1 + d.angle_wobble * wob)
    phase = np.cumsum(2 * np.pi / (dr["wavelength"] * (1 + 0.3 * wob))) * ds + dr["phase"]
    theta = omega * np.sin(phase)
    yy = np.cumsum(np.cos(theta) * ds) - PAD * CELL_M / 1000
    off = np.cumsum(np.sin(theta) * ds)
    keep = yy < (SIZE - PAD) * CELL_M / 1000 + 0.05
    yy, off = yy[keep], off[keep]
    off = off - np.polyval(np.polyfit(yy, off, 1), yy)
    off = off - off.min()
    xx = np.interp(yy, axis_km(), base_x) + off
    return creek_path(xx, yy, dr["depth"])


def creek_path(xx: Arr, yy: Arr, depth: float) -> dict[str, Any]:
    """The creek as points (km), as grid cells and as its x per row."""
    rows = np.clip(np.round(yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
    cols = np.clip(np.round(xx * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
    mask = np.zeros((SIZE, SIZE), bool)
    mask[rows, cols] = True
    return {"y": yy, "x": xx, "mask": mask, "x_row": np.interp(axis_km(), yy, xx), "depth": depth}


def build_floor(cr: dict[str, Any], fl: dict[str, Arr], d: FloorDials) -> Arr:
    """Alluvial floor laid around the creek: the base level, rising gently with distance from
    the channel (river first: heights from the distance to the river)."""
    dist = distance_transform_edt(~cr["mask"]) * CELL_M
    return np.asarray(fl["level"][:, None] + d.s_floor * dist, dtype=np.float64)


def build_hills(
    dr: dict[str, Any], d: HillDials, cu: dict[str, Any], cr: dict[str, Any], floor: Arr
) -> dict[str, Arr]:
    """Eastern hills: the toe of a range off the Patch. Ridged noise grained NNE rising east
    from an irregular, partly diagonal margin, kept below the crest, then cut by stream power
    on the hills alone (water leaves them onto the floor)."""
    y = axis_km()
    x = axis_km()[None, :]
    m = gaussian_filter(dr["margin"], 15)
    m = m / max(float(np.abs(m).max()), 1e-6)
    # The range sits where it sits (its own position); where the creek runs further east,
    # the hills rise straight from the creek and the floor pinches out (C5).
    edge = dr["start"] + dr["tilt"] * (y - 2.0) + d.margin_wobble_km * m
    edge = np.maximum(edge, cr["x_row"] + 0.05)[:, None]
    ramp = np.clip((x - edge) / d.rise_km, 0, 1)
    # Ridged multifractal (Musgrave): sharp crests where the noise crosses zero.
    ridged = (1 - np.clip(np.abs(dr["ridges"]) / 2.0, 0, 1)) ** 2
    shape = np.clip(0.2 + 0.9 * ridged + 0.15 * dr["lumps"], 0.15, 1.2)
    top = float(np.median(cu["z"][PAD:-PAD])) - d.below_crest_m
    h = np.minimum(floor + dr["relief"] * ramp * shape, top)
    on = x > edge
    z = np.where(on, h, floor)
    k = np.where(on, d.k, 0.0).ravel()
    for _ in range(d.steps):
        _, rec, dist, order, area = flow(z, CELL_M)
        z = incise(z, rec, dist, order, area, k, 0.5, 2000.0)
        # Hillslope creep between the channels (linear diffusion, Culling 1960).
        for _ in range(d.creep_passes):
            lap = (
                np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
            )
            z = np.where(on, z + 0.2 * lap, z)
        z = np.maximum(z, floor)
    return {"z": np.asarray(z, dtype=np.float64), "edge": edge[:, 0]}


def build_scarp(
    dr: dict[str, Any],
    d: ScarpDials,
    cu: dict[str, Any],
    rule: dict[str, Any],
    we: dict[str, Arr],
    cr: dict[str, Any],
    east: Arr,
) -> Arr:
    """The ridge from crest to base level: the bedding surface, slumped to the angle each
    layer holds, anchored on the creek, the floor and hills east, and the lowland west.
    Then running water cuts gullies in the soft face, and the face slumps again."""
    x = axis_km()[None, :]
    west_of_creek = x < cr["x_row"][:, None]
    start = np.where(west_of_creek, np.maximum(cu["top"], we["plain"]), east)
    start = np.where(cr["mask"], east, start)
    # East of the creek is the hills' ground, not the scarp's: nothing there slumps.
    rule = dict(
        rule,
        cap=np.where(west_of_creek, rule["cap"], 1e9),
        tan_face=np.where(west_of_creek, rule["tan_face"], 100.0),
    )
    z = repose(start, cu["top"], cell=CELL_M, **rule)
    face = (x > cu["x"][:, None] + 0.02) & west_of_creek
    face = face & (z > rule["base"] + rule["h_alluv"]) & (cu["top"] - z > rule["cap"])
    # Each place keeps the resting slope of the layer it sits in on this first surface.
    fixed = slope_map(z, cu["top"], **rule)
    z = np.maximum(z + d.face_noise_m * dr["face_noise"] * face, rule["base"])
    k = np.where(face, d.gully_k, 0.0).ravel()
    for _ in range(d.gully_steps):
        _, rec, dist, order, area = flow(z, CELL_M)
        z = incise(z, rec, dist, order, area, k, d.gully_m, d.gully_dt)
    again = dict(rule, cap=np.full((SIZE, SIZE), 1e9), tan_face=fixed)
    return repose(np.minimum(z, start), cu["top"], cell=CELL_M, **again)


def build_valleys(
    dr: dict[str, Any], d: ValleyDials, cu: dict[str, Any], we: dict[str, Arr], ridge: Arr
) -> Arr:
    """Dip-slope valleys: a stream tree grown from outlets along the dip slope's foot up to
    just short of the crest, carved into the dip slope (network.py), then softened."""
    y_m = axis_km() * 1000
    x_m = axis_km() * 1000
    xc_m = cu["x"] * 1000
    foot = xc_m - np.clip(cu["z"] - we["level"], 0, None) / cu["g"]
    rng = np.random.default_rng(dr["tree_seed"])
    n = int((y_m[-1] - y_m[0]) / dr["spacing"])
    ys = y_m[0] + (np.arange(n) + 0.5 + rng.uniform(-0.25, 0.25, n)) * dr["spacing"]
    outlets = [(float(np.interp(v, y_m, foot)), float(v)) for v in ys]

    def upper(yv: float) -> float:
        return float(np.interp(yv, y_m, xc_m)) - d.crest_gap_m

    tree = grow(
        rng,
        outlets,
        upper,
        dr["trend"],
        d.step_m,
        np.radians(d.wander_deg),
        dr["p_split"],
        (np.radians(d.split_deg[0]), np.radians(d.split_deg[1])),
        0.45 * dr["spacing"],
    )

    def surface_at(px: Arr, py: Arr) -> Arr:
        zc = np.interp(py, y_m, cu["z"])
        xc = np.interp(py, y_m, xc_m)
        return np.asarray(zc + cu["g"] * (px - xc), dtype=np.float64)

    chan = channels(
        ridge.shape,
        tree,
        surface_at,
        lambda yv: np.interp(yv, y_m, we["level"]) + 2.0,
        dr["depth"],
        d.depth_tip_m,
        float(np.percentile(tree.up[tree.parent < 0], 75)) if tree.up.size else 1.0,
        CELL_M,
        (x_m[0], y_m[0]),
    )
    # The dip side is west of the ridge's own top in each row (the scarp may have worn the
    # crest back west of the drawn line); the cliff face east of it is never cut here.
    cols = np.arange(SIZE)[None, :]
    near = np.abs(x_m[None, :] - xc_m[:, None]) < 400
    top_col = np.argmax(np.where(near, ridge, -np.inf), axis=1)
    west_side = cols < top_col[:, None] - 1
    side = np.where(west_side, dr["side_slope"], 100.0)
    one = np.ones_like(ridge)
    cut = repose(
        np.minimum(ridge, chan),
        ridge,
        cap=one * 1e9,
        base=ridge,
        tan_face=side,
        s_floor=0.0,
        h_alluv=one,
        s_lo=0.0,
        s_hi=0.0,
        h_apron=one,
        p_apron=1.0,
        cell=CELL_M,
    )
    west = west_side
    z = np.where(west, cut, ridge)
    for _ in range(d.smooth_passes):
        lap = np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
        z = np.where(west & (z < ridge - 0.5), z + 0.2 * lap, z)
    return np.asarray(np.minimum(z, ridge), dtype=np.float64)


def carve_creek(z: Arr, cr: dict[str, Any], fl: dict[str, Arr], d: CreekDials) -> Arr:
    """Cut the channel: a flat bed below the floor and banks under 45 degrees."""
    dist = distance_transform_edt(~cr["mask"]) * CELL_M
    bed = fl["level"][:, None] - cr["depth"]
    chan = bed + d.bank_slope * np.clip(dist - d.bed_half_m, 0, None)
    return np.asarray(np.minimum(z, chan), dtype=np.float64)


def generate(seed: int, d: Dials | None = None) -> dict[str, Any]:
    """Build a Patch (with its margin). Returns each form's own output and "final" heights."""
    d = d or Dials()
    dr = draw_all(seed, d)
    cu = build_cuesta(dr["cuesta"], d.cuesta)
    cl = build_cliffs(dr["cliffs"], d.cliffs, cu)
    we = build_west(dr["west"], cu, d.west)
    fl = build_floor_level(dr["floor"], d.floor)
    rule = scarp_rule(dr["scarp"], d.scarp, cu, cl, fl, d.floor)
    base_x = build_scarp_base(cu, cl, rule)
    cr = build_creek(dr["creek"], d.creek, base_x, fl)
    floor = build_floor(cr, fl, d.floor)
    hi = build_hills(dr["hills"], d.hills, cu, cr, floor)
    ridge = along_crest(build_scarp(dr["scarp"], d.scarp, cu, rule, we, cr, hi["z"]), cu)
    bent = on_crest(cu)
    z = build_valleys(dr["dip_valleys"], d.valleys, bent, we, ridge)
    cr = creek_path(cr["x"] + np.interp(cr["y"], axis_km(), cu["wander"]), cr["y"], cr["depth"])
    z = carve_creek(z, cr, fl, d.creek)
    return {
        "forms": {
            "cuesta": bent["top"],
            "cliffs": cl["cap"],
            "west": we["plain"],
            "floor": along_crest(floor, cu),
            "creek": np.r_[cr["x"], cr["y"]],
            "hills": along_crest(hi["z"], cu),
            "scarp": ridge,
            "dip_valleys": z - ridge,
        },
        "final": z,
    }


def patch(z: Arr) -> Arr:
    return np.asarray(z[PAD:-PAD, PAD:-PAD], dtype=np.float64)


def main(seeds: list[int]) -> None:
    import matplotlib  # type: ignore[import-not-found]

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]
    from common import hillshade

    d = OUT / "gen"
    d.mkdir(parents=True, exist_ok=True)
    for s in seeds:
        g = generate(s)
        names = ["scarp", "hills", "final"]
        fig, axs = plt.subplots(1, len(names), figsize=(4 * len(names), 4.4))
        for ax, nme in zip(axs, names, strict=True):
            z = g["final"] if nme == "final" else g["forms"][nme]
            ax.imshow(hillshade(patch(z)), cmap="gray", extent=(0, 4, 0, 4), vmin=0, vmax=1)
            ax.set_title(nme, fontsize=9)
        fig.suptitle(f"Seed {s}: try 3 stages")
        fig.savefig(d / f"seed_{s}_stages.png", dpi=80, bbox_inches="tight")
        plt.close(fig)
        print(s, "done")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [42])
