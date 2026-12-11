# Licences (test 15)

| What | Licence | Where read | Allows |
|---|---|---|---|
| Vicmap 10 m DEM (`Tools\data\grampians_clip_dem10m.tif`) | Vicmap Elevation, CC BY 4.0, State of Victoria | the project's record, `Tools/relief/ARCHITECTURE.md` line 149 ("Library data: Vicmap Elevation, CC BY 4.0, State of Victoria."); the only line read from that file | use, change, share, also commercially, with attribution to the State of Victoria |
| matplotlib 3.11.2 (system Python 3.14; draws every picture) | Matplotlib License Agreement (PSF-style, permissive) | `C:\Users\minion\AppData\Roaming\Python\Python314\site-packages\matplotlib-3.11.2.dist-info\LICENSE` | royalty-free, worldwide: use, copy, change, distribute; keep the MDT copyright notice; summarise changes in derived works |
| numpy 2.4.1 (system) | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | `...\Python314\site-packages\numpy-2.4.1.dist-info\METADATA` (`License-Expression`) | use, change, redistribute with notice |
| numpy 2.2.6 (venv) | BSD 3-clause; bundled runtime libraries include libgfortran under GPL-3 with the GCC runtime library exception | `ext\venv\Lib\site-packages\numpy-2.2.6.dist-info\LICENSE.txt` | use, change, redistribute with notice; the GCC exception allows use by non-GPL programs |
| Pillow 12.3.0 (system) / 11.3.0 (venv) | MIT-CMU (HPND) | each package's `dist-info\METADATA` (`License-Expression`) | use, change, redistribute with notice |
| numba 0.61.2 (venv) | BSD 2-clause | `ext\venv\Lib\site-packages\numba-0.61.2.dist-info\LICENSE`, plus `LICENSES.third-party` (PSF and other permissive licences; a CUDA supplement covers CUDA parts, which are not used here) | use, change, redistribute with notice |
| llvmlite 0.44.0 (venv) | BSD 2-clause; the bundled LLVM is under Apache 2.0 with LLVM exceptions | `llvmlite-0.44.0.dist-info\LICENSE`, `LICENSE.thirdparty` | use, change, redistribute with notice |
| H-Schott/StreamPowerErosion | MIT (GitHub API `license.spdx_id`) | https://github.com/H-Schott/StreamPowerErosion | not used; only its file list was read |

All scripts in `scripts\` were written for this test. The hillshade, block mean and blur are copied from the project's own `.scratch\clean-harness\assets\04-dem\render_20m.py` and `signatures.py`. Nothing non-commercial or unclear is used.
