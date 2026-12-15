"""Seeded 2D noise in numpy, after FastNoiseLite's algorithms (https://github.com/Auburn/FastNoiseLite, MIT licence, Jordan Peck).
Not a port of its code: Perlin gradient noise, its ridged fractal (abs, invert, weighted by the previous octave) and its
progressive domain warp, rewritten from the documented formulas. Seed is the only randomness: a numpy default_rng(seed).
All sizes are in metres; wavelength = lattice spacing of the first octave.
"""
import numpy as np

TABLE = 256  # lattice period in cells; a 6 km field at a 100 m wavelength uses 60, so nothing repeats inside the field


def _gradients(rng):
    a = rng.uniform(0, 2 * np.pi, (TABLE, TABLE))
    return np.cos(a), np.sin(a)


def perlin(x, y, grads):
    """Perlin gradient noise at lattice coordinates x, y (arrays, same shape). Range about -1 to 1 (scaled by sqrt 2)."""
    gx, gy = grads
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    u, v = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy * fy * fy * (fy * (fy * 6 - 15) + 10)  # quintic, as FastNoiseLite

    def corner(ix, iy, dx, dy):
        i, j = ix % TABLE, iy % TABLE
        return gx[j, i] * dx + gy[j, i] * dy

    n00, n10 = corner(x0, y0, fx, fy), corner(x0 + 1, y0, fx - 1, fy)
    n01, n11 = corner(x0, y0 + 1, fx, fy - 1), corner(x0 + 1, y0 + 1, fx - 1, fy - 1)
    return np.sqrt(2) * ((n00 + u * (n10 - n00)) * (1 - v) + (n01 + u * (n11 - n01)) * v)


def ridged(rng, x_m, y_m, wavelength_m, octaves, lacunarity=2.0, gain=0.5):
    """Ridged fractal, FastNoiseLite FractalType.Ridged. Returns about -1 (valley floor) to 1 (sharp ridge line)."""
    grads, f = _gradients(rng), 1.0 / wavelength_m
    bound = sum(gain**i for i in range(octaves))
    amp, total = 1.0, 0.0
    for _ in range(octaves):
        n = np.abs(perlin(x_m * f, y_m * f, grads))
        total += (n * -2 + 1) * amp
        amp *= gain  # FastNoiseLite's weighted strength left at its default 0
        f *= lacunarity
    return total / bound


def warp(rng, x_m, y_m, amp_m, wavelength_m, octaves=2, lacunarity=2.0, gain=0.5):
    """Progressive domain warp (FastNoiseLite DomainWarpFractal.Progressive with a Perlin warp). Returns warped (x, y) in m."""
    gx_, gy_ = _gradients(rng), _gradients(rng)
    f, a = 1.0 / wavelength_m, amp_m
    x, y = x_m.copy(), y_m.copy()
    for _ in range(octaves):
        x, y = x + a * perlin(x * f, y * f, gx_), y + a * perlin(x * f + 37.1, y * f + 91.7, gy_)
        f *= lacunarity
        a *= gain
    return x, y


def smooth1d(rng, t_m, wavelength_m, octaves=2, gain=0.5):
    """1-D gradient noise along a line (a Perlin row), about -1 to 1, for crest wander and crest height wobble."""
    grads = _gradients(rng)
    f, amp, tot, bound = 1.0 / wavelength_m, 1.0, 0.0, 0.0
    for _ in range(octaves):
        tot += amp * perlin(t_m * f, np.full_like(t_m, 0.5), grads)
        bound += amp
        amp *= gain
        f *= 2
    return tot / bound
