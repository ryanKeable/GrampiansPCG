import sys, json; sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import numpy as np
from scipy import ndimage as ndi
from relief import c3_features as F
z10 = F.read(F.C3); c3 = ndi.zoom(z10, 0.5, order=1)
g = F.png_field(F.TOOLS / "data/relief_out/generator/seed_42/heightfield.png")
it = F.png_field(F.TOOLS / "data/ridges_out/best/heightfield.png")
out = {}
for k, f in (("C3", c3), ("gen42", g), ("it10", it)):
    d, L, v = F.directional_variogram(f, 20.0, lags_m=(100, 500, 1000), dirs=(0, 5, 45, 90, 95, 135))
    v = np.array(v); along = v[1]; across = v[4]  # strike ~5 deg, across ~95
    rows = {}
    rows["anis_across_over_along_100_500_1000"] = (across / along).round(2).tolist()
    rows["profile_repeat"] = F.profile_repeat(f, 20.0, seps_m=(500, 1000, 2000, 3000))
    # along-strike change of each E-W section: crest (max) height and position per row, detrended
    hmax = f.max(1); pos = f.argmax(1) * 20.0
    rows["crest_height_range_m"] = float(np.ptp(ndi.uniform_filter1d(hmax, 10)))
    rows["crest_pos_range_m"] = float(np.ptp(ndi.uniform_filter1d(pos, 10)))
    # section-to-section shape change: mean abs diff between normalised sections 1 km apart
    s, asp = F.slope_aspect(f, 20.0)
    filled, acc, rec, bearing = F.flow(f, 20.0)
    ch = acc > 2e4; floor = f < np.percentile(f, 40)
    rel = (bearing - F.STRIKE) % 180; ang = np.minimum(rel, 180 - rel)
    rows["channel_angle_to_strike_floor_med"] = float(np.nanmedian(ang[ch & floor])) if (ch & floor).any() else None
    rows["channel_angle_to_strike_slopes_med"] = float(np.nanmedian(ang[ch & ~floor])) if (ch & ~floor).any() else None
    rows["floor_channel_share_along_strike_lt30"] = float(np.nanmean(ang[ch & floor] < 30)) if (ch & floor).any() else None
    rows["slope_channel_share_across_gt60"] = float(np.nanmean(ang[ch & ~floor] > 60)) if (ch & ~floor).any() else None
    # floor (slope<3 deg) width per row: change north-south
    flat = s < 3
    w = flat.sum(1) * 20.0
    rows["flat_width_m_north_mid_south"] = [float(w[:60].mean()), float(w[70:130].mean()), float(w[140:].mean())]
    # biggest channel sinuosity: trace from max acc cell upstream along max-acc donors
    out[k] = rows
print(json.dumps(out, indent=1))
