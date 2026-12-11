"""Forces slice: base stack B1, thrust repeat F1, fold F2, west tilt F3, inverse lookup.
Rules: Resources/Docs/Research/m03-terrain-modelling-2026-11-11--deformation-research.md (B1 Q1 table, F1/F2/F3 Q2 option D).
2D cross-section, x = east (m), y = height (m). Extrude along strike (north) for the map.
Forward order: thrusts, fold, tilt. Inverse undoes tilt, then fold, then thrusts in reverse.
"""
from dataclasses import dataclass

import numpy as np

# B1: bottom to top. Midpoints of cited ranges, Cameron 2013 Table 3.1 after Cayley and Taylor 1997.
PACKAGES = [("Red Man Bluff", 1925.0, "hard"), ("Silverband", 750.0, "soft"), ("Mount Difficult", 1025.0, "hard")]
EDGES = np.concatenate([[0.0], np.cumsum([p[1] for p in PACKAGES])])  # 0, 1925, 2675, 3700
TOTAL = float(EDGES[-1])
CENTRE = (2000.0, TOTAL / 2)  # tilt pivot and mid-depth of the picture window


@dataclass(frozen=True)
class Thrust:
    name: str
    y_low: float   # PLACEHOLDER: flat height east of the ramp (level inside the cited package)
    rise: float    # PLACEHOLDER: ramp height gained going west
    x_base: float  # PLACEHOLDER: east foot of the ramp


# F1 cited levels [T]: Thermopylae low in Red Man Bluff, Salamis high in Red Man Bluff, Leuctra inside Silverband.
# Each ramp climbs into the package above its level so the repeat carries a hard-soft contact. Rise stays under slip*tan(ramp)=866 m so the ramp fits inside the slip.
THRUSTS = [Thrust("Thermopylae", 1400, 700, 3700), Thrust("Salamis", 1700, 600, 3350), Thrust("Leuctra", 2300, 700, 3000)]


@dataclass(frozen=True)
class Dials:
    dip_deg: float = 25.0       # F3 west dip (sweep 10/25/40)
    n_thrusts: int = 0          # F1 count 0..3, taken in THRUSTS order
    slip: float = 1500.0        # PLACEHOLDER thrust slip, m
    ramp_deg: float = 30.0      # PLACEHOLDER ramp angle (unverified)
    fold_on: bool = False       # F2 default off
    fold_wavelength: float = 2000.0  # PLACEHOLDER
    fold_amp: float = 200.0          # PLACEHOLDER


def applied(d):
    """Thrusts in application order: highest first, so each lower thrust cuts material still at its cited depth."""
    return list(reversed(THRUSTS[: d.n_thrusts]))


def fault_y(t, d, x):
    """Fault height at x: flat y_low east of the ramp, flat y_low+rise west, linear between (flat-ramp-flat)."""
    run = t.rise / np.tan(np.radians(d.ramp_deg))
    return t.y_low + np.clip((t.x_base - x) / run, 0.0, 1.0) * t.rise


def _thrust(t, d, x, y):
    """Hanging wall (above fault) slides west by slip: its base follows the fault, vertical thickness kept."""
    hw = y >= fault_y(t, d, x)
    xn = np.where(hw, x - d.slip, x)
    yn = np.where(hw, y - fault_y(t, d, x) + fault_y(t, d, x - d.slip), y)
    return xn, yn


def _unthrust(t, d, x, y):
    hw = y >= fault_y(t, d, x)  # same test as forward: hanging wall base sits on the fault
    xo = np.where(hw, x + d.slip, x)
    yo = np.where(hw, y - fault_y(t, d, x) + fault_y(t, d, xo), y)
    return xo, yo


def _fold(d, x, y, sign):
    return y + sign * d.fold_amp * np.sin(2 * np.pi * x / d.fold_wavelength) if d.fold_on else y


def _tilt(d, x, y, sign):
    a = sign * np.radians(d.dip_deg)  # + rotates counter-clockwise: east goes up, beds dip west
    dx, dy = x - CENTRE[0], y - CENTRE[1]
    return CENTRE[0] + dx * np.cos(a) - dy * np.sin(a), CENTRE[1] + dx * np.sin(a) + dy * np.cos(a)


def forward(d, x, y, skip=0):
    """Deform points of the flat stack. skip = number of leading thrusts (in applied order) to leave out."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    for t in applied(d)[skip:]:
        x, y = _thrust(t, d, x, y)
    y = _fold(d, x, y, 1)
    return _tilt(d, x, y, 1)


def inverse(d, x, y):
    """Undo tilt, then fold, then thrusts. Returns (x, stratigraphic height) in the flat stack."""
    x, y = _tilt(d, np.asarray(x, float), np.asarray(y, float), -1)
    y = _fold(d, x, y, -1)
    for t in reversed(applied(d)):
        x, y = _unthrust(t, d, x, y)
    return x, y


def lookup(d, x, y):
    """Which package and stratigraphic depth at (x, y)? Returns (package index or -1 outside the stack, height above stack base)."""
    _, h = inverse(d, x, y)
    pkg = np.searchsorted(EDGES, h, side="right") - 1
    pkg = np.where((h < 0) | (h >= TOTAL), -1, pkg)
    return pkg, h


def fault_trace(d, i):
    """Fault i (index in applied order) after all later deformation, as (x, y) with NaN gaps at jumps."""
    t = applied(d)[i]
    x = np.arange(-2000.0, 6000.0, 10.0)
    xs, ys = forward(d, x, fault_y(t, d, x) - 1e-6, skip=i + 1)  # -1e-6: stays in the footwall of its own fault
    brk = np.r_[False, (np.abs(np.diff(xs)) > 60) | (np.abs(np.diff(ys)) > 150)]
    return np.where(brk, np.nan, xs), np.where(brk, np.nan, ys)
