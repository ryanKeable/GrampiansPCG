"""Export contract (structure audit rank 5): what heightfield_16bit.png and the two mask PNGs mean, and where they land in Unreal.
generator.export writes this into heightfield.json as the `contract` block; ARCHITECTURE.md section 6 points here. Does not change any PNG byte."""
import numpy as np

HMAX_M = 1000.0   # must equal generator.HMAX_M (test_contract checks)

CONTRACT = {
    "png_row0": "south edge (y = 0 m); rows run south to north",
    "png_col0": "west edge (x = 0 m); columns run west to east",
    "z_encoding": "heightfield_16bit.png is uint16, value = round(h_m / hmax_m * 65535); h_m metres above the Patch datum; zero = 0 m",
    "hmax_m": HMAX_M,
    "cell_m": "see top-level cell_m: spacing between neighbouring samples, both axes",
    "registration": "node: sample (row j, col i) is the height at x = i * cell_m, y = j * cell_m; samples = size_m / cell_m + 1, so nodes span size_m exactly",
    "texture_patch_registration": "pixel: Unreal's Texture Patch treats each sample as a cell centred on its node, so coverage = samples * cell_m (one cell wider than size_m)",
    "texture_patch_coverage_status": "samples * cell_m is verified at 201 px / 20 m only: spike Run 1 with coverage 400000 cm read P1 and P2 at 955 cm (pixel registration predicts exactly 955; texel spacing 1990 cm), "
                                     "after setting 402000 cm all 5 points were within 0.1 cm. Other sizes unverified. Settling readback at 1001 px / 4 m, in the editor: "
                                     "build the spike ramp field (200 m * x / 4000 m + the 100 m bump at (3000, 1000), sigma 400 m) at 1001 x 1001, 4 m cells, as PNG + json (make_heightfield.py with N = 1001); "
                                     "place it with coverage 1001 * 400 cm = 400400 cm; trace_world at x = 4, 8, 3992, 3996 m (y = 2000) and at the bump peak (3000, 1000); "
                                     "pass if every reading is within 1 cm of the formula (a 2 m coverage error shifts the 5 cm/m ramp by 10 cm, so 400000 would fail).",
    "masks": {
        "pcg_splat_rgb.png": "uint8; R cliff rock (slope > 40 deg), G scree/talus (12-40 deg), B floor/plateau (< 12 deg); ±2 deg soft ramps, R+G+B = 1",
        "pcg_flow_and_rims.png": "uint8; R log MFD flow accumulation / log(cell count), G convex rim within 3 samples of a > 40 deg face, "
                                 "B wet valley floor (near the central thalweg, under 15 m above it; 0 when no wet mask)",
    },
    "north_axis": "verified at 201 px, in world axes: world X = (x_m - size_m / 2) * 100 cm, world Y = (y_m - size_m / 2) * 100 cm, so PNG row 0 (south) lands on -Y and column 0 (west) on -X; north = +Y",
    "handedness_note": "Unreal is left-handed, so east = +X with north = +Y is a MIRROR IMAGE of the map; no camera turn fixes it. In a top view with +X to the right, +Y should point DOWN the screen (unverified in 5.8): an unflipped import then shows the map upside down. "
                       "Open author decision, unverified: (a) flip rows on export (changes PNG bytes), (b) Y scale -1 on the patch (unverified that the Texture Patch accepts it), (c) accept a mirrored Patch. Nothing is flipped yet.",
}

# L-marker: long arm north, foot east, south-west corner at (1000 m, 3500 m)
MARKER_X_M, MARKER_Y_M = 1000.0, 3500.0
MARKER_ARM_M, MARKER_FOOT_M, MARKER_WIDTH_M, MARKER_RAISE_M = 400.0, 200.0, 60.0, 100.0


def marker_mask(n, cell_m):
    """Boolean (n, n) mask, [row, col] = [y, x] nodes, of the L: arm x in [X, X+W], y in [Y, Y+ARM]; foot y in [Y, Y+W], x in [X, X+FOOT]."""
    x = np.arange(n) * cell_m
    xx, yy = np.meshgrid(x, x)
    arm = (xx >= MARKER_X_M) & (xx <= MARKER_X_M + MARKER_WIDTH_M) & (yy >= MARKER_Y_M) & (yy <= MARKER_Y_M + MARKER_ARM_M)
    foot = (yy >= MARKER_Y_M) & (yy <= MARKER_Y_M + MARKER_WIDTH_M) & (xx >= MARKER_X_M) & (xx <= MARKER_X_M + MARKER_FOOT_M)
    return arm | foot


def write_marker_export(r, z, folder, wet=None):
    """Test export only: z with the L raised MARKER_RAISE_M. Normal exports never call this."""
    from relief import generator
    zm = np.where(marker_mask(z.shape[0], r.cell_m), np.minimum(z + MARKER_RAISE_M, HMAX_M), z)
    return generator.export(r, zm, folder, wet)
