"""Analyse diag.npz from diagnose.py against the real tuning window (C3 only).
Usage: Tools/.venv/Scripts/python.exe Tools/calibrate/analyse_diag.py <diag_dir> <figure.png> [<small_dir>]
Prints a JSON of findings; writes one figure for the author and, if small_dir is given, 480 px JPEG panels.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LightSource
from scipy.ndimage import gaussian_filter

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from dem_stats import band_power, horn_slope_percent, psd_radial  # noqa: E402
from plot import real_window  # noqa: E402  (tuning window bounds only)

CELL = 10.0
LS = LightSource(315, 45)


def deg(z):
    return np.degrees(np.arctan(horn_slope_percent(z, CELL) / 100))


def texture_rms(z, sigma_cells):
    return float(np.std(z - gaussian_filter(z, sigma_cells)))


def stripe_period(z, mask):
    """Dominant N-S period (m) of short-scale texture inside mask: per column, detrended texture along rows."""
    t = z - gaussian_filter(z, 30)
    n = z.shape[0]
    spec = np.zeros(n // 2 + 1)
    used = 0
    for c in range(n):
        m = mask[:, c]
        if m.sum() < 120:
            continue
        s = np.where(m, t[:, c], 0.0)
        spec += np.abs(np.fft.rfft(s * np.hanning(n))) ** 2
        used += 1
    f = np.fft.rfftfreq(n, CELL)
    ok = (f > 1 / 2000) & (f < 1 / 40)
    if not used:
        return None, 0
    return float(1 / f[ok][np.argmax(spec[ok])]), used


def main(ddir, fig_path, small_dir=None):
    d = np.load(Path(ddir) / "diag.npz")
    z0, pre, post, k = d["z0"], d["pre"], d["post"], d["k"]
    real = real_window()
    cap_deg = float(np.degrees(np.arctan(d["cap"])))
    sp_pre, sp_post, sp_real = deg(pre), deg(post), deg(real)
    hard = np.isclose(k, d["kcap"])
    gran = k == -1
    soft = ~hard & ~gran
    kk = k[1:-1, 1:-1]
    hard_s = np.isclose(kk, d["kcap"])
    out = {
        "start_noise": {"relief_p95_p5_m": float(np.ptp(np.percentile(z0, [5, 95]))),
                        "corr_start_vs_final": float(np.corrcoef(z0.ravel(), pre.ravel())[0, 1]),
                        "corr_start_vs_final_smooth_1km": float(np.corrcoef(gaussian_filter(z0, 50).ravel(),
                                                                            gaussian_filter(pre, 50).ravel())[0, 1])},
        "final_relief_p95_p5_m": {"pre_cap": float(np.ptp(np.percentile(pre, [5, 95]))),
                                  "post_cap": float(np.ptp(np.percentile(post, [5, 95]))),
                                  "real": float(np.ptp(np.percentile(real, [5, 95])))},
        "slope_cap": {"cap_deg": cap_deg,
                      "share_within_1deg_of_cap": {"pre": float((abs(sp_pre - cap_deg) < 1).mean()),
                                                   "post": float((abs(sp_post - cap_deg) < 1).mean()),
                                                   "real": float((abs(sp_real - cap_deg) < 1).mean())},
                      "share_over_cap": {"pre": float((sp_pre > cap_deg + 1).mean()),
                                         "post": float((sp_post > cap_deg + 1).mean()),
                                         "real": float((sp_real > cap_deg + 1).mean())},
                      "mean_abs_change_m": float(np.abs(post - pre).mean()),
                      "max_abs_change_m": float(np.abs(post - pre).max())},
        "slope_flat_under_2deg": {"pre": float((sp_pre < 2).mean()), "post": float((sp_post < 2).mean()),
                                  "real": float((sp_real < 2).mean())},
        "exposed_rock_share": {"hard": float(hard.mean()), "soft": float(soft.mean()), "granite": float(gran.mean())},
        "median_slope_deg_by_rock_post": {"hard": float(np.median(sp_post[hard_s])),
                                          "soft_or_granite": float(np.median(sp_post[~hard_s]))},
        "dip_deg": float(d["dip"]), "bearing": float(d["bearing"]),
        "texture_rms_m": {name: {"under_100m": texture_rms(z, 3), "under_300m": texture_rms(z, 10)}
                          for name, z in (("real", real), ("start", z0), ("pre_cap", pre), ("post_cap", post))},
    }
    pad = lambda m: np.pad(m, 1, constant_values=False)  # slope grids drop the edge ring
    face = pad(sp_post > cap_deg - 4)
    out["stripes_on_steep_faces"] = {"post": stripe_period(post, face), "pre": stripe_period(pre, face),
                                     "real_on_its_steep": stripe_period(real, pad(sp_real > 25))}
    spec = {name: psd_radial(z, CELL) for name, z in (("real C3", real), ("sim start surface", z0),
                                                 ("sim before slope cap", pre), ("sim after slope cap", post))}
    bands = [(20, 50), (50, 200), (200, 1000), (1000, 4000)]
    rw, rp = spec["real C3"]
    out["power_ratio_sim_post_over_real"] = {f"{a}-{b} m": band_power(*spec["sim after slope cap"], a, b) / band_power(rw, rp, a, b)
                                             for a, b in bands}
    out["power_ratio_sim_pre_over_real"] = {f"{a}-{b} m": band_power(*spec["sim before slope cap"], a, b) / band_power(rw, rp, a, b)
                                            for a, b in bands}
    print(json.dumps(out, indent=1))

    def norm(z):
        return z - z.min()
    panels = [("1. Real C3", norm(real)), ("2. Sim start surface (Seed noise)", norm(z0)),
              ("3. Sim after the loop, before slope cap", norm(pre)), ("4. Sim after slope cap (final)", norm(post))]
    fig, ax = plt.subplots(2, 3, figsize=(15, 10))
    for a, (t, z) in zip(ax.ravel()[:4], panels):
        a.imshow(LS.hillshade(z, vert_exag=2, dx=CELL, dy=CELL), cmap="gray")
        a.set_title(t + f"\n(relief {np.ptp(z):.0f} m; light NW, vertical x2)")
        a.axis("off")
    rock = np.where(gran, 2, np.where(hard, 1, 0))
    ax[1, 1].imshow(rock, cmap=matplotlib.colors.ListedColormap(["#d9b38c", "#4d4d4d", "#c0392b"]), vmin=0, vmax=2)
    ax[1, 1].set_title("5. Rock exposed at the end of the sim\nbrown soft, grey hard, red granite")
    ax[1, 1].axis("off")
    for name, (wl, p) in spec.items():
        ax[1, 2].loglog(wl, p, label=name)
    ax[1, 2].invert_xaxis()
    ax[1, 2].set_xlabel("feature size (wavelength, m)")
    ax[1, 2].set_ylabel("power (how much height variation at that size)")
    ax[1, 2].set_title("6. Detail at each size: real vs sim")
    ax[1, 2].legend(fontsize=9)
    fig.tight_layout()
    Path(fig_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=60)
    plt.close(fig)
    if small_dir:
        sd = Path(small_dir)
        sd.mkdir(parents=True, exist_ok=True)
        from PIL import Image
        im = Image.open(fig_path).convert("RGB")
        w, h = im.size
        for i in range(2):
            for j in range(3):
                crop = im.crop((j * w // 3, i * h // 2, (j + 1) * w // 3, (i + 1) * h // 2))
                crop.thumbnail((480, 480))
                crop.save(sd / f"panel_{i}{j}.jpg", quality=80)
        # zoom on the sim scarp and the real scarp, 1.5 km square
        for name, z in (("zoom_real", norm(real)), ("zoom_post", norm(post)), ("zoom_pre", norm(pre))):
            hs = LS.hillshade(z, vert_exag=2, dx=CELL, dy=CELL)
            plt.imsave(sd / f"{name}.png", hs, cmap="gray")
            Image.open(sd / f"{name}.png").convert("RGB").resize((400, 400)).save(sd / f"{name}.jpg", quality=80)


if __name__ == "__main__":
    main(*sys.argv[1:4])
