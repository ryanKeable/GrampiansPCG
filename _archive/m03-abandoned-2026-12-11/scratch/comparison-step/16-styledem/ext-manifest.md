# Downloads, test 16

Everything is in `ext\`, which is git-ignored. I downloaded these after the author's licence ruling (2026-12-11, see `LICENCES.md`), from the add-on's official GitLab release 1.0 (2024-05-15), using Windows `curl.exe`.

| File | URL | Version | SHA-256 |
|---|---|---|---|
| `ext\dl\styledem-blender-addon.zip` | https://gitlab.liris.cnrs.fr/sperche/styledem-blender-addon/uploads/17216394ac1554039e185d0ba9afd713/styledem-blender-addon.zip | release 1.0; the zip's own `.git` HEAD was a95b267ebbd785a3bcae2c94be821ed7c568e5c1 (2024-05-15, "Initial commit"); I deleted that `.git` after unpacking | 412948406ded640a545ec8b4077f562c0c5b42379452443dea71557f25a21ef8 |
| `ext\dl\styledem_weights.zip` (2.32 GB) | https://gitlab.liris.cnrs.fr/sperche/styledem-blender-addon/uploads/99af9e437f4d59c759e346109199ed9f/styledem_weights.zip | release 1.0; holds `styledem_5m.pt` and `styledem_30m.pt` (both dated 2023-06-05) | 19b2a4d670614fdd7f2f8a0451363baf9939cd3cff06fcb85bdcea208a163dc4 |
| `ext\styledem_weights\styledem_5m.pt` (unzipped; the only model used) | from the zip above | - | 0b83dba1bc6387e1642a3060b19deb2f59c53f8744a11401471c86714e9a918f |

I hashed each file before loading it. The 30 m model was not unzipped.

The venv is `ext\venv`, made with Python 3.11 (`py -3.11 -m venv`). Packages were installed with pip 24.0 from PyPI and download.pytorch.org/whl/cu121. Pinned: torch==2.1.2+cu121, torchvision==0.16.2+cu121, numpy==1.26.4, opencv-python==4.8.1.78, scikit-image==0.22.0, pillow==10.3.0, matplotlib==3.8.4, click==8.1.7, natsort==8.4.0, scipy==1.11.4. The rest came in as dependencies: certifi 2022.12.7, charset-normalizer 2.1.1, filelock 4.2.4, fsspec 2026.9.0, idna 3.4, Jinja2 3.1.6, MarkupSafe 3.0.3, mpmath 1.3.0, networkx 3.6.1, requests 2.28.1, sympy 1.14.0, typing_extensions 4.16.0, urllib3 1.26.13, ImageIO 2.38.2, tifffile 2026.3.3, lazy-loader 0.6, packaging 26.4, contourpy 1.3.3, cycler 0.12.1, fonttools 4.69.1, kiwisolver 1.5.1, pyparsing 3.3.3, python-dateutil 4.0.0, colorama 0.4.6, tzdata 2026.6.

Earlier API lookups (no files saved): GitHub simonperche/authoring_terrains_with_spatialised_style, main @ e7db2bec0990cb324537fdb3a6e7a658326168cd; LIRIS GitLab project 1663 (paper code), master @ da21fe21edbf9991a470d52366ac226c9d3bde4b; project 1657 (add-on), main @ 98c085a9ba0b0dd06f58513dd844a77c92f4b837.
