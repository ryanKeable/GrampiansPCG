"""M03N generator: a Patch (4x4 km, 10 m cells) built form by form from a Seed and dials.

Each form has its own dials (one dataclass), its own random stream (the Seed plus the form's
number) and two functions: draw_<form> takes only the Seed and that form's dials and returns
every random value the form uses; build_<form> turns the draws into heights, given the forms
it connects to. So a change to one form's dials or method never moves another form's draws
(checked by test_forms.py).

Order and connections follow the reference relief, west to east: western lowland, dip slope
with its valleys, crest, cliffs and scarp, footslope, strike-valley floor with its creek,
eastern hills. The forms that reach in from neighbouring cells (lowland, eastern hills, the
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
from scipy.ndimage import gaussian_filter  # type: ignore[import-untyped]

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
R = tuple[float, float]


@dataclass
class WestDials:
    level_m: R = (180.0, 250.0)  # fitted: lowland share C3 0.017, C5 0.028 (heights 279-323)
    south_fall_m_per_km: R = (0.0, 25.0)  # fitted: C3/C5 lowland lies in the south half
    west_fall_m_per_km: R = (20.0, 40.0)  # unsourced
    texture_m: float = 15.0  # fitted: lowland share C3 0.017, C5 0.028 (rough foot ground)
    k_scale: float = 0.8  # unsourced: dip valleys run on into the lowland


@dataclass
class CuestaDials:
    crest_x_km: R = (1.1, 2.5)  # C3 1.16, C5 2.43
    bearing_deg: R = (-4.0, 13.0)  # C3 -3.7, C5 12.7
    wander_m: R = (85.0, 135.0)  # sd: C3 85, C5 134
    height_m: R = (680.0, 890.0)  # median: C3 622, C5 866; fitted +30 for notches and wear
    trend_m_per_km: R = (-60.0, 60.0)  # fitted: crest range C3 461-913, C5 765-989
    notches: tuple[int, int] = (3, 4)  # C3 3, C5 4
    notch_depth_m: R = (70.0, 130.0)  # fitted: to show as >= 25 m notches
    notch_sigma_km: R = (0.08, 0.15)  # unsourced
    block_offset_m: R = (-40.0, 110.0)  # fitted: high blocks, C3 north, C5 spread
    block_edge_km: float = 0.3  # unsourced
    dip_gradient: R = (0.28, 0.32)  # C3 0.31, C5 0.29
    caprock_m: float = 120.0  # unsourced: Serra Sandstone band east of the crest line


@dataclass
class CliffDials:
    rows_share: R = (0.41, 0.76)  # C3 0.41, C5 0.76
    height_m: R = (25.0, 55.0)  # fitted: over-45 deg share C3 1.1 %, C5 1.9 %
    crag_m: float = 14.0  # fitted by eye to C3/C5 crag texture
    face_deg: float = 70.0  # unsourced
    k_rock: float = 3e-6  # unsourced: hard quartz sandstone
    rock_creep: float = 0.02  # fitted: a free face must stay steep (over-45 deg share)


@dataclass
class ScarpDials:
    meets_floor_m: R = (1000.0, 1250.0)  # fitted: 90 % width C3 740, C5 790 (about 0.65 x)
    waning_power: float = 2.2  # unsourced: shape of Wood's waning slope
    k: float = 3e-5  # unsourced


@dataclass
class ValleyDials:
    k: float = 0.55e-4  # fitted: spacing C3 556, C5 375; depth C3 22, C5 39
    spread: float = 0.3  # fitted: log-sd of rock strength (jointing, VRO)
    m: float = 0.5  # unsourced: usual stream-power area exponent
    steps: int = 40  # fitted with k
    dt: float = 2000.0  # model time per step
    creep_passes: int = 16  # fitted: spacing (Perron et al. 2009)
    intact_creep: float = 0.1  # unsourced: spurs (intact dip surface) barely creep
    seed_relief_m: float = 14.0  # fitted: broad spurs and long valleys
    seed_wavelength_m: float = 700.0  # fitted: as above


@dataclass
class FloorDials:
    level_m: R = (340.0, 420.0)  # C3 350, C5 419
    gradient: R = (0.004, 0.012)  # unsourced: along strike; sign drawn per Seed
    wobble: float = 0.3  # unsourced: width varies along strike
    cross: float = 0.015  # unsourced: floor rises away from the creek


@dataclass
class CreekDials:
    depth_m: R = (1.0, 6.0)  # C3 1.1, C5 6.0
    angle_rad: R = (0.9, 1.3)  # fitted: sinuosity C3 1.61, C5 1.31
    wavelength_km: R = (0.5, 0.9)  # unsourced
    place: R = (0.25, 0.65)  # where across the floor: C3 gap 460 m of 860 m


@dataclass
class HillDials:
    relief_m: R = (200.0, 260.0)  # fitted: in-Patch relief C3 167, C5 130
    gap_km: R = (0.8, 2.0)  # hills start east of the crest: C3 and C5, hills_start_from_crest_m
    margin_wobble_km: float = 0.25  # unsourced: irregular west margin
    below_crest_m: float = 20.0  # unsourced: hills stay below the crest (C3, C5 pictures)
    k: float = 4e-5  # fitted: dissected like C5's north-east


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


def fbm(rng: np.random.Generator, beta: float, corner_m: float) -> Arr:
    """Spectral fractal noise (Musgrave et al. 1989 style), unit sd, flat below the corner."""
    ky = np.fft.fftfreq(SIZE, CELL_M)[:, None]
    kx = np.fft.rfftfreq(SIZE, CELL_M)[None, :]
    k = np.hypot(kx, ky)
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
    return {
        "x0": u(rng, d.crest_x_km),
        "bearing": np.radians(u(rng, d.bearing_deg)),
        "sines": [
            (rng.uniform(1.5, 6.0), rng.uniform(0.5, 1.0), rng.uniform(0, 2 * np.pi))
            for _ in range(3)
        ],
        "wander": u(rng, d.wander_m),
        "height": u(rng, d.height_m),
        "trend": u(rng, d.trend_m_per_km),
        "notch_at": np.sort(rng.uniform(0.3, 3.7, n)),
        "notch_depth": [u(rng, d.notch_depth_m) for _ in range(n)],
        "notch_sigma": [u(rng, d.notch_sigma_km) for _ in range(n)],
        "blocks": [u(rng, d.block_offset_m) for _ in range(n + 1)],
        "crest_noise": rng.standard_normal(SIZE),
        "dip_gradient": u(rng, d.dip_gradient),
    }


def draw_cliffs(seed: int, d: CliffDials) -> dict[str, Any]:
    rng = rng_for(seed, "cliffs")
    return {
        "share": u(rng, d.rows_share),
        "height": u(rng, d.height_m),
        "crag": 1 - np.abs(fbm(rng, 2.6, 400)),
    }


def draw_scarp(seed: int, d: ScarpDials) -> dict[str, Any]:
    rng = rng_for(seed, "scarp")
    return {"meets_floor": u(rng, d.meets_floor_m)}


def draw_valleys(seed: int, d: ValleyDials) -> dict[str, Any]:
    rng = rng_for(seed, "dip_valleys")
    return {
        "seed_relief": fbm(rng, 2.2, d.seed_wavelength_m),
        "strength": fbm(rng, 3.0, 800),
    }


def draw_floor(seed: int, d: FloorDials) -> dict[str, Any]:
    rng = rng_for(seed, "floor")
    return {
        "level": u(rng, d.level_m),
        "gradient": (1.0 if rng.random() < 0.5 else -1.0) * u(rng, d.gradient),
        "wobble": rng.standard_normal(SIZE),
    }


def draw_creek(seed: int, d: CreekDials) -> dict[str, Any]:
    rng = rng_for(seed, "creek")
    return {
        "depth": u(rng, d.depth_m),
        "angle": u(rng, d.angle_rad),
        "wavelength": u(rng, d.wavelength_km),
        "place": u(rng, d.place),
        "walk": rng.standard_normal(6000),
    }


def draw_hills(seed: int, d: HillDials) -> dict[str, Any]:
    rng = rng_for(seed, "hills")
    return {
        "relief": u(rng, d.relief_m),
        "gap": u(rng, d.gap_km),
        "margin": rng.standard_normal(SIZE),
        "lumps": fbm(rng, 2.4, 700),
        "grain": fbm(rng, 2.0, 300),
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


# ---- builds: each turns its draws into heights, given the forms it connects to ----


def build_cuesta(dr: dict[str, Any], d: CuestaDials) -> dict[str, Any]:
    """Crest line (feature curve) and crest height along strike."""
    y = axis_km()
    xc = dr["x0"] + (2.0 - y) * np.tan(dr["bearing"])
    wander = sum(a * np.sin(2 * np.pi * y / lam + ph) for lam, a, ph in dr["sines"])
    wander = wander * dr["wander"] / 1000 / max(float(np.std(wander)), 1e-6)
    smooth = dr["height"] + dr["trend"] * (2.0 - y)
    local = 10 * gaussian_filter(dr["crest_noise"], 4)
    for c, dep, sg in zip(dr["notch_at"], dr["notch_depth"], dr["notch_sigma"], strict=True):
        local = local - dep * np.exp(-0.5 * ((y - c) / sg) ** 2)
    edges = np.r_[-1.0, dr["notch_at"], 5.0]
    blocks = np.zeros_like(y)
    for a, b, off in zip(edges[:-1], edges[1:], dr["blocks"], strict=True):
        blocks += off * ((y >= a) & (y < b))
    blocks = gaussian_filter(blocks, d.block_edge_km * 1000 / CELL_M)
    return {
        "x": xc + wander,
        "smooth": smooth,
        "local": local,
        "blocks": blocks,
        "z": smooth + local + blocks,
        "g": dr["dip_gradient"],
    }


def build_west(dr: dict[str, Any], cu: dict[str, Any], d: WestDials) -> dict[str, Arr]:
    """Western lowland: a plain at the dip slope's foot, lower to the south and west."""
    y = axis_km()[:, None]
    x = axis_km()[None, :]
    level = dr["level"] - dr["south_fall"] * (y - 2.0)
    plain = level - dr["west_fall"] * np.clip(cu["x"][:, None] - x, 0, None)
    plain = plain + d.texture_m * dr["noise"]
    return {"level": level[:, 0], "plain": np.asarray(plain, dtype=np.float64)}


def build_floor(
    dr: dict[str, Any], cu: dict[str, Any], sc: dict[str, Any], hills_gap: float
) -> dict[str, Arr]:
    """Strike-valley floor: a gentle surface from the scarp foot to the eastern hills, so its
    width is what the scarp leaves before the hills (none in C5, about 860 m in C3)."""
    y = axis_km()
    level = dr["level"] + dr["gradient"] * (y - 2.0) * 1000
    start = cu["x"] + sc["meets_floor"] / 1000
    wob = gaussian_filter(dr["wobble"], 30)
    wob = wob / max(float(np.abs(wob).max()), 1e-6)
    # Connection seen in C3 and C5: the hills begin inside the Patch, by 3.5 km.
    hills_at = np.minimum(cu["x"] + hills_gap, 3.5)
    width = np.clip((hills_at - start) * (1 + 0.3 * wob), 0, 1.13)
    return {"level": level, "start": start, "width": width}


def build_creek(dr: dict[str, Any], fl: dict[str, Arr]) -> dict[str, Any]:
    """Creek path on the floor: a random walk in direction whose commonest form is the
    sine-generated curve (Langbein and Leopold 1966)."""
    s = np.linspace(0, 12.0, dr["walk"].size)
    ds = s[1] - s[0]
    walk = gaussian_filter(dr["walk"], dr["wavelength"] / 4 / ds)
    theta = np.clip(dr["angle"] * walk / max(float(np.std(walk)), 1e-9) / 1.5, -1.3, 1.3)
    yy = np.cumsum(np.cos(theta) * ds) - PAD * CELL_M / 1000
    xx = np.cumsum(np.sin(theta) * ds)
    keep = yy < (SIZE - PAD) * CELL_M / 1000 + 0.05
    yy, xx = yy[keep], xx[keep]
    xx = xx - np.polyval(np.polyfit(yy, xx, 1), yy)
    rows = np.clip((yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
    lo = fl["start"][rows] + 0.02
    hi = np.maximum(fl["start"][rows] + fl["width"][rows] - 0.02, lo)
    xx = np.clip(lo + dr["place"] * (hi - lo) + xx, lo, hi)
    return {"y": yy, "x": xx, "x_row": np.interp(axis_km(), yy, xx), "depth": dr["depth"]}


def build_ridge(
    cu: dict[str, Any],
    sc: dict[str, Any],
    d_sc: ScarpDials,
    cliff_h: Arr,
    face_deg: float,
    east_level: Arr,
    west_level: Arr,
) -> Arr:
    """Cross-section on every row: straight dip slope west (soft minimum into the lowland);
    east (Wood 1942) a free face of the cliff height, then a waning slope that meets the
    floor at the scarp's meets-floor distance."""
    x = axis_km()[None, :] * 1000
    xc = cu["x"][:, None] * 1000
    hc = cu["smooth"][:, None]
    d = x - xc
    g = cu["g"]
    west_drop = np.maximum(hc - west_level[:, None], 50.0)
    soft = 60.0
    drop_w = west_drop - soft * np.logaddexp(0, (west_drop - g * np.clip(-d, 0, None)) / soft)
    de = np.maximum(hc - east_level[:, None], 50.0)
    hf = np.minimum(cliff_h[:, None], 0.6 * de)
    wf = np.maximum(hf / np.tan(np.radians(face_deg)), 1.0)
    dpos = np.clip(d, 0, None)
    t = np.clip((dpos - wf) / (sc["meets_floor"] - wf), 0, 1)
    east = hf * np.clip(dpos / wf, 0, 1) + (de - hf) * (1 - (1 - t) ** d_sc.waning_power)
    z = np.where(d < 0, hc - np.clip(drop_w, 0, None), hc - east)
    z = z + cu["local"][:, None] * np.exp(-np.abs(d) / 250.0)
    z = z + cu["blocks"][:, None] * np.exp(-np.abs(d) / 700.0)
    return np.asarray(gaussian_filter(z, 1.5), dtype=np.float64)


def build_cliff_heights(dr: dict[str, Any], cu: dict[str, Any]) -> Arr:
    """Free-face height per row (Wood 1942): cliffs stand where the crest is high."""
    patch_z = cu["z"][PAD:-PAD]
    thr = np.percentile(patch_z, 100 * (1 - dr["share"]))
    t = np.clip((cu["z"] - thr + 20) / 40, 0, 1)
    return np.asarray(dr["height"] * t * t * (3 - 2 * t), dtype=np.float64)


def build_hills(
    dr: dict[str, Any], d: HillDials, fl: dict[str, Arr], cu: dict[str, Any], east_base: Arr
) -> tuple[Arr, Arr]:
    """Eastern hills: fractal lumps rising east from the floor's east edge, with an
    irregular margin, kept below the crest. Returns heights and the margin column per row."""
    x = axis_km()[None, :]
    m = gaussian_filter(dr["margin"], 12)
    m = m / max(float(np.abs(m).max()), 1e-6)
    edge = (fl["start"] + fl["width"] + d.margin_wobble_km * m)[:, None]
    ramp = 1 - np.exp(-np.clip(x - edge, 0, None) / 0.2)
    lumps = 0.75 + 0.3 * dr["lumps"] + 0.15 * dr["grain"]
    top = float(np.median(cu["z"][PAD:-PAD])) - d.below_crest_m
    h = fl["level"][:, None] + dr["relief"] * ramp * np.clip(lumps, 0.1, None)
    h = np.minimum(h, top) + (east_base - fl["level"][:, None])
    return np.asarray(np.where(x > edge, h, -1e9), dtype=np.float64), edge[:, 0]


def stream_power(z: Arr, kmap: Arr, creep: Arr, intact: float, d: ValleyDials) -> Arr:
    """Implicit stream-power incision (Braun and Willett 2013) with linear creep scaled per
    cell by `creep`; ground still within 3 m of its first surface (intact rock between
    valleys) creeps at `intact` of that."""
    k = kmap.ravel()
    surface = z.copy()
    for _ in range(d.steps):
        _, rec, dist, order, area = flow(z, CELL_M)
        z = incise(z, rec, dist, order, area, k, d.m, d.dt)
        on = creep * np.where(z > surface - 3.0, intact, 1.0)
        for _ in range(d.creep_passes):
            lap = (
                np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
            )
            z = z + 0.2 * lap * on
    return np.asarray(z, dtype=np.float64)


def generate(seed: int, d: Dials | None = None) -> dict[str, Arr]:
    """Build a Patch (with its margin). Returns the heights after each form is added."""
    d = d or Dials()
    dr = draw_all(seed, d)
    st: dict[str, Arr] = {}
    x = axis_km()[None, :]
    cu = build_cuesta(dr["cuesta"], d.cuesta)
    sc = dr["scarp"]
    we = build_west(dr["west"], cu, d.west)
    fl = build_floor(dr["floor"], cu, sc, dr["hills"]["gap"])
    cr = build_creek(dr["creek"], fl)
    east_base = fl["level"][:, None] + d.floor.cross * np.abs(x - cr["x_row"][:, None]) * 1000
    xc = cu["x"][:, None]
    west_side = x < xc

    def settle(z: Arr) -> Arr:
        return np.where(west_side, np.maximum(z, we["plain"]), np.maximum(z, east_base))

    flat = np.zeros(SIZE)
    face = d.cliffs.face_deg
    st["cuesta"] = settle(build_ridge(cu, sc, d.scarp, flat, face, fl["level"], we["level"]))
    cliff_h = build_cliff_heights(dr["cliffs"], cu)
    z = build_ridge(cu, sc, d.scarp, cliff_h, face, fl["level"], we["level"])
    near = np.exp(-np.abs((x - xc) * 1000 - 40) / 150.0) * ((x - xc) * 1000 > -40)
    cl = cliff_h[:, None] / max(float(cliff_h.max()), 1.0)
    z = settle(z + d.cliffs.crag_m * dr["cliffs"]["crag"] * near * cl)
    st["cliffs"] = z
    hills, _ = build_hills(dr["hills"], d.hills, fl, cu, east_base)
    z = np.maximum(z, hills)
    st["hills"] = z
    # Stream power over every form, with strength set per form.
    on_hills = (hills > -1e8) & (hills >= z - 1)
    floor_mask = ~west_side & (z <= east_base + 0.5)
    low_mask = west_side & (z <= we["plain"] + 0.5)
    # The caprock is the crest and the top of the east face; on the west it is the dip
    # surface itself, which wears with the rest of the dip slope (no step behind the crest).
    caprock = ((x - xc) * 1000 > -30) & ((x - xc) * 1000 < d.cuesta.caprock_m)
    rock = ((near * cl > 0.35) & ((x - xc) * 1000 < 150)) | caprock
    kmap = np.where(west_side, d.valleys.k, d.scarp.k)
    kmap = np.where(on_hills, d.hills.k, kmap)
    kmap = np.where(rock, d.cliffs.k_rock, kmap)
    kmap = np.where(low_mask, d.valleys.k * d.west.k_scale, kmap)
    kmap = kmap * np.exp(d.valleys.spread * dr["dip_valleys"]["strength"])
    kmap = np.where(floor_mask, 0.0, kmap)
    # Seed relief for the valleys, faded out toward the floor so the floor stays clean.
    taper = np.where(west_side, 1.0, np.clip((z - east_base) / 30.0, 0, 1))
    z = z + d.valleys.seed_relief_m * dr["dip_valleys"]["seed_relief"] * taper * (kmap > 0)
    z = np.where(west_side, z, np.maximum(z, east_base))
    creep = np.where(rock, d.cliffs.rock_creep, 1.0) * (kmap > 0)
    z = stream_power(z, kmap, creep, d.valleys.intact_creep, d.valleys)
    st["dip_valleys"] = z
    rows = np.clip((cr["y"] * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
    cols = np.clip((cr["x"] * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
    cmask = np.zeros((SIZE, SIZE))
    cmask[rows, cols] = 1
    chan = gaussian_filter(cmask, 1.2)
    chan = chan / max(float(chan.max()), 1e-9)
    bed = fl["level"][:, None] - cr["depth"]
    z = np.where(chan > 0.05, np.minimum(z, bed + (1 - chan) * cr["depth"]), z)
    st["creek"] = z
    return st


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
        st = generate(s)
        names = ["cuesta", "cliffs", "hills", "dip_valleys", "creek"]
        fig, axs = plt.subplots(1, len(names), figsize=(4 * len(names), 4.4))
        for ax, nme in zip(axs, names, strict=True):
            ax.imshow(hillshade(patch(st[nme])), cmap="gray", extent=(0, 4, 0, 4), vmin=0, vmax=1)
            ax.set_title(f"after {nme}", fontsize=9)
        fig.suptitle(f"Seed {s}: the Patch after each form is added")
        fig.savefig(d / f"seed_{s}_stages.png", dpi=80, bbox_inches="tight")
        plt.close(fig)
        print(s, "done")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [42])
