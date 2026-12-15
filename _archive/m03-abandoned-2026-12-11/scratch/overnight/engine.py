"""Overnight composition: a layered rock base eroded by stream power and slumping.

The research's "Recommended pipeline" (`Resources/Docs/Research/
m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`), steps 1, 2, 3 and 5:
1. Layered base: a hard sandstone cap (Mt Difficult Subgroup) over soft mudstone (Silverband
   Formation), tilted west, with weak zones (joints) and one hard lens. Rock is looked up from
   the 3D position, as Landlab's LithoLayers does with a layer function (Barnhart et al. 2018).
2. Detail before erosion: a power-law random field (fBm, Fournier et al. 1982).
3. Valley cutting: detachment-limited stream power E = K A^m S^n, m 0.5, n 1 (Howard 1994),
   solved implicitly (Braun and Willett 2013, the FastScape method; Landlab's FastscapeEroder),
   D8 receivers on a Priority-Flood-filled surface (Barnes et al. 2014), K from the rock.
5. Slumping: threshold slope by rock (thermal erosion, Musgrave et al. 1989; hardness-set
   angle, Jako 2011): any slope past its rock's threshold moves material down; what moves
   becomes debris, which erodes and slumps as soft rock.
Steps 4 (gully pass) and 6 (gully texture) are not run (logged on the card).

Every value is from `.scratch/overnight/values.md` (row numbers in the comments). The Seed draws
only causes; no landform is drawn. Grid: row 0 north, x east, metres; the Patch is x 0-4000,
y 0-4000 (y north from the Patch's south edge), padded so its edges are not the model's edges.
"""

from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import numba as nb
import numpy as np

STREAMS = {"rock": 1, "joints": 2, "noise": 3, "lens": 4, "bend": 5, "route": 6, "east": 7}
RATIO_MAX = 100.0  # row 7: the note's "medium [confidence] on a ratio of tens"


def stream(seed: int, name: str) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([seed, STREAMS[name]]))


@dataclass
class Causes:
    bearing_deg: float  # row 2
    x0: float  # strike line's x at the Patch middle (y 2000), m
    zmid: float  # row 3
    plunge: float  # row 4, m per km northward
    dip_deg: float  # row 5
    past: float  # row 5: the cap top reaches the plain this far past the west edge, m
    cap: float  # row 6
    ratio: float  # row 7
    ang_hard: float  # row 10
    ang_soft: float  # row 11
    east_rise_deg: float  # row 12
    zplain: float  # row 16: the plain west of the dip slope, m
    zsouth: float  # row 16: the creek's height at the Patch's south edge
    e0: float  # row 15: soft ground stood this high above the valley before erosion (fit: C3)


def draw_causes(seed: int) -> Causes:
    r = stream(seed, "rock")
    return Causes(
        bearing_deg=float(r.uniform(-13.0, 13.0)),
        x0=float(r.uniform(1300.0, 2100.0)),  # crest x, inside C3's 1197 and C5's 2285 (04 crest tracker)
        zmid=float(r.uniform(531.0, 869.0)),
        plunge=float(r.uniform(12.0, 99.0)),
        dip_deg=float(r.uniform(9.0, 16.0)),
        past=float(r.uniform(0.0, 300.0)),  # m: the cap reaches valley level this far past the west edge, `unverified` (row 5's "at or past the west edge"; replaces row 5's ~20 m rule)
        cap=float(np.clip(r.normal(143.0, 60.0), 62.0, 286.0)),
        ratio=float(np.exp(r.uniform(np.log(10.0), np.log(RATIO_MAX)))),
        ang_hard=float(r.uniform(34.0, 47.0)),
        ang_soft=float(r.uniform(9.0, 15.2)),
        east_rise_deg=float(r.uniform(2.0, 7.2)),
        zplain=float(r.uniform(305.0, 395.0)),
        zsouth=318.0,  # row 16: 02's low line ends at 318 m in the south
        e0=E0,
    )


@dataclass
class Grid:
    dx: float
    x: np.ndarray  # 2D, m
    y: np.ndarray  # 2D, m north of the Patch's south edge


def make_grid(dx: float, pad_w: float = 400.0, pad_e: float = 800.0, pad_ns: float = 1000.0) -> Grid:
    xs = np.arange(-pad_w + dx / 2, 4000 + pad_e, dx)
    ys = np.arange(4000 + pad_ns - dx / 2, -pad_ns, -dx)  # row 0 north
    X, Y = np.meshgrid(xs, ys)
    return Grid(dx, X, Y)


def fbm(shape: tuple[int, int], dx: float, beta: float, rng: np.random.Generator) -> np.ndarray:
    """Power-law noise by spectral synthesis (Fournier et al. 1982); beta 4.6 = C3's radial
    spectral slope (04 sig_numbers a)."""
    ny, nx = shape
    kx = np.fft.fftfreq(nx, dx)
    ky = np.fft.fftfreq(ny, dx)
    k = np.hypot(*np.meshgrid(kx, ky))
    k[0, 0] = 1.0
    amp = k ** (-beta / 2)
    amp[0, 0] = 0.0
    amp[k > 1 / (2 * dx)] = 0.0
    ph = np.exp(2j * np.pi * rng.random(shape))
    n = np.real(np.fft.ifft2(amp * ph))
    return n


def gblur(a: np.ndarray, sigma_px: float) -> np.ndarray:
    from scipy.ndimage import gaussian_filter

    return gaussian_filter(a, sigma_px)


@dataclass
class Rock:
    ztop: np.ndarray  # top of the hard cap, m
    cap: float
    weak: np.ndarray  # K multiplier from joints, 1..ratio
    lens: np.ndarray  # bool, hard lens footprint
    k_soft: float
    k_hard: float
    s_hard: float  # tan of threshold
    s_soft: float


def build(seed: int, g: Grid) -> tuple[np.ndarray, Rock, np.ndarray, Causes, dict]:
    c = draw_causes(seed)
    b = np.radians(c.bearing_deg)
    # u: m east of the strike line; v: m along strike (north-ish) from the Patch middle
    u = (g.x - c.x0) * np.cos(b) - (g.y - 2000.0) * np.sin(b)
    v = (g.x - c.x0) * np.sin(b) + (g.y - 2000.0) * np.cos(b)
    # the strike varies block by block ([H], geology note): the outcrop line bends. A smooth
    # random offset along strike, std BEND m (fit: the strip's crest bends 75-139 m std).
    rb = stream(seed, "bend")
    vs = np.linspace(-4000.0, 4000.0, 801)
    off = gblur(rb.standard_normal(801), 120.0)  # ~1.2 km correlation along strike (10 m steps), fit (no source)
    # A drawn offset of the outcrop line: closer to a finished shape than a cause (review 2)
    off = off / off.std() * BEND
    u = u - np.interp(v, vs, off)
    zc = c.zmid + ZLIFT + c.plunge * v / 1000.0  # ZLIFT: the run's own lowering of the cap (fit)
    # row 5: dip never so gentle that the cap top stays above the plain past the west edge
    reach = -((0.0 - c.x0) * np.cos(b) - (g.y - 2000.0) * np.sin(b)) + c.past
    tan_dip = np.maximum(np.tan(np.radians(c.dip_deg)), (zc - c.zplain) / reach)
    ztop = zc + tan_dip * u
    # row 12 and 16: ground east of the strike line before erosion
    zfloor = c.zsouth + 13.5 * g.y / 1000.0  # 02's low line, 318 -> 372 m over 4 km
    # the east range's foot strikes at its own bearing, EAST_OFF deg clockwise of the cuesta's
    # (the valley-line card's strip measure: C3 +18.6 deg; neighbour windows within 3 deg), so
    # the ground rises east from a line that leaves the scarp's foot in the south
    re_ = stream(seed, "east")
    off_e = float(re_.uniform(3.0, 19.0)) if EAST_OFF < 0 else EAST_OFF
    u_e = u - RETREAT - np.maximum(v + 2000.0, 0.0) * np.tan(np.radians(off_e))
    zeast = zfloor + c.e0 + np.tan(np.radians(c.east_rise_deg)) * np.maximum(u_e, 0.0)
    # the cap stood RETREAT m further east before erosion (fit: the run's own scarp retreat), so
    # the crest's drawn place and height (rows 3, 4) are where the scarp ends up
    z0 = np.where(u <= RETREAT, np.maximum(ztop, c.zplain), zeast)
    # row 9 (unverified): fracture density varies through the cap ([B] "cracks along joints").
    # A random field sets a K multiplier between 1 (sound rock) and the soft rock's K (crushed); most rock is sound.
    rj = stream(seed, "joints")
    f = fbm(z0.shape, g.dx, 3.0, rj)  # beta 3 `unverified` (no joint-spacing measure; row 9)
    f = gblur(f, 1.0)
    if JOINT_TOP > 0:
        f = f - gblur(f, JOINT_TOP / g.dx)  # fracture zones no wider than about JOINT_TOP
    if JOINT_STRETCH > 1:
        # joint sets run down-dip: sample the field stretched along u (the dip direction)
        from scipy.ndimage import map_coordinates

        ny, nx = z0.shape
        rr = ny / 2 - v / g.dx
        cc = nx / 2 + u / (JOINT_STRETCH * g.dx)
        f = map_coordinates(f, [rr % ny, cc % nx], order=1, mode="grid-wrap")
    f = (f - f.mean()) / f.std()
    weak = c.ratio ** np.clip(JOINT_SIGMA * f, 0.0, 1.0)
    joints = {"field_sigma": JOINT_SIGMA, "share_over_5x": round(float((weak > 5).mean()), 3)}
    # row 15 (unverified): one NE-trending hard lens east of the strike line. Its place, bearing and
    # sizes (70 m half-width, 400 m ramp, 300 m body, 60 m nose) are fits to C3's knob, so the lens is
    # a drawn shape in disguise (review 2), not a measured cause
    rl = stream(seed, "lens")
    lu, lv = rl.uniform(1200.0, 2000.0), rl.uniform(-1200.0, 1000.0)
    la = np.radians(rl.uniform(30.0, 60.0))  # bearing east of north, in the u-v frame
    du, dv = u - lu, v - lv
    along = du * np.sin(la) + dv * np.cos(la)
    across = du * np.cos(la) - dv * np.sin(la)
    # hardness graded: 1 at the NE nose, fading along the 800 m tail and across its ~180 m width
    lensw = np.exp(-0.5 * (across / 70.0) ** 2) * np.clip((along + 400.0) / 400.0, 0.0, 1.0) * (along < 400.0)
    lensw = lensw * np.exp(-0.5 * (np.maximum(along - 300.0, 0.0) / 60.0) ** 2)
    lens = lensw
    # row 14: detail before erosion, std 5.5 m under 60 m blur (C3)
    rn = stream(seed, "noise")
    n = fbm(z0.shape, g.dx, 4.6, rn)
    n = n - gblur(n, NOISE_TOP / g.dx)  # detail under NOISE_TOP m only (row 14)
    hp = n - gblur(n, NOISE_BAND / g.dx)
    n *= NOISE_60 / max(hp.std(), 1e-9)
    info_noise = [round(float(n.std()), 1), round(float((n - gblur(n, 120.0 / g.dx)).std()), 1)]
    z0 = z0 + n
    k_soft = K_SOFT  # row 8
    rock = Rock(
        ztop=ztop,
        cap=c.cap,
        weak=weak,
        lens=lens,
        k_soft=k_soft,
        k_hard=k_soft / c.ratio,
        s_hard=float(np.tan(np.radians(c.ang_hard))),
        s_soft=float(np.tan(np.radians(c.ang_soft))),
    )
    info = {"causes": asdict(c), "joints": joints, "lens_uv": [round(lu), round(lv), round(float(np.degrees(la)))], "noise_std_all_120": info_noise, "east_off_deg": round(off_e, 1)}
    return z0, rock, u, c, info


# --------------------------------------------------------------------------- numba kernels
NB8 = np.array([[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]], np.int64)


@nb.njit(cache=True)
def priority_flood(z, open_mask, eps):
    """Barnes et al. 2014 Priority-Flood + epsilon: every cell drains to an open edge."""
    ny, nx = z.shape
    zf = z.copy()
    done = np.zeros((ny, nx), np.bool_)
    # binary heap of (height, index)
    hh = np.empty(ny * nx, np.float64)
    hi = np.empty(ny * nx, np.int64)
    n = 0
    for r in range(ny):
        for cc in range(nx):
            if open_mask[r, cc]:
                done[r, cc] = True
                # push
                hh[n] = zf[r, cc]
                hi[n] = r * nx + cc
                k = n
                n += 1
                while k > 0:
                    p = (k - 1) // 2
                    if hh[p] > hh[k]:
                        hh[p], hh[k] = hh[k], hh[p]
                        hi[p], hi[k] = hi[k], hi[p]
                        k = p
                    else:
                        break
    while n > 0:
        h0 = hh[0]
        i0 = hi[0]
        n -= 1
        hh[0] = hh[n]
        hi[0] = hi[n]
        k = 0
        while True:
            a = 2 * k + 1
            bb = a + 1
            m = k
            if a < n and hh[a] < hh[m]:
                m = a
            if bb < n and hh[bb] < hh[m]:
                m = bb
            if m == k:
                break
            hh[m], hh[k] = hh[k], hh[m]
            hi[m], hi[k] = hi[k], hi[m]
            k = m
        r0 = i0 // nx
        c0 = i0 % nx
        for d in range(8):
            r = r0 + NB8[d, 0]
            cc = c0 + NB8[d, 1]
            if r < 0 or r >= ny or cc < 0 or cc >= nx or done[r, cc]:
                continue
            done[r, cc] = True
            if zf[r, cc] <= h0 + eps:
                zf[r, cc] = h0 + eps
            hh[n] = zf[r, cc]
            hi[n] = r * nx + cc
            k = n
            n += 1
            while k > 0:
                p = (k - 1) // 2
                if hh[p] > hh[k]:
                    hh[p], hh[k] = hh[k], hh[p]
                    hi[p], hi[k] = hi[k], hi[p]
                    k = p
                else:
                    break
    return zf


@nb.njit(cache=True)
def receivers(zf, open_mask, dx, rnd):
    """D8 steepest descent with Rho8's random diagonal length (Fairfield and Leymarie 1991), so
    planes don't route in straight parallel lines."""
    ny, nx = zf.shape
    rec = np.empty(ny * nx, np.int64)
    dist = np.empty(ny * nx, np.float64)
    for r in range(ny):
        for cc in range(nx):
            i = r * nx + cc
            rec[i] = i
            dist[i] = dx
            if open_mask[r, cc]:
                continue
            best = 0.0
            for d in range(8):
                rr = r + NB8[d, 0]
                c2 = cc + NB8[d, 1]
                if rr < 0 or rr >= ny or c2 < 0 or c2 >= nx:
                    continue
                diag = NB8[d, 0] != 0 and NB8[d, 1] != 0
                L = dx * (1.4142135623730951 if diag else 1.0)
                Lr = dx / (2.0 - rnd[i]) if diag else dx
                s = (zf[r, cc] - zf[rr, c2]) / Lr
                if s > best:
                    best = s
                    rec[i] = rr * nx + c2
                    dist[i] = L
    return rec, dist


@nb.njit(cache=True)
def area_and_erode(z, zf, rec, dist, order, K, dt, dx, m):
    """Drainage area (D8), then the implicit stream-power update (Braun and Willett 2013, n=1)."""
    N = z.size
    A = np.full(N, dx * dx)
    for j in range(N - 1, -1, -1):
        i = order[j]
        if rec[i] != i:
            A[rec[i]] += A[i]
    zr = z.ravel()
    for j in range(N):
        i = order[j]
        rcv = rec[i]
        if rcv == i:
            continue
        if zr[i] <= zr[rcv]:
            continue  # a pit node: left to the filling
        f = K[i] * A[i] ** m * dt / dist[i]
        zr[i] = (zr[i] + f * zr[rcv]) / (1.0 + f)
    return A


@nb.njit(cache=True)
def erode_deposit(z, rec, dist, order, A, K, dt, dx, m, G, iters):
    """Stream power with deposition, implicit (Yuan et al. 2019, JGR Earth Surface: the
    FastScape solver with a deposition term G Qs / A; Davy and Lague 2009's law). Qs is the
    sediment arriving from upstream; a few Gauss-Seidel passes per step, as in the paper."""
    N = z.size
    zr = z.ravel()
    z0 = zr.copy()
    a = dx * dx
    qs = np.zeros(N)
    for _ in range(iters):
        for j in range(N):
            i = order[j]
            rcv = rec[i]
            dep = dt * G * qs[i] / A[i]
            if rcv == i:
                continue
            if z0[i] <= zr[rcv]:
                zr[i] = z0[i] + dep  # a pit: it only fills
                continue
            f = K[i] * A[i] ** m * dt / dist[i]
            zr[i] = (z0[i] + f * zr[rcv] + dep) / (1.0 + f)
        # sediment flux: net loss of each node, passed downstream (upstream nodes first)
        qs[:] = 0.0
        for j in range(N - 1, -1, -1):
            i = order[j]
            rcv = rec[i]
            if rcv != i:
                qs[rcv] += qs[i] + max(0.0, (z0[i] - zr[i])) * a / dt + min(0.0, (z0[i] - zr[i])) * a / dt


@nb.njit(cache=True)
def accumulate(rec, order, dx):
    N = rec.size
    A = np.full(N, dx * dx)
    for j in range(N - 1, -1, -1):
        i = order[j]
        if rec[i] != i:
            A[rec[i]] += A[i]
    return A


@nb.njit(cache=True)
def slump(z, h, scrit, open_mask, dx, iters):
    """Thermal erosion (Musgrave et al. 1989) with the threshold slope set by the rock of the
    higher cell (Jako 2011). Moved material is added to the receiving cell's debris h."""
    ny, nx = z.shape
    moved_total = 0.0
    dz = np.zeros((ny, nx))
    for _ in range(iters):
        dz[:, :] = 0.0
        moved = 0.0
        for r in range(ny):
            for cc in range(nx):
                if open_mask[r, cc]:
                    continue
                tot = 0.0
                mx = 0.0
                for d in range(8):
                    rr = r + NB8[d, 0]
                    c2 = cc + NB8[d, 1]
                    if rr < 0 or rr >= ny or c2 < 0 or c2 >= nx:
                        continue
                    L = dx * (1.4142135623730951 if NB8[d, 0] != 0 and NB8[d, 1] != 0 else 1.0)
                    ex = z[r, cc] - z[rr, c2] - scrit[r, cc] * L
                    if ex > 0:
                        tot += ex
                        if ex > mx:
                            mx = ex
                if tot <= 0:
                    continue
                q = 0.5 * mx  # move half the largest excess, shared by excess
                for d in range(8):
                    rr = r + NB8[d, 0]
                    c2 = cc + NB8[d, 1]
                    if rr < 0 or rr >= ny or c2 < 0 or c2 >= nx:
                        continue
                    L = dx * (1.4142135623730951 if NB8[d, 0] != 0 and NB8[d, 1] != 0 else 1.0)
                    ex = z[r, cc] - z[rr, c2] - scrit[r, cc] * L
                    if ex > 0:
                        dq = q * ex / tot / 8.0
                        dz[r, cc] -= dq
                        dz[rr, c2] += dq
                        moved += dq
        for r in range(ny):
            for cc in range(nx):
                z[r, cc] += dz[r, cc]
                if dz[r, cc] > 0:
                    h[r, cc] += dz[r, cc]
                else:
                    h[r, cc] = max(0.0, h[r, cc] + dz[r, cc])
        moved_total += moved
        if moved < 1e-3 * nx * ny * 1e-3:
            break
    return moved_total


@nb.njit(cache=True)
def diffuse(z, Dmap, open_mask, dx, dt):
    """Linear hillslope diffusion dz/dt = div(D grad z) (Culling 1960; the base recipe's
    D lap(z), Howard 1994), explicit with sub-steps for stability."""
    ny, nx = z.shape
    dmax = Dmap.max()
    nsub = int(np.ceil(dmax * dt / (0.2 * dx * dx))) if dmax > 0 else 0
    if nsub == 0:
        return
    h = dt / nsub
    dz = np.zeros((ny, nx))
    for _ in range(nsub):
        for r in range(ny):
            for cc in range(nx):
                if open_mask[r, cc]:
                    dz[r, cc] = 0.0
                    continue
                acc = 0.0
                for (rr, c2) in ((r - 1, cc), (r + 1, cc), (r, cc - 1), (r, cc + 1)):
                    if rr < 0 or rr >= ny or c2 < 0 or c2 >= nx:
                        continue
                    dd = 0.5 * (Dmap[r, cc] + Dmap[rr, c2])
                    acc += dd * (z[rr, c2] - z[r, cc])
                dz[r, cc] = acc * h / (dx * dx)
        for r in range(ny):
            for cc in range(nx):
                z[r, cc] += dz[r, cc]


@nb.njit(cache=True)
def nl_diffuse(z, D, Sc, open_mask, dx, dt):
    """Nonlinear hillslope transport q = D S / (1 - (S/Sc)^2) (Roering et al. 1999; Landlab's
    TaylorNonLinearDiffuser), S/Sc capped at 0.95 for stability, explicit with sub-steps."""
    ny, nx = z.shape
    fac_max = 1.0 / (1.0 - 0.95 ** 2)
    nsub = int(np.ceil(D.max() * fac_max * dt / (0.2 * dx * dx)))
    if nsub < 1:
        return
    h = dt / nsub
    qx = np.zeros((ny, nx + 1))
    qy = np.zeros((ny + 1, nx))
    for _ in range(nsub):
        for r in range(ny):
            for cc in range(1, nx):
                s = (z[r, cc - 1] - z[r, cc]) / dx
                sc = min(Sc[r, cc - 1], Sc[r, cc])
                d = 0.5 * (D[r, cc - 1] + D[r, cc])
                ratio = min(abs(s) / sc, 0.95)
                qx[r, cc] = d * s / (1.0 - ratio * ratio)
        for r in range(1, ny):
            for cc in range(nx):
                s = (z[r - 1, cc] - z[r, cc]) / dx
                sc = min(Sc[r - 1, cc], Sc[r, cc])
                d = 0.5 * (D[r - 1, cc] + D[r, cc])
                ratio = min(abs(s) / sc, 0.95)
                qy[r, cc] = d * s / (1.0 - ratio * ratio)
        for r in range(ny):
            for cc in range(nx):
                if open_mask[r, cc]:
                    continue
                z[r, cc] += h * (qx[r, cc] - qx[r, cc + 1] + qy[r, cc] - qy[r + 1, cc]) / dx


# --------------------------------------------------------------------------- the run
def rock_fields(z, h, rock: Rock, lifted: float = 0.0):
    zr = z - h - lifted  # rock moves up with the uplift; the lookup is in the rock's own frame
    hard = ((zr <= rock.ztop + 1.0) & (zr >= rock.ztop - rock.cap)) | (rock.lens > 0.5)
    debris = h > 0.5
    k_deb = rock.k_hard * (rock.k_soft / rock.k_hard) ** DEBRIS
    K = np.where(hard & ~debris, rock.k_hard * rock.weak, np.where(debris, k_deb, rock.k_soft))
    K = np.minimum(K, rock.k_soft)
    # the lens: K eases from soft to hard with its graded hardness
    K = np.where(rock.lens > 0.05, np.minimum(K, rock.k_soft / (1.0 + (rock.k_soft / rock.k_hard - 1.0) * rock.lens)), K)
    weak_soft = rock.weak > 0.5 * (rock.k_soft / rock.k_hard)
    # threshold slope: the cap at its own angle (row 10); debris at the apron's (row 11);
    # soft bedrock at the soil-mantled critical gradient 1.25 (Roering et al. 1999, unverified here)
    if CAP_FRAC_ANGLE:
        # fractured cap rock rests lower: its threshold eases from sound sandstone's (row 10)
        # to the debris angle (row 11) with fracturing (Jako 2011's hardness factor, `unverified`)
        frac = np.log(np.maximum(rock.weak, 1.0)) / np.log(rock.k_soft / rock.k_hard)
        cap_s = rock.s_hard + (rock.s_soft - rock.s_hard) * np.clip(frac, 0.0, 1.0)
        bare = np.where(hard, cap_s, SC_BEDROCK)
        w = np.clip(h / max(DEBRIS_BLEND, 1e-6), 0.0, 1.0)
        s = bare + (rock.s_soft - bare) * w
        s = np.where(hard & (w < 1.0) & (frac < 0.05), rock.s_hard, s)
        return K, s, hard
    s = np.where(debris, rock.s_soft, np.where(hard & ~weak_soft, rock.s_hard, SC_BEDROCK))
    if DEBRIS_BLEND > 0:
        # threshold eases from bare rock's to debris's as debris thickens (no on/off step)
        w = np.clip(h / DEBRIS_BLEND, 0.0, 1.0)
        bare = np.where(hard & ~weak_soft, rock.s_hard, SC_BEDROCK)
        s = bare + (rock.s_soft - bare) * w
        s = np.where(hard & ~weak_soft & (w < 1.0), rock.s_hard, s)
    return K, s, hard


# ---- The values the final composition uses (2026-12-11 overnight). Sources: `values.md` rows,
# research notes in Resources/Docs/Research/, or "fit" (set by looking at the run beside C3; the
# card's log says which try). `unverified` = no source found.
K_SOFT = 3e-6  # row 8: top of the K note's base-K range (5e-8 to 3e-6), so soft rock erodes in 6 Myr
D_SOFT = 0.002  # m2/yr soil creep, `unverified` (literature about 0.001-0.01; the LEM note's recipe)
D_HARD_SHARE = 0.05  # bare sandstone creeps at 5 % of that (weathering-limited), `unverified`, fit
SC_BEDROCK = 1.25  # soft bedrock's critical gradient (Roering et al. 1999, soil-mantled), `unverified` here
DEBRIS = 0.2  # debris K = hard K x ratio^0.2: sandstone blocks armour the slope (Glade et al. 2017), `unverified`
DEBRIS_BLEND = 10.0  # m of debris over which the threshold eases to the apron angle (no on/off step), fit
JOINT_SIGMA = 0.8  # row 9, `unverified`: spread of fracture density (K multiplier ratio^(0.8 f), f ~ N(0,1))
JOINT_TOP = 200.0  # row 9, `unverified`: fracture zones no wider than about 200 m
JOINT_STRETCH = 2.0  # joint sets run down-dip, 2x longer than wide (C3 strongly directional, 04 a), fit
EAST_OFF = -1.0  # draw the east range's strike offset, 3-19 deg (valley-line card strip measure)
BEND = 100.0  # m std of the outcrop line's bends (fit: the strip's crest bends 75-139 m std)
RETREAT = 250.0  # m: the cap starts this far east of the drawn crest (fit to a finished-shape target: the crest lands in rows 2-3)
ZLIFT = 130.0  # m: and this much higher (fit: the run's own lowering of the cap)
E0 = 40.0  # m: soft ground east of the scarp stood this high above the valley before erosion, `unverified`, fit
NOISE_60 = 5.5  # row 14: pre-erosion detail std under 60 m (C3's today, `unverified` as a pre-erosion size)
NOISE_BAND = 60.0
NOISE_TOP = 120.0  # m: no pre-erosion roughness above this size (bigger made deep pits; log)
HILLSLOPE = 0  # 0: linear creep + threshold slumping (kept); 1: nonlinear creep (tried, rounded the cliff off)
CLIFF_ONLY = 0.0  # 1: only the cap slumps (tried, lost the apron)
CAP_FRAC_ANGLE = 0  # 1: fractured cap rock rests at a lower angle
G_DEP = 0.0  # deposition coefficient G (Yuan et al. 2019); 0 = detachment-limited (Braun and Willett)
UPLIFT = 0.0  # m/yr relative to the outlets; geology note [D]: "~6 Ma ... rises about 200 m"
T_RUN = 6e6  # yr: since the last uplift, "~6 Ma ... the land around rises about 200 m" (geology note [D])
DT = 2e4  # yr per step
DX = 20.0  # m: the model cell; written out at 10 m by linear interpolation (at 10 m the cliff smears; log)


def run(seed: int, dx: float, t_total: float, dt: float, out: Path | None = None, snaps: int = 0):
    g = make_grid(dx)
    z, rock, u, c, info = build(seed, g)
    ny, nx = z.shape
    open_mask = np.zeros((ny, nx), np.bool_)
    open_mask[:, 0] = True  # west: the plain (row 16)
    open_mask[-1, :] = True  # south: the creek's outlet (row 16)
    # south edge east of the strike line: soft ground down to the valley's level (no e0 there)
    zfloor_s = c.zsouth + 13.5 * g.y[-1, :] / 1000.0
    east_s = u[-1, :] > RETREAT
    z[-1, east_s] = zfloor_s[east_s] + np.tan(np.radians(c.east_rise_deg)) * (u[-1, east_s] - RETREAT)
    h = np.zeros_like(z)
    rroute = stream(seed, "route")
    K, s, hard = rock_fields(z, h, rock)
    slump(z, h, np.where(s == rock.s_hard, s, 10.0) if CLIFF_ONLY else s, open_mask, dx, 400)
    steps = int(round(t_total / dt))
    for k in range(steps):
        K, s, hard = rock_fields(z, h, rock, UPLIFT * dt * k)
        zf = priority_flood(z, open_mask, 1e-4)
        rec, dist = receivers(zf, open_mask, dx, rroute.random(zf.size))
        order = np.argsort(zf.ravel(), kind="stable")
        if UPLIFT > 0:
            z[~open_mask] += UPLIFT * dt  # the ground rises against the fixed outlets (base level)
        z_before = z.copy()
        if G_DEP > 0:
            A = accumulate(rec, order, dx)
            erode_deposit(z, rec, dist, order, A, K.ravel(), dt, dx, 0.5, G_DEP, 3)
        else:
            area_and_erode(z, zf, rec, dist, order, K.ravel(), dt, dx, 0.5)
        h[:] = np.maximum(0.0, h - (z_before - z))
        dbefore = z.copy()
        cliff = hard & (h <= 0.5) & (s >= rock.s_hard)
        if HILLSLOPE == 1:
            # soft rock and debris: nonlinear transport up to the soft threshold; the cap creeps
            # at D_HARD_SHARE of that and fails only by slumping at its own threshold
            nl_diffuse(z, np.where(cliff, D_SOFT * D_HARD_SHARE, D_SOFT), np.where(cliff, 10.0, s), open_mask, dx, dt)
        else:
            diffuse(z, np.where(cliff, D_SOFT * D_HARD_SHARE, D_SOFT), open_mask, dx, dt)
        dd = z - dbefore
        h[:] = np.maximum(0.0, h + dd)
        s_slump = np.where(cliff, rock.s_hard, np.maximum(s, 1.0) * 1.2) if HILLSLOPE == 1 else s
        if CLIFF_ONLY:
            s_slump = np.where(cliff, rock.s_hard, 10.0)
        slump(z, h, s_slump, open_mask, dx, 20)
        if snaps and out is not None and (k + 1) % max(1, steps // snaps) == 0:
            np.save(out / f"snap_{seed}_{k + 1:04d}.npy", crop(z, g))
    zf = priority_flood(z, open_mask, 1e-4)  # finish: pit filling
    return z, zf, g, rock, info


def crop(z: np.ndarray, g: Grid) -> np.ndarray:
    m = (g.x[0] > 0) & (g.x[0] < 4000)
    r = (g.y[:, 0] > 0) & (g.y[:, 0] < 4000)
    return z[np.ix_(r, m)]


if __name__ == "__main__":
    seed = int(sys.argv[1])
    dx = float(sys.argv[2])
    t_total = float(sys.argv[3])
    dt = float(sys.argv[4])
    out = Path(sys.argv[5])
    out.mkdir(parents=True, exist_ok=True)
    z, zf, g, rock, info = run(seed, dx, t_total, dt, out, snaps=int(sys.argv[6]) if len(sys.argv) > 6 else 0)
    pz = crop(zf, g)
    if dx != 10.0:
        from scipy.ndimage import zoom

        pz = zoom(pz, dx / 10.0, order=1)[:400, :400]
    np.savez_compressed(out / f"seed{seed}.npz", z=pz.astype(np.float32))
    info["run"] = {"dx": dx, "t_total_yr": t_total, "dt_yr": dt, "fill_max_m": float((zf - z).max())}
    (out / f"seed{seed}.json").write_text(json.dumps(info, indent=1))
    print(seed, "done", float(pz.min()), float(pz.max()))
