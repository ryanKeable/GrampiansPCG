# ext-manifest (test 15)

All downloads sit in `ext\` (wheels in `ext\wheels\`, installed offline into `ext\venv\`, Python 3.11.0 base).
Downloaded with `pip download --only-binary=:all:` from PyPI (https://pypi.org/simple/), 2026-12-11.
Installed with `pip install --no-index --find-links ext\wheels`. Scripts that import them run with `python -I`.

| Package | Version | File | SHA-256 |
|---|---|---|---|
| numba | 0.61.2 | numba-0.61.2-cp311-cp311-win_amd64.whl | 76bcec9f46259cedf888041b9886e257ae101c6268261b19fda8cfbc52bec9d1 |
| llvmlite (numba dependency) | 0.44.0 | llvmlite-0.44.0-cp311-cp311-win_amd64.whl | d8489634d43c20cd0ad71330dde1d5bc7b9966937a263ff1ec1cebb90dc50955 |
| numpy | 2.2.6 | numpy-2.2.6-cp311-cp311-win_amd64.whl | e8213002e427c69c45a52bbd94163084025f533a55a59d6f9c5b820774ef3303 |
| pillow | 11.3.0 | pillow-11.3.0-cp311-cp311-win_amd64.whl | 1a992e86b0dd7aeb1f053cd506508c0999d710a8f07b4c791c63843fc6a807ac |

Not downloaded: Schott's StreamPowerErosion. Its file list and three source files were read through
the GitHub API (`gh api`, repo H-Schott/StreamPowerErosion, branch main, commit
8a0c017fe2e599c74a19c3766b1d93d428e9d451) only to see whether the release holds the inversion. It
does not (no file or function for it; `main.cpp` loads painted uplift PNGs). No code from it was used.

The system Python 3.14 (numpy 2.4.1, Pillow 12.3.0, matplotlib 3.11.2) was already installed; it runs
the chi and picture scripts. Nothing was installed into it.
