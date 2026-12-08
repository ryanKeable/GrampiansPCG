# Diagnosis: valley-floor NNE stripes (Seed 42, base_1130 recipe, E1 code as in the working tree)

**Answer.** The stripes come from the generator's valley-floor rills, `_rills` (`Tools/relief/generator.py:206-220`, called at `:316`). They are 3.5 m deep. The route each rill takes comes from the quilt's 1-2 m of real-DEM detail on the floor. The macro has no parallel channels, only one trough and creek.

![stages: macro, macro+quilt, final](../Visuals/m03-diag-floor-stripes-stages.jpg)

| Stage | What the floor shows (x 1700-3300 m) |
|---|---|
| Macro alone | One shallow trough and creek on the thalweg (`macro.py:447-451`, 3 m + 1.2 m). Floor is smooth: fine relief (60 m high-pass std) 0.62 m. A dotted line of blocks along the thalweg comes from `_staircase` (`macro.py:356`). |
| Macro + quilt | Faint short lines. Detail std on the floor 1.17 m, no continuous channel. |
| Final (after rills + breach) | Long continuous NNE channels. |

**Profiles of the rill + breach cut** (stage 2 minus final, 4 m grid, peaks over 2 m):
- y 1000: 3.3 m at x 2176 and 2.5 m at x 2684.
- y 2000: 3.3 m at x 2700 only.
- y 3000: 2.1, 2.2, 2.2 and 3.4 m at x 2824, 2908, 2916 and 3100.

This is the 2-4 parallel lines. On the floor the cut averages 0.13 m, but 5 % of floor cells are cut by more than 1 m.

**Why parallel, and why no toe creek.**
- Rills are cut wherever multi-flow drainage area is 2e4 m² or more, which is a few 100 m of floor (full depth at 2e5 m²). On a floor tilting 0.3° east, the quilt's small ridges and swales set many separate flow lines, so several parallel rills come out.
- The macro creek sits at the thalweg, which is the toe line plus the apron width (250-900 m east of the toe, `macro.py:338-347`). Its 4 m of relief is below the rills' cut. Nothing in the macro or the rills puts a channel at the apron toe.

**Dials and constants** (nothing was changed):
- `valley_rill_depth_m` (3.5, recipe), `RILL_A0_M2` (2e4, `generator.py:197`), `RILL_A1_M2` (`:198`), `MFD_P` (`:30`), `RILL_MAX_DEG` (`:199`).
- The mask is `valley_floor` at `macro.py:516`, with `VALLEY_HALF_M` (`:146`) as its east edge.
- The channel routes are set by the quilt detail (frozen).

**Checked / not checked.**
- Seed 42 only, built in-process from `base_1130/run.json`. The SE corner was ignored. Seeds 101/202 were not run.
- Profiles are E-W cuts, not exactly perpendicular to the NNE axis.
- The grids are zoom-resampled to a common size, so there is about 1 cell of misalignment in the difference; it was not checked against the exported grid.
- I looked at the picture: the long channels appear only in the final panel.
