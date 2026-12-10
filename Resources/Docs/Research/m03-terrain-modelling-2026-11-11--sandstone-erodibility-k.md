# Sandstone erodibility K and hard-versus-soft ratio

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Research for M03 terrain modelling, 2026-11-16. K (erodibility) is the rock term in the stream power law `E = K A^m S^n` (E erosion rate, A drainage area, S slope). Units m^(1-2m) per year, so K values only compare at the same m.

## Summary

- **Approximation to tune in M05 (`unverified`, m = 0.5, n = 1): cap K 1e-8 (1e-9 to 1e-7), base K 3e-7 (5e-8 to 3e-6), ratio 30 (10 to 200).** Leans on the strength scaling (cap about 2e-9) and the Australian erosion-rate back-calculation (cap 5e-8 to 2e-7), taking the middle; ratio leans on strength (15 to 37), shale-vs-sandstone about 25 and Ward 2019 (200).
- No measured K for Grampians or any Victorian sandstone, and no Grampians erosion rate or rock-strength measurement, was found.
- Confidence: low on absolute K (the two routes differ 20 to 100x), medium on a ratio of tens.

## Sources

| Source | Rock | K or finding | Read | Licence |
|---|---|---|---|---|
| [ESurf 14:417, 2026](https://esurf.copernicus.org/articles/14/417/2026/) | Japan sandstone/siltstone, qu 1.2-3.1 MPa | 1.6e-6 (1.1e-6 to 2.9e-6) at m/n 0.5; 4e-7 to 1.3e-5 for m/n 0.4-0.6; says K ∝ qu^-2 | full text | CC BY 4.0 |
| Haag and Schoenbohm 2025 (Thor paper, EPSL) | Global lithologies | K ∝ L_E, L_E = qu^-2, R2 0.89; no prefactor found | search summary (ScienceDirect, ResearchGate not opened) | publisher |
| [Thor UCS data](https://zenodo.org/records/17621221) | World, no Australia seen | UCS median MPa: sandstone 22.6, quartzite 56.8, mudstone 10.7, siltstone 12.8 | UCS CSV full | CC BY 4.0 |
| [StoneContact](https://www.stonecontact.com/grampians-sandstone/s17915) | Quarried Grampians sandstone | qu 65 MPa dry, 50 soaked (a supplier datasheet) | summary | commercial |
| [Sklar and Dietrich 2001](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2003WR002496) (Geology) | Lab abrasion | erosion rate ∝ tensile strength^-2 (supports the -2 exponent) | search summary | publisher |
| [Stock and Montgomery 1999](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/98JB02139) | Granite; volcaniclastic; mudstone | m 0.4: 1e-7 to 1e-6; 1e-5 to 1e-4; 1e-4 to 1e-2. No sandstone | abstract via summary | publisher |
| [ESurf 9:723, 2021](https://esurf.copernicus.org/articles/9/723/2021/) | Utah mudstone/siltstone weak vs strong layer | ratio only 2.1 to 2.8 (6.8e-6 vs 3.3e-6 at n 0.67) | first 100k of 162k characters | CC BY 4.0 |
| [Ward 2019](https://pubs.geoscienceworld.org/gsa/lithosphere/article/11/5/697/572976/) | 20 m cap, Utah | cap 200x more resistant; K values unknown | search summary | not checked |
| Kimberley, Blue Mountains/Sydney Basin 10Be | Sandstone plateaus | not K: about 1 to 5 m/Myr plateaus, over 100 m/Myr knickpoints | search summary | publisher |

## Arithmetic (mine, `unverified`)

- Strength route: K = 1.6e-6 x (2 / qu)^2. qu 50 to 65 MPa gives 1.5e-9 to 2.6e-9; anchor qu 1.2 or 3.1 MPa gives 7e-10 to 4.7e-9. Mudstone (10.7 MPa) gives 5.6e-8. Ratio (50 to 65 / 10.7 to 12.8 MPa) squared = 15 to 37.
- Erosion-rate route: K = E / (A^m S^n), assuming A = 1e6 m2, S = 0.1: E 5e-6 m/yr gives 5e-8 (m 0.5) or 2e-7 (m 0.4); E 1e-4 m/yr (knickpoint) gives 1e-6.

## Caveats

- The strength route stretches the Japanese anchor from about 2 MPa to 50 MPa; the Thor global fit covers 10 to 100 MPa, and Japanese K sits below that line.
- Grampians qu is quarried stone; weathered outcrop is probably weaker. Thor has no Australian data that I saw.
- Plateau tops are not channels, and the 10Be rates are from the Kimberley and Blue Mountains, not Victoria; A and S are assumed.
- Ward's 200x is one model's choice, not a measurement; shale about 25x faster than sandstone is an unnamed study in a search summary.

## Unread or dead ends

Whipple and Tucker 1999 (scanned PDF), Duvall 2004 (403), DiBiase 2018 (PDF unreadable), Forte 2016 (no K ratio in summaries), Perron and Royden 2013, Heimsath, White et al. 2008, Haag and Schoenbohm full text (403), ESurf 14:417 Table 5. Next step if needed: Haag and Schoenbohm fig. 9 for the prefactor.
