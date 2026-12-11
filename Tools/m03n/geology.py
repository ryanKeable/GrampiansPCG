"""Geological evidence by script: GSV 1:50,000 seamless geology over C3, C5 and their neighbours.

Source: Victorian Government open data WFS, layers sg_geological_unit_50k (units) and
sg_geol_unit_contact_50k (contacts and faults), https://opendata.maps.vic.gov.au/geoserver/wfs.
Licence: catalogue records disagree (CC BY 4.0 or State of Victoria copyright); only facts
are used, nothing derived from it ships. Positional accuracy 50-250 m.

Run: Tools/.venv/Scripts/python.exe Tools/m03n/geology.py
Writes data/geology_units.geojson, data/geology_contacts.geojson (cached download),
out/geology_map.png and out/geology_shares.json.
"""

import json
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

import matplotlib  # type: ignore[import-not-found]

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # type: ignore[import-not-found]
import numpy as np
import rasterio  # type: ignore[import-not-found]
from common import DEM, OUT, ROOT, N, hillshade, load_dem
from rasterio.features import rasterize  # type: ignore[import-not-found]
from shapely.geometry import shape  # type: ignore[import-untyped]

DATA = ROOT / "Tools" / "m03n" / "data"
WFS = "https://opendata.maps.vic.gov.au/geoserver/wfs"
R0, R1, C0, C1 = 2800 - N, 4000 + N, 2800 - N, 3200 + N  # the strip: C5 ring top to C3 ring bottom


def bbox() -> tuple[float, float, float, float]:
    with rasterio.open(DEM) as d:
        x0, y1 = d.xy(R0, C0, offset="ul")
        x1, y0 = d.xy(R1, C1, offset="ul")
    return float(x0), float(y0), float(x1), float(y1)


def fetch(layer: str, path: Path) -> dict[str, Any]:
    if path.exists():
        out: dict[str, Any] = json.loads(path.read_text())
        return out
    x0, y0, x1, y1 = bbox()
    q = {
        "service": "WFS",
        "version": "2.0.0",
        "request": "GetFeature",
        "typeNames": layer,
        "srsName": "EPSG:3111",
        "outputFormat": "application/json",
        "bbox": f"{x0},{y0},{x1},{y1},EPSG:3111",
    }
    with urllib.request.urlopen(f"{WFS}?{urllib.parse.urlencode(q)}", timeout=120) as r:
        gj: dict[str, Any] = json.loads(r.read())
    DATA.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(gj))
    return gj


def short(name: str) -> str:
    return name.split(" - ")[0].split("(")[0].split(":")[0].strip()


def main() -> None:
    units = fetch("sg_geological_unit_50k", DATA / "geology_units.geojson")
    contacts = fetch("sg_geol_unit_contact_50k", DATA / "geology_contacts.geojson")
    with rasterio.open(DEM) as d:
        tr = d.transform * rasterio.Affine.translation(C0, R0)
    names = sorted({short(f["properties"]["name"]) for f in units["features"]})
    code = {n: i + 1 for i, n in enumerate(names)}
    shp = (R1 - R0, C1 - C0)
    grid = rasterize(
        ((f["geometry"], code[short(f["properties"]["name"])]) for f in units["features"]),
        out_shape=shp,
        transform=tr,
        fill=0,
        dtype="int16",
    )
    lith = {
        short(f["properties"]["name"]): f["properties"].get("lithology", "")
        for f in units["features"]
    }

    shares: dict[str, Any] = {}
    for w, (r, c) in {"C5": (2800, 2800), "C3": (3600, 2800)}.items():
        g = grid[r - R0 : r - R0 + N, c - C0 : c - C0 + N]
        vals, cnt = np.unique(g, return_counts=True)
        shares[w] = {
            (names[v - 1] if v else "none"): round(float(k) / g.size, 3)
            for v, k in sorted(zip(vals, cnt, strict=True), key=lambda t: -t[1])
        }
        # Rock across the window, west to east: the commonest unit in each 400 m column band.
        shares[w + "_west_to_east_400m"] = [
            names[np.bincount(g[:, k : k + 40].ravel()).argmax() - 1]
            if g[:, k : k + 40].any()
            else "none"
            for k in range(0, N, 40)
        ]
    shares["lithology"] = {n: lith[n] for n in names}
    faults = [f for f in contacts["features"] if "fault" in json.dumps(f["properties"]).lower()]
    shares["fault_count_in_strip"] = len(faults)
    (OUT / "geology_shares.json").write_text(json.dumps(shares, indent=1))

    z = load_dem()[R0:R1, C0:C1]
    fig, axs = plt.subplots(1, 2, figsize=(14, 12))
    ext = (0, shp[1] / 100, 0, shp[0] / 100)
    axs[0].imshow(hillshade(z), cmap="gray", extent=ext)
    axs[0].set_title("Hillshade, strip C5 (upper box) to C3 (lower box)")
    cmap = plt.get_cmap("tab20", max(len(names), 1))
    axs[1].imshow(hillshade(z), cmap="gray", extent=ext)
    axs[1].imshow(
        np.ma.masked_equal(grid, 0),
        cmap=cmap,
        vmin=0.5,
        vmax=len(names) + 0.5,
        alpha=0.55,
        extent=ext,
    )
    for f in faults:
        geom = shape(f["geometry"])
        for line in getattr(geom, "geoms", [geom]):
            xs, ys = line.xy
            axs[1].plot(
                (np.array(xs) - tr.c) / 1000,
                (np.array(ys) - (tr.f - shp[0] * 10)) / 1000,
                "k-",
                lw=0.8,
            )
    axs[1].set_title("GSV 1:50k units (colour) and faults (black)")
    for ax in axs:
        for r in (2800, 3600):
            y0 = (R1 - r - N) / 100
            ax.add_patch(plt.Rectangle((4, y0), 4, 4, fill=False, ec="red", lw=1.5))
        ax.set_xlim(0, ext[1])
        ax.set_ylim(0, ext[3])
    handles = [plt.Rectangle((0, 0), 1, 1, color=cmap(code[n] - 1)) for n in names]
    axs[1].legend(handles, names, loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=8)
    fig.savefig(OUT / "geology_map.png", dpi=100, bbox_inches="tight")
    print(json.dumps({k: v for k, v in shares.items() if k != "lithology"}, indent=1))


if __name__ == "__main__":
    main()
